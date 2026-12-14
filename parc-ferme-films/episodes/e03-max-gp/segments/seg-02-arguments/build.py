"""E03 seg-02 Act II: The Arguments (0.00-235.826 s): Barcelona 22, Brazil 22, Spa 23, Hungary 24, China 26, why it worked, inside jokes, Monza 25."""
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
DUR = 235.826
vo = VO(ROOT)
A = Act2(ROOT, DUR)

BCN22 = "2HczJcxEmQQ"
BRA22 = "sG0rVJT_MT0"
SPA23 = "C6h7NnkX7hk"
HUN24 = "YJ0NYHONwts"
CHN26 = "t8HpVlineX4"
LIZRD = "tzD5FN_ELG0"
MNZ25 = "kGMp1Byuwto"

P_GP = photo(ROOT, "gp.jpg")
P_MV = photo(ROOT, "verstappen.jpg")
P_MV2 = photo(ROOT, "verstappen2.jpg")
P_PE = photo(ROOT, "perez.jpg")
P_CH = photo(ROOT, "horner.jpg")

# ---------------------------------------------------------------- 0.00 - 56.40  Act II + Barcelona 2022 + Brazil 2022
ch2 = chapter("ch2", 0.0, 2.55, "ACT II", "THE ARGUMENTS")
A.burst("c00_", BCN22, 20, 140, [2.55, 5.2, 7.9, 9.6, 11.4, 13.55])
k1 = kinetic("k1", [("from the highlights,", vo.at("from their highlights"), "s"), ("/", 0, ""), ("BEST FRIENDS?", vo.at("best friends"), "B")], 2.55, 8.2)
k2 = kinetic("k2", [("THEY'RE NOT.", vo.at("They're not"), "Bg"), ("THEY FIGHT.", vo.at("They fight"), "B"), ("A LOT.", vo.at("A lot"), "Bg"), ("/", 0, ""), ("on live television.", vo.at("on live television"), "s")], 8.2, 13.55)

A.burst("c01_", BCN22, 140, 320, [13.55, 16.0, 18.8, 21.5, 24.0, 26.8, 29.8, 33.1])
k3 = kinetic("k3", [("BARCELONA, 2022.", vo.at("Barcelona"), "Bg"), ("/", 0, ""), ("DRS FLAP FAILING.", vo.at("DRS flap"), "B")], 13.55, 19.6)
k4 = kinetic("k4", [("GP gives calm advice.", vo.at("calm advice"), "s"), ("/", 0, ""), ("MAX IS NOT CALM.", vo.at("Max is not calm"), "Bg")], 19.6, 28.4)
p1 = punch("p1", "50×", "Pressing the DRS button before it opens", vo.at("50 times") - 0.05, 33.1, size=310)
q1 = pff_quote(
    "q1", "Red Bull Team Radio · Spanish GP 2022", "GIANPIERO LAMBIASE",
    "“Try one button press after the kerb.”", [(P_GP, "50% 20%")],
    33.1, 37.1, hl=("one", "button", "press"), size=72, accent=GOLD,
)

