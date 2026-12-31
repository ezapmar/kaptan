#!/usr/bin/env python3
"""Café de l'Écluse görseli: docs/gorsel/ecluse.html (1080x1350).
`story` argümanıyla Instagram hikâyesi: docs/gorsel/ecluse-story.html (1080x1920),
üstte ve altta Instagram arayüzü için boş pay bırakır.
Haritanın renkleri, yazı tipleri ve işaretleri src/tpl.html ile aynı.
PNG: Chrome --headless --screenshot --window-size=1080,1350 ile alınır."""
import json, math, random, pathlib, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
G = json.load(open(KOK / 'src/geo.json'))
L0, B1, K, C = 2.222, 48.906, 7650, math.cos(math.radians(48.86))
P = lambda lon, lat: ((lon - L0) * C * K, (B1 - lat) * K)

STORY = 'story' in sys.argv[1:]
W, H, Z = (1080, 1920, 7.6) if STORY else (1080, 1350, 7.4)
# üst yazının tepesi, metnin alt boşluğu, haritanın eridiği yer, üst karartma, yağmurun indiği yer
UST, ALT, ERI, BAS, YAG = (250, 310, 1090, 420, 1150) if STORY else (52, 54, 858, 170, 800)
ex, ey = P(2.343528, 48.853984)          # Café de l'Écluse
OX, OY = (500, 610) if STORY else (500, 392)                         # kahvenin görseldeki yeri
tr = f'translate({OX - ex * Z:.1f},{OY - ey * Z:.1f}) scale({Z})'

# komşu duraklar: ad, konum, durum, konumu tahmin mi, etiket solda mı
KOMSU = [
    ('Châtelet metrosu', (2.3474, 48.8584), 'acik', 0, 0),
    ('Saint-Jacques Kulesi', (2.3490, 48.8580), 'acik', 0, 0),
    ('La Samaritaine', (2.3425, 48.8590), 'acik', 0, 1),
    ('Seine kıyısı', (2.3404, 48.8575), 'acik', 1, 1),
    ('Seine kitapçıları', (2.3378, 48.8571), 'acik', 1, 1),
    ('Saint-Michel', (2.3440, 48.8532), 'belirsiz', 1, 0),
    ('Dupont', (2.342933, 48.850414), 'yok', 1, 0),
]


def isaret(ad, p, s, ol, sol):
    x, y = P(*p)
    x, y = OX + (x - ex) * Z, OY + (y - ey) * Z
    dolu = s == 'acik' and not ol
    return (f'<g transform="translate({x:.1f},{y:.1f})" opacity=".5">'
            f'{"" if s == "yok" else "<circle r=\"30\" fill=\"url(#ha)\" opacity=\".5\"/>"}'
            f'<circle r="{8 if dolu else 8.5}" fill="{"var(--lila)" if dolu else "var(--bg)"}" '
            f'stroke="{"var(--bakir)" if s == "yok" else "var(--lila)"}" stroke-width="2.6" '
            f'{"stroke-dasharray=\"4 3\"" if ol else ""}/>'
            f'<text y="6" x="{-17 if sol else 17}" {"text-anchor=\"end\"" if sol else ""}>{ad}</text></g>')


random.seed(1951)
yagmur = ''.join(
    f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - l * .135:.0f}" y2="{y + l:.0f}"/>'
    for x, y, l in ((random.random() * W, random.random() * YAG, 14 + random.random() * 24)
                    for _ in range(90)))

