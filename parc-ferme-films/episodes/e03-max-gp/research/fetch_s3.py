"""Download finished AWS Lambda MP4s from S3 using the URIs logged in aws_render.log."""
import re
import subprocess
from pathlib import Path

aws = r"C:\Users\sachi\AppData\Local\Programs\Amazon\AWSCLIV2\aws.exe"
if not Path(aws).exists():
    aws = r"C:\Program Files\Amazon\AWSCLIV2\aws.exe"

ep = Path(r"c:\Users\sachi\Desktop\Video editing + skills in anti\parc-ferme-films\episodes\e03-max-gp\segments")
for sid in ("seg-02-arguments", "seg-01-voice", "seg-05-last-race"):
    log = ep / sid / "output/aws_render.log"
    if not log.exists():
        print(sid, "NOT_YET_LOGGED", flush=True)
        continue
    out = ep / sid / "output" / f"{sid}.mp4"
    if out.exists() and out.stat().st_size > 1_000_000:
        print(sid, f"ALREADY_HAVE ({out.stat().st_size // 1048576} MB)", flush=True)
        continue
    txt = log.read_text(encoding="utf-8", errors="replace")
    uris = re.findall(r"s3://[^\s\"']+\.mp4", txt)
    cost = re.findall(r'"totalUsd"\s*:\s*([0-9.]+)', txt)
    print(sid, "URIS:", uris, "COST:", cost, flush=True)
    if uris:
        subprocess.run([aws, "s3", "cp", uris[-1], str(out), "--region", "ap-southeast-2"], check=True)
        print(f"DOWNLOADED {sid}: {out.stat().st_size // 1048576} MB", flush=True)
