"""Crawler-readable output for the poem maps. Called by build.py; the same file serves both sites.

The page draws its venue list with JavaScript, so a crawler that does not run scripts (most LLM
crawlers) saw none of it. This module reads the same data and:
- fills #liste, #tarif and #sise with static HTML (the page script overwrites them on load),
- adds JSON-LD to <head>,
- writes llms.txt, sitemap.xml and robots.txt next to index.html.

The poems are in copyright. Static HTML repeats only the lines the cards already show; llms.txt and
JSON-LD carry no verse at all.
"""
import datetime
import html as htmllib
import json
import re
import subprocess
from pathlib import Path

BOL = ["", "Birinci", "İkinci", "Üçüncü", "Dördüncü", "Beşinci"]
DURUM = {"acik": "bugün de var", "yok": "artık yok", "belirsiz": "yeri kesin değil"}
UZAK = {"gercek": "hatıra ya da uğrak", "hayal": "yalnızca hayal"}
DUMP = (
    "const fs=require('fs');const r=new Function(fs.readFileSync(0,'utf8')+"
    "'\\nreturn {D,U,MASA,SISE,WC,SIRA:typeof SIRA==\"undefined\"?null:SIRA,KAT:typeof KAT==\"undefined\"?null:KAT}')();"
    "process.stdout.write(JSON.stringify(r))"
)


