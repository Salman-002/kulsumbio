from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Marriage Profile | Kulsum Shaikh", page_icon="✦", layout="wide")

st.markdown(
    """
    <style>
      header, footer, #MainMenu, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
      html, body, .stApp, [data-testid="stAppViewContainer"], .stMain { background: #F5F2E8; overflow: hidden !important; }
      .block-container, .stMainBlockContainer { padding: 0 !important; max-width: 100% !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      iframe { border: 0; display: block; width: 100vw; height: 100vh !important; height: 100dvh !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Pre-built copy of the exact React site (see scripts/bundle-streamlit.mjs in the source project).
components.html((Path(__file__).parent / "app_bundle.html").read_text(encoding="utf-8"), height=900, scrolling=False)
