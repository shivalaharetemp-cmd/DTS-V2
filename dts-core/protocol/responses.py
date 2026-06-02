from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field

from .constants import ResponseStatus


class Response(BaseModel):
    request_id: UUID

    status: ResponseStatus

    data: dict = Field(default_factory=dict)

    message: str | None = None

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )