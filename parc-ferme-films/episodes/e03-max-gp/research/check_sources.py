"""Fix Act 2/3 split to 473.336 (before 'Act 3. The peak.'), verify all 19 shot indexes,
and generate compact contact sheets for visual shot selection."""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
PFF = EP.parents[1]
SRC = PFF / "research/sources"
SHEETS = EP / "research/sheets"
SHEETS.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(PFF / "tools"))
from audio_slicer import slice_vo

# Fix seg-02 / seg-03 split to 473.336
vo = str(EP / "research/master_vo.mp3")
tx = json.loads((EP / "research/master_transcript.json").read_text(encoding="utf-8"))
ws = tx["words"]
segs = json.loads((EP / "segments/segments.json").read_text(encoding="utf-8"))
for s in segs:
    if s["id"] == "seg-02-arguments":
        s["end"] = 473.336
        s["dur"] = round(s["end"] - s["start"], 3)
    elif s["id"] == "seg-03-peak":
        s["start"] = 473.336
        s["dur"] = round(s["end"] - s["start"], 3)

for s in segs:
    if s["id"] in ("seg-02-arguments", "seg-03-peak"):
        a, b = s["start"], s["end"]
        sdir = EP / "segments" / s["id"]
        slice_vo(vo, a, b, str(sdir / "assets/audio/vo.wav"))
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
        s["words"] = len(local_ws)
        print(f"RESLICED {s['id']} [{a:.3f} -> {b:.3f}] dur={b-a:.2f}s words={len(local_ws)}")

(EP / "segments/segments.json").write_text(json.dumps(segs, indent=1), encoding="utf-8")

need = [
    "3B3-C914d_c", "7QJ-N-AQJYc", "S-LMSpzlnc0", "2HczJcxEmQQ", "sG0rVJT_MT0",
    "C6h7NnkX7hk", "YJ0NYHONwts", "G_FfByX4QBI", "SsHvyYkJ_eY", "1_do-S8cRlU",
    "Fv-W-KNEiLc", "0NpZBy84Tp8", "wdrRFkj06g8", "tzD5FN_ELG0", "gYVEQWkpIMA",
    "kGMp1Byuwto", "t8HpVlineX4", "oAtYfF0_4-I", "Vyk_6bNm7lo",
]
print("\nShot indexes:")
for vid in need:
    sj = SRC / f"{vid}.shots.json"
    if sj.exists():
        d = json.loads(sj.read_text(encoding="utf-8"))
        print(f"  OK {vid:12s} {len(d['shots']):3d} shots / {d['duration']:5.1f}s")
    else:
        print(f"  MISSING {vid}")

def make_sheet(vid):
    step = 4 if vid in ("3B3-C914d_c", "SsHvyYkJ_eY", "1_do-S8cRlU", "Fv-W-KNEiLc", "0NpZBy84Tp8", "wdrRFkj06g8", "tzD5FN_ELG0") else 8
    subprocess.run([
        sys.executable, str(PFF / "tools/sheet2.py"), vid,
        "--step", str(step), "--out", str(SHEETS),
    ], check=True, stdout=subprocess.DEVNULL)
    return vid

print("\nGenerating contact sheets...")
with ThreadPoolExecutor(3) as ex:
    for v in ex.map(make_sheet, need):
        print("  SHEET", v, flush=True)
print("ALL_SHEETS_DONE")
