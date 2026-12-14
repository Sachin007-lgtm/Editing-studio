"""E03 seg-01 Act I: The Voice in His Ear (0.00-153.992 s): Race engineer role, GP's career path, 2016 Spain debut win."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1]))
from e03 import (  # noqa: E402
    ACTS_E3, CREAM, CRIMSON, E3_CSS, GOLD, VO, Act2, bg, blk, chapter,
    checklist, frame_a, head, init_seg, kinetic, make_bgm, panel, pff_quote,
    photo, punch, strap, tracker,
)

init_seg(ROOT)
DUR = 153.992
vo = VO(ROOT)
A = Act2(ROOT, DUR)

ABU26 = "gYVEQWkpIMA"
ABU21 = "7QJ-N-AQJYc"
SPA16 = "3B3-C914d_c"
SPA09 = "SsHvyYkJ_eY"
BCN22 = "2HczJcxEmQQ"
SPA23 = "C6h7NnkX7hk"
GPRAD = "1_do-S8cRlU"

P_GP = photo(ROOT, "gp.jpg")
P_MV = photo(ROOT, "verstappen.jpg")
P_FI = photo(ROOT, "fisichella.jpg")
P_PE = photo(ROOT, "perez.jpg")
P_KV = photo(ROOT, "kvyat.jpg")
P_KR = photo(ROOT, "raikkonen.jpg")

# ---------------------------------------------------------------- 0.00 - 44.72  Act I + What a race engineer does
ch1 = chapter("ch1", 0.0, 2.75, "ACT I", "THE VOICE IN HIS EAR")
A.clip("c00", ABU26, 350, 366, 2.75, 6.4)
A.clip("c01", ABU26, 92, 108, 6.4, 9.1)
A.clip("c02", ABU21, 356, 376, 9.1, 11.2)
A.clip("c03", ABU21, 274, 294, 11.2, 14.5)
A.clip("c04", ABU21, 430, 456, 14.5, 17.75)

k1 = kinetic("k1", [("to understand GP,", vo.at("To understand GP"), "s"), ("/", 0, ""), ("UNDERSTAND HIS JOB.", vo.at("understand his job"), "Bg")], 2.75, 6.4)
k2 = kinetic("k2", [("IN A FORMULA ONE CAR,", vo.at("In a Formula One car"), "B"), ("/", 0, ""), ("THE DRIVER IS ALONE.", vo.at("the driver is alone"), "Bg")], 6.4, 11.2)
k3 = kinetic("k3", [("for close to two hours,", vo.at("For close to two hours"), "s"), ("/", 0, ""), ("ONE VOICE ON THE PIT WALL:", vo.at("one person on"), "B"), ("THE RACE ENGINEER.", vo.at("the race engineer"), "Bg")], 11.2, 17.75)

g1, g1j = bg("g1", 17.75, 31.4, 6)
hd1 = head("hd1", "WHAT THE <span class='gold'>RACE ENGINEER</span> CONTROLS", 17.85, top=160, size=112)
ck1 = checklist("ck1", [
    (vo.at("tells him the gaps"), "GAPS TO EVERY CAR", "Push or save tyres · when to pit"),
    (vo.at("Which switch to change"), "WHICH SWITCH TO CHANGE", "When something breaks · where time is lost"),
    (vo.at("when everything goes wrong"), "KEEP HIM CALM", "When everything goes wrong"),
], z=7)
ck1 = (ck1[0].replace('class="ck" style="', 'class="ck" style="top:340px; '), ck1[1])
g1_blk = (g1 + hd1[0] + ck1[0] + "</div>", "\n".join([g1j, hd1[1], ck1[1]]))

A.clip("c05", ABU26, 312, 328, 31.4, 34.0)
A.clip("c06", BCN22, 60, 140, 34.0, 37.5)
A.clip("c07", SPA23, 60, 140, 37.5, 40.3)
A.clip("c08a", ABU21, 370, 440, 40.3, 42.5)
A.clip("c08b", ABU21, 420, 476, 42.5, 44.72)

p1 = punch("p1", "300", "Keep him calm at full racing speed", vo.at("300") - 0.05, 34.0, unit=" KM/H", size=290)
k4 = kinetic("k4", [("and here's the twist:", vo.at("And here's the twist"), "s"), ("/", 0, ""), ("IT ISN'T PRIVATE.", vo.at("isn't private"), "Bg")], 34.0, 37.5)
k5 = kinetic("k5", [("broadcast to the whole world:", vo.at("to the whole world"), "s"), ("/", 0, ""), ("EVERY WORD.", vo.at("Every frustrated word"), "B"), ("EVERY ARGUMENT.", vo.at("every argument"), "Bg"), ("EVERY CELEBRATION.", vo.at("every celebration"), "B")], 37.5, 44.72)

h, j = blk(ch1, k1, k2, k3, g1_blk, p1, k4, k5)
A.scene("s0-job", 0.0, 44.72, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 44.72 - 95.30  GP's career: UCL -> Jordan -> Force India -> Red Bull
A.clip("p01", SPA09, 0, 0, 55.98, 59.0, panel=True, src_in=2.0)
A.clip("p02", SPA09, 0, 0, 59.0, 62.5, panel=True, src_in=14.0)
A.clip("p03", SPA09, 0, 0, 62.5, 66.0, panel=True, src_in=32.0)
A.clip("p04", SPA09, 0, 0, 66.0, 69.5, panel=True, src_in=46.0)
A.clip("p05", SPA09, 0, 0, 69.5, 73.36, panel=True, src_in=62.0)

pn1 = panel(
    "pn1", 44.72, 55.98,
    [
        (44.85, "GIANPIERO LAMBIASE", "Did not arrive at that job by chance", CREAM),
        (vo.at("born in England"), "ENGLAND · ITALY", "Born in England to Italian parents", GOLD),
        (vo.at("mechanical engineering"), "UCL · LONDON", "Studied mechanical engineering", CREAM),
    ],
    [(44.72, 49.4, "img", P_GP, "50% 20%"), (49.4, 53.0, "img", P_GP, "50% 15%"), (53.0, 55.98, "img", P_GP, "50% 25%")],
    kicker="Background",
    cap=[(44.72, 55.98, "Gianpiero Lambiase")],
    head_size=132,
)

tr_h, tr_j = tracker(
    "tr1",
    [("JORDAN", "2005"), ("MIDLAND", "2006"), ("SPYKER", "2007"), ("FORCE INDIA", "2008–14")],
    [
        (vo.at("in 2005 at Jordan"), 0, "DATA ENGINEER", GOLD),
        (vo.at("Midland"), 1, "MIDLAND", CREAM),
        (vo.at("Spiker"), 2, "SPYKER", CREAM),
        (vo.at("Force India"), 3, "10 YEARS", CRIMSON),
    ],
    55.98,
)
pn2 = panel(
    "pn2", 55.98, 73.36,
    [
        (56.08, "2005 · JORDAN", "Data engineer — reading the numbers behind the race engineer", GOLD),
        (vo.at("about 10 years"), "TEN YEARS", "Same Silverstone team · four different names", CREAM),
    ],
    [
        (55.98, 59.0, "clip", "p01", ""),
        (59.0, 62.5, "clip", "p02", ""),
        (62.5, 66.0, "clip", "p03", ""),
        (66.0, 69.5, "clip", "p04", ""),
        (69.5, 73.36, "clip", "p05", ""),
    ],
    kicker="The Apprenticeship · 2005–2014",
    cap=[(55.98, 73.36, "Silverstone · Jordan to Force India")],
    tracker_html=tr_h,
    head_size=140,
)
pn2 = (pn2[0], pn2[1] + "\n" + tr_j)

A.clip("c09a", SPA09, 0, 0, 73.36, 76.0, src_in=74.0)
A.clip("c09b", SPA09, 0, 0, 76.0, 78.7, src_in=90.0)
A.clip("c09c", SPA09, 0, 0, 78.7, 81.5, src_in=102.0)
k6 = kinetic("k6", [("2009 · SPA:", vo.at("In 2009"), "sg"), ("/", 0, ""), ("FORCE INDIA'S FIRST POLE", vo.at("first ever pole"), "B"), ("AND FIRST PODIUM.", vo.at("first podium"), "Bg")], 73.36, 81.5)

pn3 = panel(
    "pn3", 81.5, 95.3,
    [
        (81.6, "2010 · RACE ENGINEER", "Liuzzi · di Resta · Sergio Pérez", GOLD),
        (vo.at("Sergio Perez"), "SERGIO PÉREZ", "Force India · 2014", CREAM),
        (vo.at("In 2015"), "2015 · RED BULL", "Race engineer to Daniil Kvyat", CRIMSON),
    ],
    [
        (81.5, 85.8, "img", P_FI, "50% 25%"),
        (85.8, 90.6, "img", P_PE, "50% 25%"),
        (90.6, 95.3, "img", P_KV, "50% 25%"),
    ],
    kicker="Rising Through the Paddock",
    cap=[(81.5, 85.8, "Giancarlo Fisichella · 2009"), (85.8, 90.6, "Sergio Pérez · Force India"), (90.6, 95.3, "Daniil Kvyat · Red Bull 2015")],
    head_size=132,
)
h, j = blk(pn1, pn2, k6, pn3)
A.scene("s1-career", 44.72, 95.3, h, j, css=E3_CSS)

# ---------------------------------------------------------------- 95.30 - 153.992  2016 swap + Spanish GP win
A.clip("c11a", SPA16, 0, 0, 95.3, 97.8, src_in=0.3)
A.clip("c11b", SPA16, 0, 0, 97.8, 101.2, src_in=10.5)
A.clip("c11c", SPA16, 0, 0, 101.2, 103.65, src_in=13.5)
k7 = kinetic("k7", [("four races into 2016:", vo.at("four races into 2016"), "sg"), ("/", 0, ""), ("RED BULL SHOCKED", vo.at("shocked the paddock"), "B"), ("THE PADDOCK.", vo.at("the paddock"), "Bg")], 95.3, 101.2)
k8 = kinetic("k8", [("KVYAT SENT BACK", vo.at("Kvyat was sent back"), "B"), ("to the junior team.", vo.at("to the junior team"), "s")], 101.2, 103.65)

pn4 = panel(
    "pn4", 103.65, 109.1,
    [
        (103.75, "18 YEARS OLD", "Promoted from Toro Rosso", GOLD),
        (vo.at("Max Verstappen"), "MAX VERSTAPPEN", "Red Bull Racing · May 2016", CRIMSON),
    ],
    [(103.65, 108.6, "img", P_MV, "50% 20%"), (108.6, 109.1, "img", P_GP, "50% 20%")],
    kicker="May 2016 · The Swap",
    cap=[(103.65, 109.1, "Max Verstappen · 18 years old")],
    head_size=142,
)

g2, g2j = bg("g2", 109.1, 114.6, 7)
ht1 = head("ht1", "GP DIDN'T CHOOSE <span class='gold'>MAX.</span>", vo.at("GP didn't choose"), top=260, size=128)
ht2 = head("ht2", "MAX DIDN'T CHOOSE <span class='gold'>GP.</span>", vo.at("Max didn't choose"), top=430, size=128)
ht3 = head("ht3", "<span style='color:#E10600;'>THEY WERE SIMPLY PUT TOGETHER.</span>", vo.at("simply put together"), top=640, size=104)
g2_blk = (g2 + ht1[0] + ht2[0] + ht3[0] + "</div>", "\n".join([g2j, ht1[1], ht2[1], ht3[1]]))

A.clip("c14a", SPA16, 0, 0, 114.6, 116.8, src_in=44.85)
A.clip("c15a", SPA16, 0, 0, 116.8, 119.3, src_in=47.25)
A.clip("c15b", SPA16, 0, 0, 119.3, 121.7, src_in=50.05)
A.clip("c16a", SPA16, 0, 0, 121.7, 125.55, src_in=64.95)
A.clip("c18a", SPA16, 0, 0, 125.55, 127.4, src_in=108.85)
A.clip("c18b", SPA16, 0, 0, 127.4, 129.3, src_in=119.85)
A.clip("c19a", SPA16, 0, 0, 133.4, 135.4, src_in=134.15)
A.clip("c21a", SPA16, 0, 0, 135.4, 137.5, src_in=176.25)
A.clip("c21b", SPA16, 0, 0, 137.5, 139.9, src_in=194.0)
pn_kr = panel(
    "pnkr", 129.3, 133.4,
    [(129.4, "DRIVING ON ICE", "Tyres almost finished · holding off Kimi Räikkönen", GOLD)],
    [(129.3, 133.4, "img", P_KR, "50% 25%")],
    kicker="Spanish GP · Closing Laps",
    cap=[(129.3, 133.4, "Kimi Räikkönen · Ferrari")],
    head_size=132,
)

k9 = kinetic("k9", [("FIRST RACE:", vo.at("Their first race"), "s"), ("SPANISH GRAND PRIX.", vo.at("Spanish Grand Prix"), "Bg")], 114.6, 117.15)
k10 = kinetic("k10", [("HAMILTON & ROSBERG", vo.at("Lewis Hamilton"), "B"), ("/", 0, ""), ("CRASH ON LAP ONE.", vo.at("crashed into each"), "Bg")], 117.15, 122.7)
k11 = kinetic("k11", [("suddenly, the new kid", vo.at("Suddenly"), "s"), ("/", 0, ""), ("IN THE FIGHT FOR THE WIN.", vo.at("fight for the win"), "Bg")], 122.7, 125.55)
k12 = kinetic("k12", [("holding off", vo.at("held off"), "s"), ("KIMI RÄIKKÖNEN", vo.at("Kimi"), "B"), ("/", 0, ""), ("tyres finished · 'like driving on ice'", vo.at("driving on ice"), "sg")], 125.55, 135.4)
p2 = punch("p2", "18", "Youngest race winner in F1 history", vo.at("youngest race") - 0.05, 139.9, unit=" YRS", size=310)

q1 = pff_quote(
    "q1", "Red Bull Team Radio · Spanish GP · 15 May 2016", "MAX VERSTAPPEN",
    "“Yes! Yes!”", [(P_MV, "50% 20%")], 139.9, 142.6, hl=("Yes!", "Yes!”"), size=120, accent=CRIMSON,
)
q2 = pff_quote(
    "q2", "Red Bull Team Radio · Spanish GP · 15 May 2016", "GIANPIERO LAMBIASE",
    "“Unbelievable, Max. Unbelievable.”", [(P_GP, "50% 20%")], 142.6, 147.9, hl=("Unbelievable,", "Unbelievable.”"), size=72, accent=GOLD,
)

A.clip("c22a", SPA16, 0, 0, 147.9, 150.9, src_in=196.2)
A.clip("c22b", SPA16, 0, 0, 150.9, DUR, src_in=199.0)
p3 = punch("p3", "1 / 1", "Race one · win one · the start of something huge", vo.at("Race one") - 0.05, DUR, size=290)

h, j = blk(k7, k8, pn4, g2_blk, k9, k10, k11, k12, pn_kr, p2, q1, q2, p3)
A.scene("s2-spain", 95.3, DUR, h, j, css=E3_CSS)

A.tag(2.75, 17.75, "PIT WALL", "THE RACE ENGINEER")
A.tag(31.4, 44.72, "TEAM RADIO", "LIVE BROADCAST")
A.tag(73.36, 81.5, "BELGIAN GP", "FORCE INDIA · 2009")
A.tag(95.3, 103.65, "SPANISH GP", "MAY 2016")
A.tag(114.6, 139.9, "SPANISH GP", "15 MAY 2016")
A.tag(147.9, DUR, "SPANISH GP", "FIRST WIN")

if __name__ == "__main__":
    make_bgm(ROOT, [("Crossing_the_Chasm.mp3", 0.0, 0.0, DUR)], DUR)
    A.write(frame_a(DUR, 1, tags=A.tags, acts=ACTS_E3, strip=((0.25, 6.0),)))
