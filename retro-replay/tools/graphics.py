"""Drawn graphics. Each g_<name>(x) gets a ctx: x.i (id prefix), x.t (start), x.d (length), x.cue(word) -> time; returns (html, js).
Grounds are paper textures; type = Besley (slab) + Barlow Condensed. All times are comp time."""
import math
RED, MUS, CRE, PET, INK, BRO = "#cd3726", "#f2b73f", "#f6e9cf", "#0f4c50", "#1c1512", "#5a2f1b"
CAP = "Barlow Condensed"


def bg(c): return f'<img class="bg" src="assets/tex/{c}.jpg" alt="">'
def head(x, t, c=INK, y=70, s=76): return f'<div class="gh" id="{x.i}h" style="color:{c};top:{y}px;font-size:{s}px">{t}</div>'
def hin(x): return f'tl.fromTo("#{x.i}h",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.6)"}},{x.t+.1:.2f});\n'
def src(t, c=INK): return f'<div class="gsrc" style="color:{c}">{t}</div>'
def svg(b): return f'<svg class="gs" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def fr(s, a, b, t): return f'tl.fromTo("{s}",{{{a}}},{{{b}}},{max(t, 0):.2f});\n'
def pop(s, t, d=.4): return fr(s, "scale:0,opacity:0,transformOrigin:'50% 50%'", f"scale:1,opacity:1,duration:{d},ease:'back.out(1.8)',transformOrigin:'50% 50%'", t)
def draw(s, t, d=.8): return fr(s, "strokeDashoffset:1", f"strokeDashoffset:0,duration:{d:.2f},ease:'power2.inOut'", t)
def drift(x, s="g"): return fr(f"#{x.i}{s}", "scale:1,transformOrigin:'50% 50%'", f"scale:1.045,duration:{x.d:.2f},ease:'none',transformOrigin:'50% 50%'", x.t)


def txt(X, Y, t, s=44, c=INK, a="middle", w=800, f="Besley"):
    return f'<text x="{X}" y="{Y}" font-family="{f}" font-weight="{w}" font-size="{s}" fill="{c}" text-anchor="{a}">{t}</text>'


def line(i, d, c=INK, w=10): return f'<path id="{i}" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1"/>'


WAG = "M40 215 L45 172 Q50 157 75 152 L290 132 L395 55 Q405 45 425 44 L880 44 Q905 46 915 65 L955 150 Q965 162 965 185 L965 215 Q965 228 950 228 L865 228 A62 62 0 0 0 741 228 L325 228 A62 62 0 0 0 201 228 L55 228 Q40 228 40 215Z"
WIN = ["M322 130 L415 66 L520 66 L520 130Z", "M536 66 L690 66 L690 130 L536 130Z", "M706 66 L874 66 L905 130 L706 130Z"]
HAT = "M60 215 L62 178 Q66 160 95 154 L300 138 L405 66 Q425 54 455 54 L610 56 Q660 60 705 92 L800 148 Q835 156 838 180 L838 212 Q838 226 822 226 L745 226 A60 60 0 0 0 625 226 L325 226 A60 60 0 0 0 205 226 L75 226 Q60 226 60 215Z"
HWI = ["M332 136 L428 76 L520 76 L520 136Z", "M536 76 L612 78 Q650 82 690 108 L728 136 L536 136Z"]


def car(body, wins, wheels, fill=CRE, extra=""):
    return (f'<path d="{body}" fill="{fill}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            + "".join(f'<path d="{w}" fill="#9fc3bd" stroke="{INK}" stroke-width="5"/>' for w in wins) + extra
            + "".join(f'<circle cx="{a}" cy="232" r="50" fill="{INK}"/><circle cx="{a}" cy="232" r="25" fill="{CRE}"/>' for a in wheels))


def wagon(fill=CRE):
    return car(WAG, WIN, (263, 803), fill, f'<path d="M60 168 L955 168 L958 208 L868 208 A66 66 0 0 0 738 208 L328 208 A66 66 0 0 0 198 208 L58 208Z" fill="{BRO}" opacity=".85"/>')


def hatch(fill=CRE): return car(HAT, HWI, (265, 685), fill)


import edit   # the current episode's edit.py (tools/build.py puts it on the path)
NAMES = getattr(edit, "NAMES", [])


def _tiles(x, marked):
    N = len(NAMES); c = 5 if N > 12 else 4 if N > 6 else 3; grid = "" if N == 20 else f' style="grid-template-columns:repeat({c},1fr);grid-template-rows:repeat({-(-N // c)},1fr)"'
    h = bg("petrol") + f'<div id="{x.i}g" class="tiles"{grid}>'
    for n in range(1, N + 1):
        h += (f'<div class="tile" id="{x.i}t{n}"><img src="assets/thumb/{n:02d}.jpg" alt=""><div class="tn">{n}</div><div class="tt">{NAMES[n-1]}</div>'
              + (f'<div class="tx" id="{x.i}x{n}" data-layout-allow-occlusion>GONE</div>' if n <= marked else "") + '</div>')
    return h + '</div>'


