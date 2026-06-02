from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from .constants import CommandType


class Command(BaseModel):
    request_id: UUID = Field(default_factory=uuid4)

    agent_id: str

    company_id: str

    command: CommandType

    payload: dict = Field(default_factory=dict)

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )