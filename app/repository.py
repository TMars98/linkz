"""Repository layer — all SQLite data access for Link records."""

from datetime import datetime, timezone
from typing import Optional

from .db import get_connection, init_db
from .models import Link


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class LinkRepository:
    def __init__(self, db_path: str):
        self.db_path = db_path

    def init(self) -> None:
        init_db(self.db_path)

    @staticmethod
    def _row_to_link(row) -> Optional[Link]:
        if row is None:
            return None
        return Link(
            id=row["id"],
            code=row["code"],
            long_url=row["long_url"],
            visit_count=row["visit_count"],
            created_at=row["created_at"],
        )

    def add(self, code: str, long_url: str) -> Link:
        created_at = _utc_now_iso()
        conn = get_connection(self.db_path)
        try:
            cur = conn.execute(
                "INSERT INTO links (code, long_url, visit_count, created_at) "
                "VALUES (?, ?, 0, ?)",
                (code, long_url, created_at),
            )
            conn.commit()
            return Link(
                id=cur.lastrowid,
                code=code,
                long_url=long_url,
                visit_count=0,
                created_at=created_at,
            )
        finally:
            conn.close()

    def find_by_code(self, code: str) -> Optional[Link]:
        conn = get_connection(self.db_path)
        try:
            row = conn.execute(
                "SELECT * FROM links WHERE code = ?", (code,)
            ).fetchone()
            return self._row_to_link(row)
        finally:
            conn.close()

    def find_by_long_url(self, long_url: str) -> Optional[Link]:
        """Exact-match lookup used for duplicate detection (BR-3)."""
        conn = get_connection(self.db_path)
        try:
            row = conn.execute(
                "SELECT * FROM links WHERE long_url = ?", (long_url,)
            ).fetchone()
            return self._row_to_link(row)
        finally:
            conn.close()

    def code_exists(self, code: str) -> bool:
        conn = get_connection(self.db_path)
        try:
            row = conn.execute(
                "SELECT 1 FROM links WHERE code = ?", (code,)
            ).fetchone()
            return row is not None
        finally:
            conn.close()

    def increment_visits(self, code: str) -> None:
        conn = get_connection(self.db_path)
        try:
            conn.execute(
                "UPDATE links SET visit_count = visit_count + 1 WHERE code = ?",
                (code,),
            )
            conn.commit()
        finally:
            conn.close()
