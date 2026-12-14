"""Generate reusable Rare Car Storys visual brand assets (16mm matte, black grainy overlay, single client BGM, 0 SFX)."""
import os
import random
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED = os.path.join(ROOT, "assets_shared")
CLIENT_BGM = r"c:\Users\sachi\Desktop\audio [music] (1).mp3.mpeg"


def make_16mm_film_border(out_path, w=1920, h=1080):
    """Create a 1920x1080 transparent-center 16mm vintage film matte with organic edge notches."""
    rng = random.Random(1987)
    mask = Image.new("L", (w, h), 255)
    draw = ImageDraw.Draw(mask)
    mx, my = 46, 26
    r = 22
    draw.rounded_rectangle([mx, my, w - mx, h - my], radius=r, fill=0)

    for x in range(mx + 40, w - mx - 40, 28):
        if rng.random() < 0.35:
            draw.rectangle([x, my - 1, x + rng.randint(4, 14), my + rng.randint(2, 6)], fill=255)
        if rng.random() < 0.35:
            draw.rectangle([x, h - my - rng.randint(2, 6), x + rng.randint(4, 14), h - my + 1], fill=255)
    for y in range(my + 40, h - my - 40, 32):
        if rng.random() < 0.4:
            draw.rectangle([mx - 1, y, mx + rng.randint(3, 8), y + rng.randint(5, 16)], fill=255)
        if rng.random() < 0.4:
            draw.rectangle([w - mx - rng.randint(3, 8), y, w - mx + 1, y + rng.randint(5, 16)], fill=255)

    mask = mask.filter(ImageFilter.GaussianBlur(radius=1.1))
    frame = Image.new("RGBA", (w, h), (5, 5, 4, 255))
    frame.putalpha(mask)
    frame.save(out_path)
    print("Generated 16mm film border:", out_path)


