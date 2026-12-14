"""Generates the Veyora demo compositions (static HTML) from the beat tables below.

Run:  python build/build.py   (from the project folder)
All times in the tables are ROOT seconds, matched to assets/voiceovers/vo.transcript.json.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
COMP = os.path.join(PROJ, "compositions")

TOTAL = 100.0
HOOK_END = 11.4
DEMO_END = 95.2

PLUM = "#432b38"; PLUM_D = "#2b1b24"; LOGO = "#8a5f78"
AMBER = "#e08a1e"; INK = "#2b1b24"; MUTED = "#6b5a66"; GROUND = "#f7f6fa"

# ---------------------------------------------------------------- demo beats
# (id, num, title, root_start, root_end, media_start, rate)
CHAPTERS = [
    ("login",   "01", "Secure login",     11.4, 15.6,  6.5,  2.2),
    ("dash",    "02", "Dashboard",        15.6, 26.3, 15.95, 1.2),
    ("fleet",   "03", "Fleet",            26.3, 34.6, 30.1,  0.95),
    ("vehicle", "04", "Vehicle profile",  34.6, 45.9, 38.0,  1.07),
    ("drivers", "05", "Drivers",          45.9, 57.7, 50.2,  0.83),
    ("driver",  "06", "Driver profile",   57.7, 63.2, 62.4,  1.44),
    ("trips",   "07", "Trips",            63.2, 69.9, 70.4,  1.48),
    ("history", "08", "Trip history",     69.9, 75.1, 80.4,  1.44),
    ("billing", "09", "Billing",          75.1, 83.4, 88.0,  0.9),
    ("maint",   "10", "Maintenance",      83.4, 87.0, 95.6,  1.75),
    ("fuel",    "11", "Fuel & expenses",  87.0, 91.3, 102.2, 1.58),
    ("access",  "12", "Access control",   91.3, DEMO_END, 110.2, 1.24),
]

# (root_start, root_end, text)
SUBS = [
    (11.9, 15.5, "One secure login"),
    (15.8, 18.0, "What matters today"),
    (18.1, 21.9, "Revenue · Trips · Vehicles free to dispatch"),
    (22.0, 26.2, "Every active trip, with a live ETA"),
    (26.5, 29.4, "Every vehicle in one registry"),
    (29.5, 34.5, "Plate · Type · Size · Trips · Distance"),
    (34.8, 37.3, "Open any vehicle"),
    (37.4, 41.8, "Missing documents, flagged instantly"),
    (41.9, 45.8, "Right next to its trip history"),
    (46.2, 49.3, "Licence and expiry for every driver"),
    (49.4, 52.3, "A punctuality score for each"),
    (52.4, 54.6, "Expired licences, highlighted"),
    (54.7, 57.6, "Every driver gets an app login"),
    (57.9, 63.1, "Licence · Documents · Past trips"),
    (63.4, 67.1, "Every shipment, live on the map"),
    (67.2, 69.8, "Pickup to destination"),
    (70.2, 75.0, "Fares and billing status, side by side"),
    (75.3, 79.7, "Paid · Partial · Unpaid"),
    (79.8, 83.3, "Who owes you, and for how long"),
    (83.7, 86.9, "Every repair, and what it cost"),
    (87.3, 91.2, "Anti-fraud and approval checks"),
    (91.6, 94.9, "Role-based access: who sees what"),
]

# Punch-ins on the recording: (root_t, cx, cy, zoom, dur). Source px (1920x1080). zoom 1 = whole screen.
CAM = [
    (12.3, 1300, 400, 1.55, 0.6), (15.0, 960, 540, 1, 0.45),
    (17.9, 1060, 330, 1.55, 0.6), (20.4, 960, 540, 1, 0.5),
    (23.0, 1530, 540, 1.8, 0.6), (25.8, 960, 540, 1, 0.45),
    (29.5, 900, 400, 1.5, 0.6), (31.9, 1500, 420, 1.5, 0.7), (34.0, 960, 540, 1, 0.45),
    (37.4, 1070, 660, 1.6, 0.6), (41.9, 1070, 900, 1.6, 0.6), (45.3, 960, 540, 1, 0.45),
    (46.6, 620, 600, 1.5, 0.6), (49.4, 1200, 600, 1.5, 0.6), (52.4, 760, 714, 1.9, 0.5),
    (54.7, 1376, 600, 1.6, 0.6), (57.1, 960, 540, 1, 0.45),
    (59.3, 1070, 280, 1.6, 0.6), (61.0, 830, 990, 1.6, 0.6), (62.6, 960, 540, 1, 0.45),
    (63.9, 420, 400, 1.7, 0.6), (66.6, 960, 540, 1, 0.45), (67.5, 1520, 380, 1.6, 0.6), (69.3, 960, 540, 1, 0.45),
    (71.8, 1650, 560, 1.6, 0.6), (74.5, 960, 540, 1, 0.45),
    (75.8, 1500, 420, 1.6, 0.6), (79.4, 960, 540, 1, 0.5),
    (84.0, 1000, 300, 1.5, 0.6), (86.4, 960, 540, 1, 0.45),
    (87.8, 1510, 340, 1.7, 0.6), (90.7, 960, 540, 1, 0.45),
    (92.0, 1250, 320, 1.5, 0.6), (94.1, 960, 540, 1, 0.45),
]

# Stat cards in empty parts of the screen: (id, root_start, root_end, label, value, sub)
CARDS = [
    ("fleetcard", 27.0, 29.35, "Total fleet", "7 vehicles", "206,100 km covered"),
    ("billcard", 80.0, 83.3, "Total outstanding", "₹56,40,990", "across 3 customers"),
    ("fuelcard", 88.4, 91.2, "Every expense claim", "Checked before it's paid", "Approved · Under review · Rejected"),
]

WIN_X, WIN_Y, WIN_W, WIN_H = 160, 128, 1600, 900
S0 = WIN_W / 1920.0


def cam_state(cx, cy, z):
    s = S0 * z
    x = WIN_W / 2 - cx * s
    y = WIN_H / 2 - cy * s
    x = min(0.0, max(WIN_W - 1920 * s, x))
    y = min(0.0, max(WIN_H - 1080 * s, y))
    return round(x, 2), round(y, 2), round(s, 5)


def words(text, cls="w"):
    return " ".join(f'<span class="{cls}">{w}</span>' for w in text.split(" "))


def r(x):
    return round(x, 3)


# ---------------------------------------------------------------- demo.html
def build_demo():
    off = HOOK_END
    dur = DEMO_END - HOOK_END
    vids, chs, subs, cards, js = [], [], [], [], []

    for i, (cid, num, title, a, b, ms, rate) in enumerate(CHAPTERS):
        vids.append(
            f'        <video id="dm-v-{cid}" class="clip rec" src="assets/recordings/demo.mp4" muted playsinline\n'
            f'          data-start="{r(a-off)}" data-duration="{r(b-a)}" data-media-start="{ms}" data-playback-rate="{rate}" data-track-index="1"></video>'
        )
        chs.append(
            f'    <div id="dm-ch-{cid}" class="clip chapter" data-start="{r(a-off)}" data-duration="{r(b-a)}" data-track-index="2">\n'
            f'      <span class="num">{num}</span><span class="ttl">{title}</span>\n    </div>'
        )
        la = a - off
        js.append(f'    tl.fromTo("#dm-ch-{cid} .num", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.35, ease:"expo.out"}}, {r(la+0.02)});')
        js.append(f'    tl.fromTo("#dm-ch-{cid} .ttl", {{opacity:0, filter:"blur(8px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.2, ease:"power4.out"}}, {r(la+0.06)});')
        if i > 0:  # cut: new screen lands slightly large and settles
            js.append(f'    tl.fromTo("#dm-settle", {{scale:1.035}}, {{scale:1, duration:0.4, ease:"expo.out", immediateRender:false}}, {r(la)});')

    for k, (a, b, text) in enumerate(SUBS):
        sid = f"dm-sub-{k:02d}"
        subs.append(
            f'    <div id="{sid}" class="clip sub" data-start="{r(a-off)}" data-duration="{r(b-a)}" data-track-index="3">{words(text)}</div>'
        )
        js.append(f'    tl.fromTo("#{sid} .w", {{opacity:0, filter:"blur(6px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.14, stagger:0.06, ease:"power2.out"}}, {r(a-off+0.02)});')
        js.append(f'    tl.to("#{sid} .w", {{opacity:0, filter:"blur(5px)", duration:0.16, ease:"power2.in"}}, {r(b-off-0.2)});')

    for (cid, a, b, label, value, sub) in CARDS:
        cards.append(
            f'      <div id="dm-{cid}" class="clip card" data-start="{r(a-off)}" data-duration="{r(b-a)}" data-track-index="4">\n'
            f'        <div class="card-in"><div class="bar"></div><div class="lbl">{label}</div><div class="val">{value}</div><div class="cs">{sub}</div></div>\n      </div>'
        )
        js.append(f'    tl.fromTo("#dm-{cid} .card-in", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.55, ease:"expo.out"}}, {r(a-off+0.02)});')
        js.append(f'    tl.fromTo("#dm-{cid} .val", {{opacity:0, filter:"blur(8px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.2, ease:"power4.out"}}, {r(a-off+0.22)});')
        js.append(f'    tl.to("#dm-{cid} .card-in", {{opacity:0, y:16, duration:0.22, ease:"power3.in"}}, {r(b-off-0.26)});')

    x0, y0, s0 = cam_state(960, 540, 1)
    js.insert(0, '    tl.set("#dm-settle", {scale:1}, 0);')
    js.insert(0, f'    tl.set("#dm-cam", {{x:{x0}, y:{y0}, scale:{s0}}}, 0);')
    for (t, cx, cy, z, d) in CAM:
        x, y, s = cam_state(cx, cy, z)
        js.append(f'    tl.to("#dm-cam", {{x:{x}, y:{y}, scale:{s}, duration:{d}, ease:"power2.inOut"}}, {r(t-off)});')

    # window opens out of the logo, and closes back into it
    sx, sy = 200 / WIN_W, 193 / WIN_H
    rad0 = f"{44/sx:.0f}px {44/sy:.0f}px"
    def RAD(v):
        return ", ".join(f'{c}:"{v}"' for c in ("borderTopLeftRadius", "borderTopRightRadius", "borderBottomLeftRadius", "borderBottomRightRadius"))
    js.append(f'    tl.fromTo("#dm-flood", {{opacity:1}}, {{opacity:0, duration:0.45, ease:"power2.inOut"}}, 0.15);')
    js.append(f'    tl.fromTo("#dm-win", {{scaleX:{sx:.4f}, scaleY:{sy:.4f}, {RAD(rad0)}}}, {{scaleX:1, scaleY:1, {RAD("18px 18px")}, duration:0.7, ease:"power3.inOut"}}, 0);')
    js.append(f'    tl.fromTo("#dm-logofill", {{opacity:1}}, {{opacity:0, duration:0.3, ease:"power2.out"}}, 0.3);')
    js.append(f'    tl.fromTo("#dm-head", {{opacity:0}}, {{opacity:1, duration:0.3, ease:"power2.out"}}, 0.45);')
    t_close = dur - 0.6
    js.append(f'    tl.to("#dm-head", {{opacity:0, duration:0.2, ease:"power2.in"}}, {r(t_close)});')
    js.append(f'    tl.to("#dm-logofill", {{opacity:1, duration:0.3, ease:"power2.in"}}, {r(t_close+0.15)});')
    js.append(f'    tl.to("#dm-win", {{scaleX:{sx:.4f}, scaleY:{sy:.4f}, {RAD(rad0)}, duration:0.55, ease:"power3.inOut"}}, {r(t_close)});')
    js.append(f'    tl.to("#dm-flood", {{opacity:1, duration:0.4, ease:"power2.inOut"}}, {r(t_close+0.15)});')

    html = f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{GROUND}; font-family:'Inter',sans-serif; }}
    #dm-dots {{ position:absolute; inset:0; background-image:radial-gradient(rgba(67,43,56,0.10) 1.4px, transparent 1.6px); background-size:28px 28px; }}
    #dm-flood {{ position:absolute; inset:0; background:radial-gradient(120% 120% at 50% 40%, {PLUM} 0%, {PLUM_D} 75%); z-index:1; }}
    #dm-head {{ position:absolute; left:{WIN_X}px; top:34px; width:{WIN_W}px; height:70px; z-index:3; }}
    .chapter {{ position:absolute; left:0; top:0; height:70px; display:flex; align-items:center; gap:18px; }}
    .chapter .num {{ font-family:'JetBrains Mono',monospace; font-weight:700; font-size:30px; color:#fff; background:{PLUM}; border-radius:10px; padding:6px 12px; }}
    .chapter .ttl {{ font-weight:800; font-size:44px; letter-spacing:-0.02em; color:{INK}; }}
    .sub {{ position:absolute; right:0; top:0; height:70px; display:flex; align-items:center; justify-content:flex-end; gap:10px; font-weight:600; font-size:32px; color:{MUTED}; white-space:nowrap; }}
    #dm-win {{ position:absolute; left:{WIN_X}px; top:{WIN_Y}px; width:{WIN_W}px; height:{WIN_H}px; border-radius:18px; overflow:hidden; background:#fff; transform-origin:50% 45.33%;
              box-shadow:0 0 0 1.5px #dfd9e6, 0 28px 70px rgba(43,27,36,0.22); z-index:2; }}
    #dm-settle {{ position:absolute; inset:0; transform-origin:50% 50%; }}
    #dm-cam {{ position:absolute; left:0; top:0; width:1920px; height:1080px; transform-origin:0 0; }}
    .rec {{ position:absolute; left:0; top:0; width:1920px; height:1080px; object-fit:cover; }}
    #dm-logofill {{ position:absolute; inset:0; background:{LOGO}; z-index:6; }}
    .card {{ position:absolute; right:44px; bottom:44px; width:520px; height:210px; z-index:5; }}
    .card-in {{ position:absolute; inset:0; background:#fff; border-radius:18px; padding:26px 32px 26px 40px; opacity:0;
               box-shadow:0 0 0 1.5px #e6e0ea, 0 24px 60px rgba(43,27,36,0.18); overflow:hidden; }}
    .card .bar {{ position:absolute; left:0; top:0; bottom:0; width:8px; background:{AMBER}; }}
    .card .lbl {{ font-size:28px; font-weight:600; color:{MUTED}; }}
    .card .val {{ font-size:50px; font-weight:800; color:{INK}; letter-spacing:-0.02em; margin-top:6px; white-space:nowrap; }}
    .card .cs {{ font-size:28px; font-weight:500; color:{MUTED}; margin-top:6px; white-space:nowrap; }}
    #dm-fuelcard .val {{ font-size:40px; }}
  </style>
  <div id="root" data-composition-id="demo" data-width="1920" data-height="1080">
    <div id="dm-dots"></div>
    <div id="dm-head">
{chr(10).join(chs)}
{chr(10).join(subs)}
    </div>
    <div id="dm-win">
      <div id="dm-settle">
      <div id="dm-cam">
{chr(10).join(vids)}
      </div>
      </div>
{chr(10).join(cards)}
      <div id="dm-logofill"></div>
    </div>
    <div id="dm-flood"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
    window.__timelines["demo"] = tl;
  </script>
</template>
'''
    open(os.path.join(COMP, "demo.html"), "w", encoding="utf-8").write(html)


# ---------------------------------------------------------------- hook.html
# chips: (id, appear_t, x, y, kind, line1, line2)   kind: data | call | chat | sheet
CHIPS = [
    ("c1", 0.0, 330, 250, "data", "MH-02-CD-5678", "Truck · Available"),
    ("c2", 2.30, 1560, 300, "data", "DL-04-EF-9012", "Truck · On trip"),
    ("c3", 0.0, 300, 790, "data", "Manoj Tiwari", "Licence expired"),
    ("c4", 3.02, 1560, 760, "data", "Happy", "Driver · On trip"),
    ("c5", 3.80, 700, 160, "data", "Receipt · ₹500", "Tyre puncture"),
    ("c6", 4.68, 1230, 900, "data", "INV-0004 · Unpaid", "₹16,85,197"),
    ("c7", 4.90, 720, 920, "data", "INV-0001", "Partially paid"),
    ("c8", 5.96, 1260, 150, "call", "Incoming call", "Driver · 3rd today"),
    ("c9", 7.02, 120, 640, "chat", "“Where is the truck?”", "Chat · 14 unread"),
    ("c10", 7.64, 1440, 640, "sheet", "trips_final_v3.xlsx", "Spreadsheet"),
]
WORDS1 = [("Trucks", 2.12), ("Drivers", 3.02), ("Fuel slips", 3.8), ("Unpaid bills", 4.68)]
WORDS2 = [("Calls", 5.96), ("Chats", 7.02), ("Spreadsheets", 7.64)]


def build_hook():
    chips_html, js = [], []
    for (cid, t, x, y, kind, l1, l2) in CHIPS:
        icon = {"data": "", "call": '<span class="ico call"></span>', "chat": '<span class="ico chat"></span>', "sheet": '<span class="ico sheet"></span>'}[kind]
        chips_html.append(
            f'    <div id="hk-{cid}" class="chip {kind}" style="left:{x}px; top:{y}px;"><div class="chip-in">{icon}<div><div class="l1">{l1}</div><div class="l2">{l2}</div></div></div></div>'
        )
        if t > 0:
            js.append(f'    tl.fromTo("#hk-{cid} .chip-in", {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.45, ease:"back.out(1.6)"}}, {t});')
        # juggling: each chip bobs on its own phase (the chaos), deterministic
        js.append(f'    tl.fromTo("#hk-{cid}", {{y:0}}, {{y:{-14 if int(cid[1:])%2 else 14}, duration:0.9, ease:"sine.inOut", yoyo:true, repeat:{int((8.84-t)/0.9)}}}, {t});')
        # all of it pulled into one place
        dx, dy = 960 - x - 140, 540 - y - 40
        js.append(f'    tl.to("#hk-{cid} .chip-in", {{x:{dx}, y:{dy}, scale:0.2, opacity:0, duration:0.55, ease:"power3.in"}}, {8.84 + (int(cid[1:]) % 4) * 0.04:.2f});')

    w1 = " ".join(f'<span class="big" id="hk-w1-{i}">{w}</span>' for i, (w, _) in enumerate(WORDS1))
    w2 = " ".join(f'<span class="big" id="hk-w2-{i}">{w}</span>' for i, (w, _) in enumerate(WORDS2))
    for i, (w, t) in enumerate(WORDS1):
        js.append(f'    tl.fromTo("#hk-w1-{i}", {{opacity:0, filter:"blur(10px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.16, ease:"power4.out"}}, {t});')
    js.append('    tl.to("#hk-line1 .big", {opacity:0, filter:"blur(8px)", duration:0.2, stagger:0.04, ease:"power2.in"}, 5.45);')
    for i, (w, t) in enumerate(WORDS2):
        js.append(f'    tl.fromTo("#hk-w2-{i}", {{opacity:0, filter:"blur(10px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.16, ease:"power4.out"}}, {t});')
    js.append('    tl.to("#hk-line2 .big", {opacity:0, filter:"blur(8px)", duration:0.2, stagger:0.04, ease:"power2.in"}, 8.7);')
    js.append('    tl.to("#hk-eyebrow", {opacity:0, duration:0.2}, 8.6);')
    # logo lands, wordmark wipes in, line
    js.append('    tl.fromTo("#hk-logo", {scale:0, rotation:-12}, {scale:1, rotation:0, duration:0.6, ease:"back.out(1.5)"}, 9.0);')
    js.append('    tl.fromTo("#hk-lockup", {x:0}, {x:-190, duration:0.55, ease:"expo.out"}, 9.4);')
    js.append('    tl.fromTo("#hk-word", {clipPath:"inset(0 100% 0 0)"}, {clipPath:"inset(0 0% 0 0)", duration:0.55, ease:"expo.out"}, 9.45);')
    js.append('    tl.fromTo("#hk-tag .w", {opacity:0, filter:"blur(6px)"}, {opacity:1, filter:"blur(0px)", duration:0.14, stagger:0.08, ease:"power2.out"}, 9.6);')
    js.append('    tl.to(["#hk-word", "#hk-tag"], {opacity:0, duration:0.15, ease:"power2.in"}, 11.05);')
    js.append('    tl.to("#hk-lockup", {x:0, duration:0.3, ease:"power3.inOut"}, 11.08);')

    html = f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; font-family:'Inter',sans-serif;
            background:radial-gradient(120% 120% at 50% 40%, {PLUM} 0%, {PLUM_D} 75%); }}
    #hk-eyebrow {{ position:absolute; left:0; right:0; top:388px; text-align:center; font-size:30px; font-weight:600; color:rgba(255,255,255,0.62); letter-spacing:0.02em; }}
    .line {{ position:absolute; left:0; right:0; top:460px; text-align:center; white-space:nowrap; }}
    .big {{ display:inline-block; font-size:92px; font-weight:800; letter-spacing:-0.03em; color:#fff; margin:0 18px; }}
    #hk-w1-3, #hk-w2-2 {{ color:{AMBER}; }}
    .chip {{ position:absolute; width:300px; height:84px; }}
    .chip-in {{ display:flex; align-items:center; gap:14px; padding:14px 20px; border-radius:16px; background:rgba(255,255,255,0.96);
               box-shadow:0 18px 40px rgba(0,0,0,0.28); width:max-content; }}
    .chip .l1 {{ font-family:'JetBrains Mono',monospace; font-weight:700; font-size:30px; color:{INK}; white-space:nowrap; }}
    .chip .l2 {{ font-size:28px; font-weight:600; color:{MUTED}; margin-top:2px; white-space:nowrap; }}
    .chip.chat .l1, .chip.call .l1 {{ font-family:'Inter',sans-serif; }}
    .ico {{ width:40px; height:40px; border-radius:12px; flex:none; }}
    .ico.call {{ background:#22a06b; }}
    .ico.chat {{ background:#25a2e0; border-radius:20px 20px 20px 4px; }}
    .ico.sheet {{ background:linear-gradient(#1f8f4e,#1f8f4e) 0 13px/100% 2px no-repeat, linear-gradient(#1f8f4e,#1f8f4e) 0 26px/100% 2px no-repeat,
                 linear-gradient(#1f8f4e,#1f8f4e) 19px 0/2px 100% no-repeat, #d6f2e1; border:2px solid #1f8f4e; }}
    #hk-lockup {{ position:absolute; left:860px; top:440px; width:200px; height:200px; }}
    #hk-logo {{ position:absolute; left:0; top:0; width:200px; height:193px; }}
    #hk-word {{ position:absolute; left:236px; top:28px; font-size:104px; font-weight:800; letter-spacing:-0.03em; color:#fff; white-space:nowrap; }}
    #hk-tag {{ position:absolute; left:240px; top:150px; font-size:34px; font-weight:600; color:rgba(255,255,255,0.75); white-space:nowrap; }}
  </style>
  <div id="root" data-composition-id="hook" data-width="1920" data-height="1080">
    <div id="hk-eyebrow">One transport business. Too many moving parts.</div>
    <div id="hk-line1" class="line">{w1}</div>
    <div id="hk-line2" class="line">{w2}</div>
{chr(10).join(chips_html)}
    <div id="hk-lockup" data-layout-allow-overflow>
      <img id="hk-logo" src="assets/images/veyora-logo.png" alt="Veyora" />
      <div id="hk-word">Veyora</div>
      <div id="hk-tag">{words("All of it. One place.")}</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
    window.__timelines["hook"] = tl;
  </script>
</template>
'''
    open(os.path.join(COMP, "hook.html"), "w", encoding="utf-8").write(html)


# ---------------------------------------------------------------- endcard.html
def build_end():
    off = DEMO_END
    tag = [("Run", 96.28), ("your", 96.4), ("fleet,", 96.62), ("not", 97.34), ("your", 97.54), ("spreadsheets.", 97.74)]
    spans = " ".join(f'<span class="w" id="ec-t{i}">{w}</span>' for i, (w, _) in enumerate(tag))
    js = []
    js.append('    tl.fromTo("#ec-lockup", {x:0}, {x:-200, duration:0.6, ease:"expo.out"}, 0.15);')
    js.append('    tl.fromTo("#ec-word", {clipPath:"inset(0 100% 0 0)"}, {clipPath:"inset(0 0% 0 0)", duration:0.6, ease:"expo.out"}, 0.2);')
    for i, (w, t) in enumerate(tag):
        js.append(f'    tl.fromTo("#ec-t{i}", {{opacity:0, filter:"blur(6px)"}}, {{opacity:1, filter:"blur(0px)", duration:0.14, ease:"power2.out"}}, {r(t-off)});')
    js.append('    tl.fromTo("#ec-url", {opacity:0, y:20}, {opacity:1, y:0, duration:0.5, ease:"expo.out"}, 2.7);')
    html = f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; font-family:'Inter',sans-serif;
            background:radial-gradient(120% 120% at 50% 40%, {PLUM} 0%, {PLUM_D} 75%); }}
    #ec-lockup {{ position:absolute; left:860px; top:440px; width:200px; height:200px; }}
    #ec-logo {{ position:absolute; left:0; top:0; width:200px; height:193px; }}
    #ec-word {{ position:absolute; left:236px; top:36px; font-size:112px; font-weight:800; letter-spacing:-0.03em; color:#fff; white-space:nowrap; }}
    #ec-tag {{ position:absolute; left:0; right:0; top:700px; text-align:center; font-size:48px; font-weight:700; color:#fff; letter-spacing:-0.01em; }}
    #ec-tag .w {{ display:inline-block; margin:0 6px; }}
    #ec-t2 {{ color:{AMBER}; }}
    #ec-url {{ position:absolute; left:0; right:0; top:820px; text-align:center; }}
    #ec-url span {{ display:inline-block; font-family:'JetBrains Mono',monospace; font-weight:700; font-size:34px; color:{PLUM_D};
                   background:{AMBER}; border-radius:999px; padding:14px 34px; }}
  </style>
  <div id="root" data-composition-id="endcard" data-width="1920" data-height="1080">
    <div id="ec-lockup" data-layout-allow-overflow>
      <img id="ec-logo" src="assets/images/veyora-logo.png" alt="Veyora" />
      <div id="ec-word">Veyora</div>
    </div>
    <div id="ec-tag">{spans}</div>
    <div id="ec-url"><span>veyora-ai.me</span></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
    window.__timelines["endcard"] = tl;
  </script>
</template>
'''
    open(os.path.join(COMP, "endcard.html"), "w", encoding="utf-8").write(html)


# ---------------------------------------------------------------- index.html
SFX = [
    # (id, file, t, vol)
    ("sx-t1", "sfx-tick-a.wav", 2.12, 0.45), ("sx-t2", "sfx-tick-b.wav", 3.02, 0.45),
    ("sx-t3", "sfx-tick-c.wav", 3.80, 0.45), ("sx-t4", "sfx-tick-a.wav", 4.68, 0.45),
    ("sx-t5", "sfx-pop-land.wav", 5.96, 0.4), ("sx-t6", "sfx-pop-land.wav", 7.02, 0.4), ("sx-t7", "sfx-pop-land.wav", 7.64, 0.4),
    ("sx-suck", "sfx-whoosh-swap.wav", 8.4, 0.5), ("sx-logo", "sfx-impact.wav", 9.05, 0.55),
    ("sx-open", "sfx-whoosh-in.wav", 11.35, 0.5),
    ("sx-close", "sfx-whoosh-soft.mp3", 94.55, 0.45), ("sx-chime", "sfx-chime-soft.mp3", 97.9, 0.5),
]


SFX_DUR = {"sfx-chime-soft.mp3":0.72,"sfx-click.wav":0.37,"sfx-confirm.wav":0.53,"sfx-impact.wav":0.42,"sfx-pop-land.wav":0.28,
  "sfx-tick-a.wav":0.17,"sfx-tick-b.wav":0.17,"sfx-tick-c.wav":0.18,"sfx-whoosh-in.wav":0.44,"sfx-whoosh-soft.mp3":1.0,"sfx-whoosh-swap.wav":0.64}


def build_index():
    cuts = [c[3] for c in CHAPTERS[1:]]
    sfx = list(SFX) + [(f"sx-cut{i}", "sfx-click.wav", round(t - 0.05, 2), 0.28) for i, t in enumerate(cuts)]
    audio = "\n".join(
        f'      <audio id="{i}" src="assets/sfx/{f}" data-start="{t}" data-duration="{SFX_DUR[f]}" data-track-index="5" data-volume="{v}"></audio>' for (i, f, t, v) in sfx
    )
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
      <div id="hook" class="clip" data-composition-id="hook" data-composition-src="compositions/hook.html"
        data-start="0" data-duration="{HOOK_END}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1;"></div>
      <div id="demo" class="clip" data-composition-id="demo" data-composition-src="compositions/demo.html"
        data-start="{HOOK_END}" data-duration="{r(DEMO_END-HOOK_END)}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1;"></div>
      <div id="endcard" class="clip" data-composition-id="endcard" data-composition-src="compositions/endcard.html"
        data-start="{DEMO_END}" data-duration="{r(TOTAL-DEMO_END)}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1;"></div>

      <audio id="vo" src="assets/voiceovers/vo_norm.wav" data-start="0" data-duration="98.5" data-track-index="2" data-volume="1"></audio>
      <audio id="bgm" src="assets/audio/bgm.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="0.13" data-fade-in="0.5" data-fade-out="3"></audio>
{audio}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
    open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(html)


if __name__ == "__main__":
    os.makedirs(COMP, exist_ok=True)
    build_hook(); build_demo(); build_end(); build_index()
    print("built")
