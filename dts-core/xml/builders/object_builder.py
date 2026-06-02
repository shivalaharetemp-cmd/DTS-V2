from .base_builder import (
    BaseXMLBuilder
)


class ObjectBuilder(
    BaseXMLBuilder
):

    def build(
        self,
        schema,
        payload,
    ):

        return payload