html = f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<title>Café de l’Écluse: Kaptan haritası</title>
<link href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400;500;700&family=Alegreya:ital@1&family=Yeseva+One&display=swap" rel="stylesheet">
<style>
:root{{--bg:#19131b;--city:#231b26;--st:#3a2f3e;--bl:#5d4c62;--su:#0c0f0e;--suk:#57504f;--ink:#f1e9ef;--dim:#b9a9b8;--lila:#cfa9ee;--bakir:#d58a5c;--kart:#2a202d;--yag:rgba(225,208,228,.36)}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:var(--bg)}}
#g{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:var(--bg);color:var(--ink);font:27px/1.42 "Alegreya Sans",system-ui,sans-serif}}
#g>svg{{position:absolute;left:0;top:0}}
svg text{{font:500 23px "Alegreya Sans",sans-serif;fill:var(--ink);paint-order:stroke;stroke:var(--bg);stroke-width:6px;stroke-linejoin:round}}
.ust{{position:absolute;left:64px;top:{UST}px;right:64px;display:flex;justify-content:space-between;align-items:baseline;text-shadow:0 0 14px var(--bg),0 0 5px var(--bg)}}
.ust b{{font:400 40px/1 "Yeseva One",Georgia,serif}}
.ust span{{font-size:23px;color:var(--dim)}}
.alt{{position:absolute;left:64px;right:64px;bottom:{ALT}px}}
h1{{font:400 92px/1.02 "Yeseva One",Georgia,serif;margin:0}}
.dize{{font:italic 39px/1.34 Alegreya,Georgia,serif;color:var(--lila);margin:24px 0 30px}}
dl{{display:grid;grid-template-columns:92px 1fr;gap:12px 14px;margin:0}}
dd{{text-wrap:pretty}}.blm{{margin:0 0 10px;color:var(--dim);font-size:24px}}
dt{{color:var(--bakir);font-weight:700}}dd{{margin:0}}
.dip{{display:flex;justify-content:space-between;align-items:center;margin-top:34px;padding-top:20px;border-top:1px solid var(--st);font-size:22px;color:var(--dim)}}
.dip span{{display:flex;align-items:center;gap:12px}}
.dip b{{color:var(--ink);font-weight:700}}
</style></head><body>
<div id="g">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">
<defs>
<radialGradient id="ha"><stop offset="0" stop-color="#cfa9ee" stop-opacity=".75"/><stop offset=".35" stop-color="#cfa9ee" stop-opacity=".26"/><stop offset="1" stop-color="#cfa9ee" stop-opacity="0"/></radialGradient>
<linearGradient id="sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19131b" stop-opacity="0"/><stop offset=".8" stop-color="#19131b"/></linearGradient>
<linearGradient id="bas" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19131b" stop-opacity=".85"/><stop offset="1" stop-color="#19131b" stop-opacity="0"/></linearGradient>
</defs>
<g transform="{tr}">
<path d="{G['arr']}" fill="var(--city)" stroke="var(--city)" stroke-width="2"/>
<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{G['small']}" stroke="var(--st)" stroke-width="1.6" vector-effect="non-scaling-stroke"/><path d="{G['big']}" stroke="var(--bl)" stroke-width="2.8" vector-effect="non-scaling-stroke"/></g>
<path d="{G['eau']}" fill="var(--su)" stroke="var(--suk)" stroke-width="1.4" vector-effect="non-scaling-stroke"/>
</g>
{''.join(isaret(*k) for k in KOMSU)}
<g transform="translate({OX},{OY})"><circle r="17" fill="var(--bg)" stroke="var(--bakir)" stroke-width="5"/></g>
<g stroke="var(--yag)" stroke-width="1.5">{yagmur}</g>
<rect y="0" width="{W}" height="{BAS}" fill="url(#bas)"/>
<rect y="{ERI - 298}" width="{W}" height="300" fill="url(#sol)"/>
<rect y="{ERI}" width="{W}" height="{H - ERI}" fill="var(--bg)"/>
</svg>
<div class="ust"><b>Kaptan</b><span>Attilâ İlhan’ın şiirindeki Paris</span></div>
<div class="alt">
<p class="blm">İkinci bölüm</p>
<h1>Café de l’Écluse</h1>
<p class="dize">kapısında bir gemici feneri asılmış duruyor<br>seine gemicileri her akşam burada toplanırlar</p>
<dl>
<dt>O gün</dt><dd>15 quai des Grands-Augustins. Mavnacıların kahvesiydi, Şubat 1951’de kabare oldu.</dd>
<dt>Bugün</dt><dd>Kabare 1975’te kapandı, yerinde 1978’den 2017’ye kadar bir şarap barı vardı. Aynı adreste şimdi Wine O’Clock adlı şarap ve tapas barı var.</dd>
</dl>
<div class="dip"><span><svg width="26" height="26" viewBox="-13 -13 26 26" style="position:static"><circle r="8.5" fill="var(--bg)" stroke="var(--bakir)" stroke-width="2.8"/></svg>boş nokta: artık yok</span><b>kaptan.ucer.us</b></div>
</div>
</div>
</body></html>'''

cikti = KOK / ('docs/gorsel/ecluse-story.html' if STORY else 'docs/gorsel/ecluse.html')
cikti.parent.mkdir(parents=True, exist_ok=True)
cikti.write_text(html)
print(cikti, len(html))
