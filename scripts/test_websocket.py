import sys
import asyncio
from pathlib import Path

ROOT = (
    Path(__file__)
    .resolve()
    .parent.parent
)

sys.path.insert(
    0,
    str(ROOT / "dts-agent")
)

from transport.websocket.websocket_client import (
    WebSocketClient
)


async def main():

    client = WebSocketClient(
        "ws://localhost:8000/ws/agent/"
    )

    await client.connect()


asyncio.run(main())