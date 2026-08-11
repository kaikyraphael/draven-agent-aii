from typing import Dict, List
from ..core.types import ModelDescriptor
from ..core.protocols import ModelProviderProtocol

class ModelRegistry:
    def __init__(self):
        self._providers: Dict[str, ModelProviderProtocol] = {}
        self._models: Dict[str, ModelDescriptor] = {}

    def register_provider(self, provider: ModelProviderProtocol):
        self._providers[provider.id] = provider

    def register_model(self, descriptor: ModelDescriptor):
        self._models[descriptor.id] = descriptor

    def get_model(self, model_id: str) -> ModelDescriptor:
        return self._models[model_id]

    def list_models(self) -> List[ModelDescriptor]:
        return list(self._models.values())

    def get_provider(self, provider_id: str) -> ModelProviderProtocol:
        return self._providers[provider_id]
