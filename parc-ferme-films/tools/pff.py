"""Shared Parc Fermé Films building blocks for segment build.py files.

Frame C (Telemetry Rail) is the approved frame (client pick, 2026-12-08):
  - 128 px left rail: PF box, vertical chapter text, 7 act markers (current one gold)
  - top-right timing-tower tag (gold code + dark text) that changes per shot = source/date
  - scenes are authored at 1920x1080 and shifted +64 px so the left text margin (96) clears the rail.
Usage in a segment build.py:
    import sys; sys.path.insert(0, str(Path(__file__).parents[2] / "tools")); from pff import *
"""
from pathlib import Path

FONTS = """
@font-face { font-family: "Bebas Neue"; src: url('assets/fonts/BebasNeue-Regular.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 400; src: url('assets/fonts/Barlow-Regular.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 500; src: url('assets/fonts/Barlow-Medium.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 600; src: url('assets/fonts/Barlow-SemiBold.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 700; src: url('assets/fonts/Barlow-Bold.ttf'); }
@font-face { font-family: "Barlow Condensed"; font-weight: 600; src: url('assets/fonts/BarlowCondensed-SemiBold.ttf'); }
"""

BASE = """
* { margin:0; padding:0; box-sizing:border-box; }
#root { position:relative; width:1920px; height:1080px; overflow:hidden; background:#0A0A08; color:#ECE4CC; font-family:"Barlow", sans-serif; }
.full { position:absolute; left:0; top:0; width:1920px; height:1080px; object-fit:cover; }
.bebas { font-family:"Bebas Neue", sans-serif; font-weight:400; line-height:.9; letter-spacing:.01em; }
.lab { font-family:"Barlow Condensed", sans-serif; font-weight:600; text-transform:uppercase; letter-spacing:.26em; }
.quote { font-family:"EB Garamond", serif; font-style:italic; font-weight:400; }
.gold { color:#FCCE20; } .teal { color:#00A19B; } .dim { color:rgba(236,228,204,.6); }
.ov { position:absolute; inset:0; pointer-events:none; }
.strap { position:absolute; left:96px; bottom:178px; display:flex; align-items:stretch; opacity:0; }
.strap .bar { width:6px; background:#FCCE20; margin-right:20px; }
.strap .t1 { font-family:"Bebas Neue"; font-size:64px; line-height:.95; color:#ECE4CC; }
.strap .t2 { font-family:"Barlow Condensed"; font-weight:600; font-size:28px; letter-spacing:.24em; color:#FCCE20; text-transform:uppercase; margin-top:6px; }
.scrim { position:absolute; left:0; right:0; bottom:0; height:520px; background:linear-gradient(to top, rgba(10,10,8,.85), rgba(10,10,8,0)); }
.scrim-l { position:absolute; left:0; top:0; bottom:0; width:1000px; background:linear-gradient(to right, rgba(10,10,8,.88), rgba(10,10,8,0)); }
.scrim-r { position:absolute; right:0; top:0; bottom:0; width:980px; background:linear-gradient(to left, rgba(10,10,8,.9), rgba(10,10,8,0)); }
.box { position:absolute; background:rgba(10,10,8,.86); border-left:6px solid #FCCE20; padding:22px 30px 24px; opacity:0; }
.pill { display:inline-block; font-family:"Barlow Condensed"; font-weight:600; letter-spacing:.2em; text-transform:uppercase; padding:8px 14px; }
"""

PALETTE = dict(ground="#0A0A08", gold="#FCCE20", cream="#ECE4CC", teal="#00A19B")


SOFT = 0.3  # client 2026-12-09: "transitions harsh" -> every mid-scene on/off switch becomes a short dissolve
_SET_RE = __import__("re").compile(r'tl\.set\(("[^"]+"|\[[^\]]+\]), \{ opacity: ([01]) \}, ([\d.]+)\)')


def soften(js):
    def rep(m):
        if float(m.group(3)) <= 0.0:
            return m.group(0)
        return f'tl.to({m.group(1)}, {{ opacity: {m.group(2)}, duration: {SOFT}, ease: "power1.inOut" }}, {m.group(3)})'
    return _SET_RE.sub(rep, js)


def comp(cid, css, body, js, dur):
    js = soften(js)
    return f"""<template data-composition-id="{cid}" data-width="1920" data-height="1080">
<style>{FONTS}{BASE}{css}</style>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080" data-duration="{dur}">
{body}
</div>
<script>
  (function () {{
  const tl = gsap.timeline({{ paused: true }});
  const rise = (sel, at, y = 44, d = 0.42) => tl.fromTo(sel, {{ opacity: 0, y }}, {{ opacity: 1, y: 0, duration: d, ease: "power3.out" }}, at);
  const out = (sel, at, d = 0.3) => tl.to(sel, {{ opacity: 0, y: -12, duration: d, ease: "power2.inOut" }}, at);
  const wipe = (sel, at, d = 0.5) => tl.fromTo(sel, {{ scaleX: 0 }}, {{ scaleX: 1, duration: d, ease: "power3.inOut", transformOrigin: "left center" }}, at);
{js}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["{cid}"] = tl;
  }})();
</script>
</template>
"""


