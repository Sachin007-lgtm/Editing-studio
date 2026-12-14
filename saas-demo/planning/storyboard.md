# Veyora — Detailed Production Storyboard

**Target Format:** `1920x1080` @ `30fps` (MP4 H.264)  
**Total Duration:** `75.0s` (`2,250 frames`)  
**Brand Visual System (Verified from `client/src/index.css`):**
* **Primary Brand Plum:** `#7a4a63` $\rightarrow$ `#5c3a4c` $\rightarrow$ `#432b38`
* **Hero Accent Amber:** `#e08a1e`
* **Workspace Ground:** `#f3f4f7` | **Card Surface:** `#ffffff` | **Ink:** `#2b2530` | **Muted Ink:** `#8a8794`
* **Semantic Status:** Green `#22a06b`, Blue `#2f6fed`, Red `#e0473f`, Teal `#1fa88f`
* **Typography:** `Inter` (Display & UI) + `JetBrains Mono` (Plates, License IDs, Trip Codes, Currency)

---

## Scene 1: The Hook — Operational Friction
* **Timestamps:** `00:00.0 – 00:07.0` (`0 – 210f`)
* **Background:** Warm off-white workspace `#f3f4f7` with subtle grid lines (`#eceaef`) shifting rapidly into deep plum `#432b38` at `00:05.5`.
* **Visual Assets:** Animated chaos fragments (styled Excel grid snippet, WhatsApp unread badges `14 unread`, red `EXPIRED PERMIT` stamp, `DOUBLE BOOKED` warning pill).
* **Actual Product Footage Required:** None (custom HyperFrames kinetic motion graphics matching Veyora typography/palette).
* **Camera Movement & Zoom:** Tight handheld-style snap cuts between 3 chaos beats (`0.0s`, `1.8s`, `3.6s`), then a rapid z-pull collapse at `5.2s` into a clean center focal point.
* **Text Overlays:**
  * `0.4s – 2.2s`: `WhatsApp threads.`
  * `2.2s – 4.0s`: `Broken spreadsheets.`
  * `4.0s – 5.5s`: `Missed permits.`
  * `5.5s – 7.0s`: `One mistake stalls your fleet.` (Inter Bold 64px, `#ffffff` with `#e08a1e` highlight on `stalls`)
* **Transitions:** Sharp whip/scale-collapse transition into the Veyora Login Route curve (`06.8s – 07.2s`).
* **Voiceover:** *"Still running a commercial fleet on WhatsApp threads, spreadsheets, and guesswork? One missed permit or double-booked truck stalls your entire route."*
* **Sound Effects:** Subtle notification pops (`0.5s`, `1.2s`), paper/sheet shuffle (`2.3s`), muted low thud (`4.2s`), crisp riser into beat drop (`6.5s – 7.0s`).

---

## Scene 2: Product Introduction — Command Central
* **Timestamps:** `00:07.0 – 00:16.0` (`210 – 480f`)
* **Background:** Veyora plum gradient `#7a4a63` $\rightarrow$ `#432b38` frame expanding into clean light workspace `#f3f4f7`.
* **Visual Assets:** `veyora-logo.png`, animated SVG route curve from `LoginPage.jsx`.
* **Actual Product Footage Required:** `rec-01-login-to-dashboard.mp4` — Sign-in screen (`Veyora` branding) signing in $\rightarrow$ landing cleanly on **Dashboard (`/`)** showing greeting banner (`"Good morning, Sachin"`), 4 KPI sparkline cards (`Revenue`, `Fuel expense`, `Trips completed`, `Distance covered`), and comparison chart.
* **Camera Movement & Zoom:** Starts full-frame on Login route graphic (`7.0s – 9.5s`), smoothly pushes `1.12x` into the KPI strip (`11.0s – 14.0s`), then pans down slightly toward the Live Fleet Map card (`14.0s – 16.0s`).
* **Text Overlays:**
  * `7.5s – 10.5s`: `Veyora` + `Smart Transport Operations` (lower-left clean pill, no dimmed overlay)
  * `11.5s – 15.5s`: Callout tag: `5 Focused Modules · Zero Hardware Required`
* **Transitions:** Cursor clicks `+ New trip` amber CTA or `Trips` nav item (`15.6s`), driving an object-morph slide into Scene 3.
* **Voiceover:** *"Meet Veyora — the smart transport operations platform built to run your entire fleet from one unified console. Zero GPS hardware required to start."*
* **Sound Effects:** Upbeat minimal synth/percussive music bed enters strong at `7.0s`; crisp UI click (`10.2s`), soft pop on KPI cards (`12.0s`), cursor click (`15.6s`).

---

