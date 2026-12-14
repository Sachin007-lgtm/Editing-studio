"""Contact sheets with EXACT source times (select filter + showinfo), shot cuts marked.
Usage: python tools/sheet2.py <id> [--step 2] [--from 0 --to 9999] [--out DIR]
Each tile is labelled with the frame's real pts; a red bar on the left edge = first tile after a shot cut
(from research/sources/<id>.shots.json, if present)."""
import argparse, glob, json, os, re, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "sources"

ap = argparse.ArgumentParser()
ap.add_argument("id"); ap.add_argument("--step", type=float, default=2.0)
ap.add_argument("--from", dest="t0", type=float, default=0.0); ap.add_argument("--to", dest="t1", type=float, default=99999)
ap.add_argument("--out", default=str(ROOT / "episodes/e02-rules/research/sheets"))
ap.add_argument("--cols", type=int, default=10); ap.add_argument("--rows", type=int, default=7)
a = ap.parse_args()
out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
tmp = out / f"_tmp_{a.id}"; tmp.mkdir(exist_ok=True)
for f in tmp.glob("*.jpg"): f.unlink()
r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(a.t0), "-to", str(a.t1), "-copyts", "-i", str(SRC / f"{a.id}.mp4"), "-vf",
                    f"select='isnan(prev_selected_t)+gte(t-prev_selected_t\\,{a.step - 0.01})',showinfo,scale=256:-1", "-vsync", "vfr",
                    str(tmp / "f_%05d.jpg")], capture_output=True, text=True)
pts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]
files = sorted(tmp.glob("f_*.jpg"))
cuts = []
sj = SRC / f"{a.id}.shots.json"
if sj.exists():
    cuts = [s[0] for s in json.loads(sj.read_text())["shots"]]
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 17)
per = a.cols * a.rows
prev = None
for p in range(0, len(files), per):
    chunk = files[p:p + per]
    w, h = Image.open(chunk[0]).size
    sheet = Image.new("RGB", (w * a.cols, h * a.rows))
    for i, fn in enumerate(chunk):
        t = pts[p + i] if p + i < len(pts) else -1
        im = Image.open(fn); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 66, 21], fill="black"); d.text((3, 1), f"{t:.1f}", fill="yellow", font=font)
        if prev is not None and any(prev < c <= t for c in cuts):
            d.rectangle([0, 0, 5, h], fill="red")
        prev = t
        sheet.paste(im, ((i % a.cols) * w, (i // a.cols) * h))
    name = out / f"{a.id}_{int(a.t0)}_{p // per}.jpg"
    sheet.save(name, quality=78)
    print(name)
for f in tmp.glob("*.jpg"): f.unlink()
tmp.rmdir()
