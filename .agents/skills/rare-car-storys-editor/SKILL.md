---
name: rare-car-storys-editor
description: End-to-end YouTube documentary video generator workflow for @rarecarstorys using HyperFrames, replicating the client-approved Bob Glidden seg-00-intro style (zero SFX, single client BGM, WjZBOfNbRT0 black dust/scratch overlay, non-freezing crisp cuts, spoken-word rising captions, and segment-by-segment build + concat). Use whenever the user provides a new @rarecarstorys script, PDF, or voiceover MP3/WAV, or asks to edit/build intro or body segments in this workspace.
---

# Rare Car Storys Video Generator (`@rarecarstorys` Locked Spec)

This skill encodes the exact production format, visual grammar, timing rules, and CLI pipeline validated on `rare-car-generator/segments/seg-00-intro` (`v4`). Always follow this contract on every new script and segment.

## 1. Locked Client Style Contract (Non-Negotiable)

1. **Zero Sound Effects**: `0` SFX anywhere in intro or body compositions (`#sfx-*` must never be added).
2. **Single Client BGM Track Only**: Use `rare-car-generator/assets_shared/bgm-client.wav` looped cleanly across the segment (`data-volume="0.22"` on `#bgm-client`, `loudnorm` voiceover at `-16.0 LUFS` target `data-volume="1.0"`). Do not mix in extra stock tracks or whooshes.
3. **Exact Black Grain / Dust / Scratch Overlay (`WjZBOfNbRT0`)**:
   - Composite `assets/clips/overlay_wjzb.mp4` (copied/looped from `rare-car-generator/assets_shared/overlay_wjzb_160s.mp4`, sourced from `https://www.youtube.com/watch?v=WjZBOfNbRT0`) directly above the compositions:
     - `mix-blend-mode: screen; opacity: 0.72; z-index: 89; pointer-events: none; data-layout-ignore`
   - Keep `assets/images/film-frame-16mm.png` (`z-index: 90`) and `assets/images/rare-emblem.svg` corner watermark (`z-index: 95; opacity: 0.44`) on top.
4. **Crisp Non-Freezing Video Cuts**:
   - **Never** put opacity fade-in or fade-out GSAP tweens on `<video>` elements — fades cause frames to freeze before the next cut in HyperFrames renders. Use clean direct cuts between `<video>` tags.
   - Re-encode/trim all video clips to `1920x1080`, `30 fps`, keyframes every 1s (`-r 30 -g 30 -keyint_min 30 -pix_fmt yuv420p -an`).
   - Enforce **`file_duration >= slot_duration + 0.45s`** (ideally `+0.60s+`) on every `<video>` tag so no video stalls on its tail frame. Verify this mathematically with `ffprobe` before running `check`.
5. **Spoken-Word Rising Captions + Smooth Motion**:
   - Every overlay caption, Polaroid, comparison card, red strikeout, and CTA pill starts hidden (`opacity: 0`) and rises into view smoothly (`y: +36..+56 -> 0, opacity: 0 -> 1, duration: 0.32–0.50s, ease: "power3.out"`) right when the anchor word/phrase is spoken: trigger at **`spoken_word_start - 0.04s`** using Whisper word timestamps (`tools/audio_slicer.py transcribe`).
   - Polaroids, cards, and chapter overlays use smooth ease-in/ease-out exits (`power2.inOut` / `sine.inOut`) and stay readable cleanly without overlapping broadcast lower-thirds.
6. **Minimal Text & Sparse Workbench Boards**:
   - Keep captions short, punchy gold phrases (`#FFD400`, `Archivo Black` / `Montserrat`, `~52–56px` bottom-centered over a subtle bottom scrim, or centered hero callout for pivotal numbers like `200 MPH` / `1 MPH SHORT`).
   - Use the overhead `workbench-desk.jpg` ledger/card board sparingly — only 1–2 short beats per intro (record discrepancies, structural 3-part setup) or major structural pivots in body acts, never every scene.
