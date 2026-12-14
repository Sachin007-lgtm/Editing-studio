"""Shared segment parts (CSS + helpers) for Parc Fermé Films act builds. Import after pff."""
import json
from pathlib import Path
from pff import vid

CSS = """
.big { position:absolute; left:96px; bottom:200px; font-family:"Bebas Neue"; font-size:150px; line-height:.9; color:#ECE4CC; opacity:0; }
.mid { position:absolute; left:96px; bottom:200px; font-family:"Bebas Neue"; font-size:110px; line-height:.92; color:#ECE4CC; opacity:0; }
.box .k { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.26em; color:#FCCE20; text-transform:uppercase; }
.box .v { font-family:"Bebas Neue"; font-size:84px; line-height:.95; color:#ECE4CC; margin-top:6px; }
.box .s { font-family:"Barlow"; font-weight:500; font-size:28px; color:rgba(236,228,204,.85); margin-top:8px; max-width:720px; }
.qwrap { position:absolute; inset:0; background:#0A0A08; }
.qph { position:absolute; left:120px; top:170px; width:620px; height:740px; overflow:hidden; border:1px solid rgba(236,228,204,.3); }
.qph img { position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }
.qtx { position:absolute; left:830px; top:300px; width:900px; }
.qtx .who { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.3em; color:#00A19B; text-transform:uppercase; margin-bottom:26px; }
.qtx .q { font-family:"EB Garamond", serif; font-style:italic; font-size:66px; line-height:1.18; color:#ECE4CC; }
.qtx .q .w { opacity:0; }
.gridbg { position:absolute; inset:0; background:#0A0A08; background-image:linear-gradient(rgba(252,206,32,.05) 1px, transparent 1px), linear-gradient(90deg, rgba(252,206,32,.05) 1px, transparent 1px); background-size:60px 60px; }
.htitle { position:absolute; left:120px; top:150px; }
.htitle .k { font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.3em; color:#FCCE20; }
.htitle .t { font-family:"Bebas Neue"; font-size:100px; color:#ECE4CC; line-height:.95; margin-top:6px; }
"""




def box(bid, k, v, s="", left=96, bottom=200, accent="#FCCE20"):
    sub = f'<div class="s">{s}</div>' if s else ""
    return f'<div id="{bid}" class="box" style="left:{left}px; bottom:{bottom}px; border-left-color:{accent};"><div class="k">{k}</div><div class="v">{v}</div>{sub}</div>'


def words(text, cls="w"):
    return " ".join(f'<span class="{cls}">{w}</span>' for w in text.split())




def make_V(clips):
    def V(cid, s0, z=1):
        a, b = clips[cid]["slot"]
        return vid(cid, cid, round(a - s0, 3), round(b - a, 3), z)
    return V


def load_clips(root):
    return {c["id"]: c for c in json.load(open(Path(root) / "clips_manifest.json"))["clips"]}


def quote_card(qid, who, text, photos, t0, t1, word_at=0.3, stagger=None, z=8):
    """Full-frame quote card from local time t0 to t1. photos: list of (src, object-position); split evenly.
    Words reveal from t0+word_at. Returns (html, js)."""
    n = len(photos); seg = (t1 - t0) / n
    imgs = "".join(f'<img id="{qid}p{i}" src="assets/images/{src}" style="object-position:{pos}; opacity:{1 if i == 0 else 0};"/>' for i, (src, pos) in enumerate(photos))
    html = f'<div class="qwrap" id="{qid}" style="opacity:0; z-index:{z};"><div class="qph">{imgs}</div><div class="qtx"><div class="who">{who}</div><div class="q" id="{qid}q">{words(text)}</div></div></div>'
    nw = len(text.split())
    st = stagger if stagger else max(0.12, min(0.33, (t1 - t0 - word_at - 1.2) / nw))
    js = [f'  tl.set("#{qid}", {{ opacity: 1 }}, {t0});', f'  tl.set("#{qid}", {{ opacity: 0 }}, {t1});']
    for i in range(n):
        a = round(t0 + i * seg, 3)
        if i: js.append(f'  tl.set("#{qid}p{i}", {{ opacity: 1 }}, {a});')
        js.append(f'  tl.fromTo("#{qid}p{i}", {{ scale: {1.0 if i % 2 == 0 else 1.06} }}, {{ scale: {1.06 if i % 2 == 0 else 1.0}, duration: {round(seg, 3)}, ease: "none" }}, {a});')
    js.append(f'  tl.to("#{qid}q .w", {{ opacity: 1, duration: 0.25, stagger: {round(st, 3)}, ease: "power1.out" }}, {round(t0 + word_at, 3)});')
    return html, "\n".join(js)
