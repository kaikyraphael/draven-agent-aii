from __future__ import annotations
from typing import Protocol
from ..core.types import Task, TaskResult, ExecutionContext, ModelDescriptor

class AgentProtocol(Protocol):
    name: str

    def perform(self, task: Task, ctx: ExecutionContext) -> TaskResult:
        ...

class ModelProviderProtocol(Protocol):
    id: str

    def infer(self, prompt: str, max_tokens: int = 200) -> str:
        ...

    def estimate_cost(self, prompt: str, max_tokens: int = 200) -> float:
        ...
