"""Prepare all local images, pre-blurred backdrops, shared brand assets, and stills for seg-00-intro."""
import os
import shutil
import subprocess
from PIL import Image, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEG = os.path.join(ROOT, "segments", "seg-00-intro")
ASSETS = os.path.join(SEG, "assets")
IMGS = os.path.join(ASSETS, "images")
AUD = os.path.join(ASSETS, "audio")
SFX = os.path.join(ASSETS, "sfx")

for d in (IMGS, AUD, SFX):
    os.makedirs(d, exist_ok=True)

# 1. Copy shared assets (film border, workbench, SVG emblem, BGM, SFX)
shutil.copy2(os.path.join(ROOT, "assets_shared", "film-frame-16mm.png"), os.path.join(IMGS, "film-frame-16mm.png"))
shutil.copy2(os.path.join(ROOT, "assets_shared", "workbench-desk.jpg"), os.path.join(IMGS, "workbench-desk.jpg"))
shutil.copy2(os.path.join(ROOT, "assets_shared", "rare-emblem.svg"), os.path.join(IMGS, "rare-emblem.svg"))
shutil.copy2(os.path.join(ROOT, "assets_shared", "sfx", "bgm-intro-driving.wav"), os.path.join(AUD, "bgm-intro-driving.wav"))

for fn in os.listdir(os.path.join(ROOT, "assets_shared", "sfx")):
    if fn.startswith("sfx-"):
        shutil.copy2(os.path.join(ROOT, "assets_shared", "sfx", fn), os.path.join(SFX, fn))

# 2. Copy high-res Wikimedia CC BY-SA 2.0 photos & PDF archival photos
shutil.copy2(os.path.join(ROOT, "work", "cc_images", "BobGliddenDragster1987.jpg"), os.path.join(IMGS, "glidden-1987-tbird.jpg"))
shutil.copy2(os.path.join(ROOT, "work", "cc_images", "BobGliddenWorking2005.jpg"), os.path.join(IMGS, "glidden-working-2005.jpg"))

pdf_map = {
    "img_01_356x252.png": "pdf-glidden-tv-191.png",
    "img_02_468x351.png": "pdf-glidden-wheelsup.png",
    "img_03_468x373.png": "pdf-glidden-milan-ihra.png",
    "img_06_468x322.png": "pdf-ford-trophies-spread.png",
    "img_10_468x312.png": "pdf-glidden-bw-garage.png",
    "img_12_468x276.png": "pdf-glidden-tbird-launch.png",
    "img_13_468x297.png": "pdf-glidden-engine-crew.png",
}
for src_fn, dst_fn in pdf_map.items():
    src_p = os.path.join(ROOT, "work", "pdf_images", src_fn)
    if os.path.exists(src_p):
        shutil.copy2(src_p, os.path.join(IMGS, dst_fn))

# 3. Extract crisp stills from our verified 1987 Darlington clips
raw = os.path.join(ROOT, "work", "raw_clips")
stills = [
    ("darl_glidden_interview.mp4", "1.5", "still-darl-pan.jpg"),
    ("darl_glidden_interview.mp4", "13.0", "still-darl-glidden-face.jpg"),
    ("darl_glidden_interview.mp4", "22.0", "still-darl-glidden-199.jpg"),
    ("darl_glidden_interview.mp4", "36.0", "still-darl-glidden-launch.jpg"),
    ("darl_smith_kuhlmann.mp4", "144.2", "still-kuhlmann-camaro.jpg"),
    ("darl_smith_kuhlmann.mp4", "137.0", "still-kuhlmann-face.jpg"),
    ("darl_smith_kuhlmann.mp4", "108.0", "still-darl-crowds.jpg"),
    ("darl_kuhlmann_intro.mp4", "7.5", "still-darl-ihra-title.jpg"),
    ("darl_smith_kuhlmann.mp4", "45.0", "still-darl-race.jpg"),
]
for clip_fn, ss, out_fn in stills:
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-ss", ss, "-i", os.path.join(raw, clip_fn),
        "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080",
        "-frames:v", "1", "-q:v", "2", os.path.join(IMGS, out_fn),
    ], check=True)

# 4. Pre-generate optical-blurred & dimmed 1920x1080 backdrops (zero runtime CSS filter overhead!)
blur_sources = [
    ("still-darl-pan.jpg", "bg-blur-darl.jpg", 24, 0.42),
    ("glidden-1987-tbird.jpg", "bg-blur-tbird.jpg", 26, 0.36),
    ("still-kuhlmann-camaro.jpg", "bg-blur-camaro.jpg", 26, 0.38),
    ("still-darl-race.jpg", "bg-blur-race.jpg", 24, 0.36),
    ("still-darl-crowds.jpg", "bg-blur-crowds.jpg", 22, 0.38),
    ("glidden-working-2005.jpg", "bg-blur-garage.jpg", 26, 0.34),
]
for src_fn, dst_fn, rad, bright in blur_sources:
    im = Image.open(os.path.join(IMGS, src_fn)).convert("RGB")
    # Center-crop to 16:9 and resize 1920x1080
    tw, th = 1920, 1080
    iw, ih = im.size
    scale = max(tw / iw, th / ih)
    im = im.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = (im.width - tw) // 2
    top = (im.height - th) // 2
    im = im.crop((left, top, left + tw, top + th))
    im = im.filter(ImageFilter.GaussianBlur(radius=rad))
    im = ImageEnhance.Brightness(im).enhance(bright)
    im.save(os.path.join(IMGS, dst_fn), quality=90)

print("Prepared seg-00-intro images & pre-blurred backdrops:", len(os.listdir(IMGS)))
