from pathlib import Path
from .models import Credentials
from .storage_manager import (
    StorageManager
)

CREDENTIALS_FILE = (
    Path(__file__).parent
    / "credentials.json"
)


class CredentialsStore:

    def __init__(self):

        self.storage = (
            StorageManager(
                CREDENTIALS_FILE
            )
        )

    def load(self):

        data = self.storage.read()

        if not data:
            return None

        return Credentials.model_validate(
            data
        )

    def save(
        self,
        data
    ):
        self.storage.write(Credentials.model_validate(data))