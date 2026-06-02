from .models import ObjectMapping


class MappingRegistry:

    def __init__(self):
        self._mappings = {}

    def register(
        self,
        mapping: ObjectMapping
    ):
        self._mappings[
            mapping.object_type.upper()
        ] = mapping

    def get(
        self,
        object_type: str
    ):
        return self._mappings.get(
            object_type.upper()
        )


registry = MappingRegistry()