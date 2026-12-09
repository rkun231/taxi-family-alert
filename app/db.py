"""SQLite 저장소.

핵심 개인정보 규칙:
1. 가족 전화번호는 알림 수신에 동의(consented)한 동안만 저장한다.
2. 미동의 등록(pending)에서는 phone을 NULL로 둔다.
3. 동의 철회(revoked) 시 phone을 즉시 NULL로 지운다.
4. 발송 기록(notification_logs)에는 가려진 번호(masked_phone)만 저장한다.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

KST = timezone(timedelta(hours=9))


def now_kst_iso() -> str:
    return datetime.now(KST).isoformat(timespec="seconds")


class FamilyNotFoundError(Exception):
    """요청한 가족 ID가 DB에 없을 때 발생."""


class DuplicatePhoneError(Exception):
    """이미 동의 중인 다른 가족이 같은 번호를 쓰고 있을 때 발생."""


class AlertDatabase:
    def __init__(self, db_path: Path, *, auto_init: bool = False) -> None:
        self.db_path = Path(db_path)
        self._initialized = False
        if auto_init:
            self.init_db()

    def _connect(self) -> sqlite3.Connection:
        if not self._initialized:
            self.init_db()
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def init_db(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        try:
            conn.row_factory = sqlite3.Row
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS families (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT,
                    status TEXT NOT NULL CHECK (status IN ('pending', 'consented', 'revoked')),
                    consented INTEGER NOT NULL CHECK (consented IN (0, 1)),
                    created_at TEXT NOT NULL,
                    consented_at TEXT,
                    revoked_at TEXT
                );

                CREATE TABLE IF NOT EXISTS notification_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    family_id INTEGER NOT NULL,
                    family_name TEXT NOT NULL,
                    masked_phone TEXT NOT NULL,
                    direction TEXT NOT NULL CHECK (direction IN ('to_hospital', 'to_home')),
                    direction_label TEXT NOT NULL,
                    message TEXT NOT NULL,
                    channel TEXT NOT NULL,
                    status TEXT NOT NULL,
                    sent_at TEXT NOT NULL,
                    FOREIGN KEY (family_id) REFERENCES families(id)
                );
                """
            )
            conn.commit()
        finally:
            conn.close()
        self._initialized = True

    def _assert_phone_available(
        self, conn: sqlite3.Connection, phone: str, *, exclude_id: int | None = None
    ) -> None:
        if exclude_id is None:
            row = conn.execute(
                "SELECT id FROM families WHERE status = 'consented' AND phone = ?",
                (phone,),
            ).fetchone()
        else:
            row = conn.execute(
                "SELECT id FROM families WHERE status = 'consented' AND phone = ? AND id != ?",
                (phone, exclude_id),
            ).fetchone()
        if row is not None:
            raise DuplicatePhoneError(
                "이미 알림을 받기로 동의한 전화번호입니다. 다른 번호를 넣거나 기존 동의를 먼저 취소해 주세요."
            )

    def register_family(self, *, name: str, phone: str | None, consent: bool) -> dict[str, Any]:
        ts = now_kst_iso()
        stored_phone = phone if consent else None
        status = "consented" if consent else "pending"
        consented_flag = 1 if consent else 0
        consented_at = ts if consent else None

        with self._connect() as conn:
            if consent and stored_phone:
                self._assert_phone_available(conn, stored_phone)
            cur = conn.execute(
                """
                INSERT INTO families (name, phone, status, consented, created_at, consented_at, revoked_at)
                VALUES (?, ?, ?, ?, ?, ?, NULL)
                """,
                (name, stored_phone, status, consented_flag, ts, consented_at),
            )
            family_id = cur.lastrowid
            row = conn.execute("SELECT * FROM families WHERE id = ?", (family_id,)).fetchone()
            return dict(row)

    def get_family(self, family_id: int) -> dict[str, Any]:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM families WHERE id = ?", (family_id,)).fetchone()
            if row is None:
                raise FamilyNotFoundError(
                    f"{family_id}번 가족을 찾을 수 없습니다. 먼저 '가족 등록하기'에서 받은 가족 번호(id)를 확인해 주세요."
                )
            return dict(row)

    def confirm_consent(self, family_id: int, *, phone: str) -> dict[str, Any]:
        ts = now_kst_iso()
        with self._connect() as conn:
            existing = conn.execute("SELECT * FROM families WHERE id = ?", (family_id,)).fetchone()
            if existing is None:
                raise FamilyNotFoundError(
                    f"{family_id}번 가족을 찾을 수 없습니다. 먼저 '가족 등록하기'에서 받은 가족 번호(id)를 확인해 주세요."
                )
            self._assert_phone_available(conn, phone, exclude_id=family_id)
            conn.execute(
                """
                UPDATE families
                SET phone = ?, status = 'consented', consented = 1, consented_at = ?, revoked_at = NULL
                WHERE id = ?
                """,
                (phone, ts, family_id),
            )
            row = conn.execute("SELECT * FROM families WHERE id = ?", (family_id,)).fetchone()
            return dict(row)

    def revoke_consent(self, family_id: int) -> dict[str, Any]:
        ts = now_kst_iso()
        with self._connect() as conn:
            existing = conn.execute("SELECT * FROM families WHERE id = ?", (family_id,)).fetchone()
            if existing is None:
                raise FamilyNotFoundError(
                    f"{family_id}번 가족을 찾을 수 없습니다. 먼저 '가족 등록하기'에서 받은 가족 번호(id)를 확인해 주세요."
                )
            # 철회 즉시 서버에 저장돼 있던 전화번호를 NULL로 삭제한다.
            conn.execute(
                """
                UPDATE families
                SET phone = NULL, status = 'revoked', consented = 0, revoked_at = ?
                WHERE id = ?
                """,
                (ts, family_id),
            )
            row = conn.execute("SELECT * FROM families WHERE id = ?", (family_id,)).fetchone()
            return dict(row)

    def list_families(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM families
                ORDER BY id DESC
                """
            ).fetchall()
            return [dict(r) for r in rows]

    def list_consented_families(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM families
                WHERE status = 'consented' AND consented = 1 AND phone IS NOT NULL
                ORDER BY id ASC
                """
            ).fetchall()
            return [dict(r) for r in rows]

    def save_notification_log(
        self,
        *,
        family_id: int,
        family_name: str,
        masked_phone: str,
        direction: str,
        direction_label: str,
        message: str,
        channel: str,
        status: str,
    ) -> dict[str, Any]:
        ts = now_kst_iso()
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO notification_logs (
                    family_id, family_name, masked_phone, direction,
                    direction_label, message, channel, status, sent_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    family_id,
                    family_name,
                    masked_phone,
                    direction,
                    direction_label,
                    message,
                    channel,
                    status,
                    ts,
                ),
            )
            log_id = cur.lastrowid
            row = conn.execute("SELECT * FROM notification_logs WHERE id = ?", (log_id,)).fetchone()
            return dict(row)

    def list_notification_logs(self, limit: int = 50) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM notification_logs
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]
