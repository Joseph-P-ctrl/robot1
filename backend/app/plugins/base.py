from typing import Protocol


class CommandPlugin(Protocol):
    name: str

    def can_handle(self, text: str) -> bool:
        ...

    def handle(self, text: str) -> dict:
        ...
