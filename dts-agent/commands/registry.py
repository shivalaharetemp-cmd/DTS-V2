class CommandRegistry:

    def __init__(self):
        self._handlers = {}

    def register(
        self,
        command_name: str,
        handler
    ):
        self._handlers[
            command_name.upper()
        ] = handler

    def get(
        self,
        command_name: str
    ):
        return self._handlers.get(
            command_name.upper()
        )


registry = CommandRegistry()