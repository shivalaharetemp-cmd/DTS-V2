from .models import (
    ReportRequest
)


class ReportBuilder:

    def build(
        self,
        request: ReportRequest
    ):
        return request