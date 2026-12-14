# Review — Un día libre – Nuestro domingo (`spain-vlog`)

## Creative Calls & Edit Selection
- **Format & Palette:** Rendered at `1080×1920` (portrait 9:16, 30 fps) to match the vertical iPhone footage without pillarboxes or cropping faces. Used warm charcoal (`#1C1917`), terracotta sunset (`#E05A3F`), butter gold (`#FBBF24`), and park emerald (`#34D399`) with bundled `Outfit` and `Poppins` typefaces.
- **Selected Cuts & Removed Flubs (14 source clips audited):**
  - Removed director `"Start!"` / `"Start."` cue spikes (`IMG_8296` `0–0.4s`, `IMG_8302` `0.2–0.7s`, `IMG_8305` `0.15–0.25s`, `IMG_8309` `0.1–0.35s`) and camera/footstep pre-roll taps (`IMG_8295`, `IMG_8300`, `IMG_8326`).
  - Removed empty 2-second hallway/bench dead air (`IMG_8296` `0–2.35s`, `IMG_8309` `0–2.15s`) and trailing phone-drop/camera-stop taps (`IMG_8300` after `3.95s`, `IMG_8321` after `3.90s`, `IMG_8305` after `2.35s`).
  - Split `IMG_8324.MOV`: kept only Sachin's clean first half (`0.00–5.85s`) and discarded Shruti's retaken half (`6.20–14.34s`, where `"ver películas y escuchar música"` stumbled and shadows crossed frame at `12.5s`), cutting seamlessly into the clean retake `IMG_8326.MOV` (`0.60–12.35s`).
  - Timed `IMG_8327.MOV` to `0.00–17.90s` with trailing thud attenuation so the ending captures Sachin and Shruti standing up and walking toward camera smiling without the final lens exit frame (`18.5–19.2s`).
- **Audio Mix & Normalization:** Applied high-pass (`85 Hz`), gentle denoise, light dialogue compression, and EBU R128 normalization (`-16 LUFS`) per clip so quieter hallway clips (`-38.8` to `-32.2 dB` raw) match louder outdoor park clips (`-30.6` to `-27.2 dB` raw), underscored by the local instrumental Spanish guitar track (`Vibrant Spanish Music for a Joyful Mood`) ducked dynamically under speech.
- **Alternative Not Taken:** Avoided keeping raw un-trimmed empty walk-ins or overlaying heavy dark blurs around subjects; kept subtitles anchored strictly below seated shoes (`y ≈ 1435–1730px`).

## Measured vs Inspected vs Unchecked
- **Measured (`ffprobe`, `hyperframes check`, `hyperframes audio --json`, `volumedetect`):**
  - Video stream: `h264`, `1080×1920`, `yuv420p` (`bt709` SDR via `--sdr`), `30/1 fps`, `79.000s` (`2370 frames`), `117,433,642` bytes (~`112.0 MB`).
  - Audio stream: `aac`, `48000 Hz`, stereo, integrated `-16.2 LUFS` (short-term max `-14.9 LUFS`), true peak `-1.5 dBTP`, `0` clipped samples, `0` unexpected silence gaps, `mean_volume -18.9 dB`.
  - Pre-render `check` v3 (`9211ee05`): `layout` (`0` errors, `0` warnings), `contrast` (`15/15` passed), `craft` (`0` errors, `0` warnings), `runtime` (`0` errors, `0` warnings), `audio` (`0` errors, `0` warnings).
- **Inspected Visually:** Examined all 14 source 2fps filmstrips, HyperFrames review beat/seam sheets (`review-beats`, `review-phone`, `review-seam-01`..`07`), targeted fix checks (`37.5s`, `39.5s`, `47.8s`), and decoded frames from the final MP4 (`rendered_verify.jpg`, `0.1s`, `23.0s`, `78.0s`).
- **Unheard Audio Note:** Audio loudness, speech word timestamps, and peaks were measured algorithmically (`faster-whisper`, FFmpeg RMS/volumedetect, `hyperframes audio`); final mixed playback was not listened to by ear.

## Weakest Shot & Future Iteration
- `c09_8309` (`24.03–26.97s`) has `~0.20s` empty lighted park court before Sachin and Shruti enter from frame edges; keeping it as an establishing beat works cleanly with the delayed subtitle (`24.42s`), though a faster pre-entered trim (`~2.45s`) would also feel slightly snappier.

## Warnings Kept on Purpose
- `13× nested_media_start_basis_ambiguous` (lint warning, non-error): kept `data-start` on nested sequential `<video>`/`<audio>` clips inside sub-compositions because composition-local starts (`0`, `2.3`, etc.) are intentional in HyperFrames.
- `data-layout-allow-safe-zone` on `.caption-card`: subtitles are intentionally placed in the bottom `y ≈ 1435–1730px` band so they sit cleanly below Sachin and Shruti's seated knees/shoes rather than obscuring their chests or bench dialogue.
