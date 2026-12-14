"""Shared helpers and Episode 3 ('Max & GP: The End of F1's Greatest Radio Partnership') design tokens.

Built on tools/pff_e2.py (SLIPSTRM cutting x Winning Formula cards).
Colours: PFF Gold #FCCE20 on #0A0A08, Cream #ECE4CC, Red Bull Crimson #E10600 (story accent),
McLaren Papaya #FF8000 (reserved exclusively for the Act 4 McLaren reveal).
"""
import json
import shutil
import sys
from pathlib import Path

EP3 = Path(__file__).resolve().parent
PFF = EP3.parents[1]
sys.path.insert(0, str(PFF / "tools"))

from pff import frame_a, strap, wordmark  # noqa: E402, F401
from pff_act import CROPS  # noqa: E402
from pff_e2 import (  # noqa: E402, F401
    CREAM, GOLD, GROUND, HL_CROP, RED, VO, Act2, article, battery, bg, chapter,
    checklist, kinetic, make_bgm, panel, punch, quote, seg_setup, show, splitbar,
    still, table, trace, trackmap, tracker, vs,
)

CRIMSON = "#E10600"   # Story accent: Red Bull Racing
PAPAYA = "#FF8000"    # Reserved for Act 4 McLaren reveal & Act 6 callback
MUTED = "#9A917A"

ACTS_E3 = [
    "COLD OPEN",
    "I · VOICE IN HIS EAR",
    "II · THE ARGUMENTS",
    "III · THE PEAK",
    "IV · THE CRACK",
    "V · THE LAST RACE",
    "ENDING",
]

# Broadcast crop presets (clear timing tower, F1 logo bug, lower-third straps)
CROP_HL = "1360:765:500:120"      # Standard F1 2021-2026 race highlights
CROP_HL_2016 = "1600:900:260:90"  # 2016-era F1 highlights (smaller left graphics)
CROP_WIDE = "1680:945:120:90"     # Interviews / feature films / Daytona clips
CROP_CENTER = "1536:864:192:108"  # Clean zoom to strip corner bugs

# Default crops per source id used in Episode 3
E3_CROPS = {
    "gYVEQWkpIMA": CROP_HL,       # 2026 Abu Dhabi GP HL
    "S-LMSpzlnc0": CROP_HL,       # 2025 Abu Dhabi GP HL
    "7QJ-N-AQJYc": CROP_HL,       # 2021 Abu Dhabi GP HL
    "3B3-C914d_c": CROP_HL_2016,  # 2016 Spanish GP HL
    "2HczJcxEmQQ": CROP_HL,       # 2022 Spanish GP HL
    "sG0rVJT_MT0": CROP_HL,       # 2022 Sao Paulo GP HL
    "C6h7NnkX7hk": CROP_HL,       # 2023 Belgian GP HL
    "YJ0NYHONwts": CROP_HL,       # 2024 Hungarian GP HL
    "kGMp1Byuwto": CROP_HL,       # 2025 Italian GP HL (Monza)
    "t8HpVlineX4": CROP_HL,       # 2026 Chinese GP HL
    "oAtYfF0_4-I": CROP_HL,       # 2026 Japanese GP HL
    "Vyk_6bNm7lo": CROP_HL,       # 2026 Las Vegas GP HL
    "G_FfByX4QBI": CROP_HL,       # 2026 Qatar GP HL
    "lL_d84cN1UY": CROP_HL,       # 2026 Australian GP HL
    "I6RfOY_7leA": CROP_HL,       # 2026 Belgian GP HL
    "tIiRK7hKScU": CROP_HL,       # 2026 Mexico City GP HL
    "lkb5kqDJYXk": CROP_HL,       # 2026 Brazilian GP HL
    "SsHvyYkJ_eY": CROP_CENTER,   # 2009 Spa Fisichella
    "1_do-S8cRlU": CROP_CENTER,   # 2026 Abu Dhabi Max & GP radio / pit wall
    "Fv-W-KNEiLc": CROP_WIDE,     # 2026 Abu Dhabi GP post-race interview
    "0NpZBy84Tp8": CROP_CENTER,   # Max Daytona (strips RN365 corner bug)
    "wdrRFkj06g8": CROP_WIDE,     # Max Daytona cockpit/exterior (clean)
    "tzD5FN_ELG0": CROP_CENTER,   # Singapore monitor lizard
}
CROPS.update(E3_CROPS)

# Custom CSS additions for E03 Crimson accent & editorial touches
E3_CSS = f"""
.crim {{ color:{CRIMSON}; }}
.pap {{ color:{PAPAYA}; }}
.radio-bar {{ position:absolute; left:120px; top:160px; display:flex; align-items:center; gap:14px; }}
.radio-dot {{ width:14px; height:14px; border-radius:50%; background:{CRIMSON}; }}
"""


def init_seg(root):
    """Prepare segment assets (fonts, libs, pf_logo, package files)."""
    seg_setup(root)
    return Path(root)


