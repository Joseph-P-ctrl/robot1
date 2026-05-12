from typing import Protocol


class STTProvider(Protocol):
    def transcribe(self, audio_bytes: bytes) -> str:
        ...


class LocalMockSTTProvider:
    def transcribe(self, audio_bytes: bytes) -> str:
        return "[transcripcion local pendiente]"
