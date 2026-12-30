from pathlib import Path
import re
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(
    page_title="How to Qualify for Medical Cannabis Certification",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Render the same semantic article as the standalone static HTML.
# Streamlit does not expose a supported API for custom top-level head metadata.
source = (ROOT / "index.html").read_text(encoding="utf-8")
css = re.search(r"<style>(.*?)</style>", source, re.S).group(1)
body = re.search(r"<body>(.*?)</body>", source, re.S).group(1)
body = body.replace('src="static/images/', 'src="app/static/images/')
shell_css = """
[data-testid="stAppViewContainer"], [data-testid="stHeader"] {background: #f8f7f1;}
[data-testid="stMainBlockContainer"] {max-width: 1250px; padding: 1.1rem 0 0;}
[data-testid="stVerticalBlock"] {gap: 0;}
@media (max-width: 700px) {[data-testid="stMainBlockContainer"] {padding-top: .4rem;}}
"""
st.html(f"<style>{css}\n{shell_css}</style>{body}")
