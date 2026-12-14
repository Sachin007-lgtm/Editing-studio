"""Builds seg-00-cold-open (Parc Ferme Films, 'How a 20-Year-Old Beat F1's Record Book').
Source of truth for index.html + compositions/*.html. Re-run after edits:  python build.py
Times are seconds. Global word cues come from assets/transcript.json; each scene uses local time = global - scene start.
Rules: video shots <= 5 s, hard cuts on <video> (no fades), text rises at word_start - 0.04 s, photo never over video."""
from pathlib import Path

ROOT = Path(__file__).parent
DUR = 55.0
# frame: C (telemetry rail), shared in tools/pff.py

FONTS = """
@font-face { font-family: "Bebas Neue"; src: url('assets/fonts/BebasNeue-Regular.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 400; src: url('assets/fonts/Barlow-Regular.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 500; src: url('assets/fonts/Barlow-Medium.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 600; src: url('assets/fonts/Barlow-SemiBold.ttf'); }
@font-face { font-family: "Barlow"; font-weight: 700; src: url('assets/fonts/Barlow-Bold.ttf'); }
@font-face { font-family: "Barlow Condensed"; font-weight: 600; src: url('assets/fonts/BarlowCondensed-SemiBold.ttf'); }
"""

BASE = """
* { margin:0; padding:0; box-sizing:border-box; }
#root { position:relative; width:1920px; height:1080px; overflow:hidden; background:#0A0A08; color:#ECE4CC; font-family:"Barlow", sans-serif; }
.full { position:absolute; left:0; top:0; width:1920px; height:1080px; object-fit:cover; }
.bebas { font-family:"Bebas Neue", sans-serif; font-weight:400; line-height:.9; letter-spacing:.01em; }
.lab { font-family:"Barlow Condensed", sans-serif; font-weight:600; text-transform:uppercase; letter-spacing:.26em; }
.quote { font-family:"EB Garamond", serif; font-style:italic; font-weight:400; }
.gold { color:#FCCE20; } .teal { color:#00A19B; }
.ov { position:absolute; inset:0; pointer-events:none; }
/* lower-left strap, sits inside the 2.39:1 band (y 138..942) */
.strap { position:absolute; left:96px; bottom:178px; display:flex; align-items:stretch; opacity:0; }
.strap .bar { width:6px; background:#FCCE20; margin-right:20px; }
.strap .t1 { font-family:"Bebas Neue"; font-size:64px; line-height:.95; color:#ECE4CC; }
.strap .t2 { font-family:"Barlow Condensed"; font-weight:600; font-size:28px; letter-spacing:.24em; color:#FCCE20; text-transform:uppercase; margin-top:6px; }
.scrim { position:absolute; left:0; right:0; bottom:138px; height:380px; background:linear-gradient(to top, rgba(10,10,8,.82), rgba(10,10,8,0)); }
.scrim-l { position:absolute; left:0; top:0; bottom:0; width:980px; background:linear-gradient(to right, rgba(10,10,8,.86), rgba(10,10,8,0)); }
.scrim-r { position:absolute; right:0; top:0; bottom:0; width:900px; background:linear-gradient(to left, rgba(10,10,8,.88), rgba(10,10,8,0)); }
"""


def comp(cid, css, body, js, dur):
    return f"""<template data-composition-id="{cid}" data-width="1920" data-height="1080">
<style>{FONTS}{BASE}{css}</style>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080" data-duration="{dur}">
{body}
</div>
<script>
  (function () {{
  const tl = gsap.timeline({{ paused: true }});
  const rise = (sel, at, y = 44, d = 0.42) => tl.fromTo(sel, {{ opacity: 0, y }}, {{ opacity: 1, y: 0, duration: d, ease: "power3.out" }}, at);
  const out = (sel, at, d = 0.3) => tl.to(sel, {{ opacity: 0, y: -12, duration: d, ease: "power2.inOut" }}, at);
{js}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["{cid}"] = tl;
  }})();
</script>
</template>
"""


def vid(vid_id, src, start, dur, z):
    return f'<video id="{vid_id}" class="clip full" src="assets/clips/{src}.mp4" data-start="{start}" data-duration="{dur}" muted playsinline preload="auto" style="z-index:{z};"></video>'


