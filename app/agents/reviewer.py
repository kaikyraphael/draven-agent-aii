from .base import BaseAgent
from ..core.types import Task, TaskResult, ExecutionContext

class ReviewerAgent(BaseAgent):
    name = "ReviewerAgent"

    def perform(self, task: Task, ctx: ExecutionContext) -> TaskResult:
        prior = task.metadata.get("previous_result")
        if prior and isinstance(prior, dict):
            if prior.get("success"):
                return TaskResult(success=True, output="Review approved")
            else:
                return TaskResult(success=False, output="Review found issues", errors="Issues detected")
        return TaskResult(success=True, output="Review performed (no prior results)")
