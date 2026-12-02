
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "6896985854"))

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не указан в .env")

if not OWNER_ID:
    raise ValueError("OWNER_ID не указан в .env")
