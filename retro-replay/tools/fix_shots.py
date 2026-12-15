"""Re-time clip in-points so each slot sits inside ONE source shot (no stray micro-cuts / black frames).

Why: the sources (esp. 75g-CHdWTTQ) are fast-cut montages; a fixed src_in often straddles 1-3 source cuts,
so the slot showed the wrong shot or a black flash ("clips cutting / misaligned", client note 2026-12-09).

For every clip in segments/*/clips_manifest.json:
  1. detect shot boundaries in the source around src_in (scdet + blackdetect, downscaled)
  2. intended shot = the one under the clip's mid-frame (what the contact sheet / naming was based on)
  3. shot long enough   -> shift src_in minimally so the slot fits inside it
     shot a bit short   -> start at shot start and slow it down (speed >= 0.72)
     shot far too short -> extend with the longer neighbour shot (one clean cut, both parts >= 1 s)
Writes segments/<seg>/shot_fixes.json {id: {src_in, speed}}; cut_clips.py applies it (manifests stay untouched,
because seg-04..06 regenerate theirs from build.py).
Usage: python tools/fix_shots.py [--apply] [--segments seg-01-gamble,...] [--root episodes/e02-rules]"""
import json, re, subprocess, sys, glob, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "sources"
PAD = 8.0          # seconds of source examined either side
MIN_SPEED = 0.85   # slowest allowed slow-down
EPS = 0.08         # keep this far from a boundary