def vid(vid_id, src, start, dur, z=1):
    return f'<video id="{vid_id}" class="clip full" src="assets/clips/{src}.mp4" data-start="{start}" data-duration="{dur}" muted playsinline preload="auto" style="z-index:{z};"></video>'


def strap(sid, t1, t2):
    return f'<div id="{sid}" class="strap"><div class="bar"></div><div><div class="t1">{t1}</div><div class="t2">{t2}</div></div></div>'


ACTS = ["COLD OPEN", "ACT I · THE GAMBLE", "ACT II · THE WEIGHT", "ACT III · THE RESET",
        "ACT IV · THE HOW", "ACT V · THE CROWN", "THE ENDING"]

FRAME_C_CSS = """
#root { background:transparent !important; }
.rail { position:absolute; left:0; top:0; bottom:0; width:128px; background:rgba(10,10,8,.94); border-right:1px solid rgba(252,206,32,.7); }
.rail .pf { position:absolute; left:39px; top:44px; width:50px; height:50px; border:2px solid #FCCE20; display:flex; align-items:center; justify-content:center; font-family:"Bebas Neue"; font-size:32px; color:#FCCE20; padding-top:3px; }
.rail .vt { position:absolute; left:64px; top:440px; transform:translate(-50%,-50%) rotate(-90deg); white-space:nowrap; font-family:"Barlow Condensed"; font-weight:600; font-size:20px; letter-spacing:.42em; color:#ECE4CC; }
.rail .acts { position:absolute; left:58px; bottom:64px; display:flex; flex-direction:column; gap:8px; }
.rail .acts i { display:block; width:12px; height:22px; background:rgba(236,228,204,.18); }
.rail .acts i.on { background:#FCCE20; }
.tag { position:absolute; right:72px; top:60px; display:flex; }
.tag div { font-family:"Barlow Condensed"; font-weight:600; font-size:20px; letter-spacing:.2em; padding:10px 16px; text-transform:uppercase; }
.tag .a { background:#FCCE20; color:#0A0A08; } .tag .b { background:rgba(10,10,8,.85); color:#ECE4CC; }
"""


def frame_c(dur, act, vt, tags):
    """tags: list of (start, end, code, text). Returns the FRAME tuple for write_index."""
    acts = "".join(f'<i class="{"on" if k == act else ""}"></i>' for k in range(7))
    tag_html = "\n".join(
        f'<div id="tg{i}" class="clip tag" data-start="{a}" data-duration="{round(b - a, 3)}"><div id="tg{i}i" style="display:flex;"><div class="a">{c}</div><div class="b">{t}</div></div></div>'
        for i, (a, b, c, t) in enumerate(tags))
    tag_js = "\n".join(
        f'  tl.fromTo("#tg{i}i", {{ opacity: 0, x: 16 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, {a + 0.04});'
        for i, (a, b, c, t) in enumerate(tags))
    body = f"""
<div class="rail"><div class="pf">PF</div><div class="vt">{vt}</div><div class="acts">{acts}</div></div>
{tag_html}
"""
    return ("frame-c", 0.0, dur, FRAME_C_CSS, body, tag_js)


# ---------------------------------------------------------------- Frame A (Pit-Wall HUD) — client pick 2026-12-08 (replaces C)
FRAME_A_ACTS = ["COLD OPEN", "I · THE GAMBLE", "II · THE WEIGHT", "III · THE RESET", "HOW HE DID IT", "IV · THE CROWN", "ENDING"]
FRAME_A_CSS = """
#root { background:transparent !important; }
.sh-t { position:absolute; left:0; right:0; top:0; height:130px; background:linear-gradient(to bottom, rgba(10,10,8,.55), rgba(10,10,8,0)); }
.sh-b { position:absolute; left:0; right:0; bottom:0; height:110px; background:linear-gradient(to top, rgba(10,10,8,.6), rgba(10,10,8,0)); }
.br { position:absolute; width:64px; height:64px; border-color:#FCCE20; border-style:solid; border-width:0; }
.br.tl { left:40px; top:40px; border-top-width:3px; border-left-width:3px; }
.br.tr { right:40px; top:40px; border-top-width:3px; border-right-width:3px; }
.br.bl { left:40px; bottom:40px; border-bottom-width:3px; border-left-width:3px; }
.br.brr { right:40px; bottom:40px; border-bottom-width:3px; border-right-width:3px; }
.hmark { position:absolute; left:70px; top:62px; display:flex; align-items:center; gap:14px; }
.hmark img { width:54px; height:54px; }
.hmark .nm { font-family:"Barlow Condensed"; font-weight:600; font-size:19px; letter-spacing:.34em; color:#ECE4CC; }
.htag { position:absolute; right:78px; top:76px; font-family:"Barlow Condensed"; font-weight:600; font-size:20px; letter-spacing:.26em; color:rgba(236,228,204,.85); text-transform:uppercase; opacity:0; white-space:nowrap; }
.htag b { color:#FCCE20; font-weight:600; margin-right:14px; }
.prog { position:absolute; left:80px; right:80px; bottom:66px; height:2px; background:rgba(236,228,204,.2); }
.prog .f { position:absolute; left:0; top:0; height:2px; background:#FCCE20; }
.prog .t { position:absolute; top:-6px; width:2px; height:14px; background:rgba(236,228,204,.45); }
.prog .t.on { background:#FCCE20; }
.prog .s { position:absolute; top:-30px; font-family:"Barlow Condensed"; font-weight:600; font-size:17px; letter-spacing:.22em; color:rgba(236,228,204,.72); white-space:nowrap; }
.prog .s.on { color:#FCCE20; }
"""


