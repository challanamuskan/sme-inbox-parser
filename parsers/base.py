"""
Base parser interface.
All source parsers (WhatsApp, Gmail, Website) implement this contract.
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ParsedRecord:
    """Unified record structure — same shape regardless of source."""
    source: str                          # 'whatsapp' | 'gmail' | 'website'
    customer_name: str
    phone: str | None
    email: str | None
    order_details: str
    amount: float | None
    currency: str
    date: datetime | None
    raw_message: str
    metadata: dict = field(default_factory=dict)  # source-specific extras


class BaseParser(ABC):
    """Abstract base — all parsers inherit from this."""

    def __init__(self, currency: str = "INR"):
        self.currency = currency
        self._records: list[ParsedRecord] = []

    @abstractmethod
    def parse(self, source) -> list[ParsedRecord]:
        """
        Parse source data and return list of ParsedRecord.
        source: file path (str/Path) or raw string depending on parser.
        """
        ...

    @abstractmethod
    def validate(self, source) -> bool:
        """Return True if source format is valid for this parser."""
        ...

    def to_dicts(self) -> list[dict]:
        """Convert parsed records to list of dicts for CSV/DataFrame export."""
        return [vars(r) for r in self._records]

    @staticmethod
    def clean_phone(raw: str) -> str | None:
        """Normalise Indian phone number to +91XXXXXXXXXX format."""
        raise NotImplementedError

    @staticmethod
    def extract_amount(text: str) -> float | None:
        """
        Extract monetary amount from free text.
        Handles: ₹4500, Rs 4,500, 4500/-, INR 4500
        """
        raise NotImplementedError