def strap(sid, t1, t2):
    return f'<div id="{sid}" class="strap"><div class="bar"></div><div><div class="t1">{t1}</div><div class="t2">{t2}</div></div></div>'


SCENES = []

# ---------------------------------------------------------------- s01 hook 0.00-12.10
SCENES.append(("s01-hook", 0.0, 12.10, "", f"""
{vid("v-c01", "c01_merc_car", 0, 2.80, 1)}
{vid("v-c02", "c02_russell_aus", 2.80, 1.80, 2)}
{vid("v-c03", "c03_kimi_arms", 4.60, 3.10, 3)}
{vid("v-c04", "c04_kimi_cockpit", 7.70, 4.40, 4)}
<div class="ov" style="z-index:10;"><div class="scrim"></div>
{strap("st-car", "THE FASTEST CAR", "Mercedes · 2026")}
{strap("st-mate", "SAME CAR. SAME TEAM.", "Two drivers · one seat each")}
{strap("st-champ", "ONE WORLD CHAMPION", "2026 Drivers' title")}
{strap("st-kimi", "ANDREA KIMI ANTONELLI", "The teenager almost nobody picked")}
</div>""", """
  rise("#st-car", 0.98); out("#st-car", 2.55);
  rise("#st-mate", 2.80); out("#st-mate", 4.40);
  rise("#st-champ", 5.86); out("#st-champ", 7.50);
  rise("#st-kimi", 8.32); out("#st-kimi", 11.80);
"""))

# ---------------------------------------------------------------- s02 mexico 12.10-25.00 (local)
S2_CSS = """
.title { position:absolute; left:96px; top:620px; opacity:0; }
.box { position:absolute; right:96px; top:250px; width:430px; background:rgba(10,10,8,.86); border-top:3px solid #FCCE20; padding:26px 30px 18px; opacity:0; }
.row { display:flex; justify-content:space-between; align-items:baseline; border-bottom:1px solid rgba(236,228,204,.16); padding:14px 0; opacity:0; }
.row .k { font-family:"Barlow Condensed"; font-weight:600; font-size:28px; letter-spacing:.24em; color:rgba(236,228,204,.7); }
.row .v { font-family:"Bebas Neue"; font-size:72px; line-height:.9; color:#ECE4CC; }
.row.hi .v { color:#FCCE20; font-size:110px; }
.rec { position:absolute; left:96px; top:236px; width:620px; background:rgba(10,10,8,.9); border-left:6px solid #FCCE20; padding:30px 36px 32px; opacity:0; }
"""
SCENES.append(("s02-mexico", 12.10, 12.90, S2_CSS, f"""
{vid("v-c05", "c05_mex_aerial", 0, 2.90, 1)}
{vid("v-c06", "c06_mex_grid", 2.90, 2.65, 2)}
{vid("v-c07", "c07_mex_corner", 5.55, 2.95, 3)}
{vid("v-c08", "c08_vettel_face", 8.50, 4.40, 4)}
<div class="ov" style="z-index:10;">
  <div id="t-scrim" class="scrim" style="opacity:0;"></div>
  <div id="t-mex" class="title">
    <div class="lab gold" style="font-size:22px; margin-bottom:10px;">Autódromo Hermanos Rodríguez</div>
    <div class="bebas" style="font-size:180px;">MEXICO CITY</div>
  </div>
  <div id="bx" class="box">
    <div class="lab" style="font-size:26px; color:#FCCE20; margin-bottom:6px;">Title decider</div>
    <div id="r1" class="row"><div class="k">AGE</div><div class="v">20</div></div>
    <div id="r2" class="row"><div class="k">GRID</div><div class="v">P4</div></div>
    <div id="r3" class="row hi"><div class="k">NEEDS</div><div class="v">P9</div></div>
  </div>
  <div id="rec" class="rec">
    <div class="lab gold" style="font-size:20px;">The record</div>
    <div class="bebas" style="font-size:78px; margin:10px 0 6px;">YOUNGEST WORLD CHAMPION</div>
    <div style="font-size:28px; font-weight:500;">Sebastian Vettel · Abu Dhabi 2010</div>
    <div style="display:flex; gap:44px; margin-top:26px;">
      <div><div class="lab" style="font-size:24px; color:rgba(236,228,204,.6);">Age</div><div class="bebas gold" style="font-size:64px;">23Y 134D</div></div>
      <div id="rec-yrs" style="opacity:0;"><div class="lab" style="font-size:24px; color:rgba(236,228,204,.6);">Stood for</div><div class="bebas gold" style="font-size:64px;"><span id="yrs">0</span> YEARS</div></div>
    </div>
  </div>
</div>""", """
  tl.fromTo("#t-scrim", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, 0.02);
  rise("#t-mex", 0.06, 50, 0.5); out("#t-mex", 2.70); tl.to("#t-scrim", { opacity: 0, duration: 0.3 }, 2.70);
  rise("#bx", 2.90, 30, 0.4);
  rise("#r1", 3.02, 24, 0.34);      // "20-year-old" 15.16
  rise("#r2", 4.24, 24, 0.34);      // "fourth" 16.38
  rise("#r3", 6.16, 24, 0.38);      // "ninth" 18.30
  out("#bx", 8.30, 0.28);
  rise("#rec", 8.54, 40, 0.45);     // "breaks" 20.68 -> 8.58
  rise("#rec-yrs", 11.20, 20, 0.34);// "16" 23.34
  const yrs = { v: 0 };
  tl.fromTo(yrs, { v: 0 }, { v: 16, duration: 0.6, ease: "power2.out", onUpdate: () => { document.getElementById("yrs").textContent = Math.round(yrs.v); } }, 11.20);
  out("#rec", 12.55, 0.3);
"""))

