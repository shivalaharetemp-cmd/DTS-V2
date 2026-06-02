from pydantic import BaseModel, Field


class MappingField(BaseModel):
    source_field: str

    target_field: str

    required: bool = False

    default_value: str | None = None


class ObjectMapping(BaseModel):
    object_type: str

    fields: list[MappingField] = Field(
        default_factory=list
    )