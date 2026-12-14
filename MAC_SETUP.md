# macOS Setup Guide — Editing Studio

Complete instructions to run the **Parc Fermé Films (F1)**, **Rare Car Storys**, **HyperFrames**, and **YouTube Research/Cutting** workflows on macOS (Apple Silicon M1–M4 or Intel).

---

## 1. Quick Start (5 Minutes)

```bash
# 1. Clone the repo (including youtube-research-skills)
git clone --recurse-submodules https://github.com/Sachin007-lgtm/Editing-studio.git
cd Editing-studio

# 2. Run the automated macOS installer
bash setup_mac.sh

# 3. Activate the Python environment whenever running tools
source .venv/bin/activate
```

### What `setup_mac.sh` Installs
- **System CLI tools** (Homebrew): `ffmpeg`, `node@22`, `python@3.12`, `yt-dlp`, `gh`
- **Python packages** (`.venv`): `faster-whisper`, `numpy`, `Pillow`, `trimesh`, `websocket-client`, `google-api-python-client`, `modal`, `yt-dlp`
- **HyperFrames**: `hyperframes@0.9.104` + headless Chromium (`hyperframes browser ensure`)
- **Global skills**: copies `hyperframes` and `hyperframes-cli` into `~/.gemini/config/skills/` so both Antigravity and `plugin-cli.mjs` work identically to Windows.
- **Workspace skills**: all `.agents/skills/` (`parc-ferme-films-editor`, `rare-car-storys-editor`, `video-breakdown`, `hook-machine`, `script`, `study`, `research`, `analyse`, `channel-analysis`, `breakout-detector`, `outlier-pulse`, `bullseye`, `about-me`, `hyperframes`, `hyperframes-cli`) auto-load when you open this folder in Antigravity or Claude Code.

> **Apple Silicon tip:** On an M-series Mac (16 GB+ RAM), local rendering via `hyperframes render --quality delivery` is already very fast and does not need Windows shims (`gcloud_shim.cs` / `sam_shim.cs` are Windows-only and automatically skipped on macOS).

---

## 2. Optional Cloud Render Farms (All 4 Schemas Included)

All four parallel rendering pipelines live in `parc-ferme-films/tools/` and work on macOS. Cache & staging files are stored outside the repo in `~/pff-tools/` (equivalent to `%LOCALAPPDATA%\pff-tools\` on Windows).

| Schema | Script | Compute | Best For | Mac Auth Command |
|---|---|---|---|---|
| **Modal.com** | `parc-ferme-films/tools/modal_render.py` | 16 vCPU / 32 GB RAM CPU or NVIDIA L4 GPU per segment | Fastest 4K & WebGL Three.js renders ($30/mo free credits) | `modal token new` |
| **GitHub Actions** | `parc-ferme-films/tools/gh_render.py` | Up to 20 × (4 vCPU / 16 GB RAM) runners | $0 parallel rendering on public render-only repo | `gh auth login` |
| **Google Cloud Run** | `parc-ferme-films/tools/cloud_render.py` | 3 regions × 5 instances × 4 vCPU = 60 vCPU + local | Full 17-min F1 episodes (~31 min wall-clock) | `brew install --cask google-cloud-sdk && gcloud auth login` |
| **AWS Lambda** | `parc-ferme-films/tools/aws_render.py` | Step Functions + S3 CAS + auto-scaled Lambdas | Pay-per-second bursts across segments | `brew install awscli aws-sam-cli && aws configure` |

### Cloud Setup Notes on Mac

#### A. Modal.com (Simplest & Fastest Setup on Mac)
```bash
source .venv/bin/activate
modal token new
# Plan first (dry run)
python parc-ferme-films/tools/modal_render.py --root parc-ferme-films/episodes/e02-rules --plan-only
# Render 4K with NVIDIA L4 GPU
python parc-ferme-films/tools/modal_render.py --root parc-ferme-films/episodes/e02-rules --resolution 4k -o parc-ferme-films/deliverables/E02-4K.mp4
```

#### B. GitHub Actions ($0 Parallel Render Farm)
```bash
gh auth login
# Plan first
python parc-ferme-films/tools/gh_render.py parc-ferme-films/episodes/e02-rules --plan-only
# Render all segments in parallel & wipe staged files right after download
python parc-ferme-films/tools/gh_render.py parc-ferme-films/episodes/e02-rules --cleanup -o parc-ferme-films/deliverables/E02-1080p.mp4
```

#### C. Google Cloud Run (3-Region Farm)
1. Install SDK & log in:
   ```bash
   brew install --cask google-cloud-sdk
   gcloud auth login
   gcloud auth application-default login
   gcloud config set project project-28cf77de-9164-4e53-a79
   ```
2. Copy your existing `cloudrun-state.json` files (never commit them to git!) from Windows to your Mac if reusing the already-deployed stacks:
   - Windows `%USERPROFILE%\.hyperframes\cloudrun-state.json` → Mac `~/.hyperframes/cloudrun-state.json` (`us-central1`)
   - Windows `%LOCALAPPDATA%\pff-tools\cloudrun-asia-south1\cfg\cloudrun-state.json` → Mac `~/pff-tools/cloudrun-asia-south1/cfg/cloudrun-state.json`
   - Windows `%LOCALAPPDATA%\pff-tools\cloudrun-europe-west1\cfg\cloudrun-state.json` → Mac `~/pff-tools/cloudrun-europe-west1/cfg/cloudrun-state.json`
3. **Never** run `hyperframes cloudrun deploy` with a different `--region` on the default config dir (see `parc-ferme-films/PLAYBOOK.md` for details).

#### D. AWS Lambda
1. Install CLI & configure credentials:
   ```bash
   brew install awscli aws-sam-cli
   aws configure
   ```
2. Copy `%LOCALAPPDATA%\pff-tools\aws-lambda\.hyperframes\lambda-stack-hyperframes-syd.json` → `~/pff-tools/aws-lambda/.hyperframes/lambda-stack-hyperframes-syd.json` (or run `hyperframes lambda deploy --stack-name=hyperframes-syd` inside `~/pff-tools/aws-lambda`).

---

## 3. Syncing Work Between Windows & Mac

Both machines can stay in sync via this repo:
```bash
# Pull latest playbooks, skills, scripts, and episode build.py files
git pull --recurse-submodules

# After updating skills, notes, or segment build.py scripts:
git add -A
git commit -m "Update E04 build scripts and editing notes"
git push
```

> **Media policy:** Large raw `.mp4` footage, `.wav`/`.mp3` voiceovers, render outputs, and snapshot dumps are excluded via `.gitignore` so the repo stays fast. Shared brand kits, fonts, 3D F1 car assets, and reusable music/overlays live in `assets_shared/` and ARE synced automatically.
