---
name: retro-replay-editor
description: Build Retro Replay videos (nostalgia channel about retro American cars and everyday life; Weird History style) in HyperFrames from a voiceover and an editor brief - red/mustard/cream/petrol paper look, Besley + Barlow Condensed, act title cards with a B&W sticker cut-out, period YouTube clips kept inside one source shot, moving Wikimedia photos, drawn charts, numbered labels, verdict stamps, Kevin MacLeod music, credits; preview first, then render on PC + AWS (1080p or 4K). Use whenever the user gives a Retro Replay script, brief or voiceover, or asks to start, build, change, preview or render an episode in retro-replay/.
---

# Retro Replay editor

Everything lives in `retro-replay/`. Read `retro-replay/PLAYBOOK.md` too (look, client rules, rights).
Episode 1 (`episodes/e01-illegal-80s`, "20 Car Features From The 1980s That Are ILLEGAL Now") is the finished,
client-approved reference: copy its patterns from `edit.py`, `gfx.py`-style graphics in `tools/graphics.py`, and `cutouts.py`.

## Client rules (never break)
- The film is split into acts; every act opens on the same full-screen title card design.
- Photos always move and always match the line being spoken. Clips are short (about 1-5 s) and on topic.
- Copyright-free music only: the Kevin MacLeod tracks in `assets_shared/music` (CC BY 4.0, credit on screen and in the description).
- Build a HyperFrames preview and show it. Render nothing until the user says it is approved.
- No end screen ("Watch next" slots) until the client gives the channel name and next video: end acts with `("end", 10)` = credits only.
  (`("end", 18)` adds an 8 s end screen with a "Retro Replay" wordmark before the credits.)

## Kit
| Path | What |
|---|---|
| `tools/ep.py` | Which episode the tools act on: `--ep e02` on any tool, or `python tools/ep.py e02` once (writes `episodes/CURRENT`) |
| `tools/new_episode.py` | Starts an episode folder from `tools/templates/` (edit.py, gfx.py, cutouts.py) + preview server in `.claude/launch.json` |
| `tools/build.py` | edit.py -> HyperFrames projects `segments/<act>/` and `full/`. Never renders |
| `tools/graphics.py` | Shared drawn graphics + helpers (bg, head, svg, txt, _bars, car shapes, countdown grid, comments, subscribe) |
| `tools/proof.py` | Contact sheets of an act from HyperFrames snapshots (`proof/`) |
| `tools/fetch_sources.py` | Downloads `research/sources/all.txt` (key youtube_id) + credits + shot index |
| `tools/media_search.py`, `yt_clipper.py search` | Find footage (YouTube, Internet Archive, Commons) |
| `tools/photo_hunt.py` -> `photo_fetch.py` | Commons search sheets -> picked photos at <=1920 px + `credits.json` |
| `tools/shot_sheets.py` | Contact sheets of clean shots in a source, to pick in-points |
| `tools/trace_cut.py` | Title-card cut-outs from hand-traced outlines in the episode's `cutouts.py` -> `brand/card/` |
| `tools/textures.py` | Paper textures + wagon border pattern (`brand/tex/`), already made |
| `brand/` | `tex/` paper grounds, `card/` cut-outs (reusable: squire2, squire3, c46, dummy4, caprice2, dice1, carb0, waywagon7), `cut/` matte sources |
| `assets_shared/` | fonts (Besley, Barlow Condensed), gsap, music, sfx (whoosh, stamp, pop) |
| `cut_clips.py`, `fix_shots.py` | Old Parc Fermé-style manifest tools; build.py replaced them. Not needed |

## Make an episode
Run tools from `retro-replay/`. HyperFrames CLI: `node "$env:USERPROFILE\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs" <cmd>`.
1. `python tools/new_episode.py e02-short-name "Video Title" --vo <voiceover.mp3> --brief <editor_brief.docx> --acts 7`
2. `python tools/audio_slicer.py transcribe episodes/<ep>/research/master_vo.mp3 --out episodes/<ep>/research/master_transcript.json`
   then `python tools/align_brief.py episodes/<ep>` -> `research/scenes.json` (scene no., VO text, visual note, word times).
   The brief must have lines "Scene N", "VO (...): text", "Visual (...): note". Check every scene matched (hit near 1.0).
3. In `edit.py` set `ACTS` (scene ranges per act, music per act), `CARDS` (act titles; the title must clear the cut-out), `TITLE`.
4. Footage: search, put `key youtube_id` lines in `research/sources/all.txt`, run `python tools/fetch_sources.py`.
   Pick in-points with `python tools/shot_sheets.py episodes/<ep>/research/sheets/<name> key[:max] ...`.
   Avoid burned-in captions and watermarks; crop sprocket holes / TV frames with `MANUAL_CROP` in edit.py.
5. Photos: `research/photos/queries.txt` (`key: search`), `python tools/photo_hunt.py .../queries.txt`, look at the sheets,
   `python tools/photo_fetch.py episodes/<ep>/research/photos key:2,3 ...`. Only Commons/PD with a known licence.
6. Write `E` in edit.py: one entry per scene. `V(source, sec)`, `P(photo, move)`, `G(graphic)`, `C()`; `at="word"` puts the cut on
   that narrated word. Overlays: `num=(n,"NAME")` new feature, `st=("BANNED","detail")` its legal fate, `yr="1985"`, `lab=(...)`.
   Episode-only graphics go in `episodes/<ep>/gfx.py` as `g_<name>(x)`; a statistic needs `src("Source: ...")`.
   List videos: fill `NAMES` + `THUMBS` for the countdown grid (`G("grid")`, `G("tally20")`).
7. New title-card cut-outs: trace the outline in `cutouts.py` (30-60 points on a gridded copy, 1200 px wide coords),
   `python tools/trace_cut.py <name>`. Automatic background removal fails on cars.
8. `python tools/build.py --plan` (too short / too long / over-slowed shots), fix, then `python tools/build.py`.
   `python tools/build.py seg-03` rebuilds one act + nothing else; add `full` to rebuild the whole film too.
9. `check` every act (0 errors), `python tools/proof.py seg-03` and look at every sheet; fix and rebuild.
10. `python tools/new_episode.py --previews` adds the act preview servers; open them with the preview tools and show the user.

## Render (only after approval) - PC + AWS, never Google Cloud
From `parc-ferme-films/`:
`python tools/aws_render.py --root ../retro-replay/episodes/<ep> -o ../retro-replay/deliverables/<NAME>.mp4` (1080p; laptop + Lambda)
`... --resolution 4k -o ../retro-replay/deliverables/<NAME>-4K.mp4` (4K, all acts on AWS, ~35 min for 17 min of film).
Add `--plan-only` first. Confirm within ~2 min that the first act shows RUNNING in Step Functions (region ap-southeast-2).
Then check the file: duration, resolution, `ebur128` about -16 LUFS, `blackdetect`, frames at the charts, cards and ending.

## Learned on E01
- Clips must stay inside one source shot; `fit()` does it and slows a short shot to 0.55x at most - `--plan` lists those.
- Never put an "ILLEGAL" stamp on footage that shows the correct, legal way ("REQUIRED" instead).
- Overlay ids start with `o`, graphic ids with `x.i`, so they never collide.
- Graphics with occluded-by-design text need `data-layout-allow-occlusion` or `check` fails.
- 4:3 footage sits full height on the petrol wagon border; 16:9 fills the frame (`full=1` forces it).
- Facts on screen must come from the script or a cited source. YouTube clips are credited, not licensed (client's risk).
