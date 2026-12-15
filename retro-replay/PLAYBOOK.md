# Retro Replay: playbook

Nostalgia channel (retro American cars and everyday life). House reference: Weird History Food, "How Did Little Caesar's Become a Big Big Pizza Chain?" for structure and pace; "The Delicious History of TV Dinners" for stills; RetroDaze for vintage ads.

## Rules from the client
- Acts, and every act opens on the same full-screen title card design.
- Photos always move and always match the line being spoken. Clips are short and on topic.
- Copyright-free music only. Nothing is rendered until the client has approved the HyperFrames preview.

## Look
- Red `#cd3726`, mustard `#f2b73f`, cream `#f6e9cf`, petrol `#0f4c50`, ink `#1c1512`. Besley (slab) + Barlow Condensed.
- 4:3 footage sits full height over the petrol wagon pattern. 16:9 fills the frame. Portrait photos are framed prints on paper.
- Title card: red paper, black-and-white sticker cut-out left, three stripes, mustard title right. The title must clear the cut-out.
- Numbered label = feature introduced. Rubber stamp = its legal fate. Corner ribbon = year. Small credit top right on every source.

## Make an episode
The full how-to is the skill `.agents/skills/retro-replay-editor/SKILL.md`. In short:
1. `python tools/new_episode.py e02-short-name "Video Title" --vo <voiceover.mp3> --brief <brief.docx>` makes the folder from `tools/templates/` and makes it the current episode (`python tools/ep.py <name>` switches; any tool takes `--ep <name>`).
2. Transcribe + `tools/align_brief.py` -> `research/scenes.json`; `tools/fetch_sources.py` for footage; `photo_hunt.py` / `photo_fetch.py` for photos.
3. `edit.py`: `ACTS`, `CARDS`, `TITLE`, and the shot list `E`. Episode-only graphics in `gfx.py`, cut-out outlines in `cutouts.py`.
4. `python tools/build.py --plan`, then `python tools/build.py`; `python tools/proof.py seg-03` for contact sheets; `python tools/new_episode.py --previews` for preview servers.
5. E01 previews: `retro-e01-full` (port 3200), acts on 3201 to 3208.

## Learned on E01
- Clips must stay inside one source shot; `fit()` does this and slows a short shot to 0.55x at most.
- Overlay ids start with `o` (`on`, `os`...) so they never collide with ids inside a drawn graphic.
- Never put an "ILLEGAL" stamp on footage showing the correct, legal way.
- Graphics headings need a source line whenever they show a statistic.
- Title-card cut-outs are traced by hand in `tools/trace_cut.py`; automatic background removal fails on cars.

## Rights
- Music: Kevin MacLeod, CC BY 4.0. The credit must stay in the credits slide and go in the description.
- No end screen until the client gives the channel name and next video: end the last act with `("end", 10)` (credits only).
- Photos: Wikimedia Commons, credited on screen and in the end card.
- Period ads and news clips come from YouTube uploads. They are credited, but not licensed.

## Render (only after approval)
From `parc-ferme-films/`: `python tools/aws_render.py --root ../retro-replay/episodes/<ep> -o ../retro-replay/deliverables/<name>.mp4`
(laptop + AWS Lambda, joins by itself). Add `--plan-only` first to see the split. 4K: add `--resolution 4k` (all acts on AWS, about 35 min for E01). Google Cloud is closed.
