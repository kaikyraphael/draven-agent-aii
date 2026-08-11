from .base import BaseAgent
from ..core.types import Task, TaskResult, ExecutionContext

class ResearcherAgent(BaseAgent):
    name = "ResearcherAgent"

    def perform(self, task: Task, ctx: ExecutionContext) -> TaskResult:
        proj = ctx.project
        summary = f"Research summary for project {proj.id}: mock research done. Task: {task.title}"
        return TaskResult(success=True, output=summary)
