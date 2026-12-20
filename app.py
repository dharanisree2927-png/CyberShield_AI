import streamlit as st
import pandas as pd
from urllib.parse import urlparse

st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ CyberShield AI")
st.subheader("AI Powered Cybersecurity Protection")

st.write(
    "Welcome to CyberShield AI. "
    "Your simple cybersecurity assistant."
)

st.divider()

st.header("🔍 Website Security Checker")

url = st.text_input("Enter a website URL")

if st.button("Check Website"):
    if url.strip():
        parsed = urlparse(url.strip())

        if parsed.scheme not in ["http", "https"] or not parsed.hostname:
            st.error("Please enter a valid website URL.")

        else:
            risk = []

            if parsed.scheme != "https":
                risk.append("Website does not use HTTPS.")

            if "@" in url:
                risk.append("URL contains an unusual @ symbol.")

            if len(url) > 100:
                risk.append("URL is unusually long.")

            if risk:
                st.warning("Potential security warning")
                for item in risk:
                    st.write("⚠️", item)
            else:
                st.success(
                    "No basic warning signs detected. "
                    "This does not guarantee the website is safe."
                )
    else:
        st.error("Please enter a URL.")

st.divider()

st.header("📊 Security Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Security Status", "Active")
col2.metric("Detection Mode", "Basic")
col3.metric("AI Assistant", "Ready")

st.caption("CyberShield AI | Cybersecurity Awareness Project")