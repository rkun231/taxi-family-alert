"""요청/응답 데이터 형식과 전화번호 검사·마스킹 규칙.

API 주소와 JSON 칸 이름·값(to_hospital, to_home 등)은 할머니 앱 연동 호환성을 위해
영어로 유지하고, 사람이 읽는 제목·설명·본보기만 쉬운 한국어로 제공합니다.
"""

from __future__ import annotations

import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

DIRECTION_LABELS: dict[str, str] = {
    "to_hospital": "병원 갈 때",
    "to_home": "집에 올 때",
}

_NON_DIGIT_RE = re.compile(r"\D")


def normalize_phone(raw: str) -> str:
    """휴대폰 번호에서 숫자만 뽑아 010-XXXX-XXXX 형식으로 정리한다."""
    digits = _NON_DIGIT_RE.sub("", raw or "")
    if len(digits) != 11 or not digits.startswith("010"):
        raise ValueError("휴대폰 번호는 010으로 시작하는 11자리 숫자여야 합니다. (예: 010-0000-0001)")
    return f"{digits[:3]}-{digits[3:7]}-{digits[7:]}"


def mask_phone(phone: str | None) -> str | None:
    """저장·조회 로그에 남길 때 가운데 4자리를 *로 가린다."""
    if not phone:
        return None
    digits = _NON_DIGIT_RE.sub("", phone)
    if len(digits) == 11:
        return f"{digits[:3]}-****-{digits[7:]}"
    return "***"


class HealthResponse(BaseModel):
    """서버가 정상으로 켜져 있는지 알려 주는 응답."""

    model_config = ConfigDict(
        title="서버 상태 응답",
        json_schema_extra={
            "example": {
                "status": "ok",
                "mode": "free-mock",
            }
        },
    )

    status: str = Field(..., title="서버 상태", description="정상일 때 'ok'라고 나옵니다.")
    mode: str = Field(
        ...,
        title="동작 방식",
        description="무료 가짜 발송(모의 발송) 모드일 때 'free-mock'이라고 나옵니다.",
    )


