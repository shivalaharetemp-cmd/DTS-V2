import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(ROOT / "dts-agent")
)

from agent.bootstrap import bootstrap_identity

identity = bootstrap_identity()

print(identity)