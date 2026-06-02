# gateway/consumers.py
import json
from commands.dispatcher import (
    dispatch
)

from channels.generic.websocket import (
    AsyncWebsocketConsumer
)


class AgentConsumer(
    AsyncWebsocketConsumer
):

    async def connect(self):

        await self.accept()

        print(
            "Agent Connected"
        )

    async def disconnect(
        self,
        close_code
    ):

        print(
            "Agent Disconnected"
        )

    async def receive(
        self,
        text_data
    ):

        data = json.loads(
            text_data
        )

        result = await dispatch(
            data["command"],
            data.get(
                "payload",
                {}
            )
        )

        await self.send(
            text_data=json.dumps(
                {
                    "success": True,
                    "data": result
                }
            )
        )