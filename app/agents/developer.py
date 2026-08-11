from .base import BaseAgent
from ..core.types import Task, TaskResult, ExecutionContext

class DeveloperAgent(BaseAgent):
    name = "DeveloperAgent"

    def perform(self, task: Task, ctx: ExecutionContext) -> TaskResult:
        patch = f"Simulated code changes for '{task.title}' in project {ctx.project.id}."
        return TaskResult(success=True, output=patch)
