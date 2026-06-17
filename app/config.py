"""Application settings.

Values can be overridden via environment variables where noted. Defaults are
tuned for simple local use (Requirements: local machine only).
"""

import os
import string
from dataclasses import dataclass, field

# base62 alphabet: digits + lower + upper, used for short codes (BR-2).
BASE62_ALPHABET = string.ascii_letters + string.digits


@dataclass
class Settings:
    code_length: int = 6
    alphabet: str = BASE62_ALPHABET
    max_code_retries: int = 5
    db_path: str = field(
        default_factory=lambda: os.environ.get("LINKZ_DB_PATH", "links.db")
    )


def get_settings() -> Settings:
    """Return application settings (reads env at call time)."""
    return Settings()
