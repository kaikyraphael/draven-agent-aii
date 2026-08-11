from app.models.router import ModelRouter
from app.models.registry import ModelRegistry
from app.models.mock_provider import MockModelProvider
from app.core.types import ModelDescriptor

def test_model_router():
    mr = ModelRegistry()
    p = MockModelProvider()
    mr.register_provider(p)
    md = ModelDescriptor(id="mock-free-model", name="mock", provider=p.id, cost_tier="free")
    mr.register_model(md)
    router = ModelRouter(mr)
    chosen = router.route("generic")
    assert chosen.id == "mock-free-model"