def _stamps(x, n, t0, step): return "".join(fr(f"#{x.i}x{k}", "scale:2.4,opacity:0", "scale:1,opacity:1,duration:.2,ease:'power3.in'", t0 + step * k) for k in range(1, n + 1))


def g_grid(x):
    js = "".join(fr(f"#{x.i}t{n}", "y:60,opacity:0", "y:0,opacity:1,duration:.3,ease:'power2.out'", x.t + .05 + .1 * (n - 1)) for n in range(1, len(NAMES) + 1))
    return _tiles(x, 0), js + drift(x)


def g_tally7(x):
    js = _stamps(x, 7, x.cue("seven.") - 1.1, .15)
    js += "".join(f'tl.to("#{x.i}t{n}",{{opacity:.35,duration:.4}},{x.cue("stranger.")-.4:.2f});\n' for n in range(1, 8))
    return _tiles(x, 7), js + drift(x)


def g_tally20(x): return _tiles(x, len(NAMES)), _stamps(x, len(NAMES), x.t + .2, .09) + drift(x)   # all of them GONE


def g_tel(x):
    P = [(700, 400, 470, 480), (1220, 400, 1450, 480), (700, 730, 470, 810), (1220, 730, 1450, 810)]
    b = f'<g id="{x.i}g">' + "".join(line(f"{x.i}l{k}", f"M960 560 L{a} {c} L{e} {f}", INK, 12) for k, (a, c, e, f) in enumerate(P))
    for k, (a, c, e, f) in enumerate(P):
        b += f'<g id="{x.i}c{k}"><circle cx="{a}" cy="{c}" r="62" fill="{INK}"/>{txt(a, c+17, "CH₂", 46, CRE)}<circle cx="{e}" cy="{f}" r="62" fill="{INK}"/>{txt(e, f+17, "CH₃", 46, CRE)}</g>'
    b += f'<g id="{x.i}pb"><circle cx="960" cy="560" r="135" fill="{RED}" stroke="{INK}" stroke-width="10"/>{txt(960, 605, "Pb", 130, CRE, w=900)}</g></g>'
    js = hin(x) + pop(f"#{x.i}pb", x.t + .2) + "".join(draw(f"#{x.i}l{k}", x.t + .5 + .1 * k, .5) + pop(f"#{x.i}c{k}", x.t + .8 + .1 * k) for k in range(4)) + drift(x)
    return bg("mustard") + head(x, "Tetraethyl lead", y=90, s=100) + svg(b), js


def g_notebook(x):
    ln = "".join(f'<line x1="330" x2="1590" y1="{y}" y2="{y}" stroke="#8fb3c9" stroke-width="3"/>' for y in range(210, 1080, 62))
    D = ["M560 700 Q580 560 760 520 L1160 520 Q1340 560 1360 700 L1360 760 Q1340 800 1280 800 L640 800 Q580 800 560 760Z", "M640 540 Q700 430 800 400 L1120 400 Q1220 430 1280 540",
         "M640 560 L640 450 L800 450 L800 535", "M1120 535 L1120 450 L1280 450 L1280 560", "M700 730 L1220 730", "M850 620 L1070 620 L960 690Z", "M590 810 L590 870 L690 870 L690 810", "M1230 810 L1230 870 L1330 870 L1330 810"]
    b = (f'<g id="{x.i}g"><rect x="330" y="60" width="1260" height="1080" fill="#fbf6e6"/>{ln}<line x1="450" x2="450" y1="60" y2="1080" stroke="#d46a5a" stroke-width="4"/>'
         + "".join(line(f"{x.i}d{k}", d, "#27418c", 9) for k, d in enumerate(D))
         + f'<g id="{x.i}e"><circle cx="720" cy="494" r="30" fill="#f2b73f" stroke="#27418c" stroke-width="7"/><circle cx="1200" cy="494" r="30" fill="#f2b73f" stroke="#27418c" stroke-width="7"/></g></g>')
    return bg("red") + svg(b), "".join(draw(f"#{x.i}d{k}", x.t + .07 * k, .5) for k in range(len(D))) + pop(f"#{x.i}e", x.t + .8, .3) + drift(x)


