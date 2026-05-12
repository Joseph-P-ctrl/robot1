class WebActionsPlugin:
    name = "web_actions"

    def can_handle(self, text: str) -> bool:
        return "youtube" in text.lower() and "musica" in text.lower()

    def handle(self, text: str) -> dict:
        return {
            "reply": "Plugin detecto solicitud de musica en YouTube.",
            "action": "plugin:web_actions",
            "data": {"text": text},
        }


plugin = WebActionsPlugin()
