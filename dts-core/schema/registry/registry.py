from schema.models import RuntimeSchema


class SchemaRegistry:

    def __init__(self):
        self._schemas = {}

    def register(
        self,
        schema: RuntimeSchema
    ):
        self._schemas[
            schema.object_type.upper()
        ] = schema

    def get(
        self,
        object_type: str
    ):
        return self._schemas.get(
            object_type.upper()
        )