# ---------------------------------------------------------------- s03 weight 25.00-38.70 (local)
S3_CSS = """
.tag { position:absolute; left:96px; top:190px; display:flex; opacity:0; }
.tag div { font-family:"Barlow Condensed"; font-weight:600; font-size:24px; letter-spacing:.24em; padding:10px 18px; }
.qcard { position:absolute; inset:0; background:#0A0A08; }
.qphoto { position:absolute; left:960px; top:138px; width:960px; height:804px; overflow:hidden; }
.qphoto img { position:absolute; left:-470px; top:-20px; width:1640px; height:922px; object-fit:cover; }
"""
SCENES.append(("s03-weight", 25.00, 13.70, S3_CSS, f"""
{vid("v-c10", "c10_austria_crash", 0, 4.80, 1)}
{vid("v-c11", "c11_hamilton_merc", 4.80, 2.20, 2)}
{vid("v-c12", "c12_kimi_onboard25", 7.00, 3.40, 3)}
<div id="qcard" class="clip qcard" data-start="10.40" data-duration="3.30" style="z-index:5;">
  <div class="qphoto"><img id="q-img" src="assets/images/kimi-portrait.jpg" alt="Kimi Antonelli, 2025" />
    <div style="position:absolute; left:0; top:0; bottom:0; width:420px; background:linear-gradient(to right, #0A0A08, rgba(10,10,8,0));"></div></div>
  <div style="position:absolute; left:120px; top:330px; width:860px;">
    <div id="q-rule" style="width:120px; height:2px; background:#FCCE20; margin-bottom:40px; transform-origin:left;"></div>
    <div id="q-txt" class="quote" style="font-size:74px; line-height:1.12; opacity:0;">“It felt like everything was just <span id="q-hi" style="color:#ECE4CC;">falling apart.</span>”</div>
    <div id="q-by" class="lab" style="font-size:22px; margin-top:40px; opacity:0;">— Kimi Antonelli <span style="color:rgba(236,228,204,.5)">· on 2025</span></div>
  </div>
</div>
<div class="ov" style="z-index:10;"><div class="scrim"></div>
  <div id="tg-yr" class="tag"><div style="background:#FCCE20; color:#0A0A08;">ONE YEAR EARLIER</div><div style="background:rgba(10,10,8,.85);">2025 · ROOKIE SEASON</div></div>
  {strap("st-ham", "LEWIS HAMILTON", "7× world champion")}
</div>""", """
  rise("#tg-yr", 0.26, 24, 0.36); out("#tg-yr", 4.55);
  rise("#st-ham", 4.86); out("#st-ham", 6.85);
  tl.fromTo("#q-rule", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power3.out" }, 10.42);
  tl.fromTo("#q-img", { scale: 1.0 }, { scale: 1.05, duration: 3.3, ease: "sine.inOut" }, 10.40);
  rise("#q-txt", 10.48, 30, 0.5);   // "it felt" 35.52
  tl.to("#q-hi", { color: "#FCCE20", duration: 0.3, ease: "power2.out" }, 11.98); // "falling" 37.02
  rise("#q-by", 10.90, 16, 0.4);
"""))

