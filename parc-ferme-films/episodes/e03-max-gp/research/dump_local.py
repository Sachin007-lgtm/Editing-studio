"""Print segment-local sentence timings for all 7 segments to make build.py authoring exact."""
import json
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
segs = json.loads((EP / "segments/segments.json").read_text(encoding="utf-8"))
for s in segs:
    p = EP / "segments" / s["id"] / "assets/transcript.json"
    if not p.exists():
        continue
    tx = json.loads(p.read_text(encoding="utf-8"))
    ws = tx["words"]
    print(f"\n================ {s['id']} (dur={s['dur']:.3f}s, {len(ws)} words) ================")
    buf, st = [], None
    for w in ws:
        if st is None:
            st = w["start"]
        buf.append(w["word"])
        if w["word"][-1:] in ".!?" or len(buf) >= 16:
            print(f"  [{st:6.2f} - {w['end']:6.2f}] {' '.join(buf)}")
            buf, st = [], None
    if buf:
        print(f"  [{st:6.2f} - {ws[-1]['end']:6.2f}] {' '.join(buf)}")
