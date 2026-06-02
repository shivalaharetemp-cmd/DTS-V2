from pydantic import BaseModel, Field


class XMLRequest(BaseModel):

    object_type: str

    action: str

    payload: dict = Field(
        default_factory=dict
    )


class XMLResponse(BaseModel):

    raw_xml: str

    parsed_data: dict = Field(
        default_factory=dict
    )