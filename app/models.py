"""Domain model for a shortened link (see functional design: domain-entities.md)."""

from dataclasses import dataclass


@dataclass
class Link:
    id: int
    code: str
    long_url: str
    visit_count: int
    created_at: str
