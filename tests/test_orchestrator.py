from app.orchestrator import Orchestrator

def test_orchestrator_flow():
    orch = Orchestrator()
    report = orch.submit_request("draven-finance", "Crie um plano para adicionar controle de cartão ao Draven Finance")
    assert "plan" in report
    assert len(report["plan"]) > 0
    assert "tasks" in report
    assert all("status" in t for t in report["tasks"]) 
