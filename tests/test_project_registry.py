from app.projects import ProjectRegistry

def test_project_registry():
    pr = ProjectRegistry()
    projects = pr.list()
    assert any(p.id == "draven-finance" for p in projects)
