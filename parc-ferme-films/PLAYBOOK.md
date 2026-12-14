# Parc Fermé Films — Channel Playbook

F1 documentaries, built segment by segment in HyperFrames (same pipeline as `rare-car-generator`), then joined.
Skill: [.agents/skills/parc-ferme-films-editor/SKILL.md](../.agents/skills/parc-ferme-films-editor/SKILL.md)

## Brand (from the client brief, 8 Dec 2026 — no separate brand guide yet)
- Colours: ground `#0A0A08`, gold `#FCCE20` (signature), cream `#ECE4CC` (secondary text).
  One accent per story: Mercedes teal `#2FD5C6`, Ferrari red, McLaren papaya, Senna yellow.
- Fonts (files in `assets_shared/fonts/`, loaded with `@font-face`): **Bebas Neue** names/big words/numbers,
  **Barlow / Barlow Condensed** small labels, **EB Garamond italic** quotes (bundled in HyperFrames).
- Feel: film, slow and polished, engineering detail. Not a copy of any reference channel.

## Hard rules (client)
- No shot (photo or video) longer than **5 s**. Hard cuts on `<video>`; no fades on video.
- A photo on screen = photo only. Never video behind a photo.
- No board / pencil / ruler look. No old Rare Car Storys 16 mm frame or dust overlay.
- Every quote → quote card with the exact words + photo of the speaker.
- Every fact/number from a source → article screenshot with the outlet visible and the line highlighted.
- Charts: one point per chart, animated. Info boxes beside/over footage (reference 4).
- 3D: Three.js scenes using the real F1 car model (labelled "Illustrative model · not to scale"). The STL is painted by region with `tools/stl_to_car.py` (Mercedes gloss black, silver nose, teal endplates, carbon wings and floor, rubber and rim) and saved as `assets_shared/models/f1car_data.js` (`window.__PFF_CAR`). Copy it to `<seg>/assets/models/` and add a script tag after three.min.js. Helmets and the gold sidewall rings are added in Three.js. Studio look: a PMREM softbox environment, MeshPhysical clearcoat, a mirrored car under an 88% opaque floor, and a ShadowMaterial catcher. For another team, change the colours in MATS and the teal rules in stl_to_car.py.
- Music bed under VO (refs 1, 2, 4 all carry one, ~12–17 dB under voice). Soft SFX only.

## Frame — **A, Pit-wall HUD** (client switched from C to A, 8 Dec 2026)
- `tools/pff.py` `frame_a(dur, act_index, vertical_text, tags)` (same signature as the old `frame_c`, which is kept):
  gold corner brackets, round PF logo (`brand/pf_logo.png`, copied to `<seg>/assets/images/`) + "PARC FERMÉ FILMS"
  top-left, top-right tag text per shot `(start, end, CODE, text)`, bottom act strip with 7 equal slots where the
  current act fills left to right over the segment. No scene shift. Keep text above y≈940 and below y≈130.
- Act index: 0 cold open · 1 Gamble · 2 Weight · 3 Reset · 4 How · 5 Crown · 6 Ending.
- Brand files: `brand/pf_logo_circle_src.png` (round badge), `brand/pf_wordmark_src.webp` (wordmark).

## Giant-word reveal (`tools/pff_reveal.py`)
- Gold Bebas letters fly in and lock into one huge word; the 3D Mercedes sits in front of it on a transparent canvas
  while the camera orbits. Inspired by a client reference (kinetic type behind a cut-out car); built our own way.
- `reveal(cid, start, dur, WORD, kicker=, sub=, a0=, a1=)` → scene tuple; dur ≤ 5 s. Segments using `Act` pass
  `A.write(FRAME, reveals=[...])`; others append to SCENES and pass `extra_head=REVEAL_HEAD`. Hide the old title (`#tt`)
  under it. Ep 1 uses: GAMBLE, WEIGHT, RESET, POLE, WON, HOW, CROWN, CHAMPION.

## Episode 1 — "How a 20-Year-Old Beat F1's Record Book" (VO `research/master_vo.mp3`, 17:06)
Narrator reads section titles aloud → chapter card at each.
| Segment | Span (s) |
|---|---|
| seg-00-cold-open | 0.00–55.00 |
| seg-01-gamble | 55.00–234.44 |
| seg-02-weight | 234.44–392.13 |
| seg-03-reset | 392.13–812.40 |
| seg-04-how | 812.40–876.20 |
| seg-05-crown | 876.20–972.40 |
| seg-06-ending | 972.40–1026.03 |