def frame_a(dur, act, vt=None, tags=(), strip=((0.25, 6.5),), dip_in=0.45, dip_out=0.45, acts=None):
    """Same signature as frame_c. tags: (start, end, code, text) shown top-right as 'CODE  TEXT'.
    Bottom strip: 7 equal act slots; the current act fills left-to-right across the segment.
    strip: windows (t_in, t_out) when the act strip is visible - by default only the first ~6.5 s of the
    segment (act opening), then it fades away (client note 2026-12-09: chapter map only at act starts/ending)."""
    acts = list(acts or FRAME_A_ACTS)   # chapter names of this episode (default: Episode 1)
    step = 100 / len(acts)
    ticks = "".join(
        f'<div class="t{" on" if k <= act else ""}" style="left:{k * step:.3f}%"></div>'
        f'<div class="s{" on" if k == act else ""}" style="left:calc({k * step:.3f}% + 10px)">{n}</div>'
        for k, n in enumerate(acts))
    tag_html = "\n".join(
        f'<div id="tg{i}" class="clip" data-start="{a}" data-duration="{round(b - a, 3)}" style="position:absolute; inset:0;"><div id="tg{i}i" class="htag"><b>{c}</b>{t}</div></div>'
        for i, (a, b, c, t) in enumerate(tags))
    tag_js = "\n".join(
        f'  tl.fromTo("#tg{i}i", {{ opacity: 0, x: 14 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, {a + 0.04});'
        for i, (a, b, c, t) in enumerate(tags))
    tag_js += (f'\n  tl.fromTo("#pfill", {{ width: "{act * step:.3f}%" }}, '
               f'{{ width: "{(act + 1) * step:.3f}%", duration: {dur}, ease: "none" }}, 0);')
    for a, b in strip:
        tag_js += (f'\n  tl.fromTo([".prog", ".sh-b"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power2.out" }}, {a});'
                   f'\n  tl.to([".prog", ".sh-b"], {{ opacity: 0, duration: 0.9, ease: "power2.inOut" }}, {b});')
    # act boundaries: rise out of black at the start, sink into black at the end (segments are joined back-to-back)
    if dip_in:
        tag_js += f'\n  tl.fromTo("#dip", {{ opacity: 1 }}, {{ opacity: 0, duration: {dip_in}, ease: "power1.out" }}, 0);'
    if dip_out:
        tag_js += f'\n  tl.fromTo("#dip", {{ opacity: 0 }}, {{ opacity: 1, duration: {dip_out}, ease: "power1.in", immediateRender: false }}, {round(dur - dip_out, 3)});'
    body = f"""
<div class="sh-t"></div><div class="sh-b" style="opacity:0"></div>
<div class="br tl"></div><div class="br tr"></div><div class="br bl"></div><div class="br brr"></div>
<div class="hmark"><img src="assets/images/pf_logo.png" alt="PF" /><div class="nm">PARC FERMÉ FILMS</div></div>
<div class="prog" style="opacity:0"><div id="pfill" class="f" style="width:{act * step:.3f}%"></div>{ticks}</div>
{tag_html}
<div id="dip" style="position:absolute; inset:0; background:#0A0A08; opacity:0;"></div>
"""
    return ("frame-a", 0.0, dur, FRAME_A_CSS, body, tag_js)


