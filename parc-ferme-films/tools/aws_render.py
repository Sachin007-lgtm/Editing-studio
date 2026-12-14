"""Render an episode as fast as possible: laptop + AWS Lambda stack(s) at once, then join.

Drop-in AWS replacement for tools/cloud_render.py (same CLI flags, same slim staging cache, same auto-join).
Uses HyperFrames' native AWS Lambda stack (Step Functions + 10 GB / 6-vCPU Lambdas + 10 GB separate /tmp + S3 CAS).

Stack state lives outside the project in %LOCALAPPDATA%/pff-tools/aws-lambda/.hyperframes/lambda-stack-<name>.json
so one deployed stack serves every channel/episode (--root).

Auto-scaling: queries your AWS account's Lambda concurrency limit per region at startup and uses 90% of it
(e.g. 9 parallel Lambdas = 54 vCPUs on a 10-limit Free Plan account, and automatically scales to 90+ Lambdas =
540+ vCPUs the moment AWS approves a Service Quota increase — no redeploy needed).

Usage (from parc-ferme-films/):
    python tools/aws_render.py -o deliverables/PFF-E02-final.mp4                 # all segments/seg-*/
    python tools/aws_render.py --segments seg-03-reset seg-06-ending --no-join   # just some segments
    python tools/aws_render.py --plan-only                                       # who would render what
    python tools/aws_render.py --no-local                                        # AWS only
    python tools/aws_render.py --resolution 4k -o deliverables/PFF-E02-4K.mp4    # supersampled 3840x2160 (AWS only)
    python tools/aws_render.py --root ../economics-channel/videos/02-free-to-play --plan-only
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
LOCAL = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "pff-tools"
STAGE = LOCAL / "stage"
AWS_DIR = LOCAL / "aws-lambda"
SHIM = LOCAL / "bin"

# Default deployed stack(s): label -> (stack_name, region). Add extra regions here if SCP/org permits.
STACKS = {
    "ap-southeast-2": ("hyperframes-syd", "ap-southeast-2"),
}

# Time model (seconds of wall-clock work per second of video, 1080p):
LOCAL_X = 6.6          # laptop (i5-1240P, 8 GB RAM), whole segment
LAMBDA_3G_1X = 22.0    # one 3008 MB (~1.7 vCPU) Lambda (~22 s per 1 s of 1080p video); scales inversely with RAM/vCPU
SEG_OVERHEAD = 95      # site manifest check + SFN plan + cold start + assemble + download
STAGED_RATIO = 0.6     # staged upload size vs referenced source size (estimate before staging)
CLIP_CRF = 21
FOURK_CHUNK = 180      # 6 s chunks at 4K -> fits comfortably inside 3008 MB RAM & 15 min timeout
ONEEIGHTY_MAX_CHUNK = 900   # 30 s cap per 1080p chunk (safe for 3008 MB RAM)

REF = re.compile(r"assets/[A-Za-z0-9_./\-]+\.[A-Za-z0-9]+")
TEXT_EXT = {".html", ".js", ".css", ".json", ".mjs"}
_print_lock = threading.Lock()


def build_env():
    """Ensure shims, AWS CLI, SAM CLI, and Bun are on PATH even in older shells."""
    extra = [
        str(SHIM),
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Amazon" / "AWSCLIV2"),
        r"C:\Program Files\Amazon\AWSSAMCLI\bin",
        str(Path.home() / ".bun" / "bin"),
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Links"),
    ]
    cur = os.environ.get("PATH", "")
    parts = [p for p in extra if p and Path(p).exists() and p.lower() not in cur.lower()]
    env = dict(os.environ)
    if parts:
        env["PATH"] = os.pathsep.join(parts) + os.pathsep + cur
    return env


ENV = build_env()


def say(*a):
    with _print_lock:
        print(*a, flush=True)


def aws_bin():
    found = shutil.which("aws", path=ENV.get("PATH"))
    if found:
        return found
    for cand in (
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/Amazon/AWSCLIV2/aws.exe",
        Path(r"C:\Program Files\Amazon\AWSCLIV2\aws.exe"),
    ):
        if cand.exists():
            return str(cand)
    return "aws.exe" if sys.platform == "win32" else "aws"


def seg_seconds(seg: Path) -> float:
    m = re.search(r'data-duration="([\d.]+)"', (seg / "index.html").read_text(encoding="utf-8", errors="replace"))
    return float(m.group(1)) if m else 60.0


def out_path(seg: Path, args) -> Path:
    return seg / "output" / (f"{seg.name}-4k.mp4" if args.resolution == "4k" else f"{seg.name}.mp4")


def stack_state(stack_name: str) -> dict:
    p = AWS_DIR / ".hyperframes" / f"lambda-stack-{stack_name}.json"
    if not p.exists():
        raise FileNotFoundError(
            f"Missing Lambda stack state {p}. Run hyperframes lambda deploy --stack-name={stack_name} first."
        )
    return json.loads(p.read_text(encoding="utf-8-sig"))


def lambda_1x_for(stack_name: str) -> float:
    try:
        mem = int(stack_state(stack_name).get("lambdaMemoryMb", 3008))
    except Exception:
        mem = 3008
    return LAMBDA_3G_1X * (3008.0 / max(1024, mem))


def detect_parallel_limit(region: str, override: int | None) -> int:
    if override:
        return max(1, override)
    try:
        r = subprocess.run(
            [aws_bin(), "lambda", "get-account-settings", "--region", region,
             "--query", "AccountLimit.ConcurrentExecutions", "--output", "text"],
            capture_output=True, text=True, timeout=20, env=ENV,
        )
        if r.returncode == 0 and r.stdout.strip().isdigit():
            return max(1, int(int(r.stdout.strip()) * 0.9))
    except Exception:
        pass
    return 9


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
        if src.suffix.lower() in (".html", ".js"):
            data = src.read_bytes()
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
    for p in sorted(dst.rglob("*"), reverse=True):
        if p.is_file() and p.relative_to(dst).as_posix() not in keep:
            p.unlink()
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    cache_f.write_text(json.dumps(cache))
    return dst


def dir_bytes(d: Path) -> int:
    return sum(p.stat().st_size for p in d.rglob("*") if p.is_file())


# ---------------------------------------------------------------- workers
def s3_exists(uri: str, region: str) -> bool:
    try:
        r = subprocess.run([aws_bin(), "s3", "ls", uri, "--region", region],
                           capture_output=True, text=True, timeout=60, env=ENV)
        return r.returncode == 0 and bool(r.stdout.strip())
    except subprocess.TimeoutExpired:
        return False


def extract_cost(stdout: str) -> str:
    m = re.search(r'"totalUsd"\s*:\s*([0-9.]+)', stdout)
    return f" (${float(m.group(1)):.3f})" if m else ""


def render_aws(seg: Path, args, stamp: str, label: str, max_parallel: int):
    stack_name, region = STACKS[label]
    state = stack_state(stack_name)
    bucket = state["bucketName"]
    t0 = time.time()
    staged = seg if args.no_stage else stage(seg)
    t_stage = time.time() - t0
    rid = re.sub(r"[^A-Za-z0-9_-]", "-", f"{RID_PREFIX}-{stamp}-{seg.name}" + ("-4k" if args.resolution == "4k" else ""))[:80]
    frames = int(seg_seconds(seg) * 30) + 1
    chunk = max(90, min(args.chunk_frames, -(-frames // max_parallel)))
    if args.resolution == "4k":
        chunk = min(chunk, FOURK_CHUNK)
    else:
        chunk = min(chunk, ONEEIGHTY_MAX_CHUNK)

    cmd = [
        *HF_CMD, "lambda", "render", str(staged),
        "--stack-name", stack_name,
        "--region", region,
        "--execution-name", rid,
        "--width", "1920", "--height", "1080", "--fps", "30",
        "--quality", args.quality,
        "--target-chunk-frames", str(chunk),
        "--max-parallel-chunks", str(max_parallel),
        "--wait", "--json",
    ]
    if args.resolution == "4k":
        cmd += ["--output-resolution", "4k"]

    say(f"  [{label}] {seg.name}: staged {dir_bytes(staged) / 1e6:.0f} MB in {t_stage:.0f}s "
        f"(chunks<={chunk}f, parallel<={max_parallel}), uploading + rendering ...")
    p = subprocess.run(cmd, cwd=str(AWS_DIR), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=ENV)
    log = seg / "output" / "aws_render.log"
    log.parent.mkdir(exist_ok=True)
    log.write_text(p.stdout + "\n--- stderr ---\n" + p.stderr, encoding="utf-8")

    really_failed = re.search(r'"status":\s*"(FAILED|TIMED_OUT|ABORTED)"|"fatalErrorEncountered":\s*true', p.stdout)
    if really_failed:
        return seg.name, None, f"render failed in {label} (see {log})"

    uris = re.findall(r"s3://[^\s\"']+\.mp4", p.stdout) if p.returncode == 0 else []
    uri = uris[-1] if uris else f"s3://{bucket}/renders/{rid}/output.mp4"
    if not uris:
        say(f"  [{label}] {seg.name}: lost track of AWS job (network?), waiting for {uri} ...")
        cloud_x = lambda_1x_for(stack_name) / max_parallel
        deadline = time.time() + max(1800, seg_seconds(seg) * cloud_x * (4 if args.resolution == "4k" else 1) * 3)
        while not s3_exists(uri, region):
            if time.time() > deadline:
                return seg.name, None, f"no output after waiting; check {uri} (see {log})"
            time.sleep(20)

    out = out_path(seg, args)
    out.parent.mkdir(exist_ok=True)
    for attempt in range(6):
        d = subprocess.run([aws_bin(), "s3", "cp", uri, str(out), "--region", region],
                           capture_output=True, text=True, env=ENV)
        if d.returncode == 0 and out.exists():
            cost = extract_cost(p.stdout)
            return seg.name, out, f"ok in {time.time() - t0:.0f}s ({label}{cost})"
        time.sleep(15 * (attempt + 1))
    return seg.name, None, "download failed: " + d.stderr[-300:]


def render_local(seg: Path, args, stamp: str):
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
def make_plan(segs, workers, limits, upload_mbps, res_factor=1.0):
    """Longest segment first, each to the worker that would finish it soonest."""
    aws_workers = [w for w in workers if w != "laptop"]
    up_each = upload_mbps * 1e6 / max(1, len(aws_workers))
    finish = {w: 0.0 for w in workers}
    plan = {w: [] for w in workers}
    for s in sorted(segs, key=seg_seconds, reverse=True):
        secs = seg_seconds(s)
        cost = {}
        for w in workers:
            if w == "laptop":
                cost[w] = secs * LOCAL_X * res_factor
            else:
                cloud_x = lambda_1x_for(STACKS[w][0]) / limits[w]
                cost[w] = secs * cloud_x * res_factor + SEG_OVERHEAD + referenced_bytes(s) * STAGED_RATIO / up_each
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
    ap.add_argument("--chunk-frames", type=int, default=900, help="max frames per chunk at 1080p (default 900 = 30 s)")
    ap.add_argument("--max-parallel-chunks", type=int, default=None, help="override auto-detected Lambda concurrency")
    ap.add_argument("--resolution", default="1080p", choices=["1080p", "4k"],
                    help="4k = supersampled 3840x2160 (segments saved as <seg>-4k.mp4; AWS only)")
    ap.add_argument("--regions", nargs="*", default=list(STACKS), help="subset of: " + " ".join(STACKS))
    ap.add_argument("--no-local", action="store_true", help="don't render anything on this laptop")
    ap.add_argument("--no-stage", action="store_true", help="upload the segment folders as they are")
    ap.add_argument("--upload-mbps", type=float, default=3.5, help="home upload speed in MB/s (for planning; measured 3.9)")
    ap.add_argument("--plan-only", action="store_true")
    ap.add_argument("--root", help="episode folder holding segments/seg-*/ (default: parc-ferme-films)")
    ap.add_argument("--rid-prefix", default=None, help="execution-name prefix (default: pff, or root folder name)")
    args = ap.parse_args()

    global ROOT, RID_PREFIX
    if args.root:
        ROOT = Path(args.root).resolve()
        RID_PREFIX = args.rid_prefix or re.sub(r"[^a-z0-9]+", "-", ROOT.name.lower()).strip("-")[:20]
    elif args.rid_prefix:
        RID_PREFIX = args.rid_prefix

    segs = sorted((ROOT / "segments").glob("seg-*")) if not args.segments else [ROOT / "segments" / s for s in args.segments]
    segs = [s for s in segs if (s / "index.html").exists()]
    if not segs:
        sys.exit(f"no segments found under {ROOT / 'segments'}")

    limits = {r: detect_parallel_limit(STACKS[r][1], args.max_parallel_chunks) for r in args.regions}
    local = not args.no_local and args.resolution == "1080p"
    workers = list(args.regions) + (["laptop"] if local else [])
    plan, finish = make_plan(segs, workers, limits, args.upload_mbps, 4.0 if args.resolution == "4k" else 1.0)
    for w in workers:
        tag = f"{w} ({limits[w]}x)" if w != "laptop" else "laptop"
        print(f"  {tag:21s} ~{finish[w] / 60:4.0f} min  {' '.join(s.name for s in plan[w]) or '-'}")
    print(f"estimated total ~{max(finish.values()) / 60:.0f} min (rough; assumes {args.upload_mbps} MB/s home upload)", flush=True)
    if args.plan_only:
        return

    stamp = time.strftime("%Y%m%d-%H%M%S")
    t0 = time.time()

    def run_worker(w):
        out = []
        for s in plan[w]:
            try:
                out.append(render_local(s, args, stamp) if w == "laptop" else render_aws(s, args, stamp, w, limits[w]))
            except Exception as e:
                import traceback
                say(f"  [{w}] {s.name}: EXCEPTION: {e}\n{traceback.format_exc()}")
                out.append((s.name, None, f"exception in {w}: {e}"))
        return out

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
    extra = [] if args.resolution == "4k" else ["--reencode"]
    subprocess.run([sys.executable, str(PFF / "tools/join_segments.py"), *[str(r[1]) for r in results],
                    "-o", args.out, *extra], check=True)
    print("joined ->", args.out)


if __name__ == "__main__":
    main()
