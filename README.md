# SME Inbox Parser

> Turn WhatsApp chats, Gmail threads, and website leads into clean, structured CRM data — in one command.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Gmail API](https://img.shields.io/badge/Gmail_API-EA4335?style=flat-square&logo=gmail&logoColor=white)](https://developers.google.com/gmail)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Built for India](https://img.shields.io/badge/Built%20for-Indian%20SMEs%20🇮🇳-orange?style=flat-square)](https://challanamuskan.github.io/sme-tools)

**[🌐 Project Site](https://challanamuskan.github.io/sme-tools)** · **[Builder Portfolio](https://muskanchallana.vercel.app)**

---

## What This Is

Every Indian SME runs on WhatsApp orders, Gmail inquiries, and website contact forms — scattered across 3 inboxes. This tool unifies all three into one clean CSV or Google Sheet, ready for your CRM, accountant, or sales team.

**No subscriptions. No SaaS. Just Python.**

---

## Features

- **WhatsApp Parser** — iOS/Android chat exports; extracts name, phone, order items, quantities, amounts, dates; handles 12h/24h timestamps and Business API exports
- **Gmail Parser** — OAuth2 thread parsing; extracts sender, email, order/inquiry text, thread ID
- **Website Leads Parser** — Contact form CSV ingestion; unified output format
- **Merge All Sources** — One command to combine all three into a deduplicated CSV
- **Streamlit UI** — Drag-and-drop web interface; no CLI needed
- **Google Sheets Export** — Push unified leads directly to a Sheet for your CRM or accountant

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.11 |
| UI | Streamlit |
| Gmail | Gmail API (OAuth 2.0) |
| Export | CSV + Google Sheets (gspread) |
| OCR / Parsing | Regex + custom parser per source |
| Deployment | Streamlit Community Cloud / local |

---

## Quick Start

```bash
git clone https://github.com/challanamuskan/sme-inbox-parser
cd sme-inbox-parser
pip install -r requirements.txt

# Parse WhatsApp export
python cli.py whatsapp "WhatsApp Chat.txt" --output orders.csv

# Parse Gmail (requires credentials.json)
python cli.py gmail --query "subject:order" --output leads.csv

# Parse website leads CSV
python cli.py website contact_form.csv --output crm.csv

# Merge all sources
python cli.py all --whatsapp "chat.txt" --website "leads.csv" --output unified.csv
```

Or use the Streamlit drag-and-drop UI:
```bash
streamlit run streamlit_app/app.py
```

---

## Sample Output

| source | customer_name | phone | order_details | amount | date |
|--------|--------------|-------|---------------|--------|------|
| whatsapp | Ramesh Sharma | +919876543210 | 2x Shaft Bearing, 1x Pulley | ₹4,500 | 2024-03-15 |
| gmail | Priya Textiles | +919876543211 | Inquiry: 50m Cotton Fabric | — | 2024-03-16 |
| website | Kumar & Co | +919876543212 | Request quote: Industrial Belt | — | 2024-03-17 |

---

## Key Results

- Unifies 3 scattered inboxes into one CRM-ready CSV in seconds
- Saves hours of manual copy-pasting per week for SME sales teams
- 100% local execution — customer data never leaves your machine
- Used as lead ingestion layer for [Satyam Tex Fabb CRM](https://satyamtexfab-crm.streamlit.app) workflows

---

## Privacy

All parsing runs 100% locally — your data never leaves your machine.

---

## Related

- **[indian-sme-crm-template](https://github.com/challanamuskan/indian-sme-crm-template)** — Full CRM with live demo
- **[shree-tex-fabb-crm](https://github.com/challanamuskan/shree-tex-fabb-crm)** — Production CRM on Supabase PostgreSQL
- **[awesome-indian-sme-tools](https://github.com/challanamuskan/awesome-indian-sme-tools)** — Curated toolkit for Indian SME builders

---

MIT — free for commercial use.

[Portfolio](https://muskanchallana.vercel.app) · [LinkedIn](https://www.linkedin.com/in/muskan-challana-408234163/) · [Email](mailto:cmuskan2068@gmail.com) · [GitHub](https://github.com/challanamuskan)
