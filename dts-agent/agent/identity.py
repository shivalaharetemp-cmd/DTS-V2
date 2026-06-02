from pathlib import Path
from hashlib import sha256
import json
import platform
import socket

from pydantic import BaseModel


IDENTITY_FILE = (
    Path(__file__)
    .parent.parent
    / "storage"
    / "identity.json"
)


class AgentIdentity(BaseModel):

    agent_id: str
    machine_fingerprint: str
    hostname: str
    version: str = "1.0.0"

    @staticmethod
    def generate_fingerprint():

        parts = [
            platform.node(),
            platform.machine(),
            platform.processor(),
            socket.gethostname(),
        ]

        raw = "|".join(parts)

        return sha256(
            raw.encode()
        ).hexdigest()

    @staticmethod
    def generate_agent_id(
        fingerprint: str
    ):

        return (
            "agt_"
            + sha256(
                fingerprint.encode()
            ).hexdigest()[:16]
        )

    @classmethod
    def create(cls):

        fingerprint = (
            cls.generate_fingerprint()
        )

        return cls(
            agent_id=cls.generate_agent_id(
                fingerprint
            ),
            machine_fingerprint=fingerprint,
            hostname=socket.gethostname(),
            version="1.0.0",
        )

    @classmethod
    def save(
        cls,
        identity
    ):

        IDENTITY_FILE.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            IDENTITY_FILE,
            "w",
            encoding="utf-8",
        ) as f:

            json.dump(
                identity.model_dump(),
                f,
                indent=4,
            )

    @classmethod
    def load(cls):

        if not IDENTITY_FILE.exists():
            return None

        try:

            with open(
                IDENTITY_FILE,
                "r",
                encoding="utf-8",
            ) as f:

                data = json.load(f)

            return cls.model_validate(
                data
            )

        except Exception:
            return None