## Scene 3: Feature 1 — Conflict-Free Intelligent Dispatch & Live Map
* **Timestamps:** `00:16.0 – 00:30.0` (`480 – 900f`)
* **Background:** `#f3f4f7` elevated browser stage with soft ambient drop shadow (`0 24px 60px rgba(67,43,56,0.18)`).
* **Visual Assets:** Animated cursor (`4–7%` frame scale), stage indicator pills (`Draft → Planned → Assigned → Dispatched`), animated highlight ring around map polyline & dispatch lock icon.
* **Actual Product Footage Required:** `rec-02-trips-dispatch.mp4` — **Trips (`/trips`)** screen showing route creation/assignment (`MH-01-AB-1234`, `Gandhinagar Depot` $\rightarrow$ `Delhi Cantonment`), route polyline rendering on the map, advancing lifecycle status to `Dispatched`, and hovering/showing `On trip 🔒` schedule lock protection.
* **Camera Movement & Zoom:** Wide establishment (`16.0s – 18.5s`) $\rightarrow$ smooth `1.45x` punch-in onto the dispatch form & validation fields (`18.5s – 24.0s`) $\rightarrow$ pan right `1.35x` onto the live map route polyline & telemetry badge (`24.0s – 28.5s`) $\rightarrow$ pull back (`28.5s – 30.0s`).
* **Text Overlays:**
  * `17.0s – 21.0s`: `Conflict-Free Dispatch` (top-right floating slate card `#2b2530`)
  * `21.5s – 25.5s`: Animated progress pill: `Draft → Planned → Assigned → Dispatched`
  * `26.0s – 29.5s`: Callout badge: `Vehicle Lock Active · No Double-Booking`
* **Transitions:** Clicking `Drivers` in the plum sidebar wipes smoothly right-to-left (`29.7s – 30.2s`).
* **Voiceover:** *"Plan and dispatch trips in seconds on an interactive route map. Veyora automatically enforces cargo capacity, prevents double-booking, and locks vehicles while they’re in transit."*
* **Sound Effects:** Whoosh on sidebar cut (`16.0s`), soft key ticks as route details select (`19.5s`), crisp toggle click on `Dispatched` (`23.8s`), subtle radar ping on map polyline (`25.5s`).

---

## Scene 4: Feature 2 — Automated Compliance & Anti-Fraud Control
* **Timestamps:** `00:30.0 – 00:42.0` (`900 – 1260f`)
* **Background:** `#f3f4f7` browser stage transitioning smoothly to split-focus inspection cards.
* **Visual Assets:** Pulsing red border callout around `EXPIRED` license tag, clean compliance badge bar (`RC`, `Insurance`, `Fitness`, `Permit`, `Pollution`), and anti-fraud approval badge highlight.
* **Actual Product Footage Required:**
  1. `rec-03-compliance-drivers-fleet.mp4` — **Drivers (`/drivers`)** roster showing `EXPIRED` license badge & blocked dispatch toast, followed by **Fleet (`/vehicles/:id`)** Vehicle Document Compliance panel (`0/5` or uploaded documents: Insurance, Permit, RC, Fitness, Pollution).
  2. `rec-04-fuel-antifraud.mp4` — **Fuel & Expenses (`/fuel`)** showing receipt status & anti-fraud approval (`Approved` / `Under Review`).
* **Camera Movement & Zoom:** `1.5x` zoom onto driver row (`Manoj Tiwari` — `DL-08-2018-0000431` + red `EXPIRED` pill) at `31.0s – 35.0s`; slide-cut (`35.0s`) to Vehicle Document Compliance pills (`35.0s – 38.5s`), quick snap to Fuel anti-fraud table (`38.5s – 42.0s`).
* **Text Overlays:**
  * `31.5s – 35.0s`: Red callout chip: `Expired License → Assignment Blocked`
  * `35.5s – 38.5s`: `5-Point Vehicle Compliance Alerts`
  * `39.0s – 41.8s`: `Verified Fuel & Expense Audits`
* **Transitions:** Card expansion from Driver row (`App Access: PENDING 1ST LOGIN`) morphs directly into a clean smartphone bezel for Scene 5 (`41.6s – 42.2s`).
* **Voiceover:** *"Never risk a roadside penalty again. Expired driver licenses are blocked automatically at dispatch, while vehicle documents and fuel receipts stay verified and audit-ready."*
* **Sound Effects:** Crisp warning chime (subtle, not harsh) when `EXPIRED` blocks (`32.8s`), positive pop checks as compliance badges highlight (`36.2s`), smooth swipe transition (`41.8s`).

---

