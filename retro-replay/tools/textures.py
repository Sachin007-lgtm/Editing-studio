"""Paper grounds + side-border tile for the Retro Replay look -> brand/tex"""
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
O = Path(__file__).resolve().parent.parent / "brand/tex"; O.mkdir(parents=True, exist_ok=True)
r = np.random.default_rng(85)


def paper(name, rgb, amt=9, vig=.20):
    h, w = 1080, 1920
    a = np.zeros((h, w))
    for s, k in ((1, .5), (3, .7), (12, .8), (60, 1.1), (200, 1.2)):
        n = r.normal(size=(h // s + 2, w // s + 2))
        im = Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)
        x = np.asarray(im, float)
        a += k * (x - x.mean()) / x.std()
    f = np.asarray(Image.fromarray(np.clip(r.normal(size=(h, w)) * 40 + 128, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.6)), float) - 128
    y, x = np.mgrid[0:h, 0:w]
    d = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2))
    v = 1 - vig * np.clip(d - .35, 0, 1) ** 1.5
    im = np.clip((np.array(rgb)[None, None] + (a * amt / 2.2 + f * .16)[..., None]) * v[..., None], 0, 255).astype("uint8")
    Image.fromarray(im).save(O / f"{name}.jpg", quality=88)


paper("red", (205, 55, 38)); paper("mustard", (236, 176, 62)); paper("cream", (240, 226, 196), 7, .12); paper("petrol", (17, 76, 80), 7)
S = 4; W, H = 240, 270
t = Image.new("RGB", (W * S, H * S), (14, 66, 70)); d = ImageDraw.Draw(t); L = (33, 104, 106)


def wagon(ox, oy, k):
    P = [(0, 60), (2, 44), (12, 40), (62, 34), (88, 12), (96, 9), (196, 9), (204, 14), (214, 40), (216, 60)]
    d.line([((ox + x * k) * S, (oy + y * k) * S) for x, y in P] + [(ox * S, (oy + 60 * k) * S)], fill=L, width=int(2.6 * S), joint="curve")
    d.line([((ox + x * k) * S, (oy + y * k) * S) for x, y in [(72, 33), (92, 17), (198, 17), (206, 33), (72, 33)]], fill=L, width=int(2 * S), joint="curve")
    for wx in (46, 174):
        d.ellipse([(ox + (wx - 15) * k) * S, (oy + 45 * k) * S, (ox + (wx + 15) * k) * S, (oy + 75 * k) * S], outline=L, width=int(2.6 * S), fill=(14, 66, 70))


wagon(22, 30, .9); wagon(-98, 165, .9); wagon(142, 165, .9)
t.resize((W, H), Image.LANCZOS).save(O / "border.png")
