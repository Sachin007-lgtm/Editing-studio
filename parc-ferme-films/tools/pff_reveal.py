"""Giant-word reveal: gold letters fly in and lock into one huge word, the 3D Mercedes (Nimaxo model,
painted in tools/stl_to_car.py) sits in front of it on a transparent WebGL canvas, camera slowly orbits.
PFF's own take on a kinetic-type + cut-out car look (dark ground, Bebas, gold, teal accent).

    from pff_reveal import reveal, REVEAL_HEAD
    SCENES.append(reveal("rv-reset", 0.0, 3.2, "RESET", kicker="ACT III"))
    write_index(..., extra_head=REVEAL_HEAD)

Needs assets/lib/three.min.js and assets/models/f1car_data.js in the segment (copy_reveal_assets()).
Keep dur <= 5 s (house rule: no shot longer than 5 s).
"""
import shutil
from pathlib import Path

PFF = Path(__file__).parents[1]
REVEAL_HEAD = '<script src="assets/lib/three.min.js"></script>\n<script src="assets/models/f1car_data.js"></script>'

CSS = """
.rv-bg { position:absolute; inset:0; background:radial-gradient(ellipse at 50% 58%, #1d1c16 0%, #0A0A08 68%); }
.rv-grid { position:absolute; inset:0; opacity:.07; background-image:linear-gradient(#FCCE20 1px, transparent 1px), linear-gradient(90deg, #FCCE20 1px, transparent 1px); background-size:96px 96px; }
.rv-word { position:absolute; left:0; right:0; text-align:center; font-family:"Bebas Neue"; color:#FCCE20; line-height:.82; white-space:nowrap; }
.rv-word span { display:inline-block; }
.rv-kick { position:absolute; left:0; right:0; text-align:center; font-family:"Barlow Condensed"; font-weight:600; letter-spacing:.5em; color:#ECE4CC; font-size:30px; }
.rv-sub { position:absolute; left:0; right:0; bottom:150px; text-align:center; font-family:"Barlow Condensed"; font-weight:600; letter-spacing:.3em; color:#00A19B; font-size:30px; text-transform:uppercase; }
.rv-note { position:absolute; right:96px; bottom:130px; font-family:"Barlow"; font-size:18px; color:rgba(236,228,204,.55); letter-spacing:.04em; }
.rv-gl { position:absolute; left:0; top:0; width:1920px; height:1080px; }
"""

