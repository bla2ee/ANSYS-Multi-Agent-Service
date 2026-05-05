import os
import sqlite3
from typing import Dict, Optional, List
from app.config import settings


def init_db():
    os.makedirs(os.path.dirname(settings.sqlite_path), exist_ok=True)
    with sqlite3.connect(settings.sqlite_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                case_id TEXT,
                content TEXT,
                metadata TEXT
            )
            """
        )
        conn.commit()


def add_document(case_id: str, content: str, metadata: Optional[Dict[str, str]] = None):
    meta_str = str(metadata or {})
    with sqlite3.connect(settings.sqlite_path) as conn:
        conn.execute(
            "INSERT INTO documents (case_id, content, metadata) VALUES (?, ?, ?)",
            (case_id, content, meta_str),
        )
        conn.commit()


def list_documents() -> List[Dict[str, str]]:
    with sqlite3.connect(settings.sqlite_path) as conn:
        rows = conn.execute("SELECT id, case_id, content, metadata FROM documents").fetchall()
    return [{"id": r[0], "case_id": r[1], "content": r[2], "metadata": r[3]} for r in rows]
