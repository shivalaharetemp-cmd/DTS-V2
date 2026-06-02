class SyncRegistry:

    def __init__(self):
        self._handlers = {}

    def register(
        self,
        object_type,
        handler
    ):
        self._handlers[
            object_type.upper()
        ] = handler

    def get(
        self,
        object_type
    ):
        return self._handlers.get(
            object_type.upper()
        )


registry = SyncRegistry()