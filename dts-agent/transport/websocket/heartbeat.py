import asyncio
import json


class HeartbeatManager:

    def __init__(
        self,
        websocket,
        interval: int = 30
    ):
        self.websocket = websocket
        self.interval = interval

    async def start(self):

        while True:

            await self.websocket.send(
                json.dumps(
                    {
                        "type": "PING"
                    }
                )
            )

            await asyncio.sleep(
                self.interval
            )