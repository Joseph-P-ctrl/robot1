from typing import Protocol


class AIProvider(Protocol):
    def generate(self, user_text: str, memory: list[str]) -> str:
        ...


class LocalRuleBasedProvider:
    def generate(self, user_text: str, memory: list[str]) -> str:
        return f"Entendido. Recibi: {user_text}"


class AIService:
    def __init__(self, provider: AIProvider | None = None):
        self.provider = provider or LocalRuleBasedProvider()

    def generate_reply(self, user_text: str, memory: list[str]) -> str:
        return self.provider.generate(user_text, memory)
