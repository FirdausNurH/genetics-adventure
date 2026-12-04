# app.py
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Genetics Adventure",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Sembunyikan elemen default Streamlit agar game fullscreen
st.markdown("""
<style>
    #MainMenu, header, footer {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {width: 100% !important; height: 100vh !important; border: none;}
</style>
""", unsafe_allow_html=True)

# Baca file HTML
html_file = Path(__file__).parent / "genetics_adventure.html"
html_content = html_file.read_text(encoding="utf-8")

# Render fullscreen
components.html(html_content, height=1000, scrolling=True)