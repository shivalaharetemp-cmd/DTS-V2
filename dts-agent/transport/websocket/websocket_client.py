import asyncio
import websockets
import json
from transport.websocket.reconnect import (
    ReconnectManager
)

from transport.websocket.handlers import (
    MessageHandler
)


class WebSocketClient:

    def __init__(
        self,
        url: str
    ):

        self.url = url

        self.reconnect = (
            ReconnectManager()
        )

        self.handler = (
            MessageHandler()
        )

    async def connect(self):

        while True:

            try:

                async with websockets.connect(
                    self.url
                ) as websocket:
                    from agent.bootstrap import (
                        bootstrap_identity
                    )

                    identity = (
                        bootstrap_identity()
                    )

                    await websocket.send(
                        json.dumps(
                            {
                                "command":
                                    "REGISTER_AGENT",

                                "payload": {

                                    "agent_id":
                                        identity.agent_id,

                                    "machine_fingerprint":
                                        identity.machine_fingerprint,

                                    "hostname":
                                        identity.hostname,

                                    "version":
                                        identity.version,
                                }
                            }
                        )
                    )
                    print(
                        "Connected"
                    )

                    async for message in websocket:

                        await self.handler.handle(
                            message
                        )

            except Exception as e:

                print(
                    "Disconnected:",
                    e
                )

                await self.reconnect.wait()