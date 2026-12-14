"""Veyora demo v4 — generates index.html + compositions/*.html (static HTML, GSAP).

Run from the project folder:  python build/make_sfx.py  (once)  then  python build/build.py
Style taken from the reference breakdown in ../research/reference-breakdown.md.
All times written below are ROOT seconds, aligned to assets/voiceovers/vo.transcript.json.
"""
import os

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMP = os.path.join(PROJ, "compositions")
TOTAL = 100.5

PLUM, PLUM_D, LOGO = "#432b38", "#1a1016", "#8a5f78"
AMBER, AMBER2 = "#f5a623", "#e08a1e"
INK, MUTED = "#2b1b24", "#6b5a66"
GREEN, RED = "#22a06b", "#e0473f"
WX, WY, WW, WH = 160, 110, 1600, 900
S0 = WW / 1920.0
SIDEBAR = {"dash": 118, "fleet": 168, "drivers": 216, "trips": 266, "billing": 314, "maint": 364, "fuel": 412}

GLOW = {
    "plum": "0 30px 90px rgba(67,43,56,0.38), 0 0 0 2px rgba(138,95,120,0.55)",
    "amber": "0 30px 90px rgba(224,138,30,0.40), 0 0 0 2px rgba(245,166,35,0.85)",
    "green": "0 30px 90px rgba(34,160,107,0.35), 0 0 0 2px rgba(34,160,107,0.8)",
    "red": "0 30px 90px rgba(224,71,63,0.38), 0 0 0 2px rgba(224,71,63,0.85)",
}
GLOW0 = "0 0px 0px rgba(67,43,56,0), 0 0 0 0px rgba(138,95,120,0)"

SFX_DUR = {"whoosh-fast.wav": .45, "whoosh-long.wav": .8, "whoosh-out.wav": .35, "click.wav": .09, "click-soft.wav": .08,
           "type-0.wav": .05, "type-1.wav": .05, "type-2.wav": .05, "type-3.wav": .05, "pop.wav": .12, "pop-low.wav": .14,
           "riser.wav": 1.4, "riser-short.wav": .7, "sub-hit.wav": 1.6, "chime.wav": 1.3, "chime-success.wav": 1.5,
           "sparkle.wav": .9, "swish.wav": .22, "swish-up.wav": .25, "count.wav": .04, "land.wav": .25, "flag.wav": .32}
SFX = []  # (root_t, file, vol)


def sfx(t, f, v=0.5):
    SFX.append((round(t, 3), f, v))


def r(x):
    return round(x, 3)


def cam_state(cx, cy, z):
    s = S0 * z
    x = WW / 2 - cx * s
    y = WH / 2 - cy * s
    x = min(0.0, max(WW - 1920 * s, x))
    y = min(0.0, max(WH - 1080 * s, y))
    return round(x, 2), round(y, 2), round(s, 5)


BASE = cam_state(960, 540, 1)

HAND = ('<svg viewBox="0 0 64 64" width="76" height="76"><path d="M24 6c-3 0-5 2-5 5v24l-5-5c-2-2-5-2-7 0s-2 5 0 7l14 15c3 3 7 5 11 5h6'
        'c8 0 14-6 14-14V27c0-3-2-5-5-5s-5 2-5 5v-2c0-3-2-5-5-5s-5 2-5 5v-1c0-3-2-5-5-5-1 0-2 0-3 1V11c0-3-2-5-5-5z" '
        'fill="#fff" stroke="#1d1218" stroke-width="3" stroke-linejoin="round"/></svg>')
STAR = '<svg viewBox="-50 -50 100 100"><path d="M0-50C4-12 12-4 50 0C12 4 4 12 0 50C-4 12-12 4-50 0C-12-4-4-12 0-50Z" fill="url(#sg)"/><defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f5a623"/><stop offset="1" stop-color="#8a5f78"/></linearGradient></defs></svg>'
PULSE_D = "M0 300 H760 L840 300 L900 120 L990 470 L1060 300 H1180"

COMMON_CSS = f"""
    #root {{ position:absolute; inset:0; overflow:hidden; font-family:'Inter',sans-serif; }}
    .light {{ position:absolute; inset:0; background:#f6f2f7; overflow:hidden; }}
    .light .o1 {{ position:absolute; left:-380px; top:-420px; width:1100px; height:1100px; border-radius:50%;
                 background:radial-gradient(circle, rgba(138,95,120,0.42) 0%, rgba(138,95,120,0) 62%); }}
    .light .o2 {{ position:absolute; right:-420px; bottom:-520px; width:1200px; height:1200px; border-radius:50%;
                 background:radial-gradient(circle, rgba(245,166,35,0.40) 0%, rgba(245,166,35,0) 60%); }}
    .light .o3 {{ position:absolute; right:180px; top:-260px; width:600px; height:600px; border-radius:50%;
                 background:radial-gradient(circle, rgba(196,140,255,0.22) 0%, rgba(196,140,255,0) 62%); }}
    .light .grid {{ position:absolute; inset:0; background-image:radial-gradient(rgba(67,43,56,0.10) 1.3px, transparent 1.5px); background-size:30px 30px; }}
    .dark {{ position:absolute; inset:0; background:{PLUM_D}; overflow:hidden; }}
    .dark .a1 {{ position:absolute; left:-10%; right:-10%; bottom:-560px; height:1100px; border-radius:50%;
                background:radial-gradient(ellipse at 50% 50%, rgba(245,166,35,0.55) 0%, rgba(224,138,30,0.18) 35%, rgba(26,16,22,0) 62%); }}
    .dark .a2 {{ position:absolute; left:-300px; bottom:-500px; width:1300px; height:1000px; border-radius:50%;
                background:radial-gradient(ellipse, rgba(138,95,120,0.65) 0%, rgba(138,95,120,0) 60%); }}
    .dark .grid {{ position:absolute; inset:0; background-image:linear-gradient(rgba(255,255,255,0.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.035) 1px, transparent 1px); background-size:80px 80px; }}
    .stage {{ position:absolute; inset:0; perspective:2400px; }}
    .win {{ position:absolute; left:{WX}px; top:{WY}px; width:{WW}px; height:{WH}px; border-radius:20px; overflow:hidden; background:#fff;
           box-shadow:0 0 0 1.5px rgba(67,43,56,0.10), 0 50px 120px rgba(67,43,56,0.26); }}
    .cam {{ position:absolute; left:0; top:0; width:1920px; height:1080px; transform-origin:0 0; }}
    .rec {{ position:absolute; left:0; top:0; width:1920px; height:1080px; object-fit:cover; }}
    .poster {{ position:absolute; left:0; top:0; width:1920px; height:1080px; }}
    .dim {{ position:absolute; inset:0; background:#f6f2f7; opacity:0; }}
    .lift {{ position:absolute; overflow:hidden; border-radius:12px; background:#fff; opacity:0; }}
    .lift img {{ position:absolute; }}
    .ol {{ position:absolute; overflow:visible; }}
    .ol rect {{ fill:none; stroke-width:4; }}
    .oltag {{ position:absolute; font-weight:700; font-size:28px; color:#fff; padding:8px 16px; border-radius:12px; white-space:nowrap; opacity:0; }}
    .kin {{ position:absolute; left:0; right:0; text-align:center; font-weight:800; letter-spacing:-0.035em; color:{INK}; white-space:nowrap; }}
    .kin .w {{ display:inline-block; margin:0 0.13em; }}
    .acc {{ background:linear-gradient(100deg, {AMBER} 0%, {AMBER2} 35%, {LOGO} 70%, {AMBER} 100%); background-size:220% 100%;
           -webkit-background-clip:text; background-clip:text; color:transparent; }}
    .label {{ position:absolute; left:{WX}px; top:30px; height:58px; display:flex; align-items:center; gap:14px; padding:0 24px 0 12px;
             background:#fff; border-radius:16px; box-shadow:0 10px 30px rgba(67,43,56,0.12), 0 0 0 1px rgba(67,43,56,0.06);
             font-weight:800; font-size:30px; color:{INK}; white-space:nowrap; opacity:0; }}
    .label .n {{ font-family:'JetBrains Mono',monospace; font-size:28px; color:#fff; background:{PLUM}; border-radius:10px; padding:3px 10px; }}
    .cursor {{ position:absolute; left:0; top:0; width:76px; height:76px; opacity:0; z-index:50; filter:drop-shadow(0 8px 14px rgba(0,0,0,0.35)); }}
    .cursor .hand {{ transform-origin:30% 10%; }}
    .tag {{ position:absolute; display:flex; flex-direction:column; gap:4px; padding:16px 22px; background:#fff; border-radius:18px;
           box-shadow:0 20px 50px rgba(67,43,56,0.20), 0 0 0 1px rgba(67,43,56,0.06); opacity:0; white-space:nowrap; }}
    .tag .k {{ font-size:28px; font-weight:600; color:{MUTED}; }}
    .tag .v {{ font-size:40px; font-weight:800; color:{INK}; letter-spacing:-0.02em; }}
    .tag .v.mono {{ font-family:'JetBrains Mono',monospace; font-size:36px; }}
    .chip {{ position:absolute; display:flex; align-items:center; gap:12px; padding:14px 22px; border-radius:999px; font-weight:800; font-size:30px;
            white-space:nowrap; opacity:0; box-shadow:0 16px 40px rgba(67,43,56,0.20); }}
    .dot {{ width:16px; height:16px; border-radius:50%; display:inline-block; }}
    .star {{ position:absolute; left:860px; top:440px; width:200px; height:200px; opacity:0; }}
    .check {{ position:absolute; width:180px; height:180px; border-radius:50%; opacity:0;
             background:radial-gradient(circle at 35% 30%, rgba(255,255,255,0.95), rgba(222,247,234,0.85) 60%, rgba(34,160,107,0.35));
             box-shadow:0 20px 60px rgba(34,160,107,0.45), inset 0 0 0 3px rgba(255,255,255,0.9); }}
    .check svg {{ position:absolute; inset:0; }}
    .conf {{ position:absolute; width:16px; height:26px; border-radius:4px; opacity:0; }}
"""


