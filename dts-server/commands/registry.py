from protocol.constants import (
    CommandType
)

from commands.handlers.ping import (
    handle_ping
)

from commands.handlers.register_agent import (
    handle_register_agent
)


COMMANDS = {

    CommandType.PING:
        handle_ping,

    CommandType.REGISTER_AGENT:
        handle_register_agent,
}