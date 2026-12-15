"""Shot index for source videos: every real cut (scene change or black) once, cached next to the source.

Why: clips must sit inside ONE source shot (client note 2026-12-09). With the index, a build can ask for
"a clean shot of at least N s in this window of this source" instead of guessing in-points from contact sheets.

Usage:
    python tools/shots_index.py <id> [<id> ...]      # writes research/sources/<id>.shots.json
    python tools/shots_index.py --all                # every research/sources/*.mp4 without an index
In code:
    from shots_index import shots, pick
    shots("lL_d84cN1UY")                     -> [(start, end), ...]
    pick("lL_d84cN1UY", 120, 180, 2.4)       -> src_in of the first shot in [120,180) that holds 2.4 s (+ margins)
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ep import EP as ROOT   # --ep <name>, RR_EP, or episodes/CURRENT
SRC = ROOT / "research" / "sources"
EPS = 0.12   # keep clear of a cut by this much


def _dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))


def _diffs(p):
    """Streams 96x54 RGB frames (chunks of 1500) and returns per-frame: diff to previous frame (grey),
    mean brightness, share of saturated red (F1 wipe) and a 64-bin colour histogram. Low memory."""
    import numpy as np
    W, H = 96, 54
    fb = W * H * 3
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"scale={W}:{H}:flags=area,format=rgb24",
                             "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=fb * 64)
    d, lum, red, hs, last = [], [], [], [], None
    while True:
        raw = proc.stdout.read(fb * 1500)
        if not raw:
            break
        c = np.frombuffer(raw[: len(raw) // fb * fb], np.uint8).reshape(-1, H, W, 3)
        g = c.mean(axis=3, dtype=np.float32)
        if last is not None:
            d.append(np.abs(g[:1] - last).mean(axis=(1, 2)))
        d.append(np.abs(np.diff(g, axis=0)).mean(axis=(1, 2)))
        last = g[-1:]
        lum.append(g.mean(axis=(1, 2)))
        r, gg, b = c[..., 0], c[..., 1], c[..., 2]
        red.append(((r > 120) & (gg < 70) & (b < 80)).mean(axis=(1, 2)))
        q = (c >> 6).astype(np.int32)
        idx = (q[..., 0] * 16 + q[..., 1] * 4 + q[..., 2]).reshape(len(c), -1)
        off = (np.arange(len(c)) * 64)[:, None]
        hs.append((np.bincount((idx + off).ravel(), minlength=64 * len(c)).reshape(len(c), 64) / idx.shape[1]).astype(np.float32))
    proc.wait()
    return np.concatenate(d), np.concatenate(lum), np.concatenate(red), np.concatenate(hs)


def build(sid):
    """Cut = a frame-difference spike well above its neighbours (works for same-colour cuts that scdet misses,
    ignores smooth pans). Black (mean < 12) frames are never part of a shot."""
    import numpy as np
    p = SRC / f"{sid}.mp4"
    fps_s = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", str(p)]).decode().strip()
    n_, d_ = fps_s.split("/"); fps = float(n_) / float(d_)
    d, lum, red, h = _diffs(p)
    N = len(d)
    cut = np.zeros(N + 1, bool)
    for i in range(N):
        lo, hi = max(0, i - 6), min(N, i + 7)
        nb = np.concatenate([d[lo:i], d[i + 1:hi]])
        base = np.median(nb) if len(nb) else 0
        if d[i] > max(9.0, 3.2 * base + 4.0):
            cut[i + 1] = True
    # dissolves: the colour histogram a quarter second apart changes a lot (pans keep it, cuts/dissolves don't)
    k2 = max(4, int(round(fps * 0.24)))
    hd = 0.5 * np.abs(h[k2:] - h[:-k2]).sum(axis=1)
    for i in range(len(hd)):
        if hd[i] > 0.3 and hd[i] >= hd[max(0, i - k2):i + k2 + 1].max():
            cut[min(N, i + k2 // 2)] = True
    black = (lum < 12) | (red > 0.22)   # black or a red F1 wipe: never part of a shot
    k = int(round(fps * 0.25))          # + a quarter second either side (wipes fade in/out over the picture)
    black = np.convolve(black.astype(int), np.ones(2 * k + 1, int), mode="same") > 0
    D = (N + 1) / fps
    shots, start = [], None
    for i in range(N + 1):
        if black[i] or cut[i]:
            if start is not None and i - start >= 2:
                shots.append((round(start / fps, 3), round(i / fps, 3)))
            start = None if black[i] else i
        elif start is None:
            start = i
    if start is not None and N + 1 - start >= 2:
        shots.append((round(start / fps, 3), round(D, 3)))
    (SRC / f"{sid}.shots.json").write_text(json.dumps({"duration": D, "shots": shots}), encoding="utf-8")
    return sid, len(shots), D


_cache = {}


def shots(sid):
    if sid not in _cache:
        f = SRC / f"{sid}.shots.json"
        if not f.exists():
            build(sid)
        _cache[sid] = [tuple(s) for s in json.loads(f.read_text(encoding="utf-8"))["shots"]]
    return _cache[sid]


def pick(sid, w0, w1, need, used=None, where="mid"):
    """src_in for a clip of `need` seconds inside one shot that starts in [w0, w1).
    where: 'start' (begin of the shot), 'mid' (centre), 'end' (finish of the shot).
    used: optional set of shot starts already taken (keeps repeated calls from reusing a shot)."""
    for a, b in shots(sid):
        if not (w0 <= a < w1) and not (a < w0 < b):
            continue
        lo, hi = max(a, w0) + EPS, b - EPS
        if hi - lo < need + 0.6:     # cut_clips adds 0.6 s headroom after the slot
            continue
        if used is not None and a in used:
            continue
        if used is not None:
            used.add(a)
        span = hi - lo - need - 0.6
        return round(lo + {"start": 0.0, "mid": span / 2, "end": span}[where], 2)
    raise ValueError(f"no clean {need:.2f}s shot in {sid} [{w0},{w1})")


if __name__ == "__main__":
    ids = [p.stem for p in SRC.glob("*.mp4") if not (SRC / f"{p.stem}.shots.json").exists()] if "--all" in sys.argv else sys.argv[1:]
    with ThreadPoolExecutor(4) as ex:
        for sid, n, D in ex.map(build, ids):
            print(f"{sid}: {n} shots in {D:.0f}s")
