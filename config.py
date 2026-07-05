"""Config loader — reads .env and exposes settings."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).parent
load_dotenv(ROOT / ".env")

DISCORD_TOKEN   = os.getenv("DISCORD_TOKEN", "").strip()
GEMINI_API_KEY  = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL    = os.getenv("GEMINI_MODEL", "gemini-2.0-flash").strip()
COMMAND_PREFIX  = os.getenv("COMMAND_PREFIX", "Qs/").strip()

KNOWLEDGE_DIR   = ROOT / "knowledge"
ASSETS_DIR      = ROOT / "assets"

BOT_NAME        = "Lucifin Lancelot"
BOT_TAGLINE     = "Guardian of the Codex — Omniheroes Mentor"
BOT_FOOTER      = "Ink is myth. Memory is power. The Codex endures."
BRAND_COLOR     = 0xd3a85c  # gold

def validate() -> list[str]:
    missing = []
    if not DISCORD_TOKEN or DISCORD_TOKEN.startswith("paste_"):
        missing.append("DISCORD_TOKEN")
    if not GEMINI_API_KEY or GEMINI_API_KEY.startswith("paste_"):
        missing.append("GEMINI_API_KEY")
    return missing
