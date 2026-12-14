"""Episode 2 building blocks: the SLIPSTRM x Winning Formula mix (research/style_refs/STYLE_NOTES.md).

SLIPSTRM (cutting):   punch() huge number slammed onto footage, kinetic() mixed-weight hook text,
                      table() full-screen data card with one highlighted row, vs() two-number split.
Winning Formula:      panel() split layout (headline left that changes, framed photo/clip right, optional
                      race tracker()), quote() portrait + source line + typed quote + waveform,
                      splitbar() ratio bar, battery(), trace() speed line, trackmap(), article().

Every helper returns (html, js). Times written as @t are ABSOLUTE segment times (Act2.scene converts them,
in JS and in data-start attributes). Brand: gold #FCCE20 on #0A0A08, cream #ECE4CC, teal #00A19B.

    A = Act2(ROOT, DUR, acts=ACTS)
    A.clip("c01", "lL_d84cN1UY", 30, 60, 0.0, 1.2)          # src window 30-60 s -> a clean shot, slot 0-1.2 s
    A.clip("p01", "lL_d84cN1UY", 60, 90, 4.0, 8.0, panel=True)  # shown inside a panel, not full frame
    A.scene("cid", s0, s1, html, js)
    A.write(frame_a(DUR, act, acts=ACTS, tags=A.tags))
"""
import json
import re
from pathlib import Path

from pff import write_index
from pff_parts import CSS
from pff_act import EXTRA_CSS, CROPS
from shots_index import pick

GOLD, CREAM, TEAL, GROUND = "#FCCE20", "#ECE4CC", "#00A19B", "#0A0A08"
RED = "#E8453C"   # only for "lost / broken" marks (DNF, crash) - used sparingly

