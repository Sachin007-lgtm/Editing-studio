"""E03 seg-04 Act IV: The Crack (0.00-173.359 s): Abu Dhabi 2025, Red Bull exodus, 2026 Japan, McLaren hires GP (Papaya), Max's blessing, Tom Hart."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1]))
from e03 import (  # noqa: E402
    ACTS_E3, CREAM, CRIMSON, E3_CSS, GOLD, PAPAYA, VO, Act2, art_card, bg, blk,
    chapter, frame_a, head, init_seg, kinetic, make_bgm, monogram_card, panel,
    pff_quote, photo, punch, strap, tracker,
)

init_seg(ROOT)
DUR = 173.359
vo = VO(ROOT)
A = Act2(ROOT, DUR)

ABU25 = "S-LMSpzlnc0"
ABU26 = "gYVEQWkpIMA"
AUS26 = "lL_d84cN1UY"
JAP26 = "oAtYfF0_4-I"
VEG26 = "Vyk_6bNm7lo"
QAT26 = "G_FfByX4QBI"

P_GP = photo(ROOT, "gp.jpg")
P_MV = photo(ROOT, "verstappen.jpg")
P_MV2 = photo(ROOT, "verstappen2.jpg")
P_CH = photo(ROOT, "horner.jpg")
P_AN = photo(ROOT, "newey.jpg")
P_JW = photo(ROOT, "wheatley.jpg")
P_HM = photo(ROOT, "marko.jpg")

# ---------------------------------------------------------------- 0.00 - 35.15  Abu Dhabi 2025: 2 points, GP head in hands, radio
ch4 = chapter("ch4", 0.0, 2.65, "ACT IV", "THE CRACK")
A.burst("c00_", ABU25, 0, 70, [2.65, 5.1, 7.6])
A.burst("c01_", ABU25, 348, 420, [7.6, 10.2, 12.8, 15.5, 18.4, 21.3])

k1 = kinetic("k1", [("ABU DHABI, 2025.", vo.at("Abu Dhabi"), "Bg"), ("/", 0, ""), ("one year before the ending we showed you", vo.at("One year before"), "s")], 2.65, 7.6)
k2 = kinetic("k2", [("MAX WINS THE RACE.", vo.at("Max wins the race"), "B"), ("/", 0, ""), ("LANDO NORRIS TAKES THE TITLE.", vo.at("takes the world"), "Bg")], 7.6, 12.8)
p1 = punch("p1", "2", "Points · the championship margin", vo.at("By two points") - 0.05, 15.5, unit=" PTS", size=340)
k3 = kinetic("k3", [("on the pit wall:", vo.at("On the pit wall"), "s"), ("/", 0, ""), ("GP WITH HIS HEAD IN HIS HANDS.", vo.at("head in his hands"), "B")], 15.5, 21.3)

q1 = pff_quote(
    "q1", "Red Bull Team Radio · Abu Dhabi GP 2025", "GIANPIERO LAMBIASE",
    "“Max, you have given everything. You can be proud of that, mate. Hold your head up high.”",
    [(P_GP, "50% 20%")], 21.3, 26.5, hl=("given", "everything.", "proud", "head", "up", "high.”"), size=54, accent=GOLD,
)
q2 = pff_quote(
    "q2", "Red Bull Team Radio · Abu Dhabi GP 2025", "MAX VERSTAPPEN",
    "“We showed them one final time who's boss!”",
    [(P_MV, "50% 20%")], 26.5, 30.8, hl=("one", "final", "time", "boss!”"), size=72, accent=CRIMSON,
)

g1, g1j = bg("g1", 30.8, 35.15, 7)
h1 = head("h1", "HE MEANT <span class='gold'>THAT SEASON.</span>", vo.at("He meant that season"), top=280, size=136)
h2 = head("h2", "NOBODY KNEW HOW TRUE IT WOULD TURN OUT TO BE.", vo.at("Nobody knew how true"), top=480, size=92)
g1_blk = (g1 + h1[0] + h2[0] + "</div>", "\n".join([g1j, h1[1], h2[1]]))
h, j = blk(ch4, k1, k2, p1, k3, q1, q2, g1_blk)
A.scene("s0-ad25", 0.0, 35.15, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 35.15 - 79.00  Red Bull Exodus + 2026 Japan "life decisions"
tr_h, tr_j = tracker(
    "trex",
    [("HORNER", "JUL 2025"), ("NEWEY", "ASTON MARTIN"), ("WHEATLEY", "AUDI"), ("MARKO", "END 2025")],
    [
        (vo.at("Christian Horner"), 0, "SACKED", CRIMSON),
        (vo.at("Adrian Newey"), 1, "ASTON MARTIN", GOLD),
        (vo.at("Jonathan"), 2, "AUDI", CREAM),
        (vo.at("Helmet Marco"), 3, "DEPARTED", CRIMSON),
    ],
    35.15,
)
pn_ex = panel(
    "pnex", 35.15, 55.0,
    [
        (35.3, "RED BULL FALLING APART", "The people who built the golden era", CRIMSON),
        (vo.at("Christian Horner"), "CHRISTIAN HORNER", "Team boss · sacked July 2025", CRIMSON),
        (vo.at("Adrian Newey"), "ADRIAN NEWEY", "Design legend · moved to Aston Martin", GOLD),
        (vo.at("Jonathan"), "JONATHAN WHEATLEY", "Sporting director · moved to Audi", CREAM),
        (vo.at("Helmet Marco"), "HELMUT MARKO", "The man who brought Max to F1 · left end of 2025", CRIMSON),
    ],
    [
        (35.15, 38.6, "img", P_CH, "50% 25%"),
        (38.6, 42.5, "img", P_CH, "50% 20%"),
        (42.5, 46.2, "img", P_AN, "50% 25%"),
        (46.2, 49.6, "img", P_JW, "50% 20%"),
        (49.6, 54.6, "img", P_HM, "50% 25%"),
        (54.6, 55.0, "img", P_MV, "50% 20%"),
    ],
    kicker="The Red Bull Exodus · 2025",
    cap=[
        (35.15, 42.5, "Christian Horner · Sacked July 2025"),
        (42.5, 46.2, "Adrian Newey · Aston Martin"),
        (46.2, 49.6, "Jonathan Wheatley · Audi"),
        (49.6, 55.0, "Helmut Marko · Left End of 2025"),
    ],
    tracker_html=tr_h,
    head_size=120,
)
pn_ex = (pn_ex[0], pn_ex[1] + "\n" + tr_j)

A.burst("c02_", AUS26, 20, 120, [55.0, 58.8, 63.2])
A.burst("c03_", JAP26, 20, 140, [63.2, 66.2, 69.1])
k4 = kinetic("k4", [("AND THEN CAME 2026.", vo.at("And then came 2026"), "Bg"), ("/", 0, ""), ("NEW RULES. NEW ENGINES.", vo.at("New rules"), "B"), ("NOWHERE NEAR THE FRONT.", vo.at("nowhere near"), "B")], 55.0, 63.2)
p2 = punch("p2", "P8", "Japanese GP · Max says he has 'life decisions' to make", vo.at("finished eighth") - 0.05, 69.1, size=310)
ar_life = art_card(ROOT, "arlife", "a_life", "The Race · Scott Mitchell-Malm", "28 March 2026", 69.1, 74.15, mark_t=69.7)
q3 = pff_quote(
    "q3", "Max Verstappen · After the 2026 Japanese GP", "MAX VERSTAPPEN",
    "“Anti-racing… like playing Mario Kart.”",
    [(P_MV, "50% 20%")], 74.15, 79.0, hl=("“Anti-racing…", "Mario", "Kart.”"), size=78, accent=CRIMSON,
)
h, j = blk(pn_ex, k4, p2, ar_life, q3)
A.scene("s1-exodus", 35.15, 79.0, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 79.00 - 125.70  9 April 2026: McLaren hires GP (PAPAYA!) + Max's blessing
g2, g2j = bg("g2", 79.0, 83.0, 7)
hd_dt = head("hddt", "<span style='color:#FF8000;'>9 APRIL 2026</span>", vo.at("9th of April"), top=260, size=210)
hd_nb = head("hdnb", "THE NEWS THAT SHOOK FORMULA ONE.", vo.at("the news broke"), top=520, size=96)
g2_blk = (g2 + hd_dt[0] + hd_nb[0] + "</div>", "\n".join([g2j, hd_dt[1], hd_nb[1]]))

ar_mc = art_card(ROOT, "armc", "a_mclaren", "TSN · ESPN · McLaren F1", "9 April 2026", 83.0, 93.5, mark_t=85.5)
# Papaya accent ribbon above the McLaren article card!
ar_mc = (
    ar_mc[0].replace("border-top:6px solid #FCCE20", f"border-top:8px solid {PAPAYA}").replace(
        '<div class="o">', f'<div class="o" style="color:{PAPAYA};">'
    ),
    ar_mc[1],
)

A.burst("c04_", ABU26, 50, 160, [93.5, 96.4, 99.4, 102.4])
k5 = kinetic("k5", [("FOR RED BULL:", vo.at("For Red Bull"), "s"), ("A DISASTER.", vo.at("a disaster"), "Bg"), ("/", 0, ""), ("THE END OF AN ERA.", vo.at("end of an era"), "B")], 93.5, 102.4)

ar_st = art_card(ROOT, "arst", "a_stupid", "TSN · ESPN · Nate Saunders", "17 April 2026", 102.4, 112.9, mark_t=103.5)
q4 = pff_quote(
    "q4", "Max Verstappen · on GP's McLaren offer", "MAX VERSTAPPEN",
    "“You would be stupid not to do that.”",
    [(P_MV, "50% 20%"), (P_MV2, "50% 20%")], 112.9, 120.5, hl=("stupid", "not", "to", "do", "that.”"), size=72, accent=PAPAYA,
)

g3, g3j = bg("g3", 120.5, 125.7, 7)
hb1 = head("hb1", "THAT'S WHAT A REAL PARTNERSHIP LOOKS LIKE AT THE END.", vo.at("real partnership"), top=240, size=82)
hb2 = head("hb2", "<span style='color:rgba(236,228,204,.45);'>NOT A FIGHT.</span> &nbsp;<span class='gold'>A BLESSING.</span>", vo.at("Not a fight"), top=440, size=150)
g3_blk = (g3 + hb1[0] + hb2[0] + "</div>", "\n".join([g3j, hb1[1], hb2[1]]))
h, j = blk(g2_blk, ar_mc, k5, ar_st, q4, g3_blk)
A.scene("s2-mclaren", 79.0, 125.7, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 125.70 - 173.359  Tom Hart steps in (Vegas + Qatar) -> One last race
A.burst("c05_", VEG26, 20, 140, [125.7, 129.0, 132.2, 135.4])
k6 = kinetic("k6", [("it didn't wait until 2028.", vo.at("wait until 2028"), "s"), ("/", 0, ""), ("A DIFFERENT VOICE", vo.at("different voice"), "Bg"), ("IN MAX'S EAR.", vo.at("in Max's ear"), "B")], 125.7, 135.4)

th_card = monogram_card(
    "th", "TH", "Red Bull Racing · Since 2012", "TOM HART", "RACE ENGINEER",
    [
        (vo.at("since 2012"), "At Red Bull since 2012 · Max's performance engineer since 2020"),
        (vo.at("all four"), "Worked through all four of Verstappen's title seasons"),
        (vo.at("leave for Williams"), "Agreed to leave for Williams — reversed after Max chose him"),
    ],
    135.4, 154.2, accent=CRIMSON,
)

A.burst("c06_", VEG26, 380, 470, [154.2, 157.1, 159.9])
A.burst("c07_", QAT26, 20, 140, [159.9, 162.7, 165.5])
A.burst("c08_", ABU26, 20, 100, [165.5, 168.4, 170.8, DUR])

st1 = strap("st1", "LAS VEGAS GP · NOV 2026", "Max wins · Tom Hart on the radio")
st2 = strap("st2", "QATAR GP · NOV 2026", "GP away for personal reasons · Hart steps in")
stj = f'  rise("#st1", @{vo.at("Las Vegas")}, 30); out("#st1", @159.7, 0.15); rise("#st2", @{vo.at("Qatar")}, 30); out("#st2", @165.3, 0.15);'
k7 = kinetic("k7", [("it looked like it might fade out without a goodbye.", vo.at("fade out"), "s"), ("/", 0, ""), ("AND THAT LEFT ONE LAST RACE.", vo.at("one last race"), "Bg")], 165.5, DUR)

h, j = blk(k6, th_card, (st1 + st2, stj), k7)
A.scene("s3-hart", 125.7, DUR, h, j, css=E3_CSS)

A.tag(2.65, 21.3, "ABU DHABI GP", "DECEMBER 2025")
A.tag(55.0, 69.1, "JAPANESE GP", "2026")
A.tag(93.5, 102.4, "RED BULL", "APRIL 2026")
A.tag(125.7, 135.4, "2026 SEASON", "FINAL MONTHS")
A.tag(154.2, 159.9, "LAS VEGAS GP", "NOVEMBER 2026")
A.tag(159.9, 165.5, "QATAR GP", "NOVEMBER 2026")
A.tag(165.5, DUR, "ABU DHABI GP", "ONE LAST RACE")

if __name__ == "__main__":
    make_bgm(ROOT, [("Impact_Lento.mp3", 0.0, 0.0, 90.0), ("Crossing_the_Chasm.mp3", 20.0, 89.0, DUR - 89.0)], DUR)
    A.write(frame_a(DUR, 4, tags=A.tags, acts=ACTS_E3, strip=((0.25, 6.0),)))
