import os
import sqlite3
from datetime import datetime, timezone

DB_PATH = os.getenv("DB_PATH", "aegisai.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS scan_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                channel TEXT NOT NULL,
                risk TEXT NOT NULL,
                signals TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def log_scan(channel: str, risk: str, signals: list[str]) -> int:
    created_at = datetime.now(timezone.utc).isoformat()
    signals_str = ",".join(signals) if signals else "none"
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO scan_events (channel, risk, signals, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (channel, risk, signals_str, created_at),
        )
        conn.commit()
        return int(cursor.lastrowid)


def get_recent_scans(limit: int = 20) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, channel, risk, signals, created_at
            FROM scan_events
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]