## Scene 5: Feature 3 — Closed-Loop Driver Mobile App
* **Timestamps:** `00:42.0 – 00:54.0` (`1260 – 1620f`)
* **Background:** Signature dark plum studio gradient `#432b38` with subtle radial warm amber highlight (`#e08a1e` at 15% opacity) behind a sharp mobile device frame beside the manager credential card.
* **Visual Assets:** Clean 2D Android phone frame (no heavy 3D tilt), animated connection arc showing `Manager Web` $\longleftrightarrow$ `Driver APK` sync + offline dead-zone buffer indicator (`Sync Batch`).
* **Actual Product Footage Required:**
  1. `rec-05-driver-credentials.mp4` — Manager generating/viewing one-time driver credentials modal on **Drivers (`/drivers`)**.
  2. `rec-06-mobile-driver-app.mp4` — **Driver Mobile App (`mobile/`)** screens: Driver Login (`Phone + Language Toggle`) $\rightarrow$ Dashboard (`Today's Assignment`) $\rightarrow$ Active Trip Detail (`Live GPS Tracking` + `Start / Complete Trip` milestone & breakdown report).
* **Camera Movement & Zoom:** Split-stage framing (`42.0s – 46.0s`: credential modal left, phone frame right) $\rightarrow$ `1.25x` push into the phone screen as the driver opens their assigned trip and taps status update (`46.0s – 54.0s`).
* **Text Overlays:**
  * `43.0s – 46.5s`: `Auto-Provisioned 1:1 APK Login`
  * `47.5s – 50.5s`: `Live Driver GPS Tracking`
  * `51.0s – 53.8s`: `Offline Dead-Zone Batch Sync`
* **Transitions:** Phone `Complete Trip` action triggers an upward pulse morphing back into the web Billing view (`53.7s – 54.2s`).
* **Voiceover:** *"Your drivers don’t need separate logins or training. Register a driver, hand over their one-time APK credentials, and get live GPS tracking—even recovering offline dead zones."*
* **Sound Effects:** Credential pop (`43.8s`), mobile tap sound (`48.0s`), subtle sync confirmation tone (`52.5s`).

---

## Scene 6: Value Delivered — Automated Billing & Cashflow Visibility
* **Timestamps:** `00:54.0 – 01:05.0` (`1620 – 1950f`)
* **Background:** Crisp `#f3f4f7` workspace stage returning full-frame.
* **Visual Assets:** Highlight glow on `Total Outstanding ₹28,13,152.00`, animated line highlight on `INV-0004` (`Sharma logistics`), and Dashboard `Revenue this month vs last month` chart.
* **Actual Product Footage Required:** `rec-07-billing-and-roi.mp4` — **Billing (`/billing`)** showing Receivables Ageing accordion, status pills (`PAID`, `PARTIALLY PAID`, `UNPAID`), and clicking back to **Dashboard (`/`)** Revenue comparison chart.
* **Camera Movement & Zoom:** Smooth `1.3x` zoom across the Receivables Ageing and `PAID` / `UNPAID` status columns (`54.5s – 60.0s`), zooming out smoothly across the Dashboard Revenue line chart (`60.0s – 65.0s`).
* **Text Overlays:**
  * `55.0s – 59.5s`: `Completed Trips → Customer Statements`
  * `60.0s – 64.5s`: `Receivables Ageing · Real-Time Margin`
* **Transitions:** Dashboard card scales down cleanly into the Veyora route emblem on the dark plum finale stage (`64.6s – 65.2s`).
* **Voiceover:** *"Every completed delivery flows straight into customer statements and receivables ageing—turning daily fleet miles into clear, trackable cashflow."*
* **Sound Effects:** Cashflow/ledger tick (`56.5s`), music bed builds smoothly toward climax (`62.0s – 65.0s`).

---

## Scene 7: Call to Action — Brand Finale
* **Timestamps:** `01:05.0 – 01:15.0` (`1950 – 2250f`)
* **Background:** Rich Veyora deep plum radial stage (`#5c3a4c` center fading to `#2b1b24` edges — avoids H.264 banding).
* **Visual Assets:** `veyora-logo.png` (high-res), animated dashed-to-solid amber route line (`#e08a1e`), clean CTA button (`Book a Live Demo`), cursor click ripple at `71.0s`.
* **Actual Product Footage Required:** None (clean vector/HTML brand finale).
* **Camera Movement & Zoom:** Slow, authoritative `1.04x` gentle push-in across the held lockup (`67.0s – 75.0s`).
* **Text Overlays:**
  * `66.0s – 75.0s`: **Veyora** (76px Inter Bold, `#ffffff`)
  * `67.2s – 75.0s`: `Smart Transport Operations Platform` (28px Inter Medium, `#e0d0d8`)
  * `69.0s – 75.0s`: Amber CTA button `Book a Live Demo` (`#e08a1e` fill, `#ffffff` bold text) + `veyora-ai.me · Web Console & Android Driver APK` sub-caption
* **Transitions:** Music fades smoothly on bar line (`73.5s – 75.0s`), hold final frame cleanly to `75.0s`.
* **Voiceover:** *"Stop chasing spreadsheets and stalled trucks. Dispatch smarter and keep every route moving with Veyora. Book your live demo today."*
* **Sound Effects:** Riser into confident bass/chime impact as Veyora mark lands (`66.0s`), cursor click on CTA (`71.0s`), smooth musical outro fade (`73.5s – 75.0s`).
