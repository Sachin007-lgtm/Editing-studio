"""Builds seg-06-ending (Ending). Frame A. 53.63-61.63 = pit-board subscribe end screen (music only, YouTube end-screen zone on the right). Absolute times; run: python build.py"""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import frame_a, wordmark  # noqa: E402
from pff_act import TEAL, Act, card, seq  # noqa: E402
from pff_parts import box  # noqa: E402

VO_END = 53.63
CRED = 3.5    # credits slide of its own (client 2026-12-09: credits were crowding the "next film" card)
ES = VO_END + CRED
DUR = ES + 8.0   # + 8 s up-next end screen; bgm.wav = Long Road Ahead B extension (bgm_endscreen_61s.wav / bgm_vo_only_53s.wav = older beds)
A = Act(ROOT, DUR, [
    ("f01_car25", "75g-CHdWTTQ", 527.2, 0.0, 3.6), ("f02_smile", "75g-CHdWTTQ", 971.2, 3.6, 6.6),
    ("f03_podium", "tIiRK7hKScU", 471.2, 6.6, 10.2, "1440:810:400:100"),
    ("f04_merc", "tIiRK7hKScU", 379.2, 15.4, 18.9, "1440:810:400:100"),
    ("f05_cockpit", "tIiRK7hKScU", 427.2, 39.5, 43.5, "1280:720:300:150"),
])

# ---------------------------------------------------------------- 0-18.9
wins = "".join(f'<div id="w{i}" class="sq" style="width:120px; height:120px; font-size:64px; background:#FCCE20; color:#0A0A08; opacity:0;">{i + 1}</div>' for i in range(10))
qh, qj = card("qw", 10.2, 15.4, f"""
  <div class="htitle"><div class="k">QATAR · ANOTHER WIN</div><div class="t">TEN GRAND PRIX WINS. <span class="gold">ONE SEASON.</span></div></div>
  <div style="position:absolute; left:160px; top:480px; display:flex; gap:22px;">{wins}</div>""")
A.scene("a6-open", 0, 18.9, qh + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="a1" class="mid">A YEAR EARLIER, HE THOUGHT<br/>HE MIGHT <span style="color:{TEAL};">LOSE HIS SEAT.</span></div>
  <div id="a2" class="mid">NOW HE'S THE ONE<br/><span class="gold">EVERYONE HAS TO BEAT.</span></div>
  {box("a3", "In his words", "“JUST THE BEGINNING”")}
  {box("a4", "For 2027", "THE RULES CHANGE AGAIN")}
</div>""", seq(("#a1", 0.6, 3.5), ("#a2", 3.6, 6.5), ("#a3", 6.7, 10.2), ("#a4", 15.5, None)) + "\n" + qj + """
  tl.to(["#w0","#w1","#w2","#w3","#w4","#w5","#w6","#w7","#w8","#w9"], { opacity: 1, duration: 0.15, stagger: 0.14 }, @12.9);
""")

# ---------------------------------------------------------------- power split 18.9-39.5
yrs = [("2026", 53, 22.4), ("2027", 58, 28.6), ("2028", 60, 32.6)]
rows = "".join(
    f'<div id="py{i}" style="display:flex; align-items:center; gap:30px; margin-bottom:40px; opacity:0;"><div class="bebas" style="font-size:72px; width:150px;">{y}</div>'
    f'<div style="display:flex; width:1300px; height:100px;"><div id="pe{i}" style="width:{e}%; background:#ECE4CC; color:#0A0A08; display:flex; align-items:center; padding-left:22px; font-family:Bebas Neue; font-size:60px; transform-origin:left;">{e}</div>'
    f'<div style="flex:1; background:{TEAL}; color:#0A0A08; display:flex; align-items:center; justify-content:flex-end; padding-right:22px; font-family:Bebas Neue; font-size:60px;">{100 - e}</div></div></div>'
    for i, (y, e, _) in enumerate(yrs))
A.scene("a6-split", 18.9, 39.5, f"""
<div class="gridbg"><div id="sp_i" style="position:absolute; inset:0; transform-origin:30% 50%;">
  <div class="htitle" id="sh"><div class="k">POWER SPLIT · ROUGHLY</div><div class="t">MORE ENGINE. <span style="color:{TEAL};">LESS BATTERY.</span></div></div>
  <div style="position:absolute; left:160px; top:330px; display:flex; gap:40px;"><div class="cap" style="color:#ECE4CC;">■ Engine %</div><div class="cap" style="color:{TEAL};">■ Electric %</div></div>
  <div style="position:absolute; left:160px; top:420px;">{rows}</div>
  <div id="su" class="mid" style="left:160px; bottom:130px; font-size:76px;">THE RESET THAT HELPED HIM IS <span class="gold">BEING PARTLY UNDONE.</span></div>
</div></div>""", """
  rise("#sh", @19.0, 24); tl.fromTo("#sp_i", { scale: 1 }, { scale: 1.03, duration: 20.6, ease: "none" }, 0);
""" + "\n".join(f'  rise("#py{i}", @{t}, 20);' for i, (_, _, t) in enumerate(yrs)) + """
  rise("#su", @35.6, 24);
""")

# ---------------------------------------------------------------- question + next film 39.5-53.63
A.scene("a6-end", 39.5, VO_END, f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="q1" class="mid">WHICH RAISES<br/>ONE QUESTION.</div>
  <div id="q2" class="big">CAN ANYONE <span class="gold">STOP HIM?</span></div></div>
<div class="gridbg" id="nx" style="opacity:0; z-index:8;">
  <div style="position:absolute; left:160px; top:300px;">
    <div class="cap gold">Next film</div>
    <div id="n1" class="bebas" style="font-size:120px; line-height:.95; margin-top:18px; opacity:0;">THE SEASON F1'S NEW RULES<br/><span class="gold">TURNED UPSIDE DOWN</span></div>
  </div>
  <div id="n2" style="position:absolute; left:160px; bottom:120px; opacity:0;">
    <div style="position:relative; height:200px;">{wordmark("ewm", left=0, top=0, s=0.42)[0]}</div>
  </div>
</div>""", seq(("#q1", 39.6, 41.6), ("#q2", 41.7, 43.5)) + """
  tl.set("#nx", { opacity: 1 }, @43.5); rise("#n1", @43.7, 30); rise("#n2", @50.4, 20);
""")