def boundaries(src, t0, t1):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(t0), "-i", str(src), "-t", str(t1 - t0),
                          "-vf", "scale=480:-2,scdet=threshold=12,blackdetect=d=0.04:pix_th=0.08", "-an", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    cuts = [t0 + float(x) for x in re.findall(r"lavfi\.scd\.time: ([\d.]+)", out)]
    blacks = [(t0 + float(a), t0 + float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", out)]
    zones = [[c - 0.04, c + 0.04] for c in cuts] + [[a - 0.04, b + 0.04] for a, b in blacks]
    zones.sort()
    merged = []
    for z in zones:                      # dissolves = clusters of detections -> one zone
        if merged and z[0] <= merged[-1][1] + 0.35:
            merged[-1][1] = max(merged[-1][1], z[1])
        else:
            merged.append(list(z))
    shots, prev = [], t0
    for a, b in merged:
        if a - prev > 0.2:
            shots.append([prev + EPS, a - EPS])
        prev = b
    if t1 - prev > 0.2:
        shots.append([prev + EPS, t1 - EPS])
    return shots


def plan(c):
    a, b = c["slot"]
    slot = b - a
    need = slot + 0.12
    src_in = c["src_in"]
    srcf = SRC / f"{c['src']}.mp4"
    t0 = max(0.0, src_in - PAD)
    shots = boundaries(srcf, t0, src_in + slot + PAD)
    mid = src_in + 0.425 * (slot + 0.6)
    idx = min(range(len(shots)), key=lambda i: 0 if shots[i][0] <= mid <= shots[i][1] else min(abs(mid - shots[i][0]), abs(mid - shots[i][1])))
    s0, s1 = shots[idx]
    L = s1 - s0
    if L >= need:
        new = min(max(src_in, s0), s1 - need)
        return dict(src_in=round(new, 2), speed=1.0, how="fit" if abs(new - src_in) > 0.01 else "ok")
    if L / need >= MIN_SPEED:
        return dict(src_in=round(s0, 2), speed=round(L / need, 3), how="slow")
    # build the slot from consecutive WHOLE shots around the intended one: every visible part >= 1 s,
    # joined only across hard cuts / short dissolves (never across black), mild slow-down allowed.
    best = None
    for i in range(idx, -1, -1):
        if i < idx and shots[i + 1][0] - shots[i][1] > 0.3:
            break
        for j in range(idx, len(shots)):
            if j > idx and shots[j][0] - shots[j - 1][1] > 0.3:
                break
            if any(shots[k][1] - shots[k][0] < 1.0 for k in range(i + 1, j)):
                continue
            total = shots[j][1] - shots[i][0]
            if total / need < MIN_SPEED:
                continue
            speed = min(1.0, total / need)
            span = need * speed
            st = max(shots[i][0], min(shots[j][1] - span, max(shots[i][0], shots[idx][0] - 0.0)))
            first = (shots[i][1] - st) / speed if i < j else 9
            last = (st + span - shots[j][0]) / speed if i < j else 9
            if first < 1.0 or last < 1.0:
                continue
            score = (j - i, -min(shots[idx][1], st + span) + max(shots[idx][0], st))
            if best is None or score < best[0]:
                best = (score, dict(src_in=round(st, 2), speed=round(speed, 3), how=f"span{j - i + 1}"))
    if best:
        return best[1]
    # montage too fast here: take the nearest long-enough shot within +-15 s (same event in a chronological source)
    for reach in (15, 40):
        wide = boundaries(srcf, max(0.0, src_in - reach), src_in + slot + reach)
        cands = [w for w in wide if (w[1] - w[0]) / need >= MIN_SPEED]
        if cands:   # one long-enough shot nearby
            w = min(cands, key=lambda w: abs((w[0] + w[1]) / 2 - mid))
            Lw = w[1] - w[0]
            if Lw >= need:
                st = min(max(mid - need / 2, w[0]), w[1] - need)
                return dict(src_in=round(st, 2), speed=1.0, how=f"near{(w[0] + w[1]) / 2 - mid:+.0f}s")
            return dict(src_in=round(w[0], 2), speed=round(Lw / need, 3), how=f"near{(w[0] + w[1]) / 2 - mid:+.0f}s-slow")
        # else: a run of consecutive whole shots (each >= 1 s, hard cuts only) nearest the intended moment
        runs = []
        for i in range(len(wide)):
            for j in range(i + 1, min(i + 3, len(wide))):
                if any(wide[k][1] - wide[k][0] < 1.0 for k in range(i, j + 1)):
                    break
                if wide[j][0] - wide[j - 1][1] > 0.3:
                    break
                total = wide[j][1] - wide[i][0]
                if total / need >= MIN_SPEED:
                    sp = min(1.0, total / need)
                    if wide[i][0] + need * sp - wide[j][0] < 1.0:   # last shot would only flash
                        continue
                    runs.append((abs((wide[i][0] + wide[j][1]) / 2 - mid), j - i, dict(src_in=round(wide[i][0], 2), speed=round(sp, 3), how=f"run{j - i + 1}@{wide[i][0] - src_in:+.0f}s")))
                    break
        if runs:
            return min(runs, key=lambda r: (r[0], r[1]))[2]
    return dict(src_in=round(s0, 2), speed=round(L / need, 3), how="slow-max")   # never run past the shot


def main():
    apply = "--apply" in sys.argv
    only = None
    if "--segments" in sys.argv:
        only = set(sys.argv[sys.argv.index("--segments") + 1].split(","))
    ep = Path(sys.argv[sys.argv.index("--root") + 1]).resolve() if "--root" in sys.argv else ROOT   # episode folder
    mans = [m for m in sorted(glob.glob(str(ep / "segments" / "*" / "clips_manifest.json")))
            if not only or Path(m).parent.name in only]
    for man in mans:
        data = json.load(open(man, encoding="utf-8"))
        clips = [c for c in data["clips"] if c.get("src") and (SRC / f"{c['src']}.mp4").exists()]
        with ThreadPoolExecutor(8) as ex:
            plans = list(ex.map(plan, clips))
        fixes = {}
        for c, p in zip(clips, plans):
            if p["how"] != "ok":
                print(f"{Path(man).parent.name:18s} {c['id']:22s} in {c['src_in']:8.2f} -> {p['src_in']:8.2f}  speed {p['speed']:.2f}  {p['how']}")
                fixes[c["id"]] = dict(src=c["src"], src_in_orig=c["src_in"], src_in=p["src_in"], speed=p["speed"], how=p["how"])
        if apply:
            (Path(man).parent / "shot_fixes.json").write_text(json.dumps(fixes, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
