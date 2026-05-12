class AutoUpdaterService:
    def check_for_updates(self) -> dict:
        # TODO: Integrate with signed release channel (GitHub Releases/S3).
        return {"available": False, "version": "0.1.0", "notes": "MVP updater placeholder"}

    def apply_update(self) -> str:
        return "Auto update is not enabled yet."
