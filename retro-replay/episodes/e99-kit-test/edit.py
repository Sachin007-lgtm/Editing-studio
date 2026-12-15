"""THE EDIT. One entry per script scene -> list of shots. This file is the source of truth: change a shot here, then
   python tools/build.py [act ...]
V(source, in_seconds)   period clip from research/sources (the tool keeps it inside one source shot)
P(photo, move)          photo from research/photos/img; move = in|out|l|r|u|d ; pr=1 = framed print on paper
G(name)                 drawn graphic: g_<name> in this episode's gfx.py, else in tools/graphics.py ; C() = previous shot simply continues
at="word"               cut exactly on that narrated word (else the scene is split evenly between cues)
num=(n,"NAME")          numbered feature label ; lab=("BIG","small") name label ; yr="1985" corner ribbon
st=("BIG","small")      verdict stamp ; full=1 fill the 16:9 frame instead of the bordered 4:3"""
def V(s, t, **k): return dict(k, k="v", s=s, t=t)
def P(s, m="in", **k): return dict(k, k="p", s=s, m=m)
def G(s, **k): return dict(k, k="g", s=s)
def C(**k): return dict(k, k="c")

TITLE = "Kit Test"   # <title> of the full-film project

# One act per title card. parts: ("vo", first_scene, last_scene) | ("card", key in CARDS) | ("end", seconds of credits)
# Fill in the scene numbers once research/scenes.json exists (python tools/align_brief.py episodes/e99-kit-test).
# Music: a file name (no .mp3) from assets_shared/music; one track per act, never the same track twice in a row.
ACTS = [  # id, parts, music
 dict(id="seg-00-cold-open", parts=[("vo", 1, 4), ("card", "main"), ("vo", 5, 8)], music="Cool_Vibes"),
 dict(id="seg-01-act-1", parts=[("card", "a1"), ("vo", 9, 10)], music="Backed_Vibes_Clean"),
 dict(id="seg-02-act-2", parts=[("card", "a2"), ("vo", 11, 12), ("end", 10)], music="Funkorama"),
]

CARDS = {  # small line, title lines, cut-out (brand/card/<name>.png), width px, left, bottom
# Placeholders use cut-outs from earlier episodes; trace new ones for this episode with tools/trace_cut.py (see cutouts.py).
 "main": ("Small line under the title", ["Title line one", "Title line two"], "squire2", 1180, -90, 70),
 "a1": ("Part One", ["Fill ’Er Up"], "squire3", 900, -40, 100),
 "a2": ("Part Two", ["Act title"], "c46", 900, -40, 100),
}

E = {  # scene number -> shots. Every scene in every ("vo", a, b) range needs an entry.
# 1: [V("source", 12.3, yr="1985"), P("photo", "in", at="word"), G("grid")],
1: [{'yr': '1985', 'full': 1, 'k': 'v', 's': 'buick85', 't': 8.4}, {'at': 'new', 'k': 'v', 's': 'olds84', 't': 35.9}, {'at': 'dashboard', 'k': 'p', 's': 'ashtray4', 'm': 'in'}, {'at': 'rear', 'k': 'v', 's': 'cap80', 't': 61.4}, {'at': 'trunk', 'k': 'p', 's': 'caprice2', 'm': 'in'}],
2: [{'k': 'p', 's': 'waywagon7', 'm': 'in'}, {'at': 'children', 'k': 'v', 's': 'voyager', 't': 8.4}],
3: [{'k': 'v', 's': 'taurus', 't': 10.9}, {'at': 'just', 'k': 'v', 's': 'cap80', 't': 298.7}],
4: [{'yr': '1980s', 'full': 1, 'k': 'v', 's': 'comps', 't': 29.9}, {'at': 'most', 'st': ('ILLEGAL', 'or engineered away'), 'k': 'p', 's': 'squire3', 'm': 'r'}],
5: [{'k': 'g', 's': 'grid'}],
6: [{'st': ('BANNED', 'outright'), 'k': 'v', 's': 'leadban', 't': 19.7}, {'at': 'quietly', 'st': ('RETIRED', 'by the rulebook'), 'k': 'v', 's': 'pop', 't': 87.3}],
7: [{'k': 'v', 's': 'armor89', 't': 0.3}, {'at': 'Saturday', 'k': 'v', 's': 'taurus2', 't': 0.8}],
8: [{'full': 1, 'k': 'v', 's': 'tex80', 't': 15.4}],
9: [{'yr': '1980', 'k': 'v', 's': 'texnews', 't': 0.0}, {'at': 'choice', 'k': 'v', 's': 'leadban', 't': 3.8}, {'at': 'leaded', 'num': (1, 'Leaded gasoline'), 'k': 'v', 's': 'leadban', 't': 19.7}, {'at': 'unleaded.', 'k': 'v', 's': 'leadban', 't': 64.5}, {'at': 'cheaper,', 'k': 'v', 's': 'texnews', 't': 18.1}, {'at': 'people', 'k': 'v', 's': 'texnews', 't': 15.3}],
10: [{'k': 'g', 's': 'tel'}, {'at': 'kept', 'k': 'v', 's': 'buickld', 't': 175.4}, {'at': 'been', 'yr': '1968', 'full': 1, 'k': 'v', 's': 'hm3', 't': 54.4}],
11: [{'k': 'g', 's': 'example'}],
12: [{'k': 'v', 's': 'texnews', 't': 34.8}, {'at': 'checked', 'k': 'v', 's': 'olds86', 't': 577.6}, {'at': 'Nobody', 'k': 'p', 's': 'gasline1', 'm': 'in'}, {'at': 'tailpipe.', 'k': 'v', 's': 'thamessmog', 't': 0.0}],
}


# ---------------------------------------------------------------- episode data used by tools/build.py and tools/graphics.py
NAMES = ["Leaded gas", "Lap belts", "Way-back seat", "Pop-ups", "Ashtray", "No-exit trunk"]         # countdown-grid tile names for G("grid") / G("tally20") (list videos); leave empty otherwise
THUMBS = {1: ("v", "leadban", 20.5), 2: ("v", "cap80", 63), 3: ("p", "waywagon7"), 4: ("v", "pop", 36.8), 5: ("p", "ashtray4"), 6: ("p", "caprice2")}        # tile n -> ("v", source, seconds) or ("p", photo); written once to thumb/NN.jpg
MANUAL_CROP = {}   # source -> (x, y, w, h) as fractions of the frame: sprocket holes, TV-frame graphics, burned-in subtitles
SLIDE_SCANS = ()   # photo names starting with these get the black slide mount cropped off
