class CloudSyncService:
    def sync(self, profile_id: str) -> str:
        # TODO: Implement optional providers (AWS/Supabase). Firebase deferred by request.
        return f"Cloud sync disabled in MVP for profile {profile_id}."