E2_CSS = """
.g-bg { position:absolute; inset:0; background:#0A0A08; background-image:linear-gradient(rgba(252,206,32,.045) 1px, transparent 1px), linear-gradient(90deg, rgba(252,206,32,.045) 1px, transparent 1px); background-size:60px 60px; }
.g-ring { position:absolute; border-radius:50%; border:2px solid rgba(252,206,32,.09); }
.sl { transform:skewX(-7deg); transform-origin:left bottom; display:inline-block; }
.pn-k { font-family:"Barlow Condensed"; font-weight:600; font-size:28px; letter-spacing:.3em; color:#FCCE20; text-transform:uppercase; }
.pn-h { font-family:"Bebas Neue"; font-size:170px; line-height:.86; color:#ECE4CC; white-space:nowrap; }
.pn-s { font-family:"Barlow"; font-weight:500; font-size:32px; color:rgba(236,228,204,.78); margin-top:14px; max-width:760px; line-height:1.25; }
.pn-box { position:absolute; left:1000px; top:230px; width:800px; height:450px; overflow:hidden; background:#000; border:2px solid rgba(252,206,32,.8); }
.pn-box img, .pn-box video { position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }
.pn-cap { position:absolute; left:1000px; top:698px; width:800px; text-align:right; font-family:"Barlow Condensed"; font-weight:600; font-size:28px; letter-spacing:.2em; color:rgba(236,228,204,.7); text-transform:uppercase; }
.tr { position:absolute; left:120px; right:120px; top:860px; height:2px; background:rgba(236,228,204,.22); }
.tr .f { position:absolute; left:0; top:0; height:2px; background:#FCCE20; width:0; }
.tr .d { position:absolute; top:-7px; width:16px; height:16px; margin-left:-8px; border-radius:50%; background:#0A0A08; border:2px solid rgba(236,228,204,.45); }
.tr .d.on { border-color:#FCCE20; background:#FCCE20; }
.tr .n { position:absolute; top:22px; transform:translateX(-50%); font-family:"Barlow Condensed"; font-weight:600; font-size:20px; letter-spacing:.2em; color:rgba(236,228,204,.7); white-space:nowrap; text-transform:uppercase; }
.tr .dt { position:absolute; top:48px; transform:translateX(-50%); font-family:"Barlow"; font-size:16px; color:rgba(236,228,204,.45); white-space:nowrap; }
.tr .tg { position:absolute; top:-54px; transform:translateX(-50%); font-family:"Barlow Condensed"; font-weight:600; font-size:22px; letter-spacing:.18em; padding:5px 10px; white-space:nowrap; opacity:0; }
.pu { position:absolute; left:110px; bottom:150px; opacity:0; }
.pu .n { font-family:"Bebas Neue"; font-size:330px; line-height:.8; color:#ECE4CC; white-space:nowrap; }
.pu .u { font-family:"Bebas Neue"; color:#FCCE20; }
.pu .l { font-family:"Barlow Condensed"; font-weight:600; font-size:40px; letter-spacing:.28em; color:#FCCE20; text-transform:uppercase; margin-top:18px; }
.pu-sc { position:absolute; left:0; bottom:0; width:1300px; height:760px; background:radial-gradient(ellipse at 0% 100%, rgba(10,10,8,.85) 0%, rgba(10,10,8,.55) 40%, rgba(10,10,8,0) 70%); opacity:0; }
.kn { position:absolute; display:flex; flex-wrap:wrap; align-items:baseline; column-gap:22px; row-gap:0; opacity:1; }
.kn .w { display:inline-block; opacity:0; text-shadow:0 6px 30px rgba(0,0,0,.65); }
.kn .B { font-family:"Bebas Neue"; font-size:150px; line-height:.9; color:#ECE4CC; }
.kn .s { font-family:"Barlow"; font-weight:600; font-style:italic; font-size:60px; line-height:1.2; margin-bottom:14px; color:#ECE4CC; }
.kn .gd { color:#FCCE20; }
.qt-ph { position:absolute; left:140px; top:190px; width:560px; height:690px; overflow:hidden; background:#16171a; }
.qt-ph img { position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }
.qt-ph:after { content:""; position:absolute; inset:0; background:linear-gradient(to top, rgba(10,10,8,.5), rgba(10,10,8,0) 40%); }
.qt-r { position:absolute; left:790px; top:210px; width:1000px; }
.qt-src { font-family:"Barlow Condensed"; font-weight:600; font-size:26px; letter-spacing:.3em; color:#FCCE20; text-transform:uppercase; }
.qt-nm { font-family:"Bebas Neue"; font-size:104px; line-height:.9; color:#ECE4CC; margin-top:10px; }
.qt-q { font-family:"EB Garamond", serif; font-style:italic; font-size:60px; line-height:1.17; color:rgba(236,228,204,.95); margin-top:34px; }
.qt-q .w { opacity:0; } .qt-q .h { color:#FCCE20; }
.qt-wv { position:absolute; left:790px; top:850px; height:60px; display:flex; align-items:center; gap:5px; }
.qt-wv i { display:block; width:6px; height:60px; background:rgba(252,206,32,.75); transform:scaleY(.08); }
.tb { position:absolute; left:220px; top:170px; width:1480px; }
.tb-t { display:flex; align-items:center; gap:20px; }
.tb-t .b { width:10px; height:64px; background:#FCCE20; }
.tb-t .x { font-family:"Bebas Neue"; font-size:84px; color:#ECE4CC; }
.tb-k { font-family:"Barlow Condensed"; font-weight:600; font-size:24px; letter-spacing:.3em; color:rgba(236,228,204,.6); text-transform:uppercase; margin:10px 0 30px 30px; }
.tb-r { position:relative; display:grid; align-items:center; height:78px; padding:0 30px; border-bottom:1px solid rgba(236,228,204,.12); font-family:"Barlow Condensed"; font-weight:600; font-size:38px; letter-spacing:.08em; color:#ECE4CC; text-transform:uppercase; opacity:0; }
.tb-r.hd { height:50px; font-size:22px; letter-spacing:.26em; color:rgba(236,228,204,.55); opacity:1; }
.tb-r .hl { position:absolute; inset:0; background:#FCCE20; transform-origin:left; transform:scaleX(0); z-index:-1; }
.vs { position:absolute; top:250px; width:760px; text-align:center; }
.vs .n { font-family:"Bebas Neue"; font-size:400px; line-height:.85; }
.vs .l { font-family:"Barlow Condensed"; font-weight:600; font-size:42px; letter-spacing:.26em; text-transform:uppercase; margin-top:20px; }
.vs .s { font-family:"Barlow"; font-size:30px; color:rgba(236,228,204,.6); margin-top:10px; }
.sb { position:absolute; left:160px; width:1600px; height:120px; display:flex; overflow:hidden; border:2px solid rgba(236,228,204,.25); }
.sb .a { height:100%; background:#ECE4CC; display:flex; align-items:center; padding-left:28px; font-family:"Bebas Neue"; font-size:72px; color:#0A0A08; white-space:nowrap; overflow:hidden; }
.sb .e { flex:1; height:100%; background:#FCCE20; display:flex; align-items:center; justify-content:flex-end; padding-right:28px; font-family:"Bebas Neue"; font-size:72px; color:#0A0A08; white-space:nowrap; overflow:hidden; }
.ar-card { position:absolute; left:260px; top:170px; width:1400px; background:#f4f1ea; border-top:6px solid #FCCE20; box-shadow:0 40px 90px rgba(0,0,0,.6); opacity:0; }
.ar-card .hd { display:flex; justify-content:space-between; align-items:center; padding:22px 40px; background:#16171a; }
.ar-card .hd .o { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.3em; color:#FCCE20; text-transform:uppercase; }
.ar-card .hd .d { font-family:"Barlow Condensed"; font-weight:600; font-size:24px; letter-spacing:.2em; color:rgba(236,228,204,.7); text-transform:uppercase; }
.ar-card .bd { position:relative; padding:30px 40px 40px; }
.ar-card .bd img { display:block; width:1320px; }
.ar-card .mk { position:absolute; background:rgba(252,206,32,.42); box-shadow:0 0 0 3px #FCCE20; border-radius:2px; transform-origin:left; transform:scaleX(0); mix-blend-mode:multiply; }
.ck { position:absolute; left:160px; top:360px; }
.ck .it { display:flex; align-items:center; gap:30px; margin-bottom:40px; opacity:0; }
.ck .nb { width:92px; height:92px; border:3px solid #FCCE20; display:flex; align-items:center; justify-content:center; font-family:"Bebas Neue"; font-size:64px; color:#FCCE20; flex:none; }
.ck .tx { font-family:"Bebas Neue"; font-size:84px; line-height:.95; color:#ECE4CC; }
.ck .sx { font-family:"Barlow"; font-size:30px; color:rgba(236,228,204,.7); margin-top:6px; }
"""


