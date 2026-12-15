"""Start a new Retro Replay episode.
   python tools/new_episode.py e02-short-name "Video Title" --vo path/voiceover.mp3 [--brief path/editor_brief.docx] [--acts 7]
   python tools/new_episode.py --previews [--ep e02]     (after ACTS are filled in: add the act preview servers)
Makes episodes/<name>/ with research/ (voiceover, brief, empty source and photo lists), edit.py, gfx.py and cutouts.py
from tools/templates/, makes it the current episode, and adds a preview server for the full film to .claude/launch.json."""
import sys, json, shutil, subprocess, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent; T = R / "tools" / "templates"; LAUNCH = R.parent / ".claude" / "launch.json"
CLI = str(Path.home() / ".gemini/config/skills/hyperframes/scripts/plugin-cli.mjs")
SPARE = ["squire2", "squire3", "c46", "dummy4", "caprice2", "dice1", "carb0", "waywagon7"]   # cut-outs already in brand/card
WORDS = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"]
MUSIC = ["Cool_Vibes", "Backed_Vibes_Clean", "Funkorama", "Slow_Burn", "Deuces", "Lobby_Time", "Bass_Vibes", "Off_to_Osaka", "Dirt_Rhodes", "I_Knew_a_Guy", "Shades_of_Spring"]


def previews(ep):
    """one preview server for full/ and one per act, ports 32x0..; existing entries for this episode are replaced"""
    short = ep.name.split("-")[0]; L = json.loads(LAUNCH.read_text("utf8")) if LAUNCH.exists() else {"version": "0.0.1", "configurations": []}
    C = [c for c in L["configurations"] if not c["name"].startswith(f"retro-{short}-")]
    used = {c.get("port") for c in C}; base = next(b for b in range(3200, 3900, 10) if not used & set(range(b, b + 10)))
    sys.path[:0] = [str(ep)]; acts = []
    try:
        import edit; acts = [a["id"] for a in edit.ACTS if (ep / "segments" / a["id"]).exists()]
    except Exception: pass
    rel = lambda p: p.relative_to(R.parent).as_posix()
    for k, (n, p) in enumerate([("full", ep / "full")] + [(a[:6], ep / "segments" / a) for a in acts]):
        C.append({"name": f"retro-{short}-{n}", "runtimeExecutable": "node", "runtimeArgs": [CLI, "preview", "--foreground", "--no-open", f"--port={base + k}", rel(p)], "port": base + k})
    L["configurations"] = C; LAUNCH.parent.mkdir(exist_ok=True); LAUNCH.write_text(json.dumps(L, indent=2), "utf8")
    print(f"preview servers: retro-{short}-full on {base}" + (f", acts on {base + 1}-{base + len(acts)}" if acts else " (run --previews again after the first build for the acts)"))


if "--previews" in sys.argv:
    sys.argv.remove("--previews"); sys.path.insert(0, str(R / "tools")); from ep import EP; previews(EP); sys.exit()

a = sys.argv[1:]
if len(a) < 2 or a[0].startswith("-"): sys.exit(__doc__)
name, title = a[0], a[1]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
assert re.fullmatch(r"e\d{2,3}-[a-z0-9-]+", name), "name like e02-short-name (lowercase, dashes)"
ep = R / "episodes" / name
if ep.exists(): sys.exit(f"{ep} exists already")
n = int(opt("--acts", 7)); res = ep / "research"
for d in ("sources", "photos/img", "refs", "sheets"): (res / d).mkdir(parents=True)
(res / "sources/all.txt").write_text("# key youtube_id   (one per line; then python tools/fetch_sources.py)\n", "utf8")
(res / "sources/yt_meta.txt").write_text("", "utf8"); (res / "photos/credits.json").write_text("{}", "utf8")
(res / "photos/queries.txt").write_text("# key: Wikimedia Commons search   (then python tools/photo_hunt.py episodes/%s/research/photos/queries.txt)\n" % name, "utf8")
if opt("--vo"):
    vo = Path(opt("--vo"))
    if vo.suffix.lower() == ".mp3": shutil.copy2(vo, res / "master_vo.mp3")
    else: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vo), "-b:a", "256k", str(res / "master_vo.mp3")], check=True)
if opt("--brief"): shutil.copy2(opt("--brief"), res / "editor_brief.docx")
acts = [f' dict(id="seg-00-cold-open", parts=[("vo", 1, 4), ("card", "main"), ("vo", 5, 8)], music="{MUSIC[0]}"),'] + \
       [f' dict(id="seg-{k:02d}-act-{k}", parts=[("card", "a{k}"), ("vo", 0, 0)], music="{MUSIC[k % len(MUSIC)]}"),' for k in range(1, n + 1)]
acts[-1] = acts[-1].replace('("vo", 0, 0)]', '("vo", 0, 0), ("end", 10)]')
cards = [f' "main": ("Small line under the title", ["Title line one", "Title line two"], "{SPARE[0]}", 1180, -90, 70),'] + \
        [f' "a{k}": ("Part {WORDS[k - 1]}", ["Act title"], "{SPARE[k % len(SPARE)]}", 900, -40, 100),' for k in range(1, n + 1)]
src = (T / "edit.py").read_text("utf8").replace("__TITLE__", title.replace('"', '\\"')).replace("__EP__", name).replace("__ACTS__", "\n".join(acts)).replace("__CARDS__", "\n".join(cards))
(ep / "edit.py").write_text(src, "utf8")
for f in ("gfx.py", "cutouts.py"): shutil.copy2(T / f, ep / f)
(R / "episodes/CURRENT").write_text(name)
previews(ep)
print(f"""made episodes/{name}  (now the current episode)
next:
  python tools/audio_slicer.py transcribe episodes/{name}/research/master_vo.mp3 --out episodes/{name}/research/master_transcript.json
  python tools/align_brief.py episodes/{name}        -> research/scenes.json (needs research/editor_brief.docx)
  then fill in ACTS, CARDS and E in episodes/{name}/edit.py""" + ("" if opt("--vo") else "\n  (no --vo given: put the voiceover at research/master_vo.mp3 first)"))