CAR_JS = r"""
(function () {
  const W = 1920, H = 1080, KEY = "__KEY__";
  const canvas = document.getElementById("gl-__KEY__");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(window.devicePixelRatio || 1); renderer.setSize(W, H, false); renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(30, W / H, 0.1, 100);
  const envScene = new THREE.Scene(); envScene.background = new THREE.Color(0x050505);
  const panel = (w, h, c, k, pos, rot) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide })); p.position.set(...pos); p.rotation.set(...rot); envScene.add(p); };
  panel(9, 2.4, 0xffffff, 3.2, [0, 6, 0], [Math.PI / 2, 0, 0]);
  panel(9, 0.7, 0xffffff, 2.2, [0, 3.2, -6], [0, 0, 0]);
  panel(9, 0.7, 0xffffff, 2.2, [0, 3.2, 6], [0, Math.PI, 0]);
  panel(0.8, 4, 0xffe3b0, 1.6, [7, 2.5, 0], [0, -Math.PI / 2, 0]);
  panel(0.8, 4, 0xbfd2e6, 1.4, [-7, 2.5, 0], [0, Math.PI / 2, 0]);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(envScene, 0.035).texture;
  const shadowCatch = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.ShadowMaterial({ opacity: 0.75 }));
  shadowCatch.rotation.x = -Math.PI / 2; shadowCatch.receiveShadow = true; scene.add(shadowCatch);
  scene.add(new THREE.HemisphereLight(0xc8d6e0, 0x0a0a08, 0.25));
  const key = new THREE.DirectionalLight(0xffe3b0, 2.4); key.position.set(3, 9, 4); key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048); key.shadow.camera.left = -5; key.shadow.camera.right = 5; key.shadow.camera.top = 5; key.shadow.camera.bottom = -5; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02; key.shadow.radius = 4; scene.add(key);
  const rim = new THREE.DirectionalLight(0xfce7a0, 2.0); rim.position.set(-6, 3, -6); scene.add(rim);
  const D = window.__PFF_CAR;
  const MATS = [
    new THREE.MeshPhysicalMaterial({ color: 0x0c0d0f, metalness: 0.55, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06 }),
    new THREE.MeshPhysicalMaterial({ color: 0xb4bcc2, metalness: 0.92, roughness: 0.2, clearcoat: 1, clearcoatRoughness: 0.05 }),
    new THREE.MeshPhysicalMaterial({ color: 0x00a19b, metalness: 0.15, roughness: 0.28, clearcoat: 1, emissive: 0x0b3f3a }),
    new THREE.MeshStandardMaterial({ color: 0x0b0b0c, metalness: 0.35, roughness: 0.48 }),
    new THREE.MeshStandardMaterial({ color: 0x151515, metalness: 0.0, roughness: 0.88, envMapIntensity: 0.4 }),
    new THREE.MeshStandardMaterial({ color: 0x2c2e33, metalness: 0.9, roughness: 0.32 }),
    new THREE.MeshStandardMaterial({ color: 0xfcce20, metalness: 0.5, roughness: 0.4, emissive: 0x3a2c00 }),
  ];
  MATS.forEach(m => { m.side = THREE.DoubleSide; });
  const b64 = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer; };
  const XOFF = -(D.wheels[0].cx + D.wheels[2].cx) / 2;
  const car = new THREE.Group(), inner = new THREE.Group(); inner.position.x = XOFF; car.add(inner);
  D.groups.forEach(g => {
    const q = new Uint16Array(b64(g.pos)), p = new Float32Array(q.length);
    for (let i = 0; i < q.length; i++) { const a = i % 3; p[i] = D.lo[a] + (q[i] / 65535) * (D.hi[a] - D.lo[a]); }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(p, 3));
    geo.setAttribute("normal", new THREE.BufferAttribute(new Int8Array(b64(g.nrm)), 3, true));
    const o = new THREE.Mesh(geo, MATS[g.mat]); o.castShadow = true; inner.add(o);
  });
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.125, 40, 24), new THREE.MeshPhysicalMaterial({ color: 0xfcce20, metalness: 0.2, roughness: 0.25, clearcoat: 1 }));
  head.scale.set(1.15, 1, 0.95); head.position.set(0.36, 0.7, 0); head.castShadow = true; inner.add(head);
  D.wheels.forEach(w => { const r = new THREE.Mesh(new THREE.TorusGeometry(w.R * 0.8, 0.011, 8, 96), MATS[6]); r.position.set(w.cx, w.cy, w.zs * (w.zout + 0.004)); inner.add(r); });
  scene.add(car);
  const ease = p => 1 - Math.pow(1 - p, 3);
  const A0 = __A0__, A1 = __A1__, DUR = __DUR__;
  function renderAt(t) {
    const p = Math.min(1, Math.max(0, t / DUR));
    const a = A0 + (A1 - A0) * ease(p);              // orbit angle (deg) around the car
    const r = 8.6 - 0.7 * ease(p);                   // slow push-in
    const rad = a * Math.PI / 180;
    cam.position.set(Math.cos(rad) * r, 1.05, Math.sin(rad) * r);
    cam.lookAt(0, 0.6, 0);                          // car sits in the lower half, under the word
    car.position.x = 0;
    renderer.render(scene, cam);
  }
  window.__pffRender = window.__pffRender || {};
  window.__pffRender[KEY] = renderAt;
  renderAt(0);
})();
"""


def _rand(i, k):
    """Deterministic pseudo-random in [-1, 1] (renders must be repeatable)."""
    x = ((i + 1) * 9301 + k * 49297 + 233280) % 233280
    return x / 116640 - 1


