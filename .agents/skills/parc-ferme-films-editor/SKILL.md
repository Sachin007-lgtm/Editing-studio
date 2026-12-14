---
name: parc-ferme-films-editor
description: Build Parc Fermé Films F1 documentary videos in HyperFrames (gold/near-black brand, Bebas/Barlow/Garamond, <=5 s shots, quote cards, article screenshots, one-point charts, info boxes, simple Three.js 3D). Use whenever the user gives a Parc Fermé Films script, PDF or voiceover, or asks to build/edit a segment in parc-ferme-films/.
---

# Parc Fermé Films editor

Read `parc-ferme-films/PLAYBOOK.md` first: brand tokens, client rules, segment spans, credits.
Run HyperFrames as `hyperframes <cmd>` (or `node "$HOME/.gemini/config/skills/hyperframes/scripts/plugin-cli.mjs" <cmd>` on macOS/Linux, `node "$env:USERPROFILE\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs" <cmd>` on Windows) inside the segment folder.

## Pipeline per episode
1. Copy the VO to `research/master_vo.mp3`; `python tools/audio_slicer.py transcribe research/master_vo.mp3 --out research/master_transcript.json`.
2. Find spoken section headings ("Act 1. The Gamble") — cut each segment in the middle of the pause before it.
   Slice `segments/<seg>/assets/audio/vo.wav` (-16 LUFS) and write a per-segment `assets/transcript.json` with local word times.
3. Sources: `python tools/yt_clipper.py search "<query>"`, download full videos to `research/sources/<id>.mp4` (1080p),
   make contact sheets (`research/sheets.py`), pick shots. Avoid sources with burned-in captions; crop broadcast bugs
   (timing tower, white boxes) via `crop` in `clips_manifest.json`.
4. `python tools/cut_clips.py segments/<seg>/clips_manifest.json --sheet` → check `clips_sheet.jpg` for cuts inside a slot.
   Use `ffmpeg ... select='gt(scene,0.3)'` to find exact source cuts.
5. Author `segments/<seg>/build.py` (copy seg-04-how's — it uses `tools/pff_act.py`; frame C via `frame_c`): scenes as sub-compositions, a frame overlay comp
   (transparent root!), VO + music `<audio>` in index.html. Text rises at `word_start - 0.04` (local time).
6. `check` (0 errors), `snapshot --at ...` and look at every frame, then `render --quality delivery -o output/<seg>.mp4`.
7. Stitch with `tools/join_segments.py`.

## Gotchas found on seg-00
- A frame/overlay composition must set `#root { background:transparent }` or it hides every scene.
- Don't tween `letterSpacing` (lint error) — use scale.
- 3D: load `assets/lib/three.min.js` (UMD) and then `assets/models/f1car_data.js` in the index.html head. Drive `renderAt(t)` from a GSAP proxy tween `onUpdate`. Use the real car (`window.__PFF_CAR`, made by `tools/stl_to_car.py`), never box primitives, because the client called the procedural cars cartoonish. See the s04 code in seg-00 build.py for materials, the environment and the mirror floor. Blender is NOT installed (only a leftover folder), so process meshes with Python trimesh. Never name a scratch script `inspect.py`, because it shadows the stdlib module.
  Keep rim lights neutral (teal rim washes the floor); camera ~6.5 units out so the whole car reads.
- Fact accuracy: every number on screen must trace to the script or a cited article; label illustrative 3D as such.

## Gotchas found on acts I–VI
- Contact-sheet labels are mid-interval: in-point = label − step/2 − ~0.7 (step 4 → −2.8, step 3 → −2.2). Snapshot to confirm the moment lands in the slot.
- Official F1 films mix seasons — check every shot for year cues (car livery, "next race" boards) before tagging it 2026.
- Speaker photos missing from footage: Wikipedia REST `page/summary/<Name>` gives the Commons lead image; credit it.
- Lint `text_occluded` / `content_overlap` usually means a box is still up under a full-frame card: out() it first.
