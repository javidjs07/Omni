"""Config loader — reads .env and exposes settings."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).parent
load_dotenv(ROOT / ".env")

DISCORD_TOKEN     = os.getenv("DISCORD_TOKEN", "").strip()

# Free AI providers — set ANY ONE of these (Groq recommended).
GROQ_API_KEY       = os.getenv("GROQ_API_KEY", "").strip()
CEREBRAS_API_KEY   = os.getenv("CEREBRAS_API_KEY", "").strip()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()

AI_PROVIDER        = os.getenv("AI_PROVIDER", "").strip().lower()   # optional preference
AI_MODEL           = os.getenv("AI_MODEL", "").strip()              # optional override

COMMAND_PREFIX    = os.getenv("COMMAND_PREFIX", "Qs/").strip()

KNOWLEDGE_DIR     = ROOT / "knowledge"
ASSETS_DIR        = ROOT / "assets"

BOT_NAME          = "Lucifin Lancelot"
BOT_TAGLINE       = "Guardian of the Codex — Omniheroes Mentor"
BOT_FOOTER        = "Ink is myth. Memory is power. The Codex endures."
BRAND_COLOR       = 0xd3a85c  # gold


def _has(v: str) -> bool:
    return bool(v) and not v.startswith("paste_")


def validate() -> list[str]:
    missing = []
    if not _has(DISCORD_TOKEN):
        missing.append("DISCORD_TOKEN")
    if not any(_has(k) for k in (GROQ_API_KEY, CEREBRAS_API_KEY, OPENROUTER_API_KEY)):
        missing.append("one of: GROQ_API_KEY / CEREBRAS_API_KEY / OPENROUTER_API_KEY")
    return missing