# ---------------------------------------------------------------- credits (own slide) VO_END-ES
CREDITS = [("Footage", "Formula 1 · Mercedes-AMG F1"), ("Music", "Kevin MacLeod (incompetech.com) · CC BY 4.0"),
           ("3D car model", "Nimaxo"), ("Photos", "Wikimedia Commons"), ("Press", "PlanetF1")]
crows = "".join(f'<div class="cr" id="cr{i}"><div class="crk">{k}</div><div class="crv">{v}</div></div>' for i, (k, v) in enumerate(CREDITS))
A.scene("a6-credits", VO_END, ES, f"""
<div id="cw" style="position:absolute; inset:0; background:#0A0A08; opacity:0;">
  <div style="position:absolute; left:0; right:0; top:300px; text-align:center;">
    <div class="lab gold" style="font-size:24px; letter-spacing:.5em;">Credits</div>
    <div style="width:90px; height:2px; background:#FCCE20; margin:26px auto 44px;"></div>
    {crows}
  </div>
</div>""", """
  tl.to("#cw", { opacity: 1, duration: 0.45, ease: "power1.out" }, 0);
  tl.fromTo(".cr", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.4, stagger: 0.12, ease: "power2.out" }, 0.25);
  tl.to("#cw", { opacity: 0, duration: 0.45, ease: "power1.inOut" }, @ES_FADE);
""".replace("@ES_FADE", "@" + str(round(ES - 0.45, 3))), css="""
.cr { display:flex; justify-content:center; gap:28px; margin-bottom:22px; }
.cr .crk { width:300px; text-align:right; font-family:"Barlow Condensed"; font-weight:600; font-size:26px; letter-spacing:.24em; text-transform:uppercase; color:rgba(236,228,204,.5); }
.cr .crv { width:640px; text-align:left; font-family:"Barlow"; font-weight:500; font-size:30px; color:#ECE4CC; }
""")

# ---------------------------------------------------------------- up-next end screen ES-DUR
# Simple and light: "this is our next film", then three small chips pop up (like · share · subscribe) with a
# no-pressure line. Right side stays clean for YouTube end-screen elements (video over the brackets,
# subscribe over the PF badge).
ICON = {
    "like": '<path d="M7 11v9H4v-9h3zm2 9h7.5a2 2 0 0 0 2-1.6l1.2-6A2 2 0 0 0 17.7 10H14l.7-3.4a1.6 1.6 0 0 0-2.9-1.2L9 10.2V20z" fill="currentColor"/>',
    "share": '<path d="M14 5l7 7-7 7v-4.2c-5 0-8.3 1.6-10.5 5 .9-5 3.8-9.8 10.5-10.8V5z" fill="currentColor"/>',
    "sub": '<path d="M12 22a2.2 2.2 0 0 0 2.2-2.2H9.8A2.2 2.2 0 0 0 12 22zm6.5-6V11a6.5 6.5 0 0 0-5-6.3V4a1.5 1.5 0 0 0-3 0v.7a6.5 6.5 0 0 0-5 6.3v5l-2 2v1h17v-1l-2-2z" fill="currentColor"/>',
}
chips = "".join(
    f'<div id="ch{i}" class="chip2" style="{st}"><svg viewBox="0 0 24 24" width="34" height="34">{ICON[k]}</svg>{lbl}</div>'
    for i, (k, lbl, st) in enumerate([("like", "Like", ""), ("share", "Share", ""),
                                       ("sub", "Subscribe", "background:#FCCE20; color:#0A0A08; border-color:#FCCE20;")]))
def tv(vid_id, src, a, b):   # teaser clip inside the box (local scene time a-b)
    return (f'<video id="{vid_id}" class="clip" src="assets/clips/{src}.mp4" data-start="{a}" data-duration="{round(b - a, 2)}" muted playsinline preload="auto" '
            f'style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover;"></video>')


