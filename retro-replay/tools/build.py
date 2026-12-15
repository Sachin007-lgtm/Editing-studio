"""Retro Replay builder: edit.py (shot list) -> HyperFrames projects. Never renders.
   python tools/build.py                 all acts + the full film
   python tools/build.py seg-03 seg-05   only these (prefix match); 'full' = master
   python tools/build.py --plan          timings + footage problems only
Projects: episodes/<ep>/segments/<act>/  and  episodes/<ep>/full/ (the whole film on one timeline)."""
import sys, json, os, re, subprocess, shutil, html
from pathlib import Path
from types import SimpleNamespace as NS
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ep import R, EP   # --ep <name>, RR_EP, or episodes/CURRENT
RES = EP / "research"; SRC = RES / "sources"; CACHE = EP / "cache"
sys.path[:0] = [str(R / "tools"), str(EP)]
import edit, graphics
try: import gfx   # episode-only drawn graphics: episodes/<ep>/gfx.py (same g_<name>(x) form, may override tools/graphics.py)
except ImportError: gfx = None
from shots_index import shots
SH = R / "assets_shared"
CARD, CARD_MAIN = 3.4, 4.4
FPS = 30
MANUAL_CROP = getattr(edit, "MANUAL_CROP", {})   # per episode, in edit.py
SLIDE_SCANS = tuple(getattr(edit, "SLIDE_SCANS", ()))


def r2(x): return round(round(x * FPS) / FPS, 3)


S = {s["n"]: s for s in json.loads((RES / "scenes.json").read_text("utf8"))}
NS_ = sorted(S)
PRBY = json.loads((RES / "photos/credits.json").read_text("utf8"))
META = {}
ids = dict(l.split()[:2] for l in (SRC / "all.txt").read_text("utf8").splitlines() if l.strip())
yt = {l.split("|", 2)[0]: l.split("|", 2)[1:] for l in (SRC / "yt_meta.txt").read_text("utf8", errors="replace").splitlines() if l.count("|") >= 2}
for k, v in ids.items():
    if v in yt: META[k] = dict(id=v, ch=yt[v][0], title=yt[v][1])


def probe(p, what="format=duration"):
    return subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", what, "-of", "csv=p=0", str(p)]).decode().strip().strip(",")


_geo = CACHE / "geometry.json"; CACHE.mkdir(exist_ok=True)
GEO = json.loads(_geo.read_text()) if _geo.exists() else {}


def active(s, t, d):
    """Active picture area (black bars off) around this clip: (x, y, w, h) px."""
    key = f"{s}@{t:.1f}"
    if key in GEO: return GEO[key]
    import numpy as np
    W, H = map(int, probe(SRC / f"{s}.mp4", "stream=width,height").split(","))
    if s in MANUAL_CROP:
        a, b, c, e = MANUAL_CROP[s]; g = [int(a * W), int(b * H), int(c * W), int(e * H)]
    else:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC / f"{s}.mp4"), "-vf", "fps=1/%.2f,scale=320:180,format=gray" % max(.5, float(probe(SRC / f"{s}.mp4")) / 24), "-f", "rawvideo", "-"], capture_output=True).stdout
        f = np.frombuffer(raw, np.uint8).reshape(-1, 180, 320).astype(float); hi = np.percentile(f, 92, axis=0)
        near = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-t", str(min(d, 3)), "-i", str(SRC / f"{s}.mp4"), "-vf", "fps=3,scale=320:180,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
        n = np.frombuffer(near, np.uint8).reshape(-1, 180, 320).astype(float).max(axis=0)
        def box(m):
            c, q = np.where((m > 26).mean(axis=0) > .10)[0], np.where((m > 26).mean(axis=1) > .10)[0]
            return (c[0], q[0], c[-1] + 1, q[-1] + 1) if len(c) and len(q) else (0, 0, 320, 180)
        A, B = box(hi), box(n); x0, y0, x1, y1 = min(A[0], B[0]) if s in ("comps", "vinceall") else A[0], A[1], A[2], A[3]
        if s in ("comps", "vinceall", "unfilm", "pop"): x0, y0, x1, y1 = B if (B[2] - B[0]) > 150 and (B[3] - B[1]) > 110 else (0, 0, 320, 180)
        if x1 - x0 < 170 or y1 - y0 < 110: x0, y0, x1, y1 = 0, 0, 320, 180
        px, py = W / 320, H / 180; i = 1.2
        g = [int((x0 + (i if x0 > 1 else 0)) * px), int((y0 + (i if y0 > 1 else 0)) * py), 0, 0]
        g[2] = int((x1 - (i if x1 < 319 else 0)) * px) - g[0]; g[3] = int((y1 - (i if y1 < 179 else 0)) * py) - g[1]
    if s == "buick85": g[1] += int(g[3] * .03); g[3] -= int(g[3] * .03)   # VHS head-switching noise
    GEO[key] = g; return g


def fit(s, t, d):
    """In-point + speed so the clip stays inside ONE source shot."""
    L = shots(s); t += .12
    c = [x for x in L if x[0] - .3 <= t < x[1]] or [min(L, key=lambda x: abs(x[0] - t))]
    a, b = c[-1]; a += .1; b -= .12; t = max(a, t)
    if b - t >= d: return t, 1.0
    t = max(a, b - d)
    if b - t >= d - .01: return t, 1.0
    return a, (b - a) / d


PROB = []


