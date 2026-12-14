"""Render an episode as fast as possible: laptop + 3 Google Cloud Run regions at once, then join.

Multi-region farm (2026-12-09): Cloud Run CPU quota is 20 vCPU PER REGION, so the same render stack runs in 3 regions
(5 instances x 4 vCPU each = 60 vCPU total) and segments are shared out between them.
  us-central1  : stack "hyperframes", deployed by `hyperframes cloudrun deploy` (state in ~/.hyperframes)
  asia-south1  : stack "hf-in", plain terraform in %LOCALAPPDATA%/pff-tools/cloudrun-asia-south1/tf, CLI state in .../cfg
  europe-west1 : stack "hf-eu", same under cloudrun-europe-west1
NEVER run `hyperframes cloudrun deploy` with a different --region: its single terraform state would destroy the
us-central1 stack. Extra regions are separate terraform copies with their own project_name prefix; the CLI is
pointed at each one with HYPERFRAMES_CONFIG_DIR=<region>/cfg. See PLAYBOOK.md "Cloud rendering".

Speed-ups (2026-12-09):
  * Uploads are kept small (home upload measured 3.9 MB/s; ~3.5 min fixed prep per cloud segment), so cloud segments are uploaded from a SLIM STAGED COPY in
    %LOCALAPPDATA%/pff-tools/stage/<seg>: only files the compositions reference (no snapshots, thumbnails, test
    videos, unused clips), clips re-encoded at CRF 21 (~35% smaller, SSIM > 0.99), WAV audio -> lossless FLAC.
    The segment folders themselves are never modified. Staging is cached, and HyperFrames skips re-uploading a
    staged segment whose content hasn't changed.
  * The laptop renders some segments locally at the same time (1080p only); a simple time model decides who
    renders what. --plan-only prints the split and the estimate.

Usage (from parc-ferme-films/):
    python tools/cloud_render.py -o deliverables/PFF-E02-final.mp4                 # all segments/seg-*/
    python tools/cloud_render.py --segments seg-03-reset seg-06-ending --no-join   # just some segments
    python tools/cloud_render.py --plan-only                                       # who would render what
    python tools/cloud_render.py --no-local / --regions us-central1                # restrict the workers
    python tools/cloud_render.py --resolution 4k -o ...                            # supersampled 3840x2160 (cloud only)
Outputs land in segments/<seg>/output/<seg>.mp4 (4k: <seg>-4k.mp4); tools/join_segments.py stitches them.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PFF = Path(__file__).resolve().parents[1]
ROOT = PFF          # project whose segments/seg-*/ are rendered; --root points it at another episode folder
RID_PREFIX = "pff"
def _hf_cmd() -> list[str]:
    for cand in (
        Path.home() / ".gemini/config/skills/hyperframes/scripts/plugin-cli.mjs",
        PFF.parent / ".agents/skills/hyperframes/scripts/plugin-cli.mjs",
    ):
        if cand.exists():
            return ["node", str(cand)]
    hf = shutil.which("hyperframes")
    return [hf] if hf else ["npx", "--yes", "hyperframes@0.9.104"]


HF_CMD = _hf_cmd()
PROJECT = "project-28cf77de-9164-4e53-a79"
LOCAL = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "pff-tools"
STAGE = LOCAL / "stage"
# region -> HYPERFRAMES_CONFIG_DIR (None = default ~/.hyperframes). Each: 5 instances x 4 vCPU x 8 GiB.
REGIONS = {
    "us-central1": None,
    "asia-south1": LOCAL / "cloudrun-asia-south1" / "cfg",
    "europe-west1": LOCAL / "cloudrun-europe-west1" / "cfg",
}
INSTANCES = 5
# Time model (measured 2026-12-08/09 on the 64 s seg-04, 1080p): seconds of work per second of video.
LOCAL_X = 6.6              # laptop, whole segment
CLOUD_X = 16 / INSTANCES   # one 4-vCPU instance ~16 s per video second; a segment is split over 5
SEG_OVERHEAD = 210         # site packing + cloud plan stage + cold start + assemble + download, per cloud segment (measured)
STAGED_RATIO = 0.6         # staged upload size vs referenced source size (estimate before staging)
CLIP_CRF = 21
FOURK_CHUNK = 300          # max frames per chunk at 4K (10 s) -- untested guess after the 8 GiB OOM
# Windows: HyperFrames spawns `gcloud` without a shell, which can't start gcloud.cmd -> gcloud.exe shim in %LOCALAPPDATA%\pff-tools\bin.
SHIM = LOCAL / "bin"   # build from tools/bin/gcloud_shim.cs (csc.exe); must live OUTSIDE the project
ENV = dict(os.environ, PATH=str(SHIM) + os.pathsep + os.environ.get("PATH", ""))
REF = re.compile(r"assets/[A-Za-z0-9_./\-]+\.[A-Za-z0-9]+")
TEXT_EXT = {".html", ".js", ".css", ".json", ".mjs"}
_print_lock = threading.Lock()


def say(*a):
    with _print_lock:
        print(*a, flush=True)


def gcloud():
    return "gcloud.cmd" if sys.platform == "win32" else "gcloud"


def seg_seconds(seg: Path) -> float:
    m = re.search(r'data-duration="([\d.]+)"', (seg / "index.html").read_text(encoding="utf-8", errors="replace"))
    return float(m.group(1)) if m else 60.0


def out_path(seg: Path, args) -> Path:
    return seg / "output" / (f"{seg.name}-4k.mp4" if args.resolution == "4k" else f"{seg.name}.mp4")


# ---------------------------------------------------------------- staging (slim upload copy)
def needed_files(seg: Path):
    """index.html + compositions + manifests, plus every assets/ path they (or referenced text files) mention."""
    base = [p for p in [seg / "index.html", seg / "hyperframes.json", seg / "package.json"] if p.exists()]
    if (seg / "compositions").exists():
        base += sorted((seg / "compositions").rglob("*"))
    files = {p.relative_to(seg).as_posix() for p in base if p.is_file()}
    todo = list(files)
    while todo:
        p = seg / todo.pop()
        if p.suffix.lower() not in TEXT_EXT:
            continue
        for ref in REF.findall(p.read_text(encoding="utf-8", errors="replace")):
            if ref not in files and (seg / ref).is_file():
                files.add(ref)
                todo.append(ref)
    return sorted(files)


def referenced_bytes(seg: Path) -> int:
    return sum((seg / f).stat().st_size for f in needed_files(seg))


def stage_dir() -> Path:
    # other projects get their own staging area: segment names (seg-00-...) repeat between projects
    return STAGE if ROOT == PFF else STAGE / f"_{ROOT.parent.name}_{ROOT.name}"


def stage(seg: Path) -> Path:
    STAGE_ = stage_dir()
    dst = STAGE_ / seg.name
    dst.mkdir(parents=True, exist_ok=True)
    cache_f = STAGE_ / f"{seg.name}.cache.json"
    cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
    files = needed_files(seg)
    wavs = [f for f in files if f.lower().endswith(".wav")]
    keep, jobs = set(), []
    for rel in files:
        src = seg / rel
        if rel in wavs:
            out_rel, enc_args = rel[:-4] + ".flac", ["-c:a", "flac", "-compression_level", "8"]
        elif rel.startswith("assets/clips/") and rel.lower().endswith(".mp4"):
            out_rel = rel
            enc_args = ["-an", "-c:v", "libx264", "-preset", "medium", "-crf", str(CLIP_CRF), "-pix_fmt", "yuv420p",
                        "-r", "30", "-g", "30", "-keyint_min", "30", "-movflags", "+faststart"]
        else:
            out_rel, enc_args = rel, None
        keep.add(out_rel)
        out = dst / out_rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix.lower() in (".html", ".js"):      # point audio references at the .flac copies
            data = src.read_bytes()                      # bytes in/out: keep line endings exactly as authored
            for w in wavs:
                data = data.replace(w.encode(), (w[:-4] + ".flac").encode())
            if not out.exists() or out.read_bytes() != data:
                out.write_bytes(data)
            continue
        st = src.stat()
        sig = [st.st_size, int(st.st_mtime), CLIP_CRF if enc_args else 0]
        if out.exists() and cache.get(out_rel) == sig:
            continue
        if enc_args is None:
            shutil.copy2(src, out)
            cache[out_rel] = sig
        else:
            jobs.append((src, out, enc_args, out_rel, sig))

    def enc(j):
        src, out, enc_args, out_rel, sig = j
        tmp = out.with_name(out.stem + ".tmp" + out.suffix)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), *enc_args, str(tmp)], check=True)
        os.replace(tmp, out)
        return out_rel, sig

    with ThreadPoolExecutor(3) as ex:
        for out_rel, sig in ex.map(enc, jobs):
            cache[out_rel] = sig
    for p in sorted(dst.rglob("*"), reverse=True):     # drop files no longer referenced
        if p.is_file() and p.relative_to(dst).as_posix() not in keep:
            p.unlink()
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    cache_f.write_text(json.dumps(cache))
    return dst


def dir_bytes(d: Path) -> int:
    return sum(p.stat().st_size for p in d.rglob("*") if p.is_file())


# ---------------------------------------------------------------- workers
def render_cloud(seg: Path, args, stamp, region):
    t0 = time.time()
    staged = seg if args.no_stage else stage(seg)
    t_stage = time.time() - t0
    rid = f"{RID_PREFIX}-{stamp}-{seg.name}" + ("-4k" if args.resolution == "4k" else "")
    frames = int(seg_seconds(seg) * 30) + 1
    chunk = max(90, min(args.chunk_frames, -(-frames // INSTANCES)))   # keep all 5 instances busy
    if args.resolution == "4k":
        # 4K chunks of ~2500 frames ran out of the 8 GiB per instance (Cloud Run's /tmp lives in RAM; seen
        # 2026-12-09 15:48 UTC). Keep 4K chunks short so each instance's frame scratch stays small.
        chunk = min(chunk, FOURK_CHUNK)
    cmd = [*HF_CMD, "cloudrun", "render", str(staged), "--project", PROJECT, "--region", region,
           "--render-id", rid, "--width", "1920", "--height", "1080", "--fps", "30", "--quality", args.quality,
           "--target-chunk-frames", str(chunk), "--max-parallel-chunks", str(INSTANCES), "--wait", "--json"]
    if args.resolution == "4k":   # Chrome deviceScaleFactor 2: same 1920x1080 layout, supersampled to 3840x2160
        cmd += ["--output-resolution", "4k"]
    env = dict(ENV)
    if REGIONS[region]:
        env["HYPERFRAMES_CONFIG_DIR"] = str(REGIONS[region])
    say(f"  [{region}] {seg.name}: staged {dir_bytes(staged) / 1e6:.0f} MB in {t_stage:.0f}s, uploading + rendering ...")
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    log = seg / "output" / "cloud_render.log"
    log.parent.mkdir(exist_ok=True)
    log.write_text(p.stdout + "\n--- stderr ---\n" + p.stderr, encoding="utf-8")
    really_failed = re.search(r'"status":\s*"(failed|cancelled|aborted)"|"fatalErrorEncountered":\s*true', p.stdout)
    if really_failed:
        return seg.name, None, f"render failed in {region} (see {log})"
    uris = re.findall(r"gs://[^\s\"']+\.mp4", p.stdout) if p.returncode == 0 else []
    uri = uris[-1] if uris else f"gs://{bucket_of(region)}/renders/{rid}/output.mp4"
    if not uris:
        # The CLI's --wait poll dies when the laptop's DNS/network drops, but the cloud keeps rendering
        # (seen 2026-12-09 ~20:00 and ~20:37 IST). Wait for the finished file in the bucket instead.
        say(f"  [{region}] {seg.name}: lost track of the cloud job (network?), waiting for {uri} ...")
        deadline = time.time() + max(1800, seg_seconds(seg) * CLOUD_X * (4 if args.resolution == "4k" else 1) * 3)
        while not gcs_exists(uri):
            if time.time() > deadline:
                return seg.name, None, f"no output after waiting; check {uri} (see {log})"
            time.sleep(30)
    out = out_path(seg, args)
    for attempt in range(6):   # downloads retry through short network drops
        d = subprocess.run([gcloud(), "storage", "cp", uri, str(out)], capture_output=True, text=True)
        if d.returncode == 0:
            return seg.name, out, f"ok in {time.time() - t0:.0f}s ({region})"
        time.sleep(20 * (attempt + 1))
    return seg.name, None, "download failed: " + d.stderr[-300:]


def bucket_of(region) -> str:
    cfg = REGIONS[region] or (Path.home() / ".hyperframes")
    return json.loads((Path(cfg) / "cloudrun-state.json").read_text())["bucketName"]


def gcs_exists(uri) -> bool:
    try:
        r = subprocess.run([gcloud(), "storage", "ls", uri], capture_output=True, text=True, timeout=120)
        return r.returncode == 0 and uri in r.stdout
    except subprocess.TimeoutExpired:
        return False


def render_local(seg: Path, args, stamp):
    t0 = time.time()
    out = out_path(seg, args)
    out.parent.mkdir(exist_ok=True)
    q = {"draft": "draft", "standard": "standard", "high": "delivery"}[args.quality]
    say(f"  [laptop] {seg.name}: rendering ...")
    p = subprocess.run([*HF_CMD, "render", str(seg), "-o", str(out), "-q", q, "--quiet"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    (seg / "output" / "local_render.log").write_text(p.stdout + "\n--- stderr ---\n" + p.stderr, encoding="utf-8")
    if p.returncode != 0 or not out.exists():
        return seg.name, None, "local render failed (see output/local_render.log)"
    return seg.name, out, f"ok in {time.time() - t0:.0f}s (laptop)"


# ---------------------------------------------------------------- planning
def make_plan(segs, workers, upload_mbps, res_factor=1.0):
    """Longest segment first, each to the worker that would finish it soonest (simple time model)."""
    regions = [w for w in workers if w != "laptop"]
    up_each = upload_mbps * 1e6 / max(1, len(regions))   # regions share the home upload
    finish = {w: 0.0 for w in workers}
    plan = {w: [] for w in workers}
    for s in sorted(segs, key=seg_seconds, reverse=True):
        secs = seg_seconds(s)
        cost = {w: secs * LOCAL_X * res_factor if w == "laptop" else
                secs * CLOUD_X * res_factor + SEG_OVERHEAD + referenced_bytes(s) * STAGED_RATIO / up_each
                for w in workers}
        w = min(workers, key=lambda k: finish[k] + cost[k])
        finish[w] += cost[w]
        plan[w].append(s)
    return plan, finish


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--segments", nargs="*", help="segment folder names (default: all segments/seg-*)")
    ap.add_argument("-o", "--out", help="joined episode output path")
    ap.add_argument("--no-join", action="store_true")
    ap.add_argument("--quality", default="high", choices=["draft", "standard", "high"])
    ap.add_argument("--chunk-frames", type=int, default=3000, help="max frames per chunk (3000 = 100 s at 30 fps)")
    ap.add_argument("--resolution", default="1080p", choices=["1080p", "4k"], help="4k = supersampled 3840x2160 (segments saved as <seg>-4k.mp4; cloud only)")
    ap.add_argument("--regions", nargs="*", default=list(REGIONS), help="subset of: " + " ".join(REGIONS))
    ap.add_argument("--no-local", action="store_true", help="don't render anything on this laptop")
    ap.add_argument("--no-stage", action="store_true", help="upload the segment folders as they are")
    ap.add_argument("--upload-mbps", type=float, default=3.5, help="home upload speed in MB/s (for planning; measured 3.9)")
    ap.add_argument("--plan-only", action="store_true")
    ap.add_argument("--root", help="episode folder holding segments/seg-*/ (default: parc-ferme-films)")
    ap.add_argument("--rid-prefix", default=None, help="render-id prefix (default: pff, or the root folder name)")
    args = ap.parse_args()
    global ROOT, RID_PREFIX
    if args.root:
        ROOT = Path(args.root).resolve()
        RID_PREFIX = args.rid_prefix or re.sub(r"[^a-z0-9]+", "-", ROOT.name.lower()).strip("-")[:20]
    elif args.rid_prefix:
        RID_PREFIX = args.rid_prefix

    segs = sorted((ROOT / "segments").glob("seg-*")) if not args.segments else [ROOT / "segments" / s for s in args.segments]
    segs = [s for s in segs if (s / "index.html").exists()]
    local = not args.no_local and args.resolution == "1080p"
    workers = list(args.regions) + (["laptop"] if local else [])
    plan, finish = make_plan(segs, workers, args.upload_mbps, 4.0 if args.resolution == "4k" else 1.0)
    for w in workers:
        print(f"  {w:13s} ~{finish[w] / 60:4.0f} min  {' '.join(s.name for s in plan[w]) or '-'}")
    print(f"estimated total ~{max(finish.values()) / 60:.0f} min (rough; assumes {args.upload_mbps} MB/s home upload)", flush=True)
    if args.plan_only:
        return
    stamp = time.strftime("%Y%m%d-%H%M%S")
    t0 = time.time()

    def run_worker(w):   # one segment at a time per worker, so a region's 5 instances are never oversubscribed
        return [render_local(s, args, stamp) if w == "laptop" else render_cloud(s, args, stamp, w) for s in plan[w]]

    with ThreadPoolExecutor(max_workers=len(workers)) as ex:
        results = [x for rs in ex.map(run_worker, workers) for x in rs]
    order = {s.name: i for i, s in enumerate(segs)}
    results.sort(key=lambda r: order[r[0]])
    for name, out, msg in results:
        print(f"  {name}: {msg}")
    print(f"render part took {(time.time() - t0) / 60:.1f} min")
    bad = [r for r in results if r[1] is None]
    if bad:
        sys.exit("some segments failed; fix and re-run with --segments " + " ".join(r[0] for r in bad))
    if args.no_join or not args.out:
        return
    # 4K: stream-copy join (a laptop re-encode of 17 min of 4K would take longer than the cloud render)
    extra = [] if args.resolution == "4k" else ["--reencode"]
    subprocess.run([sys.executable, str(PFF / "tools/join_segments.py"), *[str(r[1]) for r in results],
                    "-o", args.out, *extra], check=True)
    print("joined ->", args.out)


if __name__ == "__main__":
    main()
