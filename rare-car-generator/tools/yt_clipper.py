"""Automated YouTube archival clip downloader & trimmer (replaces manual yotuwebp).

Usage:
  python tools/yt_clipper.py search "<query>" [--max 8]
  python tools/yt_clipper.py clip <url_or_id> --start 00:10:30 --end 00:10:36 --out assets/clips/c01.mp4 [--crop]
  python tools/yt_clipper.py trim-local <src_mp4> --start 12.5 --duration 4.0 --out assets/clips/c01.mp4 [--crop]
  python tools/yt_clipper.py batch <clips_manifest.json>
"""
import argparse
import json
import os
import subprocess
import sys


def ensure_dir(path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)


def search_yt(query, max_results=8):
    out = subprocess.check_output(
        [sys.executable, "-m", "yt_dlp", "--no-warnings", "--js-runtimes", "node",
         "--flat-playlist", "--dump-single-json", f"ytsearch{max_results}:{query}"],
        text=True, encoding="utf-8", errors="replace",
    )
    data = json.loads(out)
    results = []
    for e in data.get("entries", []):
        results.append({
            "id": e.get("id"),
            "title": e.get("title"),
            "duration": e.get("duration"),
            "url": f"https://www.youtube.com/watch?v={e.get('id')}",
        })
    return results


def normalize_clip(src, out_path, start=None, duration=None, fps=30, width=1920, height=1080, fill_crop=True):
    """Trim and normalize any clip to 1920x1080 30fps muted MP4 for HyperFrames."""
    ensure_dir(out_path)
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if start is not None:
        cmd += ["-ss", str(start)]
    cmd += ["-i", src]
    if duration is not None:
        cmd += ["-t", str(duration)]
    # 4:3 VHS/broadcast archival footage looks best slightly zoomed/cropped or pillar-clean;
    # fill_crop=True fills 16:9 cleanly without harsh black sidebars inside the 16mm film matte.
    if fill_crop:
        vf = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1,fps={fps}"
    else:
        vf = f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:black,setsar=1,fps={fps}"
    cmd += [
        "-vf", vf,
        "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        out_path,
    ]
    subprocess.run(cmd, check=True)
    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "stream=width,height,r_frame_rate:format=duration",
         "-of", "json", out_path], text=True,
    ))
    return probe


def download_and_trim_yt(url_or_id, start, end, out_path, fill_crop=True):
    url = url_or_id if url_or_id.startswith("http") else f"https://www.youtube.com/watch?v={url_or_id}"
    tmp = out_path + ".raw.mp4"
    ensure_dir(out_path)
    section = f"*{start}-{end}"
    r = subprocess.run([
        sys.executable, "-m", "yt_dlp", "--no-warnings", "--js-runtimes", "node",
        "--download-sections", section, "--force-keyframes-at-cuts",
        "-f", "bv*[height<=1080][ext=mp4]/bv*[height<=1080]/b[height<=1080]/b",
        "--merge-output-format", "mp4", "-o", tmp, url,
    ], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0 or not os.path.exists(tmp):
        raise RuntimeError(f"yt-dlp failed for {url} {section}: {r.stderr[-400:]}")
    probe = normalize_clip(tmp, out_path, fill_crop=fill_crop)
    os.remove(tmp)
    return probe


def main():
    p = argparse.ArgumentParser(description="Automated YouTube & local clip trimmer for Rare Car Storys")
    sub = p.add_subparsers(dest="cmd", required=True)

    ps = sub.add_parser("search")
    ps.add_argument("query")
    ps.add_argument("--max", type=int, default=8)

    pc = sub.add_parser("clip")
    pc.add_argument("url")
    pc.add_argument("--start", required=True)
    pc.add_argument("--end", required=True)
    pc.add_argument("--out", required=True)
    pc.add_argument("--no-crop", action="store_true")

    pt = sub.add_parser("trim-local")
    pt.add_argument("src")
    pt.add_argument("--start", required=True)
    pt.add_argument("--duration", required=True)
    pt.add_argument("--out", required=True)
    pt.add_argument("--no-crop", action="store_true")

    pb = sub.add_parser("batch")
    pb.add_argument("manifest")

    args = p.parse_args()
    if args.cmd == "search":
        print(json.dumps(search_yt(args.query, args.max), indent=2))
    elif args.cmd == "clip":
        print(json.dumps(download_and_trim_yt(args.url, args.start, args.end, args.out, not args.no_crop), indent=2))
    elif args.cmd == "trim-local":
        print(json.dumps(normalize_clip(args.src, args.out, args.start, args.duration, fill_crop=not args.no_crop), indent=2))
    elif args.cmd == "batch":
        jobs = json.load(open(args.manifest, encoding="utf-8"))
        for j in jobs:
            if j.get("source_local"):
                normalize_clip(j["source_local"], j["out"], j.get("start"), j.get("duration"), fill_crop=j.get("crop", True))
            else:
                download_and_trim_yt(j["url"], j["start"], j["end"], j["out"], fill_crop=j.get("crop", True))
            print("OK:", j["out"])


if __name__ == "__main__":
    main()