class Seg:
    """Lays one act out: items = cards/ends and shots with segment times."""
    def __init__(self, act):
        self.id, self.act, self.shots, self.cards, self.vo, self.ov = act["id"], act, [], [], [], []
        t = 0.0; ks = NS_
        for p in act["parts"]:
            if p[0] == "card": d = CARD_MAIN if p[1] == "main" else CARD; self.cards.append((r2(t), d, p[1])); t = r2(t + d)
            elif p[0] == "end": self.end = (r2(t), p[1]); t = r2(t + p[1])
            else:
                N = [n for n in ks if p[1] <= n <= p[2]]; i = ks.index(N[-1]); v0 = max(0, S[N[0]]["start"] - .16)
                v1 = S[ks[i + 1]]["start"] - .16 if i + 1 < len(ks) else S[N[-1]]["end"] + .55
                self.vo.append((r2(t), v0, v1 - v0)); self.lay(N, r2(t) - v0, r2(t), r2(t + v1 - v0)); t = r2(t + v1 - v0)
        self.dur = t

    def lay(self, N, off, T0, T1):
        seq = []
        for j, n in enumerate(N):
            sc = S[n]; W = sc["words"]; a = T0 if j == 0 else sc["start"] + off - .06; b = T1 if j == len(N) - 1 else S[N[j + 1]]["start"] + off - .06
            L = [dict(x) for x in edit.E[n]]; p = 0; cue = []
            for q, s in enumerate(L):
                if "at" in s:
                    p = next((i for i in range(p, len(W)) if W[i][0] == s["at"]), None)
                    assert p is not None, (n, s["at"]); cue.append(W[p][1] + off - .06); p += 1
                else: cue.append(a if q == 0 else None)
            cue.append(b)
            for q in range(1, len(L)):
                if cue[q] is None:
                    z = next(i for i in range(q, len(cue)) if cue[i] is not None); cue[q] = cue[q - 1] + (cue[z] - cue[q - 1]) / (z - q + 1)
            if "at" in L[0]: cue[0] = a
            for q, s in enumerate(L): s.update(n=n, t=cue[q], off=off); seq.append(s)
        for q, s in enumerate(seq): s["t"] = r2(max(s["t"], T0)); s["e"] = T1
        out = []
        for s in seq:
            if out: out[-1]["e"] = s["t"] if s["k"] != "c" else out[-1]["e"]
            if s["k"] == "c": out[-1]["ns"].append(s["n"]); continue
            s["ns"] = [s["n"]]; out.append(s)
        for i in range(len(out)): out[i]["e"] = out[i + 1]["t"] if i + 1 < len(out) else T1
        for s in out:
            s["d"] = r2(s["e"] - s["t"])
            if s["d"] < .7: PROB.append(f"{self.id} sc{s['n']} {s['k']}:{s['s']} only {s['d']}s")
            if s["d"] > 5.2 and s["k"] != "g": PROB.append(f"{self.id} sc{s['n']} {s['k']}:{s['s']} long {s['d']}s")
        self.shots += out

    def cue(self, s):
        W = [w for n in s["ns"] for w in S[n]["words"]]
        def f(word):
            for w in W:
                if w[0] == word and w[1] + s["off"] >= s["t"] - .2: return w[1] + s["off"]
            raise KeyError((self.id, s["s"], word, [w[0] for w in W]))
        return f


