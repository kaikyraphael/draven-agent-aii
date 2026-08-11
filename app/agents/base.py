from ..core.protocols import AgentProtocol
from ..core.types import Task, TaskResult, ExecutionContext

class BaseAgent(AgentProtocol):
    name = "BaseAgent"

    def perform(self, task: Task, ctx: ExecutionContext) -> TaskResult:
        raise NotImplementedError()
