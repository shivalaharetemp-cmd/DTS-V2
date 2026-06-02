from datetime import datetime
from uuid import uuid4, UUID

from pydantic import BaseModel, Field

from .constants import EventType


class Event(BaseModel):
    event_id: UUID = Field(default_factory=uuid4)

    event_type: EventType

    payload: dict = Field(default_factory=dict)

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )