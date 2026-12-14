GOAL:    Fleet owners and dispatchers see how Veyora replaces WhatsApp friction, broken spreadsheets, and unbilled miles with real-time route dispatch, automated compliance locks, 1:1 Driver APK sync, and instant billing — driving live demo bookings at veyora-ai.me.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps
TIME:    72.50s x 30 fps = 2,175 frames; 120 BPM (0.500s / 15 frames per beat, 2.0s / 60 frames per bar); voiceover_48k.wav + downbeat bgm_48k.wav + 30 frame-aligned UI/Foley SFX on track 4.
LOOK:    Alternating studio worlds inspired by Supahub & Seeklab: airy light workspace #f7f6fa with subtle plum hairline dots vs deep plum radial stage #432b38 -> #2b1b24 edge; crisp 1:1 uncropped 1600x900 UI frames (top: 64px, left: 160px) with 18px radius and 0 24px 60px rgba(43,27,36,0.16) shadow; hero amber #e08a1e / #f5a623; green #22a06b, red #e0473f; Inter 800/700 + JetBrains Mono 600.
OBJECTS: Real Veyora Web UI at full legible 1600x900 (Dashboard, Trips Dispatcher, Drivers Roster, Vehicle Profile TS-09-LM-2345, Fuel & Expenses, Register Driver, Billing Receivables Ageing), upright 2D Android device stage running real Driver Mobile App, floating frosted-glass telemetry/feature cards, dashed connector rules, and 56px vector cursor.
MOTION:  Zero slow UI zoom creeps. Word-by-word blur crossfades (blur 5px->0 + opacity #b9b3c4->ink over 0.14s, 55ms stagger) settling dead still; gentle 24-36px expo.out / power4.out card entries; rhythmic light<->plum world contrast switches; fast 0.25-0.35s shared-axis / blur swaps aligned strictly to voiceover_48k.wav phrase timestamps.
SHOTS:
  01 (0.00-9.60s)   Hook — Word-by-word headline + 3 orbiting friction pills (WhatsApp, Sheets, Guesswork) -> plum color flood "One mistake stalls your entire route."
  02 (9.60-19.35s)  Intro — "Meet Veyora" logo lockup -> full 1600x900 live populated Dashboard ("Zero GPS Hardware Required" margin badge)
  03 (19.35-29.70s) Feature 1 — Trips Dispatcher pre-loaded map + status rail -> blur-swap to Create New Trip capacity/driver lock drawer
  04 (29.70-40.00s) Feature 2 — Plum typographic bridge ("Zero roadside penalties") -> Drivers EXPIRED block -> Vehicle Docs -> Fuel Anti-Fraud (exact phrase lock)
  05 (40.00-51.05s) Feature 3 — Register Driver 1:1 APK drawer -> Deep plum dual stage with Seeklab stacked feature cards synced to Live GPS & Offline Dead-Zone Sync + upright Driver APK
  06 (51.05-59.65s) Value — Billing Receivables Ageing (uncropped) -> shared-axis swap to Dashboard Revenue vs Fuel chart on "clear, trackable cashflow"
  07 (59.65-72.50s) Finale — Word crossfade ("Stop chasing spreadsheets" / "Dispatch smarter") + amber route stroke -> Veyora lockup & veyora-ai.me CTA + tactile click at 68.32s, clean hold to 72.50s
BANNED:  Slow continuous UI zoom-in creeps (scale 1.0->1.18); neon/particles; 3D UI tilts; invented buttons/screens; corner-docked logos; text overlapping app buttons/tables; static holds >3s; un-synced SFX.
QA:      Run strict hyperframes check, snapshot --review + key boundary stills across all phrase transitions, verify audio -16 to -14 LUFS & peak-aligned SFX, inspect decoded MP4 frames.
