from datetime import datetime

from pydantic import BaseModel, Field


class ErrorResponse(BaseModel):
    error_code: str

    error_message: str

    details: dict = Field(default_factory=dict)

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )