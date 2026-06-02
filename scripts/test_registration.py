import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(ROOT / "dts-agent")
)

from agent.bootstrap import (
    bootstrap_identity
)

from agent.registration import (
    RegistrationManager
)

identity = (
    bootstrap_identity()
)

manager = (
    RegistrationManager()
)

status = manager.is_registered(
    identity["agent_id"]
)

print(
    status.model_dump()
)