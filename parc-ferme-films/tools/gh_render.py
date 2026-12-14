"""Render any HyperFrames episode for $0 using GitHub Actions (up to 20 parallel 4-vCPU / 16 GB runners).

Cross-platform (macOS / Linux / Windows) parallel render farm counterpart to:
  - tools/cloud_render.py (Google Cloud Run 3-region farm)
  - tools/aws_render.py   (AWS Lambda auto-scaling farm)
  - tools/modal_render.py (Modal.com 32 GB CPU / NVIDIA L4 GPU farm)

How it works:
  1. Stages ONLY referenced files from each segment into <local-cache>/pff-tools/gh-render-repo/staged/<seg>
     (clips re-encoded at CRF 21, WAV -> lossless FLAC ~70% smaller, skips snapshots/caches/output).
  2. Force-pushes a single clean commit (no Git history bloat) to a dedicated PUBLIC render-only GitHub repo
     (default: env RENDER_GH_REPO or Sachin007-lgtm/hyperframes-render-farm — zero secrets).
  3. Triggers .github/workflows/render-segments.yml with a parallel matrix (all segments render simultaneously
     on separate 4-vCPU / 16 GB RAM Ubuntu runners — supports both 1080p and true 4K).
  4. Watches progress live, downloads finished MP4s into <episode>/segments/<seg>/output/<seg>(-4k).mp4,
     and optionally stitches them with tools/join_segments.py.
  5. With --cleanup, wipes staged/ from the public repo immediately after download.

Usage (from workspace root or parc-ferme-films/):
    python parc-ferme-films/tools/gh_render.py parc-ferme-films/episodes/e02-rules --plan-only
    python parc-ferme-films/tools/gh_render.py parc-ferme-films/episodes/e02-rules --segments seg-00-cold-open --no-join
    python parc-ferme-films/tools/gh_render.py parc-ferme-films/episodes/e02-rules -o parc-ferme-films/deliverables/E02-1080p.mp4
    python parc-ferme-films/tools/gh_render.py parc-ferme-films/episodes/e02-rules --resolution 4k --cleanup -o parc-ferme-films/deliverables/E02-4K.mp4
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PFF = Path(__file__).resolve().parents[1]
LOCAL = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "pff-tools"
REPO_DIR = LOCAL / "gh-render-repo"
DEFAULT_REPO = os.environ.get("RENDER_GH_REPO", "Sachin007-lgtm/hyperframes-render-farm")
HF_VERSION = "0.9.104"
CLIP_CRF = 21

REF = re.compile(r"assets/[A-Za-z0-9_./\-]+\.[A-Za-z0-9]+")
TEXT_EXT = {".html", ".js", ".css", ".json", ".mjs"}

WORKFLOW_YML = f"""name: Render HyperFrames Segments

on:
  workflow_dispatch:
    inputs:
      segments:
        description: 'JSON array of segment folder names'
        required: true
        default: '["seg-00-cold-open"]'
      resolution:
        description: 'Output resolution: 1080p or 4k'
        required: true
        default: '1080p'
      quality:
        description: 'Render quality: delivery, looks, standard, or draft'
        required: true
        default: 'delivery'
      run_tag:
        description: 'Unique run identifier'
        required: false
        default: 'manual'

permissions:
  contents: read

