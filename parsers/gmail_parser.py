"""
Gmail Thread Parser
Connects via Gmail API to fetch order/inquiry emails and extract structured data.
Requires OAuth 2.0 credentials — see docs/gmail_setup.md.
"""

from __future__ import annotations
from .base import BaseParser, ParsedRecord


class GmailParser(BaseParser):
    """
    Parse Gmail threads matching a query into lead/order records.

    Usage:
        parser = GmailParser(credentials_path="credentials.json")
        records = parser.parse(query="subject:order is:unread")
    """

    def __init__(self, credentials_path: str, currency: str = "INR"):
        super().__init__(currency)
        self.credentials_path = credentials_path
        self._service = None   # Gmail API service, initialised on first use

    def validate(self, source: str) -> bool:
        """Check credentials file exists and OAuth token is valid."""
        raise NotImplementedError

    def parse(self, query: str = "subject:order", max_results: int = 100) -> list[ParsedRecord]:
        """
        Fetch Gmail threads matching query, extract leads.

        Steps (implementation detail — not exposed):
        1. Authenticate via OAuth 2.0
        2. List threads matching query
        3. Fetch full thread per message
        4. Extract: sender name, email, phone (if in signature), body text, date
        5. Run order signal extraction on body
        6. Build ParsedRecord per thread

        Returns list of ParsedRecord, one per email thread.
        """
        raise NotImplementedError

    def _authenticate(self):
        """Initialise Gmail API service from OAuth credentials."""
        raise NotImplementedError

    def _fetch_threads(self, query: str, max_results: int) -> list[dict]:
        """Return raw thread objects from Gmail API."""
        raise NotImplementedError

    def _parse_thread(self, thread: dict) -> ParsedRecord | None:
        """Extract structured record from single Gmail thread."""
        raise NotImplementedError

    @staticmethod
    def extract_phone_from_signature(text: str) -> str | None:
        """Find Indian phone number in email signature block."""
        raise NotImplementedError

    @staticmethod
    def extract_amount(text: str) -> float | None:
        """Extract monetary amount from email body."""
        raise NotImplementedError

    @staticmethod
    def clean_phone(raw: str) -> str | None:
        raise NotImplementedError
