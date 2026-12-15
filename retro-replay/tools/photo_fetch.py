"""Download picked Commons photos (key:idx,idx ...) at <=1920 px + write photos/credits.json
 python tools/photo_fetch.py episodes/<ep>/research/photos squire:2,3 ..."""
import sys, json, re, time, html, urllib.request, urllib.error
from pathlib import Path
from PIL import Image
d = Path(sys.argv[1]); C = json.loads((d/"candidates.json").read_text("utf8")); cf = d/"credits.json"
K = json.loads(cf.read_text("utf8")) if cf.exists() else {}
def get(u):
    for k in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0 (media research script)"}), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429,503): raise
            time.sleep(10*(k+1))
    raise RuntimeError("limited")
for a in sys.argv[2:]:
    key, ids = a.split(":")
    for i in map(int, ids.split(",")):
        n = f"{key}{i}"; o = d/"img"/f"{n}.jpg"; o.parent.mkdir(exist_ok=True); r = C[key][i]
        if not o.exists():
            u = r["url"] if r["w"] <= 1920 else re.sub(r"/\d+px-", "/1920px-", r["thumb"])
            try: t = d/"img"/"_t"; t.write_bytes(get(u)); im = Image.open(t).convert("RGB"); im.thumbnail((1920, 2000)); im.save(o, quality=88)
            except Exception as e: print("ERR", n, e, flush=True); continue
            time.sleep(1.2)
        w, h = Image.open(o).size
        K[n] = dict(w=w, h=h, title=r["title"][5:].rsplit(".",1)[0], artist=re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>","",r["artist"]))).strip()[:70], lic=r["lic"], page=r["page"])
        cf.write_text(json.dumps(K, indent=1), "utf8"); print(n, w, h, K[n]["lic"], flush=True)
print("DONE")
