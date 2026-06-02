from pydantic import BaseModel, Field

from .types import FieldType


class SchemaField(BaseModel):
    name: str

    field_type: FieldType

    required: bool = False

    path: str | None = None


class RuntimeSchema(BaseModel):
    object_type: str

    fields: list[SchemaField] = Field(
        default_factory=list
    )