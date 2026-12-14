"""Build site/index.html from src/ (template, venue data, map geometry)."""
from pathlib import Path

src = Path(__file__).parent / "src"
html = (src / "tpl.html").read_text()
html = html.replace("/*DATA*/", (src / "data.js").read_text())
html = html.replace("/*SOKAK*/", (src / "sokak.js").read_text())
html = html.replace("/*GEO*/", (src / "geo.json").read_text())
out = Path(__file__).parent / "site" / "index.html"
out.write_text(html)
print(out, len(html))
