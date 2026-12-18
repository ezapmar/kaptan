"""Build site/index.html from src/ (template, venue data, map geometry)."""
from pathlib import Path

from tools import seo

CFG = {
    "url": "https://kaptan.ucer.us/",
    "name": "Kaptan haritası",
    "title": "Kaptan haritası: Attilâ İlhan’ın şiirindeki Paris",
    "description": "Attilâ İlhan’ın Kaptan şiirindeki Paris. Adı geçen yerlerin dizeleri, 1950’lerdeki adresleri, bugünkü durumları ve dönem fotoğrafları.",
    "about": {"@type": "CreativeWork", "name": "Kaptan", "inLanguage": "tr",
              "author": {"@type": "Person", "name": "Attilâ İlhan", "sameAs": "https://tr.wikipedia.org/wiki/Attil%C3%A2_%C4%B0lhan"},
              "isPartOf": {"@type": "Book", "name": "Sisler Bulvarı", "datePublished": "1954"}},
    "related": [("Attilâ İlhan’ın Paris’i: bütün şiirlerdeki yerler", "https://attilailhan.ucer.us/")],
}

src = Path(__file__).parent / "src"
html = (src / "tpl.html").read_text()
html = html.replace("/*DATA*/", (src / "data.js").read_text())
html = html.replace("/*SOKAK*/", (src / "sokak.js").read_text())
html = html.replace("/*GEO*/", (src / "geo.json").read_text())
out = Path(__file__).parent / "site" / "index.html"
html = seo.apply(html, src, out.parent, CFG)
out.write_text(html)
print(out, len(html))
