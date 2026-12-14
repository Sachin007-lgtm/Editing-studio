"""E03 seg-06 Ending (0.00-107.804 s VO + 4.0 s Credits + 8.0 s End Screen = 119.804 s):
Tom Hart 2027, Daytona 24 Hours, McLaren shadow, Two Abu Dhabis, STAY or GO?, Tuesday 2026 film tease, Credits, End Screen."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1]))
from e03 import (  # noqa: E402
    ACTS_E3, CREAM, CRIMSON, E3_CSS, GOLD, PAPAYA, VO, Act2, art_card, bg, blk,
    chapter, frame_a, head, init_seg, kinetic, make_bgm, monogram_card, photo,
    punch, vs,
)

init_seg(ROOT)
VO_END = 107.804
CRED = 4.0
ES = round(VO_END + CRED, 3)
DUR = round(ES + 8.0, 3)
vo = VO(ROOT)
A = Act2(ROOT, DUR)

ABU26 = "gYVEQWkpIMA"
SPA16 = "3B3-C914d_c"
AUS26 = "lL_d84cN1UY"
DAY_E = "wdrRFkj06g8"
DAY_O = "0NpZBy84Tp8"

P_GP = photo(ROOT, "gp.jpg")
P_MV = photo(ROOT, "verstappen.jpg")

# ---------------------------------------------------------------- 0.00 - 34.15  What happens now: Tom Hart 2027 + Daytona 24 Hours
ch6 = chapter("ch6", 0.0, 1.6, "ENDING", "WHAT HAPPENS NOW?")

th2 = monogram_card(
    "th2", "TH", "Red Bull Racing · 2027", "TOM HART", "FULL-TIME RACE ENGINEER",
    [
        (vo.at("A new voice"), "A new voice — but not a stranger"),
        (vo.at("on the grid"), "Max expects to be on the grid in 2027"),
        (vo.at("until the end of 2028"), "Red Bull contract runs until the end of 2028"),
    ],
    1.6, 19.3, accent=CRIMSON,
)

A.burst("c00_", DAY_E, 10, 160, [19.3, 21.8, 24.3])
k1 = kinetic("k1", [("but look at what he's doing this winter:", vo.at("this winter"), "s"), ("/", 0, ""), ("DAYTONA 24 HOURS.", vo.at("end of January"), "Bg")], 19.3, 24.3)
ar_dy = art_card(ROOT, "ardy", "a_daytona", "RacingNews365 · Jake Nichol", "December 2026", 24.3, 29.7, mark_t=24.9)
A.burst("c01_", DAY_O, 10, 118, [29.7, 31.9, 34.15])
p1 = punch("p1", "24", "Hours · Mercedes-AMG · Verstappen Racing", vo.at("second 24"), 34.15, unit=" HR", size=310)

h, j = blk(ch6, th2, k1, ar_dy, p1)
A.scene("s0-next", 0.0, 34.15, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 34.15 - 79.70  Golden era gone + McLaren shadow + Two Abu Dhabis
g1, g1j = bg("g1", 34.15, 41.7, 6)
he1 = head("he1", "THE PEOPLE WHO BUILT RED BULL'S GOLDEN ERA: <span style='color:#E10600;'>GONE.</span>", vo.at("Golden Era"), top=230, size=106)
he2 = head("he2", "THE VOICE IN HIS EAR FOR ALL FOUR TITLES: <span class='gold'>GONE TOO.</span>", vo.at("four titles"), top=520, size=106)
g1_blk = (g1 + he1[0] + he2[0] + "</div>", "\n".join([g1j, he1[1], he2[1]]))

A.burst("c02_", DAY_E, 40, 180, [41.7, 45.0, 48.2, 51.4])
k2 = kinetic("k2", [("racing sports cars in his spare time", vo.at("racing sports cars"), "s"), ("/", 0, ""), ("WHILE HIS TEAM REBUILDS AROUND HIM.", vo.at("team rebuilds"), "Bg")], 41.7, 51.4)

g2, g2j = bg("g2", 51.4, 61.1, 7)
ft = (
    f"<div id='fs1' style='position:absolute; left:160px; top:220px; width:760px; height:360px; border:3px solid {CRIMSON}; padding:34px; opacity:0;'>"
    f"<div class='pn-k' style='color:{CRIMSON};'>Option A</div>"
    f"<div class='bebas' style='font-size:112px; line-height:.92; margin-top:16px;'>STAYS AT<br/>RED BULL</div>"
    f"<div style='font-family:Barlow; font-size:28px; color:rgba(236,228,204,.72); margin-top:16px;'>Wins again with a new voice</div></div>"
    f"<div id='fs2' style='position:absolute; left:1000px; top:220px; width:760px; height:360px; border:3px solid {PAPAYA}; padding:34px; opacity:0;'>"
    f"<div class='pn-k' style='color:{PAPAYA};'>Option B</div>"
    f"<div class='bebas' style='font-size:112px; line-height:.92; margin-top:16px; color:{PAPAYA};'>FOLLOWS<br/>THAT VOICE</div>"
    f"<div style='font-family:Barlow; font-size:28px; color:rgba(236,228,204,.72); margin-top:16px;'>Somewhere else</div></div>"
    f"<div id='fsm' class='bebas' style='position:absolute; left:160px; top:660px; font-size:116px; opacity:0;'>"
    f"REMEMBER: GP'S NEW TEAM IS <span style='color:{PAPAYA};'>McLAREN.</span></div>"
)
ftj = "\n".join([
    g2j,
    f'  rise("#fs1", @{vo.at("Maybe Max stays")}, 30);',
    f'  rise("#fs2", @{vo.at("Maybe one day")}, 30);',
    f'  tl.fromTo("#fsm", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, @{vo.at("Remember")});',
])
g2_blk = (g2 + ft + "</div>", ftj)

v_ab = vs(
    "vab", 61.1, 75.9,
    ("2025", "ABU DHABI", "“We showed them one final time”", CREAM),
    ("2026", "ABU DHABI", "The real final time · 12 months later", GOLD),
    t_right=vo.at("real final time"),
    title="Two Abu Dhabis · one year apart",
)

A.clip("c03", SPA16, 0, 0, 75.9, 77.8, src_in=194.2)
A.clip("c04", ABU26, 444, 462, 77.8, 79.7)
k3 = kinetic("k3", [("THEIR STORY STARTED WITH A WIN.", vo.at("started with a win"), "B"), ("/", 0, ""), ("AND IT ENDED WITH ONE.", vo.at("ended with one"), "Bg")], 75.9, 79.7)

h, j = blk(g1_blk, k2, g2_blk, v_ab, k3)
A.scene("s1-future", 34.15, 79.7, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 79.70 - VO_END  STAY or GO? + Tuesday 2026 season film tease
g3, g3j = bg("g3", 79.7, 90.0, 7)
hcta = head("hcta", "DOES MAX STAY AT RED BULL <span class='gold'>WITHOUT GP?</span>", vo.at("Does Max stay"), top=170, size=108)
sg = (
    f"<div id='bxS' style='position:absolute; left:160px; top:360px; width:760px; height:330px; border:3px solid {CRIMSON}; opacity:0;'>"
    f"<div class='pn-k' style='margin:26px 30px 0; color:{CRIMSON};'>Stays with Tom Hart &amp; rebuilds</div>"
    f"<div class='bebas' style='font-size:200px; margin:6px 30px; color:{CRIMSON};'>STAY</div></div>"
    f"<div id='bxG' style='position:absolute; left:1000px; top:360px; width:760px; height:330px; border:3px solid {GOLD}; opacity:0;'>"
    f"<div class='pn-k' style='margin:26px 30px 0;'>The beginning of the end</div>"
    f"<div class='bebas' style='font-size:200px; margin:6px 30px; color:{GOLD};'>GO</div></div>"
    f"<div id='bxW' class='bebas' style='position:absolute; left:160px; top:760px; font-size:86px; opacity:0;'>ONE WORD IN THE COMMENTS.</div>"
)
sgj = "\n".join([
    g3j, hcta[1],
    f'  rise("#bxS", @{vo.at("Does Max stay")}, 30);',
    f'  rise("#bxG", @{vo.at("beginning of the end")}, 30);',
    f'  rise("#bxW", @{vo.at("Tell us in one word")}, 20);',
    f'  tl.to("#bxS", {{ scale: 1.04, duration: 0.28, yoyo: true, repeat: 1 }}, @{vo.at("Stay or go")});',
    f'  tl.to("#bxG", {{ scale: 1.04, duration: 0.28, yoyo: true, repeat: 1 }}, @{round(vo.at("Stay or go") + 0.55, 3)});',
])
g3_blk = (g3 + hcta[0] + sg + "</div>", sgj)

A.burst("c05_", AUS26, 20, 120, [90.0, 93.0, 96.0, 99.5, 103.5, VO_END])
k4 = kinetic("k4", [("this film wasn't on our schedule.", vo.at("wasn't on our schedule"), "s"), ("/", 0, ""), ("SOME STORIES JUST DON'T WAIT.", vo.at("don't wait"), "Bg")], 90.0, 95.5)
k5 = kinetic("k5", [("OUR 2026 SEASON FILM:", vo.at("2026 season"), "B"), ("/", 0, ""), ("LANDS TUESDAY.", vo.at("lands on Tuesday"), "Bg"), ("/", 0, ""), ("Subscribe so you don't miss it.", vo.at("Subscribe"), "s")], 95.5, VO_END)

h, j = blk(g3_blk, k4, k5)
A.scene("s2-cta", 79.7, VO_END, h, j, css=E3_CSS)

# ---------------------------------------------------------------- VO_END - ES  Standalone Credits Slide (4.0 s)
CREDITS = [
    ("Footage", "Formula 1 · IMSA / Verstappen Racing"),
    ("Music", "Kevin MacLeod (incompetech.com) · CC BY 4.0"),
    ("Photos", "Wikimedia Commons · credited in description"),
    ("Sources", "Reuters · F1.com · ESPN · TSN · The Race · GPblog · GPFans · Motorsport.com · RacingNews365"),
]
crows = "".join(f'<div class="cr" id="cr{i}"><div class="crk">{k}</div><div class="crv">{v}</div></div>' for i, (k, v) in enumerate(CREDITS))
A.scene(
    "s3-credits", VO_END, ES,
    f"""<div id="cw" style="position:absolute; inset:0; background:#0A0A08; opacity:0; z-index:9;">
  <div style="position:absolute; left:0; right:0; top:300px; text-align:center;">
    <div class="pn-k" style="font-size:24px; letter-spacing:.5em; color:#FCCE20;">Credits</div>
    <div style="width:90px; height:2px; background:#FCCE20; margin:26px auto 44px;"></div>
    {crows}
  </div>
