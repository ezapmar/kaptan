"""Download and crop the street-level photos listed in docs/street-photos.json.

Usage: python3 tools/street_photos.py [name ...] [--force]
Writes site/foto/sokak-<name>.jpg (900 px wide, about 4:3). macOS only (uses sips).
To add a photo: add an entry to the JSON (Commons title, crop in percent), run this,
then add the caption and credit to src/sokak.js.
"""
import json
import re
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent.parent
PHOTOS = json.loads((ROOT / "docs" / "street-photos.json").read_text())
UA = {"User-Agent": "photo-research-script/1.0"}


def fetch(url):
    """Wikimedia limits fast clients, so wait longer after each failure."""
    error = None
    for n in range(6):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
        except Exception as e:
            error = e
            time.sleep(5 * (n + 1))
    raise SystemExit(f"{url}: {error}")


def image_url(title):
    # Only listed thumbnail widths are served: 960 and 1920 work, 2560 returns 400.
    q = urllib.parse.urlencode(dict(action="query", format="json", titles=title, prop="imageinfo",
                                    iiprop="url|size", iiurlwidth=1920, maxlag=5))
    data = json.loads(fetch("https://commons.wikimedia.org/w/api.php?" + q))
    if "error" in data:
        raise SystemExit(f"{title}: {data['error']}")
    return next(iter(data["query"]["pages"].values()))["imageinfo"][0]["thumburl"]


def sips(*args):
    return subprocess.run(["sips", *map(str, args)], capture_output=True, text=True, check=True).stdout


def make(name, entry):
    out = ROOT / "site" / "foto" / f"sokak-{name}.jpg"
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "src.jpg"
        src.write_bytes(fetch(image_url(entry["commons_title"])))
        w, h = map(int, re.findall(r": (\d+)", sips("-g", "pixelWidth", "-g", "pixelHeight", src)))
        c = entry["crop"]
        left, top, cw = int(w * c["left_pct"] / 100), int(h * c["top_pct"] / 100), int(w * c["width_pct"] / 100)
        ch = min(int(cw * .75), h - top)
        sips("-c", ch, cw, "--cropOffset", top, left, src, "--out", out)
        sips("--resampleWidth", 900, "-s", "formatOptions", 70, out)
    print(out.name)


if __name__ == "__main__":
    force = "--force" in sys.argv
    for n in [a for a in sys.argv[1:] if a != "--force"] or list(PHOTOS):
        if force or not (ROOT / "site" / "foto" / f"sokak-{n}.jpg").exists():
            make(n, PHOTOS[n])
            time.sleep(1.5)