INDEX = """<!doctype html>
<html lang="en" data-resolution="landscape"
  data-composition-variables='[{{"id":"color-ground","type":"color","label":"Ground","default":"#0A0A08"}},{{"id":"color-gold","type":"color","label":"PFF Gold","default":"#FCCE20"}},{{"id":"color-cream","type":"color","label":"Cream","default":"#ECE4CC"}},{{"id":"color-accent","type":"color","label":"Story accent","default":"#00A19B"}}]'>
<head>
<meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="assets/lib/gsap.min.js"></script>
{extra_head}
<style>* {{ margin:0; padding:0; box-sizing:border-box; }} html,body {{ width:1920px; height:1080px; overflow:hidden; background:#0A0A08; }} #root {{ position:relative; width:1920px; height:1080px; overflow:hidden; background:#0A0A08; }}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
{hosts}
<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{dur}" data-volume="1.0" data-track-index="3"></audio>
<audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0" data-duration="{dur}" data-volume="{bgm_vol}" data-track-index="4"></audio>
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = gsap.timeline({{ paused: true }});</script>
</body></html>
"""

SHIFT = 64  # px every scene host is moved right so content clears the rail


def write_index(root, scenes, frame, dur, extra_head="", bgm_vol=0.13):  # was 0.2; client 2026-12-09 "BGM thoda low"
    root = Path(root)
    (root / "compositions").mkdir(exist_ok=True)
    hosts = []
    shift = SHIFT if frame[0] == "frame-c" else 0
    for i, (cid, start, d, css, body, js) in enumerate(scenes):
        (root / "compositions" / f"{cid}.html").write_text(comp(cid, css, body, js, d), encoding="utf-8")
        hosts.append(f'<div id="h-{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{start}" data-duration="{d}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:{i+1}; transform:translateX({shift}px);"></div>')
    cid, start, d, css, body, js = frame
    (root / "compositions" / f"{cid}.html").write_text(comp(cid, css, body, js, d), encoding="utf-8")
    hosts.append(f'<div id="h-{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="0" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:500;"></div>')
    (root / "index.html").write_text(INDEX.format(dur=dur, hosts="\n".join(hosts), extra_head=extra_head, bgm_vol=bgm_vol), encoding="utf-8")
    print("built", len(scenes), "scenes + frame", "->", root.name)


# ---------------------------------------------------------------- client wordmark banner (brand/pf_wordmark_src.webp)
def wordmark(p="wm", left=480, top=210, s=1.0, animate_at=None):
    """The client's banner wordmark rebuilt in live type: gold bar | PARC FERMÉ (cream, dark-gold drop shadow)
    / F I L M S (gold) + gold rule / FORMULA 1 STORIES, TOLD LIKE FILMS. Returns (html, js). js empty if animate_at is None."""
    k = lambda v: round(v * s, 1)
    html = f"""
<div id="{p}" style="position:absolute; left:{left}px; top:{top}px; width:{k(1080)}px; height:{k(450)}px;">
  <div id="{p}_bar" style="position:absolute; left:0; top:0; width:{k(15)}px; height:{k(440)}px; background:#FCCE20; border-radius:{k(3)}px; transform-origin:top;"></div>
  <div id="{p}_t1" style="position:absolute; left:{k(62)}px; top:{k(-28)}px; font-family:'Bebas Neue'; font-size:{k(262)}px; line-height:1; color:#ECE4CC; letter-spacing:.005em; text-shadow:{k(8)}px {k(8)}px 0 #4A3300; white-space:nowrap;">PARC FERMÉ</div>
  <div id="{p}_t2" style="position:absolute; left:{k(62)}px; top:{k(236)}px; font-family:'Bebas Neue'; font-size:{k(128)}px; line-height:1; color:#FCCE20; letter-spacing:.52em; white-space:nowrap;">FILMS</div>
  <div id="{p}_ln" style="position:absolute; left:{k(615)}px; top:{k(302)}px; width:{k(437)}px; height:{k(4)}px; background:#FCCE20; transform-origin:left;"></div>
  <div id="{p}_tg" style="position:absolute; left:{k(64)}px; top:{k(408)}px; font-family:'Barlow'; font-weight:500; font-size:{k(31)}px; letter-spacing:.3em; color:#9A917A; white-space:nowrap;">FORMULA 1 STORIES, TOLD LIKE FILMS</div>
</div>"""
    if animate_at is None:
        return html, ""
    a = animate_at
    js = f"""
  tl.fromTo("#{p}_bar", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.5, ease: "power3.inOut" }}, {a});
  tl.fromTo("#{p}_t1", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.55, ease: "power3.out" }}, {a + 0.2});
  tl.fromTo("#{p}_t2", {{ opacity: 0, letterSpacing: "1.1em" }}, {{ opacity: 1, letterSpacing: "0.52em", duration: 0.7, ease: "power3.out" }}, {a + 0.45});
  tl.fromTo("#{p}_ln", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.55, ease: "power2.out" }}, {a + 0.7});
  tl.fromTo("#{p}_tg", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power2.out" }}, {a + 0.95});"""
    return html, js
