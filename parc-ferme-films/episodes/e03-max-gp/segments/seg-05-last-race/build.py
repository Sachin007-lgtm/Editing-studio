"""E03 seg-05 Act V: The Last Race (0.00-142.893 s): Abu Dhabi 2026, Uncle Johan, Lap 35 softs, 4 overtakes, final radio exchange, the answer."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1]))
from e03 import (  # noqa: E402
    ACTS_E3, CREAM, CRIMSON, E3_CSS, GOLD, VO, Act2, art_card, bg, blk,
    chapter, frame_a, head, init_seg, kinetic, make_bgm, panel, pff_quote,
    photo, punch, strap, tracker,
)

init_seg(ROOT)
DUR = 142.893
vo = VO(ROOT)
A = Act2(ROOT, DUR)

ABU26 = "gYVEQWkpIMA"
ABU21 = "7QJ-N-AQJYc"
ABU25 = "S-LMSpzlnc0"

P_GP = photo(ROOT, "gp.jpg")
P_MV = photo(ROOT, "verstappen.jpg")
P_MV2 = photo(ROOT, "verstappen2.jpg")
P_IH = photo(ROOT, "hadjar.jpg")

# ---------------------------------------------------------------- 0.00 - 53.30  Abu Dhabi 2026: Uncle Johan, P4, Lap 15 lead -> drop to P6
ch5 = chapter("ch5", 0.0, 2.8, "ACT V", "THE LAST RACE")
A.burst("c00_", ABU26, 0, 24, [2.8, 6.55])
k1 = kinetic("k1", [("ABU DHABI, 2026.", vo.at("Abu Dhabi"), "Bg"), ("/", 0, ""), ("back where we started.", vo.at("Back where we started"), "s")], 2.8, 6.55)

pn_uj = panel(
    "pnuj", 6.55, 18.1,
    [
        (6.7, "A BRUTAL WEEK", "His uncle Johan died before the race", CREAM),
        (vo.at("promised his aunt"), "A PROMISE", "He promised his aunt and cousins he would win for him", GOLD),
        (vo.at("tribute to his uncle"), "ON HIS HELMET", "Carried a tribute to his uncle into the finale", CRIMSON),
    ],
    [(6.55, 11.4, "img", P_MV, "50% 20%"), (11.4, 16.0, "img", P_MV, "50% 15%"), (16.0, 18.1, "img", P_GP, "50% 20%")],
    kicker="Abu Dhabi · December 2026",
    cap=[(6.55, 18.1, "Max Verstappen · Tribute to Uncle Johan")],
    head_size=132,
)

A.clip("c01", ABU21, 272, 298, 18.1, 21.3)
A.clip("c02", ABU25, 250, 296, 21.3, 24.6)
p1 = punch("p1", "11", "Years on the radio · the last time", vo.at("After 11 years") - 0.1, 24.6, unit=" YRS", size=310)

A.burst("c03_", ABU26, 12, 84, [24.6, 27.9, 31.1, 34.1])
A.burst("c04_", ABU26, 102, 160, [34.1, 37.3, 41.0])
A.burst("c05_", ABU26, 186, 232, [41.0, 44.0, 46.8, 49.2, 53.3])

st1 = strap("st1", "ISACK HADJAR · P1", "First pole position of his F1 career")
stj = f'  rise("#st1", @{vo.at("Isak")}, 30); out("#st1", @30.9, 0.15);'
p2 = punch("p2", "P4", "Max starts fourth · gains two places early", vo.at("starts fourth") - 0.05, 34.1, size=290)
k2 = kinetic("k2", [("LAP 15: MEDIUM TYRES.", vo.at("On lap 15"), "B"), ("/", 0, ""), ("INTO THE LEAD.", vo.at("in the lead"), "Bg")], 34.1, 41.0)
k3 = kinetic("k3", [("AND THEN IT GOES WRONG.", vo.at("starts to go wrong"), "Bg"), ("/", 0, ""), ("HEAVY STEERING. UNCOMFORTABLE.", vo.at("steering is heavy"), "B")], 41.0, 49.1)
p3 = punch("p3", "P6", "Drops back, place after place", vo.at("all the way to sixth") - 0.2, 53.3, size=330)

h, j = blk(ch5, k1, pn_uj, p1, (st1, stj), p2, k2, k3, p3)
A.scene("s0-drop", 0.0, 53.3, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 53.30 - 98.00  GP's soft-tyre call + Lap 35 + 4 overtakes + 6th Abu Dhabi win
pn_gp = panel(
    "pngp", 53.3, 63.2,
    [
        (53.4, "GP STEPS IN", "Reminds Max: one fresh set of soft tyres saved", GOLD),
        (vo.at("being sarcastic"), "NOT SARCASTIC", "Max thought GP was joking — he wasn't", CRIMSON),
    ],
    [(53.3, 58.2, "img", P_GP, "50% 20%"), (58.2, 63.2, "img", P_MV, "50% 20%")],
    kicker="The Call That Won the Race",
    cap=[(53.3, 58.2, "Gianpiero Lambiase · Pit Wall"), (58.2, 63.2, "Max Verstappen · Red Bull")],
    head_size=132,
)

A.burst("c06_", ABU26, 286, 338, [63.2, 66.2, 69.2, 71.2])
A.burst("c07_", ABU26, 346, 408, [71.2, 74.1, 77.0, 80.8, 84.5])
A.burst("c08_", ABU26, 420, 466, [84.5, 87.2, 89.6, 92.2, 95.0, 98.0])

p4 = punch("p4", "LAP 35", "Fresh softs · fastest car on track", vo.at("On lap 35") - 0.05, 69.1, size=260)
sr1 = strap("sr1", "PASS 1 · GEORGE RUSSELL", "Mercedes · dispatched on fresh softs")
sr2 = strap("sr2", "PASS 2 · KIMI ANTONELLI", "The new World Champion · passes him twice")
sr3 = strap("sr3", "PASS 3 · LANDO NORRIS", "Five laps to go · up to P2")
srj = "\n".join([
    f'  rise("#sr1", @{vo.at("George Russell")}, 28); out("#sr1", @{vo.at("Kimi Antonelli") - 0.15}, 0.14);',
    f'  rise("#sr2", @{vo.at("Kimi Antonelli")}, 28); out("#sr2", @{vo.at("With five laps") - 0.15}, 0.14);',
    f'  rise("#sr3", @{vo.at("Lando Norris")}, 28); out("#sr3", @80.8, 0.14);',
])
k4 = kinetic("k4", [("ONLY ONE CAR LEFT:", vo.at("only one car"), "s"), ("/", 0, ""), ("OSCAR PIASTRI.", vo.at("Oscar Piastri"), "Bg")], 81.0, 86.4)
k5 = kinetic("k5", [("UNDER A SECOND.", vo.at("under a second"), "B"), ("/", 0, ""), ("PENULTIMATE LAP · HE MAKES THE MOVE.", vo.at("penultimate lap"), "Bg")], 86.4, 93.8)
p5 = punch("p5", "6×", "Abu Dhabi Grand Prix wins · all-time track record", vo.at("sixth win") - 0.05, 98.0, unit=" WINS", size=290)

h, j = blk(pn_gp, p4, (sr1 + sr2 + sr3, srj), k4, k5, p5)
A.scene("s1-charge", 53.3, 98.0, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 98.00 - 142.893  Final radio exchange + the answer to the film's question
ar_ft = art_card(ROOT, "arft", "a_fairytale", "GPblog · Team Radio", "6 December 2026", 98.0, 101.85, mark_t=98.6)
q1 = pff_quote(
    "q1", "Red Bull Team Radio · Abu Dhabi GP · 6 Dec 2026", "GIANPIERO LAMBIASE",
    "“What a beautiful fairytale, mate. You have just summed up the last 11 years. Thank you very much, my friend.”",
    [(P_GP, "50% 20%"), (P_GP, "50% 14%")], 101.85, 109.3,
    hl=("fairytale,", "11", "years.", "friend.”"), size=54, accent=GOLD,
)
q2 = pff_quote(
    "q2", "Red Bull Team Radio · Abu Dhabi GP · 6 Dec 2026", "MAX VERSTAPPEN",
    "“No, thank you, mate. You gave it everything, as always. So, yeah, thank you. Thank you so much for all those years, mate.”",
    [(P_MV, "50% 20%"), (P_MV2, "50% 20%"), (P_MV, "50% 15%")], 109.3, 120.5,
    hl=("everything,", "thank", "you.", "years,"), size=50, accent=CRIMSON,
)

A.clip("c09", ABU26, 464, 478, 120.5, 124.2)
A.clip("c10", ABU21, 456, 476, 124.2, 128.0)
A.clip("c11", ABU25, 448, 468, 128.0, 131.5)
k6 = kinetic("k6", [("when things got tough,", vo.at("When things got tough"), "s"), ("/", 0, ""), ("NEITHER OF THEM GAVE UP.", vo.at("neither of them"), "Bg")], 120.5, 131.5)

g1, g1j = bg("g1", 131.5, DUR + 0.4, 7)
ha1 = head("ha1", "<span style='color:rgba(236,228,204,.55);'>THEY DIDN'T WIN IN SPITE OF THE ARGUMENTS.</span>", vo.at("in spite of"), top=210, size=76)
ha2 = head("ha2", "THE ARGUMENTS WERE <span class='gold'>THE REASON.</span>", vo.at("were the reason"), top=340, size=116)
ha3 = head("ha3", "A DRIVER WHO NEVER STOPS PUSHING.<br/><span style='color:#E10600;'>AN ENGINEER WHO NEVER STOPS PUSHING BACK.</span>", vo.at("never stops pushing"), top=550, size=82)
g1_blk = (g1 + ha1[0] + ha2[0] + ha3[0] + "</div>", "\n".join([g1j, ha1[1], ha2[1], ha3[1]]))

h, j = blk(ar_ft, q1, q2, k6, g1_blk)
A.scene("s2-farewell", 98.0, DUR, h, j, css=E3_CSS)

A.tag(2.8, 6.55, "ABU DHABI GP", "6 DECEMBER 2026")
A.tag(18.1, 24.6, "PIT WALL", "FINAL RACE")
A.tag(24.6, 53.3, "ABU DHABI GP", "LAPS 1–34")
A.tag(63.2, 98.0, "ABU DHABI GP", "LAP 35 → FINISH")
A.tag(120.5, 131.5, "ABU DHABI GP", "THE FAIRYTALE")

if __name__ == "__main__":
    make_bgm(ROOT, [("Impact_Lento.mp3", 0.0, 0.0, 62.0), ("Heroic_Age.mp3", 0.0, 61.0, DUR - 61.0)], DUR)
    A.write(frame_a(DUR, 5, tags=A.tags, acts=ACTS_E3, strip=((0.25, 6.0),)))
