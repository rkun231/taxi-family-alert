"""병원택시 가족 호출 알림 서버 자동 테스트 (pytest).

모든 테스트에는 실제 전화번호 대신 가짜 번호(010-0000-000X)만 사용한다.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import create_app


def make_client(tmp_path: Path) -> tuple[TestClient, Path]:
    db_path = tmp_path / "test_alerts.db"
    app = create_app(db_path=db_path)
    return TestClient(app), db_path


def read_raw_phone(db_path: Path, family_id: int) -> str | None:
    with sqlite3.connect(db_path) as conn:
        row = conn.execute("SELECT phone FROM families WHERE id = ?", (family_id,)).fetchone()
        assert row is not None
        return row[0]


def test_health_and_docs_available(tmp_path: Path) -> None:
    client, _ = make_client(tmp_path)

    res_health = client.get("/health")
    assert res_health.status_code == 200
    assert res_health.json() == {"status": "ok", "mode": "free-mock"}

    res_docs = client.get("/docs")
    assert res_docs.status_code == 200
    assert "Swagger UI" in res_docs.text

    res_openapi = client.get("/openapi.json")
    assert res_openapi.status_code == 200
    paths = res_openapi.json()["paths"]
    for expected in (
        "/families",
        "/families/{family_id}/consent",
        "/families/{family_id}/revoke",
        "/notify",
        "/notifications",
    ):
        assert expected in paths


def test_unconsented_family_does_not_store_phone_and_gets_no_alert(tmp_path: Path) -> None:
    """동의하지 않은 가족은 번호를 저장하지 않고 알림도 보내지 않는다."""
    client, db_path = make_client(tmp_path)

    # consent=False로 등록(실수로 phone을 함께 보내더라도 저장하지 않아야 함)
    reg = client.post(
        "/families",
        json={"name": "작은아들", "phone": "010-0000-0009", "consent": False},
    )
    assert reg.status_code == 201
    body = reg.json()
    assert body["status"] == "pending"
    assert body["consented"] is False
    assert body["phone_stored"] is False
    assert body["masked_phone"] is None

    # 실제 SQLite DB에도 phone이 NULL인지 직접 확인
    assert read_raw_phone(db_path, body["id"]) is None

    # 택시 호출 알림 전송 -> 미동의 가족에게는 발송 0건
    notify = client.post("/notify", json={"direction": "to_hospital"})
    assert notify.status_code == 200
    assert notify.json()["sent_count"] == 0
    assert notify.json()["deliveries"] == []

    logs = client.get("/notifications")
    assert logs.status_code == 200
    assert logs.json()["total"] == 0


def test_consented_family_only_receives_mock_alert_and_masked_log(tmp_path: Path) -> None:
    """동의한 가족에게만 모의 발송되고, 발송 기록에는 가려진 번호만 남는다."""
    client, _ = make_client(tmp_path)

    res_ok = client.post(
        "/families",
        json={"name": "어머니", "phone": "01000000001", "consent": True},
    )
    assert res_ok.status_code == 201
    assert res_ok.json()["status"] == "consented"
    assert res_ok.json()["masked_phone"] == "010-****-0001"

    # 동의하지 않은 가족 추가
    res_pending = client.post("/families", json={"name": "이웃", "consent": False})
    assert res_pending.status_code == 201

    notify = client.post(
        "/notify",
        json={"direction": "to_hospital", "caller_note": "전남 센터 호출"},
    )
    assert notify.status_code == 200
    data = notify.json()
    assert data["sent_count"] == 1
    assert data["direction_label"] == "병원 갈 때"
    assert len(data["deliveries"]) == 1

    item = data["deliveries"][0]
    assert item["family_name"] == "어머니"
    assert item["masked_phone"] == "010-****-0001"
    assert item["channel"] == "mock_sms"
    assert item["status"] == "simulated"
    assert "병원 갈 때" in item["message"]
    assert "전남 센터 호출" in item["message"]
    assert "010-0000-0001" not in item["message"]


def test_revoked_family_deletes_phone_and_gets_no_future_alert(tmp_path: Path) -> None:
    """동의를 철회한 가족은 즉시 번호가 삭제되고 이후 알림이 가지 않는다."""
    client, db_path = make_client(tmp_path)

    fam1 = client.post(
        "/families",
        json={"name": "어머니", "phone": "010-0000-0001", "consent": True},
    ).json()
    fam2 = client.post(
        "/families",
        json={"name": "큰아들", "phone": "010-0000-0002", "consent": True},
    ).json()

    # 1차 호출: 두 명 모두 모의 발송됨
    first = client.post("/notify", json={"direction": "to_hospital"}).json()
    assert first["sent_count"] == 2

    # 가족 1 철회
    revoked = client.post(f"/families/{fam1['id']}/revoke")
    assert revoked.status_code == 200
    rbody = revoked.json()
    assert rbody["status"] == "revoked"
    assert rbody["consented"] is False
    assert rbody["phone_stored"] is False
    assert rbody["masked_phone"] is None
    assert rbody["revoked_at"] is not None

    # 동의 상태 조회 API & SQLite 원문 번호 삭제(NULL) 확인
    check = client.get(f"/families/{fam1['id']}/consent")
    assert check.status_code == 200
    assert check.json()["status"] == "revoked"
    assert check.json()["phone_stored"] is False
    assert read_raw_phone(db_path, fam1["id"]) is None

    # 2차 호출: 철회한 가족 1은 제외되고 가족 2에게만 발송됨
    second = client.post("/notify", json={"direction": "to_home"}).json()
    assert second["sent_count"] == 1
    assert second["deliveries"][0]["family_id"] == fam2["id"]
    assert second["deliveries"][0]["family_name"] == "큰아들"


def test_pending_and_revoked_family_can_confirm_consent_later(tmp_path: Path) -> None:
    """동의 대기 또는 철회 상태였던 가족이 동의 확정하면 그때부터 알림을 받는다."""
    client, db_path = make_client(tmp_path)

    fam = client.post("/families", json={"name": "외숙모", "consent": False}).json()
    assert read_raw_phone(db_path, fam["id"]) is None

    # 동의 확정
    confirmed = client.post(
        f"/families/{fam['id']}/consent",
        json={"phone": "010-0000-0003", "consent": True},
    )
    assert confirmed.status_code == 200
    assert confirmed.json()["status"] == "consented"
    assert confirmed.json()["phone_stored"] is True
    assert read_raw_phone(db_path, fam["id"]) == "010-0000-0003"

    # 알림 수신 확인
    res1 = client.post("/notify", json={"direction": "to_hospital"}).json()
    assert res1["sent_count"] == 1

    # 철회 후 재동의도 정상 동작
    assert client.post(f"/families/{fam['id']}/revoke").status_code == 200
    assert read_raw_phone(db_path, fam["id"]) is None

    reconsented = client.post(
        f"/families/{fam['id']}/consent",
        json={"phone": "010-0000-0004", "consent": True},
    )
    assert reconsented.status_code == 200
    assert reconsented.json()["masked_phone"] == "010-****-0004"
    res2 = client.post("/notify", json={"direction": "to_home"}).json()
    assert res2["sent_count"] == 1


def test_notify_rejects_grandma_contact_book_fields(tmp_path: Path) -> None:
    """할머니 폰 번호 수첩 같은 추가 필드를 보내면 422로 거절한다."""
    client, _ = make_client(tmp_path)

    res = client.post(
        "/notify",
        json={
            "direction": "to_hospital",
            "contacts": [{"name": "이웃", "phone": "010-0000-9999"}],
        },
    )
    assert res.status_code == 422


def test_invalid_or_missing_phone_on_consent_is_rejected(tmp_path: Path) -> None:
    """동의 등록 시 번호 누락이나 잘못된 형식(010 11자리 미만 등)을 거절한다."""
    client, _ = make_client(tmp_path)

    # 동의=True인데 번호 없음
    res_missing = client.post("/families", json={"name": "어머니", "consent": True})
    assert res_missing.status_code == 422

    # 010 11자리가 아님
    res_short = client.post(
        "/families",
        json={"name": "어머니", "phone": "010-1234", "consent": True},
    )
    assert res_short.status_code == 422

    res_landline = client.post(
        "/families",
        json={"name": "어머니", "phone": "02-123-4567", "consent": True},
    )
    assert res_landline.status_code == 422


def test_duplicate_consented_phone_conflict_and_reuse_after_revoke(tmp_path: Path) -> None:
    """이미 동의 중인 번호 중복은 409로 막고, 철회 후 삭제되면 다시 쓸 수 있다."""
    client, _ = make_client(tmp_path)

    first = client.post(
        "/families",
        json={"name": "어머니", "phone": "010-0000-0005", "consent": True},
    )
    assert first.status_code == 201

    dup = client.post(
        "/families",
        json={"name": "어머니2", "phone": "01000000005", "consent": True},
    )
    assert dup.status_code == 409

    # 철회 후 번호가 삭제되면 재등록 허용
    assert client.post(f"/families/{first.json()['id']}/revoke").status_code == 200
    re_reg = client.post(
        "/families",
        json={"name": "어머니", "phone": "010-0000-0005", "consent": True},
    )
    assert re_reg.status_code == 201


def test_unknown_family_id_returns_404(tmp_path: Path) -> None:
    client, _ = make_client(tmp_path)

    assert client.get("/families/999/consent").status_code == 404
    assert (
        client.post("/families/999/consent", json={"phone": "010-0000-0001", "consent": True}).status_code
        == 404
    )
    assert client.post("/families/999/revoke").status_code == 404


def test_notifications_list_order_and_limit(tmp_path: Path) -> None:
    """발송 기록 조회가 최신순으로 나오고 limit가 적용된다."""
    client, _ = make_client(tmp_path)

    client.post("/families", json={"name": "어머니", "phone": "010-0000-0001", "consent": True})
    client.post("/notify", json={"direction": "to_hospital"})
    client.post("/notify", json={"direction": "to_home"})

    all_logs = client.get("/notifications").json()
    assert all_logs["total"] == 2
    assert all_logs["items"][0]["direction"] == "to_home"
    assert all_logs["items"][1]["direction"] == "to_hospital"

    limited = client.get("/notifications?limit=1").json()
    assert limited["total"] == 1
    assert limited["items"][0]["direction"] == "to_home"


def test_list_families_masks_phone_and_never_exposes_raw_number(tmp_path: Path) -> None:
    """GET /families는 등록된 가족 목록을 최신순으로 주되 원문 전화번호를 절대 노출하지 않는다."""
    client, _ = make_client(tmp_path)

    # 초기 빈 목록
    empty = client.get("/families")
    assert empty.status_code == 200
    assert empty.json() == []

    # 동의 가족, 미동의 가족, 철회 가족 등록
    f1 = client.post(
        "/families",
        json={"name": "둘째 딸", "phone": "010-0000-0001", "consent": True},
    ).json()
    f2 = client.post("/families", json={"name": "이웃", "consent": False}).json()
    f3 = client.post(
        "/families",
        json={"name": "큰아들", "phone": "010-0000-0002", "consent": True},
    ).json()
    assert client.post(f"/families/{f3['id']}/revoke").status_code == 200

    res = client.get("/families")
    assert res.status_code == 200
    raw_text = res.text

    # 원문 전화번호는 응답 문자열 어디에도 나오면 안 됨
    assert "010-0000-0001" not in raw_text
    assert "01000000001" not in raw_text
    assert "010-0000-0002" not in raw_text
    assert "01000000002" not in raw_text

    items = res.json()
    assert len(items) == 3
    # 최신 등록순(id 내림차순)
    assert [item["id"] for item in items] == [f3["id"], f2["id"], f1["id"]]

    by_id = {item["id"]: item for item in items}
    assert by_id[f1["id"]]["status"] == "consented"
    assert by_id[f1["id"]]["phone_stored"] is True
    assert by_id[f1["id"]]["masked_phone"] == "010-****-0001"
    assert "phone" not in by_id[f1["id"]]

    assert by_id[f2["id"]]["status"] == "pending"
    assert by_id[f2["id"]]["phone_stored"] is False
    assert by_id[f2["id"]]["masked_phone"] is None

    assert by_id[f3["id"]]["status"] == "revoked"
    assert by_id[f3["id"]]["phone_stored"] is False
    assert by_id[f3["id"]]["masked_phone"] is None


def test_easy_web_ui_root_and_docs_backlink(tmp_path: Path) -> None:
    """GET /은 닐슨 10원칙 한글 체험 화면을 외부 CDN 없이 제공하고, /docs는 /로 가는 링크를 포함한다."""
    client, _ = make_client(tmp_path)

    res_root = client.get("/")
    assert res_root.status_code == 200
    assert "text/html" in res_root.headers["content-type"]
    html = res_root.text
    for expected in (
        "병원택시 가족 알림 체험관",
        "1분 따라 해 보기",
        "가족 등록·동의 관리",
        "할머니 택시 호출 시험",
        "병원 갈 때 택시 부르기",
        "집에 올 때 택시 부르기",
        "보낸 가짜 알림 기록",
        "할머니 폰 연락처 수첩 차단(422) 직접 시험해 보기",
        "btn-theme-toggle",
        "다크 모드",
        "data-theme",
        "/docs",
    ):
        assert expected in html
    # 외부 CDN에 의존하지 않고 오프라인에서도 즉시 렌더링되어야 함
    assert "cdn.jsdelivr.net" not in html
    assert "fonts.googleapis.com" not in html

    res_docs = client.get("/docs")
    assert res_docs.status_code == 200
    assert 'href="/"' in res_docs.text
    assert "쉬운 체험 화면 열기" in res_docs.text