# ------------------------------------------------------------------------------------------------ Act2
class Act2:
    """Absolute-time segment builder. Clips pick their in-point from the shot index (always one clean shot)."""

    def __init__(self, root, dur):
        self.root, self.dur, self.scenes, self.clips, self.tags = Path(root), dur, [], {}, []
        self._used = {}

    def clip(self, cid, src, w0, w1, a, b, panel=False, where="mid", crop=None, src_in=None):
        """w0/w1: source window to find a clean shot in. src_in given -> used as is, but it must sit inside one
        indexed shot (checked), so hand-picked moments can never straddle a cut either."""
        assert b - a <= 5.0 + 1e-6, f"{cid}: shot longer than 5 s"
        assert cid not in self.clips, cid
        used = self._used.setdefault(src, set())
        if src_in is not None:
            from shots_index import shots
            ok = [s for s in shots(src) if s[0] - 0.02 <= src_in and src_in + (b - a) <= s[1] + 0.02]
            assert ok, f"{cid}: {src} {src_in}+{b - a:.2f}s crosses a shot cut"
        if src_in is None:
            try:
                src_in = pick(src, w0, w1, b - a, used, where)
            except ValueError as e:        # collect, so one build run lists every window that needs fixing
                self.fails = getattr(self, "fails", []) + [f"{cid}: {e}"]
                src_in = w0
        self.clips[cid] = {"id": cid, "src": src, "src_in": src_in, "slot": [round(a, 3), round(b, 3)],
                           "crop": crop if crop is not None else CROPS.get(src), "panel": panel}
        return cid

    def burst(self, prefix, src, w0, w1, times, where="mid", crop=None):
        """SLIPSTRM run: consecutive full-frame clips cut at `times` (t0, t1, t2, ...), each from the next clean
        shot in the source window, so every cut is a real change of shot."""
        ids = []
        for i, (a, b) in enumerate(zip(times, times[1:])):
            ids.append(self.clip(f"{prefix}{i:02d}", src, w0, w1, a, b, where=where, crop=crop))
        return ids

    def tag(self, a, b, code, text):
        self.tags.append((a, b, code, text))

    def _video(self, c, s0):
        a, b = c["slot"]
        st = "" if c["panel"] else ' style="z-index:1;"'
        cls = "clip" if c["panel"] else "clip full"
        return (f'<video id="{c["id"]}" class="{cls}" src="assets/clips/{c["id"]}.mp4" data-start="{round(a - s0, 3)}" '
                f'data-duration="{round(b - a, 3)}" muted playsinline preload="auto"{st}></video>')

    def pv(self, cid):
        """placeholder for a panel clip inside a panel box; filled in by scene()."""
        return f"[[PV:{cid}]]"

    def scene(self, cid, s0, s1, body, js, css=""):
        full = "".join(self._video(c, s0) for c in self.clips.values()
                       if not c["panel"] and s0 - 1e-6 <= c["slot"][0] < s1 - 1e-6)
        body = re.sub(r"\[\[PV:([\w-]+)\]\]", lambda m: self._video(self.clips[m.group(1)], s0), body)
        conv = lambda m: str(round(float(m.group(1)) - s0, 3))
        js = re.sub(r"@([\d.]+)", conv, js)
        body = re.sub(r'data-(start)="@([\d.]+)"', lambda m: f'data-start="{round(float(m.group(2)) - s0, 3)}"', body)
        self.scenes.append((cid, round(s0, 3), round(s1 - s0, 3), CSS + EXTRA_CSS + E2_CSS + css, full + body, js))

    def write(self, frame, reveals=()):
        if getattr(self, "fails", None):
            raise SystemExit("clip windows without a clean shot:\n  " + "\n  ".join(self.fails))
        man = {"note": "generated by build.py (Act2, shot-indexed in-points)",
               "clips": [{k: v for k, v in c.items() if k != "panel"} for c in self.clips.values()]}
        (self.root / "clips_manifest.json").write_text(json.dumps(man, indent=1), encoding="utf-8")
        extra = ""
        if reveals:
            from pff_reveal import REVEAL_HEAD, copy_reveal_assets
            copy_reveal_assets(self.root); extra = REVEAL_HEAD
        write_index(self.root, self.scenes + list(reveals), frame, self.dur, extra_head=extra)


def show(sel, a, b=None, d=0.3):
    """fade a full-frame layer in at a (and out at b)."""
    s = f'  tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {d}, ease: "power1.inOut" }}, @{a});'
    if b is not None:
        s += f'\n  tl.to("{sel}", {{ opacity: 0, duration: {d}, ease: "power1.inOut" }}, @{round(b - d, 3)});'
    return s


def bg(cid, a, b, z=6, extra=""):
    """dark grid ground for graphic cards, with two faint gold rings (Winning Formula's arcs, in our colours)."""
    return (f'<div id="{cid}" style="position:absolute; inset:0; opacity:0; z-index:{z};"><div class="g-bg"></div>'
            f'<div class="g-ring" style="left:1180px; top:-260px; width:1200px; height:1200px;"></div>'
            f'<div class="g-ring" style="left:1330px; top:-110px; width:900px; height:900px;"></div>{extra}', show(f"#{cid}", a, b))