# ---------------------------------------------------------------- s04 same car (3D) 38.70-46.40 (local)
S4_CSS = """
#gl { position:absolute; left:0; top:0; width:1920px; height:1080px; }
.call { position:absolute; opacity:0; }
.call .ln { height:1px; background:#FCCE20; }
.nm { font-family:"Bebas Neue"; font-size:60px; line-height:.95; }
"""
SCENES.append(("s04-samecar", 38.70, 7.70, S4_CSS, """
<canvas id="gl" width="1920" height="1080" data-layout-ignore></canvas>
<div class="ov" style="z-index:10;">
  <div id="cA" class="call" style="left:96px; top:236px;">
    <div class="lab gold" style="font-size:28px;">The car</div>
    <div class="bebas" style="font-size:110px;">MERCEDES W17</div>
    <div style="font-size:28px; font-weight:500; margin-top:6px;">The fastest car of 2026</div>
    <div id="cA2" class="lab" style="font-size:24px; margin-top:24px; color:#00A19B; opacity:0;">✓ Explains why Mercedes won</div>
  </div>
  <div id="cB" class="call" style="left:96px; top:220px; background:rgba(10,10,8,.88); border-left:6px solid #00A19B; padding:22px 34px 26px;">
    <div class="lab teal" style="font-size:28px;">The driver</div>
    <div class="bebas" style="font-size:130px;">WHY HE DID<span class="gold">?</span></div>
  </div>
  <div id="cC" class="call" style="left:0; right:0; top:200px; text-align:center;">
    <div class="lab gold" style="font-size:28px;">Same team · same car</div>
    <div class="bebas" style="font-size:120px;">SAME MACHINE</div>
  </div>
  <div id="lbR" class="call" style="left:250px; top:790px;"><div class="nm">#63 RUSSELL</div><div class="lab" style="font-size:28px; color:rgba(236,228,204,.7);">The favourite</div></div>
  <div id="lbK" class="call" style="right:250px; top:790px; text-align:right;"><div class="nm gold">#12 ANTONELLI</div><div class="lab" style="font-size:28px; color:rgba(236,228,204,.7);">The rookie</div></div>
</div>
<script>
(function () {
  const W = 1920, H = 1080;
  const canvas = document.getElementById("gl");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(window.devicePixelRatio || 1); renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0a0a08);
  scene.fog = new THREE.Fog(0x0a0a08, 10, 24);
  const cam = new THREE.PerspectiveCamera(32, W / H, 0.1, 100);

  // studio environment for reflections: dark room with softboxes
  const envScene = new THREE.Scene(); envScene.background = new THREE.Color(0x050505);
  const panel = (w, h, c, k, pos, rot) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide })); p.position.set(...pos); p.rotation.set(...rot); envScene.add(p); };
  panel(9, 2.4, 0xffffff, 3.2, [0, 6, 0], [Math.PI / 2, 0, 0]);           // overhead softbox strip
  panel(9, 0.7, 0xffffff, 2.2, [0, 3.2, -6], [0, 0, 0]);                  // back strip
  panel(9, 0.7, 0xffffff, 2.2, [0, 3.2, 6], [0, Math.PI, 0]);             // front strip
  panel(0.8, 4, 0xffe3b0, 1.6, [7, 2.5, 0], [0, -Math.PI / 2, 0]);        // warm side
  panel(0.8, 4, 0xbfd2e6, 1.4, [-7, 2.5, 0], [0, Math.PI / 2, 0]);        // cool side
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(envScene, 0.035).texture;

  // stage: mirror-dark floor with faint gold engineering grid
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshStandardMaterial({ color: 0x080807, roughness: 0.92, metalness: 0.0, transparent: true, opacity: 0.88, envMapIntensity: 0.04 }));
  floor.rotation.x = -Math.PI / 2; floor.renderOrder = 1; scene.add(floor);
  const shadowCatch = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.ShadowMaterial({ opacity: 0.6 }));
  shadowCatch.rotation.x = -Math.PI / 2; shadowCatch.position.y = 0.001; shadowCatch.receiveShadow = true; shadowCatch.renderOrder = 2; scene.add(shadowCatch);
  const grid = new THREE.GridHelper(40, 80, 0xfcce20, 0xfcce20); grid.material.transparent = true; grid.material.opacity = 0.045; grid.position.y = 0.003; grid.renderOrder = 3; scene.add(grid);
  const stripMat = new THREE.MeshBasicMaterial({ color: 0xfcce20 });
  [-6, 6].forEach(z => { const s = new THREE.Mesh(new THREE.BoxGeometry(14, 0.02, 0.05), stripMat); s.position.set(-2, 0.01, z); scene.add(s); });

  scene.add(new THREE.HemisphereLight(0xc8d6e0, 0x0a0a08, 0.2));
  const key = new THREE.DirectionalLight(0xffe3b0, 2.2); key.position.set(5, 8, 6); key.castShadow = true;
  key.shadow.mapSize.set(4096, 4096); key.shadow.camera.left = -8; key.shadow.camera.right = 8; key.shadow.camera.top = 8; key.shadow.camera.bottom = -8; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02; key.shadow.radius = 3; scene.add(key);
  const rim = new THREE.DirectionalLight(0xbfd2e6, 1.6); rim.position.set(-7, 3, -5); scene.add(rim);
  const top = new THREE.SpotLight(0xfff1d6, 18, 14, 0.5, 0.8, 1.6); top.position.set(0, 7, 0); top.target.position.set(0, 0, 0); scene.add(top); scene.add(top.target);

  // real car model (Nimaxo), painted by region in tools/stl_to_car.py
  const D = window.__PFF_CAR;
  const MATS = [
    new THREE.MeshPhysicalMaterial({ color: 0x0c0d0f, metalness: 0.55, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),   // paint
    new THREE.MeshPhysicalMaterial({ color: 0xb4bcc2, metalness: 0.92, roughness: 0.2, clearcoat: 1, clearcoatRoughness: 0.05 }),   // silver
    new THREE.MeshPhysicalMaterial({ color: 0x00a19b, metalness: 0.15, roughness: 0.28, clearcoat: 1, emissive: 0x0b3f3a }),        // teal
    new THREE.MeshStandardMaterial({ color: 0x0b0b0c, metalness: 0.35, roughness: 0.48 }),                                           // carbon
    new THREE.MeshStandardMaterial({ color: 0x151515, metalness: 0.0, roughness: 0.88, envMapIntensity: 0.4 }),                     // rubber
    new THREE.MeshStandardMaterial({ color: 0x2c2e33, metalness: 0.9, roughness: 0.32 }),                                            // rim
    new THREE.MeshStandardMaterial({ color: 0xfcce20, metalness: 0.5, roughness: 0.4, emissive: 0x3a2c00 }),                        // gold ring
  ];
  MATS.forEach(m => { m.side = THREE.DoubleSide; });
  const b64 = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer; };
  const GEOS = D.groups.map(g => {
    const q = new Uint16Array(b64(g.pos)), p = new Float32Array(q.length);
    for (let i = 0; i < q.length; i++) { const a = i % 3; p[i] = D.lo[a] + (q[i] / 65535) * (D.hi[a] - D.lo[a]); }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(p, 3));
    geo.setAttribute("normal", new THREE.BufferAttribute(new Int8Array(b64(g.nrm)), 3, true));
    return { geo, mat: g.mat };
  });
  const XOFF = -(D.wheels[0].cx + D.wheels[2].cx) / 2;   // centre the wheelbase on x = 0
  function makeCar(helmetColor, mirror) {
    const g = new THREE.Group(), inner = new THREE.Group(); inner.position.x = XOFF; g.add(inner);
    GEOS.forEach(({ geo, mat }) => { const o = new THREE.Mesh(geo, MATS[mat]); o.castShadow = !mirror; o.receiveShadow = !mirror; inner.add(o); });
    const hm = new THREE.MeshPhysicalMaterial({ color: helmetColor, metalness: 0.2, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.04, side: THREE.DoubleSide });
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.125, 40, 24), hm); head.scale.set(1.15, 1, 0.95); head.castShadow = !mirror;
    const visor = new THREE.Mesh(new THREE.SphereGeometry(0.128, 40, 12, Math.PI - 0.75, 1.5, 1.15, 0.38), new THREE.MeshPhysicalMaterial({ color: 0x050607, metalness: 0.9, roughness: 0.08, clearcoat: 1, side: THREE.DoubleSide }));
    head.add(visor);
    head.position.set(HELMET[0], HELMET[1], 0); inner.add(head);
    D.wheels.forEach(w => {                                  // smooth gold ring on each outer sidewall
      const ring = new THREE.Mesh(new THREE.TorusGeometry(w.R * 0.8, 0.011, 8, 96), MATS[6]);
      ring.position.set(w.cx, w.cy, w.zs * (w.zout + 0.004)); inner.add(ring);
    });
    if (mirror) g.scale.y = -1;
    return g;
  }
  const HELMET = [0.36, 0.7];
  const carK = makeCar(0xfcce20), carR = makeCar(0x2b6cd6);
  const carKm = makeCar(0xfcce20, true), carRm = makeCar(0x2b6cd6, true);
  scene.add(carK); scene.add(carR); scene.add(carKm); scene.add(carRm);

  const ease = p => p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
  const lerp = (a, b, p) => a + (b - a) * p;
  function renderAt(t) {
    let look;
    if (t < 3.55) {                      // A: lateral dolly along the car
      const p = ease(Math.min(1, t / 3.55));
      carK.position.set(0, 0, 0); carR.visible = false;
      cam.position.set(lerp(5.2, 1.2, p), 1.55, 6.6); look = [lerp(0.55, -1.0, p), 0.42, 0];
    } else if (t < 5.5) {                // B: push into the cockpit
      const p = ease(Math.min(1, (t - 3.55) / 1.95));
      carK.position.set(0, 0, 0); carR.visible = false;
      cam.position.set(lerp(3.7, 3.0, p), lerp(2.25, 1.95, p), lerp(3.6, 3.0, p)); look = [0.05, 0.55, 0];
    } else {                             // C: two identical cars, high front three-quarter
      const p = ease(Math.min(1, (t - 5.5) / 2.2));
      carK.position.set(0, 0, -1.35); carR.visible = true; carR.position.set(0, 0, 1.35);
      cam.position.set(lerp(10.6, 9.6, p), lerp(4.7, 4.25, p), lerp(0.6, 0.0, p)); look = [-0.2, 0.05, 0];
    }
    carKm.position.copy(carK.position); carRm.position.copy(carR.position); carRm.visible = carR.visible;
    cam.lookAt(look[0], look[1], look[2]);
    renderer.render(scene, cam);
  }
  window.__pffRender = window.__pffRender || {};
  window.__pffRender["s04"] = renderAt;
  renderAt(0);
})();
</script>""", """
  const clock = { t: 0 };
  tl.to(clock, { t: 7.7, duration: 7.7, ease: "none", onUpdate: () => window.__pffRender && window.__pffRender["s04"] && window.__pffRender["s04"](clock.t) }, 0);
  rise("#cA", 1.36, 40, 0.45);      // "car" 40.10
  rise("#cA2", 2.34, 20, 0.36);     // "Mercedes won" 41.08
  out("#cA", 3.45, 0.25);
  rise("#cB", 3.92, 40, 0.42);      // "explain" 42.66
  out("#cB", 5.40, 0.22);
  rise("#lbR", 5.56, 24, 0.4); rise("#lbK", 5.70, 24, 0.4);   // "George Russell" 44.26
  rise("#cC", 6.42, 34, 0.42);      // "same machine" 45.16
"""))