def g_wink(x):
    u, w = x.cue("up"), x.cue("wink.")
    b = f'''<g id="{x.i}g"><path d="M600 505 Q690 350 800 330 L1120 330 Q1230 350 1320 505Z" fill="#9fc3bd" stroke="{INK}" stroke-width="12"/>
<g id="{x.i}a"><rect x="530" y="430" width="230" height="200" rx="16" fill="{RED}" stroke="{INK}" stroke-width="12"/><circle cx="645" cy="500" r="48" fill="{CRE}" stroke="{INK}" stroke-width="9"/></g>
<path d="M420 760 Q440 590 660 560 L1260 560 Q1480 590 1500 760 L1500 850 Q1480 900 1400 900 L520 900 Q440 900 420 850Z" fill="{RED}" stroke="{INK}" stroke-width="12"/>
<path d="M1170 640 L1370 640" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path id="{x.i}b" d="M1170 600 Q1270 560 1370 600" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
<path d="M700 770 Q960 860 1220 770" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><rect x="470" y="700" width="150" height="46" rx="10" fill="{MUS}" stroke="{INK}" stroke-width="8"/><rect x="1300" y="700" width="150" height="46" rx="10" fill="{MUS}" stroke="{INK}" stroke-width="8"/></g>'''
    js = (fr(f"#{x.i}a", "y:170", "y:0,duration:.5,ease:'back.out(1.5)'", u - .2) + fr(f"#{x.i}b", "opacity:0", "opacity:1,duration:.15", w)
          + fr(f"#{x.i}h", "scale:.3,opacity:0", "scale:1,opacity:1,duration:.35,ease:'back.out(2)'", x.cue("That")) + drift(x))
    return bg("mustard") + head(x, "The wink", y=90, s=120) + svg(b), js


