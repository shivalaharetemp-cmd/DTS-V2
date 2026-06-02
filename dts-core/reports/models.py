from pydantic import BaseModel
from pydantic import Field


class ReportRequest(BaseModel):

    report_name: str

    parameters: dict = Field(
        default_factory=dict
    )


class ReportResult(BaseModel):

    report_name: str

    data: dict = Field(
        default_factory=dict
    )