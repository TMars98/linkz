"""Business logic layer — technology-agnostic shortener operations.

Implements the operations and rules from the functional design
(business-logic-model.md, business-rules.md).
"""

import secrets
from urllib.parse import urlparse

ALLOWED_SCHEMES = {"http", "https"}


class ValidationError(Exception):
    """Raised when a submitted URL fails validation (BR-1)."""


class CodeGenerationError(Exception):
    """Raised when a unique short code could not be generated (BR-2)."""


class LinkNotFound(Exception):
    """Raised when a code does not resolve to a stored link (BR-4)."""


class ShortenerService:
    def __init__(self, repository, settings):
        self.repository = repository
        self.settings = settings

    def validate_url(self, raw_url) -> str:
        """Validate and return the trimmed URL, or raise ValidationError (BR-1)."""
        if raw_url is None:
            raise ValidationError("Please enter a URL.")
        candidate = raw_url.strip()
        if not candidate:
            raise ValidationError("Please enter a URL.")
        parsed = urlparse(candidate)
        if parsed.scheme.lower() not in ALLOWED_SCHEMES:
            raise ValidationError("URL must start with http:// or https://")
        if not parsed.netloc:
            raise ValidationError("That doesn't look like a valid URL.")
        return candidate

    def generate_code(self) -> str:
        """Generate a unique random base62 code, retrying on collision (BR-2)."""
        for _ in range(self.settings.max_code_retries):
            code = "".join(
                secrets.choice(self.settings.alphabet)
                for _ in range(self.settings.code_length)
            )
            if not self.repository.code_exists(code):
                return code
        raise CodeGenerationError("Could not generate a unique short code.")

    def create_short_link(self, raw_url) -> str:
        """Create (or reuse) a short link and return its code (Op-1, BR-3)."""
        long_url = self.validate_url(raw_url)
        existing = self.repository.find_by_long_url(long_url)
        if existing is not None:
            return existing.code
        code = self.generate_code()
        link = self.repository.add(code, long_url)
        return link.code

    def resolve(self, code: str) -> str:
        """Resolve a code to its long URL, incrementing the visit count (Op-2)."""
        link = self.repository.find_by_code(code)
        if link is None:
            raise LinkNotFound(code)
        self.repository.increment_visits(code)
        return link.long_url
