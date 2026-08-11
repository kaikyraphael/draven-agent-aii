import sqlite3
import os
from typing import List, Dict, Any

DB_PATH = os.getenv("DRAVEN_DB", "./draven_mvp.sqlite3")

class MemoryManager:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._ensure_db()

    def _conn(self):
        return sqlite3.connect(self.db_path)

    def _ensure_db(self):
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                namespace TEXT,
                content TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()

    def add(self, namespace: str, content: str):
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO memories (namespace, content) VALUES (?, ?)", (namespace, content))
        conn.commit()
        conn.close()

    def query(self, namespace: str, limit: int = 10) -> List[Dict[str, Any]]:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("SELECT id, content, created_at FROM memories WHERE namespace=? ORDER BY id DESC LIMIT ?", (namespace, limit))
        rows = cur.fetchall()
        conn.close()
        return [{"id": r[0], "content": r[1], "created_at": r[2]} for r in rows]
