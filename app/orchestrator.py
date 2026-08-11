from .projects import ProjectRegistry
from .planner import PlannerAgent
from .tasks import TaskManager
from .memory import MemoryManager
from .models.registry import ModelRegistry
from .models.router import ModelRouter
from .models.mock_provider import MockModelProvider
from .agents.researcher import ResearcherAgent
from .agents.developer import DeveloperAgent
from .agents.tester import TesterAgent
from .agents.reviewer import ReviewerAgent
from .budget import BudgetManager
from .core.types import ExecutionContext

from typing import Dict, Any

class Orchestrator:
    def __init__(self):
        self.projects = ProjectRegistry()
        self.memory = MemoryManager()
        self.tasks = TaskManager()
        self.planner = PlannerAgent()
        self.budget = BudgetManager()
        # models
        self.model_registry = ModelRegistry()
        self._init_models()
        self.model_router = ModelRouter(self.model_registry)
        # agents
        self.agent_map = {
            "ResearcherAgent": ResearcherAgent(),
            "DeveloperAgent": DeveloperAgent(),
            "TesterAgent": TesterAgent(),
            "ReviewerAgent": ReviewerAgent(),
        }
        self.requests: Dict[str, Dict[str, Any]] = {}

    def _init_models(self):
        mock = MockModelProvider()
        self.model_registry.register_provider(mock)
        from .core.types import ModelDescriptor
        self.model_registry.register_model(ModelDescriptor(id="mock-free-model", name="Mock Free Model", provider=mock.id, cost_tier="free"))

    def submit_request(self, project_id: str, prompt: str, user_id: str | None = None) -> Dict[str, Any]:
        import uuid
        req_id = str(uuid.uuid4())
        project = self.projects.get(project_id)
        ctx = ExecutionContext(request_id=req_id, project=project, user_id=user_id, env={})
        plan_tasks = self.planner.plan(project, prompt)
        results = []
        for t in plan_tasks:
            t.agent = t.agent or "DeveloperAgent"
            self.tasks.create_task(t)
            model_desc = self.model_router.route(task_type="generic")
            t.model = model_desc.id
            est_cost = 0.0
            if not self.budget.can_execute(est_cost):
                t.status = "blocked"
                t.error = "Budget exceeded"
                self.tasks.update_task(t)
                results.append({"task_id": t.id, "status": "blocked"})
                continue
            agent = self.agent_map.get(t.agent)
            if not agent:
                t.status = "failed"
                t.error = f"Unknown agent {t.agent}"
                self.tasks.update_task(t)
                results.append({"task_id": t.id, "status": "failed", "error": t.error})
                continue
            t.started_at = __import__('datetime').datetime.utcnow().isoformat() + "Z"
            t.status = "running"
            self.tasks.update_task(t)
            res = agent.perform(t, ctx)
            t.completed_at = __import__('datetime').datetime.utcnow().isoformat() + "Z"
            t.result = res
            t.status = "completed" if res.success else "failed"
            t.metadata["previous_result"] = res.dict()
            self.tasks.update_task(t)
            results.append({"task_id": t.id, "status": t.status, "output": res.output, "errors": res.errors})
            self.memory.add(project.memory_namespace or project.id, f"Task {t.title}: {res.output}")
        report = {
            "request_id": req_id,
            "project_id": project_id,
            "prompt": prompt,
            "plan": [{"title": t.title, "description": t.description, "agent": t.agent, "model": t.model} for t in plan_tasks],
            "tasks": results,
        }
        self.requests[req_id] = report
        return report

    def get_request(self, request_id: str):
        return self.requests.get(request_id)
