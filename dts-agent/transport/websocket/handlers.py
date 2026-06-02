import json


class MessageHandler:

    async def handle(
        self,
        message: str
    ):

        data = json.loads(
            message
        )

        print(
            "Received:",
            data
        )