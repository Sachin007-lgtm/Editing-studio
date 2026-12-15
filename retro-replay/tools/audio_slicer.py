"""Slice a long voiceover MP3 cleanly at silence midpoints & transcribe word timestamps.

Usage:
  python tools/audio_slicer.py find-split <audio> --around 153.5 [--window 8]
  python tools/audio_slicer.py slice <audio> --start 0 --end 153.82 --out segments/seg-00-intro/assets/audio/vo.wav
  python tools/audio_slicer.py transcribe <audio> --out segments/seg-00-intro/assets/transcript.json [--model small.en]
"""
import argparse
import json
import os
import re
import subprocess
import numpy as np


def find_silence_midpoint(audio_path, around_sec, window=8.0, noise_db=-35, min_dur=0.15):
    ss = max(0.0, around_sec - window / 2.0)
    cmd = [
        "ffmpeg", "-v", "info", "-ss", f"{ss:.3f}", "-t", f"{window:.3f}",
        "-i", audio_path, "-af", f"silencedetect=noise={noise_db}dB:d={min_dur}", "-f", "null", "-",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    starts = [float(x) for x in re.findall(r"silence_start:\s*([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([\d.]+)", r.stderr)]
    gaps = []
    for s, e in zip(starts, ends):
        abs_s, abs_e = ss + s, ss + e
        mid = (abs_s + abs_e) / 2.0
        gaps.append({"start": round(abs_s, 3), "end": round(abs_e, 3), "mid": round(mid, 3), "dur": round(abs_e - abs_s, 3)})
    gaps.sort(key=lambda g: abs(g["mid"] - around_sec))
    return gaps


def slice_vo(audio_path, start_sec, end_sec, out_wav, target_lufs=-16.0):
    os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
    dur = end_sec - start_sec
    # Loudness-normalize speech cleanly to 48kHz stereo WAV with subtle edge fades (15ms) to guarantee zero clicks
    af = f"loudnorm=I={target_lufs}:TP=-1.5:LRA=7,afade=t=in:st=0:d=0.015,afade=t=out:st={max(0, dur-0.02):.3f}:d=0.02"
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-ss", f"{start_sec:.3f}", "-t", f"{dur:.3f}",
        "-i", audio_path, "-af", af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav,
    ], check=True)
    return out_wav


def transcribe_words(audio_path, out_json, model_name="small.en"):
    from faster_whisper import WhisperModel
    pcm = np.frombuffer(
        subprocess.run(
            ["ffmpeg", "-v", "error", "-i", audio_path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
            capture_output=True, check=True,
        ).stdout,
        np.float32,
    )
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segs, _ = model.transcribe(pcm, language="en", word_timestamps=True)
    segments = []
    flat_words = []
    idx = 0
    for seg in segs:
        ws = []
        for w in (seg.words or []):
            entry = {"id": f"w{idx}", "word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)}
            ws.append(entry)
            flat_words.append(entry)
            idx += 1
        segments.append({"start": round(seg.start, 3), "end": round(seg.end, 3), "text": seg.text.strip(), "words": ws})
    os.makedirs(os.path.dirname(os.path.abspath(out_json)), exist_ok=True)
    payload = {"segments": segments, "words": flat_words}
    open(out_json, "w", encoding="utf-8").write(json.dumps(payload, indent=2))
    return payload


def main():
    p = argparse.ArgumentParser(description="VO silence slicer & word-level transcriber")
    sub = p.add_subparsers(dest="cmd", required=True)

    pf = sub.add_parser("find-split")
    pf.add_argument("audio")
    pf.add_argument("--around", type=float, required=True)
    pf.add_argument("--window", type=float, default=8.0)

    ps = sub.add_parser("slice")
    ps.add_argument("audio")
    ps.add_argument("--start", type=float, required=True)
    ps.add_argument("--end", type=float, required=True)
    ps.add_argument("--out", required=True)
    ps.add_argument("--lufs", type=float, default=-16.0)

    pt = sub.add_parser("transcribe")
    pt.add_argument("audio")
    pt.add_argument("--out", required=True)
    pt.add_argument("--model", default="small.en")

    args = p.parse_args()
    if args.cmd == "find-split":
        print(json.dumps(find_silence_midpoint(args.audio, args.around, args.window), indent=2))
    elif args.cmd == "slice":
        slice_vo(args.audio, args.start, args.end, args.out, args.lufs)
        print("Sliced:", args.out)
    elif args.cmd == "transcribe":
        res = transcribe_words(args.audio, args.out, args.model)
        print(f"Transcribed {len(res['words'])} words across {len(res['segments'])} segments -> {args.out}")


if __name__ == "__main__":
    main()
