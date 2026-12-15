"""Slow, polite Commons photo search -> candidates.json + contact sheets. queries.txt: one 'key: query' per line.
 python tools/photo_hunt.py episodes/<ep>/research/photos/queries.txt"""
import sys, json, time, io, urllib.request, urllib.error, urllib.parse
from pathlib import Path
from PIL import Image, ImageDraw
UA = {"User-Agent": "Mozilla/5.0 (media research script)"}
def fetch(u):
    for k in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): raise
            time.sleep(max(float(e.headers.get("Retry-After") or 0), 8 * (k + 1)))
    raise RuntimeError("rate limited " + u)
qf = Path(sys.argv[1]); out = qf.parent; cj = out / "candidates.json"
C = json.loads(cj.read_text("utf8")) if cj.exists() else {}
for line in qf.read_text("utf8").splitlines():
    if ":" not in line: continue
    key, q = [x.strip() for x in line.split(":", 1)]
    if key in C: continue
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=14, prop="imageinfo", iiprop="url|size|mime|extmetadata", iiurlwidth=320))
    for k in range(5):
        d = json.loads(fetch(u))
        if "error" not in d: break
        time.sleep(8 * (k + 1))
    else: print("ERR", key, d["error"], flush=True); continue
    rows = []
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p["index"]):
        if "imageinfo" not in p: continue
        i = p["imageinfo"][0]
        if i["mime"] not in ("image/jpeg", "image/png", "image/tiff", "image/webp") or i["width"] < 640: continue
        m = i.get("extmetadata", {}); g = lambda k: m.get(k, {}).get("value", "")
        rows.append(dict(title=p["title"], w=i["width"], h=i["height"], thumb=i.get("thumburl"), url=i["url"], page=i["descriptionurl"], lic=g("LicenseShortName"), artist=g("Artist"), date=g("DateTimeOriginal")[:20]))
    rows = rows[:8]; sh = Image.new("RGB", (8 * 250, 215), "#222"); dr = ImageDraw.Draw(sh)
    for n, r in enumerate(rows):
        try:
            im = Image.open(io.BytesIO(fetch(r["thumb"]))).convert("RGB"); im.thumbnail((246, 190)); sh.paste(im, (n * 250, 22))
        except Exception as e: r["err"] = str(e)
        dr.text((n * 250 + 3, 3), f"{key} {n} {r['w']}x{r['h']}", fill="yellow"); time.sleep(0.4)
    sh.save(out / f"s_{key}.jpg", quality=82); C[key] = rows; cj.write_text(json.dumps(C, indent=1), "utf8")
    print(key, len(rows), flush=True); time.sleep(1.5)
ks = [k for k in C if C[k]]
for a in range(0, len(ks), 9):
    g = ks[a:a + 9]; S = Image.new("RGB", (2000, 215 * len(g)))
    for j, k in enumerate(g): S.paste(Image.open(out / f"s_{k}.jpg"), (0, j * 215))
    S.save(out / f"sheet_{a//9:02d}.jpg", quality=80)
print("DONE", len(ks))
