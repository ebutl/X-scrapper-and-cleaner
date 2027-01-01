# X CXS — Configuration
import os

# --- Credentials (override via environment on Render) ---
API_ID = int(os.getenv("API_ID", "287047"))
API_HASH = os.getenv("API_HASH", "4fa9a7becae988952871a24facfac")
BOT_TOKEN = os.getenv("BOT_TOKEN", "9187620508:AAGniTnx4aguNe4AfB7SO1ogORrmh49H-80")

# --- Admin ---
ADMIN_ID = int(os.getenv("ADMIN_ID", "8919487892"))
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID", str(ADMIN_ID)))

# --- Defaults (overridable from admin panel) ---
DEFAULT_LIMIT = 10000
ADMIN_LIMIT = 50000

# --- Bot display defaults (overridable from admin panel) ---
BOT_NAME = "X CXS"
BOT_DEV_USERNAME = "oggyproo"
BOT_DEV_ID = 8919487892
BOT_CHANNEL = "https://t.me/oggyshub"

# --- Global scraper account (overridable from admin panel) ---
SCRAPER_SESSION_NAME = "session_923294013197"
SCRAPER_PHONE = "+923294013197"

# --- Database ---
DB_PATH = os.getenv("DB_PATH", "xcxs.db")

# --- Session workdir ---
SESSION_DIR = os.getenv("SESSION_DIR", "sessions")
os.makedirs(SESSION_DIR, exist_ok=True)