class Scene:
    def __init__(self, sid, start, end, world="light"):
        self.id, self.start, self.end, self.world = sid, start, end, world
        self.html, self.js, self.css = [], [], []
        self.n = 0

    def L(self, t):
        return r(t - self.start)

    def uid(self, k):
        self.n += 1
        return f"{self.id}-{k}{self.n}"

    # ---------------------------------------------------------------- worlds
    def bg(self):
        if self.world == "light":
            self.html.append(f'<div class="light"><div class="o1" id="{self.id}-o1"></div><div class="o2" id="{self.id}-o2"></div><div class="o3"></div><div class="grid"></div></div>')
            d = self.end - self.start
            self.js.append(f'tl.fromTo("#{self.id}-o1", {{x:0, y:0}}, {{x:120, y:60, duration:{r(d)}, ease:"none"}}, 0);')
            self.js.append(f'tl.fromTo("#{self.id}-o2", {{x:0, y:0}}, {{x:-140, y:-40, duration:{r(d)}, ease:"none"}}, 0);')
        else:
            self.html.append(f'<div class="dark"><div class="a2" id="{self.id}-a2"></div><div class="a1" id="{self.id}-a1"></div><div class="grid"></div></div>')
            d = self.end - self.start
            self.js.append(f'tl.fromTo("#{self.id}-a1", {{x:-60}}, {{x:60, duration:{r(d)}, ease:"none"}}, 0);')

    # ---------------------------------------------------------------- window + footage
    def window(self, wid, videos, posters=(), left=WX):
        """videos: list of (vid, root_start, root_end, media_start, rate, src)"""
        vs = []
        for p in posters:
            vs.append(f'<img class="poster" src="assets/stills/{p}.png" alt="" />')
        for (vid, a, b, ms, rate, src) in videos:
            vs.append(f'<video id="{vid}" class="clip rec" src="{src}" muted playsinline data-start="{self.L(a)}" data-duration="{r(b-a)}" '
                      f'data-media-start="{ms}" data-playback-rate="{rate}" data-track-index="1"></video>')
        self.html.append(f'''<div class="stage" id="{wid}-stage"><div class="win" id="{wid}" style="left:{left}px;">
      <div class="cam" id="{wid}-cam">{''.join(vs)}</div><div class="dim" id="{wid}-dim"></div></div></div>''')
        x, y, s = BASE
        self.js.append(f'tl.set("#{wid}-cam", {{x:{x}, y:{y}, scale:{s}}}, 0);')
        self.js.append(f'tl.set("#{wid}", {{x:0, y:0, scale:1, rotationY:0, rotationX:0, opacity:1}}, 0);')

    def win_to(self, wid, t, dur=0.8, ease="expo.out", **props):
        p = ", ".join(f"{k}:{v}" for k, v in props.items())
        self.js.append(f'tl.to("#{wid}", {{{p}, duration:{dur}, ease:"{ease}"}}, {self.L(t)});')

    def win_set(self, wid, t, **props):
        p = ", ".join(f"{k}:{v}" for k, v in props.items())
        self.js.append(f'tl.set("#{wid}", {{{p}}}, {self.L(t)});')

    def whip_in(self, wid, t, frm=2300):
        self.win_set(wid, t, x=frm, rotationY=-28, opacity=1)
        self.win_to(wid, t, 0.5, "expo.out", x=0, rotationY=0)
        sfx(t - 0.05, "whoosh-fast.wav", 0.42)

    def whip_out(self, wid, t, to=-2300):
        self.win_to(wid, t, 0.26, "power3.in", x=to, rotationY=28)

    def cam(self, wid, t, cx, cy, z, dur=0.6):
        x, y, s = cam_state(cx, cy, z)
        self.js.append(f'tl.to("#{wid}-cam", {{x:{x}, y:{y}, scale:{s}, duration:{dur}, ease:"power2.inOut"}}, {self.L(t)});')

    def dim(self, wid, t, v, dur=0.35):
        self.js.append(f'tl.to("#{wid}-dim", {{opacity:{v}, duration:{dur}, ease:"power2.inOut"}}, {self.L(t)});')

    # ---------------------------------------------------------------- lifted real UI
    def lift(self, still, box, t_in, t_out, tx, ty, s=1.4, glow="plum", seamless=True, exit="back", rot=0, camst=BASE, wx=WX, z=20):
        lid = self.uid("lift")
        x0, y0, x1, y1 = box
        cx, cy, cs = camst
        w, h = (x1 - x0) * cs, (y1 - y0) * cs
        left, top = wx + cx + x0 * cs, WY + cy + y0 * cs
        self.html.append(f'<div class="lift" id="{lid}" style="left:{r(left)}px; top:{r(top)}px; width:{r(w)}px; height:{r(h)}px; z-index:{z};">'
                         f'<img src="assets/stills/{still}.png" alt="" style="width:{r(1920*cs)}px; height:{r(1080*cs)}px; left:{r(-x0*cs)}px; top:{r(-y0*cs)}px;" /></div>')
        dx, dy = tx - (left + w / 2), ty - (top + h / 2)
        self.js.append(f'tl.set("#{lid}", {{opacity:0, x:0, y:0, scale:1, rotationY:0, boxShadow:"{GLOW0}"}}, 0);')
        if seamless:
            self.js.append(f'tl.set("#{lid}", {{opacity:1}}, {self.L(t_in)});')
        else:
            self.js.append(f'tl.to("#{lid}", {{opacity:1, duration:0.2}}, {self.L(t_in)});')
        self.js.append(f'tl.to("#{lid}", {{x:{r(dx)}, y:{r(dy)}, scale:{s}, rotationY:{rot}, boxShadow:"{GLOW[glow]}", duration:0.7, ease:"expo.out"}}, {self.L(t_in)});')
        sfx(t_in, "swish-up.wav", 0.4)
        sfx(t_in + 0.32, "land.wav", 0.35)
        if exit == "back":
            self.js.append(f'tl.to("#{lid}", {{x:0, y:0, scale:1, rotationY:0, boxShadow:"{GLOW0}", duration:0.45, ease:"power3.inOut"}}, {self.L(t_out)});')
            self.js.append(f'tl.set("#{lid}", {{opacity:0}}, {self.L(t_out + 0.46)});')
        else:
            self.js.append(f'tl.to("#{lid}", {{y:"-=60", scale:{s*0.85}, opacity:0, duration:0.28, ease:"power3.in"}}, {self.L(t_out)});')
            sfx(t_out, "whoosh-out.wav", 0.3)
        return lid

    def pulse_glow(self, lid, t, glow="red", n=2):
        for k in range(n):
            self.js.append(f'tl.to("#{lid}", {{boxShadow:"0 30px 120px rgba(224,71,63,0.75), 0 0 0 6px rgba(224,71,63,0.9)", duration:0.18, ease:"power2.out"}}, {self.L(t + k*0.42)});')
            self.js.append(f'tl.to("#{lid}", {{boxShadow:"{GLOW[glow]}", duration:0.22, ease:"power2.in"}}, {self.L(t + k*0.42 + 0.18)});')

    # ---------------------------------------------------------------- outline boxes that draw on
    def outline(self, box, t_in, t_out, color=AMBER, label=None, camst=BASE, label_pos="above", wx=WX):
        oid = self.uid("ol")
        x0, y0, x1, y1 = box
        cx, cy, cs = camst
        left, top = wx + cx + x0 * cs - 6, WY + cy + y0 * cs - 6
        w, h = (x1 - x0) * cs + 12, (y1 - y0) * cs + 12
        self.html.append(f'<svg class="ol" id="{oid}" style="left:{r(left)}px; top:{r(top)}px; width:{r(w)}px; height:{r(h)}px; z-index:15; filter:drop-shadow(0 0 10px {color});" '
                         f'viewBox="0 0 {r(w)} {r(h)}"><rect x="2" y="2" width="{r(w-4)}" height="{r(h-4)}" rx="12" stroke="{color}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
        self.js.append(f'tl.set("#{oid}", {{opacity:1}}, 0);')
        self.js.append(f'tl.to("#{oid} rect", {{strokeDashoffset:0, duration:0.55, ease:"power2.out"}}, {self.L(t_in)});')
        self.js.append(f'tl.to("#{oid}", {{opacity:0, duration:0.25}}, {self.L(t_out)});')
        sfx(t_in, "swish.wav", 0.25)
        if label:
            tid = oid + "t"
            lx = left
            ly = top - 58 if label_pos == "above" else top + h + 10
            self.html.append(f'<div class="oltag" id="{tid}" style="left:{r(lx)}px; top:{r(ly)}px; background:{color}; z-index:16;">{label}</div>')
            self.js.append(f'tl.fromTo("#{tid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.35, ease:"back.out(1.7)"}}, {self.L(t_in + 0.25)});')
            self.js.append(f'tl.to("#{tid}", {{opacity:0, duration:0.2}}, {self.L(t_out)});')

    # ---------------------------------------------------------------- hand cursor
    def cursor(self, path, clicks):
        """path: [(t, x, y)] stage coords of fingertip; first point is entry (off-screen ok). clicks: [t]"""
        cid = self.uid("cur")
        self.html.append(f'<div class="cursor" id="{cid}"><div class="hand" id="{cid}h">{HAND}</div></div>')
        hx, hy = 21, 5  # fingertip offset in px (24/64*76, 6/64*76)
        t0, x0, y0 = path[0]
        self.js.append(f'tl.set("#{cid}", {{x:{x0-hx}, y:{y0-hy}, opacity:0}}, 0);')
        self.js.append(f'tl.to("#{cid}", {{opacity:1, duration:0.15}}, {self.L(t0)});')
        for (ta, xa, ya), (tb, xb, yb) in zip(path, path[1:]):
            self.js.append(f'tl.to("#{cid}", {{x:{xb-hx}, y:{yb-hy}, duration:{r(tb-ta)}, ease:"power3.inOut"}}, {self.L(ta)});')
        for tc in clicks:
            self.js.append(f'tl.to("#{cid}h", {{scale:0.8, duration:0.07, ease:"power2.in"}}, {self.L(tc)});')
            self.js.append(f'tl.to("#{cid}h", {{scale:1, duration:0.2, ease:"back.out(2)"}}, {self.L(tc + 0.07)});')
            sfx(tc, "click.wav", 0.55)
        tl_, xl, yl = path[-1]
        self.js.append(f'tl.to("#{cid}", {{opacity:0, duration:0.15}}, {self.L(tl_ + 0.25)});')

    def nav_click(self, wid, key, t_click, enter_from=(1500, 1200)):
        y = WY + SIDEBAR[key] * S0
        x = WX + 105 * S0
        self.cursor([(t_click - 0.55, *enter_from), (t_click - 0.05, x, y)], [t_click])

    # ---------------------------------------------------------------- type
    def kinetic(self, words, y, size, t_words, t_out, mode="blur", color=INK, z=30, kid=None, stagger_type=0.035):
        """words: list of (text, accent); t_words: list of root times per word (or one time for typing)"""
        kid = kid or self.uid("kin")
        spans = []
        for i, (w, acc) in enumerate(words):
            cls = "w acc" if acc else "w"
            if mode == "type":
                letters = "".join(f'<span class="ch">{c if c != " " else "&nbsp;"}</span>' for c in w)
                spans.append(f'<span class="{cls}" id="{kid}-{i}">{letters}</span>')
            else:
                spans.append(f'<span class="{cls}" id="{kid}-{i}">{w}</span>')
        caret = f'<span class="caret" id="{kid}-c" style="display:inline-block; width:0.07em; height:0.9em; background:{AMBER}; margin-left:0.06em; vertical-align:-0.08em;"></span>' if mode == "type" else ""
        self.html.append(f'<div class="kin" id="{kid}" style="top:{y - size*0.62}px; font-size:{size}px; color:{color}; z-index:{z};">{"".join(spans)}{caret}</div>')
        if mode == "blur":
            for i, t in enumerate(t_words):
                self.js.append(f'tl.fromTo("#{kid}-{i}", {{opacity:0, filter:"blur(14px)", scale:1.08}}, {{opacity:1, filter:"blur(0px)", scale:1, duration:0.22, ease:"power3.out"}}, {self.L(t)});')
                sfx(t, "swish.wav", 0.18)
        elif mode == "slide":  # IbanFirst: words slide in from the right with blur
            for i, t in enumerate(t_words):
                self.js.append(f'tl.fromTo("#{kid}-{i}", {{opacity:0, x:120, filter:"blur(12px)"}}, {{opacity:1, x:0, filter:"blur(0px)", duration:0.4, ease:"expo.out"}}, {self.L(t)});')
                sfx(t, "swish.wav", 0.2)
        elif mode == "type":
            t = t_words[0]
            n = 0
            self.js.append(f'tl.set("#{kid} .ch", {{opacity:0}}, 0);')
            self.js.append(f'tl.set("#{kid}-c", {{opacity:0}}, 0);')
            self.js.append(f'tl.set("#{kid}-c", {{opacity:1}}, {self.L(t)});')
            for i, (w, _) in enumerate(words):
                self.js.append(f'tl.to("#{kid}-{i} .ch", {{opacity:1, duration:0.01, stagger:{stagger_type}}}, {self.L(t + n*stagger_type)});')
                for k in range(0, len(w), 2):
                    sfx(t + (n + k) * stagger_type, f"type-{(n+k)%4}.wav", 0.35)
                n += len(w)
            for k in range(6):
                self.js.append(f'tl.to("#{kid}-c", {{opacity:{0 if k%2==0 else 1}, duration:0.01}}, {self.L(t + n*stagger_type + 0.25 + k*0.28)});')
        for i, (w, acc) in enumerate(words):
            if acc:
                self.js.append(f'tl.fromTo("#{kid}-{i}", {{backgroundPosition:"100% 0%"}}, {{backgroundPosition:"0% 0%", duration:1.2, ease:"power2.out"}}, {self.L(t_words[min(i, len(t_words)-1)])});')
        if t_out is not None:
            self.js.append(f'tl.to("#{kid}", {{opacity:0, filter:"blur(12px)", duration:0.22, ease:"power2.in"}}, {self.L(t_out)});')
        return kid

    def label(self, num, text, t_in, t_out):
        lid = self.uid("lab")
        self.html.append(f'<div class="label" id="{lid}"><span class="n">{num}</span>{text}</div>')
        self.js.append(f'tl.fromTo("#{lid}", {{opacity:0, clipPath:"inset(0 100% 0 0 round 16px)"}}, {{opacity:1, clipPath:"inset(0 0% 0 0 round 16px)", duration:0.5, ease:"expo.out"}}, {self.L(t_in)});')
        if t_out:
            self.js.append(f'tl.to("#{lid}", {{opacity:0, duration:0.18}}, {self.L(t_out)});')

    def tag(self, k, v, x, y, t_in, t_out, mono=False, border=None, z=25):
        tid = self.uid("tag")
        st = f"border:3px solid {border};" if border else ""
        self.html.append(f'<div class="tag" id="{tid}" style="left:{x}px; top:{y}px; z-index:{z}; {st}"><span class="k">{k}</span><span class="v{" mono" if mono else ""}">{v}</span></div>')
        self.js.append(f'tl.fromTo("#{tid}", {{opacity:0, scale:0.6, y:30}}, {{opacity:1, scale:1, y:0, duration:0.5, ease:"back.out(1.8)"}}, {self.L(t_in)});')
        self.js.append(f'tl.to("#{tid}", {{opacity:0, scale:0.9, duration:0.2, ease:"power2.in"}}, {self.L(t_out)});')
        sfx(t_in, "pop.wav", 0.4)
        return tid

    def chip(self, text, x, y, t_in, t_out, bg, fg, dot=None, z=26, snd="pop.wav"):
        cid = self.uid("chip")
        d = f'<span class="dot" style="background:{dot}"></span>' if dot else ""
        self.html.append(f'<div class="chip" id="{cid}" style="left:{x}px; top:{y}px; background:{bg}; color:{fg}; z-index:{z};">{d}{text}</div>')
        self.js.append(f'tl.fromTo("#{cid}", {{opacity:0, scale:0.5}}, {{opacity:1, scale:1, duration:0.45, ease:"back.out(2)"}}, {self.L(t_in)});')
        self.js.append(f'tl.to("#{cid}", {{opacity:0, scale:0.8, duration:0.2}}, {self.L(t_out)});')
        if snd:
            sfx(t_in, snd, 0.4)
        return cid

    def success(self, x, y, t, t_out):
        """glass check that ticks in, with a confetti burst (LangEase 'Done')"""
        cid = self.uid("chk")
        self.html.append(f'<div class="check" id="{cid}" style="left:{x-90}px; top:{y-90}px; z-index:40;"><svg viewBox="0 0 180 180"><path d="M52 94 L80 120 L130 64" fill="none" stroke="{GREEN}" stroke-width="14" stroke-linecap="butt" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>')
        self.js.append(f'tl.fromTo("#{cid}", {{opacity:0, scale:0.3}}, {{opacity:1, scale:1, duration:0.55, ease:"back.out(1.7)"}}, {self.L(t)});')
        self.js.append(f'tl.to("#{cid} path", {{strokeDashoffset:0, duration:0.35, ease:"power2.out"}}, {self.L(t+0.25)});')
        self.js.append(f'tl.to("#{cid}", {{opacity:0, scale:0.8, duration:0.25}}, {self.L(t_out)});')
        cols = [AMBER, LOGO, GREEN, "#4f8cff", AMBER2, "#c48cff"]
        import math
        for k in range(18):
            fid = f"{cid}c{k}"
            ang = k * (360 / 18) + (k % 3) * 7
            dist = 210 + (k * 37) % 130
            dx, dy = math.cos(math.radians(ang)) * dist, math.sin(math.radians(ang)) * dist
            self.html.append(f'<div class="conf" id="{fid}" style="left:{x-8}px; top:{y-13}px; background:{cols[k%6]}; z-index:39;"></div>')
            self.js.append(f'tl.set("#{fid}", {{opacity:0}}, 0);')
            self.js.append(f'tl.fromTo("#{fid}", {{opacity:1, x:0, y:0, rotation:0, scale:1}}, {{x:{r(dx)}, y:{r(dy+80)}, rotation:{200 + k*40}, opacity:0, scale:0.6, duration:1.1, ease:"power3.out", immediateRender:false}}, {self.L(t+0.3)});')
        sfx(t + 0.25, "chime-success.wav", 0.45)
        sfx(t + 0.3, "sparkle.wav", 0.35)

    def counter(self, cid, t, dur, to, prefix="₹", ticks=12):
        self.js.append(f'(function(){{ const o={{v:0}}; const el=document.getElementById("{cid}"); tl.to(o, {{v:{to}, duration:{dur}, ease:"power2.out", onUpdate:function(){{ el.textContent="{prefix}"+fmtIN(Math.round(o.v)); }}}}, {self.L(t)}); }})();')
        for k in range(ticks):
            sfx(t + dur * (1 - (1 - k / ticks) ** 0.5), "count.wav", 0.35)

    # ---------------------------------------------------------------- assemble
    def write(self):
        html = f'''<template>
  <style>{COMMON_CSS}{"".join(self.css)}
  </style>
  <div id="root" data-composition-id="{self.id}" data-width="1920" data-height="1080">
    {chr(10).join("    " + h for h in self.html)}
  </div>
  <script>
    function fmtIN(n){{ const s=String(n); if(s.length<=3) return s; const last=s.slice(-3); let rest=s.slice(0,-3); const parts=[]; while(rest.length>2){{ parts.unshift(rest.slice(-2)); rest=rest.slice(0,-2); }} if(rest) parts.unshift(rest); return parts.join(",")+","+last; }}
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join("    " + j for j in self.js)}
    window.__timelines["{self.id}"] = tl;
  </script>
</template>
'''
        open(os.path.join(COMP, f"{self.id}.html"), "w", encoding="utf-8").write(html)


REC = "assets/recordings/demo.mp4"

# ====================================================================== ICONS for the hook
ICONS = {
    "truck": '<path d="M6 18h22v18H6z M28 24h9l6 7v5H28z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><circle cx="14" cy="38" r="4.5" fill="#fff" stroke="currentColor" stroke-width="3.5"/><circle cx="36" cy="38" r="4.5" fill="#fff" stroke="currentColor" stroke-width="3.5"/>',
    "driver": '<circle cx="24" cy="16" r="8" fill="none" stroke="currentColor" stroke-width="3.5"/><path d="M8 42c2-9 8-13 16-13s14 4 16 13" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/>',
    "fuel": '<path d="M10 42V10h18v32z M28 20h5l4 5v12a3 3 0 0 1-6 0v-7h-3" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><path d="M15 16h8v7h-8z" fill="currentColor"/>',
    "bill": '<path d="M11 6h26v36l-5-3-4 3-4-3-4 3-4-3-5 3z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><path d="M17 16h14M17 23h14M17 30h8" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/>',
    "phone": '<path d="M14 6l7 1 3 9-5 3c2 5 5 8 10 10l3-5 9 3 1 7c-1 3-4 5-7 5C21 39 9 27 9 13c0-3 2-6 5-7z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/>',
    "chat": '<path d="M7 10h34v22H22l-9 8v-8H7z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><circle cx="17" cy="21" r="2.4" fill="currentColor"/><circle cx="24" cy="21" r="2.4" fill="currentColor"/><circle cx="31" cy="21" r="2.4" fill="currentColor"/>',
    "sheet": '<path d="M8 8h32v32H8z M8 18h32 M8 28h32 M20 8v32" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/>',
}
ICOL = {"truck": "#4f8cff", "driver": LOGO, "fuel": AMBER2, "bill": RED, "phone": GREEN, "chat": "#25a2e0", "sheet": "#1f8f4e"}


def bubble_html(bid, name, x, y, size, badge=None):
    b = f'<span class="badge" data-layout-ignore id="{bid}-b">{badge}</span>' if badge else ""
    return (f'<div class="bub" id="{bid}" style="left:{x-size/2}px; top:{y-size/2}px; width:{size}px; height:{size}px;">'
            f'<div class="bub-in" id="{bid}-i"><svg viewBox="0 0 48 48" style="color:{ICOL[name]}">{ICONS[name]}</svg>{b}</div></div>')


HOOK_CSS = f"""
    .bub {{ position:absolute; }}
    .bub-in {{ position:absolute; inset:0; border-radius:50%; background:rgba(255,255,255,0.96); box-shadow:0 24px 60px rgba(0,0,0,0.45), inset 0 0 0 2px rgba(255,255,255,0.8); }}
    .bub-in svg {{ position:absolute; left:22%; top:22%; width:56%; height:56%; }}
    .badge {{ position:absolute; right:-6px; top:-6px; min-width:40px; height:40px; padding:0 10px; border-radius:20px; background:{RED}; color:#fff;
             font-weight:800; font-size:24px; display:flex; align-items:center; justify-content:center; box-shadow:0 6px 16px rgba(224,71,63,0.5); }}
    .slot {{ position:absolute; left:0; right:0; top:470px; height:150px; text-align:center; }}
    .slot .sw {{ position:absolute; left:0; right:0; top:0; font-size:132px; font-weight:800; letter-spacing:-0.04em; color:#fff; opacity:0; white-space:nowrap; }}
"""


def build_hook():
    s = Scene("hook", 0.0, 8.84, "dark")
    s.css.append(HOOK_CSS)
    s.bg()
    # depth layer: small blurred bubbles already on screen at frame 0
    far = [("truck", 260, 200, 70), ("bill", 1700, 180, 64), ("chat", 180, 900, 60), ("fuel", 1740, 930, 72), ("sheet", 980, 110, 54), ("driver", 1000, 1000, 58)]
    for k, (nm, x, y, sz) in enumerate(far):
        bid = f"hook-far{k}"
        s.html.append(bubble_html(bid, nm, x, y, sz).replace('class="bub"', 'class="bub" style="filter:blur(3px); opacity:0.45;"', 1).replace(f'style="left', 'data-x="1" style="left', 1))
        s.js.append(f'tl.fromTo("#{bid}", {{x:0, y:0}}, {{x:{(k%3-1)*60}, y:{-40 if k%2 else 40}, duration:8.2, ease:"none"}}, 0);')
        s.js.append(f'tl.to("#{bid}", {{x:{960-x}, y:{540-y}, scale:0, opacity:0, duration:0.55, ease:"power3.in"}}, 8.2);')
    # typed eyebrow
    s.kinetic([("Your", False), ("fleet,", False), ("every", False), ("day:", False)], 380, 54, [0.15], 5.35, mode="type", color="rgba(255,255,255,0.75)", kid="hook-eb")
    s.kinetic([("Scattered", False), ("across", False)], 380, 54, [5.5], 8.2, mode="type", color="rgba(255,255,255,0.75)", kid="hook-eb2")
    # slot-machine word: rolls up on each spoken noun
    slot = [("Trucks", 2.12, False), ("Drivers", 3.02, False), ("Fuel slips", 3.80, False), ("Unpaid bills", 4.68, True),
            ("Phone calls", 5.96, False), ("Chats", 7.02, False), ("Spreadsheets", 7.64, True)]
    sp = []
    for i, (w, t, acc) in enumerate(slot):
        sp.append(f'<div class="sw{" acc" if acc else ""}" id="hook-s{i}">{w}</div>')
    s.html.append(f'<div class="slot">{"".join(sp)}</div>')
    for i, (w, t, acc) in enumerate(slot):
        s.js.append(f'tl.fromTo("#hook-s{i}", {{opacity:0, y:120, filter:"blur(16px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:0.32, ease:"expo.out"}}, {t});')
        nxt = slot[i+1][1] if i + 1 < len(slot) else 8.2
        if i == 3:
            nxt = 5.4
        s.js.append(f'tl.to("#hook-s{i}", {{opacity:0, y:-120, filter:"blur(16px)", duration:0.2, ease:"power3.in"}}, {r(nxt-0.12)});')
        if acc:
            s.js.append(f'tl.fromTo("#hook-s{i}", {{backgroundPosition:"100% 0%"}}, {{backgroundPosition:"0% 0%", duration:1.0, ease:"power2.out"}}, {t});')
    # foreground bubbles pop on their word and orbit
    fg = [("truck", 2.12, 420, 300, 150, None), ("driver", 3.02, 1500, 290, 140, None), ("fuel", 3.80, 360, 760, 140, None), ("bill", 4.68, 1550, 770, 150, None),
          ("phone", 5.96, 760, 170, 120, "3"), ("chat", 7.02, 1210, 880, 130, "14"), ("sheet", 7.64, 1180, 160, 120, "!")]
    for k, (nm, t, x, y, sz, badge) in enumerate(fg):
        bid = f"hook-b{k}"
        s.html.append(bubble_html(bid, nm, x, y, sz, badge))
        s.js.append(f'tl.fromTo("#{bid}-i", {{scale:0, rotation:-25}}, {{scale:1, rotation:0, duration:0.55, ease:"back.out(1.9)"}}, {t});')
        sfx(t, "pop.wav", 0.5)
        dx, dy = (40 if k % 2 else -40), (-30 if k % 3 else 30)
        s.js.append(f'tl.fromTo("#{bid}", {{x:0, y:0}}, {{x:{dx}, y:{dy}, duration:{r(8.2-t)}, ease:"sine.inOut"}}, {t});')
        if badge:
            s.js.append(f'tl.fromTo("#{bid}-b", {{scale:0}}, {{scale:1, duration:0.35, ease:"back.out(3)"}}, {r(t+0.35)});')
            sfx(t + 0.35, "pop-low.wav", 0.35)
    # chaos: earlier bubbles get notification shakes after "across"
    for k in range(4):
        bid = f"hook-b{k}"
        for j in range(3):
            tt = 5.7 + k * 0.45 + j * 0.9
            if tt < 8.0:
                s.js.append(f'tl.to("#{bid}-i", {{rotation:{8 if j%2 else -8}, duration:0.06, ease:"power1.inOut", yoyo:true, repeat:3}}, {r(tt)});')
    # pulled into one point
    for k, (nm, t, x, y, sz, badge) in enumerate(fg):
        s.js.append(f'tl.to("#hook-b{k}-i", {{x:{960-x}, y:{540-y}, scale:0.05, opacity:0, duration:0.55, ease:"power3.in"}}, {r(8.2 + (k%4)*0.03)});')
    s.html.append(f'<div id="hook-spark" style="position:absolute; left:930px; top:510px; width:60px; height:60px; border-radius:50%; background:radial-gradient(circle, #fff 0%, {AMBER} 40%, rgba(245,166,35,0) 70%); opacity:0;"></div>')
    s.js.append('tl.fromTo("#hook-spark", {opacity:0, scale:0.2}, {opacity:1, scale:2.4, duration:0.3, ease:"power2.out"}, 8.5);')
    sfx(7.45, "riser.wav", 0.55)
    s.write()
    return s


def build_reveal():
    s = Scene("reveal", 8.84, 11.4, "dark")
    s.css.append(HOOK_CSS + f"""
    #rv-line {{ position:absolute; left:370px; top:240px; width:1180px; height:600px; overflow:visible; }}
    #rv-lock {{ position:absolute; left:860px; top:420px; width:200px; height:200px; }}
    #rv-logo {{ position:absolute; left:0; top:0; width:200px; height:193px; }}
    #rv-word {{ position:absolute; left:236px; top:36px; font-size:112px; font-weight:800; letter-spacing:-0.035em; color:#fff; white-space:nowrap; }}
    #rv-word span {{ display:inline-block; }}
    .tun {{ position:absolute; left:960px; top:540px; border-radius:14px; overflow:hidden; box-shadow:0 30px 80px rgba(0,0,0,0.5); opacity:0; }}
    .tun img {{ position:absolute; }}
    """)
    s.bg()
    s.html.append(f'<svg id="rv-line" viewBox="0 0 1180 600"><path id="rv-path" d="{PULSE_D}" fill="none" stroke="{AMBER}" stroke-width="14" stroke-linecap="butt" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="filter:drop-shadow(0 0 18px {AMBER});"/><circle id="rv-dot" cx="1060" cy="300" r="24" fill="{AMBER}" opacity="0"/></svg>')
    s.js.append('tl.to("#rv-path", {strokeDashoffset:0, duration:0.5, ease:"power2.inOut"}, 0);')
    s.js.append('tl.to("#rv-dot", {opacity:1, duration:0.1}, 0.45);')
    s.js.append('tl.to("#rv-line", {scale:0.11, x:0, y:-15, opacity:0, duration:0.4, ease:"power3.in"}, 0.6);')
    sfx(8.84, "whoosh-long.wav", 0.4)
    letters = "Veyora"
    s.html.append(f'<div id="rv-lock" data-layout-allow-overflow><img id="rv-logo" src="assets/images/veyora-logo.png" alt="Veyora"/>'
                  f'<div id="rv-word">{"".join(f"<span id=rv-l{i}>{c}</span>" for i, c in enumerate(letters))}</div></div>')
    s.js.append('tl.fromTo("#rv-logo", {scale:0, opacity:0}, {scale:1, opacity:1, duration:0.5, ease:"back.out(1.6)"}, 0.85);')
    sfx(9.1, "sub-hit.wav", 0.75)
    s.js.append('tl.fromTo("#rv-lock", {x:0}, {x:-200, duration:0.6, ease:"expo.out"}, 1.0);')
    for i in range(len(letters)):
        s.js.append(f'tl.fromTo("#rv-l{i}", {{opacity:0, y:30, filter:"blur(8px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:0.3, ease:"expo.out"}}, {r(1.05 + i*0.06)});')
    # LangEase-style tunnel: real screens fly past the camera ("all of it")
    tun = [("fleet", (248, 234, 1888, 294), -1, -1), ("drivers", (248, 680, 1888, 754), 1, -1), ("billing", (524, 398, 1888, 438), -1, 1),
           ("dash2", (1304, 370, 1756, 716), 1, 1), ("trips", (1368, 210, 1680, 524), -1, 0), ("rbac", (622, 114, 1888, 516), 1, 0),
           ("vehicle", (592, 732, 1544, 844), 0, -1), ("dash", (846, 742, 1290, 960), 0, 1)]
    for k, (st, (x0, y0, x1, y1), sx, sy) in enumerate(tun):
        tid = f"rv-t{k}"
        sc = 0.55
        w, h = (x1 - x0) * sc, (y1 - y0) * sc
        s.html.append(f'<div class="tun" id="{tid}" style="width:{r(w)}px; height:{r(h)}px; margin-left:{r(-w/2)}px; margin-top:{r(-h/2)}px;">'
                      f'<img src="assets/stills/{st}.png" alt="" style="width:{r(1920*sc)}px; height:{r(1080*sc)}px; left:{r(-x0*sc)}px; top:{r(-y0*sc)}px;"/></div>')
        t0 = 0.85 + k * 0.13
        ex, ey = sx * 1150 + (k % 2) * 80 * sx, sy * 700 + (60 if sy == 0 and k % 2 else 0)
        if sx == 0:
            ex = (k % 3 - 1) * 300
        if sy == 0:
            ey = (k % 2 * 2 - 1) * 160
        s.js.append(f'tl.fromTo("#{tid}", {{opacity:0, scale:0.15, x:0, y:0, rotation:{(k%3-1)*8}}}, {{opacity:1, scale:0.5, x:{r(ex*0.25)}, y:{r(ey*0.25)}, duration:0.45, ease:"power2.in"}}, {r(t0)});')
        s.js.append(f'tl.to("#{tid}", {{scale:2.6, x:{r(ex)}, y:{r(ey)}, opacity:0.0, duration:0.55, ease:"power2.in"}}, {r(t0+0.45)});')
        if k % 2 == 0:
            sfx(8.84 + t0 + 0.3, "swish.wav", 0.3)
    s.kinetic([("All", False), ("of", False), ("it.", False), ("One", False), ("place.", True)], 700, 50, [9.68, 9.82, 9.95, 10.62, 10.75], 11.0, mode="blur", color="rgba(255,255,255,0.85)", kid="rv-tag")
    # dive into the mark: its plum fill becomes the next frame
    s.js.append('tl.to("#rv-word", {opacity:0, filter:"blur(10px)", duration:0.2}, 2.05);')
    s.js.append('tl.to("#rv-lock", {x:0, duration:0.3, ease:"power3.in"}, 2.05);')
    s.js.append('tl.to("#rv-logo", {scale:16, duration:0.5, ease:"power3.in"}, 2.05);')
    sfx(10.85, "whoosh-long.wav", 0.45)
    s.write()
    return s


def build_login():
    s = Scene("login", 11.4, 15.6)
    s.css.append(f" #login-iris {{ position:absolute; inset:0; background:{LOGO}; z-index:60; }}")
    s.bg()
    W = "login-win"
    s.window(W, [("login-v", 11.4, 15.6, 6.5, 2.2, REC)])
    s.html.append('<div id="login-iris"></div>')
    s.js.append('tl.fromTo("#login-iris", {clipPath:"circle(150% at 50% 50%)"}, {clipPath:"circle(0% at 50% 50%)", duration:0.55, ease:"power3.inOut"}, 0.0);')
    s.win_set(W, 11.4, scale=0.5, rotationY=30, rotationX=14, y=160, opacity=0)
    s.kinetic([("One", False), ("secure", False), ("login", True)], 540, 120, [11.8, 11.98, 12.3], 12.75, mode="slide")
    s.win_to(W, 12.7, 1.0, "expo.out", scale=1, rotationY=0, rotationX=0, y=0, opacity=1)
    sfx(12.65, "whoosh-fast.wav", 0.4)
    s.label("01", "Secure login", 13.1, 15.3)
    s.cam(W, 13.5, 1440, 540, 1.45, 0.6)
    s.cam(W, 14.55, 960, 540, 1, 0.45)
    s.cursor([(14.4, 1560, 1150), (15.0, WX + 1440 * S0, WY + 750 * S0)], [15.08])
    s.whip_out(W, 15.32)
    sfx(15.3, "whoosh-fast.wav", 0.4)
    s.write()


def build_dash():
    s = Scene("dash", 15.6, 26.3)
    s.bg()
    W = "dash-win"
    s.window(W, [("dash-v", 15.6, 26.3, 15.95, 1.2, REC)])
    s.whip_in(W, 15.6)
    s.label("02", "Dashboard", 15.85, 26.05)
    s.dim(W, 16.35, 0.8, 0.3)
    s.kinetic([("What", False), ("matters", False), ("today", True)], 560, 120, [16.5, 16.76, 17.08], 17.9)
    s.dim(W, 17.9, 0.0, 0.3)
    s.dim(W, 18.1, 0.72, 0.4)
    s.lift("dash", (380, 290, 712, 462), 18.14, 21.55, 470, 560, 1.75, "plum", exit="fly", rot=14)
    s.lift("dash", (1076, 290, 1408, 462), 19.26, 21.6, 960, 610, 1.75, "green", exit="fly")
    s.lift("dash", (380, 120, 1756, 270), 20.42, 21.65, 1100, 330, 1.05, "amber", exit="fly", rot=-6)
    s.dim(W, 21.7, 0.0, 0.4)
    s.outline((1530, 190, 1730, 282), 22.85, 23.5, AMBER, "Receipts flagged")
    s.dim(W, 23.5, 0.72, 0.4)
    lid = s.lift("dash2", (1304, 370, 1756, 716), 23.56, 25.75, 960, 570, 1.9, "amber")
    s.chip("Live ETA · 42 min", 1330, 330, 24.2, 25.7, "#fff", INK, dot=GREEN)
    s.dim(W, 25.75, 0.0, 0.3)
    s.nav_click(W, "fleet", 26.02)
    s.whip_out(W, 26.08)
    s.write()


def build_fleet():
    s = Scene("fleet", 26.3, 34.6)
    s.bg()
    W = "fleet-win"
    s.window(W, [("fleet-v", 26.3, 34.6, 30.1, 0.95, REC)])
    s.win_set(W, 26.3, x=2300, rotationY=-30, scale=0.55, opacity=1)
    s.win_to(W, 26.3, 0.55, "expo.out", x=0, rotationY=-18, scale=0.55)
    sfx(26.25, "whoosh-fast.wav", 0.4)
    s.dim(W, 26.3, 0.45, 0.01)
    s.label("03", "Fleet", 26.55, 34.35)
    s.kinetic([("Every", False), ("vehicle.", False), ("One", False), ("registry.", True)], 540, 112, [27.54, 27.8, 28.76, 29.0], 29.45)
    s.win_to(W, 29.4, 0.9, "expo.out", rotationY=0, scale=1)
    s.dim(W, 29.4, 0.0, 0.5)
    s.dim(W, 30.05, 0.7, 0.35)
    s.lift("fleet", (248, 234, 1888, 294), 30.0, 34.0, 960, 380, 1.12, "plum")
    tags = [("Number plate", "GJ-01-NP-6789", 30.38, 220, True), ("Type", "Van", 31.0, 640, False), ("Size", "Medium · 14 ft", 31.68, 860, False),
            ("Trips completed", "5", 32.4, 1200, False), ("Total distance", "19,700 km", 33.84, 1480, True)]
    for (k, v, t, x, mono) in tags:
        s.tag(k, v, x, 520 + (40 if k in ("Type", "Trips completed") else 0), t, 34.05, mono=mono)
    s.dim(W, 34.05, 0.0, 0.3)
    s.cursor([(33.95, 1500, 1200), (34.35, 560, WY + 264 * S0)], [34.4])
    s.win_to(W, 34.42, 0.18, "power3.in", scale=1.8, opacity=0)
    sfx(34.4, "whoosh-out.wav", 0.4)
    s.write()


def build_vehicle():
    s = Scene("vehicle", 34.6, 45.9)
    s.bg()
    W = "veh-win"
    s.window(W, [("veh-v", 34.6, 45.9, 38.0, 1.07, REC)])
    s.win_set(W, 34.6, scale=0.82, opacity=0)
    s.win_to(W, 34.6, 0.5, "expo.out", scale=1, opacity=1)
    s.label("04", "Vehicle profile", 34.85, 45.65)
    s.win_to(W, 35.2, 1.6, "sine.inOut", rotationY=-8, rotationX=4, scale=0.94)
    s.win_to(W, 36.85, 0.55, "power2.inOut", rotationY=0, rotationX=0, scale=1)
    s.dim(W, 37.45, 0.72, 0.35)
    lid = s.lift("vehicle", (592, 476, 1544, 540), 37.46, 43.35, 960, 330, 1.45, "amber")
    docs = [("Insurance", 38.48), ("Permit", 39.44), ("RC", 40.12), ("Fitness", 40.80), ("Pollution", 41.44)]
    xs = [250, 600, 900, 1130, 1440]
    for i, (d, t) in enumerate(docs):
        s.chip(f'✕ {d} <span style="font-weight:700; opacity:0.85; font-size:28px;">MISSING</span>', xs[i], 540 + (0 if i % 2 == 0 else 90), t, 43.3, "#fff", RED, snd="flag.wav" if i == 0 else "pop.wav")
    s.pulse_glow(lid, 42.32, "amber")
    s.dim(W, 43.4, 0.0, 0.3)
    st = cam_state(1070, 930, 1.35)
    s.cam(W, 43.6, 1070, 930, 1.35, 0.6)
    for k, yy in enumerate((945, 988, 1031)):
        s.outline((612, yy - 20, 1528, yy + 20), 44.25 + k * 0.22, 45.2, GREEN, "Completed trips" if k == 0 else None, camst=st)
    s.cam(W, 45.2, 960, 540, 1, 0.4)
    s.nav_click(W, "drivers", 45.62)
    s.whip_out(W, 45.66)
    s.write()


def build_drivers():
    s = Scene("drivers", 45.9, 63.2)
    s.css.append(f"""
    #drv-phone {{ position:absolute; left:1350px; top:120px; width:400px; height:840px; border-radius:58px; background:#111; padding:14px;
                 box-shadow:0 50px 120px rgba(67,43,56,0.45), inset 0 0 0 2px #333; opacity:0; z-index:30; }}
    #drv-screen {{ position:absolute; left:14px; top:14px; width:372px; height:812px; border-radius:46px; overflow:hidden; background:#fff; }}
    #drv-screen video {{ position:absolute; left:0; top:0; width:372px; height:812px; object-fit:cover; }}
    """)
    s.bg()
    W = "drv-win"
    s.window(W, [("drv-v1", 45.9, 57.7, 50.2, 0.83, REC), ("drv-v2", 57.7, 63.2, 62.4, 1.44, REC)])
    s.whip_in(W, 45.9)
    s.label("05", "Drivers", 46.1, 62.95)
    s.outline((492, 196, 664, 1050), 47.78, 51.7, AMBER, "Licence no.")
    s.outline((676, 196, 830, 1050), 48.74, 51.7, "#2f5fd0", "Expiry date")
    s.outline((1150, 196, 1290, 1050), 50.0, 51.7, GREEN, "Punctuality score")
    s.dim(W, 52.3, 0.72, 0.35)
    lid = s.lift("drivers", (248, 680, 1888, 754), 52.36, 54.3, 960, 430, 1.08, "red")
    s.chip('Licence expired · 10/18/26', 700, 560, 52.6, 54.6, RED, "#fff", snd="flag.wav")
    s.pulse_glow(lid, 53.54, "red")
    s.dim(W, 54.3, 0.0, 0.3)
    # own mobile app: window slides aside, the real driver app arrives in a phone
    s.win_to(W, 54.75, 0.7, "expo.out", x=-330, scale=0.78, rotationY=10)
    s.html.append('<div id="drv-phone"><div id="drv-screen"><video id="drv-app" class="clip" src="assets/recordings/driver-app.mp4" muted playsinline '
                  f'data-start="{s.L(54.85)}" data-duration="{r(57.75-54.85)}" data-media-start="0" data-playback-rate="1.6" data-track-index="2"></video></div></div>')
    s.js.append(f'tl.fromTo("#drv-phone", {{opacity:0, x:500, rotationY:-30, rotation:6}}, {{opacity:1, x:0, rotationY:0, rotation:0, duration:0.8, ease:"expo.out"}}, {s.L(54.85)});')
    sfx(54.8, "whoosh-fast.wav", 0.4)
    s.chip("App access · ACTIVE", 920, 860, 55.9, 57.55, "#e6f6ee", GREEN, dot=GREEN)
    s.js.append(f'tl.to("#drv-phone", {{opacity:0, x:520, duration:0.35, ease:"power3.in"}}, {s.L(57.4)});')
    s.win_to(W, 57.45, 0.5, "expo.out", x=0, scale=1, rotationY=0)
    sfx(57.45, "whoosh-out.wav", 0.3)
    s.dim(W, 59.7, 0.72, 0.3)
    s.lift("driver", (592, 240, 1544, 306), 59.78, 60.5, 900, 420, 1.3, "green")
    s.success(1560, 420, 59.95, 60.45)
    s.dim(W, 60.5, 0.0, 0.3)
    s.cursor([(60.45, 1500, 1200), (60.85, WX + 840 * S0, WY + 998 * S0)], [60.92])
    s.outline((612, 896, 1528, 942), 61.8, 62.7, AMBER, "Past trips")
    s.nav_click(W, "trips", 62.93, enter_from=(1200, 1200))
    s.whip_out(W, 62.97)
    s.write()


def build_trips():
    s = Scene("trips", 63.2, 75.1)
    s.css.append(f"""
    #trp-route {{ position:absolute; left:170px; top:420px; width:700px; height:420px; z-index:30; overflow:visible; }}
    .pin {{ position:absolute; display:flex; align-items:center; gap:16px; opacity:0; white-space:nowrap; }}
    .pin .pd {{ width:34px; height:34px; border-radius:50%; border:8px solid #fff; box-shadow:0 8px 20px rgba(0,0,0,0.25); }}
    .pin .pt {{ background:#fff; border-radius:16px; padding:12px 20px; box-shadow:0 16px 40px rgba(67,43,56,0.2); }}
    .pin .pk {{ font-size:26px; font-weight:600; color:{MUTED}; display:block; }}
    .pin .pv {{ font-size:36px; font-weight:800; color:{INK}; display:block; }}
    #trp-live {{ position:absolute; left:452px; top:336px; width:28px; height:28px; border-radius:50%; background:{GREEN}; opacity:0; z-index:31; }}
    #trp-ring {{ position:absolute; left:440px; top:324px; width:52px; height:52px; border-radius:50%; border:4px solid {GREEN}; opacity:0; z-index:31; }}
    #trp-rev {{ position:absolute; left:1180px; top:820px; width:540px; z-index:30; opacity:0; }}
    """)
    s.bg()
    W = "trp-win"
    s.window(W, [("trp-v1", 63.2, 69.9, 70.4, 1.48, REC), ("trp-v2", 69.9, 75.1, 80.4, 1.44, REC)])
    s.whip_in(W, 63.2)
    s.label("06", "Trips · live map", 63.4, 69.7)
    s.dim(W, 64.4, 0.7, 0.35)
    s.lift("trips", (266, 256, 606, 350), 64.48, 66.6, 640, 400, 2.0, "green", seamless=False)
    s.html.append('<div id="trp-ring"></div><div id="trp-live"></div>')
    s.js.append(f'tl.to("#trp-live", {{opacity:1, duration:0.2}}, {s.L(65.0)});')
    s.js.append('tl.set("#trp-ring", {opacity:0, scale:0.6}, 0);')
    for k in range(3):
        s.js.append(f'tl.fromTo("#trp-ring", {{opacity:0.9, scale:0.6}}, {{opacity:0, scale:1.9, duration:0.5, ease:"power2.out", immediateRender:false}}, {s.L(65.1 + k*0.55)});')
    s.js.append(f'tl.to("#trp-live", {{opacity:0, duration:0.15}}, {s.L(66.55)});')
    s.chip("Live · in transit", 470, 250, 65.34, 66.55, "#fff", GREEN, dot=GREEN)
    lid2 = s.lift("trips", (1368, 210, 1680, 524), 67.2, 69.55, 1360, 520, 1.6, "plum", seamless=False)
    s.html.append(f'''<svg id="trp-route" viewBox="0 0 700 420"><path id="trp-path" d="M60 60 C 300 40, 220 360, 640 360" fill="none" stroke="{AMBER}" stroke-width="8" stroke-dasharray="18 14" stroke-linecap="round"/>
      <rect id="trp-mask" x="0" y="0" width="700" height="420" fill="none"/></svg>
      <div class="pin" id="trp-p1" style="left:205px; top:455px;"><span class="pd" style="background:{GREEN}"></span><span class="pt"><span class="pk">Pickup</span><span class="pv">Gurugram, Haryana</span></span></div>
      <div class="pin" id="trp-p2" style="left:785px; top:755px;"><span class="pd" style="background:{RED}"></span><span class="pt"><span class="pk">Destination</span><span class="pv">Jaisalmer, Rajasthan</span></span></div>''')
    s.js.append(f'tl.fromTo("#trp-route", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:0.8, ease:"power2.inOut"}}, {s.L(68.5)});')
    s.js.append(f'tl.fromTo("#trp-p1", {{opacity:0, scale:0.5}}, {{opacity:1, scale:1, duration:0.45, ease:"back.out(2)"}}, {s.L(68.44)});')
    s.js.append(f'tl.fromTo("#trp-p2", {{opacity:0, scale:0.5}}, {{opacity:1, scale:1, duration:0.45, ease:"back.out(2)"}}, {s.L(69.1)});')
    sfx(68.44, "pop.wav", 0.4); sfx(69.1, "pop.wav", 0.4)
    s.js.append(f'tl.to(["#trp-route", "#trp-p1", "#trp-p2"], {{opacity:0, duration:0.22}}, {s.L(69.55)});')
    s.dim(W, 69.55, 0.0, 0.25)
    # vertical whip into trip history
    s.win_to(W, 69.65, 0.25, "power3.in", y=-1300)
    s.win_set(W, 69.9, y=1300)
    s.win_to(W, 69.9, 0.45, "expo.out", y=0)
    sfx(69.65, "whoosh-fast.wav", 0.4)
    s.label("07", "Trip history", 70.05, 74.85)
    s.outline((1630, 196, 1760, 1030), 72.58, 74.6, AMBER, "Fare")
    s.outline((1780, 196, 1890, 1030), 73.32, 74.6, GREEN, "Billing status", label_pos="above")
    s.html.append(f'<div class="tag" id="trp-rev" style="opacity:0;"><span class="k">Total revenue · 24 completed trips</span><span class="v" id="trp-revn">₹0</span></div>')
    s.js.append(f'tl.fromTo("#trp-rev", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.5, ease:"expo.out"}}, {s.L(72.75)});')
    s.counter("trp-revn", 72.9, 1.0, 2001563)
    s.js.append(f'tl.to("#trp-rev", {{opacity:0, duration:0.2}}, {s.L(74.6)});')
    s.nav_click(W, "billing", 74.83, enter_from=(1700, 1200))
    s.whip_out(W, 74.88)
    s.write()


def build_billing():
    s = Scene("billing", 75.1, 83.4)
    s.css.append(f"""
    #bil-card {{ position:absolute; left:540px; top:250px; width:840px; padding:44px 52px; background:#fff; border-radius:28px; z-index:30; opacity:0;
                box-shadow:0 40px 120px rgba(67,43,56,0.30), 0 0 0 1px rgba(67,43,56,0.06); }}
    #bil-card .h {{ font-size:34px; font-weight:700; color:{INK}; }}
    #bil-n {{ font-size:110px; font-weight:800; letter-spacing:-0.04em; color:{INK}; margin:6px 0 22px; }}
    .bar {{ height:22px; border-radius:11px; background:#eee7ee; position:relative; overflow:hidden; }}
    .seg {{ position:absolute; top:0; bottom:0; }}
    .row {{ display:flex; justify-content:space-between; font-size:32px; font-weight:600; color:{MUTED}; margin-top:18px; opacity:0; }}
    .row b {{ color:{INK}; font-family:'JetBrains Mono',monospace; }}
    .sq {{ display:inline-block; width:20px; height:20px; border-radius:5px; margin-right:14px; vertical-align:-2px; }}
    """)
    s.bg()
    W = "bil-win"
    s.window(W, [("bil-v", 75.1, 83.4, 88.0, 0.9, REC)])
    s.whip_in(W, 75.1)
    s.label("08", "Billing", 75.3, 83.0)
    s.outline((524, 280, 1888, 568), 76.2, 77.3, AMBER, "Invoices")
    s.dim(W, 77.45, 0.72, 0.3)
    s.lift("billing", (524, 480, 1888, 520), 77.54, 80.05, 960, 330, 1.12, "green", exit="fly")
    s.lift("billing", (524, 522, 1888, 562), 78.32, 80.1, 960, 470, 1.12, "amber", exit="fly")
    s.lift("billing", (524, 398, 1888, 438), 79.02, 80.15, 960, 610, 1.12, "red", exit="fly")
    s.html.append(f'''<div id="bil-card"><div class="h">Payments to collect</div><div id="bil-n">₹0</div>
      <div class="bar"><div class="seg" id="bil-s1" style="left:0; width:0%; background:{AMBER};"></div><div class="seg" id="bil-s2" style="left:80%; width:0%; background:{RED};"></div></div>
      <div class="row" id="bil-r0"><span><span class="sq" style="background:{GREEN}"></span>0–30 days</span><b>₹0</b></div>
      <div class="row" id="bil-r1"><span><span class="sq" style="background:{AMBER}"></span>31–60 days</span><b>₹45,13,035</b></div>
      <div class="row" id="bil-r2"><span><span class="sq" style="background:{RED}"></span>60+ days</span><b>₹11,27,955</b></div></div>''')
    s.js.append(f'tl.fromTo("#bil-card", {{opacity:0, y:60, scale:0.92}}, {{opacity:1, y:0, scale:1, duration:0.6, ease:"expo.out"}}, {s.L(80.26)});')
    sfx(80.26, "swish-up.wav", 0.4)
    s.counter("bil-n", 80.4, 1.3, 5640990, ticks=14)
    s.js.append(f'tl.to("#bil-s1", {{width:"80%", duration:0.7, ease:"power2.out"}}, {s.L(81.5)});')
    s.js.append(f'tl.to("#bil-s2", {{width:"20%", duration:0.4, ease:"power2.out"}}, {s.L(82.1)});')
    for k, t in enumerate((82.0, 82.3, 82.6)):
        s.js.append(f'tl.fromTo("#bil-r{k}", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:0.35, ease:"expo.out"}}, {s.L(t)});')
        sfx(t, "click-soft.wav", 0.35)
    # sparkle grows out of the card and fills the frame (shape-morph transition)
    s.html.append(f'<div class="star" id="bil-star" style="z-index:70;">{STAR}</div>')
    s.js.append(f'tl.fromTo("#bil-star", {{opacity:1, scale:0, rotation:-40}}, {{scale:22, rotation:30, duration:0.42, ease:"power3.in", immediateRender:false}}, {s.L(82.98)});')
    sfx(82.9, "sparkle.wav", 0.4)
    sfx(82.95, "whoosh-long.wav", 0.35)
    s.write()


def build_carousel():
    s = Scene("carousel", 83.4, 95.2)
    s.bg()
    wins = [("car-w1", "maint", 83.4, 87.24, 95.6, 1.6), ("car-w2", "fuel", 87.24, 91.54, 102.4, 1.4), ("car-w3", "rbac", 91.54, 95.2, 110.2, 1.2)]
    for (wid, still, a, b, ms, rate) in wins:
        s.window(wid, [(wid + "-v", a, b, ms, rate, REC)], posters=[still])
    pos = {-1: dict(x=-1720, rotationY=38, scale=0.8), 0: dict(x=0, rotationY=0, scale=1), 1: dict(x=1720, rotationY=-38, scale=0.8), 2: dict(x=3400, rotationY=-50, scale=0.7)}

    def place(wid, p, t, dur=None):
        d = pos[p]
        if dur is None:
            s.win_set(wid, t, **d)
        else:
            s.win_to(wid, t, dur, "power3.inOut", **d)
        s.dim(wid, t, 0.55 if p else 0.0, dur or 0.01)
    place("car-w1", 0, 83.4); place("car-w2", 1, 83.4); place("car-w3", 2, 83.4)
    s.html.append(f'<div class="star" id="car-star" style="z-index:70;">{STAR}</div>')
    s.js.append('tl.fromTo("#car-star", {opacity:1, scale:22, rotation:30}, {scale:0, rotation:120, duration:0.5, ease:"power3.out"}, 0);')
    s.js.append('tl.fromTo("#car-w1", {z:-600}, {z:0, duration:0.6, ease:"expo.out"}, 0);')
    s.label("09", "Maintenance", 83.6, 87.05)
    s.outline((1290, 312, 1390, 512), 84.6, 86.9, AMBER, "Cost per repair")
    s.outline((1080, 522, 1392, 558), 85.6, 86.9, PLUM, "₹1,350 total", label_pos="below")
    for t in (87.1, 91.4):
        sfx(t - 0.05, "whoosh-long.wav", 0.4)
    place("car-w1", -1, 87.1, 0.6); place("car-w2", 0, 87.1, 0.6); place("car-w3", 1, 87.1, 0.6)
    s.label("10", "Fuel & expenses", 87.45, 91.35)
    s.dim("car-w2", 89.2, 0.72, 0.3)
    s.lift("fuel", (248, 262, 1888, 302), 89.26, 91.2, 960, 400, 1.1, "green", exit="fly")
    s.chip("Anti-fraud check · passed", 560, 520, 89.75, 91.2, "#fff", GREEN, dot=GREEN)
    s.success(1340, 610, 90.7, 91.2)
    s.dim("car-w2", 91.2, 0.0, 0.2)
    place("car-w2", -1, 91.4, 0.6); place("car-w3", 0, 91.4, 0.6); place("car-w1", -1, 91.4, 0.01)
    s.js.append(f'tl.to("#car-w1", {{opacity:0, duration:0.3}}, {s.L(91.4)});')
    s.label("11", "Access control", 91.75, 94.5)
    s.dim("car-w3", 92.55, 0.72, 0.3)
    s.lift("rbac", (622, 114, 1888, 516), 92.64, 94.4, 960, 520, 1.25, "plum", exit="fly")
    s.chip("Driver · Trips: view only", 1180, 830, 92.9, 94.45, "#fff", "#4f6bff", dot="#4f6bff")
    s.dim("car-w3", 94.4, 0.0, 0.2)
    # pull back and flood to the dark end world
    for wid in ("car-w2", "car-w3"):
        s.win_to(wid, 94.5, 0.6, "power3.in", scale=0.4, opacity=0, z=-800)
    s.html.append(f'<div id="car-flood" style="position:absolute; inset:0; background:{PLUM_D}; opacity:0; z-index:80;"></div>')
    s.js.append(f'tl.to("#car-flood", {{opacity:1, duration:0.45, ease:"power2.inOut"}}, {s.L(94.7)});')
    sfx(94.5, "riser-short.wav", 0.45)
    s.write()


def build_end():
    s = Scene("endcard", 95.2, TOTAL, "dark")
    s.css.append(f"""
    #ec-line {{ position:absolute; left:370px; top:200px; width:1180px; height:600px; overflow:visible; }}
    #ec-lock {{ position:absolute; left:860px; top:330px; width:200px; height:200px; }}
    #ec-logo {{ position:absolute; left:0; top:0; width:200px; height:193px; }}
    #ec-word {{ position:absolute; left:236px; top:36px; font-size:112px; font-weight:800; letter-spacing:-0.035em; color:#fff; white-space:nowrap; }}
    #ec-word span {{ display:inline-block; }}
    #ec-cta {{ position:absolute; left:0; right:0; top:780px; text-align:center; }}
    #ec-btn {{ display:inline-flex; align-items:center; gap:16px; padding:24px 44px; border-radius:999px; background:linear-gradient(100deg, {AMBER}, {AMBER2});
              font-family:'JetBrains Mono',monospace; font-weight:700; font-size:40px; color:{PLUM_D}; box-shadow:0 20px 60px rgba(245,166,35,0.45); opacity:0; }}
    """)
    s.bg()
    s.html.append(f'<svg id="ec-line" viewBox="0 0 1180 600"><path id="ec-path" d="{PULSE_D}" fill="none" stroke="{AMBER}" stroke-width="14" stroke-linecap="butt" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="filter:drop-shadow(0 0 18px {AMBER});"/></svg>')
    s.js.append('tl.to("#ec-path", {strokeDashoffset:0, duration:0.45, ease:"power2.inOut"}, 0.05);')
    s.js.append('tl.to("#ec-line", {scale:0.11, y:-35, opacity:0, duration:0.35, ease:"power3.in"}, 0.5);')
    sfx(95.25, "whoosh-long.wav", 0.4)
    s.html.append(f'<div id="ec-lock" data-layout-allow-overflow><img id="ec-logo" src="assets/images/veyora-logo.png" alt="Veyora"/>'
                  f'<div id="ec-word">{"".join(f"<span id=ec-l{i}>{c}</span>" for i, c in enumerate("Veyora"))}</div></div>')
    s.js.append('tl.fromTo("#ec-logo", {scale:0, opacity:0}, {scale:1, opacity:1, duration:0.5, ease:"back.out(1.6)"}, 0.72);')
    sfx(95.95, "sub-hit.wav", 0.7)
    s.js.append('tl.fromTo("#ec-lock", {x:0}, {x:-200, duration:0.6, ease:"expo.out"}, 0.9);')
    for i in range(6):
        s.js.append(f'tl.fromTo("#ec-l{i}", {{opacity:0, y:30, filter:"blur(8px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:0.3, ease:"expo.out"}}, {r(0.95 + i*0.06)});')
    s.kinetic([("Run", False), ("your", False), ("fleet,", True), ("not", False), ("your", False), ("spreadsheets.", False)], 660, 64,
              [96.28, 96.4, 96.62, 97.34, 97.54, 97.74], None, mode="blur", color="#fff", kid="ec-tag")
    s.html.append('<div id="ec-cta"><span id="ec-btn">veyora-ai.me&nbsp;→</span></div>')
    s.js.append(f'tl.fromTo("#ec-btn", {{opacity:0, scale:0.6, y:20}}, {{opacity:1, scale:1, y:0, duration:0.55, ease:"back.out(1.8)"}}, {s.L(97.95)});')
    sfx(97.95, "pop.wav", 0.45)
    s.cursor([(98.25, 1350, 1150), (98.75, 1010, 830)], [98.85])
    s.js.append(f'tl.to("#ec-btn", {{scale:0.94, duration:0.07}}, {s.L(98.85)});')
    s.js.append(f'tl.to("#ec-btn", {{scale:1, duration:0.3, ease:"back.out(2.5)"}}, {s.L(98.92)});')
    sfx(98.9, "chime.wav", 0.45)
    s.write()


def build_index(scenes):
    hosts = "\n".join(
        f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{a}" data-duration="{r(b-a)}" '
        f'data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1;"></div>'
        for (sid, a, b) in scenes)
    lanes = []
    aud = []
    for i, (t, f, v) in enumerate(sorted(SFX)):
        d = SFX_DUR[f]
        lane = next((k for k, e in enumerate(lanes) if e <= t - 0.01), None)
        if lane is None:
            lanes.append(0); lane = len(lanes) - 1
        lanes[lane] = t + d
        aud.append(f'      <audio id="sx{i}" src="assets/sfx/{f}" data-start="{t}" data-duration="{d}" data-track-index="{5+lane}" data-volume="{v}"></audio>')
    html = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:1920px; height:1080px; overflow:hidden; background:{PLUM_D}; }}
      body {{ font-family:"Inter", sans-serif; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080" data-motion-blur="on">
{hosts}
      <audio id="vo" src="assets/voiceovers/vo_norm.wav" data-start="0" data-duration="98.5" data-track-index="2" data-volume="1"></audio>
      <audio id="bgm" src="assets/audio/bgm.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="0.11" data-fade-in="0.5" data-fade-out="3"></audio>
{chr(10).join(aud)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
    open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(html)
    print(f"built: {len(scenes)} scenes, {len(SFX)} sfx on {len(lanes)} lanes")


if __name__ == "__main__":
    os.makedirs(COMP, exist_ok=True)
    build_hook(); build_reveal(); build_login(); build_dash(); build_fleet(); build_vehicle()
    build_drivers(); build_trips(); build_billing(); build_carousel(); build_end()
    build_index([("hook", 0, 8.84), ("reveal", 8.84, 11.4), ("login", 11.4, 15.6), ("dash", 15.6, 26.3), ("fleet", 26.3, 34.6),
                 ("vehicle", 34.6, 45.9), ("drivers", 45.9, 63.2), ("trips", 63.2, 75.1), ("billing", 75.1, 83.4),
                 ("carousel", 83.4, 95.2), ("endcard", 95.2, TOTAL)])
