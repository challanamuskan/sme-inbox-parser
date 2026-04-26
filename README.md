# 📬 SME Inbox Parser

> Turn your WhatsApp chats, Gmail threads, and website leads into clean, structured CRM data — in one command.

[![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Built for India](https://img.shields.io/badge/Built%20for-Indian%20SMEs%20🇮🇳-orange?style=flat-square)](https://challanamuskan.github.io/sme-tools)

**[🌐 Project Site](https://challanamuskan.github.io/sme-tools)** · **[Builder Portfolio](https://muskanchallana.vercel.app)**

---

## 🇮🇳 Built for Indian SMEs

Every Indian small business runs on WhatsApp orders, Gmail inquiries, and website contact forms — scattered across 3 inboxes. This tool unifies all three into one clean CSV or Google Sheet, ready for your CRM, accountant, or sales team.

**No subscriptions. No SaaS. Just Python.**

---

## ✨ What It Parses

| Source | Extracts |
|--------|----------|
| 📱 **WhatsApp** `.txt` export | Customer name, phone, order items, quantities, amounts, dates |
| 📧 **Gmail** threads | Sender name, email, order/inquiry text, date, thread ID |
| 🌐 **Website** contact form CSV | Name, phone, email, message, timestamp |

**Unified output:** one CSV with columns:
`source · customer_name · phone · email · order_details · amount · date · raw_message`

---

## ⚡ Quick Start

```bash
pip install -r requirements.txt

# Parse WhatsApp export
python cli.py whatsapp "WhatsApp Chat.txt" --output orders.csv

# Parse Gmail (requires credentials.json — see docs/)
python cli.py gmail --query "subject:order" --output leads.csv

# Parse website leads CSV
python cli.py website contact_form.csv --output crm.csv

# Merge all sources
python cli.py all --whatsapp "chat.txt" --website "leads.csv" --output unified.csv
```

Or use the **Streamlit drag-and-drop UI**:
```bash
streamlit run streamlit_app/app.py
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
│   ├── base.py                 # Abstract parser + ParsedRecord dataclass
│   ├── whatsapp_parser.py      # WhatsApp .txt export parser
│   ├── gmail_parser.py         # Gmail API thread parser (OAuth 2.0)
│   └── website_parser.py       # Website CSV / webhook parser
├── exporters/
│   ├── csv_exporter.py         # Clean CSV output + deduplication
│   └── sheets_exporter.py      # Google Sheets push
├── sample_data/
│   ├── sample_whatsapp.txt     # Anonymised WhatsApp export
│   └── sample_website.csv      # Website leads CSV
├── tests/
│   └── test_parsers.py
└── requirements.txt
```

---

## 🔧 WhatsApp Export Formats Supported

- iOS and Android chat exports
- 12-hour and 24-hour timestamps
- Media omitted markers handled
- Business API chat exports

---

## 🔐 Privacy First

All parsing runs **100% locally** — your data never leaves your machine.

---

## 🤝 Part of SME Tools

- 🏪 **[indian-sme-crm-template](https://github.com/challanamuskan/indian-sme-crm-template)** — Full CRM with live demo
- 📬 **[sme-inbox-parser](https://github.com/challanamuskan/sme-inbox-parser)** ← you are here
- 📋 **[awesome-indian-sme-tools](https://github.com/challanamuskan/awesome-indian-sme-tools)** — curated toolkit

---

## 📄 License

MIT — free for commercial use.

*If this saves you hours of copy-pasting, star ⭐ the repo.*
