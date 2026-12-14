# Review & Delivery Notes — `seg-00-intro` (v4 — Spoken-Word Rising Captions + Non-Freezing Cuts + `WjZBOfNbRT0` Overlay)

## Deliverable Summary
- **Project**: `rare-car-generator/segments/seg-00-intro` (1920x1080 @ 30fps, `153.82s` timeline)
- **Rendered MP4**: `output/seg-00-intro.mp4` (`184,493,402` bytes / `175.9 MB`, H.264 `1920x1080` `yuv420p`, `30/1` fps, `4,615` frames, `153.833333s`, 48 kHz stereo AAC)
- **Studio Preview**: `http://localhost:3002/#project/seg-00-intro` (`http://127.0.0.1:3002`, HTTP `200`)
- **Voiceover Slice Boundary**: `0.000s` to `153.820s` (midpoint of `153.309s–154.333s` silence gap before *"Act one. Two rule books."*)

## Key Improvements Applied (v4)
1. **Exact Spoken-Word Rising Caption Timing (`s01`–`s08` + `tools/build_segment.py`)**:
   - Triggered every caption, Polaroid, card, strikeout, and interactive pill right at the Whisper word timestamp (`spoken_word_start - 0.04s` from `work/intro_transcript.json`) instead of appearing early at scene entry, mimicking the finished reference MP4 (`y: +36..+56 -> 0, opacity: 0 -> 1, 0.32–0.50s, ease: "power3.out"`).
   - Added `callout_at` offset support and initial `opacity: 0` on `.float-title` in `tools/build_segment.py` so future body segments inherit word-synced rise timing cleanly.
2. **Client Spec & Video Continuity (Carried & Re-verified from v3)**:
   - Zero sound effects (`#sfx-*` removed); single client BGM loop (`assets/audio/bgm-client-intro.wav` at `data-volume="0.22"`) mixed gently under VO.
   - Crisp non-freezing video cuts (zero `<video>` opacity tweens; all 36 `<video>` slots verified `file_duration >= slot_duration + 0.45s` with `-g 30 -keyint_min 30`).
   - Exact black film scratch/dust overlay from `https://www.youtube.com/watch?v=WjZBOfNbRT0` looped cleanly to `160.0s` (`assets/clips/overlay_wjzb.mp4`) and composited via `mix-blend-mode: screen; opacity: 0.72` directly under `film-frame-16mm.png`.

## Verification Results
- **Video Clip Headroom Check**: `HEADROOM_PROBLEMS: 0` across all `<video>` slots in `s01`–`s08` (minimum `+0.45s`, up to `+7.80s`).
- **`hyperframes check --json`** (`d3533687-91ae-42b1-a433-b686ac8b0a34.json`):
  - `ok: True`, `0` errors, `0` warnings, `0` lint issues across 599 craft frames and 23 overlap frames.
- **Visual Inspection**:
  - Inspected 29 word-synced PNG snapshots (`.hyperframes/artifacts/snapshots/v4/contact-sheet-1.jpg`..`contact-sheet-4.jpg`).
  - Inspected 6 decoded PNG frames extracted from rendered `output/seg-00-intro.mp4` (`.hyperframes/artifacts/mp4_verify_v4/mp4_*.png` at `2.3s`, `8.1s`, `12.5s`, `49.4s`, `106.4s`, `152.5s`).
- **`hyperframes audio output/seg-00-intro.mp4 --json`** *(measured programmatically, not listened to by ear)*:
  - Integrated Loudness: `-16.6 LUFS`
  - Short-Term Max: `-14.1 LUFS`
  - Sample Peak / True Peak: `-2.5 dBFS` / `-2.5 dBTP`
  - Clipping: `0` events (`warnings: []`)