jobs:
  render:
    name: ${{{{ matrix.segment }}}} (${{{{ inputs.resolution }}}})
    runs-on: ubuntu-latest
    timeout-minutes: 90
    strategy:
      fail-fast: false
      max-parallel: 20
      matrix:
        segment: ${{{{ fromJson(inputs.segments) }}}}
    steps:
      - name: Checkout segment only
        uses: actions/checkout@v4
        with:
          sparse-checkout: |
            staged/${{{{ matrix.segment }}}}
          sparse-checkout-cone-mode: false

      - name: Setup Node 22
        uses: actions/setup-node@v4
        with:
          node-version: '22'

      - name: Cache HyperFrames browser & npm
        uses: actions/cache@v4
        with:
          path: |
            ~/.cache/hyperframes
            ~/.npm
          key: hyperframes-{HF_VERSION}-linux-${{{{ runner.arch }}}}

      - name: Ensure FFmpeg
        run: |
          if ! command -v ffmpeg >/dev/null 2>&1; then
            sudo apt-get update && sudo apt-get install -y ffmpeg
          fi
          ffmpeg -version | head -n 1

      - name: Ensure HyperFrames Browser
        run: npx --yes hyperframes@{HF_VERSION} browser ensure

      - name: Render ${{{{ matrix.segment }}}}
        run: |
          mkdir -p out
          SEG="${{{{ matrix.segment }}}}"
          RES="${{{{ inputs.resolution }}}}"
          QUAL="${{{{ inputs.quality }}}}"
          if [ "$RES" = "4k" ]; then
            OUT="$PWD/out/${{SEG}}-4k.mp4"
            RES_FLAG="--resolution 4k"
          else
            OUT="$PWD/out/${{SEG}}.mp4"
            RES_FLAG=""
          fi
          echo "=== Rendering $SEG ($RES, quality=$QUAL) tag=${{{{ inputs.run_tag }}}} ==="
          npx --yes hyperframes@{HF_VERSION} render "staged/$SEG" \\
            -o "$OUT" \\
            -q "$QUAL" \\
            $RES_FLAG \\
            --no-low-memory-mode \\
            --frames-cache-dir off
          ls -lh "$OUT"
          ffprobe -v error -select_streams v:0 \\
            -show_entries stream=width,height,r_frame_rate,nb_frames,duration \\
            -of default=noprint_wrappers=1 "$OUT"

      - name: Upload rendered MP4
        uses: actions/upload-artifact@v4
        with:
          name: seg-${{{{ matrix.segment }}}}
          path: out/*.mp4
          retention-days: 3
"""

README_MD = """# HyperFrames Parallel Render Farm (GitHub Actions)

Dedicated render-only repository for parallel HyperFrames segment rendering.
Contains only workflow definitions and temporary staged segments (zero secrets or credentials).
"""


def build_env():
    extra = [
        "/opt/homebrew/bin",
        "/usr/local/bin",
        r"C:\Program Files\GitHub CLI",
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Links"),
    ]
    cur = os.environ.get("PATH", "")
    parts = [p for p in extra if p and Path(p).exists() and p.lower() not in cur.lower()]
    env = dict(os.environ)
    if parts:
        env["PATH"] = os.pathsep.join(parts) + os.pathsep + cur
    return env


ENV = build_env()
os.environ["PATH"] = ENV["PATH"]


def run(cmd, cwd=None, check=True, capture=False):
    resolved = shutil.which(cmd[0], path=ENV["PATH"]) or cmd[0]
    return subprocess.run(
        [resolved, *cmd[1:]], cwd=str(cwd) if cwd else None, check=check, env=ENV,
        capture_output=capture, text=True, encoding="utf-8", errors="replace",
    )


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


def stage_segment(seg: Path, dst_root: Path) -> int:
    dst = dst_root / seg.name
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)
    files = needed_files(seg)
    wavs = [f for f in files if f.lower().endswith(".wav")]
    jobs = []
    for rel in files:
        src = seg / rel
        if rel in wavs:
            out_rel = rel[:-4] + ".flac"
            out = dst / out_rel
            out.parent.mkdir(parents=True, exist_ok=True)
            jobs.append((src, out, ["-c:a", "flac", "-compression_level", "8"]))
            continue
        if rel.startswith("assets/clips/") and rel.lower().endswith(".mp4"):
            out = dst / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            jobs.append((src, out, [
                "-an", "-c:v", "libx264", "-preset", "medium", "-crf", str(CLIP_CRF),
                "-pix_fmt", "yuv420p", "-r", "30", "-g", "30", "-keyint_min", "30", "-movflags", "+faststart",
            ]))
            continue
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix.lower() in (".html", ".js"):
            data = src.read_bytes()
            for w in wavs:
                data = data.replace(w.encode(), (w[:-4] + ".flac").encode())
            out.write_bytes(data)
        else:
            shutil.copy2(src, out)

    def enc(item):
        src, out, enc_args = item
        run(["ffmpeg", "-v", "error", "-y", "-i", str(src), *enc_args, str(out)])

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(enc, jobs))
    return sum(p.stat().st_size for p in dst.rglob("*") if p.is_file())


def ensure_repo(repo: str):
    r = run(["gh", "repo", "view", repo], check=False, capture=True)
    if r.returncode != 0:
        print(f"Creating public GitHub render repo {repo} ...", flush=True)
        run(["gh", "repo", "create", repo, "--public",
             "--description", "Public GitHub Actions parallel render farm for HyperFrames videos"])


def write_repo_scaffold():
    wf = REPO_DIR / ".github" / "workflows" / "render-segments.yml"
    wf.parent.mkdir(parents=True, exist_ok=True)
    wf.write_text(WORKFLOW_YML, encoding="utf-8", newline="\n")
    (REPO_DIR / "README.md").write_text(README_MD, encoding="utf-8", newline="\n")
    (REPO_DIR / ".gitignore").write_text(".DS_Store\nThumbs.db\n", encoding="utf-8", newline="\n")


def force_push_clean(repo: str, message: str):
    if (REPO_DIR / ".git").exists():
        shutil.rmtree(REPO_DIR / ".git")
    run(["git", "init", "-b", "main"], cwd=REPO_DIR)
    run(["git", "add", "-A"], cwd=REPO_DIR)
    run(["git", "commit", "-m", message], cwd=REPO_DIR)
    run(["gh", "auth", "setup-git"], check=False)
    run(["git", "remote", "add", "origin", f"https://github.com/{repo}.git"], cwd=REPO_DIR)
    run(["git", "push", "--force", "-u", "origin", "main"], cwd=REPO_DIR)


def find_dispatched_run(repo: str, after_ts: float, timeout_s: int = 90) -> str:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        r = run(
            ["gh", "run", "list", "-R", repo, "--workflow", "render-segments.yml",
             "--event", "workflow_dispatch", "--limit", "5",
             "--json", "databaseId,createdAt,status"],
            capture=True,
        )
        rows = json.loads(r.stdout or "[]")
        for row in rows:
            ts = time.mktime(time.strptime(row["createdAt"], "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
            if ts >= after_ts - 15:
                return str(row["databaseId"])
        time.sleep(3)
    sys.exit("Timed out waiting for GitHub Actions workflow run to appear.")


def main():
    ap = argparse.ArgumentParser(description="Parallel HyperFrames rendering via GitHub Actions")
    ap.add_argument("episode", nargs="?", default=str(PFF),
                    help="Episode folder containing segments/seg-* (default: parc-ferme-films)")
    ap.add_argument("--segments", nargs="*", help="Specific segment folder names (default: all segments/seg-*)")
    ap.add_argument("--resolution", default="1080p", choices=["1080p", "4k"])
    ap.add_argument("--quality", default="delivery", choices=["draft", "standard", "looks", "delivery"])
    ap.add_argument("-o", "--out", help="Joined final episode MP4 path (runs tools/join_segments.py)")
    ap.add_argument("--no-join", action="store_true", help="Download segment MP4s only; skip join")
    ap.add_argument("--repo", default=DEFAULT_REPO, help=f"Public GitHub render repo (default: {DEFAULT_REPO})")
    ap.add_argument("--cleanup", action="store_true", help="Wipe staged/ from the public repo right after download")
    ap.add_argument("--plan-only", action="store_true", help="Show segments and estimated staged sizes without pushing")
    args = ap.parse_args()

    ep = Path(args.episode).resolve()
    seg_names = args.segments or [p.name for p in sorted((ep / "segments").glob("seg-*")) if (p / "index.html").exists()]
    segs = [ep / "segments" / n for n in seg_names if (ep / "segments" / n / "index.html").exists()]
    if not segs:
        sys.exit(f"No segments found under {ep / 'segments'}")

    total_s = sum(seg_seconds(s) for s in segs)
    max_s = max(seg_seconds(s) for s in segs)
    print(f"Episode:    {ep.name} ({len(segs)} segments, {total_s:.1f}s total, longest={max_s:.1f}s)")
    print(f"Target:     GitHub Actions ({args.repo}) | {args.resolution} | quality={args.quality} | {len(segs)} parallel 16 GB runners")
    for s in segs:
        raw_mb = sum((s / f).stat().st_size for f in needed_files(s)) / 1e6
        print(f"  {s.name:28s} {seg_seconds(s):6.1f}s   ~{raw_mb:5.1f} MB raw (~{raw_mb * 0.55:4.1f} MB staged)")
    if args.plan_only:
        return

    auth = run(["gh", "auth", "status"], check=False, capture=True)
    if auth.returncode != 0:
        sys.exit("GitHub CLI not logged in. Run: gh auth login")
    ensure_repo(args.repo)

    t0 = time.time()
    REPO_DIR.mkdir(parents=True, exist_ok=True)
    staged_root = REPO_DIR / "staged"
    if staged_root.exists():
        shutil.rmtree(staged_root)
    staged_root.mkdir(parents=True, exist_ok=True)
    write_repo_scaffold()

    total_bytes = 0
    for s in segs:
        b = stage_segment(s, staged_root)
        total_bytes += b
        print(f"  staged {s.name}: {b / 1e6:.2f} MB", flush=True)
    print(f"Staged {len(segs)} segment(s) = {total_bytes / 1e6:.1f} MB in {time.time() - t0:.1f}s", flush=True)

    stamp = time.strftime("%Y%m%d-%H%M%S")
    run_tag = f"{ep.name}-{args.resolution}-{stamp}"
    print(f"Pushing to https://github.com/{args.repo} ...", flush=True)
    force_push_clean(args.repo, f"stage {run_tag}")

    before = time.time()
    seg_json = json.dumps([s.name for s in segs])
    print(f"Dispatching {len(segs)} parallel runner(s) ({args.resolution}) ...", flush=True)
    run([
        "gh", "workflow", "run", "render-segments.yml",
        "-R", args.repo,
        "-f", f"segments={seg_json}",
        "-f", f"resolution={args.resolution}",
        "-f", f"quality={args.quality}",
        "-f", f"run_tag={run_tag}",
    ])

    run_id = find_dispatched_run(args.repo, before)
    print(f"Workflow run #{run_id}: https://github.com/{args.repo}/actions/runs/{run_id}", flush=True)
    watch = run(["gh", "run", "watch", run_id, "-R", args.repo, "--exit-status"], check=False)
    if watch.returncode != 0:
        sys.exit(f"Render failed on GitHub Actions. Inspect logs: gh run view {run_id} -R {args.repo} --log-failed")

    dl_tmp = LOCAL / "gh-downloads" / run_id
    if dl_tmp.exists():
        shutil.rmtree(dl_tmp)
    dl_tmp.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {len(segs)} rendered MP4(s) ...", flush=True)
    run(["gh", "run", "download", run_id, "-R", args.repo, "-D", str(dl_tmp)])

    suffix = "-4k.mp4" if args.resolution == "4k" else ".mp4"
    outputs = []
    for s in segs:
        src = dl_tmp / f"seg-{s.name}" / f"{s.name}{suffix}"
        if not src.exists():
            sys.exit(f"Expected artifact missing: {src}")
        dst = s / "output" / f"{s.name}{suffix}"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        outputs.append(str(dst))
        print(f"  saved -> {dst} ({dst.stat().st_size / 1e6:.1f} MB)", flush=True)
    shutil.rmtree(dl_tmp, ignore_errors=True)
    print(f"Total wall-clock time (stage + push + cloud render + download): {(time.time() - t0) / 60:.1f} min", flush=True)

    if args.cleanup:
        print("Cleaning staged/ files from public repo ...", flush=True)
        if staged_root.exists():
            shutil.rmtree(staged_root)
        force_push_clean(args.repo, f"cleanup after {run_tag}")

    if args.out and not args.no_join:
        extra = [] if args.resolution == "4k" else ["--reencode"]
        subprocess.run([sys.executable, str(PFF / "tools/join_segments.py"), *outputs, "-o", args.out, *extra], check=True)
        print(f"FINAL EPISODE READY -> {args.out}", flush=True)


if __name__ == "__main__":
    main()
