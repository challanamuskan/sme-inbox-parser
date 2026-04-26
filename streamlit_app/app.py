"""
SME Inbox Parser — Web UI
Drag-and-drop interface to parse WhatsApp/website leads without any CLI knowledge.
"""
import streamlit as st
import pandas as pd

st.set_page_config(page_title="SME Inbox Parser", page_icon="📬", layout="wide")
st.title("📬 SME Inbox Parser")
st.caption("Parse WhatsApp, Gmail & website leads → clean CSV. No coding needed.")

tab1, tab2, tab3, tab4 = st.tabs(["📱 WhatsApp", "📧 Gmail", "🌐 Website", "🔀 Merge All"])

# ── WhatsApp tab ──────────────────────────────────────────────────────────────
with tab1:
    st.subheader("Parse WhatsApp Chat Export")
    st.markdown("""
    **How to export:**
    - Open chat → ⋮ Menu → More → Export Chat → Without Media
    - Save the `.txt` file → upload below
    """)
    wa_file = st.file_uploader("Upload WhatsApp .txt export", type=["txt"])
    if wa_file:
        with st.spinner("Parsing..."):
            # records = WhatsAppParser().parse(wa_file)
            # df = pd.DataFrame([vars(r) for r in records])
            st.success("✅ Parsed! (Wire WhatsAppParser here)")
            st.dataframe(pd.DataFrame({
                "customer_name": ["Ramesh Sharma", "Priya Textiles"],
                "phone": ["+919876543210", "+919876543211"],
                "order_details": ["2x Bearing, 1x Pulley", "50m Cotton Fabric"],
                "amount": [4500, None],
                "date": ["2024-03-15", "2024-03-16"],
            }), use_container_width=True)
            st.download_button("⬇️ Download CSV", "sample", "whatsapp_orders.csv")

# ── Gmail tab ─────────────────────────────────────────────────────────────────
with tab2:
    st.subheader("Parse Gmail Order Threads")
    st.info("Requires Gmail API credentials. See [setup guide](docs/gmail_setup.md).")
    creds = st.file_uploader("Upload credentials.json", type=["json"])
    query = st.text_input("Gmail search query", value="subject:order")
    if creds and st.button("🔍 Fetch & Parse"):
        st.info("Wire GmailParser here.")

# ── Website tab ───────────────────────────────────────────────────────────────
with tab3:
    st.subheader("Parse Website Contact Form Export")
    ws_file = st.file_uploader("Upload contact form CSV", type=["csv"])
    if ws_file:
        with st.spinner("Parsing..."):
            # records = WebsiteLeadsParser().parse(ws_file)
            st.success("✅ Parsed! (Wire WebsiteLeadsParser here)")
            st.dataframe(pd.read_csv(ws_file), use_container_width=True)

# ── Merge All tab ─────────────────────────────────────────────────────────────
with tab4:
    st.subheader("Merge All Sources → Unified CSV")
    st.caption("Upload any combination. Parser auto-detects source and deduplicates.")
    files = st.file_uploader("Upload files", type=["txt", "csv", "json"], accept_multiple_files=True)
    if files and st.button("🔀 Parse & Merge"):
        st.info("Wire merge_and_deduplicate() from exporters/csv_exporter.py here.")
    if st.button("📊 Push to Google Sheet"):
        sheet_id = st.text_input("Google Sheet ID")
        st.info("Wire push_to_sheet() from exporters/sheets_exporter.py here.")