# ------------------------------------------------------------------------------------------------ SLIPSTRM
def punch(pid, num, label, a, b, unit="", z=7, left=110, bottom=150, size=330, count=None):
    """Huge number slammed onto footage (bottom-left) + label. count=(from, to): counts up in the first 0.9 s."""
    n_html = f'<span id="{pid}_v">{count[0] if count else num}</span>' + (f'<span class="u">{unit}</span>' if unit else "")
    html = (f'<div id="{pid}_sc" class="pu-sc" style="z-index:{z};"></div>'
            f'<div id="{pid}" class="pu" style="z-index:{z}; left:{left}px; bottom:{bottom}px;"><div class="n" style="font-size:{size}px;">{n_html}</div>'
            f'<div id="{pid}_l" class="l">{label}</div></div>')
    js = [f'  tl.to("#{pid}_sc", {{ opacity: 1, duration: 0.3 }}, @{a});',
          f'  tl.fromTo("#{pid}", {{ opacity: 0, scale: 1.45, transformOrigin: "0% 100%" }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "expo.out" }}, @{a});',
          f'  tl.fromTo("#{pid}", {{ x: -6 }}, {{ x: 0, duration: 0.18, ease: "rough({{ strength: 2, points: 6, template: none.out, taper: out, randomize: false }})" }}, @{round(a + 0.2, 3)});',
          f'  tl.fromTo("#{pid}_l", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, @{round(a + 0.16, 3)});']
    if count:
        js.append(f'  (function () {{ const o = {{ v: {count[0]} }}; const el = document.querySelector("#{pid}_v"); '
                  f'tl.fromTo(o, {{ v: {count[0]} }}, {{ v: {count[1]}, duration: 0.9, ease: "power2.out", onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, @{round(a + 0.05, 3)}); }})();')
    if b is not None:
        js.append(f'  tl.to(["#{pid}", "#{pid}_sc"], {{ opacity: 0, duration: 0.22, ease: "power1.in" }}, @{round(b - 0.22, 3)});')
    return html, "\n".join(js)


def kinetic(kid, words, a, b, left=110, top=None, bottom=170, width=1500, z=7, scrim=True):
    """Mixed-weight hook text over footage. words: [(text, at, style)] style: 'B' big Bebas, 's' small italic,
    add 'g' for gold, '/' as text forces a line break."""
    parts, js = [], []
    for i, (t, at, st) in enumerate(words):
        if t == "/":
            parts.append('<div style="flex-basis:100%; height:0;"></div>'); continue
        cls = ("B" if "B" in st else "s") + (" gd" if "g" in st else "")
        parts.append(f'<span id="{kid}w{i}" class="w {cls}">{t}</span>')
        js.append(f'  tl.fromTo("#{kid}w{i}", {{ opacity: 0, y: 34, scale: .92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(1.6)" }}, @{at});')
    pos = f"top:{top}px;" if top is not None else f"bottom:{bottom}px;"
    sc = f'<div id="{kid}_sc" class="pu-sc" style="z-index:{z};"></div>' if scrim else ""
    html = f'{sc}<div id="{kid}" class="kn" style="left:{left}px; {pos} width:{width}px; z-index:{z};">{"".join(parts)}</div>'
    if scrim:
        js.insert(0, f'  tl.to("#{kid}_sc", {{ opacity: 1, duration: 0.3 }}, @{round(words[0][1] - 0.1, 3)});')
    if b is not None:
        js.append(f'  tl.to("#{kid}' + (f', #{kid}_sc' if scrim else "") + f'", {{ opacity: 0, duration: 0.22 }}, @{round(b - 0.22, 3)});')
    return html, "\n".join(js)


def table(tid, title, kicker, cols, header, rows, a, b, hl=None, z=8):
    """Full-screen data card. cols: CSS grid-template-columns. rows: list of lists. hl: (row_index, t) gold row."""
    hd = "".join(f"<div>{h}</div>" for h in header)
    rr = []
    for i, r in enumerate(rows):
        rr.append(f'<div id="{tid}r{i}" class="tb-r" style="grid-template-columns:{cols};"><div id="{tid}h{i}" class="hl"></div>'
                  + "".join(f"<div>{c}</div>" for c in r) + "</div>")
    g, gj = bg(f"{tid}bg", a, b, z)
    html = (g + f'<div class="tb"><div class="tb-t"><div class="b"></div><div class="x">{title}</div></div>'
            f'<div class="tb-k">{kicker}</div><div class="tb-r hd" style="grid-template-columns:{cols};">{hd}</div>{"".join(rr)}</div></div>')
    js = [gj, f'  tl.to("#{tid}bg .tb-r:not(.hd)", {{ opacity: 1, duration: 0.3, stagger: 0.09, ease: "power2.out" }}, @{round(a + 0.25, 3)});']
    if hl:
        i, t = hl
        js.append(f'  tl.to("#{tid}h{i}", {{ scaleX: 1, duration: 0.45, ease: "power3.inOut" }}, @{t}); tl.to("#{tid}r{i}", {{ color: "#0A0A08", duration: 0.2 }}, @{round(t + 0.15, 3)});')
    return html, "\n".join(js)


def vs(vid_, a, b, left, right, t_right=None, z=8, title=None):
    """Two big numbers side by side. left/right: (num, label, sub, colour)."""
    g, gj = bg(f"{vid_}bg", a, b, z)
    def side(k, x, d):
        n, l, s, c = d
        return (f'<div id="{vid_}{k}" class="vs" style="left:{x}px; opacity:0;"><div class="n" style="color:{c};">{n}</div>'
                f'<div class="l" style="color:{c};">{l}</div><div class="s">{s}</div></div>')
    tt = f'<div id="{vid_}t" class="pn-k" style="position:absolute; left:0; right:0; top:150px; text-align:center;">{title}</div>' if title else ""
    html = g + tt + side("L", 160, left) + '<div style="position:absolute; left:958px; top:300px; width:4px; height:500px; background:rgba(236,228,204,.2);"></div>' + side("R", 1000, right) + "</div>"
    tr = t_right if t_right is not None else a + 0.8
    js = [gj, f'  tl.fromTo("#{vid_}L", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "expo.out" }}, @{round(a + 0.15, 3)});',
          f'  tl.fromTo("#{vid_}R", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "expo.out" }}, @{tr});']
    if title:
        js.append(f'  rise("#{vid_}t", @{a}, 20);')
    return html, "\n".join(js)


