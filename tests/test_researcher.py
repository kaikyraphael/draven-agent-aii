from app.agents.researcher import ResearcherAgent
from app.core.types import Task, Project, ExecutionContext

def test_researcher_agent():
    ag = ResearcherAgent()
    proj = Project(id="draven-finance", name="Draven Finance")
    task = Task(project_id=proj.id, title="analisar arquitetura existente")
    ctx = ExecutionContext(request_id="r1", project=proj)
    res = ag.perform(task, ctx)
    assert res.success
