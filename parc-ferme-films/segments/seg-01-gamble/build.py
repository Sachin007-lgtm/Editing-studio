"""Builds seg-01-gamble (Act I · The Gamble). Frame C. Source of truth: run  python build.py
Times are seconds on this segment's own timeline (VO local time). Clip slots come from clips_manifest.json.
Rules: video shots <= 5 s, hard cuts, text rises ~0.05 s before its word, photo never over video."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import frame_a, write_index, vid, strap  # noqa: E402

DUR = 179.44
CL = {c["id"]: c for c in json.load(open(ROOT / "clips_manifest.json"))["clips"]}

CSS = """
.big { position:absolute; left:96px; bottom:200px; font-family:"Bebas Neue"; font-size:150px; line-height:.9; color:#ECE4CC; opacity:0; }
.mid { position:absolute; left:96px; bottom:200px; font-family:"Bebas Neue"; font-size:110px; line-height:.92; color:#ECE4CC; opacity:0; }
.box .k { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.26em; color:#FCCE20; text-transform:uppercase; }
.box .v { font-family:"Bebas Neue"; font-size:84px; line-height:.95; color:#ECE4CC; margin-top:6px; }
.box .s { font-family:"Barlow"; font-weight:500; font-size:28px; color:rgba(236,228,204,.85); margin-top:8px; max-width:720px; }
.qwrap { position:absolute; inset:0; background:#0A0A08; }
.qph { position:absolute; left:120px; top:170px; width:620px; height:740px; overflow:hidden; border:1px solid rgba(236,228,204,.3); }
.qph img { position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }
.qtx { position:absolute; left:830px; top:300px; width:900px; }
.qtx .who { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.3em; color:#00A19B; text-transform:uppercase; margin-bottom:26px; }
.qtx .q { font-family:"EB Garamond", serif; font-style:italic; font-size:66px; line-height:1.18; color:#ECE4CC; }
.qtx .q .w { opacity:0; }
.gridbg { position:absolute; inset:0; background:#0A0A08; background-image:linear-gradient(rgba(252,206,32,.05) 1px, transparent 1px), linear-gradient(90deg, rgba(252,206,32,.05) 1px, transparent 1px); background-size:60px 60px; }
.htitle { position:absolute; left:120px; top:150px; }
.htitle .k { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.3em; color:#FCCE20; }
.htitle .t { font-family:"Bebas Neue"; font-size:100px; color:#ECE4CC; line-height:.95; margin-top:6px; }
"""


def V(cid, s0, z=1):
    a, b = CL[cid]["slot"]
    return vid(cid, cid, round(a - s0, 3), round(b - a, 3), z)


def box(bid, k, v, s="", left=96, bottom=200, accent="#FCCE20"):
    sub = f'<div class="s">{s}</div>' if s else ""
    return f'<div id="{bid}" class="box" style="left:{left}px; bottom:{bottom}px; border-left-color:{accent};"><div class="k">{k}</div><div class="v">{v}</div>{sub}</div>'


def words(text, cls="w"):
    return " ".join(f'<span class="{cls}">{w}</span>' for w in text.split())


SCENES = []


def scene(cid, s0, s1, body, js, css=""):
    SCENES.append((cid, s0, round(s1 - s0, 3), CSS + css, body, js))


# ---------------------------------------------------------------- 01 title + born   0-9.6
s0 = 0
scene("a1-title", 0, 9.6, f"""
{V("d01_eye", s0)}{V("d02_kid_gift", s0)}
<div class="ov" id="dim" style="background:rgba(10,10,8,.62); z-index:5;"></div>
<div class="ov" style="z-index:6;">
  <div id="tt" style="position:absolute; left:96px; top:330px;">
    <div class="lab gold" style="font-size:30px; letter-spacing:.5em;">ACT I</div>
    <div id="hl" style="width:520px; height:2px; background:#FCCE20; margin:22px 0 18px;"></div>
    <div class="bebas" style="font-size:230px;">THE GAMBLE</div>
  </div>
  <div class="scrim" id="sc" style="opacity:0;"></div>
  {box("b1", "Born · August 2006", "BOLOGNA, ITALY", "Into a racing family")}
</div>""", """
  tl.set("#tt", { opacity: 0 }, 0);  /* title now shown by the giant-word reveal */ wipe("#hl", 0.5, 0.7);
  out("#tt", 4.2, 0.35); tl.to("#dim", { opacity: 0, duration: 0.3 }, 4.55);
  tl.to("#sc", { opacity: 1, duration: 0.3 }, 4.6);
  rise("#b1", 4.75, 30);
""")

# ---------------------------------------------------------------- 02 father   9.6-20.9
s0 = 9.6
scene("a1-father", s0, 20.9, f"""
{V("d03_father_cap", s0)}{V("d04_akm_door", s0)}{V("d05_marco", s0)}
<div class="ov" style="z-index:6;">
  <div class="scrim"></div>
  {strap("st1", "MARCO ANTONELLI", "Father · racer · team owner")}
  {box("b2", "His own team", "AKM MOTORSPORT", "Based in San Marino")}
  <div id="bg1" class="big" style="font-size:120px;">HIS FATHER DIDN'T<br/><span class="gold">WANT HIM TO RACE.</span></div>
</div>""", """
  rise("#st1", 0.12, 30); out("#st1", 3.6, 0.2);
  rise("#b2", 4.5, 30); out("#b2", 7.2, 0.2);
  rise("#bg1", 9.0, 40, 0.45);
""")

# ---------------------------------------------------------------- 03 quote A   20.9-30.3 (two cards) + d06 30.3-34.0
QA1 = "“He didn't want me to become a driver, because motorsport can be very cruel at times,”"
QA2 = "“especially financially, since it's very hard to succeed without the support of the right people.”"
s0 = 20.9
scene("a1-quoteA", s0, 34.0, f"""
<div class="qwrap" id="qa"><div class="qph"><img id="pa" src="assets/images/f_266.jpg" style="object-position:30% 30%;"/></div>
  <div class="qtx"><div class="who">Kimi Antonelli · on his father</div><div class="q" id="qa1">{words(QA1)}</div></div></div>
<div class="qwrap" id="qb" style="opacity:0;"><div class="qph"><img id="pb" src="assets/images/f_392.jpg" style="object-position:28% 30%;"/></div>
  <div class="qtx"><div class="who">Kimi Antonelli · on his father</div><div class="q" id="qa2">{words(QA2)}</div></div></div>
{V("d06_kart_race", s0, 3)}
<div class="ov" style="z-index:6;"><div class="scrim" id="sc3" style="opacity:0;"></div>
  <div id="qtail" class="quote" style="position:absolute; left:96px; bottom:210px; font-size:56px; opacity:0;">“…without the support of the<br/><span class="gold">right people.</span>”</div></div>""", """
  tl.fromTo("#pa", { scale: 1.0 }, { scale: 1.06, duration: 5.4, ease: "none" }, 0);
  tl.to("#qa1 .w", { opacity: 1, duration: 0.25, stagger: 0.24, ease: "power1.out" }, 0.75);
  tl.set("#qa", { opacity: 0 }, 5.4); tl.set("#qb", { opacity: 1 }, 5.4);
  tl.fromTo("#pb", { scale: 1.06 }, { scale: 1.0, duration: 4.0, ease: "none" }, 5.4);
  tl.to("#qa2 .w", { opacity: 1, duration: 0.25, stagger: 0.2, ease: "power1.out" }, 5.5);
  tl.set("#sc3", { opacity: 1 }, 9.4); rise("#qtail", 9.5, 24);
""")

# ---------------------------------------------------------------- 04 karting   34.0-50.0
s0 = 34.0
scene("a1-karting", s0, 50.0, f"""
{V("d07_kid_kart", s0)}{V("d08_paddock_tyres", s0)}{V("d09_paddock_wall", s0)}{V("d10_lambo_seat", s0)}{V("d11_akm_car_kid", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("k1", "Age 7", "KARTING", "He started anyway")}
  {box("k2", "Age 8", "THE F1 PADDOCK", "Sneaked in by his father, hidden in a stack of tyres")}
  {box("k3", "Age 10", "A RACING LAMBORGHINI", "On his father's lap, Marco on the pedals")}
</div>""", """
  rise("#k1", 0.3, 30); out("#k1", 2.4, 0.2);
  rise("#k2", 2.82, 30); out("#k2", 8.6, 0.2);
  rise("#k3", 9.04, 30);
""")

# ---------------------------------------------------------------- 05 teacher + quote C   50.0-60.6
QC = "“He taught me everything he knew. First about racing, and now about life.”"
s0 = 50.0
scene("a1-teacher", s0, 60.6, f"""
{V("d12_kimi_dad_phone", s0)}
<div class="ov" style="z-index:4;"><div class="scrim"></div>{strap("st5", "HIS GREATEST TEACHER", "Marco Antonelli")}</div>
<div class="qwrap" id="qc" style="opacity:0; z-index:8;"><div class="qph"><img id="pc1" src="assets/images/f_dadkid.jpg" style="object-position:40% 35%;"/><img id="pc2" src="assets/images/f_656.jpg" style="object-position:28% 40%; opacity:0;"/></div>
  <div class="qtx"><div class="who">Kimi Antonelli · on Marco</div><div class="q" id="qc1">{words(QC)}</div></div></div>""", """
  rise("#st5", 0.25, 30);
  tl.set("#qc", { opacity: 1 }, 4.0);
  tl.fromTo("#pc1", { scale: 1.0 }, { scale: 1.06, duration: 3.3, ease: "none" }, 4.0);
  tl.set("#pc2", { opacity: 1 }, 7.3);
  tl.fromTo("#pc2", { scale: 1.06 }, { scale: 1.0, duration: 3.3, ease: "none" }, 7.3);
  tl.to("#qc1 .w", { opacity: 1, duration: 0.25, stagger: 0.33, ease: "power1.out" }, 4.2);
""")

# ---------------------------------------------------------------- 06 junior + skipped steps   60.6-71.2
s0 = 60.6
scene("a1-junior", s0, 71.2, f"""
{V("d13_kid_suit", s0)}{V("d14_amg_kart", s0)}{V("d15_onboard_f4", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("j1", "Age 12", "MERCEDES JUNIOR", "Signed after winning so much in karting", accent="#00A19B")}
  <div id="j2" class="lab" style="position:absolute; left:96px; bottom:360px; font-size:28px; opacity:0;">Something almost nobody does</div>
  <div id="j3" class="big">HE SKIPPED <span class="gold">STEPS.</span></div>
</div>""", """
  rise("#j1", 0.3, 30); out("#j1", 5.6, 0.2);
  rise("#j2", 6.1, 20); rise("#j3", 9.1, 40);
""")

# ---------------------------------------------------------------- 07 ladder diagram   71.2-85.0
RUNGS = [("F4", "Formula 4", 74.96), ("FR", "Regional", 75.74), ("F3", "Formula 3", 77.86), ("F2", "Formula 2", 79.34), ("F1", "Formula 1", 81.2)]


def ladder(prefix, s0, skip=False):
    html, js = [], []
    for i, (code, name, t) in enumerate(RUNGS):
        x = 200 + i * 300
        h = 150 + i * 95
        html.append(f'<div id="{prefix}r{i}" style="position:absolute; left:{x}px; bottom:220px; width:250px; height:{h}px; border:2px solid rgba(236,228,204,.25); background:rgba(236,228,204,.04);">'
                    f'<div id="{prefix}f{i}" style="position:absolute; inset:0; background:{"#FCCE20" if code != "F1" else "#ECE4CC"}; transform-origin:bottom;"></div>'
                    f'<div style="position:absolute; left:20px; top:16px; font-family:Bebas Neue; font-size:76px; color:#0A0A08; mix-blend-mode:normal;" id="{prefix}c{i}">{code}</div></div>'
                    f'<div id="{prefix}n{i}" class="lab" style="position:absolute; left:{x}px; bottom:172px; font-size:28px; color:rgba(236,228,204,.7); opacity:0;">{name}</div>')
        if not skip:
            js.append(f'  tl.fromTo("#{prefix}r{i}", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {round(t - s0 - 0.25, 2)});')
            if code != "F1":
                js.append(f'  tl.to("#{prefix}f{i}", {{ scaleY: 1, duration: 0.45, ease: "power3.out" }}, {round(t - s0 - 0.05, 2)});')
            js.append(f'  rise("#{prefix}n{i}", {round(t - s0, 2)}, 12, 0.3);')
    return "\n".join(html), "\n".join(js)


s0 = 71.2
lh, lj = ladder("L", s0)
scene("a1-ladder", s0, 85.0, f"""
<div class="gridbg"></div>
<div id="lad" style="position:absolute; inset:0;">{lh}</div>
<div class="htitle" id="lt"><div class="k">HOW IT NORMALLY WORKS</div><div class="t">THE LADDER TO F1</div></div>
<div id="lnote" class="box" style="left:120px; bottom:600px; border-left-color:#ECE4CC;"><div class="k" style="color:#ECE4CC;">Most drivers</div><div class="v" style="font-size:60px;">YEARS ON IT</div><div class="s">Most never reach the top.</div></div>
""", f"""
  tl.set("#lad [id^=Lf]", {{ scaleY: 0 }}, 0);
  rise("#lt", 0.25, 30);
  tl.fromTo("#lad", {{ scale: 1.0 }}, {{ scale: 1.04, duration: 13.8, ease: "none", transformOrigin: "50% 80%" }}, 0);
{lj}
  tl.set("#Lc4", {{ color: "#ECE4CC" }}, 0);
  rise("#lnote", 9.3, 24);
""")

# ---------------------------------------------------------------- 08 F4   85.0-95.0
s0 = 85.0
scene("a1-f4", s0, 95.0, f"""
{V("d16_onboard_f4b", s0)}{V("d17_grid_spa", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("f1", "First single-seater race", "AGE 15", "Just three weeks after his 15th birthday")}
  {box("f2", "2022 · first full season in cars", "THE DOUBLE", "Italian and German Formula 4 champion")}
</div>""", """
  rise("#f1", 0.4, 30); out("#f1", 4.9, 0.2);
  rise("#f2", 5.4, 30);
""")

# ---------------------------------------------------------------- 09 wins chart   95.0-101.6
def dots(prefix, wins, races, t_on):
    cells = []
    for i in range(races):
        on = i < wins
        cells.append(f'<i id="{prefix}{i}" style="display:block; width:52px; height:52px; margin:0 10px 10px 0; background:{"#FCCE20" if on else "rgba(236,228,204,.12)"}; opacity:0;"></i>')
    return "".join(cells)


s0 = 95.0
scene("a1-wins", s0, 101.6, f"""
<div class="gridbg"></div>
<div class="htitle" id="wt"><div class="k">2022 · WINS PER RACE</div><div class="t">TWO TITLES, ONE SEASON</div></div>
<div id="wr1" style="position:absolute; left:120px; top:400px; opacity:0;">
  <div class="lab" style="font-size:26px;">Italian F4</div>
  <div style="display:flex; flex-wrap:wrap; width:1260px; margin-top:16px;">{dots("wa", 13, 20, 0)}</div>
  <div style="position:absolute; left:1300px; top:20px; white-space:nowrap;" class="bebas"><span class="gold" style="font-size:120px;">13</span><span style="font-size:60px;"> / 20</span></div>
</div>
<div id="wr2" style="position:absolute; left:120px; top:640px; opacity:0;">
  <div class="lab" style="font-size:26px;">German F4</div>
  <div style="display:flex; flex-wrap:wrap; width:1260px; margin-top:16px;">{dots("wb", 9, 15, 0)}</div>
  <div style="position:absolute; left:1300px; top:20px; white-space:nowrap;" class="bebas"><span class="gold" style="font-size:120px;">9</span><span style="font-size:60px;"> / 15</span></div>
</div>""", """
  rise("#wt", 0.0, 24);
  tl.set("#wr1", { opacity: 1 }, 0.3);
  tl.to("#wr1 i", { opacity: 1, duration: 0.12, stagger: 0.07 }, 0.35);
  tl.set("#wr2", { opacity: 1 }, 2.9);
  tl.to("#wr2 i", { opacity: 1, duration: 0.12, stagger: 0.08 }, 2.95);
""")

# ---------------------------------------------------------------- 10 titles + call   101.6-116.2
s0 = 101.6
scene("a1-titles", s0, 116.2, f"""
{V("d18_wet_car", s0)}{V("d19_qatar_straight", s0)}{V("d20_celebrate", s0)}{V("d21_phone_call", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("t1", "FIA Motorsport Games", "UNBEATEN")}
  <div id="t2" class="box" style="left:96px; bottom:200px;"><div class="k">The year after · 2023</div>
    <div class="v" id="t2a" style="font-size:66px;">FR MIDDLE EAST <span class="gold">✓</span></div>
    <div class="v" id="t2b" style="font-size:66px; opacity:0;">FR EUROPE <span class="gold">✓</span></div></div>
  <div id="t3" class="mid" style="font-size:96px;">A CALL THAT RAISED<br/><span class="gold">EYEBROWS</span></div>
</div>""", """
  rise("#t1", 0.4, 30); out("#t1", 3.9, 0.2);
  rise("#t2", 4.34, 30); tl.to("#t2b", { opacity: 1, duration: 0.3 }, 8.4); out("#t2", 10.0, 0.2);
  rise("#t3", 10.4, 36);
""")

# ---------------------------------------------------------------- 11 the skip   116.2-122.9
s0 = 116.2
sh, _ = ladder("K", s0, skip=True)
scene("a1-skip", s0, 122.9, f"""
<div class="gridbg"></div>
<div id="kl" style="position:absolute; inset:0;">{sh}
<!-- F3 box = x 800-1050, y 520-860; FR top-centre (625,615); F2 top-centre (1225,425). Inside #kl so they zoom with the boxes. -->
<svg style="position:absolute; left:0; top:0;" width="1920" height="1080">
  <line id="x3" pathLength="402" x1="806" y1="852" x2="1044" y2="528" stroke="#FCCE20" stroke-width="7" stroke-linecap="round" stroke-dasharray="402" stroke-dashoffset="402"/>
  <path id="arc" pathLength="1000" d="M 625 600 C 700 250, 1225 220, 1225 398" fill="none" stroke="#00A19B" stroke-width="6" stroke-linecap="round" stroke-dasharray="1000" stroke-dashoffset="1000"/>
  <polygon id="arh" points="1225,420 1206,394 1244,394" fill="#00A19B" opacity="0"/>
</svg></div>
<div class="htitle" id="kt"><div class="k">MERCEDES' CALL</div><div class="t">STRAIGHT TO F2 <span class="gold">AT 17</span></div></div>
""", """
  tl.set("#kl [id^=Kr]", { opacity: 1 }, 0);
  tl.set(["#Kf2", "#Kf3"], { scaleY: 0 }, 0);
  tl.set("#kl [id^=Kn]", { opacity: 1 }, 0); tl.set("#Kc4", { color: "#ECE4CC" }, 0);
  tl.set("#Kr2", { opacity: 0.35 }, 0);
  rise("#kt", 0.1, 24);
  tl.to("#x3", { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, 0.9);
  tl.to("#arc", { strokeDashoffset: 0, duration: 1.2, ease: "power2.inOut" }, 1.5);
  tl.to("#arh", { opacity: 1, duration: 0.2 }, 2.6);
  tl.to("#Kf3", { scaleY: 1, duration: 0.5, ease: "power3.out" }, 2.8);
  tl.fromTo("#kl", { scale: 1.0 }, { scale: 1.035, duration: 6.7, ease: "none", transformOrigin: "50% 80%" }, 0);
""")

# ---------------------------------------------------------------- 12 F2   122.9-143.8
s0 = 122.9
scene("a1-f2", s0, 143.8, f"""
{V("d22_prema_f2", s0)}{V("d23_monaco_pair", s0)}{V("d24_monaco_pair2", s0)}{V("d25_fist", s0)}{V("d26_silverstone", s0)}{V("d27_hungary", s0)}{V("d28_eau_rouge", s0)}{V("d29_onboard_ant", s0)}{V("d30_side_by_side", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="e1" class="mid">FOR THE FIRST TIME,<br/><span class="gold">IT WASN'T EASY.</span></div>
  <div id="e2" class="box" style="left:96px; bottom:200px;"><div class="k">Teammate</div><div class="v">OLIVER BEARMAN</div>
    <div style="display:flex; gap:40px; margin-top:12px;"><div><div class="lab dim" style="font-size:28px;">Age</div><div class="bebas gold" style="font-size:56px;">+1 YEAR</div></div>
    <div><div class="lab dim" style="font-size:28px;">Experience</div><div class="bebas gold" style="font-size:56px;">+1 SEASON</div></div></div></div>
  {box("e3", "Silverstone · in the wet", "WIN")}
  {box("e4", "Hungaroring", "WIN")}
  {box("e5", "Spa · Eau Rouge", "PASS ON COLAPINTO", "Through one of the most famous corners in racing")}
</div>""", """
  rise("#e1", 0.3, 36); out("#e1", 2.95, 0.2);
  rise("#e2", 3.25, 30); out("#e2", 8.1, 0.2);
  rise("#e3", 9.94, 24); out("#e3", 12.3, 0.15);
  rise("#e4", 12.48, 24); out("#e4", 14.2, 0.15);
  rise("#e5", 14.38, 24);
""")

# ---------------------------------------------------------------- 13 F2 result chart   143.8-146.8
s0 = 143.8
pos = "".join(f'<div id="p{i}" style="width:200px; height:{360 - i*40}px; background:{"#FCCE20" if i == 6 else "rgba(236,228,204,.12)"}; display:flex; align-items:flex-start; justify-content:center; padding-top:14px; font-family:Bebas Neue; font-size:56px; color:{"#0A0A08" if i == 6 else "rgba(236,228,204,.5)"}; transform-origin:bottom;">P{i}</div>' for i in range(1, 7))
scene("a1-p6", s0, 146.8, f"""
<div class="gridbg"></div>
<div class="htitle" id="pt"><div class="k">FORMULA 2 · 2024 STANDINGS</div><div class="t">FINISHED <span class="gold">SIXTH</span></div></div>
<div style="position:absolute; left:220px; bottom:200px; display:flex; align-items:flex-end; gap:40px;" id="pos">{pos}</div>
""", """
  rise("#pt", 0.05, 24);
  tl.fromTo("#pos > div", { scaleY: 0 }, { scaleY: 1, duration: 0.4, stagger: 0.12, ease: "power3.out" }, 0.1);
""")

# ---------------------------------------------------------------- 14 not ready + Monza + Hamilton   146.8-179.44
s0 = 146.8
scene("a1-monza", s0, 179.44, f"""
{V("d31_headset", s0)}{V("d32_monza_aerial", s0)}{V("d33_get_in", s0)}{V("d34_onboard_monza", s0)}{V("d35_crash", s0)}{V("d36_announce", s0)}{V("d37_presser", s0)}{V("d38_lewis_red", s0)}{V("d39_lewis_arms", s0)}{V("d40_kimi_merc", s0)}{V("d41_helmet_eye", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="m0" class="mid" style="font-size:100px;">BY NORMAL STANDARDS:<br/><span class="gold">NOT READY.</span></div>
  <div id="m1" style="position:absolute; left:96px; top:330px; opacity:0;"><div class="lab gold" style="font-size:30px; letter-spacing:.5em;">ITALIAN GRAND PRIX</div><div class="bebas" style="font-size:200px;">MONZA <span class="gold">2024</span></div></div>
  {box("m2", "FP1 · his home race", "FIRST F1 SESSION", "His first-ever practice in a Formula 1 car", accent="#00A19B")}
  <div id="m3" style="position:absolute; left:96px; bottom:220px; display:flex; opacity:0;">
    <div class="pill" style="background:#FCCE20; color:#0A0A08; font-size:30px;">P1</div><div class="pill" style="background:rgba(10,10,8,.85); font-size:30px;">ANTONELLI · FIRST FLYING LAP</div></div>
  <div id="m4" style="position:absolute; left:96px; bottom:220px; display:flex; opacity:0;">
    <div class="pill" style="background:#ECE4CC; color:#0A0A08; font-size:30px;">LAP 2</div><div class="pill" style="background:rgba(10,10,8,.85); font-size:30px;">CRASH</div></div>
  {box("m5", "The very next day", "CONFIRMED ANYWAY", "", accent="#00A19B")}
  <div id="m6" class="mid">REPLACING<br/><span class="gold">LEWIS HAMILTON</span></div>
  <div id="m7" class="box" style="left:96px; bottom:200px;"><div class="k">Lewis Hamilton</div><div class="v"><span class="gold">7</span> WORLD TITLES</div><div class="v" id="m7b" style="opacity:0;">MOST WINS IN F1 HISTORY</div></div>
  <div id="m8" class="box" style="left:96px; bottom:200px; border-left-color:#00A19B;"><div class="k" style="color:#00A19B;">His replacement</div><div class="v">AGE 18</div><div class="s">Less than one season of Formula 2</div></div>
  <div id="m9" class="big">NO <span class="gold">PRESSURE.</span></div>
</div>""", """
  rise("#m0", 0.0, 0, 0.01); tl.set("#m0", { opacity: 1 }, 0); out("#m0", 2.05, 0.15);
  rise("#m1", 2.3, 40, 0.5); out("#m1", 4.65, 0.2);
  rise("#m2", 5.0, 30); out("#m2", 9.4, 0.2);
  rise("#m3", 9.72, 20); out("#m3", 12.75, 0.15);
  rise("#m4", 13.0, 20); out("#m4", 15.6, 0.15);
  rise("#m5", 15.92, 30); out("#m5", 18.8, 0.2);
  rise("#m6", 19.14, 36); out("#m6", 21.85, 0.2);
  rise("#m7", 22.14, 30); tl.to("#m7b", { opacity: 1, duration: 0.3 }, 23.9); out("#m7", 26.3, 0.2);
  rise("#m8", 26.6, 30); out("#m8", 30.0, 0.2);
  rise("#m9", 31.0, 40);
""")

# ---------------------------------------------------------------- frame C
TAGS = [
    (0.0, 4.6, "ACT I", "THE GAMBLE"), (4.6, 9.6, "BOLOGNA", "2006"), (9.6, 20.9, "FAMILY", "ARCHIVE"),
    (20.9, 30.3, "QUOTE", "KIMI ANTONELLI"), (30.3, 50.0, "KARTING", "ARCHIVE"), (50.0, 54.0, "FAMILY", "ARCHIVE"),
    (54.0, 60.6, "QUOTE", "KIMI ANTONELLI"), (60.6, 66.4, "MERCEDES", "JUNIOR"), (66.4, 71.2, "F4", "ONBOARD"),
    (71.2, 85.0, "DIAGRAM", "THE LADDER"), (85.0, 95.0, "F4", "2021–22"), (95.0, 101.6, "DATA", "2022 SEASON"),
    (101.6, 105.7, "FIA", "MOTORSPORT GAMES 2022"), (105.7, 111.8, "FR", "2023"), (111.8, 116.2, "MERCEDES", "2023"),
    (116.2, 122.9, "DIAGRAM", "THE SKIP"), (122.9, 143.8, "F2", "2024"), (143.8, 146.8, "DATA", "F2 2024"),
    (146.8, 149.0, "MERCEDES", "2024"), (149.0, 162.6, "MONZA", "FP1 · 2024"), (162.6, 168.8, "MERCEDES", "2024"),
    (168.8, 173.3, "HAMILTON", "2007–2024"), (173.3, 179.44, "MERCEDES", "2025 LINE-UP"),
]
FRAME = frame_a(DUR, 1, "ACT I · THE GAMBLE", TAGS)

if __name__ == "__main__":
    from pff_reveal import REVEAL_HEAD, copy_reveal_assets, reveal
    copy_reveal_assets(ROOT)
    SCENES.append(reveal("rv-gamble", 0.0, 4.55, "GAMBLE", kicker="ACT I"))   # covers the old title card (out @4.2)
    write_index(ROOT, SCENES, FRAME, DUR, extra_head=REVEAL_HEAD)