A.scene("a6-subscribe", ES, DUR, f"""
<div id="es" style="position:absolute; inset:0;">
  <div style="position:absolute; left:130px; top:250px; width:820px;">
    <div id="uk" class="lab gold" style="font-size:26px; letter-spacing:.4em; opacity:0;">Up next on Parc Fermé Films</div>
    <div id="ut" class="bebas" style="font-size:112px; line-height:.92; margin-top:24px; opacity:0;">THE SEASON F1'S<br/>NEW RULES<br/><span class="gold">TURNED UPSIDE DOWN</span></div>
    <div id="ul" style="width:110px; height:3px; background:#FCCE20; margin:38px 0 36px; transform-origin:left;"></div>
    <div id="uc" style="display:flex; gap:16px;">{chips}</div>
    <div id="un" style="font-family:'Barlow'; font-size:26px; color:rgba(236,228,204,.62); margin-top:24px; opacity:0;">Only if you enjoyed this one. Thanks for watching.</div>
  </div>
  <div id="tz" style="position:absolute; left:1010px; top:300px; width:800px; height:450px; opacity:0;">
    <div class="cap" style="position:absolute; left:0; top:-46px; font-size:22px; letter-spacing:.3em; color:rgba(236,228,204,.6);"><span class="gold">▶ TEASER</span> · next film</div>
    <div style="position:absolute; inset:0; overflow:hidden; background:#000; border:2px solid rgba(252,206,32,.85);">
      {tv("t1", "t01_grid", 0.5, 2.45)}
      <div id="tart" style="position:absolute; inset:0; background:#1c1d22; opacity:0; overflow:hidden;">
        <img id="tarti" src="assets/images/art_pf1.png" style="position:absolute; left:50px; top:0; width:700px; transform-origin:50% 10%;" />
      </div>
      {tv("t2", "t02_onboard", 4.65, 6.25)}
      {tv("t3", "f04_merc", 6.25, 8.0)}
    </div>
    <div style="position:absolute; left:0; right:0; bottom:-14px; height:3px; background:rgba(236,228,204,.18);"><div id="tbar" style="height:3px; width:100%; background:#FCCE20; transform-origin:left;"></div></div>
  </div>
</div>""", """
  rise("#uk", 0.15, 16, 0.4);
  rise("#ut", 0.35, 30, 0.6);
  tl.fromTo("#ul", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power2.out" }, 0.9);
  [0, 1, 2].forEach(i => tl.fromTo("#ch" + i, { opacity: 0, scale: 0.6, y: 18 }, { opacity: 1, scale: 1, y: 0, duration: 0.5, ease: "back.out(2.2)" }, 2.1 + i * 0.22));
  tl.to("#un", { opacity: 1, duration: 0.5 }, 3.0);
  tl.to("#ch2", { scale: 1.06, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" }, 3.9);
  tl.fromTo("#tz", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.45);
  tl.fromTo("#tbar", { scaleX: 0 }, { scaleX: 1, duration: 7.0, ease: "none" }, 0.5);
  tl.set("#tart", { opacity: 1 }, 2.45); tl.set("#tart", { opacity: 0 }, 4.65);
  tl.fromTo("#tarti", { scale: 1.0, y: 0 }, { scale: 1.35, y: 10, duration: 2.2, ease: "power1.inOut" }, 2.45);
  tl.to("#es", { opacity: 0, duration: 0.5 }, 7.45);
""", css="""
.chip2 { display:flex; align-items:center; gap:12px; padding:14px 26px 14px 20px; border:2px solid rgba(236,228,204,.4); border-radius:40px;
         font-family:"Barlow Condensed"; font-weight:600; font-size:30px; letter-spacing:.12em; text-transform:uppercase; color:#ECE4CC; opacity:0; transform-origin:50% 100%; }
.br2 { position:absolute; width:46px; height:46px; border:0 solid #FCCE20; }
.br2.a { left:0; top:0; border-top-width:3px; border-left-width:3px; } .br2.b { right:0; top:0; border-top-width:3px; border-right-width:3px; }
.br2.c { left:0; bottom:0; border-bottom-width:3px; border-left-width:3px; } .br2.d { right:0; bottom:0; border-bottom-width:3px; border-right-width:3px; }
""")

TAGS = [(0.0, 3.6, "MERCEDES", "2025"), (3.6, 10.2, "MEX", "NOV 2026"), (10.2, 15.4, "DATA", "2026"),
        (15.4, 18.9, "F1", "2027 →"), (18.9, 39.5, "DATA", "POWER UNIT RULES"), (39.5, 43.5, "MEX", "NOV 2026"),
        (43.5, VO_END, "NEXT", "PARC FERMÉ FILMS")]
FRAME = frame_a(DUR, 6, "ENDING · WHAT'S NEXT", TAGS)
# end screen is clean: fade out all frame chrome (brackets, logo, tag, act strip, shading) as the VO ends
FRAME = FRAME[:5] + (FRAME[5] + f'\n  tl.to([".br", ".hmark", ".prog", ".sh-t", ".sh-b"], {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {VO_END - 0.2});',)

if __name__ == "__main__":
    A.write(FRAME)
