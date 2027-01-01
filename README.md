# kaptan.ucer.us

Interactive map of the places named in Attilâ İlhan's poem "Kaptan". One static page, no framework.

- `src/data.js`: venues, verses, photo credits and links. `src/tpl.html`: page. `src/geo.json`: map geometry.
- `python3 build.py` writes `site/index.html`, and through `tools/seo.py` the crawler files: `site/llms.txt`, `site/sitemap.xml`, `site/robots.txt`. Needs `node`.
- `tools/seo.py` (same file in both poem-map repos) also puts the venue list into the page as static HTML and adds JSON-LD, because LLM crawlers do not run the page script. The script overwrites that static list on load. `llms.txt` and JSON-LD carry no verse.
- `npx wrangler deploy` publishes `site/` to the `kaptan` Worker at kaptan.ucer.us.

Photographs: Roger Henrard, Musée Carnavalet, CC0. Utrillo card: "Rue du Mont-Cenis" (1910-1912), public domain, illustrative only. Streets and river: Ville de Paris open data (ODbL).
Coastlines: Natural Earth. "Kaptan'ın masası" (food and drink in the poem) lives in `MASA` (recipes) and `SISE` (products) in `src/data.js`; photos `site/foto/masa-*.jpg`: Van de Poll, Nationaal Archief (CC0); BnF 1945 map and 1931 ad (public domain); Cointreau 1885 filing photo by GaelCate (CC BY-SA 4.0). No Gauloises pack photo: the Jacno drawing is in copyright.
The poem is in copyright: show one or two lines per place, never the full text.

Visits: Cloudflare Web Analytics, manual snippet at the end of `src/tpl.html` (this page only, not ucer.us).

Street-level photos: `src/sokak.js`, files `site/foto/sokak-*.jpg`. Order per card: period photos first, present-day photos (caption starts with "Bugün.") next, aerial view last. Rule set by the owner on 14 December 2026 for anything added from then on: a period photo must date from 1951 or earlier and show the place itself; no look-alikes. Pictures already on the site that day (the "Temsilî" ones, 1952 aerials, 1965 booksellers) stay. Present-day photos also show the place itself. Sources and crops of the photos added that day: `docs/street-photos.json`; `python3 tools/street_photos.py` rebuilds them. Van de Poll (CC0), Agence Rol (public domain), Fortepan (CC BY-SA 3.0) and Commons; each card carries its own credit. Captions say "Temsilî" when the picture is not the place in the poem. The 1948 terrace is Café Capoulade (63 boulevard Saint-Michel): identified from the mirrored awning text and the Panthéon behind it.

## Change and publish

1. Edit `src/`, then `python3 build.py`.
2. `node tools/check_data.mjs`: statuses, photo files, credits, dashes. Must print `ok`.
3. Serve `site/` locally and run `tools/browser_check.js` in the console at 1280x800 and 390x844.
4. `npx wrangler deploy`, then compare the live page with `site/index.html`.

## Venue fields (`D` Paris, `U` far places)

`id`, `n` name, `p` [lon, lat], `v` verse lines, `o` then, `g` today, `l` links.
- `s`: status and lamp colour. `acik` lilac, `yok` copper (closed), `belirsiz` dashed. Never store anything else here.
- `ol:1`: position is a guess, dashed ring.
- `f`: aerial photo. `sokak`: street-level photos, filled from `src/sokak.js`. `r`: painting (Utrillo).
- `b`: part of the poem (1 to 5). `SIRA`: order of the venue list, by first verse.

## Records

The verification log for both sites is `~/projects/attilailhan/docs/VERIFICATION.md`. Sources of the older street photos are in `~/projects/attilailhan/docs/street-photos.json`; the ones added on 14 December 2026 are in `docs/street-photos.json` here, with a copy of the photo script in `tools/`. Local git repository, no remote.

## Lisans

Kaynağı açık, ticari kullanıma kapalı. Kod PolyForm Noncommercial 1.0.0 (`LICENSE`), metin ve veri CC BY-NC-SA 4.0 (`LICENSE-CONTENT`). Alıntılar, fotoğraflar ve harita verisi gibi başkalarına ait içerik bu lisansların dışındadır; ayrıntı `NOTICE.md`, katkı koşulları `CONTRIBUTING.md`.
