from pathlib import Path

from .storage_manager import (
    StorageManager
)

STATE_FILE = (
    Path(__file__).parent
    / "state.json"
)


class StateStore:

    def __init__(self):

        self.storage = (
            StorageManager(
                STATE_FILE
            )
        )

    def load(self):

        return self.storage.read()

    def save(
        self,
        data
    ):
        self.storage.write(data)