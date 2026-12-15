"""Download the period footage an episode needs and index its shots.
   python tools/fetch_sources.py [--ep <name>] [list.txt]
research/sources/<list> (default all.txt): one "key youtube_id" per line. For every line:
  - <key>.mp4 at <=720p (skipped when it exists),
  - a line "id|channel|title" in yt_meta.txt (the on-screen credit and the end-card credits come from it),
  - <key>.shots.json, the shot index build.py uses to keep every clip inside one source shot.
A list other than all.txt is appended to all.txt, so build.py sees every key."""
import sys, subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ep import EP

SRC = EP / "research" / "sources"; SRC.mkdir(parents=True, exist_ok=True)
lst = SRC / (sys.argv[1] if len(sys.argv) > 1 else "all.txt")
rows = [l.split()[:2] for l in lst.read_text("utf8").splitlines() if len(l.split()) >= 2 and not l.startswith("#")]
allf = SRC / "all.txt"; have = {l.split()[0] for l in allf.read_text("utf8").splitlines() if l.strip()} if allf.exists() else set()
if lst != allf:
    with allf.open("a", encoding="utf8") as f: f.writelines(f"{k} {v}\n" for k, v in rows if k not in have)
meta = SRC / "yt_meta.txt"; known = {l.split("|")[0] for l in meta.read_text("utf8", errors="replace").splitlines()} if meta.exists() else set()
YT = [sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--js-runtimes", "node"]


def one(kv):
    k, v = kv; url = f"https://www.youtube.com/watch?v={v}"; out = []
    if not (SRC / f"{k}.mp4").exists():
        r = subprocess.run(YT + ["-f", "bv*[height<=720][ext=mp4][vcodec^=avc]/bv*[height<=720]/b[height<=720]", "--remux-video", "mp4", "-o", str(SRC / f"{k}.%(ext)s"), "--", url], capture_output=True, text=True)
        out.append(f"{k}: " + ("ok" if (SRC / f"{k}.mp4").exists() else "FAILED " + (r.stderr.strip().splitlines() or ["?"])[-1]))
    if v not in known:
        r = subprocess.run(YT + ["--skip-download", "--print", "%(id)s|%(channel)s|%(title)s", "--", url], capture_output=True, text=True, encoding="utf8", errors="replace")
        if r.stdout.strip(): out.append(("META", r.stdout.strip().splitlines()[0]))
    return out


with ThreadPoolExecutor(4) as ex: res = [x for o in ex.map(one, rows) for x in o]
new_meta = [x[1] for x in res if isinstance(x, tuple)]
if new_meta:
    with meta.open("a", encoding="utf8") as f: f.writelines(m + "\n" for m in new_meta)
for x in res:
    if not isinstance(x, tuple): print(x)
todo = [k for k, _ in rows if (SRC / f"{k}.mp4").exists() and not (SRC / f"{k}.shots.json").exists()]
if todo: subprocess.run([sys.executable, str(Path(__file__).with_name("shots_index.py")), "--ep", EP.name] + todo, check=True)
print(f"{EP.name}: {sum((SRC / f'{k}.mp4').exists() for k, _ in rows)}/{len(rows)} sources, {len(new_meta)} new credits, {len(todo)} indexed")
