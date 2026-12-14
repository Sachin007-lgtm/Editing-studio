"""Join rendered segment MP4 files into one seamless final video.

Automatically normalizes mismatched video time_base values (e.g. mixing AWS Lambda 1/90000
and laptop 1/15360 renders) so ffmpeg concat never stretches timestamps.

Usage:
  python tools/join_segments.py seg-00/output/seg-00.mp4 seg-01/output/seg-01.mp4 -o output/final.mp4 [--reencode]
"""
import argparse
import os
import shutil
import subprocess
import tempfile


def _video_timescale(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=time_base",
         "-of", "csv=p=0", path],
        text=True,
    ).strip()
    return int(out.split("/")[1]) if "/" in out else 15360


def join_segments(inputs, out_path, reencode=False):
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    tmp_dir = tempfile.mkdtemp(prefix="pff_join_")
    try:
        scales = [_video_timescale(p) for p in inputs]
        target_scale = scales[0]
        norm_inputs = []
        for i, (p, sc) in enumerate(zip(inputs, scales)):
            if sc != target_scale:
                np = os.path.join(tmp_dir, f"norm_{i:02d}.mp4")
                subprocess.run(
                    ["ffmpeg", "-v", "error", "-y", "-i", p, "-c", "copy",
                     "-video_track_timescale", str(target_scale), np],
                    check=True,
                )
                norm_inputs.append(np)
            else:
                norm_inputs.append(os.path.abspath(p))

        list_path = os.path.join(tmp_dir, "list.txt")
        with open(list_path, "w", encoding="utf-8") as tf:
            for p in norm_inputs:
                ap = os.path.abspath(p).replace("'", "'\\''")
                tf.write(f"file '{ap}'\n")

        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", list_path]
        if reencode:
            cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out_path]
        else:
            cmd += ["-c", "copy", "-movflags", "+faststart", out_path]
        subprocess.run(cmd, check=True)
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    info = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "default=noprint_wrappers=1", out_path],
        text=True,
    )
    print(f"Joined {len(inputs)} segments -> {out_path}\n{info}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Concatenate rendered HyperFrames segment MP4s")
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--reencode", action="store_true")
    args = ap.parse_args()
    join_segments(args.inputs, args.out, args.reencode)
