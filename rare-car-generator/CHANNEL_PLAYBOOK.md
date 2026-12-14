# Rare Car Storys — Channel Production Playbook

Reference gold-standard segment: [seg-00-intro](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/segments/seg-00-intro/REVIEW.md)  
Workspace skill loaded automatically in future chats: [rare-car-storys-editor SKILL.md](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/.agents/skills/rare-car-storys-editor/SKILL.md)

## Shared Reusable Assets (`assets_shared/`)
- [bgm-client.wav](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/assets_shared/bgm-client.wav) — single approved channel music track (loop at `data-volume="0.22"` under normalized `-16 LUFS` VO).
- [overlay_wjzb_160s.mp4](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/assets_shared/overlay_wjzb_160s.mp4) — `WjZBOfNbRT0` dust/scratch film overlay (`mix-blend-mode: screen; opacity: 0.72; z-index: 89`).
- [film-frame-16mm.png](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/assets_shared/film-frame-16mm.png) — outer 16mm matte (`z-index: 90`).
- [rare-emblem.svg](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/assets_shared/rare-emblem.svg) — corner watermark (`z-index: 95; opacity: 0.44`) & closing sting emblem.
- [workbench-desk.jpg](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/assets_shared/workbench-desk.jpg) — sparse ledger/comparison backdrop (max 1–2 beats in intro, major pivots only in body).

## Generator Toolbelt (`tools/`)
1. [audio_slicer.py](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/tools/audio_slicer.py) — `find-split`, `slice`, and Whisper `transcribe` (`words` array for word-synced captions).
2. [yt_clipper.py](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/tools/yt_clipper.py) — automated YouTube search/trim and local clip crop/normalize (no manual `yotuwebp` needed).
3. [build_segment.py](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/tools/build_segment.py) — manifest-to-HyperFrames generator for body segments (`callout_at` word cue timing, `0` SFX, smooth motion, `WjZBOfNbRT0` screen overlay).
4. [join_segments.py](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/tools/join_segments.py) — stream-copy (`-c copy`) or re-encode concatenation of finished segment MP4s into the full 40-minute episode.
5. [make_shared_assets.py](file:///c:/Users/sachi/Desktop/Video%20editing%20+%20skills%20in%20anti/rare-car-generator/tools/make_shared_assets.py) — regenerates shared 16mm matte, SVG emblem, and client BGM WAV if ever needed.

## Locked Rules Checklist (Before Every Render)
- [ ] `0` SFX elements anywhere in HTML or JS timelines.
- [ ] All `<video>` elements cut cleanly without opacity fades and have `file_dur >= slot_dur + 0.45s` with `-r 30 -g 30 -keyint_min 30`.
- [ ] All rising text captions/cards/Polaroids start `opacity: 0` and trigger at `spoken_word_start - 0.04s` (`power3.out`).
- [ ] `overlay_wjzb.mp4` active with `mix-blend-mode: screen; opacity: 0.72` directly under `film-frame-16mm.png`.
- [ ] `hyperframes check --json` passes with `0` errors / `0` craft warnings, snapshots visually checked, and `hyperframes audio --json` reports `0` clipping.

