from abc import ABC
from abc import abstractmethod


class TransportClient(ABC):

    @abstractmethod
    async def connect(self):
        pass

    @abstractmethod
    async def disconnect(self):
        pass

    @abstractmethod
    async def send(
        self,
        message
    ):
        pass