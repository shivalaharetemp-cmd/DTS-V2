from datetime import datetime

from pydantic import BaseModel
from pydantic import Field


class CacheEntry(BaseModel):

    key: str

    value: dict

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )