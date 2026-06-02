import asyncio


class ReconnectManager:

    def __init__(
        self,
        interval: int = 5
    ):
        self.interval = interval

    async def wait(self):

        await asyncio.sleep(
            self.interval
        )