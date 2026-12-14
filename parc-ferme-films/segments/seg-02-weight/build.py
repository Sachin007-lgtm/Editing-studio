"""Builds seg-02-weight (Act II · The Weight). Frame C. Run:  python build.py
Times = this segment's VO local time. Clip slots in clips_manifest.json."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import frame_a, write_index, strap  # noqa: E402
from pff_parts import CSS, box, load_clips, make_V, quote_card  # noqa: E402

DUR = 157.69
V = make_V(load_clips(ROOT))
SCENES = []


def scene(cid, s0, s1, body, js, css=""):
    SCENES.append((cid, s0, round(s1 - s0, 3), CSS + css, body, js))


def pills(pid, a, b, ca="#FCCE20"):
    return (f'<div id="{pid}" style="position:absolute; left:96px; bottom:220px; display:flex; opacity:0;">'
            f'<div class="pill" style="background:{ca}; color:#0A0A08; font-size:32px;">{a}</div>'
            f'<div class="pill" style="background:rgba(10,10,8,.86); font-size:32px;">{b}</div></div>')


# ---------------------------------------------------------------- title + Melbourne 0-13.1
s0 = 0
scene("a2-title", 0, 13.1, f"""
{V("e01_melb_aerial", s0)}{V("e02_melb_city", s0)}{V("e03_aus_wet", s0)}{V("e04_aus_onboard", s0)}
<div class="ov" id="dim" style="background:rgba(10,10,8,.6); z-index:5;"></div>
<div class="ov" style="z-index:6;">
  <div id="tt" style="position:absolute; left:96px; top:330px;">
    <div class="lab gold" style="font-size:30px; letter-spacing:.5em;">ACT II</div>
    <div id="hl" style="width:520px; height:2px; background:#FCCE20; margin:22px 0 18px;"></div>
    <div class="bebas" style="font-size:230px;">THE WEIGHT</div>
  </div>
  <div class="scrim" id="sc" style="opacity:0;"></div>
  {box("b1", "Melbourne · March 2025", "HIS FIRST GRAND PRIX")}
  <div id="pos" class="box" style="left:96px; bottom:200px;"><div class="k">Treacherous conditions</div>
    <div style="display:flex; align-items:flex-end; gap:34px; margin-top:10px;">
      <div><div class="lab dim" style="font-size:28px;">Start</div><div class="bebas" style="font-size:110px;">P16</div></div>
      <div id="arw" class="bebas gold" style="font-size:90px; padding-bottom:10px;">→</div>
      <div id="fin" style="opacity:0;"><div class="lab gold" style="font-size:28px;">Finish</div><div class="bebas gold" style="font-size:110px;">P4</div></div>
    </div></div>
</div>""", """
  tl.set("#tt", { opacity: 0 }, 0);  /* title now shown by the giant-word reveal */ wipe("#hl", 0.35, 0.7);
  out("#tt", 2.9, 0.3); tl.to("#dim", { opacity: 0, duration: 0.3 }, 3.1); tl.to("#sc", { opacity: 1, duration: 0.3 }, 3.1);
  rise("#b1", 3.2, 30); out("#b1", 7.7, 0.2);
  rise("#pos", 8.0, 30); tl.to("#fin", { opacity: 1, duration: 0.35 }, 11.1);
