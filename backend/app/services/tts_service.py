from typing import Protocol


class TTSProvider(Protocol):
    def synthesize(self, text: str) -> bytes:
        ...


class LocalMockTTSProvider:
    def synthesize(self, text: str) -> bytes:
        return text.encode("utf-8")
