"""E03 seg-00 Cold Open (0.00-83.518 s): Abu Dhabi 2026 finale, GP's farewell radio, 11-year bookend, the two questions."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1]))
from e03 import (  # noqa: E402
    ACTS_E3, CREAM, CRIMSON, E3_CSS, GOLD, VO, Act2, bg, blk, frame_a, head,
    init_seg, kinetic, make_bgm, panel, pff_quote, photo, punch, strap, vs,
)

init_seg(ROOT)
DUR = 83.518
vo = VO(ROOT)
A = Act2(ROOT, DUR)

ABU26 = "gYVEQWkpIMA"
ABU21 = "7QJ-N-AQJYc"
SPA16 = "3B3-C914d_c"
BCN22 = "2HczJcxEmQQ"
SPA23 = "C6h7NnkX7hk"
GPRAD = "1_do-S8cRlU"

P_GP = photo(ROOT, "gp.jpg")
P_MV = photo(ROOT, "verstappen.jpg")

# ---------------------------------------------------------------- 0.00 - 20.86  Abu Dhabi 2026 -> lost race -> P6
A.clip("c00", ABU26, 0, 14, 0.0, 2.7)
A.clip("c01", ABU26, 20, 44, 2.7, 5.5)
A.clip("c02", ABU26, 422, 434, 5.5, 7.8)
A.clip("c03", ABU26, 428, 440, 7.8, 10.34)
A.clip("c04", ABU26, 188, 208, 10.34, 13.0)
A.clip("c05", ABU26, 102, 116, 13.0, 15.92)
A.clip("c06", ABU26, 208, 228, 15.92, 18.4)
A.clip("c07", ABU26, 286, 298, 18.4, 20.86)

k1 = kinetic("k1", [("ABU DHABI.", 0.12, "B"), ("/", 0, ""), ("6th of December, 2026", vo.at("6th of December"), "sg")], 0.0, 3.6)
k2 = kinetic("k2", [("the last race", vo.at("The last race"), "s"), ("OF THE YEAR.", vo.at("of the year"), "Bg")], 3.6, 5.5)
p1 = punch("p1", "2", "Laps to go · Verstappen chasing Piastri", vo.at("Two laps to go") - 0.05, 10.34, unit=" LAPS", size=290)
k3 = kinetic("k3", [("an hour earlier,", vo.at("An hour earlier"), "s"), ("/", 0, ""), ("THIS RACE LOOKED LOST.", vo.at("this race looked lost"), "B")], 10.34, 13.0)
k4 = kinetic("k4", [("STEERING HEAVY.", vo.at("steering felt heavy"), "B"), ("/", 0, ""), ("TYRES GONE.", vo.at("tires were gone"), "Bg")], 13.0, 15.92)
p2 = punch("p2", "P6", "Almost brought the car in to retire", vo.at("dropped to 6th") - 0.05, 20.86, size=310)
h, j = blk(k1, k2, p1, k3, k4, p2)
A.scene("s0-open", 0.0, 20.86, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 20.86 - 37.10  the pass, the flag, the voice
A.clip("c08", ABU26, 360, 404, 20.86, 23.2)
A.clip("c09", ABU26, 370, 442, 23.2, 25.0)
A.clip("c10", ABU26, 390, 456, 25.0, 27.62)
A.clip("c11", ABU26, 440, 466, 27.62, 29.3)
A.clip("c12", ABU26, 446, 470, 29.3, 31.92)
A.clip("c13", ABU26, 464, 476, 31.92, 34.5)
A.clip("c14", ABU21, 274, 294, 34.5, 37.1)

p3 = punch("p3", "<1", "Second behind the leader", vo.at("a second behind") - 0.05, 23.2, unit="S", size=310)
k5 = kinetic("k5", [("He waits. He lines it up.", vo.at("He waits"), "s"), ("/", 0, ""), ("PENULTIMATE LAP...", vo.at("penultimate lap"), "B"), ("HE GOES.", vo.at("he goes"), "Bg")], 23.2, 27.62)
k6 = kinetic("k6", [("VERSTAPPEN TAKES THE LEAD.", vo.at("Verstappen takes the lead"), "B"), ("/", 0, ""), ("THE CHEQUERED FLAG.", vo.at("checkered flag"), "Bg")], 27.62, 31.92)
k7 = kinetic("k7", [("and then,", vo.at("And then"), "s"), ("/", 0, ""), ("A VOICE ON THE RADIO.", vo.at("a voice on the radio"), "Bg"), ("/", 0, ""), ("heard for more than ten years", vo.at("more than 10 years"), "s")], 31.92, 37.1)
h, j = blk(p3, k5, k6, k7)
A.scene("s1-finish", 20.86, 37.1, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 37.10 - 58.66  GP farewell quote -> GP panel -> 2016/2026 bookend
q1 = pff_quote(
    "q1",
    "Red Bull Team Radio · Abu Dhabi GP · 6 Dec 2026",
    "GIANPIERO LAMBIASE",
    "“What a beautiful fairytale, mate. You have just summed up the last 11 years. Thank you very much, my friend.”",
    [(P_GP, "50% 20%"), (P_GP, "50% 14%")],
    37.1, 44.36,
    hl=("fairytale,", "11", "years.", "friend.”"),
    size=56, accent=CRIMSON,
)
pn = panel(
    "pn", 44.36, 53.36,
    [
        (44.45, "GIANPIERO LAMBIASE", "Everyone calls him GP", CREAM),
        (vo.at("Everyone calls him GP"), "GP", "Max Verstappen's race engineer", GOLD),
        (vo.at("the last time"), "THE LAST TIME", "He would ever speak to Max on the radio", CRIMSON),
    ],
    [(44.36, 48.86, "img", P_GP, "50% 20%"), (48.86, 53.36, "img", P_MV, "50% 20%")],
    kicker="Red Bull Racing · 2016–2026",
    cap=[(44.36, 48.55, "Gianpiero Lambiase · Pit Wall"), (48.95, 53.36, "Max Verstappen · 11 Seasons")],
    head_size=132,
)
v1 = vs(
    "v1", 53.36, 58.66,
    ("2016", "FIRST RACE TOGETHER", "Spain · Win", GOLD),
    ("2026", "LAST RACE TOGETHER", "Abu Dhabi · Win", CRIMSON),
    t_right=vo.at("Their last race"),
    title="Started with a win · ended with one",
)
h, j = blk(q1, pn, v1)
A.scene("s2-gp", 37.1, 58.66, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 58.66 - 83.518  4 titles, 70+ wins, arguments, the two questions
A.clip("c15", ABU21, 422, 442, 58.66, 61.1)
A.clip("c16", SPA16, 180, 198, 61.1, 63.5)
A.clip("c17", BCN22, 120, 220, 63.5, 66.38)
A.clip("c18", SPA23, 120, 220, 66.38, 68.7)
A.clip("c19", ABU21, 460, 476, 68.7, 71.02)
A.clip("c20", ABU26, 468, 480, 71.02, 73.75)

p4 = punch("p4", "4×", "World Championships together", vo.at("four world championships") - 0.05, 61.1, size=320)
p5 = punch("p5", "70+", "Grand Prix victories together", vo.at("more than 70") - 0.05, 63.5, size=310)
k8 = kinetic("k8", [("and some of the", vo.at("some of the angriest"), "s"), ("ANGRIEST RADIO MESSAGES", vo.at("angriest radio"), "Bg"), ("/", 0, ""), ("in Formula One history.", vo.at("in Formula One history"), "s")], 63.5, 66.38)
k9 = kinetic("k9", [("THEY ARGUED LIVE", vo.at("They argued live"), "B"), ("in front of millions.", vo.at("in front of millions"), "s"), ("/", 0, ""), ("AND THEY KEPT WINNING.", vo.at("and they kept winning"), "Bg")], 66.38, 71.02)
k10 = kinetic("k10", [("so here's the question", vo.at("So here's the question"), "s"), ("/", 0, ""), ("THIS FILM IS GOING TO ANSWER.", vo.at("this film is going"), "B")], 71.02, 73.75)

gq, gqj = bg("gq", 73.75, DUR + 0.5, 7)
q_a = head("qa", "HOW DID TWO PEOPLE WHO FOUGHT THIS OFTEN<br/>BECOME ONE OF <span class='gold'>F1'S GREATEST PARTNERSHIPS?</span>", vo.at("How did two people"), top=240, size=104)
q_b = head("qb", "AND NOW THAT THE VOICE IS GONE&hellip;<br/><span style='color:#E10600;'>WHAT HAPPENS TO MAX?</span>", vo.at("And now that the voice"), top=570, size=116)
qh = gq + q_a[0] + q_b[0] + "</div>"
qj = "\n".join([gqj, q_a[1], q_b[1]])

h, j = blk(p4, p5, k8, k9, k10, (qh, qj))
A.scene("s3-question", 58.66, DUR, h, j, css=E3_CSS)

A.tag(0.0, 20.86, "ABU DHABI GP", "6 DECEMBER 2026")
A.tag(20.86, 37.1, "ABU DHABI GP", "FINAL LAPS")
A.tag(58.66, 61.1, "ABU DHABI GP", "2021")
A.tag(61.1, 63.5, "SPANISH GP", "2016")
A.tag(63.5, 68.7, "RED BULL", "TEAM RADIO")
A.tag(68.7, 73.75, "RED BULL", "2016–2026")

if __name__ == "__main__":
    make_bgm(ROOT, [("Impact_Lento.mp3", 0.0, 0.0, DUR)], DUR)
    A.write(frame_a(DUR, 0, tags=A.tags, acts=ACTS_E3, strip=((0.25, 5.0), (DUR - 5.5, DUR - 0.6)), dip_in=0.0))
