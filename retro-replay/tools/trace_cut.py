"""Title-card cut-outs: hand-traced outline (1200 px wide coordinates) -> B&W subject with a cream sticker edge.
   python tools/trace_cut.py [--ep <name>] [name ...]   -> brand/card/<name>.png (shared by every episode)
The outlines live in episodes/<ep>/cutouts.py (T and MATTED); photos come from that episode's research/photos/img."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ep import R, EP
sys.path.insert(0, str(EP)); from cutouts import T, MATTED
ONLY = set(sys.argv[1:])
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
IMG = EP/"research/photos/img"; OUT = R/"brand/card"; OUT.mkdir(exist_ok=True)
for n, pts in T.items():
    if ONLY and n not in ONLY: continue
    im = Image.open(IMG/f"{n}.jpg").convert("RGB"); k = im.width/1200; S = 2
    m = Image.new("L", (im.width*S, im.height*S)); ImageDraw.Draw(m).polygon([(x*k*S, y*k*S) for x, y in pts], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(5)).point(lambda v: max(0, min(255, (v-96)*4))).resize(im.size, Image.LANCZOS)
    finish = (im, m)
    g = ImageEnhance.Contrast(ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)).enhance(1.15)
    pad = 24; W, H = im.width+2*pad, im.height+2*pad
    M = Image.new("L", (W, H)); M.paste(m, (pad, pad)); e = M.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(5)).point(lambda v: max(0, min(255, (v-90)*5)))
    o = Image.new("RGBA", (W, H), (246, 233, 207, 0)); o.putalpha(e)
    s = Image.new("RGBA", (W, H)); s.paste(ImageOps.colorize(g, "#1c1512", "#fbf3df"), (pad, pad)); s.putalpha(M)
    o = Image.alpha_composite(o, s); o = o.crop(o.getchannel("A").getbbox()); o.thumbnail((1500, 1400)); o.save(OUT/f"{n}.png"); print(n, o.size)
for n, extra in MATTED.items():   # already cut by the HyperFrames matte tool
    if ONLY and n not in ONLY: continue
    c = Image.open(R/f"brand/cut/{n}.png"); c = c.crop(c.getchannel("A").point(lambda v: 255*(v > 40)).getbbox()); pad = 24
    M = Image.new("L", (c.width+48, c.height+48)); M.paste(c.getchannel("A").point(lambda v: 255 if v > 110 else 0), (pad, pad))
    for a, b, c2, e2 in extra: ImageDraw.Draw(M).ellipse([pad+a, pad+b, pad+c2, pad+e2], fill=255)
    e = M.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(5)).point(lambda v: max(0, min(255, (v-90)*5))); M = M.filter(ImageFilter.GaussianBlur(1.5))
    src = Image.open(IMG/f"{n}.jpg").convert("RGB"); A = Image.open(R/f"brand/cut/{n}.png").getchannel("A").point(lambda v: 255*(v > 40)).getbbox()
    g = ImageEnhance.Contrast(ImageOps.autocontrast(ImageOps.grayscale(src.crop(A)), cutoff=1)).enhance(1.15)
    o = Image.new("RGBA", M.size, (246, 233, 207, 0)); o.putalpha(e); s = Image.new("RGBA", M.size); s.paste(ImageOps.colorize(g, "#1c1512", "#fbf3df"), (pad, pad)); s.putalpha(M)
    o = Image.alpha_composite(o, s); o.thumbnail((1500, 1400)); o.save(OUT/f"{n}.png"); print(n, o.size)
