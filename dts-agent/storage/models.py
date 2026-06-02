from datetime import datetime
from pydantic import BaseModel, Field


class Credentials(BaseModel):
    access_token: str
    refresh_token: str | None = None
    expires_at: datetime | None = None


class AgentState(BaseModel):
    last_sync_at: datetime | None = None
    last_heartbeat_at: datetime | None = None