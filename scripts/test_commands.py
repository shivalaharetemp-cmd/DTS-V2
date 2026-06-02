import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(ROOT / "dts-agent")
)

from commands.dispatcher import (
    CommandDispatcher
)

dispatcher = CommandDispatcher()

result = dispatcher.dispatch(
    "PING",
    {}
)

print(
    result.model_dump()
)