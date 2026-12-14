"""Join rendered Rare Car Storys segment MP4 files into one seamless final video.

Usage:
  python tools/join_segments.py seg-00-intro/output/seg-00-intro.mp4 seg-01-act1/output/seg-01-act1.mp4 -o output/final.mp4
"""
import argparse
import os
import subprocess
import tempfile


def join_segments(inputs, out_path, reencode=False):
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as tf:
        for p in inputs:
            ap = os.path.abspath(p).replace("'", "'\\''")
            tf.write(f"file '{ap}'\n")
        list_path = tf.name
    try:
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", list_path]
        if reencode:
            cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out_path]
        else:
            cmd += ["-c", "copy", "-movflags", "+faststart", out_path]
        subprocess.run(cmd, check=True)
    finally:
        if os.path.exists(list_path):
            os.remove(list_path)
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