# ---------------------------------------------------------------- s05 favourite (article) 46.40-48.30
S5_CSS = """
.card { position:absolute; left:260px; top:180px; width:1400px; background:#16171a; border-top:4px solid #FCCE20; padding:34px 48px 40px; opacity:0; box-shadow:0 40px 90px rgba(0,0,0,.6); }
.ul { position:absolute; height:6px; background:#FCCE20; transform-origin:left; }
"""
SCENES.append(("s05-favourite", 46.40, 1.90, S5_CSS, """
<div style="position:absolute; inset:0; background:radial-gradient(ellipse at 50% 45%, #1a1a16 0%, #0A0A08 70%);"></div>
<div id="card" class="card">
  <div style="display:flex; justify-content:space-between; align-items:center;">
    <img src="assets/images/art-planetf1-logo.png" style="height:40px;" alt="PlanetF1" />
    <div class="lab" style="font-size:26px; color:rgba(236,228,204,.7);">7 February 2026</div>
  </div>
  <img src="assets/images/art-planetf1-head.png" style="display:block; width:1304px; margin-top:26px;" alt="Headline" />
  <div style="position:relative; margin-top:20px;">
    <img src="assets/images/art-planetf1-lead.png" style="display:block; width:1304px;" alt="Article lead" />
    <div id="ul1" class="ul" style="left:236px; top:64px; width:1016px;"></div>
    <div id="ul2" class="ul" style="left:7px; top:128px; width:662px;"></div>
  </div>
</div>
<div id="fav" class="lab gold" style="position:absolute; left:360px; top:820px; font-size:30px; opacity:0;">Pre-season · the bookmakers' favourite was Russell</div>
""", """
  rise("#card", 0.04, 40, 0.42);
  tl.fromTo("#ul1", { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power2.inOut" }, 0.40);   // "everyone" 46.82
  tl.fromTo("#ul2", { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: "power2.inOut" }, 0.82);
"""))

