from .base_builder import (
    BaseXMLBuilder
)


class CollectionBuilder(
    BaseXMLBuilder
):

    def build(
        self,
        schema,
        payload,
    ):

        return payload