"""CSV exporter — converts ParsedRecord list to clean CSV."""
from __future__ import annotations
from pathlib import Path
from .parsers.base import ParsedRecord

CANONICAL_COLUMNS = [
    "source", "customer_name", "phone", "email",
    "order_details", "amount", "currency", "date", "raw_message",
]

def to_csv(records: list[ParsedRecord], output_path: str | Path, include_raw: bool = False) -> Path:
    """
    Write records to CSV. Deduplicates by (phone, date).
    Returns Path of written file.
    """
    raise NotImplementedError

def merge_and_deduplicate(record_lists: list[list[ParsedRecord]]) -> list[ParsedRecord]:
    """
    Merge records from multiple sources, remove duplicates.
    Dedup key: normalised phone + date (within 24h window).
    """
    raise NotImplementedError
