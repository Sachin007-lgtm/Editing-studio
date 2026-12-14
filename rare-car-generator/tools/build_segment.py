"""Reusable Rare Car Storys body-segment HyperFrames generator.

Client Style Contract:
  - 0 sound effects (no SFX anywhere)
  - Optional single client BGM (assets_shared/bgm-client.wav) if manifest sets "use_bgm": true
  - Persistent black grainy film vignette + moving black grain overlay + 16mm film border
  - Smooth ease-in and ease-out animations on every shot, photo, and caption (power2.inOut / power3.out)
  - Minimal floating yellow text (no heavy pill boxes) and sparse workbench board usage
"""
import argparse
import json
import os
import shutil
import subprocess
from PIL import Image, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED = os.path.join(ROOT, "assets_shared")


def ensure_blur(img_path, out_blur_path, rad=24, bright=0.38):
    im = Image.open(img_path).convert("RGB")
    tw, th = 1920, 1080
    scale = max(tw / im.width, th / im.height)
    im = im.resize((int(im.width * scale), int(im.height * scale)), Image.Resampling.LANCZOS)
    l = (im.width - tw) // 2
    t = (im.height - th) // 2
    im = im.crop((l, t, l + tw, t + th)).filter(ImageFilter.GaussianBlur(radius=rad))
    im = ImageEnhance.Brightness(im).enhance(bright)
    im.save(out_blur_path, quality=90)


def prepare_body_bgm(out_wav, dur):
    master = os.path.join(SHARED, "bgm-client.wav")
    if not os.path.exists(master):
        return None
    os.makedirs(os.path.dirname(out_wav), exist_ok=True)
    # Stream-loop master seamlessly with fade-in and fade-out
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", master,
        "-t", f"{dur:.2f}",
        "-af", f"volume=0.72,afade=t=in:st=0:d=0.6,afade=t=out:st={max(0, dur-2.5):.2f}:d=2.5",
        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav,
    ], check=True)
    return out_wav