# ------------------------------------------------------------------------------------------------ Winning Formula
def panel(pid, a, b, steps, media, kicker="", cap=None, tracker_html="", z=6, head_size=170):
    """Split layout. steps: [(t, headline, sub, colour)] - headline swaps at t (first at a+0.1).
    media: [(t0, t1, kind, src, pos)] kind 'img' (assets/images/src) or 'clip' (panel clip id). Each <= 5 s.
    cap: [(t0, t1, text)] small caption under the box."""
    g, gj = bg(f"{pid}", a, b, z)
    m_html, js = [], [gj]
    for i, (t0, t1, kind, src, pos) in enumerate(media):
        assert t1 - t0 <= 5.0 + 1e-6, f"{pid} media {i} longer than 5 s"
        if kind == "img":
            m_html.append(f'<div id="{pid}m{i}" style="position:absolute; inset:0; opacity:0;"><img id="{pid}mi{i}" src="assets/images/{src}" style="object-position:{pos};"/></div>')
            js.append(f'  tl.fromTo("#{pid}mi{i}", {{ scale: 1.0 }}, {{ scale: 1.07, duration: {round(t1 - t0, 3)}, ease: "none" }}, @{t0});')
        else:
            m_html.append(f'<div id="{pid}m{i}" style="position:absolute; inset:0; opacity:0;">[[PV:{src}]]</div>')
        js.append(f'  tl.set("#{pid}m{i}", {{ opacity: 1 }}, @{t0}); tl.set("#{pid}m{i}", {{ opacity: 0 }}, @{t1});')
    h_html = []
    for i, (t, head, sub, col) in enumerate(steps):
        h_html.append(f'<div id="{pid}h{i}" style="position:absolute; left:0; top:0; opacity:0;"><div class="pn-h sl" style="color:{col or CREAM}; font-size:{head_size}px;">{head}</div>'
                      + (f'<div class="pn-s">{sub}</div>' if sub else "") + "</div>")
        js.append(f'  tl.fromTo("#{pid}h{i}", {{ opacity: 0, y: 36 }}, {{ opacity: 1, y: 0, duration: 0.36, ease: "power3.out" }}, @{t});')
        nxt = steps[i + 1][0] if i + 1 < len(steps) else None
        if nxt is not None:
            js.append(f'  tl.to("#{pid}h{i}", {{ opacity: 0, y: -18, duration: 0.2, ease: "power2.in" }}, @{round(nxt - 0.2, 3)});')
    caps = []
    for i, (t0, t1, text) in enumerate(cap or []):
        caps.append(f'<div id="{pid}c{i}" class="pn-cap" style="opacity:0;">{text}</div>')
        js.append(f'  tl.set("#{pid}c{i}", {{ opacity: 1 }}, @{t0}); tl.set("#{pid}c{i}", {{ opacity: 0 }}, @{t1});')
    has_box = bool(media)
    html = (g + f'<div id="{pid}k" class="pn-k" style="position:absolute; left:120px; top:250px; opacity:0;">{kicker}</div>'
            f'<div style="position:absolute; left:120px; top:{330 if has_box else 380}px; width:{860 if has_box else 1600}px; height:420px;">{"".join(h_html)}</div>'
            + (f'<div id="{pid}bx" class="pn-box" style="opacity:0;">{"".join(m_html)}</div>' if has_box else "")
            + "".join(caps) + tracker_html + "</div>")
    js.insert(1, f'  rise("#{pid}k", @{round(a + 0.05, 3)}, 20);')
    if has_box:
        js.insert(1, f'  tl.fromTo("#{pid}bx", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, @{round(a + 0.1, 3)});')
    return html, "\n".join(js)


def tracker(tid, races, marks, a, fill_to=None):
    """Race-by-race tracker along the bottom of a panel. races: [(name, date)].
    marks: [(t, idx, tag, colour)] - the gold line runs to race idx at t and its tag pops above it."""
    n = len(races)
    x = lambda i: 100 * i / (n - 1)
    dots = "".join(f'<div id="{tid}d{i}" class="d" style="left:{x(i):.3f}%"></div><div class="n" style="left:{x(i):.3f}%">{nm}</div>'
                   f'<div class="dt" style="left:{x(i):.3f}%">{dt}</div>' for i, (nm, dt) in enumerate(races))
    tags = "".join(f'<div id="{tid}t{k}" class="tg" style="left:{x(i):.3f}%; background:{c}; color:{GROUND if c in (GOLD, CREAM) else CREAM};">{tg}</div>'
                   for k, (t, i, tg, c) in enumerate(marks))
    html = f'<div id="{tid}" class="tr" style="opacity:0;"><div id="{tid}f" class="f"></div>{dots}{tags}</div>'
    js = [f'  tl.to("#{tid}", {{ opacity: 1, duration: 0.4 }}, @{round(a + 0.2, 3)});']
    for k, (t, i, tg, c) in enumerate(marks):
        js.append(f'  tl.to("#{tid}f", {{ width: "{x(i):.3f}%", duration: 0.5, ease: "power2.inOut" }}, @{round(t - 0.3, 3)});'
                  f' tl.set("#{tid}d{i}", {{ className: "d on" }}, @{round(t, 3)});'
                  f' tl.fromTo("#{tid}t{k}", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, @{round(t, 3)});')
    return html, "\n".join(js)


