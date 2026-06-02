from commands.registry import (
    COMMANDS
)


async def dispatch(
    command,
    payload
):

    handler = COMMANDS.get(
        command
    )

    if not handler:

        raise Exception(
            f"Unknown command {command}"
        )

    return await handler(
        payload
    )