7. **Editorial & Historical Accuracy**:
   - Never fabricate cars, drivers, or track footage with AI image/video generation.
   - Racing lines in the script must show real period drag/car racing footage (with 2.5–5.0s paced cuts). For narration beats without exact literal archival footage (backstory, rule disputes, travel), use authentic period atmosphere/pit/driver clips without conflicting year/sponsor/series signage.
   - If a reference photo is illustrative rather than from the exact event in that sentence, state it clearly in the Polaroid caption (e.g., `"Glidden's 1987 Thunderbird (Photo not taken at Darlington)"`).

## 2. Two-Tier Episode Architecture (Segment-by-Segment + Concat)

### Palette & Typography Tokens (`1920x1080` Landscape @ `30fps` — or render in 4K with `--width`/`--scale` only if requested)
- Colors: Film Ground `#0A0A0C`, Rare Gold `#FFD400`, Newsprint Cream `#FAF5E8` (`#F6F1E4` Polaroid / card paper), Correction Crimson `#E03E2D`.
- Fonts: `Archivo Black` (display captions & numbers), `Montserrat` (UI / cards), `IBM Plex Mono` (Polaroid dates & ledger data).

### A. Intro Segment (`segments/seg-00-intro`, ~2m00s–2m45s)
High-craft 8-scene custom HyperFrames composition modeled directly on `rare-car-generator/segments/seg-00-intro/`:
- `s01`: Rolling horizontal year ticker (`1987`) -> fast archival cuts -> hero year/speed callouts + annotated Polaroid.
- `s02`: Challenger/rival introduction, interview footage, mechanical/shop clips -> standout record number (`hero` callout).
- `s03`: Twist/reversal -> side-by-side Polaroid comparison -> single crisp workbench desk ledger + crimson stamp.
- `s04`: Story roadmap (sparse 3-card setup, then fast illustrative clips highlighting Q1 / Q2 / Q3).
- `s05`–`s06`: Fact-check / "housekeeping" reversals (red strike-outs on common myths + actual evidence clips).
- `s07`: Perspective / turning-point lead-in with Polaroid + bold hero number.
- `s08`: Rewind hook -> subtle `HIT LIKE` pill -> rapid 3-pillar question pills -> `SUBSCRIBE` pill -> `2.2s` blurred background `RARE CAR STORYS` emblem sting.

### B. Body Segments (`segments/seg-01-act1`, `seg-02-act2`, ...)
Mostly 3–5 second visual alternation synchronized line-by-line to the sliced VO using `rare-car-generator/tools/build_segment.py`:
- Manifest shot types:
  - `"kind": "video"` with optional `"callout"` and `"callout_at"` (exact timeline second where the spoken phrase triggers the `power3.out` rise).
  - `"kind": "polaroid"` (`ensure_blur` backdrop + tilted newsprint Polaroid frame + `sine.inOut` slow zoom + optional `IBM Plex Mono` caption).
  - `"kind": "chapter_card"` (once per major Act boundary — blurred frame + `rare-emblem.svg` + gold chapter heading).
  - `"kind": "desk_card"` (sparingly on workbench desk background for key specs/rules).
- `build_segment.py` automatically bundles shots in 6-shot sub-compositions, adds `overlay_wjzb.mp4` (`screen`, `0.72`), `film-frame-16mm.png`, `rare-emblem.svg`, `#vo-body`, optional `bgm-client.wav` (`data-volume="0.22"`), `0` SFX.

## 3. Exact Step-by-Step Pipeline for Any New Script

All tool paths live under `rare-car-generator/tools/` (from the workspace root). Run HyperFrames CLI via `hyperframes <cmd>` (or `node "$HOME/.gemini/config/skills/hyperframes/scripts/plugin-cli.mjs" <cmd>` on macOS/Linux, `node "$env:USERPROFILE\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs" <cmd>` on Windows).

