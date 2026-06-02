import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(ROOT / "dts-agent")
)

from cache.registry import cache

cache.set(
    "agent_id",
    {
        "value": "agt_123"
    }
)

print(
    cache.get(
        "agent_id"
    )
)