"""Cut all 7 E03 segment clip manifests (1080p30 muted H264) and run HyperFrames check on every segment."""
import json
import subprocess
import sys
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
PFF = EP.parents[1]
HF_CLI = r"C:\Users\sachi\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs"

segs = [s["id"] for s in json.loads((EP / "segments/segments.json").read_text(encoding="utf-8"))]

for sid in segs:
    sdir = EP / "segments" / sid
    man = sdir / "clips_manifest.json"
    print(f"\n=== CUTTING {sid} ===", flush=True)
    subprocess.run([sys.executable, str(PFF / "tools/cut_clips.py"), str(man)], check=True)

print("\n=== RUNNING HYPERFRAMES CHECK ON ALL 7 SEGMENTS ===", flush=True)
summary = {}
for sid in segs:
    sdir = EP / "segments" / sid
    r = subprocess.run(["node", HF_CLI, "check", "--json"], cwd=str(sdir), capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = r.stdout.strip() or r.stderr.strip()
    try:
        data = json.loads(txt)
        errs = [x for x in data.get("issues", data.get("diagnostics", [])) if x.get("severity") == "error"]
        warns = [x for x in data.get("issues", data.get("diagnostics", [])) if x.get("severity") == "warning"]
        summary[sid] = {"rc": r.returncode, "errors": len(errs), "warnings": len(warns), "err_details": errs[:8], "warn_details": warns[:5]}
        print(f"CHECK {sid:20s} rc={r.returncode} errors={len(errs)} warnings={len(warns)}", flush=True)
        for e in errs[:6]:
            print("  ERR:", e, flush=True)
    except Exception:
        summary[sid] = {"rc": r.returncode, "raw": txt[:500]}
        print(f"CHECK {sid:20s} rc={r.returncode} RAW: {txt[:300]}", flush=True)

(EP / "research/check_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
print("\nALL_DONE", flush=True)
