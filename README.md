# Editing Studio

Portable HyperFrames documentary video editing studio, cloud rendering schemas, channel playbooks, and YouTube research/cutting skills — ready to run on both **macOS** and **Windows**.

> Setting up on a Mac? Jump straight to **[MAC_SETUP.md](MAC_SETUP.md)** and run `bash setup_mac.sh`.

---

## What's Inside

### 1. Parc Fermé Films (`parc-ferme-films/`) — F1 Documentaries
- **[PLAYBOOK.md](parc-ferme-films/PLAYBOOK.md)**: Brand kit (`#0A0A08` / `#FCCE20` / `#ECE4CC`), Pit-wall HUD Frame A, giant-word 3D car reveals, hard client rules (`<= 5s` shots, hard cuts, quote cards, article screenshots, credits & end screen), and 3-region Cloud Run setup notes.
- **[STYLE_NOTES.md](parc-ferme-films/research/style_refs/STYLE_NOTES.md)**: SLIPSTRM (fast bursts, punched numbers, kinetic lines) + Winning Formula (split layouts, portrait cards, quote cards, race trackers) cutting & pacing blueprint.
- **Tools (`parc-ferme-films/tools/`)**:
  - Builders: `pff.py`, `pff_act.py`, `pff_e2.py`, `pff_parts.py`, `pff_reveal.py`, `stl_to_car.py`
  - Cutting & verification: `audio_slicer.py`, `yt_clipper.py`, `shots_index.py`, `fix_shots.py`, `cut_clips.py`, `grab_article.py`, `sheet2.py`, `join_segments.py`
- **Brand & Shared Assets**: `brand/` (logos), `assets_shared/` (Bebas Neue / Barlow / EB Garamond fonts, GSAP, Three.js, painted 3D F1 car model `f1car_data.js` + STL, CC-BY music beds).
- **Episode Blueprints**: Segment `build.py` scripts, `clips_manifest.json`, `shot_fixes.json`, and HTML compositions for E01 (`segments/`), E02 (`episodes/e02-rules/`), and E03 (`episodes/e03-max-gp/`).

### 2. Cloud & Parallel Rendering Schemas
- **[FUTURE_SCOPE_RENDERING.md](FUTURE_SCOPE_RENDERING.md)**: Parallel segment rendering architecture & workflow blueprint.
- **`parc-ferme-films/tools/cloud_render.py`**: Google Cloud Run 3-region farm (60 vCPU) + local hybrid with slim CRF-21/FLAC staging.
- **`parc-ferme-films/tools/aws_render.py`**: AWS Lambda + Step Functions + S3 CAS auto-scaling renderer.
- **`parc-ferme-films/tools/modal_render.py`**: Modal.com parallel 32 GB RAM CPU & NVIDIA L4 GPU renderer.
- **`parc-ferme-films/tools/gh_render.py`**: $0 GitHub Actions 20-runner parallel matrix renderer.
- **`parc-ferme-films/tools/join_segments.py`**: Timescale-normalizing FFmpeg concat stitcher.

### 3. Rare Car Storys (`rare-car-generator/`)
- **[CHANNEL_PLAYBOOK.md](rare-car-generator/CHANNEL_PLAYBOOK.md)**: Locked `@rarecarstorys` style contract (zero SFX, single client BGM, `WjZBOfNbRT0` dust/scratch overlay, crisp non-freezing cuts, spoken-word rising captions).
- **Tools & Shared Assets**: `audio_slicer.py`, `yt_clipper.py`, `build_segment.py`, `join_segments.py`, `make_shared_assets.py`, `assets_shared/`, and gold-standard reference `segments/seg-00-intro/`.

### 4. Agent Skills (`.agents/skills/`) & YouTube Research Notes (`research/`, `youtube-research-skills/`)
- **Video editing & rendering skills**: `parc-ferme-films-editor`, `rare-car-storys-editor`, `hyperframes`, `hyperframes-cli`
- **YouTube research, cutting & packaging skills**: `video-breakdown`, `hook-machine`, `script`, `study`, `research`, `analyse`, `channel-analysis`, `breakout-detector`, `outlier-pulse`, `bullseye`, `about-me`
- **Video breakdown notes**: `research/9ayXSpyxFk8/notes.md`, `research/KE4zqD0ONDI/notes.md`, `research/lessons_proposed.md`
- **Additional HyperFrames templates**: `saas-demo/` and `spain-vlog/` compositions, specs, and review notes.
