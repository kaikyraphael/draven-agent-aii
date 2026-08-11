from .base import BaseAgent
from ..core.types import Task, TaskResult, ExecutionContext

class TesterAgent(BaseAgent):
    name = "TesterAgent"

    def perform(self, task: Task, ctx: ExecutionContext) -> TaskResult:
        if "fail" in (task.title or "").lower():
            return TaskResult(success=False, output="1 failed test", errors="Test failure")
        return TaskResult(success=True, output="All tests passed")