## Tools (`tools/`)
- `audio_slicer.py` slice / transcribe (word timestamps) · `cut_clips.py` manifest → 1080p30 clips + review sheet
- `yt_clipper.py search` for sources · `join_segments.py` to stitch.
- Each segment has `build.py` (source of truth for index.html + compositions) and `clips_manifest.json`.
- `pff_act.py` (used by seg-04..06; seg-03 has the same code inline): author with ABSOLUTE times, `@t` tokens in JS,
  clips declared in build.py (it writes the manifest), auto-inserted per scene; `card()` full-frame grid cards with a
  slow push-in; `seq()` rise/out boxes. Hide anything under a card before it appears (lint `content_overlap`).
- Crops for broadcast bugs: F1 films `1742:980:89:100`; F1 race highlights with lap box / name strap / tower
  `1440:810:240:100` (or x 400 when the tower is on the left); cockpit shots with a RADIO box `1280:720:300:150`.

## Credits to put in the YouTube description
- 3D car model: Nimaxo (CGTrader, F1 2026 Release Car, used under the author's licence, credit requested)
- Music: Kevin MacLeod (incompetech.com) — "Impact Lento", "Crossing the Chasm", "Heroic Age", "Long Road Ahead B". Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
- Photos: Wikimedia Commons — Lewis Hamilton (UK Government / Prime Minister's Office, "Prime Minister Keir Starmer meets Sir Lewis Hamilton"), Peter Bonnington ("Peter_Bonnington_2024.jpg"). Check each file page for its exact licence line.
- Footage: Formula 1 / Mercedes-AMG F1 YouTube uploads (licensing is the client's responsibility).
- Article: PlanetF1.com, "Wolff: Russell 'deserves' F1 2026 title favourite status", 7 Feb 2026.

## End screen — up next (every episode)
- Last 8 s after the VO, music only, NO frame chrome (frame A fades out at VO end): left = "Up next on Parc Fermé Films",
  next film title, Like · Share · Subscribe chips popping in, "Only if you enjoyed this one. Thanks for watching."
  Right = 800x450 teaser box (x 1010, y 300) playing a quick montage for the next film: 3 clips + 1 article screenshot
  pushing into its headline, with a gold progress bar under it. Client asked for simple, no-pressure; no YouTube zone.
- Built in seg-06-ending `a6-subscribe`. The ending's bgm was extended (Long Road Ahead B intro, crossfaded, level-matched);
  the old 53.6 s bed is kept as `bgm_vo_only_53s.wav`.

## Client notes 2026-12-09 (apply to every film)
- **Clips must sit inside ONE source shot.** Montage sources cut every 0.6-2 s, so a fixed `src_in` drags in stray
  shots / black flashes ("clips cutting / misaligned"). After writing a manifest run
  `python tools/fix_shots.py --apply` then `python tools/cut_clips.py segments/<seg>/clips_manifest.json --fixed`.
  It writes `shot_fixes.json` (shift in-point / gentle slow-mo <= 0.85x / whole-shot spans >= 1 s / nearest long shot
  within 15 s; strong slow-mo is motion-interpolated). Manifests stay untouched (seg-04..06 regenerate them).
- **Act strip (chapter map) only at act openings** - `frame_a(..., strip=((0.25, 6.5),))` fades it in for the first
  ~6.5 s of each segment, then away. Short dip through black at every act boundary (`dip_in` / `dip_out`).
- **3D car only** on the cold-open comparison and act-opener reveals. Mid-act word reveals use
  `reveal(..., car=False, fade_in=0.25)`.
- **Credits on their own slide** after the VO, before the up-next end screen (seg-06 `a6-credits`, 3.5 s).
- **BGM bed 0.13** (was 0.2); music-only ending lifted +3.7 dB in the bed file.
- **Soft transitions**: `pff.comp()` turns every mid-scene `tl.set(opacity)` into a 0.3 s dissolve (`SOFT`).
- **Colours follow the design system artifact**: teal `#00A19B`, muted `#9A917A`, gold shadow `#4A3300`
  (ground `#0A0A08`, gold `#FCCE20`, cream `#ECE4CC`).

## Cloud rendering (`tools/cloud_render.py`, set up 8–9 Dec 2026)
- GCP project `project-28cf77de-9164-4e53-a79`. Cloud Run CPU quota is **20 vCPU per region** (increase requests get refused
  until the account has billing history), so the same render stack runs in **3 regions** = 60 vCPU:

  | Region | Stack prefix | Deployed by | CLI settings (`HYPERFRAMES_CONFIG_DIR`) |
  |---|---|---|---|
  | us-central1 | `hyperframes` | `hyperframes cloudrun deploy` | default `~/.hyperframes` |
  | asia-south1 | `hf-in` | terraform in `%LOCALAPPDATA%\pff-tools\cloudrun-asia-south1\tf` | `...\cloudrun-asia-south1\cfg` |
  | europe-west1 | `hf-eu` | terraform in `%LOCALAPPDATA%\pff-tools\cloudrun-europe-west1\tf` | `...\cloudrun-europe-west1\cfg` |

  Each: 4 vCPU / 8 Gi per instance, max 5 instances, image
  `asia-south1-docker.pkg.dev/project-28cf77de-9164-4e53-a79/hyperframes/hyperframes-render:20261208222110`.
- Render: `python tools/cloud_render.py -o deliverables/<name>.mp4` (all segments), `--segments ... --no-join`,
  `--plan-only` (show the split + time estimate), `--no-local`, `--regions us-central1`, `--resolution 4k` (cloud only).
  Workers = the 3 regions + **the laptop** (1080p). A time model gives the longest segments out first, each to the worker
  that would finish it soonest; each region renders one segment at a time split into 5 chunks (one per instance).
  Results land in `segments/<seg>/output/`. Estimate for E01 (17 min): **~31 min** vs ~2 h laptop-only.
- Cloud segments upload a **slim staged copy** (`%LOCALAPPDATA%\pff-tools\stage\<seg>`, cached): only files the
  compositions reference, clips re-encoded at CRF 21 (~35% smaller, SSIM > 0.99), WAV → lossless FLAC (~70% smaller).
  The segment folders are never modified. HyperFrames skips re-uploading a staged segment whose content is unchanged.
- Measured: home upload ~3.9 MB/s; each cloud segment has ~3.5 min fixed prep (packing + cloud plan stage + cold start);
  one 4-vCPU instance renders ~1 s of video per 16 s; laptop ~6.6 s per video second.
- **Never** run `hyperframes cloudrun deploy` with another `--region`: it has ONE terraform state and will destroy the
  us-central1 stack (this happened once on 8 Dec). Update an extra region with `terraform apply` in its own `tf` folder
  (vars: project_id, region, project_name=hf-in/hf-eu, image, cpu=4, memory=8Gi, max_instances=5, request_timeout_seconds=3600).
- Windows: HyperFrames calls `gcloud` without a shell → `gcloud.exe` shim (source `tools/bin/gcloud_shim.cs`) lives in
  `%LOCALAPPDATA%\pff-tools\bin` (must be outside the project) and is put first on PATH by the script.
- Outputs stay in each region's bucket (`hyperframes-render-…`, `hf-in-render-…`, `hf-eu-render-…`); buckets are private.
  Chunk scratch files are swept after 7 days.
- Short segments gain little (≈3.5 min fixed prep each); the win is the whole episode at once. Next speed-ups:
  keep media in the bucket + GitHub Actions button; quota increase (refused until billing history, retry ~Jan 2027).

## Episode 2 (e02-rules) build notes — 2026-12-10
- Lives in `episodes/e02-rules/` (segments seg-00…seg-06, `research/`). Style = SLIPSTRM cutting (kinetic lines over
  fast clips) + Winning Formula cards (quote cards, panels, article screenshots, one-point charts). Notes: `research/style_refs/STYLE_NOTES.md`.
- Components: `tools/pff_e2.py` (Act2 absolute-time builder; clips pick in-points from `tools/shots_index.py` so a clip can
  never cross a source cut; `src_in=` hand-picks are checked against the index). VO word timings via `VO(root).at(phrase)`
  (phrases must match transcript tokens exactly, e.g. "anti -racing", "mid -season").
- Crops: race highlights `1360:765:500:120` (clears timing tower + pit graphics), testing films `1680:945:200:110`,
  Ford b-roll `1440:810:240:135`. Always snapshot and look for broadcast graphics (results tables, IN PIT boxes, RACE WINNER).
- Article screenshots: `python tools/grab_article.py jobs.json outdir` (headless Chrome from the puppeteer cache, CDP; finds
  the regex, saves PNG + highlight boxes in `articles.json`). Cards via `article()`; outline on highlights so dark pages read.
- Photos without a free source (Tombazis) → monogram plate placeholder; flag to the client.
