from pathlib import Path
import os

from dotenv import load_dotenv

# ============================================================
# Base Paths
# ============================================================

BASE_DIR = Path(__file__).parent

# ============================================================
# Load .env
# ============================================================

load_dotenv(BASE_DIR / ".env")

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"

DATA_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# ============================================================
# Gmail
# ============================================================


SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT"))

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

SENDER_NAME = os.getenv(
    "SENDER_NAME",
    "Qbitz Team",
)

# ============================================================
# Output
# ============================================================

UPDATED_CONTACTS = OUTPUT_DIR / "updated_contacts.xlsx"
FAILED_CONTACTS = OUTPUT_DIR / "failed_contacts.xlsx"
CAMPAIGN_LOG = OUTPUT_DIR / "campaign_log.csv"

# ============================================================
# Defaults
# ============================================================

DEFAULT_MIN_DELAY = 5
DEFAULT_MAX_DELAY = 10

PREVIEW_COUNT = 5

MAX_RETRY = 3