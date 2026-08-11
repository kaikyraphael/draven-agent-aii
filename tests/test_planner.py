from app.planner import PlannerAgent
from app.projects import ProjectRegistry

def test_planner_tasks():
    pr = ProjectRegistry()
    p = pr.get("draven-finance")
    planner = PlannerAgent()
    tasks = planner.plan(p, "Adicionar controle de cartão")
    assert len(tasks) >= 3
    titles = [t.title for t in tasks]
    assert "criar modelo de cartão" in titles
