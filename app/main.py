"""병원택시 가족 호출 알림 서버 (FastAPI · 무료 모의 발송 버전)."""

from __future__ import annotations

from contextlib import asynccontextmanager
import os
from pathlib import Path
from typing import Any, AsyncIterator

from fastapi import Body, FastAPI, HTTPException, Path as ApiPath, Query, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import HTMLResponse, JSONResponse

from app.db import AlertDatabase, DuplicatePhoneError, FamilyNotFoundError
from app.docs_ui import render_korean_swagger_ui_html
from app.web_ui import render_easy_web_ui_html
from app.models import (
    DIRECTION_LABELS,
    FamilyConsentRequest,
    FamilyRegisterRequest,
    FamilyResponse,
    HealthResponse,
    NotificationListResponse,
    NotificationLogItem,
    NotifyRequest,
    NotifyResponse,
    mask_phone,
)
from app.notifier import MockNotifier, Notifier

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "alerts.db"

OPENAPI_TAGS: list[dict[str, str]] = [
    {
        "name": "1. 가족 등록·동의",
        "description": "알림을 받을 가족을 등록하고, 동의 상태를 보거나 동의를 확정·취소(철회)합니다.",
    },
    {
        "name": "2. 택시 호출 알림",
        "description": "할머니가 택시를 불렀다는 알림을 보내고(무료 가짜 발송), 보낸 기록을 확인합니다.",
    },
    {
        "name": "3. 서버 상태 확인",
        "description": "서버가 잘 켜져 있는지 간단히 확인합니다.",
    },
]

_FIELD_NAME_LABELS: dict[str, str] = {
    "family_id": "가족 번호(family_id)",
    "name": "가족 호칭(name)",
    "phone": "휴대폰 번호(phone)",
    "consent": "알림 동의 여부(consent)",
    "direction": "이동 방향(direction)",
    "caller_note": "메모(caller_note)",
    "limit": "보여 줄 개수(limit)",
}


def _translate_validation_error(err: dict[str, Any]) -> dict[str, Any]:
    """Pydantic/FastAPI 기본 영어 422 오류 문구를 쉬운 한국어로 바꾼다."""
    err_type = str(err.get("type", ""))
    loc = list(err.get("loc", []))
    raw_msg = str(err.get("msg", ""))
    field_key = str(loc[-1]) if loc else ""
    field_label = _FIELD_NAME_LABELS.get(field_key, field_key or "입력값")

    if err_type == "extra_forbidden":
        msg = (
            f"'{field_key}' 항목은 이 기능에서 받지 않습니다. "
            "할머니 폰 연락처 수첩 같은 불필요한 개인정보는 서버에 올릴 수 없습니다."
        )
    elif err_type == "missing":
        msg = f"{field_label} 칸이 비어 있습니다. 꼭 입력해 주세요."
    elif err_type == "value_error":
        cleaned = raw_msg.removeprefix("Value error, ").strip()
        msg = cleaned or f"{field_label} 값이 올바르지 않습니다."
    elif err_type == "literal_error":
        if field_key == "direction":
            msg = "이동 방향(direction)은 'to_hospital'(병원 갈 때) 또는 'to_home'(집에 올 때)만 넣을 수 있습니다."
        elif field_key == "consent":
            msg = "알림 동의 확정에서는 consent 값을 반드시 true로 넣어야 합니다."
        else:
            msg = f"{field_label}에 정해진 값만 넣어 주세요."
    elif err_type in ("int_parsing", "int_type"):
        msg = f"{field_label}에는 숫자만 입력해 주세요. (예: 1)"
    elif err_type in ("bool_parsing", "bool_type"):
        msg = f"{field_label}에는 true(예) 또는 false(아니오)만 입력해 주세요."
    elif err_type == "string_too_short":
        msg = f"{field_label} 글자가 너무 짧습니다. 1글자 이상 입력해 주세요."
    elif err_type == "string_too_long":
        msg = f"{field_label} 글자가 너무 깁니다. 조금 짧게 입력해 주세요."
    elif err_type == "greater_than_equal":
        ge_val = err.get("ctx", {}).get("ge", 1)
        msg = f"{field_label}은(는) {ge_val} 이상의 숫자여야 합니다."
    elif err_type == "less_than_equal":
        le_val = err.get("ctx", {}).get("le", 200)
        msg = f"{field_label}은(는) {le_val} 이하의 숫자여야 합니다."
    elif err_type == "json_invalid":
        msg = "입력한 JSON 형식이 맞지 않습니다. 따옴표(\")나 쉼표(,)가 빠졌는지 확인해 주세요."
    elif err_type in ("model_type", "dict_type"):
        msg = "보낼 내용은 중괄호 { } 형식의 JSON으로 입력해 주세요."
    else:
        msg = f"{field_label} 입력값을 다시 확인해 주세요. ({raw_msg})"

    result: dict[str, Any] = {
        "loc": loc,
        "msg": msg,
        "type": err_type,
    }
    if "input" in err:
        result["input"] = err["input"]
    return result


