"""Render an episode in parallel on Modal.com (private cloud, 32 GB RAM + optional NVIDIA L4 GPU, $30/mo free credits).

Drop-in Modal counterpart to tools/cloud_render.py and tools/aws_render.py.
Every segment runs simultaneously on its own dedicated 32 GB RAM container:
  * --mode gpu (default for 4k): NVIDIA L4 GPU + 8 vCPU + 32 GB RAM (hardware WebGL for Three.js + NVENC)
  * --mode cpu (default for 1080p): 16 vCPU + 32 GB RAM per segment (7 segments = 112 vCPUs in parallel!)

Features:
  * Reuses your existing slim staging cache (%LOCALAPPDATA%/pff-tools/stage: referenced files only, CRF 21 clips, FLAC audio).
  * Incremental Modal Volume sync: hashes staged files locally so unchanged assets skip upload on re-runs.
  * Pre-baked Modal container image (Node 22 + FFmpeg + HyperFrames 0.9.104 + Chrome) -> ~3-5s cold start after first build.
  * Works for ANY channel/episode via --root (parc-ferme-films, rare-car-generator, economics-channel).
  * Automatically cleans temporary output MP4s from the Modal Volume after download (zero idle storage cost).

Usage (from workspace root or parc-ferme-films/):
    python parc-ferme-films/tools/modal_render.py --segments seg-00-cold-open --resolution 4k --no-join
    python parc-ferme-films/tools/modal_render.py --resolution 4k -o parc-ferme-films/deliverables/PFF-E02-4K.mp4
    python parc-ferme-films/tools/modal_render.py -o parc-ferme-films/deliverables/PFF-E02-1080p.mp4
    python parc-ferme-films/tools/modal_render.py --root economics-channel/videos/02-free-to-play --resolution 4k --no-join
    python parc-ferme-films/tools/modal_render.py --plan-only
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import modal

HF_VERSION = "0.9.104"
PFF = Path(__file__).resolve().parents[1]
LOCAL = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "pff-tools"
STAGE = LOCAL / "stage"
VOL_NAME = "hyperframes-render-vol"
VOL_MOUNT = "/vol"
CLIP_CRF = 21

REF = re.compile(r"assets/[A-Za-z0-9_./\-]+\.[A-Za-z0-9]+")
TEXT_EXT = {".html", ".js", ".css", ".json", ".mjs"}

# ---------------------------------------------------------------- Modal Apps, Image & Volume
# Keep CPU and GPU in separate Apps so CPU-only runs (32 vCPU / 32 GB RAM) work even before adding a card to Modal.
app_cpu = modal.App("hyperframes-render-cpu")
app_gpu = modal.App("hyperframes-render-gpu")
vol = modal.Volume.from_name(VOL_NAME, create_if_missing=True)

render_image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install(
        "curl", "ca-certificates", "gnupg", "ffmpeg",
        "fonts-liberation", "fonts-dejavu-core",
        "libnss3", "libnspr4", "libatk1.0-0", "libatk-bridge2.0-0",
        "libcups2", "libdrm2", "libxkbcommon0", "libxcomposite1",
        "libxdamage1", "libxfixes3", "libxrandr2", "libgbm1",
        "libasound2", "libpango-1.0-0", "libcairo2",
        "libegl1", "libgles2", "libvulkan1", "mesa-vulkan-drivers",
    )
    .run_commands(
        "curl -fsSL https://deb.nodesource.com/setup_22.x | bash -",
        "apt-get install -y nodejs",
        f"npm install -g hyperframes@{HF_VERSION}",
        "hyperframes browser ensure",
    )
)


def _run_render_inside_container(
    remote_seg_dir: str,
    remote_out_path: str,
    resolution: str,
    quality: str,
    use_gpu: bool,
) -> dict:
    """Shared render runner inside a Modal container (CPU or GPU)."""
    import shutil as _shutil
    import subprocess as _sp
    import time as _time
    from pathlib import Path as _Path

    t0 = _time.time()
    vol.reload()

    src = _Path(VOL_MOUNT) / remote_seg_dir.lstrip("/")
    if not (src / "index.html").exists():
        raise FileNotFoundError(f"Segment not found in volume: {src}")

    # Copy staged segment to fast local container SSD (/tmp/work) so Chrome/FFmpeg hit local NVMe
    work = _Path("/tmp/work_seg")
    if work.exists():
        _shutil.rmtree(work)
    _shutil.copytree(src, work)

    local_out = _Path("/tmp/out.mp4")
    if local_out.exists():
        local_out.unlink()

    workers = "4" if resolution == "4k" else "8"
    base_cmd = [
        "hyperframes", "render", str(work),
        "-o", str(local_out),
        "-q", quality,
        "--workers", workers,
        "--no-low-memory-mode",
        "--frames-cache-dir", "off",
    ]
    if resolution == "4k":
        base_cmd += ["--resolution", "4k"]

    attempts = []
    if use_gpu:
        attempts.append(("gpu+nvenc", base_cmd + ["--browser-gpu", "--gpu"]))
        attempts.append(("gpu-browser", base_cmd + ["--browser-gpu"]))
    attempts.append(("cpu", base_cmd + ["--no-browser-gpu"]))

    last_lines: list[str] = []
    used_mode = "cpu"
    for label, cmd in attempts:
        print(f"[{src.name}] trying mode={label}: {' '.join(cmd)}", flush=True)
        last_lines = []
        p = _sp.Popen(
            cmd, stdout=_sp.PIPE, stderr=_sp.STDOUT, text=True,
            encoding="utf-8", errors="replace", bufsize=1,
        )
        assert p.stdout is not None
        for line in p.stdout:
            line = line.rstrip()
            if line:
                print(f"[{src.name}] {line}", flush=True)
                last_lines.append(line)
                if len(last_lines) > 200:
                    last_lines = last_lines[-100:]
        rc = p.wait()
        if rc == 0 and local_out.exists() and local_out.stat().st_size > 1024:
            used_mode = label
            break
        print(f"[{src.name}] mode={label} exited {rc}", flush=True)
    else:
        raise RuntimeError(f"All render attempts failed for {src.name}:\n" + "\n".join(last_lines[-40:]))

    probe = _sp.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,r_frame_rate,nb_frames,duration",
         "-of", "default=noprint_wrappers=1", str(local_out)],
        capture_output=True, text=True,
    )

    dst_out = _Path(VOL_MOUNT) / remote_out_path.lstrip("/")
    dst_out.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copy2(local_out, dst_out)
    vol.commit()

    elapsed = _time.time() - t0
    summary_lines = [ln.strip() for ln in last_lines if "capture" in ln.lower() or "rendered" in ln.lower()][-3:]
    return {
        "segment": src.name,
        "remote_out": remote_out_path,
        "bytes": local_out.stat().st_size,
        "elapsed_s": round(elapsed, 1),
        "mode": used_mode,
        "probe": probe.stdout.strip().replace("\n", " "),
        "summary": " | ".join(summary_lines),
    }


@app_gpu.function(
    image=render_image,
    gpu="L4",
    cpu=8.0,
    memory=32768,
    timeout=3600,
    volumes={VOL_MOUNT: vol},
)
def render_segment_l4(remote_seg_dir: str, remote_out_path: str, resolution: str, quality: str) -> dict:
    return _run_render_inside_container(remote_seg_dir, remote_out_path, resolution, quality, use_gpu=True)


@app_gpu.function(
    image=render_image,
    gpu="T4",
    cpu=8.0,
    memory=32768,
    timeout=3600,
    volumes={VOL_MOUNT: vol},
)
def render_segment_t4(remote_seg_dir: str, remote_out_path: str, resolution: str, quality: str) -> dict:
    return _run_render_inside_container(remote_seg_dir, remote_out_path, resolution, quality, use_gpu=True)


@app_cpu.function(
    image=render_image,
    cpu=16.0,
    memory=32768,
    timeout=3600,
    volumes={VOL_MOUNT: vol},
)
def render_segment_cpu(remote_seg_dir: str, remote_out_path: str, resolution: str, quality: str) -> dict:
    return _run_render_inside_container(remote_seg_dir, remote_out_path, resolution, quality, use_gpu=False)


# ---------------------------------------------------------------- Local staging & sync helpers
def seg_seconds(seg: Path) -> float:
    m = re.search(r'data-duration="([\d.]+)"', (seg / "index.html").read_text(encoding="utf-8", errors="replace"))
    return float(m.group(1)) if m else 60.0


def needed_files(seg: Path):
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


def stage_root_for(root: Path) -> Path:
    return STAGE if root == PFF else STAGE / f"_{root.parent.name}_{root.name}"


def stage(seg: Path, root: Path) -> Path:
    STAGE_ = stage_root_for(root)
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


def file_sha1(p: Path) -> str:
    h = hashlib.sha1()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sync_staged_to_volume(staged_segs: list[tuple[Path, Path]], project_key: str) -> tuple[int, int]:
    """Upload only new/changed files to Modal Volume; returns (uploaded_files, uploaded_bytes)."""
    manifest_path = LOCAL / "modal-sync" / f"{project_key}.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    prev = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    new_manifest = dict(prev)

    to_upload: list[tuple[Path, str, str]] = []
    for seg, staged in staged_segs:
        for p in sorted(staged.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(staged).as_posix()
            remote = f"/projects/{project_key}/{seg.name}/{rel}"
            sig = f"{p.stat().st_size}:{file_sha1(p)}"
            if prev.get(remote) != sig:
                to_upload.append((p, remote, sig))

    if not to_upload:
        return 0, 0

    total_bytes = sum(p.stat().st_size for p, _, _ in to_upload)
    print(f"Uploading {len(to_upload)} changed file(s) ({total_bytes / 1e6:.1f} MB) to Modal Volume '{VOL_NAME}' ...", flush=True)
    with vol.batch_upload(force=True) as batch:
        for p, remote, sig in to_upload:
            batch.put_file(str(p), remote)
            new_manifest[remote] = sig

    manifest_path.write_text(json.dumps(new_manifest), encoding="utf-8")
    return len(to_upload), total_bytes


def download_from_volume(remote_path: str, local_path: Path):
    local_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = local_path.with_name(local_path.stem + ".part" + local_path.suffix)
    with tmp.open("wb") as f:
        vol.read_file_into_fileobj(remote_path, f)
    os.replace(tmp, local_path)


def out_path(seg: Path, resolution: str) -> Path:
    return seg / "output" / (f"{seg.name}-4k.mp4" if resolution == "4k" else f"{seg.name}.mp4")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--segments", nargs="*", help="segment folder names (default: all segments/seg-*)")
    ap.add_argument("-o", "--out", help="joined episode output path")
    ap.add_argument("--no-join", action="store_true")
    ap.add_argument("--quality", default="delivery", choices=["draft", "standard", "looks", "delivery", "high"])
    ap.add_argument("--resolution", default="4k", choices=["1080p", "4k"], help="default: 4k")
    ap.add_argument("--mode", default="cpu", choices=["cpu", "gpu"],
                    help="cpu = 16 physical cores (32 vCPU) / 32 GB RAM (works without card); gpu = NVIDIA L4/T4 (needs card on Modal)")
    ap.add_argument("--gpu", default="L4", choices=["L4", "T4"], help="NVIDIA GPU when mode=gpu (default: L4)")
    ap.add_argument("--no-stage", action="store_true", help="upload segment folders as-is")
    ap.add_argument("--keep-remote-out", action="store_true", help="keep output MP4s on Modal Volume after download")
    ap.add_argument("--plan-only", action="store_true")
    ap.add_argument("--root", help="episode folder holding segments/seg-*/ (default: parc-ferme-films)")
    ap.add_argument("--rid-prefix", default=None, help="project key prefix (default: pff, or root folder name)")
    args = ap.parse_args()

    root = Path(args.root).resolve() if args.root else PFF
    project_key = args.rid_prefix or (
        "pff" if root == PFF else re.sub(r"[^a-z0-9]+", "-", f"{root.parent.name}-{root.name}".lower()).strip("-")[:32]
    )
    quality = "delivery" if args.quality == "high" else args.quality
    mode = args.mode

    segs = sorted((root / "segments").glob("seg-*")) if not args.segments else [root / "segments" / s for s in args.segments]
    segs = [s for s in segs if (s / "index.html").exists()]
    if not segs:
        sys.exit(f"No segments found under {root / 'segments'}")

    total_s = sum(seg_seconds(s) for s in segs)
    max_s = max(seg_seconds(s) for s in segs)
    worker_desc = f"NVIDIA {args.gpu} + 16 vCPU / 32 GB RAM" if mode == "gpu" else "32 vCPU (16 cores) / 32 GB RAM"
    print(f"Project:  {root.name} ({len(segs)} segments, {total_s:.1f}s total, longest={max_s:.1f}s)")
    print(f"Modal:    {len(segs)} parallel container(s) x [{worker_desc}] | {args.resolution} | quality={quality}")
    for s in segs:
        raw_mb = sum((s / f).stat().st_size for f in needed_files(s)) / 1e6
        print(f"  {s.name:28s} {seg_seconds(s):6.1f}s   ~{raw_mb:6.1f} MB raw")
    if args.plan_only:
        return

    t0 = time.time()
    staged_segs: list[tuple[Path, Path]] = []
    for s in segs:
        st = s if args.no_stage else stage(s, root)
        staged_segs.append((s, st))
    print(f"Staging ready in {time.time() - t0:.1f}s", flush=True)

    t_up = time.time()
    n_up, b_up = sync_staged_to_volume(staged_segs, project_key)
    if n_up:
        print(f"Synced {n_up} file(s) ({b_up / 1e6:.1f} MB) in {time.time() - t_up:.1f}s", flush=True)
    else:
        print("All staged files already up to date in Modal Volume (0s upload!)", flush=True)

    stamp = time.strftime("%Y%m%d-%H%M%S")
    suffix = "-4k.mp4" if args.resolution == "4k" else ".mp4"
    jobs = [
        (
            f"/projects/{project_key}/{s.name}",
            f"/outputs/{project_key}-{stamp}/{s.name}{suffix}",
            args.resolution,
            quality,
        )
        for s, _ in staged_segs
    ]

    active_app = app_gpu if mode == "gpu" else app_cpu
    fn = (render_segment_l4 if args.gpu == "L4" else render_segment_t4) if mode == "gpu" else render_segment_cpu
    print(f"Launching {len(jobs)} parallel Modal container(s) ...", flush=True)
    t_run = time.time()
    with modal.enable_output():
        with active_app.run():
            results = list(fn.starmap(jobs))
    print(f"All {len(results)} Modal render(s) finished in {(time.time() - t_run) / 60:.1f} min!", flush=True)

    saved_paths: list[Path] = []
    seg_by_name = {s.name: s for s in segs}
    for res in results:
        seg = seg_by_name[res["segment"]]
        dst = out_path(seg, args.resolution)
        print(
            f"  {res['segment']}: {res['elapsed_s']}s ({res['mode']}) -> downloading {res['bytes'] / 1e6:.1f} MB ...",
            flush=True,
        )
        download_from_volume(res["remote_out"], dst)
        saved_paths.append(dst)
        if res.get("summary"):
            print(f"    {res['summary']}", flush=True)
        if not args.keep_remote_out:
            try:
                vol.remove_file(res["remote_out"])
            except Exception:
                pass

    print(f"Total wall-clock time: {(time.time() - t0) / 60:.1f} min", flush=True)

    if args.out and not args.no_join:
        order = {s.name: i for i, s in enumerate(segs)}
        saved_paths.sort(key=lambda p: order[p.parent.parent.name])
        extra = [] if args.resolution == "4k" else ["--reencode"]
        subprocess.run(
            [sys.executable, str(PFF / "tools/join_segments.py"), *[str(p) for p in saved_paths], "-o", args.out, *extra],
            check=True,
        )
        print("joined ->", args.out)


if __name__ == "__main__":
    main()
