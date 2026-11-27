import logging
import os

from utils.config import PROJECT_ROOT

# Always write to Day9_POM/logs, no matter which folder pytest is run from
LOG_DIR = os.path.join(PROJECT_ROOT, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(LOG_DIR, "automation.log")),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("automation")