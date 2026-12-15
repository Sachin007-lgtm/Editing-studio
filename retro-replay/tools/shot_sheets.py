"""Contact sheets of clean shots (>=1.2 s): label = source@in-point +length. python tools/shot_sheets.py <out_prefix> src[:max] ..."""
import sys, subprocess, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
from shots_index import shots, SRC
pre, args = sys.argv[1], sys.argv[2:]
J = []
for a in args:
    s, _, m = a.partition(":"); m = int(m or 40)
    L = [x for x in shots(s) if x[1] - x[0] >= 1.2]
    M = []
    for x in L:   # long takes get several looks
        n = min(8, max(1, int((x[1] - x[0]) // 6)))
        M += [(x[0] + (x[1] - x[0]) * k / n, x[1]) for k in range(n)]
    if len(M) > m: M = [M[int(i * len(M) / m)] for i in range(m)]
    J += [(s, p, q) for p, q in M]
def th(j):
    s, p, q = j
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{p + min(0.6, (q-p)/2):.2f}", "-i", str(SRC / f"{s}.mp4"), "-frames:v", "1", "-vf", "scale=236:133:force_original_aspect_ratio=decrease", "-f", "image2pipe", "-c:v", "mjpeg", "-"], capture_output=True).stdout
    try: return Image.open(io.BytesIO(r)).convert("RGB")
    except Exception: return Image.new("RGB", (236, 133), "red")
with ThreadPoolExecutor(10) as ex: T = list(ex.map(th, J))
PER = 96
for k in range(0, len(J), PER):
    c = J[k:k + PER]; S = Image.new("RGB", (8 * 240, (len(c) + 7) // 8 * 152), "black"); d = ImageDraw.Draw(S)
    for i, (j, t) in enumerate(zip(c, T[k:])):
        x, y = i % 8 * 240, i // 8 * 152; S.paste(t, (x, y + 15)); d.text((x + 2, y + 1), f"{j[0]} @{j[1]:.1f} +{j[2]-j[1]:.1f}", fill="yellow")
    f = f"{pre}_{k//PER}.jpg"; S.save(f, quality=82); print(f, len(c))