A.burst("c02_", BRA22, 280, 415, [37.1, 39.8, 42.5, 45.2, 47.6, 49.9])
k5 = kinetic("k5", [("BRAZIL, 2022.", vo.at("Brazil"), "Bg"), ("/", 0, ""), ("FINAL LAP · TEAM ORDERS", vo.at("On the final lap"), "B")], 37.1, 43.9)
k6 = kinetic("k6", [("GP asks once. Twice. Again.", vo.at("GP asks once"), "s"), ("/", 0, ""), ("MAX DOESN'T MOVE OVER.", vo.at("Max doesn't move over"), "Bg")], 43.9, 49.9)
q2 = pff_quote(
    "q2", "Red Bull Team Radio · São Paulo GP 2022", "MAX VERSTAPPEN",
    "“I told you already last time, guys — don't ask that again to me.”", [(P_MV, "50% 20%"), (P_MV2, "50% 20%")],
    49.9, 56.4, hl=("don't", "ask", "again"), size=60, accent=CRIMSON,
)
h, j = blk(ch2, k1, k2, k3, k4, p1, q1, k5, k6, q2)
A.scene("s0-bcn-bra", 0.0, 56.4, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 56.40 - 106.75  Spa 2023 (Qualifying + Race)
A.burst("c03_", SPA23, 20, 220, [56.4, 59.5, 63.0, 66.5, 70.0, 73.5, 77.0, 80.2, 83.6])
k7 = kinetic("k7", [("SPA, 2023.", vo.at("Spa"), "Bg"), ("/", 0, ""), ("QUALIFYING · Q2", vo.at("In qualifying"), "B")], 56.4, 60.5)
p2 = punch("p2", "P10", "Scraped into Q3 · furious on the radio", vo.at("10th place") - 0.05, 67.6, size=310)
k8 = kinetic("k8", [("GP points out he's through.", vo.at("GP points out"), "s"), ("/", 0, ""), ("'THE EXECUTION WAS BAD.'", vo.at("execution was bad"), "B")], 67.6, 72.6)
k9 = kinetic("k9", [("GP explains, very politely:", vo.at("very politely"), "s"), ("/", 0, ""), ("NO ENERGY LEFT FOR THE FINAL LAP.", vo.at("no energy left"), "Bg")], 72.6, 79.6)
k10 = kinetic("k10", [("MINUTES LATER:", vo.at("Max takes pole"), "s"), ("MAX TAKES POLE.", vo.at("takes pole"), "Bg")], 79.6, 83.6)

q3 = pff_quote(
    "q3", "Red Bull Team Radio · Belgian GP Qualifying 2023", "MAX VERSTAPPEN",
    "“Sorry, GP, for being so on the rant.”", [(P_MV, "50% 20%")],
    83.6, 86.75, hl=("Sorry,", "rant.”"), size=72, accent=CRIMSON,
)
q4 = pff_quote(
    "q4", "Red Bull Team Radio · Belgian GP Qualifying 2023", "GIANPIERO LAMBIASE",
    "“Slowly getting used to it, Max.”", [(P_GP, "50% 20%")],
    86.75, 90.35, hl=("Slowly", "used", "to", "it,"), size=74, accent=GOLD,
)

A.burst("c04_", SPA23, 230, 440, [90.35, 93.8, 97.3])
k11 = kinetic("k11", [("the next day, in the race:", vo.at("The next day"), "s"), ("/", 0, ""), ("IT STARTS AGAIN.", vo.at("it starts again"), "Bg")], 90.35, 97.3)
q5 = pff_quote(
    "q5", "Red Bull Team Radio · Belgian GP Race 2023", "GIANPIERO LAMBIASE",
    "“Max, please follow my instruction and trust it.”", [(P_GP, "50% 20%"), (P_GP, "50% 14%")],
    97.3, 106.75, hl=("follow", "my", "instruction", "trust"), size=64, accent=GOLD,
)
h, j = blk(k7, p2, k8, k9, k10, q3, q4, k11, q5)
A.scene("s1-spa23", 56.4, 106.75, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 106.75 - 140.40  Hungary 2024 + China 2026
A.burst("c05_", HUN24, 160, 420, [106.75, 109.8, 112.8, 115.6, 118.4])
k12 = kinetic("k12", [("HUNGARY, 2024.", vo.at("Hungary"), "Bg"), ("/", 0, ""), ("UNDERCUT · CLASH WITH HAMILTON", vo.at("clashes with Lewis"), "B")], 106.75, 118.4)
q6 = pff_quote(
    "q6", "Red Bull Team Radio · Hungarian GP 2024", "GIANPIERO LAMBIASE",
    "“It's childish on the radio, childish.”", [(P_GP, "50% 20%")],
    118.4, 122.4, hl=("childish", "childish.”"), size=74, accent=CRIMSON,
)
A.burst("c06_", HUN24, 420, 480, [122.4, 125.0, 127.7])
k13 = kinetic("k13", [("imagine saying that to a", vo.at("Imagine saying that"), "s"), ("3× WORLD CHAMPION", vo.at("world champion"), "Bg"), ("/", 0, ""), ("with millions listening.", vo.at("millions listening"), "s")], 122.4, 127.7)

A.burst("c07_", CHN26, 80, 320, [127.7, 130.6, 133.5, 136.4])
k14 = kinetic("k14", [("CHINA, 2026.", vo.at("In China"), "Bg"), ("/", 0, ""), ("struggling with a difficult car", vo.at("difficult car"), "s")], 127.7, 136.4)
q7 = pff_quote(
    "q7", "Red Bull Team Radio · Chinese GP 2026", "GIANPIERO LAMBIASE",
    "“I am supposed to be on your side, Max.”", [(P_GP, "50% 20%")],
    136.4, 140.4, hl=("on", "your", "side,"), size=70, accent=GOLD,
)
h, j = blk(k12, q6, k13, k14, q7)
A.scene("s2-hun-chn", 106.75, 140.4, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 140.40 - 181.65  Why did it work so well?
g1, g1j = bg("g1", 140.4, 146.25, 6)
hq1 = head("hq1", "IF THEY ARGUE THIS MUCH&hellip;", vo.at("If they argue"), top=280, size=128)
hq2 = head("hq2", "<span class='gold'>WHY DID IT WORK SO WELL?</span>", vo.at("why did it work"), top=450, size=144)
g1_blk = (g1 + hq1[0] + hq2[0] + "</div>", "\n".join([g1j, hq1[1], hq2[1]]))

ar1 = art_card(ROOT, "ar1", "a_married", "Motorsport.com · De Telegraaf", "2026", 146.25, 151.8, mark_t=146.8)
pn_why = panel(
    "pnw", 151.8, 165.2,
    [
        (151.9, "DIRECT", "Not trying to walk all over anyone — that's how he was raised", GOLD),
        (vo.at("same thing from"), "CHALLENGE HIM", "Max said he wanted an engineer who would push back", CRIMSON),
    ],
    [(151.8, 156.8, "img", P_GP, "50% 20%"), (156.8, 161.2, "img", P_MV, "50% 20%"), (161.2, 165.2, "img", P_GP, "50% 15%")],
    kicker="Both Sides Agree",
    cap=[(151.8, 156.8, "Gianpiero Lambiase"), (156.8, 165.2, "Max Verstappen · after Spa 2023")],
    head_size=142,
)

g2, g2j = bg("g2", 165.2, 181.65, 6)
hs1 = head("hs1", "THAT'S THE <span class='gold'>SECRET.</span>", vo.at("That's the secret"), top=180, size=136)
hs2 = head("hs2", "<span style='color:rgba(236,228,204,.45); text-decoration:line-through; text-decoration-color:#E10600;'>SOMEONE WHO AGREED WITH HIM</span>", vo.at("someone who agreed"), top=420, size=94)
hs3 = head("hs3", "SOMEONE WHO <span style='color:#E10600;'>WASN'T AFRAID OF HIM.</span>", vo.at("wasn't afraid"), top=580, size=128)
g2_blk = (g2 + hs1[0] + hs2[0] + hs3[0] + "</div>", "\n".join([g2j, hs1[1], hs2[1], hs3[1]]))
h, j = blk(g1_blk, ar1, pn_why, g2_blk)
A.scene("s3-why", 140.4, 181.65, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 181.65 - 235.826  Old married couple, Godzilla, Monza 2025, Comment CTA
pn_ch = panel(
    "pnc", 181.65, 190.4,
    [
        (181.8, "“AN OLD MARRIED COUPLE”", "Christian Horner · Red Bull Racing", GOLD),
        (vo.at("inside jokes"), "INSIDE JOKES", "Singapore · Monza · 11 years together", CREAM),
    ],
    [(181.65, 186.2, "img", P_CH, "50% 25%"), (186.2, 190.4, "img", P_GP, "50% 20%")],
    kicker="Christian Horner",
    cap=[(181.65, 186.2, "Christian Horner"), (186.2, 190.4, "Max & GP · 11 Seasons")],
    head_size=110,
)

A.burst("c08_", LIZRD, 4, 108, [190.4, 193.2, 196.6])
k15 = kinetic("k15", [("SINGAPORE, 2016.", 190.6, "Bg"), ("/", 0, ""), ("A GIANT LIZARD ON THE CIRCUIT.", vo.at("giant lizard"), "B")], 190.4, 196.6)
q8 = pff_quote(
    "q8", "Red Bull Team Radio · Singapore GP 2016", "GIANPIERO LAMBIASE",
    "“Face-to-face with Godzilla then, mate?”", [(P_GP, "50% 20%")],
    196.6, 200.2, hl=("Godzilla",), size=72, accent=GOLD,
)
A.burst("c09_", LIZRD, 40, 108, [200.2, 202.8, 205.2])
k16 = kinetic("k16", [("SEVEN YEARS LATER · SAME TRACK", vo.at("Seven years later"), "Bg"), ("/", 0, ""), ("a smaller lizard this time", vo.at("smaller one"), "s")], 200.2, 205.2)
q9 = pff_quote(
    "q9", "Red Bull Team Radio · Singapore GP 2023", "GIANPIERO LAMBIASE",
    "“Maybe Godzilla had a kid!”", [(P_GP, "50% 20%")],
    205.2, 207.9, hl=("Godzilla", "kid!”"), size=80, accent=GOLD,
)

A.burst("c10_", MNZ25, 20, 480, [207.9, 211.2, 214.4, 217.5])
k17 = kinetic("k17", [("MONZA, 2025.", vo.at("At Monza"), "Bg"), ("/", 0, ""), ("GP told Max to take it safe.", vo.at("take it safe"), "s")], 207.9, 217.5)
q10 = pff_quote(
    "q10", "Red Bull Team Radio · Italian GP 2025", "MAX VERSTAPPEN",
    "“No risks, full push.”", [(P_MV, "50% 20%")],
    217.5, 220.0, hl=("full", "push.”"), size=92, accent=CRIMSON,
)
A.burst("c11_", MNZ25, 340, 486, [220.0, 222.4, 224.6])
q11 = pff_quote(
    "q11", "Red Bull Team Radio · Italian GP 2025", "GIANPIERO LAMBIASE",
    "“Fantastico.”", [(P_GP, "50% 20%")],
    224.6, 226.55, hl=("“Fantastico.”",), size=116, accent=GOLD,
)

g3, g3j = bg("g3", 226.55, DUR + 0.4, 7)
hc0 = head("hc0", "<span style='font-size:34px; letter-spacing:.35em; color:#FCCE20;'>QUICK QUESTION</span>", vo.at("Quick question"), top=210, size=34)
hc1 = head("hc1", "WHICH MAX &amp; GP RADIO MOMENT<br/>IS <span class='gold'>YOUR FAVOURITE?</span>", vo.at("Which Max and GP"), top=290, size=128)
hc2 = head("hc2", "<span style='color:#E10600;'>DROP IT IN THE COMMENTS.</span>", vo.at("Drop it in"), top=640, size=92)
hc3 = head("hc3", "<span style='font-size:44px; color:rgba(236,228,204,.75);'>WE READ THEM · THE BEST END UP IN OUR FUTURE FILMS</span>", vo.at("We read them"), top=760, size=44)
g3_blk = (g3 + hc0[0] + hc1[0] + hc2[0] + hc3[0] + "</div>", "\n".join([g3j, hc0[1], hc1[1], hc2[1], hc3[1]]))

h, j = blk(pn_ch, k15, q8, k16, q9, k17, q10, q11, g3_blk)
A.scene("s4-jokes", 181.65, DUR, h, j, css=E3_CSS)

A.tag(13.55, 33.1, "SPANISH GP", "BARCELONA · 2022")
A.tag(37.1, 49.9, "SÃO PAULO GP", "BRAZIL · 2022")
A.tag(56.4, 83.6, "BELGIAN GP", "SPA · 2023")
A.tag(90.35, 97.3, "BELGIAN GP", "RACE · 2023")
A.tag(106.75, 118.4, "HUNGARIAN GP", "2024")
A.tag(127.7, 136.4, "CHINESE GP", "2026")
A.tag(190.4, 205.2, "SINGAPORE GP", "MARINA BAY")
A.tag(207.9, 224.6, "ITALIAN GP", "MONZA · 2025")

if __name__ == "__main__":
    make_bgm(ROOT, [("Impact_Lento.mp3", 10.0, 0.0, 140.0), ("Crossing_the_Chasm.mp3", 0.0, 139.0, DUR - 139.0)], DUR)
    A.write(frame_a(DUR, 2, tags=A.tags, acts=ACTS_E3, strip=((0.25, 6.0),)))
