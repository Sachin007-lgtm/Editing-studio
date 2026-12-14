"""Builds seg-03-reset (Act III · The Reset). Frame C. Run:  python build.py
All times below are ABSOLUTE segment-local VO times; '@t' tokens in JS are converted to scene-local.
This file also writes clips_manifest.json (then run tools/cut_clips.py on it)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import frame_a, write_index  # noqa: E402
from pff_parts import CSS, box, make_V, quote_card  # noqa: E402

DUR = 420.27
TEAL = "#00A19B"
CROPS = {"75g-CHdWTTQ": "1742:980:89:100", "FxOsiO6o4Wg": "1440:810:240:100",
         "4KHDeTmaW3U": "1440:810:240:100", "I6RfOY_7leA": "1440:810:400:100"}

# (id, src, src_in, a, b[, crop])
CL = [
    ("c01_grid", "FxOsiO6o4Wg", 17.3, 0.0, 3.2), ("c02_pitlane", "75g-CHdWTTQ", 563.2, 3.2, 6.6),
    ("c03_onboard", "75g-CHdWTTQ", 567.2, 6.6, 10.0), ("c04_rear", "75g-CHdWTTQ", 575.2, 10.0, 13.3),
    ("c05_onboard2", "75g-CHdWTTQ", 595.2, 13.3, 16.6),
    ("c06_onboard3", "75g-CHdWTTQ", 603.2, 56.1, 60.0), ("c07_helmet", "FxOsiO6o4Wg", 14.3, 60.0, 64.0),
    ("c08_pitwall", "75g-CHdWTTQ", 559.2, 64.0, 68.4), ("c09_cap", "75g-CHdWTTQ", 655.2, 68.4, 71.9),
    ("c10_car", "75g-CHdWTTQ", 615.2, 71.9, 74.9), ("c11_car2", "75g-CHdWTTQ", 619.2, 74.9, 77.0),
    ("c12_carfront", "75g-CHdWTTQ", 639.2, 86.4, 90.0), ("c14_crowd", "75g-CHdWTTQ", 647.2, 90.0, 93.5),
    ("c15_chn_track", "4KHDeTmaW3U", 551.3, 93.5, 97.2), ("c16_chn_car", "4KHDeTmaW3U", 563.3, 97.2, 101.5),
    ("c17_chn_straight", "4KHDeTmaW3U", 545.3, 101.5, 103.7),
    ("c18_chn_out", "4KHDeTmaW3U", 611.3, 111.3, 113.7), ("c19_chn_fist", "4KHDeTmaW3U", 614.3, 113.7, 118.0),
    ("c20_chn_hug", "4KHDeTmaW3U", 620.3, 118.0, 122.0), ("c21_chn_wave", "4KHDeTmaW3U", 626.3, 122.0, 126.2),
    ("c22_suzuka", "75g-CHdWTTQ", 611.2, 126.2, 129.2),
    ("c23_jpn_car", "75g-CHdWTTQ", 635.2, 142.0, 144.1), ("c24_jpn_hug", "75g-CHdWTTQ", 651.2, 144.1, 147.8),
    ("c25_jpn_champ", "75g-CHdWTTQ", 659.2, 147.8, 150.0), ("c26_jpn_flag", "75g-CHdWTTQ", 663.2, 150.0, 152.3),
    ("c27_mia_onb", "75g-CHdWTTQ", 583.2, 152.3, 157.0), ("c28_mia_fist", "75g-CHdWTTQ", 587.2, 157.0, 159.2),
    ("c29_mia_car", "75g-CHdWTTQ", 591.2, 159.2, 162.5),
    ("c30_can_car", "75g-CHdWTTQ", 671.2, 166.7, 169.9), ("c31_can_track", "75g-CHdWTTQ", 675.2, 169.9, 173.8),
    ("c32_can_team", "75g-CHdWTTQ", 691.2, 173.8, 178.0),
    ("c33_mon_aerial", "75g-CHdWTTQ", 719.2, 178.0, 181.0), ("c34_mon_onb", "75g-CHdWTTQ", 731.2, 181.0, 184.1),
    ("c35_mon_onb2", "75g-CHdWTTQ", 739.2, 184.1, 187.2), ("c36_mon_car", "75g-CHdWTTQ", 759.2, 187.2, 190.3),
    ("c37_mon_pool", "75g-CHdWTTQ", 771.2, 190.3, 193.4),
    ("c38_straight", "75g-CHdWTTQ", 699.2, 196.1, 200.0), ("c39_car_sf", "75g-CHdWTTQ", 711.2, 200.0, 202.5),
    ("c40_thumbs", "75g-CHdWTTQ", 715.2, 202.5, 207.0), ("c41_walk", "75g-CHdWTTQ", 747.2, 207.0, 210.1),
    ("c42_purple", "FxOsiO6o4Wg", 410.3, 210.1, 213.7), ("c43_engineers", "75g-CHdWTTQ", 703.2, 213.7, 215.7),
    ("c44_merc_close", "4KHDeTmaW3U", 161.3, 215.7, 217.4), ("c45_gbr_aerial", "75g-CHdWTTQ", 755.2, 217.4, 221.6),
    ("c46_onb4", "75g-CHdWTTQ", 875.2, 221.6, 224.6), ("c47_onb_wheel", "FxOsiO6o4Wg", 395.3, 224.6, 228.9),
    ("c48_helmet3", "75g-CHdWTTQ", 683.2, 228.9, 230.8),
    ("c49_bel_start", "I6RfOY_7leA", 8.3, 239.3, 242.5), ("c50_bel_rus", "I6RfOY_7leA", 68.3, 242.5, 244.3, "1440:810:280:110"),
    ("c51_bel_champ", "I6RfOY_7leA", 464.3, 244.3, 246.4), ("c52_merc_close2", "4KHDeTmaW3U", 158.3, 246.4, 251.0),
    ("c53_pit_man", "75g-CHdWTTQ", 627.2, 251.0, 252.7), ("c54_helmet4", "75g-CHdWTTQ", 763.2, 252.7, 256.3),
    ("c55_frecce", "75g-CHdWTTQ", 787.2, 256.3, 258.0), ("c56_banking", "75g-CHdWTTQ", 799.2, 258.0, 260.6),
    ("c57_crash24", "75g-CHdWTTQ", 263.2, 260.6, 264.2),
    ("c58_lights", "FxOsiO6o4Wg", 23.3, 264.2, 267.3), ("c59_start_onb", "FxOsiO6o4Wg", 29.3, 267.3, 270.2),
    ("c60_lec_crash", "FxOsiO6o4Wg", 92.3, 270.2, 273.8), ("c61_restart", "FxOsiO6o4Wg", 116.3, 273.8, 278.4),
    ("c62_climb", "FxOsiO6o4Wg", 119.3, 278.4, 283.0), ("c63_climb2", "FxOsiO6o4Wg", 182.3, 283.0, 285.0),
    ("c64_twomercs", "FxOsiO6o4Wg", 245.3, 285.0, 288.9), ("c65_twomercs2", "FxOsiO6o4Wg", 254.3, 288.9, 291.2),
    ("c66_vsc", "FxOsiO6o4Wg", 314.3, 302.3, 305.4), ("c67_pit", "FxOsiO6o4Wg", 332.3, 305.4, 307.7),
    ("c68_twomercs3", "FxOsiO6o4Wg", 308.3, 307.7, 309.3),
    ("c69_lap49", "FxOsiO6o4Wg", 422.3, 315.0, 317.5), ("c70_dive", "FxOsiO6o4Wg", 425.3, 317.5, 319.9),
    ("c71_gravel", "FxOsiO6o4Wg", 450.6, 319.9, 321.8), ("c72_rejoin", "FxOsiO6o4Wg", 458.3, 321.8, 323.0),
    ("c73_pass", "FxOsiO6o4Wg", 479.3, 323.0, 326.8), ("c74_lead", "FxOsiO6o4Wg", 491.3, 326.8, 328.4),
    ("c75_flag", "FxOsiO6o4Wg", 509.3, 328.4, 331.2),
    ("c76_armsup", "FxOsiO6o4Wg", 563.3, 331.2, 336.1), ("c77_podium", "FxOsiO6o4Wg", 605.3, 336.1, 339.7),
    ("c78_hug", "FxOsiO6o4Wg", 572.3, 339.7, 343.1), ("c79_flares", "75g-CHdWTTQ", 863.2, 343.1, 347.0),
    ("c80_champagne", "FxOsiO6o4Wg", 608.3, 347.0, 351.9),
    ("c81_madrid", "75g-CHdWTTQ", 871.2, 360.3, 363.5), ("c82_esp_helmet", "75g-CHdWTTQ", 883.2, 363.5, 367.2),
    ("c83_baku", "75g-CHdWTTQ", 879.2, 367.2, 370.5), ("c84_baku_onb", "75g-CHdWTTQ", 887.2, 370.5, 373.5),
    ("c85_cars", "75g-CHdWTTQ", 895.2, 373.5, 377.5), ("c86_lights2", "75g-CHdWTTQ", 891.2, 377.5, 380.2),
    ("c87_sgp", "75g-CHdWTTQ", 907.2, 380.2, 384.0), ("c88_sgp2", "75g-CHdWTTQ", 911.2, 384.0, 388.8),
    ("c89_austin", "75g-CHdWTTQ", 915.2, 394.0, 397.1), ("c90_garage", "4KHDeTmaW3U", 554.3, 397.1, 400.5),
    ("c91_hug2", "4KHDeTmaW3U", 623.3, 400.5, 402.4),
    ("c92_helmet_dark", "75g-CHdWTTQ", 899.2, 413.6, 417.3), ("c93_cockpit", "FxOsiO6o4Wg", 545.3, 417.3, DUR),
]
manifest = {"note": "seg-03 local slots (generated by build.py)", "clips": [
    {"id": c[0], "src": c[1], "src_in": c[2], "slot": [c[3], c[4]], "crop": c[5] if len(c) > 5 else CROPS[c[1]]} for c in CL]}
for c in CL:
    assert c[4] - c[3] <= 5.0 + 1e-6, c[0]
(ROOT / "clips_manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
CLIPS = {c["id"]: c for c in manifest["clips"]}
V = make_V(CLIPS)
SCENES = []


def scene(cid, s0, s1, body, js, css=""):
    vids = "".join(V(k, s0) for k, c in CLIPS.items() if s0 - 1e-6 <= c["slot"][0] < s1 - 1e-6)
    js = re.sub(r"@([\d.]+)", lambda m: str(round(float(m.group(1)) - s0, 3)), js)
    SCENES.append((cid, s0, round(s1 - s0, 3), CSS + EXTRA_CSS + css, vids + body, js))


def seq(*items):
    """items: (selector, t_in, t_out or None). Rise in, fade out just before t_out."""
    out = []
    for sel, a, b in items:
        out.append(f'  rise("{sel}", @{a}, 30);')
        if b is not None:
            out.append(f'  out("{sel}", @{round(b - 0.14, 3)}, 0.12);')
    return "\n".join(out)


def card(cid, a, b, inner, z=8):
    """Full-frame grid card shown from a to b (absolute). Returns (html, js)."""
    return (f'<div class="gridbg" id="{cid}" style="opacity:0; z-index:{z};"><div id="{cid}_i" style="position:absolute; inset:0; transform-origin:30% 50%;">{inner}</div></div>',
            f'  tl.set("#{cid}", {{ opacity: 1 }}, @{a}); tl.set("#{cid}", {{ opacity: 0 }}, @{b});'
            f' tl.fromTo("#{cid}_i", {{ scale: 1 }}, {{ scale: 1.035, duration: {round(b - a, 3)}, ease: "none" }}, @{a});')


def tbox(bid, k, v, s=""):
    return box(bid, k, v, s, accent=TEAL).replace('<div class="k">', f'<div class="k" style="color:{TEAL};">', 1)


EXTRA_CSS = """
.row { position:absolute; left:640px; display:flex; align-items:center; gap:26px; opacity:0; }
.row .tag { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.22em; padding:8px 16px; color:#0A0A08; }
.row .tx { font-family:"Bebas Neue"; font-size:64px; color:#ECE4CC; line-height:1; }
.sq { width:150px; height:150px; display:flex; align-items:center; justify-content:center; font-family:"Bebas Neue"; font-size:84px; }
.cap { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.24em; text-transform:uppercase; }
.chk { display:flex; align-items:center; gap:22px; font-family:"Bebas Neue"; font-size:74px; color:#ECE4CC; opacity:0; line-height:1.05; }
.chk i { font-style:normal; width:54px; height:54px; border:3px solid #FCCE20; display:flex; align-items:center; justify-content:center; font-size:48px; color:#0A0A08; background:#FCCE20; }
"""

# =========================================================== title 0-16.6
scene("a3-title", 0, 16.6, f"""
<div class="ov" id="dim" style="background:rgba(10,10,8,.6); z-index:5;"></div>
<div class="ov" style="z-index:6;">
  <div id="tt" style="position:absolute; left:96px; top:330px;">
    <div class="lab gold" style="font-size:30px; letter-spacing:.5em;">ACT III</div>
    <div id="hl" style="width:520px; height:2px; background:#FCCE20; margin:22px 0 18px;"></div>
    <div class="bebas" style="font-size:230px;">THE RESET</div>
  </div>
  <div class="scrim" id="sc" style="opacity:0;"></div>
  {box("t1", "Formula 1 · 2026", "A NEW RULEBOOK")}
  {box("t2", "New engines", "ALMOST 50% ELECTRIC", "Nearly half the power comes from a battery")}
  {tbox("t3", "Active aerodynamics", "WINGS THAT MOVE", "Open on the straights · closed for the corners")}
</div>""", """
  tl.set("#tt", { opacity: 0 }, 0);  /* title now shown by the giant-word reveal */ wipe("#hl", 0.35, 0.7);
  out("#tt", 2.8, 0.3); tl.to("#dim", { opacity: 0, duration: 0.3 }, 3.0); tl.to("#sc", { opacity: 1, duration: 0.3 }, 3.0);
""" + seq(("#t1", 3.1, 7.4), ("#t2", 7.5, 11.5), ("#t3", 11.6, None)))

# =========================================================== rules diagram 16.6-56.1
TRACK = ("M 360 760 L 1160 760 C 1300 760 1340 640 1240 590 L 980 470 C 900 430 940 330 1040 330 L 1300 330 "
         "C 1440 330 1460 190 1320 190 L 520 190 C 380 190 330 300 420 380 L 560 500 C 620 560 560 620 470 620 "
         "C 360 620 280 760 360 760 Z")
rows = [("r1", 330, TEAL, "HARVEST", 'UNDER BRAKING <span id="r1b" style="opacity:0;">· LIFTING OFF EARLY</span>'),
        ("r2", 470, "#ECE4CC", "THE COST", 'LIFTING OFF <span class="gold">CLOSES THE WINGS</span>'),
        ("r3", 610, "#FCCE20", "SPEND", "BOOST · WHENEVER HE CHOOSES"),
        ("r4", 750, "#FCCE20", "OVERTAKE MODE", "WITHIN 1 SECOND → EXTRA ENERGY")]
rows_html = "".join(f'<div class="row" id="{i}" style="top:{y}px;"><div class="tag" style="background:{c};">{t}</div><div class="tx">{x}</div></div>' for i, y, c, t, x in rows)
scene("a3-rules", 16.6, 56.1, f"""
<div class="gridbg"></div>
<div id="pA">
  <div class="htitle" id="ha"><div class="k">2026 RULES · IN SIMPLE TERMS</div><div class="t">THE ENERGY BUDGET</div></div>
  <div style="position:absolute; left:200px; top:330px; width:240px; height:520px; border:3px solid rgba(236,228,204,.7);">
    <div style="position:absolute; left:80px; top:-22px; width:80px; height:16px; background:rgba(236,228,204,.7);"></div>
    <div id="bf" style="position:absolute; left:10px; right:10px; bottom:10px; height:494px; background:{TEAL}; transform-origin:bottom;"></div>
  </div>
  <div id="bl" class="cap" style="position:absolute; left:200px; top:880px; width:240px; text-align:center; color:#ECE4CC; opacity:0;">Refilled every lap</div>
  {rows_html}
</div>
<div id="pB" style="opacity:0;">
  <div class="htitle"><div class="k">OVERTAKE MODE</div><div class="t">IT REPLACED <span class="gold">DRS</span></div></div>
  <svg style="position:absolute; left:120px; top:180px;" width="1500" height="900">
    <path d="{TRACK}" fill="none" stroke="rgba(236,228,204,.22)" stroke-width="14"/>
    <path id="tk" d="{TRACK}" pathLength="1" fill="none" stroke="{TEAL}" stroke-width="14" stroke-dasharray="1" stroke-dashoffset="1"/>
    <path id="drs" d="M 420 760 L 1120 760" pathLength="1" fill="none" stroke="#FCCE20" stroke-width="22" stroke-dasharray="1" stroke-dashoffset="1"/>
  </svg>
  <div id="dl" class="cap gold" style="position:absolute; left:560px; top:868px; opacity:0;">DRS · one fixed zone</div>
  <div id="ol" class="box" style="left:1300px; bottom:520px; border-left-color:{TEAL}; opacity:0;"><div class="k" style="color:{TEAL};">Overtake mode</div><div class="v" style="font-size:70px;">ANYWHERE.<br/>HIS CHOICE.</div></div>
</div>
<div id="pC" style="opacity:0;">
  <div class="htitle"><div class="k">THE RESULT</div><div class="t">EVERY LAP BECOMES <span class="gold">A BUDGET</span></div></div>
  <div style="position:absolute; left:200px; top:520px; width:1500px; height:120px; border:2px solid rgba(236,228,204,.35); display:flex;">
    <div id="g1" style="flex:5; background:{TEAL}; transform-origin:left;"></div>
    <div id="g2" style="flex:6; background:#FCCE20; transform-origin:left;"></div>
    <div id="g3" style="flex:3; background:#ECE4CC; transform-origin:left;"></div>
  </div>
  <div style="position:absolute; left:200px; top:670px; width:1500px; display:flex;">
    <div id="l1" class="cap" style="flex:5; color:{TEAL}; opacity:0;">Harvest here</div>
    <div id="l2" class="cap gold" style="flex:6; opacity:0;">Spend there</div>
    <div id="l3" class="cap" style="flex:3; color:#ECE4CC; opacity:0;">Save some to defend</div>
  </div>
  <div class="cap dim" style="position:absolute; left:200px; top:470px; color:rgba(236,228,204,.6);">One lap →</div>
</div>""", f"""
  rise("#ha", 0.05, 24);
  tl.set("#bf", {{ scaleY: 0.85 }}, 0);
  tl.to("#bf", {{ scaleY: 0.12, duration: 1.0, ease: "power2.in" }}, @18.9);
  tl.to("#bf", {{ scaleY: 0.9, duration: 2.4, ease: "power1.inOut" }}, @20.0);
  tl.to("#bl", {{ opacity: 1, duration: 0.3 }}, @19.0);
  rise("#r1", @22.2, 20); tl.to("#r1b", {{ opacity: 1, duration: 0.3 }}, @24.2);
  rise("#r2", @26.6, 20);
  tl.to("#bf", {{ scaleY: 0.4, backgroundColor: "#FCCE20", duration: 1.8, ease: "power1.in" }}, @30.4);
  rise("#r3", @30.4, 20);
  rise("#r4", @36.2, 20); tl.to("#bf", {{ scaleY: 0.08, duration: 1.2, ease: "power2.in" }}, @37.4);
  tl.to("#pA", {{ opacity: 0, duration: 0.25 }}, @41.55); tl.set("#pB", {{ opacity: 1 }}, @41.8);
  tl.to("#drs", {{ strokeDashoffset: 0, duration: 0.6 }}, @42.0); tl.to("#dl", {{ opacity: 1, duration: 0.3 }}, @42.3);
  tl.to("#drs", {{ opacity: 0.25, duration: 0.3 }}, @43.9);
  tl.to("#tk", {{ strokeDashoffset: 0, duration: 2.2, ease: "power1.inOut" }}, @44.0);
  rise("#ol", @45.4, 20);
  tl.to("#pB", {{ opacity: 0, duration: 0.25 }}, @47.85); tl.set("#pC", {{ opacity: 1 }}, @48.1);
  tl.set(["#g1", "#g2", "#g3"], {{ scaleX: 0 }}, 0);
  tl.to("#g1", {{ scaleX: 1, duration: 0.5 }}, @53.0); tl.to("#l1", {{ opacity: 1, duration: 0.3 }}, @53.1);
  tl.to("#g2", {{ scaleX: 1, duration: 0.5 }}, @54.0); tl.to("#l2", {{ opacity: 1, duration: 0.3 }}, @54.1);
  tl.to("#g3", {{ scaleX: 1, duration: 0.5 }}, @54.9); tl.to("#l3", {{ opacity: 1, duration: 0.3 }}, @55.0);
""")

# =========================================================== why it matters 56.1-83.2
qh, qj = card("qcard", 77.0, 83.2, f"""
  <div style="position:absolute; left:160px; top:300px; width:1500px;">
    <div class="cap gold">The question</div>
    <div id="qq" class="bebas" style="font-size:120px; line-height:.95; margin-top:20px; opacity:0;">IF MERCEDES HAD THE FASTEST CAR,<br/>WHY WASN'T <span style="color:{TEAL};">GEORGE RUSSELL</span><br/>THE CHAMPION?</div>
  </div>""")
scene("a3-why", 56.1, 83.2, f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="w1" class="mid">AT 200 MPH,<br/><span class="gold">WHY DOES IT MATTER?</span></div>
  <div id="w2" class="mid">EVERY DRIVER HAD TO<br/><span class="gold">LEARN TO DRIVE AGAIN.</span></div>
  {box("w3", "Years of experience", "SUDDENLY COUNTED FOR LESS")}
  {tbox("w4", "For a 20-year-old", "AN OPPORTUNITY")}
  {box("w5", "And Mercedes", "BUILT THE FASTEST CAR")}
  <div id="w6" class="mid">WHICH BRINGS US BACK<br/><span class="gold">TO OUR QUESTION.</span></div>
</div>{qh}""", seq(("#w1", 56.2, 59.9), ("#w2", 60.0, 63.9), ("#w3", 64.0, 68.3), ("#w4", 68.4, 71.8),
                  ("#w5", 71.9, 74.8), ("#w6", 74.9, 77.0)) + "\n" + qj + "\n  rise(\"#qq\", @77.2, 30);")

# =========================================================== Melbourne 83.2-93.5
ah, aj = card("art", 83.2, 86.4, f"""
  <div id="artw" style="position:absolute; left:610px; top:110px; width:700px; height:793px; box-shadow:0 30px 80px rgba(0,0,0,.6);">
    <img src="assets/images/art_pf1.png" style="width:700px; height:793px; display:block;"/>
    <div id="hlt" style="position:absolute; left:16px; top:690px; width:660px; height:100px; background:rgba(252,206,32,.28); border-left:6px solid #FCCE20; transform-origin:left;"></div>
  </div>
  <div class="cap" style="position:absolute; left:610px; top:930px; color:rgba(236,228,204,.7);">PlanetF1 · 7 February 2026</div>""")
scene("a3-melb", 83.2, 93.5, ah + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {tbox("m1", "Melbourne · opening race", "RUSSELL WINS")}
  {box("m2", "Antonelli", "P2", "After crashing heavily in practice")}
</div>""", aj + """
  tl.fromTo("#artw", { scale: 1.0 }, { scale: 1.05, duration: 3.2, ease: "none" }, @83.2);
  tl.fromTo("#hlt", { scaleX: 0 }, { scaleX: 1, duration: 0.6 }, @84.0);
""" + seq(("#m1", 86.5, 88.95), ("#m2", 89.0, None)))

# =========================================================== China 93.5-126.2
ages = [("VETTEL · 2008", 21, "rgba(236,228,204,.25)", "#ECE4CC"), ("ANTONELLI · 2026", 19, "#FCCE20", "#FCCE20")]
agebars = "".join(f'<div style="display:flex; align-items:center; gap:30px; margin-bottom:60px;"><div class="cap" style="width:360px; color:{tc};">{n}</div>'
                  f'<div id="ab{i}" style="width:{a * 52}px; height:110px; background:{c}; transform-origin:left; display:flex; align-items:center; justify-content:flex-end; padding-right:22px; font-family:Bebas Neue; font-size:84px; color:{"#0A0A08" if i else "#ECE4CC"};">{a} YRS</div></div>'
                  for i, (n, a, c, tc) in enumerate(ages))
rh, rj = card("rec", 103.7, 111.3, f"""
  <div class="htitle"><div class="k">AGE AT FIRST POLE POSITION</div><div class="t">YOUNGEST POLE-SITTER <span class="gold">IN HISTORY</span></div></div>
  <div style="position:absolute; left:160px; top:440px;">{agebars}</div>
  <div id="rn" class="cap" style="position:absolute; left:160px; top:820px; color:rgba(236,228,204,.7); opacity:0;">Sebastian Vettel's record had stood since 2008</div>""")
scene("a3-china", 93.5, 126.2, rh + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("h1", "China · qualifying", "FIRST POLE")}
  {tbox("h2", "To be fair", "RUSSELL HAD A TECHNICAL PROBLEM")}
  <div id="h3" class="big">A POLE <span class="gold">IS A POLE.</span></div>
  {box("h4", "The next day", "FIRST WIN")}
  {tbox("h5", "Only the second teenager to win a Grand Prix", "AFTER MAX VERSTAPPEN")}
  <div id="h6" style="position:absolute; left:96px; bottom:200px; opacity:0; background:rgba(10,10,8,.78); padding:26px 40px 26px 30px;">
    <div id="hk1" class="chk"><i>✓</i>POLE</div><div id="hk2" class="chk"><i>✓</i>VICTORY</div><div id="hk3" class="chk"><i>✓</i>FASTEST LAP</div>
    <div id="hk4" class="cap gold" style="margin-top:22px; opacity:0;">Youngest driver ever to do all three in one race</div>
  </div>
</div>""", seq(("#h1", 94.9, 97.1), ("#h2", 97.2, 101.4), ("#h3", 101.5, 103.7), ("#h4", 111.3, 113.6), ("#h5", 113.7, 117.9)) + "\n" + rj + """
  tl.fromTo(["#ab0", "#ab1"], { scaleX: 0 }, { scaleX: 1, duration: 0.6, stagger: 0.5, ease: "power3.out" }, @104.4);
  tl.to("#rn", { opacity: 1, duration: 0.3 }, @106.5);
  tl.to("#h6", { opacity: 1, duration: 0.25 }, @118.3);  /* backdrop only once the checklist starts (was dimming #h5) */
  tl.to("#hk1", { opacity: 1, duration: 0.25 }, @118.6); tl.to("#hk2", { opacity: 1, duration: 0.25 }, @120.0);
  tl.to("#hk3", { opacity: 1, duration: 0.25 }, @121.0); tl.to("#hk4", { opacity: 1, duration: 0.3 }, @122.6);
""")

# =========================================================== Japan 126.2-152.3
gh, gj = card("gap", 129.2, 137.9, f"""
  <div class="htitle"><div class="k">SUZUKA · QUALIFYING</div><div class="t">SAME CAR. <span class="gold">THREE TENTHS.</span></div></div>
  <div style="position:absolute; left:160px; top:460px;">
    <div class="cap gold">Antonelli</div>
    <div id="gb1" style="width:1400px; height:90px; background:#FCCE20; margin:14px 0 50px; transform-origin:left;"></div>
    <div class="cap" style="color:{TEAL};">Russell</div>
    <div id="gb2" style="width:1290px; height:90px; background:{TEAL}; margin-top:14px; transform-origin:left;"></div>
  </div>
  <div style="position:absolute; left:1560px; top:440px; width:3px; height:330px; background:#ECE4CC;"></div>
  <div id="gl" class="bebas" style="position:absolute; left:1460px; top:780px; font-size:84px; color:{TEAL}; opacity:0;">+0.3 S</div>
  <div id="gn" class="cap" style="position:absolute; left:160px; top:900px; color:rgba(236,228,204,.7); opacity:0;">Between teammates, that's a big gap</div>""")
QR = "“He did a great job again.”"
rqh, rqj = quote_card("qr", "George Russell · on Antonelli", QR, [("f_russell.jpg", "50% 35%")], 137.9 - 126.2, 142.0 - 126.2, word_at=0.5)
scene("a3-japan", 126.2, 152.3, gh + rqh + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("j1", "Japan", "NO EXCUSES THIS TIME")}
  {box("j2", "The next day", "HE WINS AGAIN")}
  {box("j3", "Youngest ever", "BACK-TO-BACK WINNER")}
  <div id="j4" class="mid">NOW HE LEADS<br/><span class="gold">THE CHAMPIONSHIP.</span></div>
  {tbox("j5", "Another record", "YOUNGEST EVER TO LEAD IT")}
</div>""", seq(("#j1", 126.9, 129.1), ("#j2", 142.0, 144.0), ("#j3", 144.1, 147.7), ("#j4", 147.8, 149.6), ("#j5", 149.7, None)) + "\n" + gj + """
  tl.fromTo(["#gb1", "#gb2"], { scaleX: 0 }, { scaleX: 1, duration: 1.4, ease: "power2.out" }, @129.6);
  tl.to("#gl", { opacity: 1, duration: 0.3 }, @131.2); tl.to("#gn", { opacity: 1, duration: 0.3 }, @134.2);
""" + "\n" + rqj, css=".qtx { top:380px; } .qtx .q { font-size:76px; }")

# =========================================================== Miami 152.3-166.7
pw = "".join(f'<div id="pw{i}" style="display:flex; flex-direction:column; gap:16px; align-items:center; opacity:0;"><div class="cap" style="color:#ECE4CC;">{r}</div>'
             f'<div class="sq" style="background:rgba(236,228,204,.12); border:2px solid rgba(236,228,204,.5); color:#ECE4CC; font-size:56px;">POLE</div>'
             f'<div class="bebas gold" style="font-size:60px;">↓</div><div class="sq" style="background:#FCCE20; color:#0A0A08; font-size:64px;">WIN</div></div>'
             for i, r in enumerate(["CHINA", "JAPAN", "MIAMI"]))
ph, pj = card("pwc", 162.5, 166.7, f"""
  <div class="htitle"><div class="k">A FIRST IN FORMULA 1</div><div class="t">FIRST THREE POLES. <span class="gold">THREE WINS.</span></div></div>
  <div style="position:absolute; left:200px; top:380px; display:flex; gap:110px;">{pw}</div>""")
scene("a3-miami", 152.3, 166.7, ph + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("i1", "Miami · sprint", "PENALTY: DOWN TO P6", "Track limits")}
  <div id="i2" class="mid">THE NEXT DAY,<br/><span class="gold">HE RESPONDS.</span></div>
  <div id="i3" class="big">POLE.</div>
  <div id="i4" class="big gold">WIN.</div>
  {tbox("i5", "Russell", "P4")}
</div>""", seq(("#i1", 153.3, 156.9), ("#i2", 157.0, 159.1), ("#i3", 159.2, 159.85), ("#i4", 159.9, 160.65), ("#i5", 160.7, 162.5)) + "\n" + pj + """
  tl.to(["#pw0", "#pw1", "#pw2"], { opacity: 1, duration: 0.3, stagger: 0.35 }, @162.8);
""")

# =========================================================== Canada 166.7-178
scene("a3-canada", 166.7, 178.0, f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {tbox("k1", "Canada · sprint", "RUSSELL WINS")}
  {tbox("k2", "Grand Prix", "RUSSELL RETIRES", "Power unit problem")}
  {box("k3", "Canada", "ANTONELLI WINS AGAIN")}
  <div id="k4" style="position:absolute; left:96px; bottom:200px; display:flex; gap:40px; opacity:0;">
    <div class="box" style="position:relative; left:0; bottom:0; opacity:1;"><div class="k">Wins in a row</div><div class="v" style="font-size:120px;">4</div></div>
    <div class="box" style="position:relative; left:0; bottom:0; opacity:1;"><div class="k">Championship lead</div><div class="v" style="font-size:120px;">+43</div></div>
  </div>
</div>""", seq(("#k1", 167.9, 169.8), ("#k2", 169.9, 173.7), ("#k3", 173.8, 175.5), ("#k4", 175.6, None)))

# =========================================================== Monaco 178-196.1
fw = "".join(f'<div id="fw{i}" style="display:flex; flex-direction:column; align-items:center; gap:16px; opacity:0;"><div class="sq" style="background:#FCCE20; color:#0A0A08;">W</div><div class="cap" style="color:#ECE4CC;">{r}</div></div>'
             for i, r in enumerate(["CHN", "JPN", "MIA", "CAN", "MON"]))
fh, fj = card("five", 193.4, 196.1, f"""
  <div class="htitle"><div class="k">2026 · RACES 2 TO 6</div><div class="t">FIVE RACES. <span class="gold">FIVE WINS.</span></div></div>
  <div style="position:absolute; left:200px; top:460px; display:flex; gap:80px;">{fw}</div>""")
scene("a3-monaco", 178.0, 196.1, fh + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="mc" style="position:absolute; left:96px; bottom:200px; background:rgba(10,10,8,.78); padding:26px 40px 26px 30px;">
    <div id="mk1" class="chk"><i>✓</i>POLE</div><div id="mk2" class="chk"><i>✓</i>WIN</div>
    <div id="mk3" class="chk"><i>✓</i>FASTEST LAP</div><div id="mk4" class="chk"><i>✓</i>LED EVERY LAP</div>
    <div id="mk5" class="bebas gold" style="font-size:120px; margin-top:16px; opacity:0;">= GRAND SLAM</div>
    <div id="mk6" class="cap" style="color:{TEAL}; opacity:0;">Youngest driver ever to do it</div>
  </div>
  {box("mo", "Monaco", "YOUNGEST EVER TO WIN HERE")}
</div>""", """
  tl.to("#mk1", { opacity: 1, duration: 0.2 }, @179.0); tl.to("#mk2", { opacity: 1, duration: 0.2 }, @179.7);
  tl.to("#mk3", { opacity: 1, duration: 0.2 }, @180.4); tl.to("#mk4", { opacity: 1, duration: 0.2 }, @181.8);
  rise("#mk5", @184.1, 24); tl.to("#mk6", { opacity: 1, duration: 0.3 }, @187.2);
  out("#mc", @190.1, 0.15);
""" + seq(("#mo", 190.3, None)) + "\n" + fj + """
  tl.to(["#fw0", "#fw1", "#fw2", "#fw3", "#fw4"], { opacity: 1, duration: 0.2, stagger: 0.22 }, @193.6);
""")

# =========================================================== Russell? 196.1-210.1
scene("a3-russell", 196.1, 210.1, f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="u0" class="mid">AND <span style="color:{TEAL};">RUSSELL?</span></div>
  {tbox("u1", "Monaco · penalties", "NO POINTS")}
  <div id="u2" class="mid">SOME OF THAT<br/>WAS LUCK.</div>
  <div id="u3" class="mid"><span class="gold">BUT NOT ALL OF IT.</span></div>
  {box("u4", "Japan & Miami · equal terms", "THE YOUNGER MAN WAS FASTER")}
  <div id="u5" class="mid">THE HARDEST PART<br/><span class="gold">WAS STILL AHEAD.</span></div>
</div>""", seq(("#u0", 196.2, 197.2), ("#u1", 197.3, 199.9), ("#u2", 200.0, 201.15), ("#u3", 201.2, 202.4),
                ("#u4", 202.5, 206.9), ("#u5", 207.0, None)))

# =========================================================== Barcelona / Silverstone 210.1-239.3
lh, lj = card("lead", 230.8, 239.3, f"""
  <div class="htitle"><div class="k">CHAMPIONSHIP LEAD</div><div class="t">SHRINKING</div></div>
  <div style="position:absolute; left:160px; top:440px;">
    <div class="cap" style="color:rgba(236,228,204,.6);">After Canada</div>
    <div style="width:1290px; height:70px; background:rgba(236,228,204,.14); margin:12px 0 44px; display:flex; align-items:center; justify-content:flex-end; padding-right:20px; font-family:Bebas Neue; font-size:56px; color:rgba(236,228,204,.6);">+43</div>
    <div class="cap gold">After Silverstone</div>
    <div id="lb" style="width:750px; height:70px; background:#FCCE20; margin-top:12px; transform-origin:left; display:flex; align-items:center; justify-content:flex-end; padding-right:20px; font-family:Bebas Neue; font-size:56px; color:#0A0A08;">+25</div>
  </div>
  <div id="lp1" class="mid" style="left:160px; bottom:120px; font-size:90px;">THE PRESSURE IS BACK.</div>
  <div id="lp2" class="mid" style="left:160px; bottom:120px; font-size:90px;">IS THIS <span class="gold">2025</span> ALL OVER AGAIN?</div>""")
scene("a3-slump", 210.1, 239.3, lh + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("s1", "Barcelona", "RUNNING SECOND")}
  {box("s2", "Barcelona", "MECHANICAL FAILURE")}
  {box("s3", "In his words", "“A BIT EMPTY”")}
  {tbox("s4", "Austria", "RUSSELL WINS")}
  <div id="s5" class="big">SILVERSTONE.</div>
  {box("s6", "Saturday", "SPRINT WIN", "The youngest sprint winner in F1 history")}
  {box("s7", "Sunday", "A WHEEL SHIELD FAILS")}
  {box("s8", "Then", "TRACK LIMITS PENALTY")}
  <div id="s9" class="big">DOWN TO <span class="gold">P16.</span></div>
</div>""", seq(("#s1", 210.8, 211.85), ("#s2", 211.9, 213.6), ("#s3", 213.7, 215.6), ("#s4", 215.7, 217.3), ("#s5", 217.4, 218.9),
                ("#s6", 219.0, 224.5), ("#s7", 224.6, 226.9), ("#s8", 227.0, 228.8), ("#s9", 228.9, None)) + "\n" + lj + """
  tl.fromTo("#lb", { scaleX: 1.72 }, { scaleX: 1, duration: 1.2, ease: "power2.inOut" }, @231.2);
  rise("#lp1", @233.4, 24); out("#lp1", @236.4, 0.12); rise("#lp2", @236.6, 24);
""")

# =========================================================== Belgium / Hungary / Zandvoort 239.3-256.3
scene("a3-belgium", 239.3, 256.3, f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="e1" class="big">BELGIUM <span id="e1a" class="gold">ANSWERS.</span></div>
  <div id="e2" style="position:absolute; left:96px; bottom:200px; display:flex; gap:50px;">
    <div id="e2a" class="big" style="position:relative; left:0; bottom:0;">POLE.</div><div id="e2b" class="big gold" style="position:relative; left:0; bottom:0;">WIN.</div></div>
  {tbox("e3", "Russell", "OUT ON LAP 1")}
  {box("e4", "Championship lead", "BACK UP TO +45")}
  {box("e5", "Hungary · yellow-flag penalty", "GRID: P4 → P7")}
  {box("e6", "Hungary", "FIGHTS BACK TO P3")}
  {box("e7", "Zandvoort", "P2", "Behind Lando Norris")}
</div>""", """
  rise("#e1", @239.4, 30); out("#e1", @241.0, 0.12);
  rise("#e2a", @241.2, 24); rise("#e2b", @241.7, 24); out("#e2", @242.35, 0.12);
""" + seq(("#e3", 242.5, 244.2), ("#e4", 244.3, 246.3), ("#e5", 246.4, 250.9), ("#e6", 251.0, 252.6), ("#e7", 252.7, None)))

# =========================================================== MONZA 256.3-360.3
radio = [("ra1", 293.7, "STOP YO-YOING"), ("ra2", 295.3, "HOLD POSITION"), ("ra3", 296.6, "LET RUSSELL BUILD A GAP"),
         ("ra4", 298.8, f'IF HE CAN\'T → <span style="color:{TEAL};">WE SWAP YOU</span>')]
wave = "".join(f'<div class="wv" style="width:10px; height:{30 + (i * 37) % 90}px; background:{TEAL}; opacity:.7;"></div>' for i in range(40))
radh, radj = card("radio", 291.2, 302.3, f"""
  <div class="htitle"><div class="k">TEAM RADIO · LAP 16 ONWARDS</div><div class="t">MERCEDES DON'T WANT <span class="gold">A FIGHT</span></div></div>
  <div style="position:absolute; left:160px; top:380px; display:flex; gap:8px; align-items:center; height:130px;">{wave}</div>
  <div style="position:absolute; left:160px; top:560px;">
    {"".join(f'<div id="{i}" class="bebas" style="font-size:78px; line-height:1.15; opacity:0;"><span class="gold">›</span> {t}</div>' for i, _, t in radio)}
  </div>
  <div class="cap" style="position:absolute; left:1100px; top:400px; color:rgba(236,228,204,.6);">The instructions, in short</div>""")
gp = " ".join(f"{160 + i * 140},{380 + (10 - v) * 0} " for i, v in enumerate([10]))
gaph, gapj = card("chase", 309.3, 315.0, f"""
  <div class="htitle"><div class="k">GAP TO RUSSELL · FRESH TYRES VS OLD</div><div class="t">THE <span class="gold">CHASE</span></div></div>
  <svg style="position:absolute; left:0; top:0;" width="1920" height="1080">
    <line x1="200" y1="900" x2="1700" y2="900" stroke="rgba(236,228,204,.3)" stroke-width="2"/>
    <polyline id="gline" points="300,490 1500,850" pathLength="1" fill="none" stroke="#FCCE20" stroke-width="7" stroke-dasharray="1" stroke-dashoffset="1"/>
    <circle id="gd1" cx="300" cy="490" r="16" fill="#FCCE20" opacity="0"/><circle id="gd2" cx="1500" cy="850" r="16" fill="#FCCE20" opacity="0"/>
  </svg>
  <div id="gt1" style="position:absolute; left:340px; top:310px; opacity:0;"><div class="bebas" style="font-size:110px;">10.0 S</div><div class="cap gold">Lap 37</div></div>
  <div id="gt2" style="position:absolute; left:1240px; top:640px; opacity:0;"><div class="bebas" style="font-size:110px;">&lt;1.0 S</div><div class="cap gold">Lap 47</div></div>""")
ascari = "".join(f'<div class="sq" style="width:110px; height:110px; font-size:60px; background:rgba(236,228,204,.16); color:#ECE4CC;">{i + 1}</div>' for i in range(6))
antw = "".join(f'<div id="aw{i}" class="sq" style="width:110px; height:110px; font-size:60px; background:#FCCE20; color:#0A0A08; opacity:0;">{i + 1}</div>' for i in range(7))
ash, asj = card("asc", 351.9, 360.3, f"""
  <div class="htitle"><div class="k">MOST WINS IN ONE SEASON · ITALIAN DRIVER</div><div class="t">A RECORD FROM <span class="gold">1952</span></div></div>
  <div style="position:absolute; left:160px; top:420px;">
    <div class="cap" style="color:#ECE4CC;">Alberto Ascari · 1952</div>
    <div style="display:flex; gap:16px; margin:16px 0 60px;">{ascari}</div>
    <div class="cap gold">Kimi Antonelli · 2026 · after Monza</div>
    <div style="display:flex; gap:16px; margin-top:16px;">{antw}</div>
  </div>""")
POS = [("pp19", 264.2, 275.1, "P19"), ("pp12", 275.1, 283.0, "P12"), ("pp6", 283.0, 285.0, "P6"), ("pp2", 285.0, 323.0, "P2"), ("pp1", 323.0, 331.2, "P1")]
tracker = (f'<div id="trk" style="position:absolute; left:96px; top:150px; opacity:0; text-shadow:0 4px 24px rgba(0,0,0,.85);"><div class="cap gold">Antonelli · position</div>'
           f'<div style="position:relative; height:150px; width:300px;">'
           + "".join(f'<div id="{i}" class="bebas" style="position:absolute; left:0; top:0; font-size:150px; line-height:1; opacity:0; color:{"#FCCE20" if t == "P1" else "#ECE4CC"};">{t}</div>' for i, _, _, t in POS)
           + "</div></div>")
trk_js = '  tl.to("#trk", { opacity: 1, duration: 0.3 }, @264.3); tl.to("#trk", { opacity: 0, duration: 0.2 }, @331.0); tl.set("#trk", { opacity: 0 }, @291.2); tl.set("#trk", { opacity: 1 }, @302.3); tl.set("#trk", { opacity: 0 }, @309.3); tl.set("#trk", { opacity: 1 }, @315.0);\n' + "\n".join(
    f'  tl.set("#{i}", {{ opacity: 1 }}, @{a}); tl.set("#{i}", {{ opacity: 0 }}, @{b});' if b < 331.2 else f'  tl.set("#{i}", {{ opacity: 1 }}, @{a});'
    for i, a, b, _ in POS) + '\n  tl.fromTo("#pp1", { scale: 1.3 }, { scale: 1, duration: 0.4, ease: "power3.out" }, @323.0);'
scene("a3-monza", 256.3, 360.3, radh + gaph + ash + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {tracker}
  <div id="z1" class="mid">AND THEN…</div>
  <div id="z2" class="big">MONZA.</div>
  <div id="z3" class="big gold">HOME.</div>
  {box("z4", "Monza · where his F1 story began", "WITH A CRASH")}
  {box("z5", "Engine penalty", "STARTS 19TH")}
  {box("z6", "Lap 2", "RED FLAG", "Charles Leclerc crashes his Ferrari")}
  {box("z7", "In just two laps", "+7 PLACES")}
  {box("z8", "Restart", "MEDIUM TYRES · STILL CLIMBING")}
  {box("z9", "Lap 16", "RIGHT BEHIND HIS TEAMMATE")}
  {box("y1", "Lap 28", "VIRTUAL SAFETY CAR")}
  {box("y2", "Antonelli", "PITS FOR FRESH TYRES")}
  {tbox("y3", "Russell", "STAYS OUT ON OLD ONES")}
  {box("y4", "Lap 49", "FOUR LAPS TO GO")}
  {box("y5", "First chicane", "HE DIVES FOR THE LEAD")}
  <div id="y6" class="big">INTO THE <span class="gold">GRAVEL.</span></div>
  <div id="y7" class="mid">HE REJOINS.</div>
  {box("y8", "One lap later · the run to Ascari", "HE TAKES THE LEAD")}
  <div id="y9" class="big">THIS TIME, <span class="gold">FOR GOOD.</span></div>
  {box("x1", "Italian Grand Prix · 2026", "WINS BY 3.8 SECONDS")}
  {box("x2", "From 19th on the grid", "2ND-LOWEST START EVER TO WIN")}
  {box("x3", "Mercedes 1-2", "ANTONELLI · RUSSELL · VERSTAPPEN")}
  {box("x4", "Championship lead", "+66 POINTS")}
  {tbox("x5", "The first since 1966", "AN ITALIAN WINS AT MONZA")}
  {box("x6", "Italian drivers in Formula 1", "THE 50TH GRAND PRIX WIN")}
</div>""", trk_js + "\n" + seq(
    ("#z1", 256.4, 257.9), ("#z2", 258.0, 259.0), ("#z3", 259.1, 260.5), ("#z4", 260.6, 264.1), ("#z5", 264.3, 267.2),
    ("#z6", 267.3, 275.0), ("#z7", 275.1, 279.2), ("#z8", 279.3, 284.9), ("#z9", 285.0, 291.2),
    ("#y1", 302.3, 305.3), ("#y2", 305.4, 307.6), ("#y3", 307.7, 309.3), ("#y4", 315.0, 317.4), ("#y5", 317.5, 319.8),
    ("#y6", 319.9, 321.7), ("#y7", 321.8, 322.9), ("#y8", 323.0, 326.7), ("#y9", 326.8, 328.3), ("#x1", 328.4, 331.1),
    ("#x2", 331.2, 336.0), ("#x3", 336.1, 339.6), ("#x4", 339.7, 343.0), ("#x5", 343.1, 346.9), ("#x6", 347.0, 351.9))
    + "\n" + radj + "\n" + "\n".join(f'  rise("#{i}", @{t}, 20);' for i, t, _ in radio)
    + '\n  tl.fromTo(".wv", { scaleY: 0.3 }, { scaleY: 1, duration: 0.35, stagger: { each: 0.03, repeat: 15, yoyo: true } }, @291.4);'
    + "\n" + gapj + """
  tl.to("#gd1", { opacity: 1, duration: 0.2 }, @310.4); tl.to("#gt1", { opacity: 1, duration: 0.3 }, @310.5);
  tl.to("#gline", { strokeDashoffset: 0, duration: 2.0, ease: "power1.inOut" }, @310.8);
  tl.to("#gd2", { opacity: 1, duration: 0.2 }, @312.8); tl.to("#gt2", { opacity: 1, duration: 0.3 }, @312.9);
""" + asj + """
  tl.to(["#aw0","#aw1","#aw2","#aw3","#aw4","#aw5"], { opacity: 1, duration: 0.2, stagger: 0.12 }, @353.0);
  tl.fromTo("#aw6", { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, duration: 0.4, ease: "power3.out" }, @354.6);
""")

# =========================================================== run-in 360.3-420.27
cmp_h, cmp_j = card("cmp", 388.8, 394.0, f"""
  <div class="htitle"><div class="k">THE RUN-IN</div><div class="t">EVERY WEEKEND</div></div>
  <div id="cA" class="box" style="left:160px; bottom:330px; border-left-color:{TEAL}; opacity:0;"><div class="k" style="color:{TEAL};">Russell</div><div class="v" style="font-size:96px;">NEEDS SOMETHING<br/>SPECIAL</div></div>
  <div id="cB" class="box" style="left:1000px; bottom:330px; opacity:0;"><div class="k">Antonelli</div><div class="v" style="font-size:96px;">KEEPS<br/>SCORING</div></div>""")
cl_h, cl_j = card("clinch", 402.4, 413.6, f"""
  <div class="htitle"><div class="k">AUSTIN · THE TITLE MATHS</div><div class="t">HE COULD <span class="gold">CLINCH IT HERE</span></div></div>
  <div style="position:absolute; left:160px; top:420px; width:1560px;">
    <div id="cr1" style="display:flex; align-items:center; border-top:2px solid rgba(236,228,204,.25); padding:26px 0; opacity:0;">
      <div style="width:620px;"><div class="cap" style="color:{TEAL};">Russell needed to finish</div><div class="bebas" style="font-size:80px;">P9 OR LOWER</div></div>
      <div id="cx1" style="opacity:0;"><div class="cap" style="color:rgba(236,228,204,.6);">He finished</div><div class="bebas" style="font-size:80px;">P8 <span style="color:#ECE4CC; opacity:.5;">✕</span></div></div></div>
    <div id="cr2" style="display:flex; align-items:center; border-top:2px solid rgba(236,228,204,.25); border-bottom:2px solid rgba(236,228,204,.25); padding:26px 0; opacity:0;">
      <div style="width:620px;"><div class="cap" style="color:{TEAL};">Hamilton needed to finish</div><div class="bebas" style="font-size:80px;">OUTSIDE THE TOP 4</div></div>
      <div id="cx2" style="opacity:0;"><div class="cap" style="color:rgba(236,228,204,.6);">He finished</div><div class="bebas" style="font-size:80px;">P4 <span style="color:#ECE4CC; opacity:.5;">✕</span></div></div></div>
    <div id="cmiss" class="bebas gold" style="font-size:84px; margin-top:34px; opacity:0;">BOTH MISS BY A SINGLE PLACE.</div>
  </div>""")
scene("a3-runin", 360.3, DUR, cmp_h + cl_h + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("v1", "Spain · an early virtual safety car", "JUMPS NORRIS. WINS AGAIN.")}
  {box("v2", "Baku · in his words", "“THE WORST WEEKEND OF THE SEASON FOR ME”", "He still salvages fifth")}
  <div id="v3" class="big">THE RUN-IN.</div>
  {tbox("v4", "Next race", "RUSSELL'S ENGINE FAILS")}
  {box("v5", "Antonelli", "P2")}
  {box("v6", "Singapore · new upgrade · in his words", "“VERY DIFFICULT”")}
  {box("v7", "Singapore", "STILL ON THE PODIUM", "Russell finishes ninth")}
  {box("v8", "Austin", "LEAD: OVER 100 POINTS")}
  {box("v9", "Pole · Toto Wolff calls it", "“A MIRACLE LAP”")}
  {box("v10", "Austin", "AND HE WINS")}
  <div id="v11" class="mid">SO THE CELEBRATION<br/><span class="gold">HAS TO WAIT.</span></div>
  <div id="v12" class="big">ONE MORE RACE.</div>
  {box("v13", "All he needs now", "NINTH PLACE")}
</div>""", seq(("#v1", 360.4, 367.1), ("#v2", 367.2, 373.4), ("#v3", 373.5, 374.8), ("#v4", 374.9, 377.4), ("#v5", 377.5, 380.1),
                ("#v6", 380.2, 385.0), ("#v7", 385.1, 388.8), ("#v8", 394.0, 397.0), ("#v9", 397.1, 400.4), ("#v10", 400.5, 402.4),
                ("#v11", 413.6, 415.7), ("#v12", 415.8, 417.2), ("#v13", 417.3, None)) + "\n" + cmp_j + """
  rise("#cA", @389.0, 24); rise("#cB", @391.6, 24);
""" + cl_j + """
  tl.to("#cr1", { opacity: 1, duration: 0.3 }, @405.5); tl.to("#cr2", { opacity: 1, duration: 0.3 }, @407.6);
  tl.to("#cx1", { opacity: 1, duration: 0.25 }, @410.6); tl.to("#cx2", { opacity: 1, duration: 0.25 }, @411.1);
  rise("#cmiss", @411.6, 20);
""", css=".box .v { max-width:1500px; }")

TAGS = [
    (0.0, 3.1, "ACT III", "THE RESET"), (3.1, 16.6, "F1", "2026"), (16.6, 56.1, "DIAGRAM", "ILLUSTRATIVE"),
    (56.1, 77.0, "MERCEDES", "2026"), (77.0, 83.2, "ACT III", "THE QUESTION"), (83.2, 86.4, "PRESS", "PLANETF1"),
    (86.4, 93.5, "AUS", "2026"), (93.5, 103.7, "CHN", "2026"), (103.7, 111.3, "DATA", "RECORD"), (111.3, 126.2, "CHN", "2026"),
    (126.2, 129.2, "JPN", "2026"), (129.2, 137.9, "DATA", "QUALIFYING"), (137.9, 142.0, "QUOTE", "GEORGE RUSSELL"),
    (142.0, 152.3, "JPN", "2026"), (152.3, 162.5, "MIA", "2026"), (162.5, 166.7, "DATA", "RECORD"), (166.7, 178.0, "CAN", "2026"),
    (178.0, 193.4, "MON", "2026"), (193.4, 196.1, "DATA", "2026"), (196.1, 210.1, "MERCEDES", "2026"),
    (210.1, 215.7, "ESP", "BARCELONA"), (215.7, 217.4, "AUT", "2026"), (217.4, 230.8, "GBR", "2026"), (230.8, 239.3, "DATA", "STANDINGS"),
    (239.3, 246.4, "BEL", "2026"), (246.4, 252.7, "HUN", "2026"), (252.7, 256.3, "NED", "2026"),
    (256.3, 260.6, "ITA", "MONZA 2026"), (260.6, 264.2, "MONZA", "FP1 · 2024"), (264.2, 291.2, "ITA", "MONZA 2026"),
    (291.2, 302.3, "RADIO", "PARAPHRASED"), (302.3, 309.3, "ITA", "MONZA 2026"), (309.3, 315.0, "DATA", "GAP"),
    (315.0, 351.9, "ITA", "MONZA 2026"), (351.9, 360.3, "DATA", "RECORD"), (360.3, 367.2, "ESP", "MADRID"),
    (367.2, 373.5, "AZE", "BAKU"), (373.5, 380.2, "F1", "2026"), (380.2, 388.8, "SGP", "2026"), (388.8, 394.0, "DATA", "2026"),
    (394.0, 402.4, "USA", "AUSTIN"), (402.4, 413.6, "DATA", "TITLE MATHS"), (413.6, DUR, "NEXT", "MEXICO CITY"),
]
FRAME = frame_a(DUR, 3, "ACT III · THE RESET", TAGS)

if __name__ == "__main__":
    from pff_reveal import REVEAL_HEAD, copy_reveal_assets, reveal
    copy_reveal_assets(ROOT)
    SCENES.append(reveal("rv-reset", 0.0, 3.15, "RESET", kicker="ACT III"))   # covers the old title card (out @2.8)
    SCENES.append(reveal("rv-pole", 95.6, 3.3, "POLE", kicker="CHINA · 2026", sub="His first pole position", car=False, fade_in=0.25))   # VO "takes his first pole" 95.7
    SCENES.append(reveal("rv-won", 112.5, 3.1, "WON", kicker="CHINA · 2026", sub="His first Grand Prix win", car=False, fade_in=0.25))   # VO "his first win" 112.7
    write_index(ROOT, SCENES, FRAME, DUR, extra_head=REVEAL_HEAD)
