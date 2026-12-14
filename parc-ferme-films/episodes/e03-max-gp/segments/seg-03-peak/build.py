"""E03 seg-03 Act III: The Peak (0.00-100.365 s): Abu Dhabi 2021, 4 titles, 19 wins, GP promotions, 70+ vs 83."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1]))
from e03 import (  # noqa: E402
    ACTS_E3, CREAM, CRIMSON, E3_CSS, GOLD, VO, Act2, art_card, bg, blk,
    chapter, frame_a, head, init_seg, kinetic, make_bgm, panel, pff_quote,
    photo, punch, vs,
)

init_seg(ROOT)
DUR = 100.365
vo = VO(ROOT)
A = Act2(ROOT, DUR)

ABU21 = "7QJ-N-AQJYc"
SPA23 = "C6h7NnkX7hk"
GPINT = "Fv-W-KNEiLc"
ABU25 = "S-LMSpzlnc0"

P_GP = photo(ROOT, "gp.jpg")
P_MV = photo(ROOT, "verstappen.jpg")
P_LH = photo(ROOT, "hamilton.jpg")

# ---------------------------------------------------------------- 0.00 - 41.40  Act III + Abu Dhabi 2021
ch3 = chapter("ch3", 0.0, 2.25, "ACT III", "THE PEAK")
A.burst("c00_", ABU21, 0, 50, [2.25, 5.2, 8.15])
A.burst("c01_", ABU21, 90, 200, [8.15, 11.4, 14.8, 17.8, 20.7])
A.burst("c02_", ABU21, 240, 325, [20.7, 23.4, 26.2, 29.0])

k1 = kinetic("k1", [("arguing on the radio is fun.", vo.at("Arguing on the radio"), "s"), ("/", 0, ""), ("IT ONLY MATTERS", vo.at("only matters"), "B"), ("BECAUSE OF WHAT CAME WITH IT.", vo.at("what came with it"), "Bg")], 2.25, 8.15)
k2 = kinetic("k2", [("ABU DHABI, 2021.", vo.at("Abu Dhabi"), "Bg"), ("/", 0, ""), ("LEVEL ON POINTS.", vo.at("level on points"), "B")], 8.15, 18.8)
k3 = kinetic("k3", [("Hamilton is in control.", vo.at("Hamilton is in control"), "s"), ("/", 0, ""), ("LATE SAFETY CAR.", vo.at("safety car"), "Bg"), ("EVERYTHING CHANGES.", vo.at("changes everything"), "B")], 18.8, 29.0)

q1 = pff_quote(
    "q1", "Red Bull Team Radio · Abu Dhabi GP 2021", "GIANPIERO LAMBIASE",
    "“This is it, mate. This is it.”", [(P_GP, "50% 20%")],
    29.0, 31.35, hl=("This", "is", "it,"), size=82, accent=CRIMSON,
)

A.burst("c03_", ABU21, 338, 428, [31.35, 33.9, 36.75])
k4 = kinetic("k4", [("VERY LAST LAP:", vo.at("very last lap"), "sg"), ("/", 0, ""), ("FIRST WORLD CHAMPIONSHIP.", vo.at("first world championship"), "Bg")], 31.35, 36.75)

q2 = pff_quote(
    "q2", "Red Bull Team Radio · Abu Dhabi GP 2021", "GIANPIERO LAMBIASE",
    "“Oh my lord, Max!”", [(P_GP, "50% 20%")],
    36.75, 41.4, hl=("Oh", "my", "lord,", "Max!”"), size=96, accent=GOLD,
)
h, j = blk(ch3, k1, k2, k3, q1, k4, q2)
A.scene("s0-ad21", 0.0, 41.4, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 41.40 - 75.65  Dominance (2021-2024, 19 wins) + GP promotions
A.burst("c04_", ABU21, 430, 478, [41.4, 44.3, 47.15])
k5 = kinetic("k5", [("Max hoped they could work together", vo.at("hoped they could"), "s"), ("/", 0, ""), ("ANOTHER 10 OR 15 YEARS.", vo.at("10 or 15"), "Bg")], 41.4, 47.15)

g1, g1j = bg("g1", 47.15, 56.2, 6)
hd1 = head("hd1", "FOUR DRIVERS' TITLES <span class='gold'>IN A ROW</span>", vo.at("Four drivers"), top=190, size=136)
yrs = ("<div style='position:absolute; left:160px; top:430px; display:flex; gap:36px;'>"
       + "".join(
           f"<div id='yr{i}' style='width:370px; height:320px; border:3px solid {CRIMSON if i == 3 else GOLD}; "
           f"background:rgba(252,206,32,.06); display:flex; flex-direction:column; justify-content:center; align-items:center; opacity:0;'>"
           f"<div class='pn-k' style='color:{GOLD}; font-size:24px;'>TITLE #{i + 1}</div>"
           f"<div class='bebas' style='font-size:150px; color:{CREAM}; line-height:.95; margin-top:8px;'>{y}</div></div>"
           for i, y in enumerate(("2021", "2022", "2023", "2024"))
       ) + "</div>")
t4 = vo.at("Four drivers")
yrj = "\n".join([g1j, hd1[1]] + [
    f'  tl.fromTo("#yr{i}", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, @{round(t4 + 0.4 + i * 0.45, 3)});'
    for i in range(4)
])
g1_blk = (g1 + hd1[0] + yrs + "</div>", yrj)

A.burst("c05_", SPA23, 300, 470, [56.2, 58.2, 60.2])
p1 = punch("p1", "19", "Grand Prix wins in 2023 alone", vo.at("19 races") - 0.1, 60.2, count=(0, 19), size=330)

A.clip("p01", ABU21, 272, 298, 65.2, 69.8, panel=True)
A.clip("p02", ABU25, 250, 296, 69.8, 74.6, panel=True)
pn_gp = panel(
    "pngp", 60.2, 75.65,
    [
        (60.3, "HEAD OF RACE ENGINEERING", "Promoted · 2022", GOLD),
        (vo.at("In 2024"), "HEAD OF RACING", "Wider trackside operation · still in Max's ear every Sunday", CRIMSON),
    ],
    [
        (60.2, 65.2, "img", P_GP, "50% 20%"),
        (65.2, 69.8, "clip", "p01", ""),
        (69.8, 74.6, "clip", "p02", ""),
        (74.6, 75.65, "img", P_GP, "50% 15%"),
    ],
    kicker="GP's Expanding Role · Red Bull Racing",
    cap=[(60.2, 65.2, "Gianpiero Lambiase · 2022"), (65.2, 75.65, "Head of Racing · Pit Wall")],
    head_size=118,
)
h, j = blk(k5, g1_blk, p1, pn_gp)
A.scene("s1-dominance", 41.4, 75.65, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 75.65 - 100.365  70+ vs 83, unbreakable, people leave
ar1 = art_card(ROOT, "ar227", "a_227", "GPFans · De Telegraaf", "December 2026", 75.65, 80.35, mark_t=76.2)
v1 = vs(
    "v1", 80.35, 86.5,
    ("70+", "MAX & GP", "Red Bull Racing · 2016–2026", GOLD),
    ("83", "HAMILTON & BONNINGTON", "All-time F1 record · Mercedes", CREAM),
    t_right=vo.at("with 83") - 0.4,
    title="Driver & Race Engineer · Grand Prix Wins",
)

A.burst("c06_", ABU25, 20, 140, [86.5, 89.8, 92.6, 95.4])
k6 = kinetic("k6", [("AT ITS PEAK:", vo.at("at its peak"), "sg"), ("/", 0, ""), ("UNBREAKABLE.", vo.at("unbreakable"), "B")], 86.5, 90.2)
k7 = kinetic("k7", [("THE CAR.", vo.at("had the car"), "B"), ("THE TEAM.", vo.at("had the team"), "B"), ("/", 0, ""), ("THE ONE VOICE HE TRUSTED.", vo.at("one voice he"), "Bg")], 90.2, 95.4)

g2, g2j = bg("g2", 95.4, DUR + 0.4, 7)
hl1 = head("hl1", "BUT THEN, ONE BY ONE&hellip;", vo.at("one by one"), top=280, size=128)
hl2 = head("hl2", "THE PEOPLE AROUND MAX <span style='color:#E10600;'>STARTED TO LEAVE.</span>", vo.at("started to leave"), top=460, size=132)
g2_blk = (g2 + hl1[0] + hl2[0] + "</div>", "\n".join([g2j, hl1[1], hl2[1]]))

h, j = blk(ar1, v1, k6, k7, g2_blk)
A.scene("s2-peak-end", 75.65, DUR, h, j, css=E3_CSS)

A.tag(2.25, 29.0, "ABU DHABI GP", "12 DECEMBER 2021")
A.tag(31.35, 36.75, "ABU DHABI GP", "FINAL LAP")
A.tag(41.4, 47.15, "RED BULL", "WORLD CHAMPIONS")
A.tag(56.2, 60.2, "2023 SEASON", "19 WINS")
A.tag(86.5, 95.4, "RED BULL", "THE PEAK")

if __name__ == "__main__":
    make_bgm(ROOT, [("Heroic_Age.mp3", 0.0, 0.0, DUR)], DUR)
    A.write(frame_a(DUR, 3, tags=A.tags, acts=ACTS_E3, strip=((0.25, 6.0),)))
