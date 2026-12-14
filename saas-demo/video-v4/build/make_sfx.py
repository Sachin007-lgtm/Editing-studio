"""Synthesises the v4 sound-effect pack (48 kHz stereo WAV) from scratch.

Run: python build/make_sfx.py  -> assets/sfx/*.wav
Every sound is generated from noise/oscillators with a fixed seed, so it is original and repeatable.
"""
import os
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt
from scipy.io import wavfile

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "sfx")
rng = np.random.default_rng(7)


def t_axis(d):
    return np.arange(int(SR * d)) / SR


def env_ad(n, a, d_curve=3.0):
    """attack fraction a, exponential-ish decay"""
    x = np.linspace(0, 1, n)
    e = np.where(x < a, x / max(a, 1e-6), np.exp(-d_curve * (x - a) / (1 - a + 1e-9)))
    return e


def bandsweep(noise, f0, f1, q=1.2):
    """time-varying band-pass by processing in short blocks"""
    n = len(noise)
    out = np.zeros(n)
    blk = 512
    for i in range(0, n, blk):
        f = f0 * (f1 / f0) ** (i / n)
        lo, hi = f / (1 + 1 / q), min(f * (1 + 1 / q), SR / 2 - 100)
        sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
        seg = noise[max(0, i - 2048): i + blk]
        y = sosfilt(sos, seg)[-min(blk, n - i):]
        out[i:i + len(y)] = y
    return out


def stereo(x, pan_from=0.0, pan_to=0.0, width=0.0):
    n = len(x)
    p = np.linspace(pan_from, pan_to, n)
    l = x * np.cos((p + 1) * np.pi / 4)
    r = x * np.sin((p + 1) * np.pi / 4)
    if width:
        d = int(width * SR / 1000)
        r = np.concatenate([np.zeros(d), r[:-d]]) if d else r
    return np.stack([l, r], 1)


def norm(x, peak_db=-3.0):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * 10 ** (peak_db / 20)


def save(name, x, peak_db=-3.0):
    x = norm(x, peak_db)
    fade = int(0.004 * SR)
    x[:fade] *= np.linspace(0, 1, fade)[:, None] if x.ndim == 2 else np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)[:, None] if x.ndim == 2 else np.linspace(1, 0, fade)
    wavfile.write(os.path.join(OUT, name), SR, (x * 32767).astype(np.int16))
    print(name, f"{len(x)/SR:.2f}s")


def whoosh(d, f0, f1, pan0, pan1, a=0.45, name="w.wav", air=0.35):
    n = int(SR * d)
    nz = rng.standard_normal(n + 4096)[4096:]
    body = bandsweep(np.concatenate([np.zeros(4096), nz]), f0, f1, q=1.6)[4096:] if False else bandsweep(nz, f0, f1, q=1.6)
    hiss = sosfilt(butter(2, 5000, "high", fs=SR, output="sos"), nz) * air
    x = (body + hiss) * env_ad(n, a, 4.0) ** 1.4
    save(name, stereo(x, pan0, pan1, width=0.6), -4)


def ui_click(name, f=2600, body=180, d=0.09):
    t = t_axis(d)
    tick = np.sin(2 * np.pi * f * t) * np.exp(-t * 90) + 0.5 * np.sin(2 * np.pi * f * 1.51 * t) * np.exp(-t * 140)
    thump = np.sin(2 * np.pi * body * t) * np.exp(-t * 45) * 0.8
    trans = rng.standard_normal(len(t)) * np.exp(-t * 900) * 0.4
    save(name, stereo(tick + thump + trans), -6)


def type_tick(name, seed):
    r = np.random.default_rng(seed)
    t = t_axis(0.05)
    f = 3200 + r.uniform(-500, 500)
    x = r.standard_normal(len(t)) * np.exp(-t * 400)
    x = sosfilt(butter(2, [f * 0.6, f * 1.6], "band", fs=SR, output="sos"), x)
    x += 0.3 * np.sin(2 * np.pi * 220 * t) * np.exp(-t * 120)
    save(name, stereo(x, r.uniform(-0.2, 0.2), r.uniform(-0.2, 0.2)), -12)


def bubble(name, f0=420, f1=1100, d=0.12):
    t = t_axis(d)
    f = f0 * (f1 / f0) ** (t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * env_ad(len(t), 0.08, 5.0)
    x += 0.25 * np.sin(2 * ph) * env_ad(len(t), 0.05, 7.0)
    save(name, stereo(x), -7)


def riser(name, d=1.4):
    n = int(SR * d)
    t = t_axis(d)
    nz = rng.standard_normal(n)
    sw = bandsweep(nz, 300, 7000, q=2.2)
    f = 180 * (4) ** (t / d)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * 0.2
    e = (t / d) ** 2.2
    x = (sw + tone) * e
    x[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))
    save(name, stereo(x, -0.3, 0.3, 0.8), -5)


