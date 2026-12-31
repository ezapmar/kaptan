#!/usr/bin/env python3
"""Dupont share image: the map lit like a street lamp around the marked place,
the other stops of the poem as unlabelled dots, rain, a thread of cigarette smoke,
then the name, one verse and our link.
No argument: Instagram story, docs/gorsel/dupont-story.html (1080x1920), with room
left at the top and bottom for the Instagram interface.
`x`: X (Twitter) post, docs/gorsel/dupont-x.html (1600x900).
Colours, typefaces and the marker are those of src/tpl.html (night theme).
PNG: Chrome --headless --screenshot --window-size=W,H on the HTML file."""
import json, math, pathlib, random, re, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
G = json.load(open(KOK / 'src/geo.json'))
L0, B1, K, C = 2.222, 48.906, 7650, math.cos(math.radians(48.86))
P = lambda lon, lat: ((lon - L0) * C * K, (B1 - lat) * K)

X = 'x' in sys.argv[1:]
AD, YER, LINK = 'Dupont', (2.324756, 48.843392), 'kaptan.ucer.us'
UST = 'Montparnasse, 1950'
DIZE = 'dupont’daki kızlar yalnız cıgara içerek yaşıyorlar'
# canvas, zoom, marker position, name size, radius of the lamp light
W, H, Z, OX, OY, PUNTO, ISIK = (1600, 900, 4.2, 1090, 400, 176, 620) if X else (1080, 1920, 4.4, 560, 760, 200, 760)
ex, ey = P(*YER)
tr = f'translate({OX - ex * Z:.1f},{OY - ey * Z:.1f}) scale({Z})'
S = lambda lon, lat: (OX + (P(lon, lat)[0] - ex) * Z, OY + (P(lon, lat)[1] - ey) * Z)

# the other Paris stops of the poem, straight from the site data: dots without names
veri = (KOK / 'src/data.js').read_text()
duraklar = ''
for kimlik, lon, lat in re.findall(r"\{id:'(\w+)',[^\n]*?p:\[([\d.-]+),([\d.-]+)\]", veri):
    lon, lat = float(lon), float(lat)
    if kimlik == 'dupont' or not (2.22 < lon < 2.48 and 48.80 < lat < 48.91):
        continue
    x, y = S(lon, lat)
    duraklar += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="url(#lila)"/>'
                 f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6.5" fill="#cfa9ee"/>')

random.seed(1950)
yagmur = ''.join(
    f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - l * .135:.0f}" y2="{y + l:.0f}"/>'
    for x, y, l in ((random.random() * W, random.random() * H, 16 + random.random() * 30)
                    for _ in range(150 if X else 170)))

if X:   # text block bottom left, map sinks into the dark on the left and at the bottom
    yazi = 'left:84px;bottom:70px;width:900px'
    perde = (f'<rect width="{W}" height="{H}" fill="url(#yan)"/>'
             f'<rect y="{H - 460}" width="{W}" height="460" fill="url(#alt)"/>')
else:   # text block above the Instagram reply bar
    yazi = 'left:72px;right:72px;bottom:318px'
    perde = (f'<rect y="0" width="{W}" height="320" fill="url(#ust)"/>'
             f'<rect y="{H - 1120}" width="{W}" height="830" fill="url(#alt)"/>'
             f'<rect y="{H - 291}" width="{W}" height="291" fill="var(--bg)"/>')

harita = lambda st, bl, k: (
    f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
    f'<path d="{G["small"]}" stroke="{st}" stroke-width="{1.6 * k}" vector-effect="non-scaling-stroke"/>'
    f'<path d="{G["big"]}" stroke="{bl}" stroke-width="{2.8 * k}" vector-effect="non-scaling-stroke"/></g>')

