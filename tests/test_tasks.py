from app.tasks import TaskManager
from app.core.types import Task
import tempfile

def test_task_crud(tmp_path):
    db = tmp_path / "tasks.sqlite3"
    tm = TaskManager(str(db))
    t = Task(project_id="draven-finance", title="t1")
    tm.create_task(t)
    fetched = tm.get(t.id)
    assert fetched is not None
    assert fetched.id == t.id
