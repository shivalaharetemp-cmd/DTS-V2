from .models import (
    CommandResult
)


class PingHandler:

    def execute(
        self,
        payload: dict
    ):

        return CommandResult(
            success=True,
            data={
                "status": "alive"
            },
            message="pong"
        )