html = f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<title>{AD}: Kaptan haritası</title>
<link href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@500;700&family=Alegreya:ital@1&family=Yeseva+One&display=swap" rel="stylesheet">
<style>
:root{{--bg:#19131b;--city:#231b26;--st:#3a2f3e;--bl:#5d4c62;--su:#0c0f0e;--suk:#57504f;--ink:#f1e9ef;--lila:#cfa9ee;--bakir:#d58a5c}}
html,body{{margin:0;background:var(--bg)}}
#g{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:var(--bg);color:var(--ink)}}
#g>svg{{position:absolute;left:0;top:0}}
.yazi{{position:absolute;{yazi}}}
.ust{{font:700 30px/1 "Alegreya Sans",system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--bakir);margin:0 0 18px;display:flex;align-items:center;gap:18px}}
.ust::before{{content:"";width:64px;height:3px;background:var(--bakir)}}
h1{{font:400 {PUNTO}px/.96 "Yeseva One",Georgia,serif;margin:0 0 22px -7px;text-shadow:0 0 60px rgba(213,138,92,.35)}}
.dize{{font:italic {40 if X else 44}px/1.3 Alegreya,Georgia,serif;color:var(--lila);margin:0 0 40px;text-wrap:balance}}
.link{{display:inline-flex;align-items:center;gap:16px;font:700 38px/1 "Alegreya Sans",system-ui,sans-serif;color:var(--bg);background:var(--bakir);padding:18px 30px 20px;border-radius:999px;margin:0;box-shadow:0 0 50px rgba(213,138,92,.4)}}
</style></head><body>
<div id="g">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">
<defs>
<radialGradient id="lamba"><stop offset="0" stop-color="#f3b587" stop-opacity=".5"/><stop offset=".25" stop-color="#d58a5c" stop-opacity=".2"/><stop offset=".6" stop-color="#d58a5c" stop-opacity=".06"/><stop offset="1" stop-color="#d58a5c" stop-opacity="0"/></radialGradient>
<radialGradient id="aydin"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="lila"><stop offset="0" stop-color="#cfa9ee" stop-opacity=".5"/><stop offset="1" stop-color="#cfa9ee" stop-opacity="0"/></radialGradient>
<mask id="isik" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><circle cx="{OX}" cy="{OY}" r="{ISIK}" fill="url(#aydin)"/></mask>
<linearGradient id="alt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19131b" stop-opacity="0"/><stop offset=".8" stop-color="#19131b"/></linearGradient>
<linearGradient id="ust" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19131b" stop-opacity=".9"/><stop offset="1" stop-color="#19131b" stop-opacity="0"/></linearGradient>
<linearGradient id="yan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#19131b" stop-opacity=".94"/><stop offset=".5" stop-color="#19131b" stop-opacity="0"/></linearGradient>
<linearGradient id="duman" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="-520"><stop offset="0" stop-color="#f1e9ef" stop-opacity=".5"/><stop offset="1" stop-color="#f1e9ef" stop-opacity="0"/></linearGradient>
<filter id="bulut" x="-200%" y="-20%" width="500%" height="140%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="bulut2" x="-200%" y="-20%" width="500%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<g transform="{tr}">
<path d="{G['arr']}" fill="var(--city)" stroke="var(--city)" stroke-width="2"/>
{harita('var(--st)', 'var(--bl)', 1)}
<path d="{G['eau']}" fill="var(--su)" stroke="var(--suk)" stroke-width="1.4" vector-effect="non-scaling-stroke"/>
</g>
<g mask="url(#isik)"><g transform="{tr}">{harita('#8a6f86', '#e9b48f', 1.25)}</g></g>
<circle cx="{OX}" cy="{OY}" r="{ISIK}" fill="url(#lamba)"/>
{duraklar}
<g stroke="rgba(225,208,228,.3)" stroke-width="1.5">{yagmur}</g>
{perde}
<g transform="translate({OX},{OY})">
<g fill="none" stroke="url(#duman)" stroke-linecap="round">
<path d="M4,-34 C46,-110 -52,-170 8,-262 S-44,-400 30,-520" stroke-width="16" filter="url(#bulut)"/>
<path d="M4,-34 C40,-104 -40,-176 12,-256 S-30,-392 22,-500" stroke-width="3.5" filter="url(#bulut2)"/>
</g>
<circle r="150" fill="none" stroke="var(--bakir)" stroke-width="1.5" opacity=".18"/>
<circle r="98" fill="none" stroke="var(--bakir)" stroke-width="2" opacity=".32"/>
<circle r="56" fill="none" stroke="var(--bakir)" stroke-width="2.5" opacity=".55"/>
<circle r="25" fill="var(--bg)" stroke="var(--bakir)" stroke-width="8"/>
<circle r="7" fill="#f3b587"/>
</g>
</svg>
<div class="yazi"><p class="ust">{UST}</p><h1>{AD}</h1><p class="dize">{DIZE}</p><p class="link">{LINK}<svg width="34" height="22" viewBox="0 0 34 22" style="position:static"><path d="M1 11h30M22 2l9 9-9 9" fill="none" stroke="#19131b" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg></p></div>
</div>
</body></html>'''

cikti = KOK / ('docs/gorsel/dupont-x.html' if X else 'docs/gorsel/dupont-story.html')
cikti.parent.mkdir(parents=True, exist_ok=True)
cikti.write_text(html)
print(cikti, len(html))
