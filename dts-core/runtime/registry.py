class RuntimeRegistry:

    def __init__(self):
        self._processors = {}

    def register(
        self,
        object_type: str,
        processor
    ):
        self._processors[
            object_type.upper()
        ] = processor

    def get(
        self,
        object_type: str
    ):
        return self._processors.get(
            object_type.upper()
        )


registry = RuntimeRegistry()