def quote(qid, src_line, name, text, photos, a, b, hl=(), z=8, size=60):
    """Portrait + source line + name + typed quote (words in `hl` gold) + an audio waveform.
    photos: [(file, object-position)] split evenly over the card (each <= 5 s)."""
    n = len(photos); seg = (b - a) / n
    assert seg <= 5.0 + 1e-6 or n == 1 and b - a <= 9.0, f"{qid}: photo longer than 5 s - give more photos"
    g, gj = bg(f"{qid}", a, b, z)
    imgs = "".join(f'<img id="{qid}p{i}" src="assets/images/{f}" style="object-position:{p}; opacity:{1 if i == 0 else 0};"/>' for i, (f, p) in enumerate(photos))
    hls = {h.lower().strip(".,!?“”\"") for h in hl}
    ws = text.split()
    q = " ".join(f'<span class="w{" h" if w.lower().strip(".,!?“”\"") in hls else ""}">{w}</span>' for w in ws)
    bars = "".join("<i></i>" for _ in range(64))
    html = (g + f'<div id="{qid}ph" class="qt-ph">{imgs}</div><div class="qt-r"><div id="{qid}s" class="qt-src" style="opacity:0;">{src_line}</div>'
            f'<div id="{qid}n" class="qt-nm" style="opacity:0;">{name}</div><div id="{qid}q" class="qt-q" style="font-size:{size}px;">{q}</div></div>'
            f'<div id="{qid}wv" class="qt-wv">{bars}</div></div>')
    js = [gj, f'  tl.fromTo("#{qid}ph", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, @{round(a + 0.05, 3)});',
          f'  rise("#{qid}s", @{round(a + 0.15, 3)}, 16); rise("#{qid}n", @{round(a + 0.25, 3)}, 24);']
    for i in range(n):
        t = round(a + i * seg, 3)
        if i:
            js.append(f'  tl.set("#{qid}p{i}", {{ opacity: 1 }}, @{t});')
        js.append(f'  tl.fromTo("#{qid}p{i}", {{ scale: {1.0 if i % 2 == 0 else 1.06} }}, {{ scale: {1.06 if i % 2 == 0 else 1.0}, duration: {round(seg, 3)}, ease: "none" }}, @{t});')
    st = max(0.09, min(0.3, (b - a - 1.6) / max(1, len(ws))))
    js.append(f'  tl.to("#{qid}q .w", {{ opacity: 1, duration: 0.22, stagger: {round(st, 3)}, ease: "power1.out" }}, @{round(a + 0.5, 3)});')
    # waveform: deterministic pseudo-random heights, pulsing while the words appear
    js.append(f'  tl.to("#{qid}wv i", {{ scaleY: (i) => 0.15 + 0.85 * Math.abs(Math.sin(i * 12.9898 + 78.233) * 43758.5453 % 1), '
              f'duration: 0.16, ease: "sine.inOut", repeat: {max(1, int((b - a - 0.8) / 0.16))}, yoyo: true, stagger: {{ each: 0.004, from: "center" }} }}, @{round(a + 0.5, 3)});')
    return html, "\n".join(js)


def splitbar(bid, stages, top, a, label_a="ENGINE", label_e="BATTERY"):
    """100% bar: combustion share (cream) | electric share (gold). stages: [(t, ice_pct)]."""
    p0 = stages[0][1]
    html = (f'<div id="{bid}" class="sb" style="top:{top}px; opacity:0;"><div id="{bid}a" class="a" style="width:{p0}%;">{label_a} <span id="{bid}av" style="margin-left:18px;">{p0}</span>%</div>'
            f'<div id="{bid}e" class="e"><span id="{bid}ev">{100 - p0}</span>%&nbsp; {label_e}</div></div>')
    js = [f'  rise("#{bid}", @{a}, 24);']
    for t, p in stages[1:]:
        js.append(f'  tl.to("#{bid}a", {{ width: "{p}%", duration: 0.8, ease: "power3.inOut" }}, @{t});'
                  f' tl.set("#{bid}av", {{ textContent: "{p}" }}, @{round(t + 0.4, 3)}); tl.set("#{bid}ev", {{ textContent: "{100 - p}" }}, @{round(t + 0.4, 3)});')
    return html, "\n".join(js)


def checklist(cid, items, z=8):
    """Numbered items rising at their times. items: [(t, title, sub)]."""
    its = "".join(f'<div id="{cid}{i}" class="it"><div class="nb">{i + 1}</div><div><div class="tx">{t}</div>'
                  + (f'<div class="sx">{s}</div>' if s else "") + "</div></div>" for i, (at, t, s) in enumerate(items))
    html = f'<div class="ck" style="z-index:{z};">{its}</div>'
    js = "\n".join(f'  rise("#{cid}{i}", @{at}, 30);' for i, (at, t, s) in enumerate(items))
    return html, js


def article(aid, img, outlet, date, a, b, marks=(), z=9, img_w=1320):
    """Article screenshot card (channel rule: every sourced fact -> outlet visible, the line highlighted).
    marks: [(t, x, y, w, h)] highlight boxes in image pixels (after scaling to img_w)."""
    g, gj = bg(f"{aid}", a, b, z)
    mk = "".join(f'<div id="{aid}k{i}" class="mk" style="left:{40 + x}px; top:{30 + y}px; width:{w}px; height:{h}px;"></div>' for i, (t, x, y, w, h) in enumerate(marks))
    html = (g + f'<div id="{aid}c" class="ar-card"><div class="hd"><div class="o">{outlet}</div><div class="d">{date}</div></div>'
            f'<div class="bd"><img src="assets/images/{img}" style="width:{img_w}px;"/>{mk}</div></div></div>')
    js = [gj, f'  tl.fromTo("#{aid}c", {{ opacity: 0, y: 50, rotation: -1.2 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.5, ease: "power3.out" }}, @{round(a + 0.05, 3)});',
          f'  tl.fromTo("#{aid}c", {{ scale: 1 }}, {{ scale: 1.04, duration: {round(b - a, 3)}, ease: "none", transformOrigin: "50% 40%" }}, @{a});']
    for i, (t, x, y, w, h) in enumerate(marks):
        js.append(f'  tl.to("#{aid}k{i}", {{ scaleX: 1, duration: 0.45, ease: "power2.inOut" }}, @{t});')
    return html, "\n".join(js)