# ---------------------------------------------------------------- s06 questions 48.30-52.45 (the 2:24 pill idea, rebuilt)
S6_CSS = """
.pills { position:absolute; left:0; right:0; top:470px; display:flex; justify-content:center; gap:28px; }
.pill { font-family:"Barlow Condensed"; font-weight:600; font-size:34px; letter-spacing:.2em; color:#FCCE20; padding:16px 30px 14px; border:2px solid #FCCE20; background:rgba(10,10,8,.78); opacity:0; }
"""
SCENES.append(("s06-questions", 48.30, 4.15, S6_CSS, f"""
{vid("v-c16", "c16_teammates", 0, 1.80, 1)}
{vid("v-c17", "c17_kimi_hug", 1.80, 2.35, 2)}
<div class="ov" style="z-index:10; background:rgba(10,10,8,.28);">
  <div class="pills"><div id="p1" class="pill">THE RULES?</div><div id="p2" class="pill">THE MINDSET?</div><div id="p3" class="pill">THE TEAM?</div></div>
</div>""", """
  rise("#p1", 0.52, 34, 0.36);   // "story" 48.86
  rise("#p2", 1.04, 34, 0.36);   // "how" 49.38
  rise("#p3", 2.50, 34, 0.36);   // "nobody" 50.84
  out(".pill", 3.88, 0.25);
"""))