def load(src: Path) -> dict:
    """Evaluate the data files with node, the way tools/check_data.mjs does."""
    js = "\n".join((src / n).read_text() for n in ("data.js", "yeni.js", "sokak.js") if (src / n).exists())
    out = subprocess.run(["node", "-e", DUMP], input=js, capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def plain(s: str) -> str:
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def groups(data: dict) -> list:
    """[(heading, note, venues)] in the order the page lists them."""
    hepsi = data["D"] + data["U"]
    sira = data["SIRA"]
    if sira:
        hepsi = sorted(hepsi, key=lambda d: sira.index(d["id"]) if d["id"] in sira else len(sira))
    kat = data["KAT"]
    out = []
    for b in range(1, 6):
        ad = f"“Kaptan”, {BOL[b].replace('İ', 'i').lower()} bölüm" if kat else f"{BOL[b]} bölüm"
        out.append((ad, "", [d for d in hepsi if d.get("b") == b]))
    for k, a in list((kat or {}).items())[1:]:
        out.append((a[0], a[1], [d for d in hepsi if d.get("k") == k]))
    return [g for g in out if g[2]]


def maps(d: dict) -> str:
    return f"https://www.google.com/maps/search/?api=1&amp;query={d['p'][1]}%2C{d['p'][0]}"


def venue_html(d: dict) -> str:
    h = f'<article class="durak"><h3>{d["n"]}</h3><p class="dize">{"<br>".join(d["v"])}</p>'
    if d.get("si"):
        h += f'<p class="kun">{d["si"]}</p>'
    for e in d.get("e") or []:
        h += f'<p class="dize">{"<br>".join(e[1])}</p><p class="kun">{e[2]}</p>'
    h += f'<dl><dt>{"O gün" if d.get("g") else "Yer"}</dt><dd>{d["o"]}</dd>'
    if d.get("g"):
        h += f'<dt>Bugün</dt><dd>{d["g"]}</dd>'
    yak = " (yaklaşık)" if d.get("ol") else ""
    h += f'</dl><a class="gmap" href="{maps(d)}" target="_blank" rel="noopener">Haritada gör{yak}</a>'
    for a in d.get("l") or []:
        h += f'<p class="kun">{a[0]}. <a href="{a[2]}" target="_blank" rel="noopener">{a[1]}</a></p>'
    return h + "</article>"


def list_html(data: dict) -> str:
    out = ""
    for ad, notu, yerler in groups(data):
        out += f'<div class="blk"><h3>{ad}</h3>'
        if notu:
            out += f'<p class="kun">{notu}</p>'
        out += f'<div class="izgara">{"".join(venue_html(d) for d in yerler)}</div></div>'
    return out


def dish_html(d: dict, wc: str) -> str:
    h = '<article class="tabak">'
    f = d.get("f")
    if f:
        cls = "serit" if len(f) > 5 and f[5] else ""
        h += f'<img loading="lazy" class="{cls}" src="foto/masa-{f[0]}.jpg" alt="{f[1]}">'
        h += f'<p class="kun">{f[2]} {f[3]} <a href="{wc + f[4]}" target="_blank" rel="noopener">Kaynak</a></p>'
    h += f'<div class="ust2"><h3>{d["n"]}</h3>{"<span>" + d["k"] + "</span>" if d.get("k") else ""}</div>'
    h += f'<p class="dize">{d["v"]}</p>'
    if d.get("m"):
        h += "<ul>" + "".join(f"<li>{x}</li>" for x in d["m"]) + "</ul>"
    return h + f'<p>{d["a"]}</p></article>'


def status(d: dict) -> str:
    s = DURUM.get(d.get("s")) or UZAK.get(d.get("t"), "")
    return s + (", konum yaklaşık" if d.get("ol") else "")


def jsonld(data: dict, cfg: dict) -> str:
    url = cfg["url"]
    items = []
    for _, _, yerler in groups(data):
        for d in yerler:
            desc = plain(d["o"]) + (" Bugün: " + plain(d["g"]) if d.get("g") else "")
            if d.get("ol"):
                desc += " Konum yaklaşık."
            items.append({"@type": "ListItem", "position": len(items) + 1, "item": {
                "@type": "Place", "name": plain(d["n"]), "description": desc,
                "geo": {"@type": "GeoCoordinates", "latitude": d["p"][1], "longitude": d["p"][0]}}})
    graph = [
        {"@type": "WebSite", "@id": url + "#site", "url": url, "name": cfg["name"], "inLanguage": "tr"},
        {"@type": "WebPage", "@id": url, "url": url, "name": cfg["title"], "description": cfg["description"],
         "inLanguage": "tr", "isPartOf": {"@id": url + "#site"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": url + "og.jpg", "width": 1200, "height": 630},
         "about": cfg["about"], "mainEntity": {"@id": url + "#duraklar"}},
        {"@type": "ItemList", "@id": url + "#duraklar", "name": "Şiirlerde adı geçen yerler",
         "numberOfItems": len(items), "itemListElement": items},
    ]
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + body.replace("</", "<\\/") + "</script>"


def llms(data: dict, cfg: dict) -> str:
    n = len(data["D"]) + len(data["U"])
    t = [f"# {cfg['title']}", "", f"> {cfg['description']}", "",
         f"Tek sayfalık, Türkçe, etkileşimli bir harita: {cfg['url']}",
         f"{n} durak var. Her durak için ad, koordinat (enlem, boylam), durum, o günkü ve bugünkü hâli aşağıda.",
         "Şiirler telif altında olduğu için dizeler bu dosyada yok. Sayfada her yer için bir iki dize gösteriliyor.",
         "Durum bilgileri ve fotoğraf kaynakları sayfanın “Fotoğraflar ve belirsizlikler” bölümünde açıklanıyor.", ""]
    for ad, notu, yerler in groups(data):
        t += [f"## {plain(ad)}" + (f" ({plain(notu)})" if notu else ""), ""]
        for d in yerler:
            satir = f"- **{plain(d['n'])}** ({d['p'][1]}, {d['p'][0]}; {status(d)})"
            if d.get("si"):
                satir += f". Şiir: {plain(d['si'])}"
            satir += f". {'O gün' if d.get('g') else 'Yer'}: {plain(d['o'])}"
            if d.get("g"):
                satir += f" Bugün: {plain(d['g'])}"
            t.append(satir)
        t.append("")
    t += ["## Kaptan’ın masası", "", "“Kaptan” şiirinde yenip içilenler; tarifler ve notlar sayfada.", ""]
    t += [f"- {plain(d['n'])}" + (f" ({plain(d['y'][1])})" if d.get("y") else "") for d in data["MASA"] + data["SISE"]]
    t += ["", "## İlgili", ""] + [f"- [{a}]({u})" for a, u in cfg["related"]] + [""]
    return "\n".join(t)


def fill(page: str, old: str, new: str) -> str:
    if page.count(old) != 1:
        raise SystemExit(f"seo: expected exactly one {old!r} in the template")
    return page.replace(old, new)


def apply(page: str, src: Path, site: Path, cfg: dict) -> str:
    """Return the page with static content and JSON-LD added; write the crawler files into site/."""
    data = load(src)
    page = fill(page, '<div id="liste"></div>', f'<div id="liste">{list_html(data)}</div>')
    for key, kid in (("MASA", "tarif"), ("SISE", "sise")):
        old = f'<div class="izgara" id="{kid}"></div>'
        page = fill(page, old, old[:-6] + "".join(dish_html(d, data["WC"]) for d in data[key]) + "</div>")
    page = fill(page, "</head>", jsonld(data, cfg) + "</head>")
    url = cfg["url"]
    (site / "llms.txt").write_text(llms(data, cfg))
    # Without this the Worker serves llms.txt as text/plain with no charset and browsers garble the Turkish letters.
    (site / "_headers").write_text("/llms.txt\n  Content-Type: text/plain; charset=utf-8\n")
    (site / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n")
    (site / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"<url><loc>{url}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n</urlset>\n")
    return page