def battery(bid, left, top, keys, w=620, h=200, label=True):
    """Battery outline whose charge follows keys: [(t, pct, state_text, colour)]."""
    p0 = keys[0][1]
    html = (f'<div id="{bid}" style="position:absolute; left:{left}px; top:{top}px; opacity:0;">'
            f'<div style="position:relative; width:{w}px; height:{h}px; border:5px solid #ECE4CC; border-radius:14px; padding:12px;">'
            f'<div id="{bid}f" style="height:100%; width:{p0}%; background:{keys[0][3]}; border-radius:6px;"></div>'
            f'<div style="position:absolute; right:-28px; top:{h / 2 - 34}px; width:18px; height:68px; background:#ECE4CC; border-radius:0 6px 6px 0;"></div></div>'
            + (f'<div style="display:flex; justify-content:space-between; margin-top:20px;"><div id="{bid}s" class="cap" style="color:{keys[0][3]};">{keys[0][2]}</div>'
               f'<div class="bebas" style="font-size:64px;"><span id="{bid}p">{p0}</span>%</div></div>' if label else "") + "</div>")
    js = [f'  rise("#{bid}", @{keys[0][0]}, 24);']
    for (t0, p0_, s0, c0), (t, p, s, c) in zip(keys, keys[1:]):
        js.append(f'  (function () {{ const o = {{ v: {p0_} }}; const el = document.querySelector("#{bid}p"); '
                  f'tl.fromTo(o, {{ v: {p0_} }}, {{ v: {p}, duration: {round(max(0.3, min(1.6, t - t0 - 0.1)), 3)}, ease: "power1.inOut", onUpdate: () => {{ if (el) el.textContent = Math.round(o.v); }} }}, @{t}); }})();'
                  f' tl.to("#{bid}f", {{ width: "{p}%", backgroundColor: "{c}", duration: {round(max(0.3, min(1.6, t - t0 - 0.1)), 3)}, ease: "power1.inOut" }}, @{t});'
                  + (f' tl.set("#{bid}s", {{ textContent: "{s}", color: "{c}" }}, @{t});' if label else ""))
    return html, "\n".join(js)


def trace(tid, points, left, top, w, h, a, dur, colour=GOLD, label=None, dashed=False):
    """Speed line drawn left to right. points: [(x 0..1, y 0..1)] (y up)."""
    d = "M " + " L ".join(f"{x * w:.1f} {h - y * h:.1f}" for x, y in points)
    dash = ' stroke-dasharray="14 10"' if dashed else ""
    html = (f'<svg id="{tid}" style="position:absolute; left:{left}px; top:{top}px; overflow:visible;" width="{w}" height="{h}">'
            f'<path id="{tid}p" d="{d}" fill="none" stroke="{colour}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"{dash} pathLength="1000" '
            f'style="stroke-dashoffset:1000;{"" if dashed else " stroke-dasharray:1000;"}"/></svg>')
    if dashed:   # dashed line: reveal with a clip instead
        html = html.replace(f'<svg id="{tid}"', f'<svg id="{tid}" ').replace('style="stroke-dashoffset:1000;"', "")
        js = f'  tl.fromTo("#{tid}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {dur}, ease: "none" }}, @{a});'
    else:
        js = f'  tl.to("#{tid}p", {{ strokeDashoffset: 0, duration: {dur}, ease: "none" }}, @{a});'
    return html, js


def trackmap(tid, path_d, vb, left, top, w, dots, a, b_draw=1.2, label=None):
    """Track outline (SVG path in viewBox vb) drawn in, with dots moving along it.
    dots: [(id, colour, text, [(t, frac 0..1), ...])]."""
    vbx = vb.split()
    h = w * float(vbx[3]) / float(vbx[2])
    dhtml = "".join(f'<g id="{tid}{d[0]}" style="opacity:0;"><circle r="20" fill="{d[1]}" stroke="#0A0A08" stroke-width="5"/>'
                    f'<text x="30" y="-24" fill="{d[1]}" font-family="Barlow Condensed" font-weight="600" font-size="34" letter-spacing="4">{d[2]}</text></g>' for d in dots)
    html = (f'<svg id="{tid}" style="position:absolute; left:{left}px; top:{top}px; overflow:visible;" width="{w}" height="{h:.0f}" viewBox="{vb}">'
            f'<path id="{tid}p" d="{path_d}" fill="none" stroke="rgba(236,228,204,.85)" stroke-width="9" stroke-linejoin="round" pathLength="1000" style="stroke-dasharray:1000; stroke-dashoffset:1000;"/>'
            f'{dhtml}</svg>')
    js = [f'  tl.to("#{tid}p", {{ strokeDashoffset: 0, duration: {b_draw}, ease: "power2.inOut" }}, @{a});']
    for did, col, txt, keys in dots:
        js.append(f'  (function () {{ const p = document.querySelector("#{tid}p"); const g = document.querySelector("#{tid}{did}"); const L = p.getTotalLength(); const o = {{ f: {keys[0][1]} }};'
                  f' const put = () => {{ const q = p.getPointAtLength(L * o.f); g.setAttribute("transform", "translate(" + q.x + "," + q.y + ")"); }}; put();'
                  f' tl.to(g, {{ opacity: 1, duration: 0.3 }}, @{keys[0][0]});'
                  + "".join(f' tl.fromTo(o, {{ f: {k0[1]} }}, {{ f: {k1[1]}, duration: {round(k1[0] - k0[0], 3)}, ease: "none", onUpdate: put, immediateRender: false }}, @{k0[0]});'
                            for k0, k1 in zip(keys, keys[1:])) + " })();")
    return html, "\n".join(js)


