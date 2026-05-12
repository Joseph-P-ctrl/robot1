import json

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.config import PROFILES_PATH, settings
from backend.app.core.models import UserProfile
from shared.schemas import ProfileSettings


class ProfileService:
    def __init__(self, db: Session):
        self.db = db

    def get_or_create_profile(self, profile_id: str) -> ProfileSettings:
        stmt = select(UserProfile).where(UserProfile.profile_id == profile_id)
        model = self.db.scalar(stmt)
        if model is None:
            model = UserProfile(
                profile_id=profile_id,
                assistant_name=settings.assistant_default_name,
                preferences_json="{}",
            )
            self.db.add(model)
            self.db.commit()
            self.db.refresh(model)
        profile_dir = PROFILES_PATH / profile_id
        profile_dir.mkdir(parents=True, exist_ok=True)
        preferences = json.loads(model.preferences_json or "{}")
        return ProfileSettings(
            profile_id=model.profile_id,
            assistant_name=model.assistant_name,
            preferences=preferences,
        )

    def update_profile(self, data: ProfileSettings) -> ProfileSettings:
        stmt = select(UserProfile).where(UserProfile.profile_id == data.profile_id)
        model = self.db.scalar(stmt)
        if model is None:
            model = UserProfile(profile_id=data.profile_id)
            self.db.add(model)

        model.assistant_name = data.assistant_name
        model.preferences_json = json.dumps(data.preferences)
        self.db.commit()
        return data
