import os
import sqlite3
import uuid
from datetime import datetime


DATABASE_PATH = os.getenv("DATABASE_URL", "sqlite:///./keys.db").replace("sqlite:///", "")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS api_keys (
            id TEXT PRIMARY KEY,
            api_key TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL,
            name TEXT NOT NULL,
            affiliation TEXT NOT NULL,
            intended_use TEXT NOT NULL,
            created_at TEXT NOT NULL,
            is_active INTEGER DEFAULT 1
        )
    """)
    conn.commit()
    conn.close()


def create_api_key(email: str, name: str, affiliation: str, intended_use: str) -> dict:
    api_key = f"mhopen-{uuid.uuid4().hex}"
    key_id = str(uuid.uuid4())
    created_at = datetime.utcnow().isoformat()

    conn = get_connection()
    conn.execute(
        "INSERT INTO api_keys (id, api_key, email, name, affiliation, intended_use, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (key_id, api_key, email, name, affiliation, intended_use, created_at),
    )
    conn.commit()
    conn.close()

    return {
        "api_key": api_key,
        "email": email,
        "name": name,
    }


def validate_api_key(api_key: str) -> bool:
    conn = get_connection()
    row = conn.execute(
        "SELECT is_active FROM api_keys WHERE api_key = ?", (api_key,)
    ).fetchone()
    conn.close()
    if row is None:
        return False
    return row["is_active"] == 1