def sub_hit(name, d=1.6):
    t = t_axis(d)
    f = 38 + 90 * np.exp(-t * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    click = rng.standard_normal(len(t)) * np.exp(-t * 60)
    click = sosfilt(butter(2, 2500, "low", fs=SR, output="sos"), click) * 0.6
    air = sosfilt(butter(2, 3000, "high", fs=SR, output="sos"), rng.standard_normal(len(t))) * np.exp(-t * 6) * 0.12
    x = np.tanh((body + click) * 1.6) + air
    save(name, stereo(x, 0, 0, 0.4), -2)


def bell(name, notes=(1318.5, 1975.5), d=1.3, gap=0.09):
    t = t_axis(d)
    x = np.zeros(len(t))
    for k, f in enumerate(notes):
        s = int(k * gap * SR)
        tt = t[: len(t) - s]
        mod = np.sin(2 * np.pi * f * 3.5 * tt) * 1.2 * np.exp(-tt * 9)
        car = np.sin(2 * np.pi * f * tt + mod) * np.exp(-tt * 3.2)
        x[s:] += car * (0.8 if k else 1.0)
    save(name, stereo(x, -0.15, 0.15, 0.5), -6)


def sparkle(name, d=0.9):
    t = t_axis(d)
    x = np.zeros(len(t))
    r = np.random.default_rng(11)
    for i in range(16):
        s = int(r.uniform(0, 0.45) * SR)
        f = r.uniform(3500, 9000)
        tt = t[: len(t) - s]
        x[s:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * r.uniform(12, 25)) * r.uniform(0.3, 1)
    save(name, stereo(x, -0.5, 0.5, 1.2), -9)


def swish(name, d=0.22, f0=1800, f1=600):
    n = int(SR * d)
    nz = rng.standard_normal(n)
    x = bandsweep(nz, f0, f1, q=1.4) * env_ad(n, 0.25, 5.0)
    save(name, stereo(x, 0.4, -0.4, 0.5), -7)


def count_tick(name):
    t = t_axis(0.035)
    x = np.sin(2 * np.pi * 4200 * t) * np.exp(-t * 220)
    save(name, stereo(x), -14)


def thock(name):
    """soft low 'card lands' thud"""
    t = t_axis(0.25)
    f = 120 + 160 * np.exp(-t * 40)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22)
    x += sosfilt(butter(2, 1800, "low", fs=SR, output="sos"), rng.standard_normal(len(t))) * np.exp(-t * 80) * 0.5
    save(name, stereo(x), -6)


def error_buzz(name):
    """muted two-tone 'no' blip for expired/unpaid flags"""
    t = t_axis(0.32)
    x = np.zeros(len(t))
    for k, f in enumerate((392, 311)):
        s = int(k * 0.12 * SR)
        tt = t[: len(t) - s]
        x[s:] += np.sign(np.sin(2 * np.pi * f * tt)) * 0.25 * np.exp(-tt * 18)
    x = sosfilt(butter(2, 1600, "low", fs=SR, output="sos"), x)
    save(name, stereo(x), -9)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    whoosh(0.45, 400, 3500, -0.6, 0.6, 0.55, "whoosh-fast.wav")
    whoosh(0.8, 250, 2600, 0.5, -0.5, 0.5, "whoosh-long.wav")
    whoosh(0.35, 2600, 500, 0.3, -0.3, 0.25, "whoosh-out.wav", air=0.2)
    ui_click("click.wav")
    ui_click("click-soft.wav", f=1900, body=140, d=0.08)
    for i in range(4):
        type_tick(f"type-{i}.wav", 100 + i)
    bubble("pop.wav")
    bubble("pop-low.wav", 260, 700, 0.14)
    riser("riser.wav", 1.4)
    riser("riser-short.wav", 0.7)
    sub_hit("sub-hit.wav")
    bell("chime.wav")
    bell("chime-success.wav", (1567.98, 2093.0, 2637.0), 1.5, 0.07)
    sparkle("sparkle.wav")
    swish("swish.wav")
    swish("swish-up.wav", 0.25, 600, 2400)
    count_tick("count.wav")
    thock("land.wav")
    error_buzz("flag.wav")
