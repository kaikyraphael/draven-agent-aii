from ..core.protocols import ModelProviderProtocol
import hashlib

class MockModelProvider(ModelProviderProtocol):
    def __init__(self, id: str = "mock-free-model"):
        self.id = id

    def infer(self, prompt: str, max_tokens: int = 200) -> str:
        h = hashlib.sha1(prompt.encode()).hexdigest()[:8]
        return f"[MOCK_INFER:{self.id}] prompt_len={len(prompt)} hash={h} summary=Simulated result for '{prompt[:60]}...'"

    def estimate_cost(self, prompt: str, max_tokens: int = 200) -> float:
        return 0.0