# ------------------------------------------------------------------------------------------------ authoring helpers
class VO:
    """Word times of a segment's voiceover (assets/transcript.json, local times).
    vo.at("hits the wall") -> start of 'hits'; vo.end("hits the wall") -> end of 'wall'. n = which occurrence."""

    def __init__(self, root):
        self.w = json.loads((Path(root) / "assets/transcript.json").read_text(encoding="utf-8"))["words"]
        self.k = [re.sub(r"[^a-z0-9]", "", w["word"].lower()) for w in self.w]

    def _find(self, phrase, n=0):
        kk = [re.sub(r"[^a-z0-9]", "", x.lower()) for x in phrase.split()]
        hits = [i for i in range(len(self.k)) if self.k[i:i + len(kk)] == kk]
        if len(hits) <= n:
            raise KeyError(f"phrase not in VO: {phrase!r} (#{n})")
        return hits[n], hits[n] + len(kk) - 1

    def at(self, phrase, n=0, lead=0.04):
        return round(self.w[self._find(phrase, n)[0]]["start"] - lead, 3)

    def end(self, phrase, n=0):
        return round(self.w[self._find(phrase, n)[1]]["end"], 3)


def still(root, src, t, name, crop=None, w=1280):
    """Grab a source frame as a photo (assets/images/<name>.jpg)."""
    import subprocess
    out = Path(root) / "assets/images" / f"{name}.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        vf = (f"crop={crop}," if crop else "") + f"scale={w}:-2"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(Path(__file__).parents[1] / "research/sources" / f"{src}.mp4"),
                        "-frames:v", "1", "-vf", vf, "-q:v", "3", str(out)], check=True)
    return f"{name}.jpg"


def seg_setup(root):
    """copy fonts, libs and the logo into a new segment folder (from Episode 1's seg-04) + package files."""
    import shutil
    root = Path(root); pff = Path(__file__).parents[1]; src = pff / "segments/seg-04-how"
    for sub in ("assets/fonts", "assets/lib"):
        d = root / sub; d.mkdir(parents=True, exist_ok=True)
        for f in (src / sub).iterdir():
            if not (d / f.name).exists():
                shutil.copy(f, d / f.name)
    (root / "assets/images").mkdir(parents=True, exist_ok=True)
    if not (root / "assets/images/pf_logo.png").exists():
        shutil.copy(pff / "brand/pf_logo.png", root / "assets/images/pf_logo.png")
    for f in ("hyperframes.json", "package.json"):
        if not (root / f).exists():
            shutil.copy(src / f, root / f)


ACTS_E2 = ["COLD OPEN", "I · THE RULEBOOK", "II · WHAT BROKE", "III · THE FIX", "IV · THE CRACK", "V · SPA", "ENDING"]
HL_CROP = "1440:810:400:100"   # F1 race highlights: drops the timing tower, the F1 bug and the lower straps


def make_bgm(root, parts, dur, target=-15.0):
    """Music bed for a segment -> assets/audio/bgm.wav (Episode 1 beds sit at ~-15 LUFS, played at 0.13).
    parts: [(track file in assets_shared/music, track_offset, at, length)] crossfaded 1.2 s where they meet."""
    import subprocess
    root = Path(root); music = Path(__file__).parents[1] / "assets_shared/music"
    out = root / "assets/audio/bgm.wav"
    ins, flt = [], []
    for i, (trk, off, at, ln) in enumerate(parts):
        ins += ["-ss", str(off), "-t", str(ln + 1.2), "-i", str(music / trk)]
        fi = 0.0 if i == 0 else 1.2
        flt.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d={max(0.05, fi)},"
                   f"afade=t=out:st={ln}:d=1.2,adelay={int(at * 1000)}|{int(at * 1000)}[m{i}]")
    mix = "".join(f"[m{i}]" for i in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,atrim=0:{dur},afade=t=out:st={dur - 2.0}:d=2.0[mx]"
    tmp = out.with_suffix(".tmp.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt) + ";" + mix, "-map", "[mx]", "-ar", "48000", str(tmp)], check=True)
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", f"volume={target - I:.2f}dB", str(out)], check=True)
    tmp.unlink()


def chapter(cid, a, b, kicker, title, z=9):
    """Spoken section heading -> its own card (the narrator reads it aloud). Gold kicker, rule, big title."""
    g, gj = bg(cid, a, b, z)
    html = (g + f'<div style="position:absolute; left:160px; top:360px;"><div id="{cid}k" class="pn-k" style="opacity:0; color:#FCCE20; letter-spacing:.5em;">{kicker}</div>'
            f'<div id="{cid}r" style="width:560px; height:3px; background:#FCCE20; margin:24px 0 20px; transform-origin:left;"></div>'
            f'<div id="{cid}t" class="bebas" style="font-size:200px; line-height:.92; opacity:0; max-width:1600px;">{title}</div></div></div>')
    js = "\n".join([gj, f'  rise("#{cid}k", @{round(a + 0.1, 3)}, 20);',
                    f'  tl.fromTo("#{cid}r", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.6, ease: "power3.inOut" }}, @{round(a + 0.2, 3)});',
                    f'  tl.fromTo("#{cid}t", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, @{round(a + 0.3, 3)});'])
    return html, js
