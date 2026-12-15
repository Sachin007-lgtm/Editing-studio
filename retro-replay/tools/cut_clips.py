"""Cut a segment's clips from local sources per clips_manifest.json.
Usage: python tools/cut_clips.py segments/<seg>/clips_manifest.json [--only id,id | --fixed] [--sheet]
shot_fixes.json next to the manifest (from fix_shots.py) overrides src_in / speed per clip.
Each clip: 1920x1080, 30 fps, keyframe every 1 s, no audio, length = slot + 0.6 s headroom."""
import json, subprocess, sys, os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ep import EP as ROOT   # --ep <name>, RR_EP, or episodes/CURRENT
SRC = ROOT / "research" / "sources"


def cut(c, out_dir, fix=None):
    a, b = c["slot"]
    dur = round(b - a + 0.6, 2)
    src_in, speed = c["src_in"], 1.0
    if fix and fix.get("src") == c["src"] and abs(fix["src_in_orig"] - c["src_in"]) < 1e-6:
        src_in, speed = fix["src_in"], fix.get("speed", 1.0)
    vf = []
    if c.get("crop"):
        vf.append(f"crop={c['crop']}")
    vf += ["scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos", "crop=1920:1080", "setsar=1"]
    if speed < 0.999:   # slow-down to fit one shot; interpolate when it is strong enough to judder
        vf += [f"setpts=PTS/{speed}"] + (["minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1"] if speed < 0.8 else [])
    vf += ["fps=30"]
    read = round(dur * speed + 0.1, 2)
    out = out_dir / f"{c['id']}.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(src_in), "-t", str(read), "-i", str(SRC / f"{c['src']}.mp4"), "-t", str(dur),
           "-vf", ",".join(vf), "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
           "-r", "30", "-g", "30", "-keyint_min", "30", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    got = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)]))
    ok = got >= (b - a) + 0.45
    print(f"{c['id']:22s} slot {b-a:5.2f}s file {got:5.2f}s in {src_in} x{speed} {'OK' if ok else 'SHORT!'}")
    return out


def sheet(paths, out):
    from PIL import Image, ImageDraw
    thumbs = []
    for p in paths:
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))
        row = []
        for f in (0.1, 0.5, 0.9):
            tmp = p.with_suffix(f".{int(f*10)}.jpg")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d * f * 0.85), "-i", str(p), "-frames:v", "1", "-vf", "scale=384:-1", str(tmp)], check=True)
            row.append(Image.open(tmp).copy()); tmp.unlink()
        thumbs.append((p.stem, row))
    W, H = 384, 216
    img = Image.new("RGB", (W * 3, (H + 24) * len(thumbs)), "black")
    dr = ImageDraw.Draw(img)
    for i, (name, row) in enumerate(thumbs):
        dr.text((6, i * (H + 24) + 4), name, fill="yellow")
        for j, t in enumerate(row):
            img.paste(t, (j * W, i * (H + 24) + 24))
    img.save(out, quality=80)


if __name__ == "__main__":
    man = Path(sys.argv[1]).resolve()
    data = json.loads(man.read_text(encoding="utf-8"))
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    out_dir = man.parent / "assets" / "clips"
    out_dir.mkdir(parents=True, exist_ok=True)
    fx = man.parent / "shot_fixes.json"
    fixes = json.loads(fx.read_text(encoding="utf-8")) if fx.exists() else {}
    if "--fixed" in sys.argv:
        only = set(fixes)
    from concurrent.futures import ThreadPoolExecutor
    todo = [c for c in data["clips"] if not only or c["id"] in only]
    with ThreadPoolExecutor(4) as ex:
        made = list(ex.map(lambda c: cut(c, out_dir, fixes.get(c["id"])), todo))
    if "--sheet" in sys.argv:
        sheet(made, man.parent / "clips_sheet.jpg")
        print("sheet:", man.parent / "clips_sheet.jpg")
