from pydantic import BaseModel, Field


class RuntimeContext(BaseModel):

    object_type: str

    payload: dict = Field(
        default_factory=dict
    )

    schema: object | None = None

    mapping: object | None = None

    result: dict = Field(
        default_factory=dict
    )