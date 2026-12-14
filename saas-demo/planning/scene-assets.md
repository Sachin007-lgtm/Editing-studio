# Phase 4: Scene Assets & Recording Checklist (`scene-assets.md`)

This document inventories every visual, product footage, and audio asset required to produce the **75-second Veyora Product Demo** in HyperFrames without fabricating any UI or claims.

---

## 1. Existing Assets Found & Verified

| Asset | Location | Status | Notes |
|---|---|---|---|
| **Veyora Transparent Logo** | `saas-demo/assets/images/veyora-logo.png` | ✅ Ready | Copied from `logo/veyora-removebg-preview.png`. |
| **Background Music Bed** | `saas-demo/assets/audio/bgm.mp3` | ✅ Ready | Copied from `Royalty Free Music - Inspirational [Free Download].mp3` (`134.0s`, 48kHz stereo). |
| **Brand Design Tokens** | Verified in `client/src/index.css` | ✅ Ready | Plum (`#7a4a63`–`#432b38`), Amber (`#e08a1e`), Canvas (`#f3f4f7`), Inter + JetBrains Mono. |
| **Voiceover Cue Sheet** | `saas-demo/planning/voiceover-cue-sheet.md` | ✅ Ready | Time-coded narration script ready for user recording. |
| **Final CTA & Domain** | `veyora-ai.me` | ✅ Confirmed | Confirmed by user for Scene 7 end card. |
| **Old Screen Recording** | `saas-demo/assets/recordings/raw-transitops-demo.mp4` | ⚠️ **Outdated / Do Not Use Raw** | Still shows old **"TransitOps"** sidebar, captured at **10 fps** (`1920x882`), has a blue window focus border, and lacks the **Trips Map** and **Driver Mobile App**. |
| **Previous AI Clips** | `Desktop/DEMO Video/*.mp4` | ❌ **Rejected** | Contains garbled AI text (e.g., *"Fool & expences"*, *"Bitling"*). Will not be used. |

---

## 2. Actual Product Recordings (Captured & Verified ✅)

All 7 clean **`30 fps` MP4** product recordings have been captured from the live **Veyora** web and mobile applications (zero source code modified):

1. **`rec-01-login-to-dashboard.mp4`** (`1920x1080`, `22.97s`) — Veyora login route animation, sign-in, populated Dashboard KPIs (`₹35,000`, `Trips completed`, `3 Receipts flagged`), Revenue vs. Fuel chart, and Live Fleet Map (`TR-27CDDBF8 · Dehradun — Hauz Khas`).
2. **`rec-02-trips-dispatch.mp4`** (`1920x1080`, `18.13s`) — Trips Dispatcher live route map (`238.24 km · 3 hr 33 min`), `In Transit` filter, and `+ New trip` dispatch drawer.
3. **`rec-03-compliance-drivers-fleet.mp4`** (`1920x1080`, `16.40s`) — Drivers Roster showing Manoj Tiwari `EXPIRED` license guard toast (`"Blocked — Manoj Tiwari's license is expired, cannot assign trips."`) + Fleet Vehicle Profile (`TS-09-LM-2345`) 5-point Document Compliance (`0/5 DOCS`, `Insurance`, `Permit`, `RC`, `Fitness`, `Pollution`).
4. **`rec-04-fuel-antifraud.mp4`** (`1920x1080`, `12.03s`) — Fuel & Expenses table with `STATUS & ANTI-FRAUD` verification badges (`Approved`, `Under Review`, `Rejected`).
5. **`rec-05-driver-credentials.mp4`** (`1920x1080`, `10.03s`) — `Register New Driver` drawer showing 15-character Indian RTO license validation, RTO category picker, and 1:1 APK credential registration.
6. **`rec-06-mobile-driver-app.mp4`** (`390x844`, `15.23s`) — React Native / Expo Driver App: Driver Dashboard (`TODAY'S ASSIGNMENT`), live active trip (`986.00 kg`, `KA-01-JK-7890`), Operational Telemetry, and `Mark Loaded` delivery checkpoints.
7. **`rec-07-billing-and-roi.mp4`** (`1920x1080`, `16.93s`) — Billing (`₹56,40,990.00 Total Outstanding`), expanded `Receivables Ageing` matrix (`Current`, `1–15`, `16–30`, `31–60`, `60+ days`), customer rail filter (`Sharma logistics`), and Dashboard revenue trend.

---

## 3. Missing Assets & Audio (Decisions Required)

| Item | Needed For | Free / Local Option (Zero Cost) | Paid / External Option (Needs Approval) |
|---|---|---|---|
| **1. Product Screen Recordings** | Scenes 2–6 | Let me start your local `server/` + `client/` + Expo mobile web preview (read-only) and record clean `1920x1080` Playwright videos automatically. | You manually record with OBS Studio and drop files into `saas-demo/assets/recordings/`. |
| **2. Voiceover Narration** | Scenes 1–7 | **Option A:** Free high-quality neural TTS via `edge-tts` (`en-IN-PrabhatNeural` or `en-US-AndrewMultilingualNeural`) OR your own recorded `.wav`/`.mp3` voiceover. | **Option B (Paid):** ElevenLabs API studio voiceover (requires your API key & explicit approval). |
| **3. Background Music Bed** | 75s subtle pulse | YouTube Audio Library / royalty-free corporate tech track provided by you (`.mp3`/`.wav` placed in `saas-demo/assets/audio/`). | Stock audio subscription / HeyGen catalog (requires approval). |
| **4. Sound Effects (SFX)** | Clicks, pops, risers | Free CC0 UI SFX pack / curated local SFX files in `saas-demo/assets/audio/sfx/`. | Paid SFX library. |
| **5. Website URL / CTA Target** | Scene 7 End Card | Confirm exact URL/CTA copy (e.g., `veyora.in` or `Book a Live Demo` — will not invent a domain!). | — |

---

## 4. Questions for You Before Production Begins

1. **Product Recording:** Should I start your local Veyora `server` + `client` (without changing any app code) and record the clean `1920x1080` browser flows + mobile viewport flows automatically via Playwright, or would you like to record and upload them yourself?
2. **Voiceover:** Do you want to provide your own voice recording, use free Microsoft Neural TTS (`edge-tts`), or approve a paid service like ElevenLabs?
3. **Music & SFX:** Do you have a preferred background track (e.g. from YouTube Audio Library) you'd like to drop into `saas-demo/assets/audio/`, or should I source a verified royalty-free track / build cleanly to accept one?
4. **End Card CTA & Domain:** What exact URL or Call-to-Action button text should appear on the final end card (`01:05 – 01:15`)?
