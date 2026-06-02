from datetime import datetime

from pydantic import BaseModel
from pydantic import Field


class RegistrationStatus(BaseModel):

    registered: bool = False

    agent_id: str

    token: str | None = None

    registered_at: datetime | None = None


class RegistrationRequest(BaseModel):

    agent_id: str

    fingerprint: str

    agent_version: str = "2.0.0"


class RegistrationResponse(BaseModel):

    success: bool

    token: str | None = None

    message: str | None = None