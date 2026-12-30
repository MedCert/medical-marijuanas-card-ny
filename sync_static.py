"""Rebuild Streamlit-served copies from the canonical repository files."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent
static = root / "static"
static.mkdir(exist_ok=True)
html = (root / "index.html").read_text(encoding="utf-8")
(static / "index.html").write_text(html.replace('src="static/images/', 'src="images/'), encoding="utf-8")
for name in ("sitemap.xml", "robots.txt", "llms.txt"):
    shutil.copyfile(root / name, static / name)
