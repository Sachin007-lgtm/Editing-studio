"""Builds seg-05-crown (Act IV in the VO · The Crown). Frame C. Absolute times; run: python build.py"""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import frame_a  # noqa: E402
from pff_act import TEAL, Act, card, seq, tbox, title_block, title_js  # noqa: E402
from pff_parts import box, quote_card  # noqa: E402

DUR = 96.2
A = Act(ROOT, DUR, [
    ("k01_mex", "75g-CHdWTTQ", 919.2, 0.0, 3.2), ("k02_mex_grid", "tIiRK7hKScU", 3.2, 3.2, 6.3),
    ("k03_helmet", "75g-CHdWTTQ", 927.2, 6.3, 7.4, "1742:980:89:100"), ("k04_eyes", "75g-CHdWTTQ", 923.2, 7.4, 10.9),
    ("k05_start", "tIiRK7hKScU", 7.2, 10.9, 13.2, "1600:900:160:100"), ("k06_onboard", "tIiRK7hKScU", 83.2, 13.2, 14.8, "1440:810:400:150"),
    ("k07_leclerc", "tIiRK7hKScU", 279.2, 14.8, 18.4), ("k08_flag", "tIiRK7hKScU", 399.2, 18.4, 21.1, "1280:720:440:60"),
    ("k09_cockpit", "tIiRK7hKScU", 415.2, 21.1, 25.1, "1280:720:300:150"), ("k10_fist", "75g-CHdWTTQ", 931.2, 25.1, 30.0), ("k10b_leclerc", "tIiRK7hKScU", 443.2, 30.0, 30.9),
    ("k11_hugflag", "75g-CHdWTTQ", 939.2, 52.0, 56.0), ("k12_flag2", "75g-CHdWTTQ", 959.2, 56.0, 59.6),
    ("k13_champagne", "75g-CHdWTTQ", 947.2, 59.6, 62.4), ("k14_shoulders", "75g-CHdWTTQ", 950.4, 62.4, 67.0),
    ("k15_podium", "tIiRK7hKScU", 455.2, 67.0, 71.5, "1440:810:400:100"),
    ("k16_handshake", "75g-CHdWTTQ", 943.2, 76.8, 80.5), ("k17_hug", "tIiRK7hKScU", 435.2, 80.5, 84.8, "1280:720:300:150"),
    ("k18_team", "75g-CHdWTTQ", 963.2, 84.8, 89.6),
])

# ---------------------------------------------------------------- title + race 0-30.9
A.scene("a5-race", 0, 30.9, title_block("ACT IV", "THE CROWN") + f"""
<div class="ov" style="z-index:6;"><div class="scrim" id="sc" style="opacity:0;"></div>
  {box("c1", "Mexico City · November 2026", "ALL HE NEEDS: NINTH")}
  <div id="c2" class="mid">ON PAPER,<br/><span class="gold">IT'S NOTHING.</span></div>
  {tbox("c3", "But he admits", "MORE TENSE THAN USUAL")}
  {box("c4", "Qualifies fourth", "LIGHTS OUT")}
  <div id="c5" class="mid">HE DOESN'T<br/><span class="gold">PLAY IT SAFE.</span></div>
  {box("c6", "He races", "TAKES P3 FROM LECLERC")}
  <div id="c7" class="mid">THEN THE<br/><span class="gold">CHEQUERED FLAG.</span></div>
  <div id="c8" style="position:absolute; left:96px; bottom:200px; opacity:0;">
    <div class="cap gold">Andrea Kimi Antonelli</div>
    <div class="bebas" style="font-size:150px; line-height:.9; margin-top:10px;">CHAMPION<br/>OF THE WORLD.</div></div>
  <div id="c9" style="position:absolute; left:96px; bottom:200px; opacity:0;">
    <div class="bebas gold" style="font-size:190px; line-height:.9;">20 YEARS, 68 DAYS</div>
    <div id="c9b" class="bebas" style="font-size:80px; margin-top:16px; opacity:0;">THE YOUNGEST CHAMPION IN F1 HISTORY</div></div>
</div>""", '  tl.set("#tt", { opacity: 0 }, 0); tl.to("#dim", { opacity: 0, duration: 0.3 }, @3.1);' + "\n  tl.to(\"#sc\", { opacity: 1, duration: 0.3 }, @3.1);\n" + seq(
    ("#c1", 3.2, 6.2), ("#c2", 6.3, 7.4), ("#c3", 7.45, 10.8), ("#c4", 10.9, 13.15), ("#c5", 13.2, 14.75),
    ("#c6", 14.8, 18.35), ("#c7", 18.4, 21.0), ("#c8", 21.1, 25.0), ("#c9", 25.1, None))
    + "\n  rise(\"#c9b\", @27.8, 20);")

# ---------------------------------------------------------------- youngest champions 30.9-52
champs = [("ANTONELLI", "2026", 20, "#FCCE20"), ("VETTEL", "2010", 23, "rgba(236,228,204,.3)"),
          ("HAMILTON", "2008", 23, "rgba(236,228,204,.3)"), ("ALONSO", "2005", 24, "rgba(236,228,204,.3)")]
