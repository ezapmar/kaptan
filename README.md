# kaptan.ucer.us

Interactive map of the places named in Attilâ İlhan's poem "Kaptan". One static page, no framework.

- `src/data.js`: venues, verses, photo credits and links. `src/tpl.html`: page. `src/geo.json`: map geometry.
- `python3 build.py` writes `site/index.html`.
- `npx wrangler deploy` publishes `site/` to the `kaptan` Worker at kaptan.ucer.us.

Photographs: Roger Henrard, Musée Carnavalet, CC0. Utrillo card: "Rue du Mont-Cenis" (1910-1912), public domain, illustrative only. Streets and river: Ville de Paris open data (ODbL).
Coastlines: Natural Earth. "Kaptan'ın masası" (food and drink in the poem) lives in `MASA` (recipes) and `SISE` (products) in `src/data.js`; photos `site/foto/masa-*.jpg`: Van de Poll, Nationaal Archief (CC0); BnF 1945 map and 1931 ad (public domain); Cointreau 1885 filing photo by GaelCate (CC BY-SA 4.0). No Gauloises pack photo: the Jacno drawing is in copyright.
The poem is in copyright: show one or two lines per place, never the full text.

Visits: Cloudflare Web Analytics, manual snippet at the end of `src/tpl.html` (this page only, not ucer.us).

Street-level photos: `src/sokak.js`, files `site/foto/sokak-*.jpg`. Van de Poll (CC0), Agence Rol (public domain), Fortepan (CC BY-SA 3.0) and Commons; each card carries its own credit. Captions say "Temsilî" when the picture is not the place in the poem. The 1948 terrace is Café Capoulade (63 boulevard Saint-Michel): identified from the mirrored awning text and the Panthéon behind it.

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

The verification log and the street photo sources for both sites are kept in `~/projects/attilailhan/docs/` (`VERIFICATION.md`, `street-photos.json`), the photo script in `~/projects/attilailhan/tools/`. Local git repository, no remote.