def _to_family_response(row: dict[str, Any], *, note: str) -> FamilyResponse:
    phone_stored = bool(row.get("phone"))
    return FamilyResponse(
        id=row["id"],
        name=row["name"],
        status=row["status"],
        consented=bool(row["consented"]),
        phone_stored=phone_stored,
        masked_phone=mask_phone(row.get("phone")),
        created_at=row["created_at"],
        consented_at=row["consented_at"],
        revoked_at=row["revoked_at"],
        note=note,
    )


def _resolve_db_path(db_path: Path | None) -> Path:
    if db_path is not None:
        return db_path
    env_path = os.environ.get("TAXI_ALERT_DB_PATH")
    if env_path:
        return Path(env_path)
    return DEFAULT_DB_PATH


def create_app(
    db_path: Path | None = None,
    notifier: Notifier | None = None,
) -> FastAPI:
    db = AlertDatabase(_resolve_db_path(db_path), auto_init=False)
    sender: Notifier = notifier or MockNotifier()

    @asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        db.init_db()
        yield

    app = FastAPI(
        title="병원택시 가족 호출 알림 서버 (무료 시험판)",
        description=(
            "할머니가 병원택시를 불렀을 때, 알림을 받겠다고 동의한 가족에게만 알림을 보내는 무료 시험 서버입니다.\n\n"
            "- **실제 문자는 나가지 않습니다.** 화면에서 가짜 발송으로 기록만 남깁니다.\n"
            "- 가족 전화번호는 **동의한 동안만** 저장하고, 동의를 취소하면 그 자리에서 바로 지웁니다.\n"
            "- 할머니 폰의 연락처 수첩은 서버로 절대 올리지 못하게 막아 두었습니다."
        ),
        version="0.1.0",
        openapi_tags=OPENAPI_TAGS,
        docs_url=None,
        lifespan=lifespan,
    )

    @app.exception_handler(RequestValidationError)
    async def korean_validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        _ = request
        translated = [_translate_validation_error(err) for err in exc.errors()]
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": translated},
        )

    @app.get("/", include_in_schema=False)
    def easy_web_ui_html() -> HTMLResponse:
        return HTMLResponse(content=render_easy_web_ui_html())

    @app.get("/docs", include_in_schema=False)
    def custom_swagger_ui_html() -> HTMLResponse:
        html = render_korean_swagger_ui_html(
            openapi_url=app.openapi_url or "/openapi.json",
            title=f"{app.title} — API 사용 화면 (Swagger UI)",
        )
        return HTMLResponse(content=html)

    @app.get(
        "/families",
        response_model=list[FamilyResponse],
        tags=["1. 가족 등록·동의"],
        summary="등록된 가족 목록 보기 (번호 가림)",
        description=(
            "지금까지 등록된 가족 목록을 최신순으로 불러옵니다.\n\n"
            "- 개인정보 보호를 위해 원래 전화번호는 절대 내려보내지 않고, 가운데 4자리가 가려진 번호(`010-****-0001`)와 동의 상태만 보여 줍니다.\n"
            "- 동의를 취소했거나 아직 동의하지 않은 가족은 저장된 번호가 없으므로 `masked_phone`이 `null`입니다."
        ),
        response_description="등록된 가족 목록을 불러왔습니다 (전화번호 가림 처리)",
    )
    def list_families() -> list[FamilyResponse]:
        notes = {
            "pending": "아직 동의하지 않았습니다. 번호가 저장돼 있지 않으며 알림이 가지 않습니다.",
            "consented": "알림 받기에 동의한 상태입니다.",
            "revoked": "동의를 취소한 상태입니다. 저장됐던 번호는 지워졌으며 알림이 가지 않습니다.",
        }
        rows = db.list_families()
        return [_to_family_response(row, note=notes[row["status"]]) for row in rows]

    @app.post(
        "/families",
        response_model=FamilyResponse,
        status_code=status.HTTP_201_CREATED,
        tags=["1. 가족 등록·동의"],
        summary="가족 등록하기",
        description=(
            "알림을 받을 가족을 새로 등록합니다.\n\n"
            "- `consent`가 `true`일 때만 전화번호를 저장하고 알림을 보냅니다.\n"
            "- `consent`가 `false`(기본값)면 이름만 등록되고, 전화번호는 저장하지 않으며 알림도 가지 않습니다.\n"
            "- 입력 상자에 가짜 번호 본보기가 이미 들어 있으니 **직접 해 보기** → **실행**만 눌러 보세요."
        ),
        response_description="가족 등록이 끝났습니다",
        responses={
            409: {"description": "이미 알림 받기에 동의한 전화번호가 또 들어왔을 때"},
            422: {"description": "입력한 칸에 빠지거나 잘못된 값이 있을 때"},
        },
    )
    def register_family(
        payload: FamilyRegisterRequest = Body(
            ...,
            openapi_examples={
                "consent_yes": {
                    "summary": "1) 알림 받기 동의하고 등록 (기본 본보기)",
                    "description": "가짜 번호(010-0000-0001)로 동의 등록합니다. 바로 실행해 보세요.",
                    "value": {
                        "name": "둘째 딸",
                        "phone": "010-0000-0001",
                        "consent": True,
                    },
                },
                "consent_no": {
                    "summary": "2) 동의 없이 이름만 등록 (번호 저장 안 함)",
                    "description": "consent가 false라서 번호를 저장하지 않고 알림도 보내지 않습니다.",
                    "value": {
                        "name": "이웃",
                        "consent": False,
                    },
                },
            },
        ),
    ) -> FamilyResponse:
        try:
            row = db.register_family(
                name=payload.name,
                phone=payload.phone,
                consent=payload.consent,
            )
        except DuplicatePhoneError as exc:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc

        if row["consented"]:
            note = "알림 받기 동의를 확인했고 전화번호를 저장했습니다."
        else:
            note = "동의 기다리는 상태입니다. 동의하기 전에는 전화번호를 저장하지 않으며 알림도 가지 않습니다."
        return _to_family_response(row, note=note)

    @app.get(
        "/families/{family_id}/consent",
        response_model=FamilyResponse,
        tags=["1. 가족 등록·동의"],
        summary="가족 동의 상태 보기",
        description=(
            "특정 가족이 지금 알림을 받기로 동의했는지(`consented`), 기다리는 중인지(`pending`), "
            "취소했는지(`revoked`)와 전화번호 저장 여부를 확인합니다."
        ),
        response_description="가족 동의 상태를 불러왔습니다",
        responses={
            404: {"description": "해당 번호의 가족을 찾을 수 없을 때"},
        },
    )
    def get_consent(
        family_id: int = ApiPath(
            ...,
            ge=1,
            title="가족 번호(ID)",
            description="가족을 등록했을 때 받은 숫자 번호입니다. (처음 등록했다면 1)",
            examples=[1],
        ),
    ) -> FamilyResponse:
        try:
            row = db.get_family(family_id)
        except FamilyNotFoundError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

        notes = {
            "pending": "아직 동의하지 않았습니다. 번호가 저장돼 있지 않으며 알림이 가지 않습니다.",
            "consented": "알림 받기에 동의한 상태입니다.",
            "revoked": "동의를 취소한 상태입니다. 저장됐던 번호는 지워졌으며 알림이 가지 않습니다.",
        }
        return _to_family_response(row, note=notes[row["status"]])

    @app.post(
        "/families/{family_id}/consent",
        response_model=FamilyResponse,
        tags=["1. 가족 등록·동의"],
        summary="알림 받기 동의 확정 (번호 저장)",
        description=(
            "아직 동의하지 않았거나 예전에 동의를 취소했던 가족이 본인 번호와 함께 다시 알림 받기에 동의합니다. "
            "이때 입력한 휴대폰 번호가 서버에 저장됩니다."
        ),
        response_description="동의가 확정되고 전화번호가 저장되었습니다",
        responses={
            404: {"description": "해당 번호의 가족을 찾을 수 없을 때"},
            409: {"description": "이미 다른 가족이 동의 중인 전화번호일 때"},
        },
    )
    def confirm_consent(
        family_id: int = ApiPath(
            ...,
            ge=1,
            title="가족 번호(ID)",
            description="동의를 확정할 가족의 숫자 번호입니다. (예: 1)",
            examples=[1],
        ),
        payload: FamilyConsentRequest = Body(
            ...,
            openapi_examples={
                "confirm_default": {
                    "summary": "가짜 번호로 동의 확정하기 (기본 본보기)",
                    "description": "가짜 번호(010-0000-0002)와 동의(consent: true)를 보냅니다.",
                    "value": {
                        "phone": "010-0000-0002",
                        "consent": True,
                    },
                },
            },
        ),
    ) -> FamilyResponse:
        try:
            row = db.confirm_consent(family_id, phone=payload.phone)
        except FamilyNotFoundError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
        except DuplicatePhoneError as exc:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc

        return _to_family_response(
            row,
            note="알림 받기 동의가 확정되었고 전화번호를 저장했습니다.",
        )

    @app.post(
        "/families/{family_id}/revoke",
        response_model=FamilyResponse,
        tags=["1. 가족 등록·동의"],
        summary="알림 동의 취소 (번호 바로 지우기)",
        description=(
            "알림 받기 동의를 취소(철회)합니다. "
            "서버에 저장돼 있던 전화번호를 그 자리에서 바로 지우고, 앞으로는 알림을 보내지 않습니다."
        ),
        response_description="동의를 취소하고 전화번호를 바로 지웠습니다",
        responses={
            404: {"description": "해당 번호의 가족을 찾을 수 없을 때"},
        },
    )
    def revoke_consent(
        family_id: int = ApiPath(
            ...,
            ge=1,
            title="가족 번호(ID)",
            description="동의를 취소할 가족의 숫자 번호입니다. (예: 1)",
            examples=[1],
        ),
    ) -> FamilyResponse:
        try:
            row = db.revoke_consent(family_id)
        except FamilyNotFoundError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

        return _to_family_response(
            row,
            note="동의를 취소했고 서버에 저장돼 있던 전화번호를 바로 지웠습니다.",
        )

    @app.post(
        "/notify",
        response_model=NotifyResponse,
        tags=["2. 택시 호출 알림"],
        summary="택시 호출 알림 보내기 (무료 가짜 발송)",
        description=(
            "할머니 앱이 택시를 불렀다는 사실만 서버에 알립니다. "
            "지금 동의 상태인 가족에게만 가짜 알림(모의 발송)을 보내고 기록하며, 실제 문자는 나가지 않습니다.\n\n"
            "- `direction`: `to_hospital` = 병원 갈 때, `to_home` = 집에 올 때\n"
            "- 할머니 폰 연락처 수첩 같은 다른 항목을 함께 보내면 서버가 거절(`422`)합니다."
        ),
        response_description="동의한 가족에게 가짜 알림을 보내고 기록했습니다",
    )
    def notify_families(
        payload: NotifyRequest = Body(
            ...,
            openapi_examples={
                "to_hospital": {
                    "summary": "1) 병원 갈 때 택시 호출 (기본 본보기)",
                    "description": "to_hospital = 병원 갈 때",
                    "value": {
                        "direction": "to_hospital",
                        "caller_note": "전남 광역이동지원센터 호출",
                    },
                },
                "to_home": {
                    "summary": "2) 집에 올 때 택시 호출",
                    "description": "to_home = 집에 올 때",
                    "value": {
                        "direction": "to_home",
                        "caller_note": "진료 끝나고 집으로 출발",
                    },
                },
            },
        ),
    ) -> NotifyResponse:
        direction_label = DIRECTION_LABELS[payload.direction]
        recipients = db.list_consented_families()
        deliveries: list[NotificationLogItem] = []

        for family in recipients:
            result = sender.send(
                family_name=family["name"],
                phone=family["phone"],
                direction=payload.direction,
                caller_note=payload.caller_note,
            )
            saved = db.save_notification_log(
                family_id=family["id"],
                family_name=family["name"],
                masked_phone=mask_phone(family["phone"]) or "***",
                direction=payload.direction,
                direction_label=direction_label,
                message=result.message,
                channel=result.channel,
                status=result.status,
            )
            deliveries.append(NotificationLogItem(**saved))

        if deliveries:
            note = f"동의한 가족 {len(deliveries)}명에게 가짜 알림(모의 발송)을 기록했습니다. 실제 문자는 나가지 않았습니다."
        else:
            note = "지금 동의한 가족이 없어서 알림을 보내지 않았습니다."

        return NotifyResponse(
            direction=payload.direction,
            direction_label=direction_label,
            sent_count=len(deliveries),
            note=note,
            deliveries=deliveries,
        )

    @app.get(
        "/notifications",
        response_model=NotificationListResponse,
        tags=["2. 택시 호출 알림"],
        summary="보낸 알림 기록 보기",
        description=(
            "지금까지 가짜로 보낸 알림 기록을 가장 최근 것부터 보여 줍니다. "
            "개인정보 보호를 위해 전화번호는 가운데 네 자리가 가려진 모양(`010-****-0001`)으로만 보입니다."
        ),
        response_description="보낸 알림 기록 목록을 불러왔습니다",
    )
    def list_notifications(
        limit: int = Query(
            default=50,
            ge=1,
            le=200,
            title="보여 줄 개수",
            description="한 번에 볼 알림 기록의 최대 개수입니다. (1~200 사이, 기본 50개)",
            examples=[50],
        ),
    ) -> NotificationListResponse:
        rows = db.list_notification_logs(limit=limit)
        items = [NotificationLogItem(**row) for row in rows]
        return NotificationListResponse(total=len(items), items=items)

    @app.get(
        "/health",
        response_model=HealthResponse,
        tags=["3. 서버 상태 확인"],
        summary="서버가 잘 켜져 있는지 확인",
        description="서버가 정상으로 돌아가고 있는지 확인합니다. 'ok'가 나오면 정상입니다.",
        response_description="서버가 정상으로 켜져 있습니다",
    )
    def health() -> HealthResponse:
        return HealthResponse(status="ok", mode="free-mock")

    def custom_openapi() -> dict[str, Any]:
        if app.openapi_schema:
            return app.openapi_schema

        schema = get_openapi(
            title=app.title,
            version=app.version,
            description=app.description,
            tags=OPENAPI_TAGS,
            routes=app.routes,
        )

        # 경로 매개변수(family_id)와 쿼리(limit)에 Swagger UI가 바로 채워 넣을 example 보장
        for path_item in schema.get("paths", {}).values():
            for operation in path_item.values():
                if not isinstance(operation, dict):
                    continue
                for param in operation.get("parameters", []):
                    if param.get("name") == "family_id" and "example" not in param:
                        param["example"] = 1
                    elif param.get("name") == "limit" and "example" not in param:
                        param["example"] = 50
                responses = operation.get("responses", {})
                if "422" in responses and responses["422"].get("description") == "Validation Error":
                    responses["422"]["description"] = "입력값 오류 (입력한 칸에 빠지거나 잘못된 값이 있습니다)"

        # FastAPI 기본 영어 ValidationError 스키마 설명도 한국어로 정리
        components = schema.get("components", {}).get("schemas", {})
        if "HTTPValidationError" in components:
            components["HTTPValidationError"]["title"] = "입력값 오류 응답"
            components["HTTPValidationError"]["description"] = "입력한 값이 형식에 맞지 않을 때 서버가 돌려주는 오류 안내입니다."
            detail_prop = components["HTTPValidationError"].get("properties", {}).get("detail")
            if isinstance(detail_prop, dict):
                detail_prop["title"] = "오류 목록"
                detail_prop["description"] = "잘못 입력된 항목별 오류 설명 목록입니다."

        if "ValidationError" in components:
            components["ValidationError"]["title"] = "입력값 오류 상세"
            components["ValidationError"]["description"] = "어느 칸이 왜 잘못되었는지 알려 주는 상세 항목입니다."
            props = components["ValidationError"].get("properties", {})
            korean_val_fields = {
                "loc": ("오류 위치", "문제가 생긴 입력 칸 위치입니다."),
                "msg": ("오류 안내 문구", "무엇이 잘못되었는지 쉬운 한국어로 설명합니다."),
                "type": ("오류 종류 코드", "내부에서 구분하는 오류 종류 이름입니다."),
                "input": ("입력한 값", "사용자가 실제로 보낸 값입니다."),
                "ctx": ("추가 정보", "오류에 대한 참고 정보입니다."),
            }
            for key, (k_title, k_desc) in korean_val_fields.items():
                if key in props and isinstance(props[key], dict):
                    props[key]["title"] = k_title
                    props[key]["description"] = k_desc

        app.openapi_schema = schema
        return app.openapi_schema

    app.openapi = custom_openapi  # type: ignore[method-assign]
    return app


app = create_app()