# ---------------------------------------------------------------- s07 sting 52.45-55.00
S7_CSS = """
.wm { position:absolute; left:0; right:0; top:575px; text-align:center; font-family:"Barlow Condensed"; font-weight:600; font-size:40px; letter-spacing:.62em; color:#ECE4CC; opacity:0; padding-left:.62em; }
"""
import sys as _s; _s.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import wordmark  # noqa: E402
_wm_html, _wm_js = wordmark("wm", left=420, top=300, s=1.0, animate_at=0.05)   # client banner wordmark
SCENES.append(("s07-sting", 52.45, 2.55, "", _wm_html, _wm_js))

# ---------------------------------------------------------------- frame C (telemetry rail) - client pick
import sys
sys.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import frame_a, write_index
TAGS = [
    (0.0, 2.8, "MEX", "2026"), (2.8, 4.6, "AUS", "2026"), (4.6, 12.1, "MEX", "NOV 2026"),
    (12.1, 20.6, "MEX", "NOV 2026"), (20.6, 25.0, "ABU", "2010"), (25.0, 29.8, "AUT", "2025"),
    (29.8, 32.0, "ABU", "2024"), (32.0, 35.4, "AUT", "2025"),
    (35.4, 38.7, "QUOTE", "2025"), (38.7, 46.4, "3D", "ILLUSTRATIVE MODEL"), (46.4, 48.3, "SOURCE", "PLANETF1.COM"),
    (48.3, 50.1, "MERCEDES", "TEAMMATES 2025"), (50.1, 52.45, "MEX", "2026"),
]
FRAME = frame_a(DUR, 0, "COLD OPEN · MEXICO CITY 2026", TAGS)

if __name__ == "__main__":
    write_index(ROOT, SCENES, FRAME, DUR, extra_head='<script src="assets/lib/three.min.js"></script>\n<script src="assets/models/f1car_data.js"></script>')
