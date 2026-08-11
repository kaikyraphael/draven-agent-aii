from app.memory import MemoryManager
import os

def test_memory_add_and_query(tmp_path):
    db = tmp_path / "mem.sqlite3"
    mm = MemoryManager(str(db))
    mm.add("testns", "hello world")
    rows = mm.query("testns")
    assert len(rows) >= 1
    assert "hello world" in rows[0]["content"] or "hello world" in rows[0]["content"]
