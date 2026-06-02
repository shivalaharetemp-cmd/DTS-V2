import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(ROOT / "dts-agent")
)

from logs.logger import get_logger

logger = get_logger()

logger.info("Agent started")
logger.warning("Test warning")
logger.error("Test error")