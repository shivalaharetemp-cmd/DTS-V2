from datetime import datetime
from uuid import UUID
from uuid import uuid4

from pydantic import BaseModel
from pydantic import Field


class TransportMessage(BaseModel):

    message_id: UUID = Field(
        default_factory=uuid4
    )

    message_type: str

    payload: dict = Field(
        default_factory=dict
    )

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )