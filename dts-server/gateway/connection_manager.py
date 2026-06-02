class ConnectionManager:

    def __init__(self):
        self.connections = {}

    def add(
        self,
        agent_id,
        channel_name
    ):
        self.connections[
            agent_id
        ] = channel_name

    def remove(
        self,
        agent_id
    ):
        self.connections.pop(
            agent_id,
            None
        )

    def get(
        self,
        agent_id
    ):
        return self.connections.get(
            agent_id
        )


manager = ConnectionManager()