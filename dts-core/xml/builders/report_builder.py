from .base_builder import (
    BaseXMLBuilder
)


class ReportBuilder(
    BaseXMLBuilder
):

    def build(
        self,
        schema,
        payload,
    ):

        return payload