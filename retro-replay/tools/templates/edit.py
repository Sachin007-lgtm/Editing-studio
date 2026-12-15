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

TITLE = "__TITLE__"   # <title> of the full-film project

# One act per title card. parts: ("vo", first_scene, last_scene) | ("card", key in CARDS) | ("end", seconds of credits)
# Fill in the scene numbers once research/scenes.json exists (python tools/align_brief.py episodes/__EP__).
# Music: a file name (no .mp3) from assets_shared/music; one track per act, never the same track twice in a row.
ACTS = [  # id, parts, music
__ACTS__
]

CARDS = {  # small line, title lines, cut-out (brand/card/<name>.png), width px, left, bottom
# Placeholders use cut-outs from earlier episodes; trace new ones for this episode with tools/trace_cut.py (see cutouts.py).
__CARDS__
}

E = {  # scene number -> shots. Every scene in every ("vo", a, b) range needs an entry.
# 1: [V("source", 12.3, yr="1985"), P("photo", "in", at="word"), G("grid")],
}


# ---------------------------------------------------------------- episode data used by tools/build.py and tools/graphics.py
NAMES = []         # countdown-grid tile names for G("grid") / G("tally20") (list videos); leave empty otherwise
THUMBS = {}        # tile n -> ("v", source, seconds) or ("p", photo); written once to thumb/NN.jpg
MANUAL_CROP = {}   # source -> (x, y, w, h) as fractions of the frame: sprocket holes, TV-frame graphics, burned-in subtitles
SLIDE_SCANS = ()   # photo names starting with these get the black slide mount cropped off