def reveal(cid, start, dur, word, kicker="", sub="", a0=28, a1=58, word_top=None, size=None, car=True, fade_in=0.0, fade_out=0.35):
    """Return a scene tuple (cid, start, dur, css, body, js) for write_index / SCENES.
    car=False: type-only version (client 2026-12-09: the 3D car only on the cold-open comparison and act openers).
    fade_in / fade_out: soft dissolve with whatever is underneath instead of a hard cut."""
    if word_top is None:
        word_top = 150 if car else 300
    assert dur <= 5.0 + 1e-6, "reveal longer than 5 s"
    key = cid.replace("-", "_")
    size = size or int(min(560, 1720 / (0.43 * len(word))))
    letters = "".join(f'<span id="{key}_l{i}">{ch}</span>' for i, ch in enumerate(word))
    kick = f'<div id="{key}_k" class="rv-kick" style="top:{word_top - 50}px; opacity:0;">{kicker}</div>' if kicker else ""
    subd = f'<div id="{key}_s" class="rv-sub" style="opacity:0;">{sub}</div>' if sub else ""
    gl = (f'<canvas id="gl-{key}" class="rv-gl" width="1920" height="1080" data-layout-ignore></canvas>'
          f'<div class="rv-note">Illustrative model · not to scale</div>'
          f'<script>{CAR_JS.replace("__KEY__", key).replace("__A0__", str(a0)).replace("__A1__", str(a1)).replace("__DUR__", str(dur))}</script>') if car else ""
    if not car and sub:
        subd = subd.replace('class="rv-sub" style="', f'class="rv-sub" style="bottom:auto; top:{word_top + int(size * 0.86) + 40}px; ')
    body = f"""
<div id="{key}_wrap" style="position:absolute; inset:0;">
<div class="rv-bg"></div><div class="rv-grid"></div>
{kick}
<div class="rv-word" style="top:{word_top}px; font-size:{size}px;">{letters}</div>
{gl}
{subd}
</div>
"""
    js = []
    if car:
        js += [f'  const clock_{key} = {{ t: 0 }};',
               f'  tl.to(clock_{key}, {{ t: {dur}, duration: {dur}, ease: "none", onUpdate: () => window.__pffRender && window.__pffRender["{key}"] && window.__pffRender["{key}"](clock_{key}.t) }}, 0);']
    else:   # slow push on the type so it is not static
        js.append(f'  tl.fromTo("#{key}_wrap .rv-word", {{ scale: 1 }}, {{ scale: 1.05, duration: {dur}, ease: "none" }}, 0);')
    if fade_in:
        js.append(f'  tl.fromTo("#{key}_wrap", {{ opacity: 0 }}, {{ opacity: 1, duration: {fade_in}, ease: "power1.out" }}, 0);')
    if fade_out:
        js.append(f'  tl.to("#{key}_wrap", {{ opacity: 0, duration: {fade_out}, ease: "power1.inOut" }}, {round(dur - fade_out, 3)});')
    n = len(word)
    for i in range(n):
        x, y, r = _rand(i, 1) * 700, _rand(i, 2) * 380, _rand(i, 3) * 50
        js.append(f'  tl.fromTo("#{key}_l{i}", {{ opacity: 0, x: {x:.0f}, y: {y:.0f}, rotation: {r:.0f}, scale: 2.1, filter: "blur(14px)" }}, '
                  f'{{ opacity: 1, x: 0, y: 0, rotation: 0, scale: 1, filter: "blur(0px)", duration: 0.75, ease: "expo.out" }}, {0.05 + i * 0.07:.2f});')
    if kicker:
        js.append(f'  rise("#{key}_k", 0.35, 20, 0.4);')
    if sub:
        js.append(f'  rise("#{key}_s", {min(1.3, dur - 0.8):.2f}, 20, 0.4);')
    # slight settle-push on the whole word after it locks
    js.append(f'  tl.fromTo("#{key}_l0", {{}}, {{ duration: 0.01 }}, {dur - 0.01:.2f});')
    return (cid, start, dur, CSS, body, "\n".join(js))


def copy_reveal_assets(seg_root):
    seg_root = Path(seg_root)
    (seg_root / "assets/lib").mkdir(parents=True, exist_ok=True)
    (seg_root / "assets/models").mkdir(parents=True, exist_ok=True)
    src = PFF / "segments/seg-00-cold-open/assets"
    for rel in ("lib/three.min.js", "models/f1car_data.js"):
        if not (seg_root / "assets" / rel).exists():
            shutil.copy(src / rel, seg_root / "assets" / rel)
