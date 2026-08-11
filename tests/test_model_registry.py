from app.models.registry import ModelRegistry
from app.models.mock_provider import MockModelProvider
from app.core.types import ModelDescriptor

def test_model_registry():
    mr = ModelRegistry()
    p = MockModelProvider()
    mr.register_provider(p)
    md = ModelDescriptor(id="m1", name="m1", provider=p.id, cost_tier="free")
    mr.register_model(md)
    assert mr.get_model("m1").id == "m1"
