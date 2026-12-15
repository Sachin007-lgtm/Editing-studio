"""Contact sheets of the BUILT project: one frame per shot + three per title card.
python tools/proof.py seg-00 [--cols 5]  -> episodes/<ep>/proof/<seg>_NN.jpg   (no render; HyperFrames snapshot)"""
import sys, subprocess, shutil, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build
from PIL import Image, ImageDraw, ImageFont
CLI = Path.home() / ".gemini/config/skills/hyperframes/scripts/plugin-cli.mjs"
g = next(x for x in map(build.Seg, build.edit.ACTS) if x.id.startswith(sys.argv[1]))
P = build.EP / "segments" / g.id; O = build.EP / "proof"; O.mkdir(exist_ok=True); D = O / "_tmp" / g.id
shutil.rmtree(D, ignore_errors=True); D.mkdir(parents=True)
T = []
for a, d, k in g.cards: T += [(a + .3, f"card {k}"), (a + d - .5, f"card {k}")]
for s in g.shots: T.append((s["t"] + s["d"] * (.8 if s["k"] == "g" or "st" in s else .62), f"sc{s['n']} {s['k']}:{s['s']}@{next((x.get('t') for x in build.edit.E[s['n']] if x.get('s')==s['s']), '')}"))
if hasattr(g, "end"): T += [(g.end[0] + 3, "end"), (g.end[0] + 13, "credits")]
T.sort(); T = [(round(t, 2), l) for t, l in T]
for i in range(0, len(T), 14):
    r = subprocess.run(["node", str(CLI), "snapshot", str(P), "--at", ",".join(str(t) for t, _ in T[i:i+14]), "--no-end", "--keep", "-o", str(D)], capture_output=True, text=True, encoding="utf8", errors="replace")
    if r.returncode: print(r.stdout[-600:], r.stderr[-600:])
F = ImageFont.truetype("arialbd.ttf", 17); C, W, H = 4, 480, 270
have = {float(p.stem[3:-1]): p for p in D.rglob("at-*s.png")}
for pg in range(0, len(T), 24):
    L = T[pg:pg+24]; im = Image.new("RGB", (C * W, -(-len(L) // C) * (H + 24)), "black"); d = ImageDraw.Draw(im)
    for q, (t, l) in enumerate(L):
        x, y = q % C * W, q // C * (H + 24); p = min(have, key=lambda z: abs(z - t), default=None)
        if p is not None and abs(p - t) < .02: im.paste(Image.open(have[p]).convert("RGB").resize((W, H)), (x, y + 24))
        d.text((x + 4, y + 2), f"{t:.1f}  {l}", font=F, fill="yellow")
    im.save(O / f"{g.id[:6]}_{pg//24}.jpg", quality=86)
print(g.id, len(T), "frames", len(have), "captured")
