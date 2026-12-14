# Future Scope: Free Parallel Segment Rendering via GitHub Actions

> **Current Active Setup:** GCP Cloud Run (`project-28cf77de-9164-4e53-a79`, `us-central1`, `5` × `4`-vCPU / `8 GiB` instances).  
> **Future Scope:** Use GitHub Actions as a **\$0/lifetime** parallel segment render farm once GCP/AWS credits are exhausted (or to save credits on large 40-minute multi-segment episodes).

---

## Why GitHub Actions Fits Segment-Based Videos (e.g., `@rarecarstorys`)
- **Cost & Limits (GitHub Free):**
  - **Public repositories:** **\$0 forever**, unlimited minutes, `ubuntu-latest` runners with **4 vCPUs + 16 GB RAM + 14 GB SSD**, and up to **20 concurrent jobs** at once (`80` vCPUs total in parallel).
  - **Private repositories:** **2,000 free minutes/month** (smaller `2`-vCPU / `8 GB` default runners, so note `8 GB` hits HyperFrames' `low-memory-mode` unless upgraded/public).
- **Expected Speed (40-min / ~12–15 segment video):**
  - A matrix workflow can render **all 12–15 segments simultaneously** on separate 16 GB runners — roughly **~10–18 minutes** wall-clock for a 40-minute 1080p episode, then download the `.mp4` artifacts and stitch locally via `join_segments.py`.

---

## Caveats & Rules Before Enabling
1. **Visibility:** Unlimited free `4`-vCPU / `16 GB` runners require a **public** repository — never push private API keys, client secrets, `.env` files, or unshared proprietary footage to a public repo.
2. **Disk Cap (14 GB per runner):** Keep each segment's trimmed clips lightweight (already enforced by the segment-by-segment architecture, ~50–300 MB per segment) rather than uploading 40 minutes of raw uncut footage to one job.
3. **Font & Chrome Setup:** Run `npx hyperframes browser ensure` (plus `ffmpeg` via `apt-get` or `setup-ffmpeg`) in the workflow step before `npx hyperframes render --quality delivery`.

---

## Starter Workflow Blueprint (`.github/workflows/render-segments.yml`)

```yaml
name: Render HyperFrames Segments

on:
  workflow_dispatch:
    inputs:
      segments:
        description: 'JSON array of segment folders, e.g. ["seg-00-intro","seg-01-act1"]'
        required: true
        default: '["seg-00-intro"]'

jobs:
  render:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      max-parallel: 16
      matrix:
        segment: ${{ fromJson(github.event.inputs.segments) }}
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-node@v4
        with:
          node-version: '22'

      - name: Install FFmpeg
        run: sudo apt-get update && sudo apt-get install -y ffmpeg

      - name: Ensure HyperFrames Browser
        run: npx --yes hyperframes@0.9.104 browser ensure

      - name: Render ${{ matrix.segment }}
        working-directory: rare-car-generator/segments/${{ matrix.segment }}
        run: |
          npx --yes hyperframes@0.9.104 render --quality delivery -o output/${{ matrix.segment }}.mp4

      - name: Upload Rendered Segment
        uses: actions/upload-artifact@v4
        with:
          name: ${{ matrix.segment }}-mp4
          path: rare-car-generator/segments/${{ matrix.segment }}/output/${{ matrix.segment }}.mp4
          retention-days: 3
```

## Future Next Steps (When Ready to Implement)
1. Create a dedicated public render-only repo (containing only trimmed segment manifests/clips, zero secrets).
2. Add the workflow above (and optionally use `gh run download` + `python rare-car-generator/tools/join_segments.py` locally to auto-fetch and stitch all artifacts).
3. Test on `seg-00-intro` first to benchmark exact runner wall-clock time.
