import sqlite3
import json
import os
from typing import Optional
from .core.types import Task, TaskResult

DB_PATH = os.getenv("DRAVEN_DB", "./draven_mvp.sqlite3")

class TaskManager:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._ensure_db()

    def _conn(self):
        return sqlite3.connect(self.db_path)

    def _ensure_db(self):
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                title TEXT,
                description TEXT,
                agent TEXT,
                model TEXT,
                status TEXT,
                created_at TEXT,
                started_at TEXT,
                completed_at TEXT,
                result TEXT,
                error TEXT
            )
        """)
        conn.commit()
        conn.close()

    def create_task(self, task: Task):
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO tasks (id, project_id, title, description, agent, model, status, created_at, started_at, completed_at, result, error)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (task.id, task.project_id, task.title, task.description or "", task.agent or "", task.model or "", task.status.value if hasattr(task.status, 'value') else str(task.status), task.created_at, task.started_at, task.completed_at, json.dumps(task.result.dict() if task.result else {}) if task.result else None, task.error))
        conn.commit()
        conn.close()

    def update_task(self, task: Task):
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("""
            UPDATE tasks SET status=?, started_at=?, completed_at=?, result=?, error=? WHERE id=?
        """, (task.status.value if hasattr(task.status, 'value') else str(task.status), task.started_at, task.completed_at, json.dumps(task.result.dict() if task.result else {}) if task.result else None, task.error, task.id))
        conn.commit()
        conn.close()

    def get(self, task_id: str) -> Optional[Task]:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("SELECT id, project_id, title, description, agent, model, status, created_at, started_at, completed_at, result, error FROM tasks WHERE id=?", (task_id,))
        row = cur.fetchone()
        conn.close()
        if not row:
            return None
        import json as _json
        result = None
        if row[10]:
            try:
                result = TaskResult(**_json.loads(row[10]))
            except Exception:
                result = None
        from .core.types import Task as _Task
        # pydantic will coerce status
        return _Task(id=row[0], project_id=row[1], title=row[2], description=row[3], agent=row[4] or None, model=row[5] or None, status=row[6], created_at=row[7], started_at=row[8], completed_at=row[9], result=result, error=row[11])
