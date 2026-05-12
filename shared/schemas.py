from typing import Any

from pydantic import BaseModel, Field


class CommandRequest(BaseModel):
    profile_id: str = Field(min_length=2, max_length=120)
    text: str = Field(min_length=1, max_length=2000)


class CommandResponse(BaseModel):
    reply: str
    action: str
    data: dict[str, Any] = {}


class ProfileSettings(BaseModel):
    profile_id: str
    assistant_name: str = "Flor de Maria"
    preferences: dict[str, Any] = {}