order = [3, 0, 1, 2]  # reveal order index into rows below
rows = "".join(f'<div id="yc{i}" style="display:flex; align-items:center; gap:30px; margin-bottom:34px; opacity:0;"><div style="width:330px;"><div class="bebas" style="font-size:64px; line-height:1; color:{"#FCCE20" if i == 0 else "#ECE4CC"};">{n}</div><div class="cap" style="color:rgba(236,228,204,.6);">First title · {y}</div></div>'
               f'<div id="yb{i}" style="width:{a * 52}px; height:100px; background:{c}; transform-origin:left; display:flex; align-items:center; justify-content:flex-end; padding-right:22px; font-family:Bebas Neue; font-size:72px; color:{"#0A0A08" if i == 0 else "#ECE4CC"};">{a}</div></div>'
               for i, (n, y, a, c) in enumerate(champs))
yh, yj = card("yc", 30.9, 52.0, f"""
  <div class="htitle"><div class="k">AGE AT FIRST WORLD TITLE</div><div class="t">YOUNGEST BY <span class="gold">MORE THAN THREE YEARS</span></div></div>
  <div style="position:absolute; left:160px; top:380px;">{rows}</div>""", z=9)
A.scene("a5-youngest", 30.9, 52.0, yh, yj + """
  tl.to("#yc1", { opacity: 1, duration: 0.3 }, @32.6); tl.fromTo("#yb1", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power3.out" }, @32.7);
  tl.to("#yc2", { opacity: 1, duration: 0.3 }, @40.2); tl.fromTo("#yb2", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power3.out" }, @40.3);
  tl.to("#yc3", { opacity: 1, duration: 0.3 }, @45.6); tl.fromTo("#yb3", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power3.out" }, @45.7);
  tl.to("#yc0", { opacity: 1, duration: 0.3 }, @49.7); tl.fromTo("#yb0", { scaleX: 0 }, { scaleX: 1, duration: 0.7, ease: "power3.out" }, @49.8);
""")

# ---------------------------------------------------------------- records + podium 52-71.5
A.scene("a5-podium", 52.0, 71.5, f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("d1", "Another first", "THE FIRST CHAMPION BORN THIS CENTURY")}
  {tbox("d2", "And the first since Alberto Ascari · 1953", "AN ITALIAN WORLD CHAMPION")}
  {box("d3", "On the podium", "LIFTED BY VERSTAPPEN & HAMILTON")}
  {tbox("d4", "Lewis Hamilton", "THE MAN WHOSE SEAT HE TOOK")}
</div>""", seq(("#d1", 52.1, 55.5), ("#d2", 55.6, 59.5), ("#d3", 62.6, 68.4), ("#d4", 68.5, None)))

# ---------------------------------------------------------------- Hamilton + Bonnington 71.5-96.2
s0 = 71.5
QH = "“He's incredibly impressive … and deserves to be world champion.”"
hh, hj = quote_card("qh", "Lewis Hamilton", QH, [("ham.jpg", "50% 20%")], 0.0, 76.8 - s0, word_at=0.3)
QB = "“I feel privileged to work with him and to put up with his pranks and tricks, including the water pistols and the rest.”"
bh, bj = quote_card("qb", "Peter Bonnington · race engineer", QB, [("bono.jpg", "55% 20%")], 89.6 - s0, DUR - s0, word_at=0.2)
A.scene("a5-quotes", s0, DUR, hh + bh + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("e1", "Peter Bonnington · race engineer", "GUIDED HAMILTON TO SIX TITLES")}
  {box("e2", "His verdict", "“A VERY SPECIAL DAY”")}
  <div id="e3" class="mid">THEN, A LINE THAT TELLS YOU<br/><span class="gold">WHO THIS CHAMPION IS.</span></div>
</div>""", hj + "\n" + bj + "\n" + seq(("#e1", 76.9, 80.4), ("#e2", 80.5, 84.7), ("#e3", 84.9, 89.6)),
           css=".qtx { top:260px; } .qtx .q { font-size:60px; }")

TAGS = [(0.0, 3.2, "ACT IV", "THE CROWN"), (3.2, 30.9, "MEX", "NOV 2026"), (30.9, 52.0, "DATA", "RECORD"),
        (52.0, 71.5, "MEX", "NOV 2026"), (71.5, 76.8, "QUOTE", "LEWIS HAMILTON"), (76.8, 89.6, "MEX", "NOV 2026"),
        (89.6, DUR, "QUOTE", "PETER BONNINGTON")]
FRAME = frame_a(DUR, 5, "ACT IV · THE CROWN", TAGS)

if __name__ == "__main__":
    from pff_reveal import reveal
    A.write(FRAME, reveals=[reveal("rv-crown", 0.0, 3.2, "CROWN", kicker="ACT IV"),   # covers the old title card (out @2.9)
                            reveal("rv-champ", 22.9, 3.05, "CHAMPION", kicker="MEXICO CITY · 2026", sub="Champion of the world", car=False, fade_in=0.25)])   # VO "champion of the world" 23.1
