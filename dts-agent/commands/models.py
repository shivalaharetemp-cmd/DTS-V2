from pydantic import BaseModel
from pydantic import Field

class CommandResult(BaseModel):
    success: bool
    data: dict = Field(
    default_factory=dict
    )
    message: str | None = None