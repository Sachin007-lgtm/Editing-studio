"""Rebuild all 7 segments after visual polish, recut only changed clips, run fast check across all 7,
and snapshot key verification frames from seg-00, seg-04, seg-05, seg-06."""
import json
import subprocess
import sys
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
PFF = EP.parents[1]
HF_CLI = r"C:\Users\sachi\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs"

segs = [s["id"] for s in json.loads((EP / "segments/segments.json").read_text(encoding="utf-8"))]

print("=== 1. REBUILDING ALL 7 SEGMENTS ===", flush=True)
for sid in segs:
    sdir = EP / "segments" / sid
    r = subprocess.run([sys.executable, str(sdir / "build.py")], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"BUILD FAIL {sid}:\n{r.stdout}\n{r.stderr}", flush=True)
        sys.exit(1)
    print(f"  {r.stdout.strip()}", flush=True)

print("\n=== 2. RECUTTING CHANGED CLIPS ONLY ===", flush=True)
recuts = {
    "seg-00-cold-open": "c14",
    "seg-01-voice": "c04",
    "seg-03-peak": "p01,p02",
    "seg-05-last-race": "c01,c02,c10,c11",
    "seg-06-ending": "c01_00,c01_01",
}
for sid, only in recuts.items():
    man = EP / "segments" / sid / "clips_manifest.json"
    print(f"  recut {sid}: {only}", flush=True)
    subprocess.run([sys.executable, str(PFF / "tools/cut_clips.py"), str(man), "--only", only], check=True)

print("\n=== 3. HYPERFRAMES STATIC CHECK (--skip-browser) ALL 7 SEGMENTS ===", flush=True)
report = {}
all_ok = True
for sid in segs:
    sdir = EP / "segments" / sid
    r = subprocess.run(["node", HF_CLI, "check", "--skip-browser", "--json"], cwd=str(sdir), capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = r.stdout
    jstart = txt.find("{")
    data = json.loads(txt[jstart:]) if jstart >= 0 else {}
    lint = data.get("lint", {})
    audio = data.get("audio", {})
    ec = lint.get("errorCount", 0) + audio.get("errorCount", 0)
    wc = lint.get("warningCount", 0) + audio.get("warningCount", 0)
    errs = [f for f in lint.get("findings", []) if f.get("severity") == "error"]
    report[sid] = {"ok": data.get("ok"), "errors": ec, "warnings": wc, "err_details": errs}
    if ec > 0 or not data.get("ok"):
        all_ok = False
    print(f"  CHECK {sid:20s} ok={data.get('ok')} errors={ec} warnings={wc}", flush=True)
    for e in errs:
        print("    ERR:", e.get("code"), e.get("message"), e.get("sourceFile"), flush=True)

(EP / "research/check_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

print("\n=== 4. SNAPSHOT KEY VERIFICATION FRAMES ===", flush=True)
snaps = [
    ("seg-00-cold-open", "41,47"),
    ("seg-04-crack", "44,87,142"),
    ("seg-05-last-race", "105,114,138"),
    ("seg-06-ending", "59,86,109,115"),
]
for sid, ats in snaps:
    sdir = EP / "segments" / sid
    print(f"  SNAPSHOT {sid} @ {ats}", flush=True)
    subprocess.run(["node", HF_CLI, "snapshot", "--at", ats, "--out", "snapshots"], cwd=str(sdir), check=True, stdout=subprocess.DEVNULL)
    print(f"  DONE {sid}/snapshots/contact-sheet.jpg", flush=True)

print(f"\nVERIFY_COMPLETE all_ok={all_ok}", flush=True)
