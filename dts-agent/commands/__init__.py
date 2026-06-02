from .registry import registry

from .handlers import (
    PingHandler
)

registry.register(
    "PING",
    PingHandler()
)