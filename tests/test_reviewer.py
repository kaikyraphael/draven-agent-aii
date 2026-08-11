from app.agents.reviewer import ReviewerAgent
from app.core.types import Task, Project, ExecutionContext, TaskResult

def test_reviewer_agent():
    ag = ReviewerAgent()
    proj = Project(id="draven-finance", name="Draven Finance")
    task = Task(project_id=proj.id, title="revisar implementação")
    task.metadata["previous_result"] = {"success": True}
    ctx = ExecutionContext(request_id="r1", project=proj)
    res = ag.perform(task, ctx)
    assert res.success
