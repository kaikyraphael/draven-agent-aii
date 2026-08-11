from .registry import ModelRegistry
from ..core.types import ModelDescriptor

class ModelRouter:
    def __init__(self, registry: ModelRegistry):
        self.registry = registry

    def route(self, task_type: str, complexity: int = 1, cost_preference: str = "free") -> ModelDescriptor:
        candidates = [m for m in self.registry.list_models()]
        for tier in ("free", "local", "low_cost"):
            for m in candidates:
                if m.cost_tier == tier:
                    return m
        return candidates[0] if candidates else None
