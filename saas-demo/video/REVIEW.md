# Veyora SaaS Demo — Visual & Audio QA Review (`REVIEW.md`, v2 Redesign)

**Output Artifact:** `saas-demo/output/final-demo.mp4` (`1920x1080`, `30 fps`, H.264 High `yuv420p` @ `1.41 Mbps`, AAC Stereo `48 kHz` @ `208 kbps`, `72.50s` / `2,175` frames, `14,685,015` bytes / `14.0 MB`).  
**SaaS Repository Status:** `git status -s` in `C:\Users\sachi\Desktop\Venture Project\TransitOps-Smart-Transport-Operations-Platform` verified clean (zero modifications).

---

## 1. Reference Analysis & Redesign Changes Applied
Based on frame-by-frame inspection of both user-provided YouTube demos (`aAvDI1qae-U` / Supahub and `vQNHxlYEkXI` / Seeklab) using `youtube-research-skills/tools/yt.py watch` and `hyperframes measure cuts`:
1. **Removed All Slow UI Zoom Creeps:** Eliminated continuous `1.0 -> 1.18` zoom animations in `s2`–`s6`. All application screens now render at crisp uncropped `1:1` scale (`1600x900` inside `left: 160px; top: 64px`), keeping the sidebar, headers, action controls, and bottom captions cleanly separated.
2. **Added Supahub / Seeklab Motion Grammar:**
   - Alternating bright workspace (`#f7f6fa` dot-grid) and deep plum radial (`#432b38 -> #2b1b24`) world transitions (`s1`, `s4`, `s5`, `s7`).
   - Word-by-word blur crossfade headlines and dashed orbital route motifs (`s1`, `s4`, `s7`) settling dead still after landing.
   - `Seeklab`-style stacked frosted feature cards on `s5-driver-app` and `0.25s–0.35s` clean UI state swaps (`s3`, `s4`, `s6`).
3. **Fixed Audio-Visual Sync & Added 30 Peak-Aligned SFX Stems:**
   - Replaced `voiceover_norm.mp3` (`25ms` MP3 start offset) and `bgm_norm.mp3` with zero-padding `48 kHz` stereo WAV stems (`voiceover_48k.wav` and bar-aligned `bgm_48k.wav` starting at the `20.035s` downbeat with scene-level volume dynamics).
   - Tightened scene cuts (`9.60s`, `19.35s`, `29.70s`, `40.00s`, `51.05s`, `59.65s`), sub-clip transitions (`35.80s` Vehicle Docs, `37.10s` Fuel Receipts, `46.55s` Mobile APK, `48.55s` Offline Sync), and all 21 caption groups in `compositions/captions.html` directly to `assets/transcript.json` speech pauses/word cues.
   - Sliced 9 clean `48 kHz` stereo Foley/UI WAV hits (`sfx-tick-a/b/c`, `sfx-click`, `sfx-pop-land`, `sfx-confirm`, `sfx-impact`, `sfx-whoosh-in`, `sfx-whoosh-swap`) from HyperFrames registry audio beds, verified their peak offsets via `hyperframes audio --json`, and sequenced 30 non-overlapping SFX cues on Track 4 in `index.html`.
4. **Eliminated Seam Flashes & Aligned Spotlight Box:**
   - Adjusted `s2`–`s7` opening keyframes so frame 0 at every cut resolves smoothly without blank white/plum flashes (verified on `02123163-71dd-4af1-81d7-c9095a4c4352/review-seam-01..06.jpg`).
   - Tightened `.lock-focus-box` (`left: 1296px; top: 318px; width: 442px; height: 110px`) around the `Vehicle` & `Driver` lock controls in `s3-dispatch.html` (verified at `27.5s`).

---

## 2. Automated Gate (`hyperframes check --strict --json`)
Report `7465ff04-c8bd-4b54-b50c-8b223467655a.json`:
- **Overall (`strict: true`):** `ok: true`
- **Lint (`9` HTML files + `32` audio tracks):** `0` errors, `0` warnings, `0` info
- **Runtime & Layout (`9` timeline samples + overlap pass):** `0` errors, `0` warnings, `0` info
- **Contrast (WCAG AA):** `30` checked, `30` passed (`0` failures)
- **Craft (`580` samples @ 8 fps):** `0` errors, `0` warnings, `0` info
- **Audio pre-flight:** `0` errors, `0` warnings, `0` info

---

## 3. Rendered MP4 Verification
> **Important Note:** Audio on the rendered MP4 was **measured** programmatically with `ffprobe` and `hyperframes audio --json`, not listened to directly.

- **Video/Audio Streams (`ffprobe`):** `1920x1080`, `30 fps`, `2,175` frames (`72.50s`), AAC stereo `48 kHz`.
- **Mix Telemetry (`hyperframes audio --json` on `final-demo.mp4`):**
  - `kind`: `"voice"` (confidence `0.7637`)
  - `loudness.lufsIntegrated`: `-16.6` LUFS (`lufsShortTermMax`: `-15.2` LUFS)
  - `samplePeakDb` / `truePeakDb`: `-2.3` dBTP
  - `clipping.count`: `0` (`warnings: []`)
  - `moments.peak`: `65.208s` (aligned with `sfx-impact.wav` on `"with Veyora."`)
  - `silence`: `[72.25s, 72.50s]` clean tail fade
- **Decoded Frames (`ffmpeg` extract from `final-demo.mp4`):** Visually inspected 9 decoded hero/seam frames (`1.9s`, `5.2s`, `10.1s`, `19.4s`, `27.5s`, `33.5s`, `47.5s`, `57.0s`, `68.32s`) in `final-v2-grid.jpg` — crisp UI rendering, clean captions below the UI frame, zero cut artifacts.
