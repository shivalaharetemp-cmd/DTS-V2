from .exceptions import (
    CommandError
)

from .registry import (
    registry
)


class CommandDispatcher:

    def dispatch(
        self,
        command_name: str,
        payload: dict
    ):

        handler = registry.get(
            command_name
        )

        if handler is None:

            raise CommandError(
                f"Unknown command: {command_name}"
            )

        return handler.execute(
            payload
        )