# ------------------------------------------------------------------ media
def clip(s):
    t, sp = fit(s["s"], s["in"], s["d"] + .1); x, y, w, h = active(s["s"], t, s["d"]); ar = w / h
    full = bool(s.get("full")) or ar > 1.5; W, H = (1920, 1080) if full else (1440, 1080); T = W / H
    if ar > T: nw = int(h * T); x += (w - nw) // 2; w = nw
    else:
        nh = int(w / T); y += int((h - nh) * (.35 if s.get("full") else .5)); h = nh
    if sp < .6: PROB.append(f"sc{s['n']} {s['s']}@{s['in']} shot too short: speed {sp:.2f} for {s['d']}s")
    name = f"{s['s']}_{int(t*100)}_{int(s['d']*100)}{'f' if full else ''}{'' if sp > .999 else f'_s{int(sp*100)}'}_{x}-{w}.mp4"; s["file"], s["fullw"] = name, full
    o = CACHE / "clips" / name
    if not o.exists():
        o.parent.mkdir(exist_ok=True); L = s["d"] + .7
        vf = f"crop={w//2*2}:{h//2*2}:{x}:{y},scale={W}:{H}:flags=lanczos,setsar=1" + (f",setpts=PTS/{sp:.4f}" if sp < .999 else "") + f",fps=30,tpad=stop_mode=clone:stop_duration=2"
        tmp = o.with_suffix(".tmp.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-t", f"{(s['d']+.1)*min(sp,1):.3f}", "-i", str(SRC / f"{s['s']}.mp4"), "-vf", vf, "-t", f"{L:.2f}", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30", "-g", "15", "-movflags", "+faststart", str(tmp)], check=True)
        tmp.replace(o)
    return name


def link(a, b):
    b.parent.mkdir(parents=True, exist_ok=True)
    if b.exists():
        if b.stat().st_size == a.stat().st_size and b.stat().st_mtime >= a.stat().st_mtime - 1: return
        b.unlink()
    try: os.link(a, b)
    except OSError: shutil.copy2(a, b)


def photo(n):
    o = CACHE / "photos" / f"{n}.jpg"
    if not o.exists():
        o.parent.mkdir(exist_ok=True); im = Image.open(RES / "photos/img" / f"{n}.jpg").convert("RGB")
        if SLIDE_SCANS and n.startswith(SLIDE_SCANS):   # slide scans: rounded black mount off
            x, y = int(im.width * .022), int(im.height * .03); im = im.crop((x, y, im.width - x, im.height - y))
        if im.width > im.height and im.width < 2112: im = im.resize((2112, int(im.height * 2112 / im.width)), Image.LANCZOS)
        im.save(o, quality=86)
    return o


def master_vo():
    o = CACHE / "vo_master.wav"
    if not o.exists(): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(RES / "master_vo.mp3"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", str(o)], check=True)
    return o


SFXD = SH / "sfx"
SFX = dict(card=("whoosh_zoom.wav", .34), stamp=("stamp_ink.wav", .42), num=("whoosh_soft_1.wav", .22), pop=("pop_wood_1.wav", .16))


def audio(seg, out):
    """vo.wav (slices of the master), music.wav (full level on title cards, low under the voice), sfx.wav"""
    import numpy as np, wave
    SR = 48000; n = int(seg.dur * SR) + 1
    def rd(p, ss=0, d=None):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}"] + (["-t", f"{d:.3f}"] if d else []) + ["-i", str(p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    def wr(a, p):
        a = np.clip(a, -.98, .98); p.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(p), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype("<i2").tobytes())
    V = np.zeros((n, 2), np.float32)
    for t, a, d in seg.vo:
        x = rd(master_vo(), a, d); k = int(.02 * SR); e = np.ones(len(x)); e[:k] = np.linspace(0, 1, k); e[-k:] = np.linspace(1, 0, k); i = int(t * SR); x = (x * e[:, None])[:n - i]; V[i:i + len(x)] += x
    wr(V, out / "vo.wav")
    M = rd(SH / "music" / f"{seg.act['music']}.mp3"); rms = float(np.sqrt((M ** 2).mean())); M *= .126 / rms   # about -18 dBFS
    while len(M) < n: M = np.concatenate([M[:-SR], M[-SR:] * np.linspace(1, 0, SR)[:, None] + M[:SR] * np.linspace(0, 1, SR)[:, None], M[SR:]])
    M = M[:n]; LOW, HI = .20, .75; g = np.full(n, LOW, np.float32)
    up = [(t, t + d) for t, d, _ in seg.cards] + ([(seg.end[0], seg.dur)] if hasattr(seg, "end") else [])
    for a, b in up: g[max(0, int((a - .25) * SR)):int((b - .35) * SR)] = HI
    k = int(.5 * SR); c = np.cumsum(np.pad(g, (k // 2, k - k // 2), mode="edge")); g = ((c[k:] - c[:-k]) / k)[:n]
    f = int(1.1 * SR); g[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR)); g[-f:] *= np.linspace(1, 0, f); wr(M * g[:, None], out / "music.wav")
    X = np.zeros((n, 2), np.float32)
    ev = [(t, "card") for t, _, _ in seg.cards] + seg.ov
    for t, w in ev:
        fn, v = SFX[w]; x = rd(SFXD / fn); x = x * v * .5 / max(.05, float(np.abs(x).max())); i = max(0, int((t) * SR)); x = x[:n - i]; X[i:i + len(x)] += x
    wr(X, out / "sfx.wav")


# ------------------------------------------------------------------ html
CSS = """@font-face{font-family:"Besley";src:url("assets/fonts/Besley.ttf");font-weight:400 900}
@font-face{font-family:"Barlow Condensed";src:url("assets/fonts/BarlowCondensed-SemiBold.ttf");font-weight:400 700}
@font-face{font-family:"Barlow Condensed";src:url("assets/fonts/BarlowCondensed-ExtraBold.ttf");font-weight:800 900}
*{margin:0;padding:0;box-sizing:border-box}
#root{position:absolute;inset:0;overflow:hidden;width:1920px;height:1080px;font-family:"Besley",serif;color:#1c1512}
.shot{position:absolute;inset:0;overflow:hidden}
video.v43{position:absolute;left:240px;top:0;width:1440px;height:1080px;object-fit:cover}
video.vf{position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover}
.edge{z-index:2;position:absolute;left:234px;top:-10px;width:1452px;height:1100px;border:6px solid #f6e9cf}
.ph{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover}
.pr{position:absolute;background:#fbf3df;padding:22px;box-shadow:0 18px 50px rgba(28,21,18,.45)}
.pr img{display:block;width:100%;height:100%;object-fit:cover}
.cred{z-index:4;position:absolute;right:262px;top:22px;font:600 27px "Barlow Condensed",sans-serif;color:#fff;text-shadow:0 1px 5px rgba(0,0,0,.95),0 0 2px rgba(0,0,0,.9)}
.cred.f{right:34px}
.num{position:absolute;left:96px;bottom:84px;display:flex;align-items:stretch;background:#cd3726;box-shadow:0 12px 34px rgba(28,21,18,.4)}
.num b{display:flex;align-items:center;justify-content:center;min-width:150px;padding:0 26px;background:#f2b73f;color:#1c1512;font-weight:900;font-size:104px;line-height:1}
.num span{white-space:nowrap;display:flex;align-items:center;padding:24px 44px 28px 36px;color:#f6e9cf;font-weight:800;font-size:66px;line-height:1.05;}
.lab{position:absolute;left:96px;bottom:84px;background:#cd3726;padding:20px 40px 24px 34px;box-shadow:0 12px 34px rgba(28,21,18,.4);font-weight:800;font-size:68px;line-height:1.05;color:#f2b73f}
.lab small{display:block;font:600 42px "Barlow Condensed",sans-serif;color:#fff;margin-top:8px}
.yr{z-index:5;position:absolute;left:0;top:0;width:330px;height:330px}
.yr svg{position:absolute;inset:0}
.st{position:absolute;right:120px;bottom:96px;background:#f6e9cf;padding:12px;box-shadow:0 12px 34px rgba(28,21,18,.4)}
.st div{border:8px solid #cd3726;padding:14px 38px 20px;text-align:center;color:#cd3726;font-weight:900;font-size:92px;line-height:1}
.st small{display:block;font:700 42px "Barlow Condensed",sans-serif;color:#1c1512;margin-top:10px}
.bg{position:absolute;inset:0;width:1920px;height:1080px}
.gs{position:absolute;inset:0;width:1920px;height:1080px;overflow:visible}
.gh{position:absolute;left:0;width:1920px;text-align:center;font-weight:900;line-height:1.1}
.gsub{position:absolute;left:0;width:1920px;text-align:center;font:600 46px "Barlow Condensed",sans-serif}
.gsrc{position:absolute;right:48px;bottom:34px;font:600 32px "Barlow Condensed",sans-serif}
.fill{position:absolute;inset:0}
.tiles{position:absolute;left:50px;top:46px;width:1820px;height:988px;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(4,1fr);gap:18px}
.tile{position:relative;overflow:hidden;background:#1c1512;border:5px solid #f6e9cf}
.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tn{position:absolute;left:0;top:0;min-width:62px;padding:2px 12px 6px;background:#f2b73f;color:#1c1512;font-weight:900;font-size:40px;text-align:center}
.tt{position:absolute;left:0;right:0;bottom:0;padding:5px 12px 8px;background:#1c1512;color:#f6e9cf;font:700 35px "Barlow Condensed",sans-serif}
.tx{position:absolute;left:68px;top:54px;width:220px;border:7px solid #cd3726;background:#f6e9cf;color:#cd3726;font-weight:900;font-size:54px;text-align:center;line-height:1.15;rotate:-9deg}
.nope{position:absolute;left:0;width:1920px;text-align:center;font-weight:900;font-size:150px;line-height:1.2;color:#f6e9cf}
.strike{position:absolute;left:380px;width:1160px;top:92px;height:20px;background:#cd3726}
.bt{position:absolute;left:260px;width:1400px;display:flex;align-items:center;gap:50px}
.bt b{background:#cd3726;color:#f6e9cf;font-weight:900;font-size:130px;line-height:1;padding:24px 40px 34px}
.bt span{font-weight:700;font-size:70px;line-height:1.15}
.tick{position:absolute;left:560px;top:90px;width:800px;height:900px;background:#fbf3df;border-top:60px solid #cd3726;padding:40px 60px;box-shadow:0 18px 50px rgba(28,21,18,.5)}
.tk1{font-weight:900;font-size:110px;line-height:1.1;margin-bottom:26px}.tk2{font:600 40px "Barlow Condensed",sans-serif;color:#5a2f1b;margin-top:22px}.tk3{font-weight:700;font-size:54px;line-height:1.2;border-bottom:4px solid #1c1512;padding-bottom:12px}
.tkst{position:absolute;left:150px;top:640px;border:9px solid #cd3726;color:#cd3726;background:#fbf3df;font-weight:900;font-size:56px;padding:8px 22px 14px;white-space:nowrap;rotate:-7deg}
.rb{position:absolute;left:310px;width:1300px;background:#f6e9cf;color:#1c1512;font-weight:900;font-size:80px;line-height:1;padding:40px 40px 54px;text-align:center}
.stw{position:absolute;top:330px;width:740px;height:560px;background:#cd3726;color:#f6e9cf;text-align:center;padding-top:40px}
.stw b{display:block;color:#f2b73f;font-weight:900;font-size:290px;line-height:1.1}.stw span{font-weight:700;font-size:68px}
.lb{position:absolute;left:0;top:300px;width:1920px;text-align:center;font-weight:900;font-size:330px;line-height:1;color:#f2b73f}
.lbs{position:absolute;left:0;top:800px;width:1920px;text-align:center;font-weight:700;font-size:76px;color:#f6e9cf}
.cm{position:absolute;left:410px;top:480px;width:1100px;height:290px;background:#fbf3df;box-shadow:0 18px 50px rgba(28,21,18,.4)}
.cma{position:absolute;left:44px;top:48px;width:110px;height:110px;border-radius:55px;background:#0f4c50;color:#f6e9cf;font-weight:800;font-size:44px;line-height:104px;text-align:center}
.cmt{position:absolute;left:190px;top:64px;width:860px;font:600 52px "Barlow Condensed",sans-serif;color:#5a2f1b;border-bottom:4px solid #1c1512;padding-bottom:14px}
.cmb{position:absolute;right:50px;bottom:34px;background:#cd3726;color:#f6e9cf;font-weight:800;font-size:42px;padding:10px 30px 16px}
.stripes{position:absolute;left:0;top:612px;width:1920px;height:96px}.stripes i{display:block;height:32px}
.stripes i:nth-child(1){background:#cd3726}.stripes i:nth-child(2){background:#e8812f}.stripes i:nth-child(3){background:#f2b73f}
.wm{position:absolute;left:0;top:330px;width:1920px;text-align:center;font-weight:900;font-size:210px;line-height:1.1;color:#f6e9cf}.wm span{color:#f2b73f}
.sub{position:absolute;left:660px;top:780px;width:600px;background:#cd3726;color:#f6e9cf;font-weight:900;font-size:80px;line-height:1;text-align:center;padding:30px 0 42px}
"""
CARDCSS = CSS + """.card{position:absolute;inset:0;overflow:hidden}
.ctx{position:absolute;right:110px;top:0;width:1000px;height:1080px}
.part{position:absolute;right:0;top:250px;font-weight:700;font-size:58px;color:#f6e9cf;white-space:nowrap}
.ttl{position:absolute;right:0;white-space:nowrap;text-align:right;font-weight:900;color:#f2b73f;line-height:1;text-shadow:0 8px 0 #5a2f1b}
.cstr{position:absolute;left:0;width:1920px;height:96px;bottom:150px}.cstr i{display:block;height:32px}
.cstr i:nth-child(1){background:#f6e9cf}.cstr i:nth-child(2){background:#f2b73f}.cstr i:nth-child(3){background:#0f4c50}
.cimg{position:absolute}
.cr{position:absolute;left:130px;top:215px;width:1660px;columns:2;column-gap:70px;font:600 25px/1.32 "Barlow Condensed",sans-serif;color:#f6e9cf}
.cr p{break-inside:avoid;margin-bottom:3px}.cr b{display:block;color:#f2b73f;font:800 34px "Besley",serif;margin:10px 0 4px}
.crh{position:absolute;left:130px;top:80px;font-weight:900;font-size:84px;color:#f2b73f}
.slot{position:absolute;border:8px solid #f6e9cf;background:#0b3538}
.esl{position:absolute;font-weight:800;font-size:50px;color:#f6e9cf;text-align:center}
"""
WRAP = """<!doctype html><html><head><meta charset="UTF-8"></head><body><template>
<style>{css}</style>
<div id="root" data-composition-id="{id}" data-start="0" data-duration="{d}" data-width="1920" data-height="1080">
{body}
</div>
<script>
(() => {{ const tl = gsap.timeline({{ paused: true }});
{js}window.__timelines = window.__timelines || {{}}; window.__timelines["{id}"] = tl; }})();
</script>
</template></body></html>
"""


def gfn(name):
    f = getattr(gfx, "g_" + name, None) if gfx else None
    f = f or getattr(graphics, "g_" + name, None)
    if not f: raise KeyError(f"no graphic g_{name} in episodes/{EP.name}/gfx.py or tools/graphics.py")
    return f


def esc(s): return html.escape(s, quote=True)


def cred(s):
    if s["k"] == "v": m = META.get(s["s"]); return (f"{m['ch'].strip()} / YouTube" if m["ch"].strip() else "YouTube") if m else ""
    if s["k"] == "p":
        p = PRBY.get(s["s"]); a = re.sub(r"^Photo by |\(.*?\)|https?://\S+", "", p["artist"]).strip(" ,;") if p and not p["artist"].startswith("No machine") else ""
        return f"{a[:38]} / Wikimedia" if a else "Wikimedia Commons"
    return ""


def comp(seg, cid, L, t0, t1):
    """One sub-composition = a run of shots."""
    d = r2(t1 - t0); H, J = [], []
    for q, s in enumerate(L):
        i = f"{cid}-{q}-"; t, D = r2(s["t"] - t0), s["d"]; trk = 1; A = f'class="clip shot" data-start="{t}" data-duration="{D}" data-track-index="{trk}"'; full = True
        if s["k"] == "v":
            full = s["fullw"]; H.append(f'<video id="{i}v" class="clip {"vf" if full else "v43"}" src="assets/clips/{s["file"]}" data-start="{t}" data-duration="{D}" data-track-index="{trk}" muted playsinline preload="metadata"></video>')
            if not full: H.append(f'<div id="{i}e" class="clip edge" data-start="{t}" data-duration="{D}" data-track-index="2" data-layout-allow-overflow></div>')
        elif s["k"] == "p":
            w, h = Image.open(photo(s["s"])).size; m = s["m"]; ar = w / h
            if s.get("pr") or ar < 1.2:
                full = True; hh = 900 if ar < 1 else 820; ww = int(hh * ar); ww, hh = (1500, int(1500 / ar)) if ww > 1500 else (ww, hh)
                H.append(f'<div id="{i}p" {A}><img class="bg" src="assets/tex/{"red" if s["n"] % 2 else "petrol"}.jpg" alt=""><div class="pr" id="{i}i" style="left:{960-ww//2-22}px;top:{540-hh//2-22}px;width:{ww+44}px;height:{hh+44}px"><img src="assets/photos/{s["s"]}.jpg" alt=""></div></div>')
                a, b = ("1.07", "1") if m == "out" else ("1", "1.07"); J.append(f'tl.fromTo("#{i}i",{{scale:{a},rotation:-2}},{{scale:{b},rotation:-.6,duration:{D},ease:"none"}},{t});\n')
            else:
                H.append(f'<div id="{i}p" {A}><img class="ph" id="{i}i" src="assets/photos/{s["s"]}.jpg" alt=""></div>')
                F = {"in": ("scale:1.0", "scale:1.1"), "out": ("scale:1.12", "scale:1.02"), "l": ("scale:1.12,x:90", "scale:1.12,x:-90"), "r": ("scale:1.12,x:-90", "scale:1.12,x:90"), "u": ("scale:1.12,y:50", "scale:1.12,y:-50"), "d": ("scale:1.12,y:-50", "scale:1.12,y:50")}[m]
                J.append(f'tl.fromTo("#{i}i",{{{F[0]}}},{{{F[1]},duration:{D},ease:"none"}},{t});\n')
        else:
            c = seg.cue(s); x = NS(i=i, t=t, d=D, cue=lambda w, c=c: c(w) - t0); h_, j_ = gfn(s["s"])(x); H.append(f'<div id="{i}p" {A}>{h_}</div>'); J.append(j_)
        k = cred(s)
        if k: H.append(f'<div id="{i}oc" class="clip cred{" f" if full else ""}" data-start="{t}" data-duration="{D}" data-track-index="3">{esc(k)}</div>')
        # overlays may run past their shot, up to the next overlay or the end of this composition
        nx = next((r2(o["t"] - t0) for o in L[q + 1:] if any(z in o for z in ("num", "lab", "st", "yr")) or o["k"] == "g"), d)
        def od(want): return r2(min(max(D, want), nx - t) - .04)
        if "num" in s:
            n, nm = s["num"]; e = od(3.2); H.append(f'<div id="{i}on" class="clip" style="position:absolute;inset:0;z-index:6" data-start="{t}" data-duration="{e}" data-track-index="4"><div class="num" id="{i}onn"><b>{n}</b><span>{esc(nm)}</span></div></div>')
            J.append(f'tl.fromTo("#{i}onn",{{x:-1300}},{{x:0,duration:.4,ease:"power3.out"}},{t+.12:.2f});\n'); seg.ov.append((s["t"] + .1, "num"))
        if "lab" in s:
            a, b = s["lab"]; e = od(1.2); H.append(f'<div id="{i}ol" class="clip" style="position:absolute;inset:0;z-index:6" data-start="{t}" data-duration="{e}" data-track-index="4"><div class="lab" id="{i}oll">{esc(a)}{f"<small>{esc(b)}</small>" if b else ""}</div></div>')
            J.append(f'tl.fromTo("#{i}oll",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.25,ease:"power3.out"}},{t+.05:.2f});\n')
        if "yr" in s:
            e = od(2.4); H.append(f'<div id="{i}oy" class="clip yr" data-start="{t}" data-duration="{e}" data-track-index="5"><svg id="{i}oyy" viewBox="0 0 330 330"><path d="M0 0 H320 L0 320Z" fill="#cd3726"/><path d="M320 0 H330 L0 330 V320Z" fill="#f2b73f"/><text x="104" y="132" transform="rotate(-45 104 112)" text-anchor="middle" font-family="Besley" font-weight="900" font-size="{76 if len(s["yr"]) < 5 else 66}" fill="#f6e9cf">{s["yr"]}</text></svg></div>')
            J.append(f'tl.fromTo("#{i}oyy",{{x:-330,y:-330}},{{x:0,y:0,duration:.35,ease:"power3.out"}},{t+.05:.2f});\n')
        if "st" in s:
            a, b = s["st"]; e = od(2.2); dl = min(.55, D * .3); H.append(f'<div id="{i}os" class="clip" style="position:absolute;inset:0;z-index:6" data-start="{t}" data-duration="{e}" data-track-index="6"><div class="st" id="{i}oss"><div>{esc(a)}<small>{esc(b)}</small></div></div></div>')
            J.append(f'tl.fromTo("#{i}oss",{{scale:2.2,opacity:0,rotation:-14}},{{scale:1,opacity:1,rotation:-5,duration:.22,ease:"power3.in"}},{t+dl:.2f});\n'); seg.ov.append((s["t"] + dl + .18, "stamp"))
    return WRAP.format(css=CSS, id=cid, d=d, body="\n".join(H), js="".join(J))


def card(cid, key, d):
    part, T, img, w, left, bot = edit.CARDS[key]; main = key == "main"; iw, ih = Image.open(R / f"brand/card/{img}.png").size; big = 150 if main else (200 if max(map(len, T)) <= 9 else 150 if len(T) == 2 and max(map(len, T)) <= 12 else 172 if len(T) == 3 else 132)
    y0 = 120 if main else {1: 330, 2: 215, 3: 200}[len(T)]
    ttl = "".join(f'<div class="ttl" id="{cid}-t{k}" style="top:{y0+k*(big*1.12):.0f}px;font-size:{big}px">{esc(t)}</div>' for k, t in enumerate(T))
    body = f'''<div class="card" id="{cid}-c" data-layout-allow-overflow><img class="bg" src="assets/tex/red.jpg" alt=""><div class="cstr" id="{cid}-s"><i></i><i></i><i></i></div>
<img class="cimg" id="{cid}-i" src="assets/card/{img}.png" alt="" style="left:{left}px;bottom:{bot}px;width:{w}px;height:{int(w*ih/iw)}px" data-layout-allow-overflow>
<div class="ctx" id="{cid}-x"><div class="part" id="{cid}-p" style="{'' if main else 'top:'+str(y0-92)+'px'}{'top:'+str(int(y0+2*big*1.12+20))+'px;font-size:78px;font-weight:900' if main else ''}">{esc(part)}</div>{ttl}</div></div>'''
    js = (f'tl.fromTo("#{cid}-c",{{y:-1080,filter:"blur(14px)"}},{{y:0,filter:"blur(0px)",duration:.38,ease:"power3.out"}},0);\n'
          f'tl.fromTo("#{cid}-s",{{x:-1920}},{{x:0,duration:.55,ease:"power3.inOut"}},.2);\n'
          f'tl.fromTo("#{cid}-i",{{x:-260}},{{x:0,duration:.6,ease:"power3.out"}},.15);\ntl.to("#{cid}-i",{{x:46,duration:{d-.75:.2f},ease:"none"}},.75);\n'
          + "".join(f'tl.fromTo("#{cid}-t{k}",{{y:70,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"back.out(1.5)"}},{.4+.12*k:.2f});\n' for k in range(len(T)))
          + f'tl.fromTo("#{cid}-p",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3}},.75);\ntl.fromTo("#{cid}-x",{{scale:1,transformOrigin:"100% 50%"}},{{scale:1.03,transformOrigin:"100% 50%",duration:{d-.8:.2f},ease:"none"}},.8);\n')
    return WRAP.format(css=CARDCSS, id=cid, d=d, body=body, js=js)


def endcard(cid, d, used_v, used_p):
    a = 8.0 if d > 12 else 0.0   # end screen (wordmark + two video slots) only when the end part is long enough for it
    vs = sorted({META[s]["ch"] for s in used_v if s in META and META[s]["ch"].strip()}, key=str.lower)
    ps = sorted({(re.sub(r"^Photo by |\(.*?\)|https?://\S+", "", PRBY[p]["artist"]).strip(" ,;")[:34] or "Unknown") + ", " + PRBY[p]["lic"] for p in used_p if p in PRBY and not PRBY[p]["artist"].startswith("No machine")}, key=str.lower)
    mus = ", ".join(x["music"].replace("_", " ") for x in edit.ACTS)
    screen = f'''<div id="{cid}-a" class="clip shot" data-start="0" data-duration="{a}" data-track-index="1"><img class="bg" src="assets/tex/petrol.jpg" alt=""><div class="stripes" style="top:214px;height:48px"><i style="height:16px"></i><i style="height:16px"></i><i style="height:16px"></i></div><div class="wm" id="{cid}-w" style="top:52px;font-size:130px"><span>Retro</span> Replay</div>
<div class="slot" id="{cid}-1" style="left:150px;top:360px;width:770px;height:433px"></div><div class="slot" id="{cid}-2" style="left:1000px;top:360px;width:770px;height:433px"></div><div class="esl" style="left:150px;top:830px;width:770px">Watch next</div><div class="esl" style="left:1000px;top:830px;width:770px">More from the garage</div></div>''' if a else ""
    body = screen + f'''<div id="{cid}-b" class="clip shot" data-start="{a}" data-duration="{d-a}" data-track-index="1"><img class="bg" src="assets/tex/petrol.jpg" alt=""><div class="crh">Credits</div><div class="cr" id="{cid}-cr"><b>Music</b><p>{esc(mus)}. Kevin MacLeod (incompetech.com), CC BY 4.0</p><b>Period footage, via YouTube</b><p>{esc(" · ".join(vs))}</p><b>Photographs, via Wikimedia Commons</b><p>{esc(" · ".join(ps))}</p></div></div>'''
    js = ((f'tl.fromTo("#{cid}-w",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.4}},.1);\n' + "".join(f'tl.fromTo("#{cid}-{k}",{{scale:.8,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(1.4)"}},{.2+.15*k:.2f});\n' for k in (1, 2)) if a else "")
          + f'tl.fromTo("#{cid}-cr",{{y:30}},{{y:-10,duration:{d-a},ease:"none"}},{a});\n')
    return WRAP.format(css=CARDCSS, id=cid, d=d, body=body, js=js)


def chunks(seg):
    """group shots into compositions of roughly 25-35 s, cutting only where a shot starts and no overlay is cut short"""
    out = []; cur = []
    for s in seg.shots:
        gap = cur and abs(cur[-1]["e"] - s["t"]) > .02
        if cur and (gap or (s["t"] - cur[0]["t"] > 24 and s["n"] != cur[-1]["n"])): out.append(cur); cur = []
        cur.append(s)
    out.append(cur); return out


def project(pid, dur, hosts, audio_, borders, title):
    P = (EP / "full") if pid == "full" else (EP / "segments" / pid); (P / "compositions").mkdir(parents=True, exist_ok=True)
    for f in (P / "compositions").glob("*.html"): f.unlink()
    (P / "compositions/borders.html").write_text(WRAP.format(css="#root{position:absolute;inset:0;overflow:hidden;width:1920px;height:1080px;background:#0e4246}.bd{position:absolute;left:-60px;top:-540px;width:2040px;height:2160px;background:url('assets/tex/border.png')}", id="borders", d=dur, body='<div class="bd" id="bd" data-layout-allow-overflow></div>', js=f'tl.fromTo("#bd",{{y:0}},{{y:540,duration:{max(dur, 1):.2f},ease:"none"}},0);\n' if dur < 200 else f'tl.fromTo("#bd",{{y:0}},{{y:270,duration:40,ease:"none",repeat:{int(dur//40)}}},0);\n'), "utf8")
    h = [f'<div id="h-borders" class="clip" data-composition-id="borders" data-composition-src="compositions/borders.html" data-start="0" data-duration="{dur}" data-track-index="0" data-width="1920" data-height="1080" style="z-index:0"></div>']
    for cid, t, d, code in hosts:
        (P / "compositions" / f"{cid}.html").write_text(code, "utf8")
        h.append(f'<div id="h-{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{r2(t)}" data-duration="{r2(d)}" data-track-index="1" data-width="1920" data-height="1080" style="z-index:2"></div>')
        for a in set(re.findall(r'assets/(clips|photos|thumb|card|tex)/([^"\')]+)', code)):
            link({"clips": CACHE / "clips", "photos": CACHE / "photos", "thumb": EP / "thumb", "card": R / "brand/card", "tex": R / "brand/tex"}[a[0]] / a[1], P / "assets" / a[0] / a[1])
    link(R / "brand/tex/border.png", P / "assets/tex/border.png"); link(SH / "lib/gsap.min.js", P / "assets/lib/gsap.min.js")
    for f in ("Besley.ttf", "BarlowCondensed-SemiBold.ttf", "BarlowCondensed-ExtraBold.ttf"): link(SH / "fonts" / f, P / "assets/fonts" / f)
    for aid, f, t, d, v, tr in audio_: h.append(f'<audio id="{aid}" class="clip" src="{f}" data-start="{r2(t)}" data-duration="{r2(d)}" data-volume="{v}" data-track-index="{tr}"></audio>')
    (P / "index.html").write_text(f'''<!doctype html>
<html lang="en" data-resolution="landscape"><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080"><title>{esc(title)}</title>
<script src="assets/lib/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1920px;height:1080px;overflow:hidden;background:#0e4246}}#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:#0e4246}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
{chr(10).join(h)}
</div><script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>''', "utf8")
    (P / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=1))
    (P / "package.json").write_text(json.dumps({"name": pid.lower(), "private": True, "type": "module"}, indent=1))
    return P


THUMBS = getattr(edit, "THUMBS", {})   # countdown-grid tiles, per episode, in edit.py


def thumbs():
    for n, v in THUMBS.items():
        o = EP / f"thumb/{n:02d}.jpg"; o.parent.mkdir(exist_ok=True)
        if o.exists(): continue
        if v[0] == "p": im = Image.open(RES / "photos/img" / f"{v[1]}.jpg").convert("RGB")
        else:
            x, y, w, h = active(v[1], v[2], 1); t = CACHE / "_th.png"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(v[2]), "-i", str(SRC / f"{v[1]}.mp4"), "-frames:v", "1", "-vf", f"crop={w}:{h}:{x}:{y}", str(t)], check=True); im = Image.open(t).convert("RGB")
        T = 350 / 234; w, h = im.size; nw, nh = (int(h * T), h) if w / h > T else (w, int(w / T)); im.crop(((w - nw) // 2, (h - nh) // 2, (w + nw) // 2, (h + nh) // 2)).resize((700, 468), Image.LANCZOS).save(o, quality=86)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    segs = [Seg(a) for a in edit.ACTS]; tot = sum(s.dur for s in segs)
    allshots = [s for g in segs for s in g.shots]
    for s in allshots:
        if s["k"] == "v":
            s["in"] = s.pop("t0", None) if False else next(x["t"] for x in edit.E[s["n"]] if x["k"] == "v" and x["s"] == s["s"] and x.get("at") == s.get("at"))
            if "--plan" in sys.argv:
                t, sp = fit(s["s"], s["in"], s["d"] + .1)
                if sp < .6: PROB.append(f"sc{s['n']} {s['s']}@{s['in']}: speed {sp:.2f} for {s['d']}s")
        if s["k"] == "p" and not (RES / "photos/img" / f"{s['s']}.jpg").exists(): PROB.append(f"sc{s['n']} photo missing {s['s']}")
    print(f"total {tot:.1f}s = {int(tot//60)}:{tot%60:04.1f} | {len(allshots)} shots, mean {sum(s['d'] for s in allshots)/len(allshots):.2f}s | " + " ".join(f"{k}:{sum(s['k']==k for s in allshots)}" for k in "vpg"))
    if "--plan" in sys.argv: print("\n".join(PROB)); sys.exit()
    want = [g for g in segs if not args or any(g.id.startswith(a) for a in args)]; full = not args or "full" in args
    todo = segs if full else want; thumbs()
    V = [s for g in todo for s in g.shots if s["k"] == "v"]; seen = {}
    with ThreadPoolExecutor(5) as ex: list(ex.map(clip, V))
    _geo.write_text(json.dumps({k: [int(z) for z in v] for k, v in GEO.items()}))
    H, AU, t = [], [], 0.0; uv = {s["s"] for s in allshots if s["k"] == "v"}; up = {s["s"] for s in allshots if s["k"] == "p"}
    for k, g in enumerate(segs):
        if g in todo:
            hosts = [(f"s{k}-card{j}", a, d, card(f"s{k}-card{j}", key, d)) for j, (a, d, key) in enumerate(g.cards)]
            for j, L in enumerate(chunks(g)): hosts.append((f"s{k}-c{j:02d}", L[0]["t"], L[-1]["e"] - L[0]["t"], comp(g, f"s{k}-c{j:02d}", L, L[0]["t"], L[-1]["e"])))
            if hasattr(g, "end"): hosts.append((f"s{k}-end", g.end[0], g.end[1], endcard(f"s{k}-end", g.end[1], uv, up)))
            hosts.sort(key=lambda h: h[1]); ad = CACHE / "audio" / g.id; audio(g, ad)
            if g in want:
                P = project(g.id, g.dur, hosts, [("vo", "assets/audio/vo.wav", 0, g.dur, 1, 10), ("music", "assets/audio/music.wav", 0, g.dur, 1, 11), ("sfx", "assets/audio/sfx.wav", 0, g.dur, 1, 12)], 0, g.id)
                for f in ("vo", "music", "sfx"): link(ad / f"{f}.wav", P / f"assets/audio/{f}.wav")
                print("built", g.id, f"{g.dur:.2f}s", len(hosts), "compositions", flush=True)
            H += [(c, a + t, d, code) for c, a, d, code in hosts]; AU += [(f"{f}{k}", f"assets/audio/{g.id}-{f}.wav", t, g.dur, 1, 10 + j) for j, f in enumerate(("vo", "music", "sfx"))]
        t = r2(t + g.dur)
    if full:
        P = project("full", r2(t), H, AU, 0, getattr(edit, "TITLE", EP.name))
        for g in segs:
            for f in ("vo", "music", "sfx"): link(CACHE / "audio" / g.id / f"{f}.wav", P / f"assets/audio/{g.id}-{f}.wav")
        print("built full", r2(t))
    print("\n".join(dict.fromkeys(PROB)))
