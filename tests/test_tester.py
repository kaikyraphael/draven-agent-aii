from app.agents.tester import TesterAgent
from app.core.types import Task, Project, ExecutionContext

def test_tester_agent():
    ag = TesterAgent()
    proj = Project(id="draven-finance", name="Draven Finance")
    task = Task(project_id=proj.id, title="criar testes")
    ctx = ExecutionContext(request_id="r1", project=proj)
    res = ag.perform(task, ctx)
    assert res.success