class FamilyRegisterRequest(BaseModel):
    """가족을 새로 등록할 때 보내는 내용.

    - consent가 false(기본값)면 동의 기다리는 상태(pending)로만 등록하고, 번호는 저장하지 않습니다.
    - consent가 true면 알림 받기에 동의한 것으로 보고 휴대폰 번호를 함께 저장합니다.
    """

    model_config = ConfigDict(
        extra="forbid",
        title="가족 등록 입력값",
        json_schema_extra={
            "example": {
                "name": "둘째 딸",
                "phone": "010-0000-0001",
                "consent": True,
            }
        },
    )

    name: str = Field(
        ...,
        min_length=1,
        max_length=30,
        title="가족 호칭",
        description="누구인지 알아보기 쉬운 이름입니다. (예: 둘째 딸, 큰아들)",
    )
    phone: str | None = Field(
        default=None,
        title="휴대폰 번호",
        description="알림을 받을 휴대폰 번호입니다. 시험할 때는 가짜 번호(예: 010-0000-0001)를 넣으세요. consent가 true일 때만 저장됩니다.",
    )
    consent: bool = Field(
        default=False,
        title="알림 받기 동의 여부",
        description="true면 전화번호를 저장하고 알림을 보냅니다. false면 번호를 저장하지 않고 알림도 보내지 않습니다.",
    )

    @field_validator("name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("가족 호칭을 입력해 주세요. (예: 둘째 딸)")
        return cleaned

    @model_validator(mode="after")
    def validate_phone_with_consent(self) -> "FamilyRegisterRequest":
        if self.consent:
            if not self.phone:
                raise ValueError(
                    "알림 받기에 동의(consent: true)할 때는 휴대폰 번호도 함께 입력해 주세요. (예: 010-0000-0001)"
                )
            self.phone = normalize_phone(self.phone)
        else:
            # 미동의 신청에서는 번호를 서버에 저장하지 않기 위해 입력이 들어와도 비운다.
            self.phone = None
        return self


class FamilyConsentRequest(BaseModel):
    """아직 동의하지 않았거나 동의를 취소했던 가족이 다시 알림 받기에 동의할 때 보내는 내용."""

    model_config = ConfigDict(
        extra="forbid",
        title="알림 동의 확정 입력값",
        json_schema_extra={
            "example": {
                "phone": "010-0000-0002",
                "consent": True,
            }
        },
    )

    phone: str = Field(
        ...,
        title="휴대폰 번호",
        description="알림을 받을 본인 휴대폰 번호입니다. 시험용 가짜 번호 예: 010-0000-0002",
    )
    consent: Literal[True] = Field(
        default=True,
        title="알림 받기 동의 확인",
        description="알림을 받겠다고 분명히 동의한다는 뜻으로 항상 true를 넣습니다.",
    )

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        return normalize_phone(value)


class FamilyResponse(BaseModel):
    """가족 등록·동의 상태·동의 취소 결과. 원래 번호 대신 가운데를 가린 번호만 보여 줍니다."""

    model_config = ConfigDict(
        title="가족 등록·동의 결과",
        json_schema_extra={
            "example": {
                "id": 1,
                "name": "둘째 딸",
                "status": "consented",
                "consented": True,
                "phone_stored": True,
                "masked_phone": "010-****-0001",
                "created_at": "2026-12-07T14:35:00+09:00",
                "consented_at": "2026-12-07T14:35:00+09:00",
                "revoked_at": None,
                "note": "알림 받기 동의를 확인했고 전화번호를 저장했습니다.",
            }
        },
    )

    id: int = Field(
        ...,
        title="가족 번호(ID)",
        description="가족마다 붙는 숫자 번호입니다. 상태 확인·동의·취소할 때 이 숫자를 넣습니다.",
    )
    name: str = Field(..., title="가족 호칭", description="등록한 가족 이름입니다.")
    status: Literal["pending", "consented", "revoked"] = Field(
        ...,
        title="동의 상태",
        description="pending(동의 기다리는 중), consented(동의함), revoked(동의 취소함) 중 하나입니다.",
    )
    consented: bool = Field(
        ...,
        title="지금 알림 받는 상태인지",
        description="true면 알림을 받고, false면 알림을 받지 않습니다.",
    )
    phone_stored: bool = Field(
        ...,
        title="전화번호 저장 여부",
        description="true면 번호가 서버에 저장돼 있고, false면 서버에 번호가 없습니다.",
    )
    masked_phone: str | None = Field(
        ...,
        title="가려진 휴대폰 번호",
        description="가운데 네 자리를 *로 가린 번호입니다. (예: 010-****-0001) 번호가 없으면 null입니다.",
    )
    created_at: str = Field(..., title="처음 등록한 시각", description="가족을 처음 등록한 한국 시각입니다.")
    consented_at: str | None = Field(
        ...,
        title="동의한 시각",
        description="알림 받기에 동의한 한국 시각입니다. 동의 전이면 null입니다.",
    )
    revoked_at: str | None = Field(
        ...,
        title="동의 취소한 시각",
        description="동의를 취소한 한국 시각입니다. 취소한 적 없으면 null입니다.",
    )
    note: str = Field(..., title="안내 문구", description="처리 결과를 쉬운 말로 알려 줍니다.")


FamilyConsentResponse = FamilyResponse


class NotifyRequest(BaseModel):
    """할머니 앱이 택시를 불렀다는 사실만 서버에 알리는 입력값.

    할머니 폰 연락처 수첩 같은 불필요한 개인정보는 받지 못하도록 extra='forbid'로 막아 두었습니다.
    """

    model_config = ConfigDict(
        extra="forbid",
        title="택시 호출 알림 입력값",
        json_schema_extra={
            "example": {
                "direction": "to_hospital",
                "caller_note": "전남 광역이동지원센터 호출",
            }
        },
    )

    direction: Literal["to_hospital", "to_home"] = Field(
        ...,
        title="어디로 가는지",
        description="to_hospital(병원 갈 때) 또는 to_home(집에 올 때) 중 하나를 넣습니다.",
    )
    caller_note: str | None = Field(
        default=None,
        max_length=100,
        title="간단한 메모 (선택)",
        description="함께 남길 짧은 메모입니다. 비워 둬도 됩니다. (예: 전남 광역이동지원센터 호출)",
    )

    @field_validator("caller_note")
    @classmethod
    def clean_note(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


class NotificationLogItem(BaseModel):
    """가짜(모의) 발송으로 남긴 알림 기록 한 건."""

    model_config = ConfigDict(
        title="보낸 알림 기록 1건",
        json_schema_extra={
            "example": {
                "id": 1,
                "family_id": 1,
                "family_name": "둘째 딸",
                "masked_phone": "010-****-0001",
                "direction": "to_hospital",
                "direction_label": "병원 갈 때",
                "message": "[병원택시 알림] 할머니께서 '병원 갈 때' 택시를 호출하셨습니다. (전남 광역이동지원센터 호출)",
                "channel": "mock_sms",
                "status": "simulated",
                "sent_at": "2026-12-07T14:36:00+09:00",
            }
        },
    )

    id: int = Field(..., title="기록 번호", description="알림 기록마다 붙는 순서 번호입니다.")
    family_id: int = Field(..., title="가족 번호(ID)", description="알림을 받은 가족의 번호입니다.")
    family_name: str = Field(..., title="받은 가족 호칭", description="알림을 받은 가족 이름입니다.")
    masked_phone: str = Field(
        ...,
        title="가려진 휴대폰 번호",
        description="가운데 네 자리를 가린 번호입니다. (예: 010-****-0001)",
    )
    direction: Literal["to_hospital", "to_home"] = Field(
        ...,
        title="이동 방향 코드",
        description="to_hospital(병원 갈 때) 또는 to_home(집에 올 때)입니다.",
    )
    direction_label: str = Field(..., title="이동 방향 한글 설명", description="'병원 갈 때' 또는 '집에 올 때'입니다.")
    message: str = Field(..., title="보낸 알림 문구", description="가족에게 보낸(모의 발송한) 알림 글입니다.")
    channel: str = Field(..., title="발송 방식", description="무료 모의 문자 발송일 때 'mock_sms'라고 나옵니다.")
    status: str = Field(..., title="발송 상태", description="가짜 발송(기록만 저장)일 때 'simulated'라고 나옵니다.")
    sent_at: str = Field(..., title="보낸 시각", description="알림을 기록한 한국 시각입니다.")


class NotifyResponse(BaseModel):
    """택시 호출 알림 보내기 결과."""

    model_config = ConfigDict(
        title="알림 보내기 결과",
        json_schema_extra={
            "example": {
                "direction": "to_hospital",
                "direction_label": "병원 갈 때",
                "sent_count": 1,
                "note": "동의한 가족 1명에게 가짜 알림(모의 발송)을 기록했습니다. 실제 문자는 나가지 않았습니다.",
                "deliveries": [
                    {
                        "id": 1,
                        "family_id": 1,
                        "family_name": "둘째 딸",
                        "masked_phone": "010-****-0001",
                        "direction": "to_hospital",
                        "direction_label": "병원 갈 때",
                        "message": "[병원택시 알림] 할머니께서 '병원 갈 때' 택시를 호출하셨습니다. (전남 광역이동지원센터 호출)",
                        "channel": "mock_sms",
                        "status": "simulated",
                        "sent_at": "2026-12-07T14:36:00+09:00",
                    }
                ],
            }
        },
    )

    direction: Literal["to_hospital", "to_home"] = Field(
        ...,
        title="이동 방향 코드",
        description="to_hospital(병원 갈 때) 또는 to_home(집에 올 때)입니다.",
    )
    direction_label: str = Field(..., title="이동 방향 한글 설명", description="'병원 갈 때' 또는 '집에 올 때'입니다.")
    sent_count: int = Field(..., title="알림 보낸 가족 수", description="이번에 알림을 보낸(기록한) 가족 수입니다.")
    note: str = Field(..., title="안내 문구", description="알림 발송 결과를 쉬운 말로 알려 줍니다.")
    deliveries: list[NotificationLogItem] = Field(
        ...,
        title="보낸 알림 목록",
        description="이번에 기록된 알림 내역 목록입니다.",
    )


class NotificationListResponse(BaseModel):
    """지금까지 보낸 알림 기록 목록 응답."""

    model_config = ConfigDict(
        title="보낸 알림 기록 목록",
        json_schema_extra={
            "example": {
                "total": 1,
                "items": [
                    {
                        "id": 1,
                        "family_id": 1,
                        "family_name": "둘째 딸",
                        "masked_phone": "010-****-0001",
                        "direction": "to_hospital",
                        "direction_label": "병원 갈 때",
                        "message": "[병원택시 알림] 할머니께서 '병원 갈 때' 택시를 호출하셨습니다. (전남 광역이동지원센터 호출)",
                        "channel": "mock_sms",
                        "status": "simulated",
                        "sent_at": "2026-12-07T14:36:00+09:00",
                    }
                ],
            }
        },
    )

    total: int = Field(..., title="가져온 기록 수", description="이번에 화면으로 불러온 알림 기록 개수입니다.")
    items: list[NotificationLogItem] = Field(
        ...,
        title="알림 기록 목록",
        description="가장 최근에 보낸 알림부터 차례대로 들어 있습니다.",
    )
