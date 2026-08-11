from app.agents.developer import DeveloperAgent
from app.core.types import Task, Project, ExecutionContext

def test_developer_agent():
    ag = DeveloperAgent()
    proj = Project(id="draven-finance", name="Draven Finance")
    task = Task(project_id=proj.id, title="criar modelo de cartão")
    ctx = ExecutionContext(request_id="r1", project=proj)
    res = ag.perform(task, ctx)
    assert res.success