def build_body_segment(manifest_path):
    m = json.load(open(manifest_path, encoding="utf-8"))
    seg_dir = os.path.dirname(os.path.abspath(manifest_path))
    assets = os.path.join(seg_dir, "assets")
    imgs = os.path.join(assets, "images")
    comps = os.path.join(seg_dir, "compositions")
    for d in (imgs, comps, os.path.join(assets, "clips"), os.path.join(assets, "audio")):
        os.makedirs(d, exist_ok=True)

    for fn in ("film-frame-16mm.png", "workbench-desk.jpg", "rare-emblem.svg"):
        src_f = os.path.join(SHARED, fn)
        if os.path.exists(src_f):
            shutil.copy2(src_f, os.path.join(imgs, fn))
    ov_src = os.path.join(SHARED, "overlay_wjzb_160s.mp4")
    if os.path.exists(ov_src):
        # Trim or loop overlay cleanly to cover segment duration
        ov_dst = os.path.join(assets, "clips", "overlay_wjzb.mp4")
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", ov_src,
            "-t", f"{float(m['duration']) + 2:.2f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", "30", "-g", "30", "-keyint_min", "30",
            "-pix_fmt", "yuv420p", "-an", ov_dst,
        ], check=True)

    seg_id = m["id"]
    dur = float(m["duration"])
    open(os.path.join(seg_dir, "meta.json"), "w", encoding="utf-8").write(
        json.dumps({"id": seg_id, "name": seg_id}, indent=2)
    )
    open(os.path.join(seg_dir, "hyperframes.json"), "w", encoding="utf-8").write(json.dumps({
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
        "media": {"autoProxy": True},
        "authoringSkill": "hyperframes",
    }, indent=2))
    open(os.path.join(seg_dir, "package.json"), "w", encoding="utf-8").write(json.dumps({
        "name": seg_id, "private": True, "type": "module",
        "scripts": {
            "dev": "npx --yes hyperframes@0.9.104 preview",
            "check": "npx --yes hyperframes@0.9.104 check",
            "render": "npx --yes hyperframes@0.9.104 render",
        },
    }, indent=2))

    shots = m["shots"]
    groups = [shots[i:i + 6] for i in range(0, len(shots), 6)]
    hosts_html = []

    for gi, grp in enumerate(groups):
        g_start = grp[0]["start"]
        g_end = grp[-1]["start"] + grp[-1]["duration"]
        g_dur = round(g_end - g_start, 3)
        cid = f"s{gi+1:02d}-body"

        els = []
        tweens = []
        for si, sh in enumerate(grp):
            ls = round(sh["start"] - g_start, 3)
            ld = round(sh["duration"], 3)
            fade_out_at = round(max(ls + 0.5, ls + ld - 0.45), 3)
            kind = sh["kind"]
            zid = f"sh-{gi+1}-{si+1}"

            if kind == "video":
                els.append(
                    f'<video id="{zid}" class="clip" src="{sh["src"]}" data-start="{ls}" data-duration="{ld}" '
                    f'data-media-start="{sh.get("media_start", 0)}" muted playsinline preload="auto" '
                    f'style="position:absolute; inset:0; width:1920px; height:1080px; object-fit:cover; z-index:{si+1};"></video>'
                )
                if sh.get("callout"):
                    els.append(
                        f'<div id="{zid}-lbl" class="clip" data-start="{ls}" data-duration="{ld}" style="position:absolute; inset:0; z-index:{si+20};">'
                        f'<div class="bottom-scrim" data-layout-ignore></div>'
                        f'<div id="{zid}-txt" class="float-title">{sh["callout"]}</div></div>'
                    )
                    # Cue caption rise directly on spoken trigger offset if provided in manifest ("callout_at")
                    cue_at = round(sh.get("callout_at", sh["start"]) - g_start, 3)
                    tweens.append(f'tl.fromTo("#{zid}-txt", {{opacity:0, y:36}}, {{opacity:1, y:0, duration:0.34, ease:"power3.out"}}, {cue_at:.2f});')
                    tweens.append(f'tl.to("#{zid}-txt", {{opacity:0, y:-10, duration:0.30, ease:"power2.inOut"}}, {fade_out_at:.2f});')
            elif kind == "polaroid":
                img_rel = sh["src"]
                blur_name = f"blur-{gi}-{si}.jpg"
                src_abs = os.path.join(seg_dir, img_rel)
                if os.path.exists(src_abs):
                    ensure_blur(src_abs, os.path.join(imgs, blur_name))
                rot = -1.6 if si % 2 == 0 else 1.6
                cap = sh.get("callout", "")
                cap_html = f'<div class="pol-cap">{cap}</div>' if cap else ""
                els.append(
                    f'<div id="{zid}" class="clip" data-start="{ls}" data-duration="{ld}" style="position:absolute; inset:0; z-index:{si+1};">'
                    f'<img src="assets/images/{blur_name}" class="full-img" data-layout-ignore />'
                    f'<div id="{zid}-box" class="pol-box"><div class="pol-in"><img id="{zid}-im" src="{img_rel}" alt=""/></div>{cap_html}</div></div>'
                )
                tweens.append(f'tl.fromTo("#{zid}", {{opacity:0}}, {{opacity:1, duration:0.42, ease:"power2.inOut"}}, {ls:.2f});')
                tweens.append(f'tl.fromTo("#{zid}-box", {{opacity:0, y:56, scale:0.95, rotation:{rot*1.7}}}, {{opacity:1, y:0, scale:1, rotation:{rot}, duration:0.62, ease:"power3.out"}}, {ls+0.05:.2f});')
                tweens.append(f'tl.fromTo("#{zid}-im", {{scale:1}}, {{scale:1.06, duration:{ld:.2f}, ease:"sine.inOut"}}, {ls:.2f});')
                tweens.append(f'tl.to("#{zid}-box", {{opacity:0, y:-20, duration:0.45, ease:"power2.inOut"}}, {fade_out_at:.2f});')
            elif kind == "chapter_card":
                blur_name = f"blur-chap-{gi}-{si}.jpg"
                src_abs = os.path.join(seg_dir, sh["src"])
                if os.path.exists(src_abs):
                    ensure_blur(src_abs, os.path.join(imgs, blur_name), rad=22, bright=0.35)
                els.append(
                    f'<div id="{zid}" class="clip" data-start="{ls}" data-duration="{ld}" style="position:absolute; inset:0; z-index:{si+1};">'
                    f'<img src="assets/images/{blur_name}" class="full-img" data-layout-ignore />'
                    f'<div class="chap-stage"><img id="{zid}-em" src="assets/images/rare-emblem.svg" class="chap-em" alt=""/>'
                    f'<div id="{zid}-hd" class="chap-hd">{sh.get("callout","CHAPTER")}</div></div></div>'
                )
                tweens.append(f'tl.fromTo("#{zid}", {{opacity:0}}, {{opacity:1, duration:0.45, ease:"power2.inOut"}}, {ls:.2f});')
                tweens.append(f'tl.fromTo("#{zid}-em", {{opacity:0, scale:0.86}}, {{opacity:0.92, scale:1, duration:0.58, ease:"power3.out"}}, {ls+0.05:.2f});')
                tweens.append(f'tl.fromTo("#{zid}-hd", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.55, ease:"power2.out"}}, {ls+0.18:.2f});')
                tweens.append(f'tl.to("#{zid}", {{opacity:0, duration:0.42, ease:"power2.inOut"}}, {fade_out_at:.2f});')
            else:  # Sparse desk_card fallback
                els.append(
                    f'<div id="{zid}" class="clip" data-start="{ls}" data-duration="{ld}" style="position:absolute; inset:0; z-index:{si+1};">'
                    f'<img src="assets/images/workbench-desk.jpg" class="full-img" data-layout-ignore />'
                    f'<div id="{zid}-card" class="desk-card"><div class="dc-title">{sh.get("callout","")}</div>'
                    f'<div class="dc-body">{sh.get("body","")}</div></div></div>'
                )
                tweens.append(f'tl.fromTo("#{zid}", {{opacity:0}}, {{opacity:1, duration:0.42, ease:"power2.inOut"}}, {ls:.2f});')
                tweens.append(f'tl.fromTo("#{zid}-card", {{opacity:0, y:56, rotation:-1.2}}, {{opacity:1, y:0, rotation:0.5, duration:0.60, ease:"power3.out"}}, {ls+0.05:.2f});')
                tweens.append(f'tl.to("#{zid}-card", {{opacity:0, y:-18, duration:0.42, ease:"power2.inOut"}}, {fade_out_at:.2f});')

        comp_html = f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:#0a0a0c; font-family:"Montserrat",sans-serif; }}
    .full-img {{ position:absolute; inset:0; width:1920px; height:1080px; object-fit:cover; }}
    .bottom-scrim {{ position:absolute; left:0; right:0; bottom:0; height:290px; background:linear-gradient(to top, rgba(6,6,8,0.88) 0%, rgba(6,6,8,0.36) 58%, transparent 100%); z-index:18; pointer-events:none; }}
    .float-title {{ position:absolute; left:192px; right:192px; bottom:84px; text-align:center; opacity:0; z-index:24; font-family:"Archivo Black","Montserrat",sans-serif; font-size:54px; letter-spacing:0.04em; color:#ffd400; text-shadow:0 4px 0 rgba(0,0,0,0.96), 0 8px 24px rgba(0,0,0,0.96); }}
    .pol-box {{ position:absolute; left:50%; top:50%; width:1080px; height:700px; margin-left:-540px; margin-top:-365px; background:#f6f1e4; padding:20px 20px 66px 20px; box-shadow:0 32px 84px rgba(0,0,0,0.88); z-index:16; }}
    .pol-in {{ width:100%; height:100%; overflow:hidden; background:#111; }}
    .pol-in img {{ width:100%; height:100%; object-fit:cover; }}
    .pol-cap {{ margin-top:14px; font-family:"IBM Plex Mono",monospace; font-size:28px; font-weight:700; color:#161513; text-align:center; }}
    .chap-stage {{ position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; padding:108px 192px; z-index:20; text-align:center; }}
    .chap-em {{ width:240px; height:240px; margin-bottom:24px; }}
    .chap-hd {{ font-family:"Archivo Black","Montserrat",sans-serif; font-size:74px; color:#ffd400; text-shadow:0 6px 0 rgba(0,0,0,0.96), 0 12px 32px rgba(0,0,0,0.92); }}
    .desk-card {{ position:absolute; left:50%; top:50%; width:1020px; margin-left:-510px; margin-top:-220px; background:#f5eedb; color:#161513; padding:44px 52px; border:2px solid #c9be9f; box-shadow:0 32px 80px rgba(0,0,0,0.86); z-index:16; }}
    .dc-title {{ font-family:"Archivo Black","Montserrat",sans-serif; font-size:50px; margin-bottom:14px; }}
    .dc-body {{ font-family:"Montserrat",sans-serif; font-size:32px; font-weight:700; line-height:1.4; color:#2b2823; }}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
    {chr(10).join(els)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(tweens)}
    window.__timelines = window.__timelines || {{}};
    window.__timelines["{cid}"] = tl;
  </script>
</template>"""
        open(os.path.join(comps, f"{cid}.html"), "w", encoding="utf-8").write(comp_html)
        hosts_html.append(
            f'<div id="{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
            f'data-start="{g_start:.3f}" data-duration="{g_dur:.3f}" data-track-index="0" data-width="1920" data-height="1080" style="z-index:{gi+1};"></div>'
        )

    bgm_tag = ""
    if m.get("use_bgm"):
        bgm_wav = os.path.join(assets, "audio", "bgm-client.wav")
        if prepare_body_bgm(bgm_wav, dur):
            bgm_tag = f'<audio id="bgm-client" class="clip" src="assets/audio/bgm-client.wav" data-start="0" data-duration="{dur:.3f}" data-volume="0.22" data-track-index="3"></audio>'

    index_html = f"""<!doctype html>
<html lang="en" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body, #root {{ width:1920px; height:1080px; overflow:hidden; background:#0a0a0c; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1920" data-height="1080">
      {chr(10).join(hosts_html)}
      <video id="overlay-wjzb" class="clip" src="assets/clips/overlay_wjzb.mp4" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-layout-ignore muted playsinline preload="auto" style="position:absolute; inset:0; width:1920px; height:1080px; object-fit:cover; mix-blend-mode:screen; opacity:0.72; z-index:89; pointer-events:none;"></video>
      <img id="film-matte-16mm" class="clip" src="assets/images/film-frame-16mm.png" data-start="0" data-duration="{dur:.3f}" data-track-index="5" data-layout-ignore style="position:absolute; inset:0; width:1920px; height:1080px; z-index:90; pointer-events:none;" />
      <img id="rare-corner-watermark" class="clip" src="assets/images/rare-emblem.svg" data-start="0" data-duration="{dur:.3f}" data-track-index="6" data-layout-ignore style="position:absolute; right:68px; bottom:44px; width:78px; height:78px; opacity:0.44; z-index:95; pointer-events:none;" />
      <audio id="vo-body" class="clip" src="{m["voice_src"]}" data-start="0" data-duration="{dur:.3f}" data-volume="1.0" data-track-index="2"></audio>
      {bgm_tag}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>"""
    open(os.path.join(seg_dir, "index.html"), "w", encoding="utf-8").write(index_html)
    print(f"Built body segment {seg_id}: {len(groups)} scene groups, {len(shots)} shots, dur={dur:.2f}s (0 SFX, grainy overlay, smooth ease)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest")
    args = ap.parse_args()
    build_body_segment(args.manifest)
