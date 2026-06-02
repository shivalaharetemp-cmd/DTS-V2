from .registry import registry


class SyncEngine:

    def synchronize(
        self,
        object_type,
        state
    ):

        handler = registry.get(
            object_type
        )

        if handler is None:
            raise Exception(
                f"No sync handler for {object_type}"
            )

        return handler.sync(state)