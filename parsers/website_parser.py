"""
Website Leads Parser
Handles contact form exports (CSV) and webhook payloads from common form builders:
Typeform, Google Forms, WPForms, Wix, Squarespace, custom REST webhooks.
"""

from __future__ import annotations
from pathlib import Path
from .base import BaseParser, ParsedRecord


# Known column name aliases across form builders
_NAME_COLS  = ["name", "full_name", "your_name", "contact_name", "naam"]
_PHONE_COLS = ["phone", "mobile", "contact", "phone_number", "mob", "whatsapp"]
_EMAIL_COLS = ["email", "email_address", "your_email", "mail"]
_MSG_COLS   = ["message", "inquiry", "enquiry", "query", "requirement", "msg"]


class WebsiteLeadsParser(BaseParser):
    """
    Parse website contact form CSV exports or webhook JSON payloads.

    Usage:
        parser = WebsiteLeadsParser()
        records = parser.parse("contact_form_leads.csv")
        # or:
        records = parser.parse_webhook(payload_dict)
    """

    def validate(self, source: str | Path) -> bool:
        """Check file is readable CSV with at least name/email/phone column."""
        raise NotImplementedError

    def parse(self, source: str | Path) -> list[ParsedRecord]:
        """
        Parse CSV export from any form builder.
        Auto-detects column names using _NAME_COLS etc. alias lists.
        Returns list of ParsedRecord.
        """
        raise NotImplementedError

    def parse_webhook(self, payload: dict) -> ParsedRecord | None:
        """
        Parse single webhook POST payload (JSON dict).
        Use this in your Flask/FastAPI endpoint to capture live leads.
        """
        raise NotImplementedError

    def _detect_columns(self, headers: list[str]) -> dict[str, str]:
        """Map detected CSV headers to canonical field names."""
        raise NotImplementedError

    @staticmethod
    def clean_phone(raw: str) -> str | None:
        raise NotImplementedError

    @staticmethod
    def extract_amount(text: str) -> float | None:
        raise NotImplementedError
