from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.models import ConversationMessage


class MemoryService:
    def __init__(self, db: Session):
        self.db = db

    def add_message(self, profile_id: str, role: str, text: str) -> None:
        msg = ConversationMessage(profile_id=profile_id, role=role, text=text)
        self.db.add(msg)
        self.db.commit()

    def get_recent(self, profile_id: str, limit: int = 10) -> list[ConversationMessage]:
        stmt = (
            select(ConversationMessage)
            .where(ConversationMessage.profile_id == profile_id)
            .order_by(ConversationMessage.created_at.desc())
            .limit(limit)
        )
        return list(self.db.scalars(stmt).all())
