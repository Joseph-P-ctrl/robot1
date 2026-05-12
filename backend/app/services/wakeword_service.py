class WakeWordService:
    WAKE_PHRASE = "hola flor de maria"

    def is_wake_phrase(self, text: str) -> bool:
        return text.strip().lower() == self.WAKE_PHRASE

    def listen_continuously(self) -> None:
        # TODO: Connect to local wake-word detector (e.g. openWakeWord/Vosk).
        pass
