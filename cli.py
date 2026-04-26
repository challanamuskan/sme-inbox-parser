"""
SME Inbox Parser — CLI
Usage:
  sme-parse whatsapp "WhatsApp Chat.txt" --output orders.csv
  sme-parse gmail --query "subject:order" --output leads.csv
  sme-parse website contact_form.csv --output crm.csv
  sme-parse all --whatsapp "chat.txt" --website "leads.csv" --output unified.csv
"""
import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        prog="sme-parse",
        description="Parse WhatsApp, Gmail, and website leads into CRM-ready CSV",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # ── whatsapp ──────────────────────────────────────────────────────────────
    wa = subparsers.add_parser("whatsapp", help="Parse WhatsApp chat export")
    wa.add_argument("file", help="Path to WhatsApp .txt export")
    wa.add_argument("--output", "-o", default="orders.csv")
    wa.add_argument("--currency", default="INR")

    # ── gmail ─────────────────────────────────────────────────────────────────
    gm = subparsers.add_parser("gmail", help="Parse Gmail threads")
    gm.add_argument("--query", default="subject:order", help="Gmail search query")
    gm.add_argument("--credentials", default="credentials.json")
    gm.add_argument("--output", "-o", default="leads.csv")
    gm.add_argument("--max", type=int, default=100)

    # ── website ───────────────────────────────────────────────────────────────
    ws = subparsers.add_parser("website", help="Parse website leads CSV")
    ws.add_argument("file", help="Path to contact form CSV export")
    ws.add_argument("--output", "-o", default="leads.csv")

    # ── all ───────────────────────────────────────────────────────────────────
    al = subparsers.add_parser("all", help="Parse all sources and merge")
    al.add_argument("--whatsapp", help="WhatsApp .txt file")
    al.add_argument("--website",  help="Website leads CSV")
    al.add_argument("--gmail-query", default="subject:order")
    al.add_argument("--credentials", default="credentials.json")
    al.add_argument("--output", "-o", default="unified.csv")
    al.add_argument("--sheets", help="Google Sheet ID to push results")

    args = parser.parse_args()

    # Route to correct parser
    # Implementation: imports parsers, runs parse(), merges, exports
    print(f"[sme-parse] Command: {args.command}")
    print("Wire parser implementations in parsers/ to complete CLI.")


if __name__ == "__main__":
    main()
