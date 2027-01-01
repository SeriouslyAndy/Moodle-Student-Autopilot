"""Settings, read from environment variables or a local .env file."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path.cwd() / ".env")

RAW_PATH = Path("data/raw_assignments.json")
CLEAN_PATH = Path("data/assignments.json")


def require(name: str) -> str:
    """Return a setting, or stop with a clear message if it is missing."""
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Missing setting {name}. Copy .env.example to .env and fill it in.")
    return value


def headless() -> bool:
    return os.getenv("HEADLESS", "true").lower() != "false"
