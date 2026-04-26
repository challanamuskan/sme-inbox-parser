# 📬 SME Inbox Parser

> Turn your WhatsApp chats, Gmail threads, and website leads into clean, structured CRM data — in one command.

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 🇮🇳 Built for Indian SMEs

Every Indian small business runs on WhatsApp orders, Gmail inquiries, and website contact forms. This tool unifies all three into one clean CSV or Google Sheet — ready for your CRM, accountant, or sales team.

**No subscriptions. No SaaS. Just a Python script.**

---

## ✨ What It Parses

| Source | What It Extracts |
|--------|-----------------|
| 📱 WhatsApp Chat Export (`.txt`) | Customer name, phone, order items, quantities, amounts, dates |
| 📧 Gmail Threads | Sender name, email, order/inquiry text, date, thread ID |
| 🌐 Website Contact Form (CSV/webhook) | Name, phone, email, message, timestamp |

**Unified output:** one clean CSV (or Google Sheet) with columns:
`source | customer_name | phone | email | order_details | amount | date | raw_message`

---

## ⚡ Quick Start

```bash
pip install sme-inbox-parser

# Parse WhatsApp export
sme-parse whatsapp "WhatsApp Chat.txt" --output orders.csv

# Parse Gmail (requires Gmail API setup — see docs)
sme-parse gmail --query "subject:order" --output leads.csv

# Parse website leads CSV
sme-parse website leads_export.csv --output crm_ready.csv

# Parse ALL sources and merge
sme-parse all --whatsapp "chat.txt" --website "leads.csv" --output unified.csv
```

---

## 📊 Sample Output

| source | customer_name | phone | order_details | amount | date |
|--------|--------------|-------|---------------|--------|------|
| whatsapp | Ramesh Sharma | +919876543210 | 2x Shaft Bearing, 1x Pulley | ₹4,500 | 2024-03-15 |
| gmail | Priya Textiles | +919876543211 | Inquiry: 50m Cotton Fabric | — | 2024-03-16 |
| website | Kumar & Co | +919876543212 | Request quote: Industrial Belt | — | 2024-03-17 |

---

## 🗂️ Project Structure

```
sme-inbox-parser/
├── cli.py                      # Command-line interface
├── streamlit_app/
│   └── app.py                  # Drag-and-drop web UI
├── parsers/
│   ├── base.py                 # Abstract parser interface
│   ├── whatsapp_parser.py      # WhatsApp .txt export parser
│   ├── gmail_parser.py         # Gmail API thread parser
│   └── website_parser.py       # Website leads CSV/webhook parser
├── exporters/
│   ├── csv_exporter.py         # Clean CSV output
│   └── sheets_exporter.py      # Google Sheets push
├── sample_data/
│   ├── sample_whatsapp.txt     # Anonymised WhatsApp export
│   ├── sample_gmail.json       # Anonymised Gmail thread
│   └── sample_website.csv      # Website leads CSV
├── tests/
│   └── test_parsers.py
├── requirements.txt
└── docs/
    └── gmail_setup.md
```

---

## 🔧 Supported WhatsApp Export Formats

- Individual chat export (iOS + Android)
- Business API chat exports
- Group chats (filters by phone number)
- Handles both 12-hour and 24-hour timestamps
- Handles media omitted markers

---

## 🔐 Privacy First

- All parsing runs **100% locally** — your data never leaves your machine
- Gmail parser uses OAuth 2.0 — no password stored
- Sample data is fully anonymised

---

## 📄 License

MIT — free for commercial use.

---

*If this saves you hours of copy-pasting, star ⭐ the repo.*