def photo(root, name, max_w=1100):
    """Copy a researched portrait from episodes/e03-max-gp/research/photos/ into <seg>/assets/images/,
    resized cleanly to <= max_w JPEG for fast HyperFrames loading. Returns filename."""
    root = Path(root)
    dst_dir = root / "assets/images"
    dst_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(name).stem
    dst = dst_dir / f"ph_{stem}.jpg"
    if not dst.exists():
        src_dir = EP3 / "research/photos"
        cand = [src_dir / name, src_dir / f"{stem}.jpg", src_dir / f"{stem}.png"]
        src = next((p for p in cand if p.exists()), None)
        if src is None:
            raise FileNotFoundError(f"Missing photo in research/photos: {name}")
        from PIL import Image
        im = Image.open(src).convert("RGB")
        if im.width > max_w:
            im = im.resize((max_w, int(im.height * max_w / im.width)), Image.Resampling.LANCZOS)
        im.save(dst, quality=88)
    return dst.name


def art_asset(root, art_name):
    """Copy a captured article PNG from research/articles/ into <seg>/assets/images/ and return (filename, marks)."""
    root = Path(root)
    src = EP3 / "research/articles" / f"{art_name}.png"
    dst = root / "assets/images" / f"{art_name}.png"
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        shutil.copy(src, dst)
    meta = json.loads((EP3 / "research/articles/articles.json").read_text(encoding="utf-8"))[art_name]
    return dst.name, meta


def art_card(root, aid, art_name, outlet, date, a, b, mark_t=None, z=9):
    """Convenience wrapper around pff_e2.article() reading highlight boxes from articles.json."""
    fname, meta = art_asset(root, art_name)
    t_hl = mark_t if mark_t is not None else round(a + 0.55, 3)
    marks = [(round(t_hl + i * 0.14, 3), m[0], m[1], m[2], m[3]) for i, m in enumerate(meta.get("marks", []))]
    return article(aid, fname, outlet, date, a, b, marks=marks, z=z)


def blk(*pairs):
    return "".join(p[0] for p in pairs), "\n".join(p[1] for p in pairs if p[1])


def head(hid, text, at, top=170, size=130, left=160, extra=""):
    return (
        f"<div id='{hid}' class='bebas' style='position:absolute; left:{left}px; top:{top}px; font-size:{size}px; "
        f"line-height:.95; opacity:0; width:1650px; {extra}'>{text}</div>",
        f'  tl.fromTo("#{hid}", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, @{at});',
    )


def monogram_card(mid, initials, kicker, name, role, lines, a, b, accent=CRIMSON, z=7):
    """Editorial monogram plate for figures without a free portrait (e.g., Tom Hart)."""
    g, gj = bg(mid, a, b, z)
    lhtml = "".join(
        f"<div id='{mid}l{i}' style='font-family:Barlow; font-size:36px; color:rgba(236,228,204,.86); "
        f"margin-top:18px; line-height:1.3; opacity:0;'>{txt}</div>"
        for i, (_, txt) in enumerate(lines)
    )
    html = (
        g
        + f"<div id='{mid}pl' style='position:absolute; left:140px; top:210px; width:500px; height:620px; "
          f"border:3px solid {accent}; background:linear-gradient(160deg, rgba(225,6,0,.14), rgba(10,10,8,.95)); "
          f"display:flex; flex-direction:column; align-items:center; justify-content:center; opacity:0;'>"
          f"<div class='bebas' style='font-size:220px; color:{GOLD}; line-height:.85;'>{initials}</div>"
          f"<div class='pn-k' style='margin-top:26px; font-size:22px; color:rgba(236,228,204,.65);'>{role}</div></div>"
        + f"<div style='position:absolute; left:720px; top:230px; width:1040px;'>"
          f"<div id='{mid}k' class='pn-k' style='color:{accent}; opacity:0;'>{kicker}</div>"
          f"<div id='{mid}n' class='bebas' style='font-size:132px; line-height:.9; margin-top:14px; opacity:0;'>{name}</div>"
          f"<div id='{mid}r' style='width:240px; height:4px; background:{GOLD}; margin:24px 0 10px; transform-origin:left;'></div>"
          f"{lhtml}</div></div>"
    )
    js = [
        gj,
        f'  tl.fromTo("#{mid}pl", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, @{round(a + 0.05, 3)});',
        f'  rise("#{mid}k", @{round(a + 0.15, 3)}, 16); rise("#{mid}n", @{round(a + 0.25, 3)}, 26);',
        f'  tl.fromTo("#{mid}r", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, @{round(a + 0.35, 3)});',
    ]
    for i, (t, _) in enumerate(lines):
        js.append(f'  rise("#{mid}l{i}", @{t}, 20);')
    return html, "\n".join(js)


def pff_quote(qid, src_line, name, text, photos, a, b, hl=(), z=8, size=60, accent=GOLD):
    """Wrapper over pff_e2.quote() allowing Crimson or Papaya accent bar/highlights when desired."""
    h, j = quote(qid, src_line, name, text, photos, a, b, hl=hl, z=z, size=size)
    if accent != GOLD:
        h = h.replace(f'id="{qid}s" class="qt-src"', f'id="{qid}s" class="qt-src" style="color:{accent}; opacity:0;"', 1)
    return h, j
