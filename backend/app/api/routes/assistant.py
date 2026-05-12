from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.core.database import get_db
from backend.app.services.ai_service import AIService
from backend.app.services.command_engine import CommandEngine
from backend.app.services.memory_service import MemoryService
from backend.app.services.profile_service import ProfileService
from shared.schemas import CommandRequest, CommandResponse


router = APIRouter(prefix="/api/v1/assistant", tags=["assistant"])
engine = CommandEngine()
ai_service = AIService()


@router.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "Flor de Maria Assistant"}


@router.post("/command", response_model=CommandResponse)
def command(payload: CommandRequest, db: Session = Depends(get_db)) -> CommandResponse:
    memory = MemoryService(db)
    profiles = ProfileService(db)

    profile = profiles.get_or_create_profile(payload.profile_id)

    command_result = engine.process(payload.text)

    history = [m.text for m in memory.get_recent(payload.profile_id, limit=6)]
    ai_reply = ai_service.generate_reply(payload.text, history)

    final_reply = f"{profile.assistant_name}: {command_result['reply']} | IA: {ai_reply}"

    memory.add_message(payload.profile_id, "user", payload.text)
    memory.add_message(payload.profile_id, "assistant", final_reply)

    return CommandResponse(reply=final_reply, action=command_result["action"], data=command_result["data"])