""")

# ---------------------------------------------------------------- Japan / Miami / Canada 13.1-34.5
s0 = 13.1
scene("a2-rookie", s0, 34.5, f"""
{V("e05_jpn_onboard", s0)}{V("e06_jpn_car", s0)}{V("e07_mia_onboard", s0)}{V("e08_mia_car", s0)}{V("e09_can_team", s0)}{V("e10_head_down", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("j1", "Japan", "LEADS A GRAND PRIX", "…and sets the fastest lap")}
  {box("j2", "Age 18", "YOUNGEST EVER", "To lead a Grand Prix, or to set its fastest lap", accent="#00A19B")}
  {box("j3", "Miami", "SPRINT POLE")}
  {box("j4", "Age 18", "YOUNGEST POLE-SITTER", "For any Formula 1 session", accent="#00A19B")}
  {box("j5", "Canada", "FIRST PODIUM")}
  <div id="j6" class="big">AND THEN?</div>
  <div id="j7" class="big">IT ALL <span class="gold">STOPS.</span></div>
</div>""", """
  rise("#j1", 0.05, 30); out("#j1", 4.6, 0.2);
  rise("#j2", 4.86, 30); out("#j2", 8.1, 0.2);
  rise("#j3", 8.38, 30); out("#j3", 11.3, 0.2);
  rise("#j4", 11.56, 30); out("#j4", 15.6, 0.2);
  rise("#j5", 15.9, 30); out("#j5", 18.6, 0.15);
  rise("#j6", 18.8, 30); out("#j6", 19.85, 0.12);
  rise("#j7", 19.98, 30);
""")

# ---------------------------------------------------------------- Europe 34.5-45.5
s0 = 34.5
races = [("CAN", "P3", True), ("AUT", "0", False), ("GBR", "0", False), ("BEL", "0", False), ("HUN", "PTS", True)]
cells = "".join(
    f'<div id="rc{i}" style="width:250px; opacity:0;"><div class="lab" style="font-size:30px; color:{"#FCCE20" if on else "rgba(236,228,204,.6)"};">{c}</div>'
    f'<div style="height:200px; margin-top:12px; background:{"#FCCE20" if on else "rgba(236,228,204,.08)"}; border:2px solid {"#FCCE20" if on else "rgba(236,228,204,.25)"}; display:flex; align-items:center; justify-content:center; font-family:Bebas Neue; font-size:90px; color:{"#0A0A08" if on else "rgba(236,228,204,.45)"};">{v}</div></div>'
    for i, (c, v, on) in enumerate(races))
scene("a2-europe", s0, 45.5, f"""
{V("e11_imola_onboard", s0)}{V("e12_gravel", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="u1" class="big">THE EUROPEAN SEASON</div>
  <div id="u2" class="big"><span class="gold">MISTAKES.</span></div>
  <div id="u3" class="big"><span class="gold">RETIREMENTS.</span></div>
</div>
<div class="gridbg" id="pg" style="opacity:0; z-index:8;">
  <div class="htitle"><div class="k">POINTS SCORED · 2025</div><div class="t">A LONG WAIT</div></div>
  <div style="position:absolute; left:120px; top:420px; display:flex; gap:40px;">{cells}</div>
  <div id="u4" class="mid" style="left:120px; bottom:120px; font-size:84px;">SO WHAT WAS GOING <span class="gold">WRONG?</span></div>
</div>""", """
  rise("#u1", 0.05, 30); out("#u1", 1.95, 0.12);
  rise("#u2", 2.1, 24); out("#u2", 3.0, 0.1);
  rise("#u3", 3.12, 24); out("#u3", 5.6, 0.15);
  tl.set("#pg", { opacity: 1 }, 5.9);
  tl.to("#rc0", { opacity: 1, duration: 0.25 }, 5.95);
  tl.fromTo(["#rc1", "#rc2", "#rc3"], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.35 }, 6.4);
  tl.fromTo("#rc4", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35 }, 7.7);
  rise("#u4", 9.2, 24);
""")

# ---------------------------------------------------------------- root cause 45.5-60.6
s0 = 45.5
# oscillation diagram: a line swinging between HOLDING BACK and PUSHING TOO HARD, amplitude growing
import math  # noqa: E402
pts = []
for i in range(0, 241):
    x = 220 + i * 6.2
    amp = 30 + i * 0.9
    y = 560 + amp * math.sin(i / 9.0)
    pts.append(f"{x:.1f},{y:.1f}")
poly = " ".join(pts)
scene("a2-overcorrect", s0, 60.6, f"""
{V("e13_crash_again", s0)}
<div class="ov" style="z-index:4;"><div class="scrim"></div>
  <div id="r1" class="mid" style="font-size:100px;">BACK TO THAT FIRST DAY<br/><span class="gold">AT MONZA</span></div></div>
<div class="gridbg" id="og" style="opacity:0; z-index:6;">
  <div class="htitle"><div class="k">BY HIS OWN ADMISSION</div><div class="t">OVERCORRECTING</div></div>
  <div class="lab" style="position:absolute; left:1780px; top:300px; font-size:30px; text-align:right; transform:translateX(-100%); color:#FCCE20;">Pushing too hard</div>
  <div class="lab" style="position:absolute; left:1780px; top:790px; font-size:30px; text-align:right; transform:translateX(-100%); color:#00A19B;">Holding back</div>
  <div style="position:absolute; left:220px; top:559px; width:1500px; height:2px; background:rgba(236,228,204,.3);"></div>
  <div class="lab dim" style="position:absolute; left:1440px; top:580px; font-size:28px;">The limit</div>
  <svg style="position:absolute; left:0; top:0;" width="1920" height="1080"><polyline id="osc" points="{poly}" fill="none" stroke="#FCCE20" stroke-width="5" stroke-dasharray="4200" stroke-dashoffset="4200"/></svg>
</div>
{V("e14_aus_save", s0, 9)}
<div class="ov" style="z-index:10;"><div class="scrim" id="sc5" style="opacity:0;"></div>
  <div id="r2" class="mid" style="font-size:100px; opacity:0;">EVERY MISTAKE FED<br/><span class="gold">THE NEXT ONE.</span></div></div>""", """
  rise("#r1", 0.15, 30); out("#r1", 2.75, 0.12);
  tl.set("#og", { opacity: 1 }, 2.9);
  tl.to("#osc", { strokeDashoffset: 0, duration: 8.4, ease: "none" }, 3.1);
  tl.set("#sc5", { opacity: 1 }, 12.1); rise("#r2", 12.2, 30);
""")

# ---------------------------------------------------------------- quote frustrated 60.6-68.1
QF = "“I was just getting more and more frustrated, because I was thinking too much about the final result.”"
qh, qj = quote_card("qf", "Kimi Antonelli · on 2025", QF, [("f_284.jpg", "50% 25%"), ("f_186.jpg", "70% 40%")], 0.0, 7.5, word_at=0.2)
scene("a2-quote1", 60.6, 68.1, qh, qj)

# ---------------------------------------------------------------- suspension 68.1-81.5
s0 = 68.1


def trace(tid, smooth, color):
    p = []
    for i in range(0, 201):
        x = 900 + i * 4.2
        j = (math.sin(i * 1.7) * 0.6 + math.sin(i * 0.53) * 0.8) * (8 if smooth else 46)
        p.append(f"{x:.1f},{620 + j:.1f}")
    return f'<polyline id="{tid}" points="{" ".join(p)}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="1800" stroke-dashoffset="1800"/>'


scene("a2-suspension", s0, 81.5, f"""
{V("e15_car_corner", s0)}
<div class="ov" style="z-index:4;"><div class="scrim"></div>
  <div id="s1" class="mid" style="font-size:96px;">PART OF THE PROBLEM<br/><span class="gold">WASN'T HIM AT ALL.</span></div></div>
<div class="gridbg" id="sg" style="opacity:0; z-index:6;">
  <div class="htitle"><div class="k">MERCEDES · 2025 UPGRADE</div><div class="t">THE REAR SUSPENSION</div></div>
  <svg style="position:absolute; left:0; top:0;" width="1920" height="1080">
    <g stroke="#ECE4CC" stroke-width="3" fill="none" opacity=".85">
      <circle cx="420" cy="660" r="150"/><circle cx="420" cy="660" r="95" stroke-opacity=".4"/>
      <line x1="420" y1="660" x2="700" y2="520"/><line x1="420" y1="660" x2="700" y2="760"/>
      <line x1="700" y1="520" x2="700" y2="760" stroke-opacity=".5"/>
    </g>
    <g id="arms" stroke="#FCCE20" stroke-width="7" fill="none"><line x1="470" y1="600" x2="720" y2="470"/><line x1="470" y1="720" x2="720" y2="800"/><line x1="560" y1="560" x2="660" y2="740"/></g>
    <text x="900" y="470" font-family="Barlow Condensed" font-weight="600" font-size="30" letter-spacing="6" fill="#ECE4CC" opacity=".7">REAR STABILITY</text>
    <line x1="900" y1="620" x2="1740" y2="620" stroke="rgba(236,228,204,.25)" stroke-width="2"/>
    {trace("tr1", False, "#FCCE20")}{trace("tr2", True, "#00A19B")}
  </svg>
  <div id="s2" class="box" style="left:900px; bottom:160px; opacity:0;"><div class="k">New design</div><div class="v" style="font-size:64px;">CAR UNSETTLED</div></div>
  <div id="s3" class="box" style="left:1330px; bottom:160px; opacity:0; border-left-color:#00A19B;"><div class="k" style="color:#00A19B;">Back to the old one</div><div class="v" style="font-size:64px;">RESULTS RETURN</div></div>
</div>""", """
  rise("#s1", 0.15, 30);
  tl.set("#sg", { opacity: 1 }, 3.5);
  tl.fromTo("#arms", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 3.7);
  tl.to("#tr1", { strokeDashoffset: 0, duration: 2.4, ease: "none" }, 4.2); rise("#s2", 5.6, 20);
  tl.to("#tr1", { opacity: 0.18, duration: 0.4 }, 8.2);
  tl.to("#tr2", { strokeDashoffset: 0, duration: 2.2, ease: "none" }, 8.4); rise("#s3", 9.6, 20);
""")

# ---------------------------------------------------------------- Monza 2025 81.5-94.3
s0 = 81.5
QT = "“Underwhelming.”"
QK = "“I was also afraid that I wouldn't have been able to get out of it.”"
th, tj = quote_card("qt", "Toto Wolff · on Monza 2025", QT, [("f_556.jpg", "55% 30%")], 3.0, 6.8, word_at=1.3, stagger=0.2)
kh, kj = quote_card("qk", "Kimi Antonelli", QK, [("f_632.jpg", "55% 25%"), ("f_284.jpg", "50% 25%")], 6.8, 12.8, word_at=1.0)
scene("a2-monza", s0, 94.3, f"""
{V("e16_monza_grid", s0)}
<div class="ov" style="z-index:4;"><div class="scrim"></div>
  {box("m1", "Italian Grand Prix · 2025", "HIS HOME RACE", "In front of the Italian fans")}</div>
{th}{kh}""", """
  rise("#m1", 0.15, 30);
""" + tj + "\n" + kj, css=".qtx .q { font-size:66px; }")

# ---------------------------------------------------------------- reset + Brazil 94.3-117.6
s0 = 94.3
scene("a2-reset", s0, 117.6, f"""
{V("e17_engineers", s0)}{V("e18_toto_meeting", s0)}{V("e19_kimi_face", s0)}{V("e20_bra_onboard", s0)}{V("e21_bra_start", s0)}{V("e22_bra_onboard2", s0)}{V("e23_max_onboard", s0)}{V("e24_bra_kimi", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="g1" class="big">THEN SOMETHING <span class="gold">CHANGES.</span></div>
  {box("g2", "After the European races", "A TEAM MEETING", "", accent="#00A19B")}
  <div id="g3" class="big">A <span class="gold">RESET.</span></div>
  {box("g4", "Slowly", "THE RESULTS COME BACK")}
  {box("g5", "By the end of the year", "FLASHES", "Of the driver Mercedes believed in", accent="#00A19B")}
  <div id="g6" class="box" style="left:96px; bottom:200px;"><div class="k">Brazil · 2025</div><div class="v">HOLDS OFF VERSTAPPEN</div><div class="s">The four-time world champion, all the way to the flag</div></div>
  {box("g7", "Brazil · 2025", "BACK ON THE PODIUM")}
</div>""", """
  rise("#g1", 0.05, 30); out("#g1", 1.7, 0.12);
  rise("#g2", 1.86, 30); out("#g2", 4.5, 0.15);
  rise("#g3", 4.78, 30); out("#g3", 6.3, 0.12);
  rise("#g4", 6.5, 30); out("#g4", 9.3, 0.15);
  rise("#g5", 9.54, 30); out("#g5", 13.8, 0.15);
  rise("#g6", 14.02, 30); out("#g6", 19.9, 0.15);
  rise("#g7", 20.2, 30);
""")

# ---------------------------------------------------------------- Toto: cannibals 117.6-133.2
s0 = 117.6
QW = "“He was catapulted into F1, and it wasn't easy, even though he had always driven very well. He had to handle the pressure, the media and the expectations.”"
wh, wj = quote_card("qw", "Toto Wolff · looking back", QW, [("f_556.jpg", "55% 30%"), ("f_255.jpg", "55% 35%")], 4.18, 15.6, word_at=0.1)
scene("a2-cannibals", s0, 133.2, f"""
{V("e25_toto_shout", s0)}
<div class="ov" style="z-index:4;"><div class="scrim"></div>
  <div id="c1" class="mid" style="font-size:100px;">THROWN TO<br/><span class="gold">THE CANNIBALS</span></div></div>
{wh}""", """
  rise("#c1", 0.3, 30);
""" + wj, css=".qtx { top:230px; } .qtx .q { font-size:56px; }")

# ---------------------------------------------------------------- standings 133.2-139.9
s0 = 133.2
bars = []
for i in range(1, 8):
    col = "#FCCE20" if i == 7 else ("#00A19B" if i == 4 else "rgba(236,228,204,.12)")
    txt = "#0A0A08" if i in (4, 7) else "rgba(236,228,204,.5)"
    name = {4: "RUSSELL", 7: "ANTONELLI"}.get(i, "")
    bars.append(f'<div style="display:flex; flex-direction:column; align-items:center; gap:14px;"><div id="sb{i}" style="width:170px; height:{400 - i * 38}px; background:{col}; display:flex; justify-content:center; padding-top:12px; font-family:Bebas Neue; font-size:56px; color:{txt}; transform-origin:bottom;">P{i}</div><div class="lab" style="font-size:28px; color:{col if name else "transparent"}; height:34px;">{name}</div></div>')
scene("a2-standings", s0, 139.9, f"""
<div class="gridbg"></div>
<div class="htitle" id="st"><div class="k">2025 DRIVERS' CHAMPIONSHIP</div><div class="t">ROOKIE YEAR: <span class="gold">SEVENTH</span></div></div>
<div style="position:absolute; left:160px; bottom:150px; display:flex; align-items:flex-end; gap:36px;">{"".join(bars)}</div>
<div id="st2" class="box" style="left:1240px; bottom:640px; border-left-color:#00A19B;"><div class="k" style="color:#00A19B;">Solid. But…</div><div class="v" style="font-size:66px;">3 PLACES BEHIND<br/>RUSSELL</div></div>
""", """
  rise("#st", 0.05, 24);
  tl.fromTo("[id^=sb]", { scaleY: 0 }, { scaleY: 1, duration: 0.4, stagger: 0.1, ease: "power3.out" }, 0.2);
  rise("#st2", 3.5, 24);
""")

# ---------------------------------------------------------------- verdict quote 139.9-148.5
QV = "“I'm quite happy with the season, but mostly I'm happy with how much I grew and how much I matured as a person.”"
vh, vj = quote_card("qv", "Kimi Antonelli · his verdict on 2025", QV, [("f_632.jpg", "55% 25%"), ("f_284.jpg", "50% 25%")], 0.0, 8.6, word_at=1.8)
scene("a2-verdict", 139.9, 148.5, vh, vj)

# ---------------------------------------------------------------- not yet 148.5-157.69
s0 = 148.5
scene("a2-notyet", s0, DUR, f"""
{V("e26_kimi_side", s0)}{V("e27_merc_star", s0)}{V("e28_onboard_new", s0)}
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="n1" class="mid" style="font-size:96px;">NOBODY WAS CALLING HIM<br/>A FUTURE CHAMPION.</div>
  <div id="n2" class="big"><span class="gold">NOT YET.</span></div>
  <div id="n3" class="mid" style="font-size:96px;">THE CHANGE WOULD<br/><span class="gold">SUIT HIM PERFECTLY.</span></div>
</div>""", """
  rise("#n1", 0.0, 30); out("#n1", 2.25, 0.12);
  rise("#n2", 2.38, 30); out("#n2", 3.25, 0.15);
  rise("#n3", 6.2, 30);
""")

TAGS = [
    (0.0, 3.2, "ACT II", "THE WEIGHT"), (3.2, 13.1, "AUS", "MAR 2025"), (13.1, 21.4, "JPN", "2025"),
    (21.4, 28.96, "MIA", "2025"), (28.96, 34.5, "CAN", "2025"), (34.5, 40.4, "EUROPE", "2025"), (40.4, 45.5, "DATA", "2025 RESULTS"),
    (45.5, 48.4, "MONZA", "FP1 · 2024"), (48.4, 57.6, "DIAGRAM", "ILLUSTRATIVE"), (57.6, 60.6, "AUS", "2025"),
    (60.6, 68.1, "QUOTE", "KIMI ANTONELLI"), (68.1, 71.6, "MERCEDES", "2025"), (71.6, 81.5, "DIAGRAM", "ILLUSTRATIVE"),
    (81.5, 84.5, "ITA", "SEP 2025"), (84.5, 94.3, "QUOTE", "MONZA 2025"), (94.3, 100.8, "MERCEDES", "2025"),
    (100.8, 117.6, "BRA", "NOV 2025"), (117.6, 133.2, "QUOTE", "TOTO WOLFF"), (133.2, 139.9, "DATA", "2025 STANDINGS"),
    (139.9, 148.5, "QUOTE", "KIMI ANTONELLI"), (148.5, 157.69, "MERCEDES", "2026 →"),
]
FRAME = frame_a(DUR, 2, "ACT II · THE WEIGHT", TAGS)

if __name__ == "__main__":
    from pff_reveal import REVEAL_HEAD, copy_reveal_assets, reveal
    copy_reveal_assets(ROOT)
    SCENES.append(reveal("rv-weight", 0.0, 3.2, "WEIGHT", kicker="ACT II"))   # covers the old title card (out @2.9)
    write_index(ROOT, SCENES, FRAME, DUR, extra_head=REVEAL_HEAD)
