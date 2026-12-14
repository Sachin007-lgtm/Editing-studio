"""Find exact silence midpoints before each Act heading, slice 7 segment VOs (-16 LUFS),
and write per-segment local assets/transcript.json + segments/segments.json."""
import json
import sys
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
PFF = EP.parents[1]
sys.path.insert(0, str(PFF / "tools"))
from audio_slicer import find_silence_midpoint, slice_vo

VO_PATH = str(EP / "research/master_vo.mp3")
tx = json.loads((EP / "research/master_transcript.json").read_text(encoding="utf-8"))
ws = tx["words"]

# Find exact word start of each section heading
def find_heading(phrase, after=0.0):
    toks = [t.lower().strip(".,!?") for t in phrase.split()]
    for i in range(len(ws) - len(toks) + 1):
        if ws[i]["start"] < after:
            continue
        got = [ws[i + k]["word"].lower().strip(".,!?") for k in range(len(toks))]
        if got == toks:
            return i, ws[i]["start"], ws[i - 1]["end"] if i > 0 else 0.0
    raise RuntimeError(f"Heading not found: {phrase}")

headings = [
    ("seg-01-voice", "Act 1", 70.0),
    ("seg-02-arguments", "Act Two", 220.0),
    ("seg-03-peak", "Act 3", 460.0),
    ("seg-04-crack", "Act Four", 560.0),
    ("seg-05-last-race", "Act 5", 730.0),
    ("seg-06-ending", "What happens now", 875.0),
]

# Also check if Act 3 is "Act Three" or "Arguing on the radio"
for idx, (seg_id, ph, aft) in enumerate(headings):
    try:
        i, st, prev_end = find_heading(ph, aft)
    except RuntimeError:
        if seg_id == "seg-03-peak":
            for alt in ("Act Three", "Act three", "The peak", "Arguing on the radio"):
                try:
                    i, st, prev_end = find_heading(alt, aft)
                    print(f"Matched {seg_id} via {alt!r}")
                    break
                except RuntimeError:
                    continue
        else:
            raise
    mid_guess = (prev_end + st) / 2.0
    gaps = find_silence_midpoint(VO_PATH, mid_guess, window=4.0, noise_db=-35, min_dur=0.12)
    # Pick gap strictly between prev_end - 0.05 and st + 0.05 if possible
    good = [g for g in gaps if prev_end - 0.1 <= g["mid"] <= st + 0.1]
    split = good[0]["mid"] if good else round(mid_guess, 3)
    print(f"{seg_id:20s} prev_end={prev_end:7.3f} head_start={st:7.3f} -> split={split:7.3f} (gap={good[0] if good else None})")
    headings[idx] = (seg_id, split)

TOTAL_DUR = 997.757
bounds = [
    ("seg-00-cold-open", 0.0, headings[0][1]),
    ("seg-01-voice", headings[0][1], headings[1][1]),
    ("seg-02-arguments", headings[1][1], headings[2][1]),
    ("seg-03-peak", headings[2][1], headings[3][1]),
    ("seg-04-crack", headings[3][1], headings[4][1]),
    ("seg-05-last-race", headings[4][1], headings[5][1]),
    ("seg-06-ending", headings[5][1], TOTAL_DUR),
]

seg_meta = []
for sid, a, b in bounds:
    sdir = EP / "segments" / sid
    (sdir / "assets/audio").mkdir(parents=True, exist_ok=True)
    vo_out = sdir / "assets/audio/vo.wav"
    slice_vo(VO_PATH, a, b, str(vo_out))
    # Build local word transcript
    local_ws = []
    for w in ws:
        mid = 0.5 * (w["start"] + w["end"])
        if a - 0.02 <= mid <= b + 0.02:
            local_ws.append({
                "id": f"w{len(local_ws)}",
                "word": w["word"],
                "start": round(max(0.0, w["start"] - a), 3),
                "end": round(max(0.0, w["end"] - a), 3),
            })
    (sdir / "assets/transcript.json").write_text(
        json.dumps({"offset": a, "duration": round(b - a, 3), "words": local_ws}, indent=2),
        encoding="utf-8",
    )
    seg_meta.append({"id": sid, "start": round(a, 3), "end": round(b, 3), "dur": round(b - a, 3), "words": len(local_ws)})
    print(f"SLICED {sid:20s} [{a:7.3f} -> {b:7.3f}] dur={b-a:6.2f}s words={len(local_ws)}")

(EP / "segments/segments.json").write_text(json.dumps(seg_meta, indent=1), encoding="utf-8")
print("DONE segments.json")
