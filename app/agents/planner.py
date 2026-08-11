from .base import BaseAgent
from ..core.types import Task, TaskResult, ExecutionContext

class PlannerAgent(BaseAgent):
    name = "PlannerAgent"

    def perform(self, task: Task, ctx: ExecutionContext) -> TaskResult:
        return TaskResult(success=True, output=f"Planner performed: {task.title}")
