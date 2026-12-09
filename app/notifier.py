"""모의 문자 발송기 (무료 버전 — 실제 외부 문자 발송 없음).

나중에 유료 SMS 연동을 붙일 때는 이 파일에 실제 발송 클래스를 추가해 교체하면 된다.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from app.models import DIRECTION_LABELS


@dataclass(frozen=True)
class DeliveryResult:
    channel: str
    status: str
    message: str


class Notifier(Protocol):
    def send(
        self,
        *,
        family_name: str,
        phone: str,
        direction: str,
        caller_note: str | None = None,
    ) -> DeliveryResult: ...


def build_alert_message(direction: str, caller_note: str | None = None) -> str:
    """가족에게 보낼 알림 문구를 만든다."""
    label = DIRECTION_LABELS[direction]
    base = f"[병원택시 알림] 할머니께서 '{label}' 택시를 호출하셨습니다."
    if caller_note:
        return f"{base} ({caller_note})"
    return base


class MockNotifier:
    """실제 문자를 보내지 않고 모의 발송 결과만 돌려주는 무료 발송기."""

    def send(
        self,
        *,
        family_name: str,
        phone: str,
        direction: str,
        caller_note: str | None = None,
    ) -> DeliveryResult:
        # 실제 외부 호출이나 요금 발생 없이 모의 발송 결과만 생성한다.
        _ = (family_name, phone)
        message = build_alert_message(direction, caller_note)
        return DeliveryResult(
            channel="mock_sms",
            status="simulated",
            message=message,
        )
