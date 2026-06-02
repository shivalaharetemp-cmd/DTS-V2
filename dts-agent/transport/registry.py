class TransportRegistry:

    def __init__(self):

        self._clients = {}

    def register(
        self,
        name,
        client
    ):

        self._clients[
            name.upper()
        ] = client

    def get(
        self,
        name
    ):

        return self._clients.get(
            name.upper()
        )


registry = TransportRegistry()