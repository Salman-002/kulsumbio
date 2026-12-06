from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Sehri - Family Marriage Biodata", page_icon="✦", layout="wide")

st.markdown(
    """
    <style>
      header, footer, #MainMenu, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
      html, body, .stApp, [data-testid="stAppViewContainer"], .stMain { background: #073B2E; }
      .block-container, .stMainBlockContainer { padding: 0 !important; max-width: 100% !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      /* Pin the app to the visible viewport; the app scrolls inside it (works with mobile browser toolbars via dvh). */
      iframe { position: fixed; inset: 0; width: 100%; height: 100vh; height: 100dvh; border: 0; display: block; }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html((Path(__file__).parent / "app_bundle.html").read_text(encoding="utf-8"), height=900, scrolling=True)