def g_mph(x):
    b = f'<g id="{x.i}g"><circle cx="960" cy="620" r="330" fill="{CRE}" stroke="{INK}" stroke-width="16"/>'
    for k in range(0, 11):
        a = math.radians(-210 + 24 * k); r1 = 270 if k % 2 == 0 else 290
        b += f'<line x1="{960+r1*math.cos(a):.0f}" y1="{620+r1*math.sin(a):.0f}" x2="{960+312*math.cos(a):.0f}" y2="{620+312*math.sin(a):.0f}" stroke="{INK}" stroke-width="9"/>'
        if k % 2 == 0: b += txt(f"{960+218*math.cos(a):.0f}", f"{638+218*math.sin(a):.0f}", str(k // 2), 58, f=CAP)
    b += f'<g id="{x.i}n"><line x1="960" y1="620" x2="960" y2="350" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g><circle cx="960" cy="620" r="30" fill="{INK}"/><g id="{x.i}v">{txt(960, 888, "2½ mph", 72, RED, w=900)}</g></g>'
    c = x.cue("two")
    return bg("mustard") + head(x, "The bumper rule, 1982", y=80, s=90) + svg(b), (hin(x)
        + fr(f"#{x.i}n", "rotation:120,svgOrigin:'960 620'", "rotation:0,svgOrigin:'960 620',duration:.9,ease:'power2.inOut'", c - .8) + pop(f"#{x.i}v", c) + drift(x))


def g_lighter(x):
    sp = "M" + " L".join(f"{960+(18+a*6.1)*math.cos(a):.1f} {540+(18+a*6.1)*math.sin(a):.1f}" for a in [q * .2 for q in range(170)])
    b = (f'<defs><radialGradient id="{x.i}rg"><stop offset="0" stop-color="#ff9a2e"/><stop offset=".55" stop-color="#e0411a" stop-opacity=".55"/><stop offset="1" stop-color="#1c1512" stop-opacity="0"/></radialGradient></defs>'
         f'<rect width="1920" height="1080" fill="#15100d"/><circle id="{x.i}gl" cx="960" cy="540" r="620" fill="url(#{x.i}rg)"/><g id="{x.i}g"><circle cx="960" cy="540" r="300" fill="#2a221d" stroke="#b9b2a5" stroke-width="22"/>'
         f'<circle cx="960" cy="540" r="252" fill="#120c09" stroke="#6d665c" stroke-width="10"/><path d="{sp}" fill="none" stroke="#5b1c0c" stroke-width="13"/><path id="{x.i}co" d="{sp}" fill="none" stroke="#ff8a2a" stroke-width="13" stroke-linecap="round"/></g>')
    e = min(1.3, x.d * .6)
    return svg(b), (fr(f"#{x.i}co", "opacity:0", f"opacity:1,duration:{e:.2f},ease:'power1.in'", x.t)
        + fr(f"#{x.i}gl", "opacity:.1,scale:.7,transformOrigin:'50% 50%'", f"opacity:1,scale:1,duration:{e:.2f},transformOrigin:'50% 50%'", x.t)
        + fr(f"#{x.i}g", "scale:.92,transformOrigin:'50% 50%'", f"scale:1.08,duration:{x.d:.2f},ease:'none',transformOrigin:'50% 50%'", x.t))


def g_pine(x):
    tree = "M960 330 L1070 480 L1025 480 L1130 620 L1070 620 L1190 780 L1000 780 L1000 850 L920 850 L920 780 L730 780 L850 620 L790 620 L895 480 L850 480Z"
    b = (f'<rect width="1920" height="1080" fill="#8fc0bd" opacity=".35"/><rect x="690" y="40" width="540" height="130" rx="50" fill="{INK}"/><rect x="715" y="62" width="490" height="86" rx="36" fill="#9fb7b5"/>'
         f'<g id="{x.i}s"><line x1="960" y1="165" x2="960" y2="335" stroke="{CRE}" stroke-width="6"/><path d="{tree}" fill="#2f7a3d" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>{txt(960, 712, "Pine", 64, CRE, w=900)}</g>'
         f'<path d="M0 1080 L0 930 Q960 850 1920 930 L1920 1080Z" fill="{INK}"/>')
    n = max(1, int(x.d / .8))
    return bg("petrol") + svg(b), fr(f"#{x.i}s", "rotation:-11,svgOrigin:'960 165'", f"rotation:11,svgOrigin:'960 165',duration:.8,ease:'sine.inOut',yoyo:true,repeat:{n}", x.t)


def g_nozzle(x):
    n, l = x.cue("narrower."), x.cue("leaded")
    def noz(i, X, w, c, lab): return f'<g id="{x.i}{i}"><rect x="{X-w/2}" y="250" width="{w}" height="290" fill="#b9b2a5" stroke="{INK}" stroke-width="9"/><path d="M{X-130} 110 L{X+130} 110 L{X+105} 265 L{X-105} 265Z" fill="{c}" stroke="{INK}" stroke-width="9"/>{txt(X, 205, lab, 50, CRE, f=CAP)}</g>'
    def hole(X): return f'<path d="M{X-260} 760 L{X-62} 760 L{X-62} 930 M{X+62} 930 L{X+62} 760 L{X+260} 760" fill="none" stroke="{INK}" stroke-width="20"/>{txt(X, 1005, "filler neck", 48, f=CAP, w=700)}'
    b = (f'<g id="{x.i}g">{noz("u", 560, 84, "#2f7a3d", "UNLEADED")}{noz("l", 1360, 168, RED, "LEADED")}{hole(560)}{hole(1360)}</g>'
         f'<g id="{x.i}ok">{txt(820, 640, "Fits", 90, "#2f7a3d", w=900)}</g><g id="{x.i}no">{txt(1690, 600, "Won’t fit", 74, RED, w=900)}</g>')
    js = (fr(f"#{x.i}u", "y:-40", "y:350,duration:.7,ease:'power2.inOut'", n - .5) + pop(f"#{x.i}ok", n + .2) + fr(f"#{x.i}l", "y:-40", "y:206,duration:.5,ease:'power3.in'", l + .2)
          + f'tl.to("#{x.i}l",{{y:150,duration:.2,ease:"power2.out",yoyo:true,repeat:1}},{l+.72:.2f});\n' + pop(f"#{x.i}no", l + .75))
    return bg("cream") + svg(b), js


def g_lapfold(x):
    f, s = x.cue("fold"), x.cue("hips")
    b = f'''<g id="{x.i}g"><path d="M520 900 L520 720 Q520 690 560 690 L860 690 Q900 690 900 720 L900 900Z" fill="{BRO}"/><path d="M430 900 L470 330 Q476 290 520 290 Q560 290 560 330 L570 700 L540 900Z" fill="{BRO}"/><path d="M1180 900 L1210 400 Q1216 360 1260 360 Q1300 360 1300 400 L1320 900Z" fill="{BRO}"/>
<path d="M640 640 L900 640 L1000 850" fill="none" stroke="{MUS}" stroke-width="86" stroke-linecap="round" stroke-linejoin="round"/>
<g id="{x.i}t"><path d="M640 630 L625 400" stroke="{MUS}" stroke-width="112" stroke-linecap="round"/><circle cx="625" cy="262" r="72" fill="{MUS}"/><circle cx="650" cy="262" r="20" fill="none" stroke="{INK}" stroke-width="6"/><path d="M630 262 H670 M650 242 V282" stroke="{INK}" stroke-width="5"/><path d="M640 420 L780 520" stroke="{INK}" stroke-width="60" stroke-linecap="round"/><path d="M640 420 L780 520" stroke="{MUS}" stroke-width="48" stroke-linecap="round"/></g>
{line(x.i+"b", "M545 720 Q640 560 760 690", RED, 30)}<rect x="300" y="900" width="1320" height="16" fill="{INK}"/></g>
<g id="{x.i}ar"><path d="M760 250 Q1000 260 1080 440" fill="none" stroke="{RED}" stroke-width="14" stroke-dasharray="26 20"/><path d="M1050 420 L1092 470 L1112 408Z" fill="{RED}"/></g>'''
    return bg("cream") + head(x, "What a lap belt holds", y=60, s=84) + svg(b), (hin(x) + draw(f"#{x.i}b", s - .5, .5)
        + fr(f"#{x.i}t", "rotation:0,svgOrigin:'640 640'", "rotation:68,svgOrigin:'640 640',duration:.75,ease:'power3.in'", f - .15) + fr(f"#{x.i}ar", "opacity:0", "opacity:1,duration:.3", f + .3) + drift(x))


def g_crush(x):
    a, b_, c, e, z = x.cue("axle,"), x.cue("tailgate,"), x.cue("zone,"), x.cue("bumper"), x.cue("crushed.")
    W = f'<g transform="translate(330 430) scale(1.18)">{wagon()}<path d="M830 128 L840 92 Q842 84 852 84 Q862 84 862 92 L866 128 L882 176 L820 176Z" fill="{MUS}" stroke="{INK}" stroke-width="5"/></g>'
    b = (f'<g id="{x.i}g">{W}<rect x="0" y="765" width="1920" height="12" fill="{INK}"/><rect id="{x.i}z" x="1290" y="455" width="190" height="300" fill="{RED}" opacity=".6"/>'
         f'<g id="{x.i}n"><g transform="translate(1452 452) scale(1.1)">{car(WAG, WIN, (263, 803), PET)}</g></g></g>'
         f'<g id="{x.i}l1"><line x1="1278" y1="360" x2="1278" y2="690" stroke="{INK}" stroke-width="8" stroke-dasharray="22 14"/>{txt(1278, 335, "rear axle", 56, f=CAP)}</g><g id="{x.i}l2">{txt(1330, 880, "no crumple zone", 64, RED, f=CAP)}</g>')
    js = (hin(x) + pop(f"#{x.i}l1", a - .1) + fr(f"#{x.i}z", "opacity:0", "opacity:.6,duration:.3", b_) + pop(f"#{x.i}l2", c - .7) + fr(f"#{x.i}n", "x:900", "x:0,duration:1.1,ease:'power3.in'", e - .3)
          + f'tl.to("#{x.i}z",{{opacity:.9,duration:.25,yoyo:true,repeat:5}},{z-1.6:.2f});\n' + drift(x))
    return bg("mustard") + head(x, "Where the way-back seat sat", y=90, s=90) + svg(b), js


def g_napkin(x):
    a, l, u = x.cue("itself."), x.cue("lap"), x.cue("left")
    b = (f'<g id="{x.i}g"><rect x="420" y="70" width="1080" height="960" rx="18" fill="#fffdf6" stroke="#ddd2ba" stroke-width="5"/><rect x="450" y="100" width="1020" height="900" rx="12" fill="none" stroke="#e6dcc6" stroke-width="5" stroke-dasharray="6 14"/><g transform="translate(-200 -150) scale(1.25)">'
         + line(x.i + "a", "M760 830 L700 420 Q700 380 740 380 L800 380 L850 800 L1120 800 L1150 900", "#27418c") + line(x.i + "b", "M905 400 A68 68 0 1 0 906 400 M890 470 L900 700 L1120 720 L1160 880 M890 520 L1010 610", "#27418c")
         + line(x.i + "c", "M790 400 Q900 520 985 705", "#2f7a3d", 18) + line(x.i + "d", "M860 720 Q960 640 1010 735", RED, 18) + line(x.i + "e", "M1060 735 l34 34 m0 -34 l-34 34", RED, 12)
         + f'<g id="{x.i}m">{txt(1180, 420, "motor", 72, "#2f7a3d")}</g><g id="{x.i}y">{txt(1225, 680, "you?", 70, RED)}</g></g></g>')
    js = (draw(f"#{x.i}a", x.t, .5) + draw(f"#{x.i}b", x.t + .4, .7) + draw(f"#{x.i}c", a - 1.2, .8) + pop(f"#{x.i}m", a - .5) + draw(f"#{x.i}d", l, .6) + pop(f"#{x.i}y", u) + draw(f"#{x.i}e", u + .2, .4)
          + fr(f"#{x.i}g", "rotation:-3,scale:1,transformOrigin:'50% 50%'", f"rotation:-1.5,scale:1.05,duration:{x.d:.2f},ease:'none',transformOrigin:'50% 50%'", x.t))
    return bg("red") + svg(b), js


def _bars(x, rows, top, fmt, y0=900, hgt=600, w=220, gap=110):
    n = len(rows); X0 = 960 - (n * w + (n - 1) * gap) / 2; b = js = ""
    for k, (lab, v, t) in enumerate(rows):
        h = hgt * v / top; X = X0 + k * (w + gap)
        b += f'<rect id="{x.i}b{k}" x="{X:.0f}" y="{y0-h:.0f}" width="{w}" height="{h:.0f}" fill="{RED}"/><g id="{x.i}v{k}">{txt(f"{X+w/2:.0f}", f"{y0-h-24:.0f}", fmt(v), 70, INK, w=900)}</g>{txt(f"{X+w/2:.0f}", y0+64, lab, 54, INK, f=CAP, w=700)}'
        js += fr(f"#{x.i}b{k}", "scaleY:0,transformOrigin:'50% 100%'", "scaleY:1,transformOrigin:'50% 100%',duration:.6,ease:'power3.out'", t) + fr(f"#{x.i}v{k}", "opacity:0,y:20", "opacity:1,y:0,duration:.3", t + .4)
    return b + f'<rect x="{X0-60:.0f}" y="{y0}" width="{n*w+(n-1)*gap+120:.0f}" height="8" fill="{INK}"/>', js


def g_deaths(x):
    b, js = _bars(x, [(y, v, x.t + .4 + .35 * k) for k, (y, v) in enumerate([("1980", 51091), ("1981", 49301), ("1982", 43945), ("1983", 42589)])], 51091, lambda v: f"{v:,}", hgt=560)
    y = 900 - 560 * 40000 / 51091; c = x.cue("40")
    b += f'<line id="{x.i}ln" x1="330" x2="1590" y1="{y:.0f}" y2="{y:.0f}" stroke="{INK}" stroke-width="8" stroke-dasharray="26 18"/><g id="{x.i}lt">{txt(1612, f"{y+18:.0f}", "40,000", 58, INK, "start", f=CAP)}</g>'
    return bg("mustard") + head(x, "Traffic deaths in America", y=80, s=94) + svg(f'<g id="{x.i}g">{b}</g>') + src("Source: NHTSA"), hin(x) + js + fr(f"#{x.i}ln", "opacity:0", "opacity:1,duration:.3", c) + fr(f"#{x.i}lt", "opacity:0", "opacity:1,duration:.3", c) + drift(x)


def g_leadcurve(x):
    f = x.cue("fell"); b, js = _bars(x, [("1976–80", 15.2, x.t + .5), ("1999–2002", 1.9, f), ("2011–16", 0.83, f + 1.2)], 15.2, lambda v: f"{v:g}", hgt=500, w=300, gap=150)
    return (bg("cream") + head(x, "Lead in children’s blood", y=60, s=94) + '<div class="gsub" style="top:190px">Average for ages 1 to 5, in micrograms per deciliter</div>' + svg(f'<g id="{x.i}g">{b}</g>') + src("Source: CDC, NHANES"),
            hin(x) + js + drift(x))


def g_rate(x):
    P = [(1985, 2.47), (1995, 1.73), (2005, 1.46), (2015, 1.15), (2024, 1.19)]; XY = [(330 + (y - 1985) * 33, 880 - v * 188) for y, v in P]
    h = x.cue("half"); L = max(1.2, h - x.t - .2)
    b = f'<rect x="270" y="880" width="1420" height="8" fill="{INK}"/>' + line(x.i + "p", "M" + " L".join(f"{a:.0f} {c:.0f}" for a, c in XY), RED, 18); js = hin(x) + draw(f"#{x.i}p", x.t + .3, L)
    for k, ((y, v), (a, c)) in enumerate(zip(P, XY)):
        b += f'<g id="{x.i}q{k}"><circle cx="{a:.0f}" cy="{c:.0f}" r="20" fill="{INK}"/>{txt(f"{a+(40 if k == 0 else 0):.0f}", f"{c-48:.0f}", str(v), 76 if k in (0, 4) else 54, INK, w=900)}</g>{txt(f"{a:.0f}", 948, str(y), 54, INK, f=CAP, w=700)}'
        js += pop(f"#{x.i}q{k}", x.t + .3 + k * L / 4, .3)
    return bg("mustard") + head(x, "Deaths per mile: less than half", y=60, s=90) + '<div class="gsub" style="top:185px">Traffic deaths per 100 million vehicle miles</div>' + svg(f'<g id="{x.i}g">{b}</g>') + src("Source: NHTSA"), js + drift(x)


def g_nope(x):
    h = js = ""
    for k, (t, c) in enumerate([("Handle", "handle,"), ("Cable", "cable,"), ("Glowing lever", "glowing")]):
        h += f'<div class="nope" id="{x.i}n{k}" style="top:{210+k*235}px">{t}<div class="strike" id="{x.i}s{k}"></div></div>'
        js += fr(f"#{x.i}n{k}", "x:-80,opacity:0", "x:0,opacity:1,duration:.3,ease:'power3.out'", x.cue(c) - .35) + fr(f"#{x.i}s{k}", "scaleX:0,transformOrigin:'0% 50%'", "scaleX:1,duration:.25,ease:'power2.in',transformOrigin:'0% 50%'", x.cue(c) + .12)
    return bg("petrol") + f'<div id="{x.i}g" class="fill">{h}</div>', js + drift(x)


def g_latency(x):
    Y = [("exposed", 0, x.t + .4), ("20 years", 20, x.cue("20,")), ("30", 30, x.cue("30,")), ("40", 40, x.cue("40"))]
    b = line(x.i + "ln", "M260 600 L1660 600", INK, 16); js = hin(x) + draw(f"#{x.i}ln", x.t + .4, max(1, x.cue("40") - x.t))
    for k, (t, y, c) in enumerate(Y):
        X = 260 + 35 * y; b += f'<g id="{x.i}y{k}"><circle cx="{X}" cy="600" r="{34 if k else 26}" fill="{RED if k else INK}" stroke="{INK}" stroke-width="8"/>{txt(X, 520, t, 88 if k else 60, INK, w=900)}</g>'; js += pop(f"#{x.i}y{k}", c)
    b += txt(960, 770, "from breathing the dust to the diagnosis", 62, BRO, f=CAP, w=600)
    return bg("cream") + head(x, "Mesothelioma", y=130, s=110) + svg(f'<g id="{x.i}g">{b}</g>'), js + drift(x)


def g_bantime(x):
    h = ""; js = hin(x)
    for k, (y, t, c) in enumerate([("1989", "EPA moves to ban it", x.cue("1989")), ("1991", "A court strikes most of it down", x.cue("1991."))]):
        h += f'<div class="bt" id="{x.i}b{k}" style="top:{330+k*300}px"><b>{y}</b><span>{t}</span></div>'; js += fr(f"#{x.i}b{k}", "x:120,opacity:0", "x:0,opacity:1,duration:.4,ease:'power3.out'", c - .4)
    return bg("mustard") + head(x, "The asbestos ban", y=110, s=104) + f'<div id="{x.i}g" class="fill">{h}</div>', js + drift(x)


def g_ticket(x):
    c = x.cue("correct.")
    h = f'<div class="tick" id="{x.i}g"><div class="tk1">Ticket</div><div class="tk2">Violation</div><div class="tk3">Two foam cubes, blocking the view</div><div class="tk2">Officer’s note</div><div class="tk3">Nice dice, though</div><div class="tkst" id="{x.i}s">Technically correct</div></div>'
    return bg("petrol") + h, (fr(f"#{x.i}g", "y:900,rotation:6", "y:0,rotation:-3,duration:.5,ease:'back.out(1.2)'", x.t) + f'tl.to("#{x.i}g",{{rotation:-1,scale:1.04,duration:{max(.6, x.d-.5):.2f},ease:"none"}},{x.t+.5:.2f});\n'
        + fr(f"#{x.i}s", "scale:2.4,opacity:0", "scale:1,opacity:1,duration:.2,ease:'power3.in'", c - .5))


def g_tank(x):
    a, r, n = x.cue("axle,"), x.cue("panel,"), x.cue("neck")
    b = (f'<g id="{x.i}g"><g transform="translate(330 400) scale(1.4)">{hatch(MUS)}</g><rect x="0" y="798" width="1920" height="12" fill="{INK}"/><rect id="{x.i}t" x="1390" y="610" width="92" height="120" rx="16" fill="{RED}" stroke="{INK}" stroke-width="9"/>'
         + line(x.i + "n", "M1440 610 Q1440 560 1478 552", RED, 22)
         + f'<g id="{x.i}l0">{txt(1230, 915, "rear axle", 60, f=CAP)}<path d="M1285 860 V828" stroke="{INK}" stroke-width="8"/></g><g id="{x.i}l1">{txt(1400, 1005, "gas tank, inches from the bumper", 66, RED, f=CAP)}<path d="M1440 940 V750" stroke="{RED}" stroke-width="8"/></g><g id="{x.i}l2">{txt(1530, 520, "filler neck", 62, RED, "start", f=CAP)}</g></g>')
    return bg("cream") + head(x, "Where the tank sat", y=90, s=100) + svg(b), (hin(x) + pop(f"#{x.i}l0", a) + pop(f"#{x.i}t", a + .3) + pop(f"#{x.i}l1", r - .6) + draw(f"#{x.i}n", n - .2, .4) + pop(f"#{x.i}l2", n + .1)
        + fr(f"#{x.i}g", "scale:1,transformOrigin:'75% 60%'", f"scale:1.05,duration:{x.d:.2f},ease:'none',transformOrigin:'75% 60%'", x.t))


def g_radarban(x):
    h = ""; js = hin(x)
    for k, (t, c) in enumerate([("Virginia", x.cue("Virginia")), ("District of Columbia", x.cue("District")), ("Every commercial truck", x.cue("commercial"))]):
        h += f'<div class="rb" id="{x.i}r{k}" style="top:{320+k*215}px">{t}</div>'; js += fr(f"#{x.i}r{k}", "x:-120,opacity:0", "x:0,opacity:1,duration:.35,ease:'power3.out'", c - .1)
    return bg("red") + head(x, "Still illegal in", CRE, 110, 110) + f'<div id="{x.i}g" class="fill">{h}</div>', js + drift(x)


def g_states(x):
    a, b_ = x.cue("Tennessee"), x.cue("state")
    h = f'<div class="stw" id="{x.i}a" style="left:170px"><b>1</b><span>Tennessee, 1978</span></div><div class="stw" id="{x.i}b" style="left:1010px"><b>50</b><span>Every state, 1985</span></div>'
    return bg("mustard") + head(x, "Child-seat laws", y=110, s=110) + f'<div id="{x.i}g" class="fill">{h}</div>', hin(x) + pop(f"#{x.i}a", a) + pop(f"#{x.i}b", b_) + drift(x)


def g_weight(x):
    m = x.cue("many")
    return bg("petrol") + f'<div class="lb" id="{x.i}w">10 lb</div><div class="lbs" id="{x.i}s">many times its own weight</div>', fr(f"#{x.i}w", "scale:.35", "scale:1.2,duration:.9,ease:'power3.in'", m - .4) + fr(f"#{x.i}s", "opacity:0,y:30", "opacity:1,y:0,duration:.3", m + .5)


def g_disco(x):
    dots = "".join(f'<ellipse cx="{960+r*math.cos(a/20*6.283):.0f}" cy="{560+r*.75*math.sin(a/20*6.283):.0f}" rx="26" ry="17" fill="{MUS}" opacity=".55"/>' for r in (480, 640, 800, 980) for a in range(20))
    rows = ""
    for k, y in enumerate(range(264, 690, 43)):
        hw = math.sqrt(max(0, 228 ** 2 - (y - 470) ** 2))
        for c in range(10): rows += f'<rect x="{960-hw+c*hw/5:.0f}" y="{y-19}" width="{max(3, hw/5-5):.0f}" height="38" fill="{["#f6e9cf", "#9fb7b5", "#d9c79f", "#7d9a98", "#fff8e6"][(c*3+k*2) % 5]}"/>'
    b = f'<rect width="1920" height="1080" fill="#3a1710"/><g id="{x.i}d">{dots}</g><g id="{x.i}b"><line x1="960" y1="-400" x2="960" y2="240" stroke="{CRE}" stroke-width="8"/><circle cx="960" cy="470" r="234" fill="{INK}"/>{rows}</g>'
    return svg(b), fr(f"#{x.i}d", "rotation:0,svgOrigin:'960 560'", f"rotation:40,svgOrigin:'960 560',duration:{x.d:.2f},ease:'none'", x.t) + fr(f"#{x.i}b", "y:-500", "y:0,duration:.5,ease:'back.out(1.1)'", x.t)


def g_comments(x):
    return bg("red") + head(x, "Which one did you ride in?", CRE, 230, 100) + f'<div class="cm" id="{x.i}c"><div class="cma">You</div><div class="cmt">Add a comment…</div><div class="cmb">Comment</div></div>', hin(x) + pop(f"#{x.i}c", x.t + .2) + f'tl.to("#{x.i}c",{{scale:1.04,duration:{max(.5, x.d-.7):.2f},ease:"none"}},{x.t+.65:.2f});\n'


def g_subscribe(x):
    s = x.cue("subscribe"); r = x.cue("Retro")
    return bg("petrol") + f'<div class="stripes" id="{x.i}t"><i></i><i></i><i></i></div><div class="wm" id="{x.i}w"><span>Retro</span> Replay</div><div class="sub" id="{x.i}s">Subscribe</div>', (pop(f"#{x.i}s", s)
        + fr(f"#{x.i}w", "y:60,opacity:0", "y:0,opacity:1,duration:.4,ease:'back.out(1.5)'", x.t + .1) + fr(f"#{x.i}t", "scaleX:0,transformOrigin:'0% 50%'", "scaleX:1,duration:.6,ease:'power3.inOut',transformOrigin:'0% 50%'", x.t)
        + f'tl.to("#{x.i}s",{{scale:.92,duration:.12,yoyo:true,repeat:1}},{r+.6:.2f});\n')