</div>""",
    f"""  tl.to("#cw", {{ opacity: 1, duration: 0.45, ease: "power1.out" }}, 0);
  tl.fromTo(".cr", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.4, stagger: 0.12, ease: "power2.out" }}, 0.25);
  tl.to("#cw", {{ opacity: 0, duration: 0.45, ease: "power1.inOut" }}, {round(CRED - 0.45, 3)});""",
    css="""
.cr { display:flex; justify-content:center; gap:28px; margin-bottom:22px; }
.cr .crk { width:260px; text-align:right; font-family:"Barlow Condensed"; font-weight:600; font-size:26px; letter-spacing:.24em; text-transform:uppercase; color:rgba(236,228,204,.5); }
.cr .crv { width:1040px; text-align:left; font-family:"Barlow"; font-weight:500; font-size:28px; color:#ECE4CC; }
""",
)

# ---------------------------------------------------------------- ES - DUR  8.0 s Clean YouTube End Screen (right box open for YouTube card)
A.scene(
    "s4-endscreen", ES, DUR,
    """<div id="es" style="position:absolute; inset:0; z-index:9;">
  <div style="position:absolute; left:130px; top:280px; width:820px;">
    <div id="uk" class="pn-k" style="font-size:26px; letter-spacing:.4em; color:#FCCE20; opacity:0;">2026 Season Film · Lands Tuesday</div>
    <div id="ut" class="bebas" style="font-size:128px; line-height:.92; margin-top:24px; opacity:0;">STAY<br/>OR <span class="gold">GO?</span></div>
    <div id="ul" style="width:110px; height:3px; background:#E10600; margin:38px 0 30px; transform-origin:left;"></div>
    <div id="un" style="font-family:'Barlow'; font-size:30px; color:rgba(236,228,204,.75); opacity:0;">Drop one word in the comments. Subscribe for Tuesday's 2026 season film.</div>
  </div>
  <div id="tz" style="position:absolute; left:1010px; top:300px; width:800px; height:450px; border:2px solid rgba(252,206,32,.85); opacity:0;"></div>
</div>""",
    """  rise("#uk", 0.15, 16, 0.4); rise("#ut", 0.35, 30, 0.6);
  tl.fromTo("#ul", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power2.out" }, 0.9);
  tl.to("#un", { opacity: 1, duration: 0.5 }, 1.4);
  tl.fromTo("#tz", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.45);
  tl.to("#es", { opacity: 0, duration: 0.5 }, 7.45);""",
)

A.tag(19.3, 24.3, "DAYTONA 24H", "VERSTAPPEN RACING")
A.tag(29.7, 34.15, "DAYTONA 24H", "MERCEDES-AMG GT3")
A.tag(41.7, 51.4, "DAYTONA", "JANUARY 2027")
A.tag(75.9, 79.7, "2016 → 2026", "MAX & GP")
A.tag(90.0, VO_END, "UP NEXT", "2026 SEASON FILM · TUESDAY")

if __name__ == "__main__":
    make_bgm(ROOT, [("Long_Road_Ahead_B.mp3", 0.0, 0.0, DUR)], DUR)
    FRAME = frame_a(DUR, 6, tags=A.tags, acts=ACTS_E3, strip=((0.25, 4.5), (VO_END - 6.0, VO_END - 0.2)))
    FRAME = FRAME[:5] + (FRAME[5] + f'\n  tl.to([".br", ".hmark", ".prog", ".sh-t", ".sh-b"], {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {VO_END - 0.2});',) + FRAME[6:]
    A.write(FRAME)
