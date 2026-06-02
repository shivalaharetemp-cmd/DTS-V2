from datetime import datetime

from pydantic import BaseModel
from pydantic import Field


class SyncState(BaseModel):

    company_id: str

    object_type: str

    last_alter_id: str | None = None

    last_guid: str | None = None

    last_sync_at: datetime | None = None


class SyncResult(BaseModel):

    total_processed: int = 0

    total_created: int = 0

    total_updated: int = 0

    total_failed: int = 0