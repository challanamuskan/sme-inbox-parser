"""
Tests for SME Inbox Parser.
Run: pytest tests/
"""
import pytest
from pathlib import Path
from parsers.base import ParsedRecord

SAMPLE_WA   = Path(__file__).parent.parent / "sample_data/sample_whatsapp.txt"
SAMPLE_WS   = Path(__file__).parent.parent / "sample_data/sample_website.csv"


class TestWhatsAppParser:
    def test_validate_real_export(self):
        """Should accept valid WhatsApp .txt file."""
        # from parsers.whatsapp_parser import WhatsAppParser
        # assert WhatsAppParser().validate(SAMPLE_WA)
        pytest.skip("Implement WhatsAppParser first")

    def test_parse_returns_records(self):
        """Should return at least 1 ParsedRecord from sample export."""
        pytest.skip("Implement WhatsAppParser first")

    def test_extracts_phone_number(self):
        """Phone numbers should be normalised to +91XXXXXXXXXX."""
        pytest.skip("Implement WhatsAppParser first")

    def test_extracts_amount(self):
        """₹4500 in message should parse to amount=4500.0."""
        pytest.skip("Implement WhatsAppParser first")


class TestWebsiteLeadsParser:
    def test_validate_csv(self):
        pytest.skip("Implement WebsiteLeadsParser first")

    def test_parse_sample_csv(self):
        pytest.skip("Implement WebsiteLeadsParser first")

    def test_auto_detect_columns(self):
        """Column detection should handle 'naam', 'mobile', 'enquiry' variants."""
        pytest.skip("Implement WebsiteLeadsParser first")


class TestMerge:
    def test_deduplication(self):
        """Same phone + same date from two sources = 1 record after merge."""
        pytest.skip("Implement merge_and_deduplicate first")