def make_black_grainy_vignette(out_path, w=1920, h=1080):
    """Create a dark grainy film vignette overlay matching @rarecarstorys archival mood."""
    rng = np.random.default_rng(1987)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.5) / (w * 0.52)
    ny = (yy - h * 0.5) / (h * 0.55)
    dist = np.sqrt(nx * nx + ny * ny)
    vignette = np.clip((dist - 0.52) / 0.72, 0.0, 1.0) ** 1.55

    # Monochrome dark speckle + base veil (black specks scattered over frame, denser toward perimeter)
    speck = rng.normal(0.0, 1.0, size=(h // 2, w // 2)).astype(np.float32)
    speck = np.repeat(np.repeat(speck, 2, axis=0), 2, axis=1)
    # Dark grain alpha: base subtle grit everywhere + moody dark vignette toward borders
    alpha = np.clip(vignette * 145.0 + np.clip(speck, 0.0, 3.0) * 14.0 + 18.0, 0, 195).astype(np.uint8)
    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[..., 0] = 6
    rgba[..., 1] = 6
    rgba[..., 2] = 7
    rgba[..., 3] = alpha
    Image.fromarray(rgba, mode="RGBA").save(out_path)
    print("Generated black grainy vignette:", out_path)


def make_moving_grain_layer(out_path, w=2400, h=1400):
    """Create an oversized RGBA dark film grain + hairline scratch texture for subtle frame-by-frame drift."""
    rng = np.random.default_rng(2026)
    coarse = rng.random((h // 2, w // 2)).astype(np.float32)
    coarse = np.repeat(np.repeat(coarse, 2, axis=0), 2, axis=1)

    alpha = np.zeros((h, w), dtype=np.float32)
    # Dark film grain dots (~28% coverage with crisp filmic darkness)
    mask_dark = coarse > 0.72
    alpha[mask_dark] = ((coarse[mask_dark] - 0.72) / 0.28) * 58.0
    # Rare dark dust specks
    dust = rng.random((h, w)) > 0.9993
    alpha[dust] = 145.0

    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[..., 0] = 8
    rgba[..., 1] = 8
    rgba[..., 2] = 8
    rgba[..., 3] = np.clip(alpha, 0, 180).astype(np.uint8)
    im = Image.fromarray(rgba, mode="RGBA")
    draw = ImageDraw.Draw(im)
    py_rng = random.Random(77)
    for _ in range(18):
        x = py_rng.randint(80, w - 80)
        y1 = py_rng.randint(0, h - 400)
        y2 = y1 + py_rng.randint(90, 320)
        draw.line([(x, y1), (x + py_rng.randint(-2, 2), y2)], fill=(12, 12, 12, py_rng.randint(45, 95)), width=1)
    im.save(out_path)
    print("Generated moving black grain layer:", out_path)


def build_client_bgm(out_master_wav, out_intro_wav, intro_dur=153.82):
    """Process the single client-provided BGM cleanly (crossfade-looped & smoothly ducked under VO, zero SFX)."""
    if not os.path.exists(CLIENT_BGM):
        raise FileNotFoundError(f"Missing client BGM: {CLIENT_BGM}")
    os.makedirs(os.path.dirname(out_master_wav), exist_ok=True)
    os.makedirs(os.path.dirname(out_intro_wav), exist_ok=True)

    # Normalize master single BGM
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-i", CLIENT_BGM,
        "-af", "loudnorm=I=-16.0:TP=-1.5:LRA=8",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_master_wav,
    ], check=True)

    # Loop 72.4s track smoothly across 153.82s with 5.5s crossfades at low-energy points
    # Segment A: 0->67s, Segment B: 2->67s (len 65), Segment C: 2->45s (len 43) => total ~164s before trim
    # Smooth volume curve: gentle 0.5s fade-in, soft 0.72 under VO, smooth swell to 1.0 in 15.2-17.2s & 49.4-50.6s pauses, smooth 3.5s outro fade
    vol_expr = (
        "0.72"
        "+0.28*between(t,15.2,17.2)*sin(PI*(t-15.2)/2.0)"
        "+0.24*between(t,49.4,50.8)*sin(PI*(t-49.4)/1.4)"
        "+0.28*between(t,151.2,153.82)*sin(PI*min(1,(t-151.2)/2.62))"
    )
    subprocess.run([
        "ffmpeg", "-v", "error", "-y",
        "-i", out_master_wav, "-i", out_master_wav, "-i", out_master_wav,
        "-filter_complex",
        f"[0:a]atrim=0:67.0,asetpts=PTS-STARTPTS[a0];"
        f"[1:a]atrim=2.0:67.0,asetpts=PTS-STARTPTS[a1];"
        f"[2:a]atrim=2.0:45.0,asetpts=PTS-STARTPTS[a2];"
        f"[a0][a1]acrossfade=d=5.5:c1=tri:c2=tri[a01];"
        f"[a01][a2]acrossfade=d=5.5:c1=tri:c2=tri,"
        f"atrim=0:{intro_dur:.2f},"
        f"volume='{vol_expr}':eval=frame,"
        f"afade=t=in:st=0:d=0.55,"
        f"afade=t=out:st={max(0, intro_dur-2.8):.2f}:d=2.8[out]",
        "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_intro_wav,
    ], check=True)
    print("Generated client BGM:", out_master_wav, "and intro loop:", out_intro_wav)


if __name__ == "__main__":
    os.makedirs(SHARED, exist_ok=True)
    make_16mm_film_border(os.path.join(SHARED, "film-frame-16mm.png"))
    make_black_grainy_vignette(os.path.join(SHARED, "black-grain-vignette.png"))
    make_moving_grain_layer(os.path.join(SHARED, "black-grain-layer.png"))
    build_client_bgm(
        os.path.join(SHARED, "bgm-client.wav"),
        os.path.join(ROOT, "segments", "seg-00-intro", "assets", "audio", "bgm-client-intro.wav"),
    )
