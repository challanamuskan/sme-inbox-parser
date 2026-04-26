"""
Google Sheets exporter.
Pushes parsed records to a Google Sheet — appends new rows, skips duplicates.
Requires service account credentials JSON.
"""
from __future__ import annotations
from pathlib import Path


def push_to_sheet(
    records: list,
    sheet_id: str,
    worksheet_name: str = "Leads",
    credentials_path: str | Path = "credentials.json",
    skip_duplicates: bool = True,
) -> int:
    """
    Append parsed records to Google Sheet.
    Returns count of rows actually appended (after dedup).
    """
    raise NotImplementedError


def get_existing_phones(sheet_id: str, credentials_path: str | Path) -> set[str]:
    """Fetch existing phone numbers from sheet to avoid duplicates."""
    raise NotImplementedError
