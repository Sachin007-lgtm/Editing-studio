"""Which episode the tools work on.
   1. --ep <name> on the command line (removed from sys.argv here), name = folder in episodes/ (prefix is enough: --ep e02)
   2. RR_EP environment variable
   3. episodes/CURRENT (written by new_episode.py and by  python tools/ep.py <name>)"""
import os, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
EPS = R / "episodes"


def _pick():
    a = sys.argv
    for i, x in enumerate(a):
        if x == "--ep" and i + 1 < len(a): n = a[i + 1]; del a[i:i + 2]; return n
        if x.startswith("--ep="): del a[i]; return x[5:]
    if os.environ.get("RR_EP"): return os.environ["RR_EP"]
    cur = EPS / "CURRENT"
    if cur.exists() and cur.read_text().strip(): return cur.read_text().strip()
    sys.exit("No episode chosen: pass --ep <name>, or run  python tools/ep.py <name>  once.")


def resolve(n):
    if (EPS / n).is_dir(): return EPS / n
    hits = [p for p in EPS.iterdir() if p.is_dir() and p.name.startswith(n)]
    if len(hits) != 1: sys.exit(f"Episode '{n}' not found or ambiguous: {[p.name for p in hits] or sorted(p.name for p in EPS.iterdir() if p.is_dir())}")
    return hits[0]


if __name__ == "__main__":   # python tools/ep.py <name>  -> make it the current episode; no argument -> print it
    if len(sys.argv) > 1: p = resolve(sys.argv[1]); (EPS / "CURRENT").write_text(p.name); print("current episode:", p.name)
    else: print((EPS / "CURRENT").read_text().strip() if (EPS / "CURRENT").exists() else "none")
    sys.exit()

EP = resolve(_pick())