1. **Prep Audio & Word Timestamps**:
   - Inspect script/PDF + master VO audio. Locate exact silence midpoints between Intro and Act boundaries:
     - `python rare-car-generator/tools/audio_slicer.py find-split "<master_vo>" --around <sec>`
   - Slice normalized WAV (`48kHz` stereo, `-16 LUFS`) per segment:
     - `python rare-car-generator/tools/audio_slicer.py slice "<master_vo>" --start <s> --end <e> --out rare-car-generator/segments/<seg_id>/assets/audio/vo.wav`
   - Extract word-level timestamps:
     - `python rare-car-generator/tools/audio_slicer.py transcribe rare-car-generator/segments/<seg_id>/assets/audio/vo.wav --out rare-car-generator/segments/<seg_id>/assets/transcript.json`
2. **Gather & Trim Period Media**:
   - Search user materials (`C:\Users\sachi\Desktop\Master edit\...` or provided folders), Wikimedia Commons / archival photos, and YouTube archival clips:
     - `python rare-car-generator/tools/yt_clipper.py search "<query>"`
     - `python rare-car-generator/tools/yt_clipper.py clip <url_or_id> --start HH:MM:SS --end HH:MM:SS --out rare-car-generator/segments/<seg_id>/assets/clips/<clip>.mp4`
   - Visually verify every trimmed clip via `ffmpeg` contact sheets + `read_file` before slotting it in (reject anachronisms, conflicting sponsors, watermarks, or black borders).
   - Ensure every output `.mp4` has `-r 30 -g 30 -keyint_min 30` and duration headroom `>= slot_dur + 0.45s`.
3. **Author or Generate Segment**:
   - **For Intro (`seg-00-intro`)**: Clone structure of `rare-car-generator/segments/seg-00-intro/` (`index.html` + `compositions/s01..s08.html`), copy `assets_shared/{film-frame-16mm.png,workbench-desk.jpg,rare-emblem.svg}` and `overlay_wjzb_160s.mp4`, generate `bgm-client.wav` loop, and set every caption tween to `spoken_word_start - 0.04s`.
   - **For Body Acts (`seg-01-*`+)**: Write `<seg_dir>/manifest.json` (`id`, `duration`, `voice_src`, `use_bgm`, `shots[]` with `callout_at` word cues) and run:
     - `python rare-car-generator/tools/build_segment.py rare-car-generator/segments/<seg_id>/manifest.json`
4. **Verify Before Rendering**:
   - Run `ffprobe` headroom check (`file_duration - slot_duration >= 0.35s`) on all `<video>` slots.
   - Run `hyperframes check --json` (or `plugin-cli.mjs check --json`) inside the segment folder -> must exit `ok: true` with `0` errors and address any `craft` (`line_unread`, `dead_stretch`), `motion`, `layout`, or `contrast` warnings.
   - Run `snapshot --at "<word_cue_timestamps>" -o .hyperframes/artifacts/snapshots/latest` and inspect every `contact-sheet-*.jpg` visually with `read_file`.
5. **Render, Audit Output & Stitch**:
   - Render each segment (`NotificationTimeoutSeconds: 800` for ~2.5-min segments on 8 GB hardware):
     - `hyperframes render --quality delivery -o output/<seg_id>.mp4`
   - Run `ffprobe`, `hyperframes audio output/<seg_id>.mp4 --json` (confirm `-16` to `-14 LUFS`, `0` clipping, `warnings: []`), extract 5–6 decoded MP4 PNGs via `ffmpeg` and inspect with `read_file`, and confirm Studio preview (`preview --foreground --no-open`) serves HTTP `200`.
   - When multiple segments are ready, stitch cleanly into the full video:
     - `python rare-car-generator/tools/join_segments.py segments/seg-00-intro/output/seg-00-intro.mp4 segments/seg-01-act1/output/seg-01-act1.mp4 -o output/final.mp4`

