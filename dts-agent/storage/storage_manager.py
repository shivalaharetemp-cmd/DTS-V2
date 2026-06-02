import json
from pathlib import Path


class StorageManager:

    def __init__(
        self,
        storage_path: Path
    ):
        self.storage_path = storage_path

    def read(self):

        if not self.storage_path.exists():
            return None

        content = (
            self.storage_path
            .read_text(
                encoding="utf-8"
            )
            .strip()
        )

        if not content:
            return None

        return json.loads(content)

    def write(
        self,
        data: dict
    ):

        self.storage_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.storage_path.write_text(
            json.dumps(
                data,
                indent=4,
                sort_keys=True
            ),
            encoding="utf-8"
        )