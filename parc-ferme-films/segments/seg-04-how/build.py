"""Builds seg-04-how (How he did it). Frame C. Absolute times; run: python build.py"""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT.parents[1] / "tools"))
from pff import frame_a  # noqa: E402
from pff_act import TEAL, Act, card, seq, tbox  # noqa: E402
from pff_parts import box, quote_card  # noqa: E402

DUR = 63.8
A = Act(ROOT, DUR, [
    ("h01_gravel25", "75g-CHdWTTQ", 551.2, 2.9, 7.0), ("h02_onboard", "FxOsiO6o4Wg", 452.3, 7.0, 11.7),
    ("h03_interview25", "75g-CHdWTTQ", 507.2, 25.1, 28.2), ("h04_onboard2", "FxOsiO6o4Wg", 413.3, 36.1, 37.2),
    ("h05_toto_clap", "75g-CHdWTTQ", 607.2, 45.5, 47.6), ("h06_press", "4KHDeTmaW3U", 119.3, 47.6, 51.3),
    ("h07_fist", "FxOsiO6o4Wg", 590.3, 59.9, DUR),
])

# ---------------------------------------------------------------- open + three reasons 0-25.1
exp = [("VETERANS", 14), ("RUSSELL", 7), ("ANTONELLI", 1)]
bars = "".join(f'<div style="display:flex; align-items:center; gap:30px; margin-bottom:34px;"><div class="cap" style="width:300px; color:{"#FCCE20" if n == "ANTONELLI" else "#ECE4CC"};">{n}</div>'
               f'<div id="xb{i}" style="width:{60 + y * 80}px; height:70px; background:{"#FCCE20" if n == "ANTONELLI" else "rgba(236,228,204,.25)"}; transform-origin:left;"></div></div>'
               for i, (n, y) in enumerate(exp))
r1h, r1j = card("r1", 13.0, 25.1, f"""
  <div class="htitle"><div class="k">REASON ONE</div><div class="t">THE <span class="gold">RESET</span></div></div>
  <div class="cap" style="position:absolute; left:160px; top:400px; color:rgba(236,228,204,.6);">Years of F1 experience · illustrative</div>
  <div style="position:absolute; left:160px; top:470px;">{bars}</div>
  <div id="xn" class="box" style="left:160px; bottom:110px; opacity:0;"><div class="k">2026</div><div class="v">NEW CARS. THE GAP SHRINKS.</div></div>
  <div id="xm" class="box" style="left:160px; bottom:110px; opacity:0; border-left-color:{TEAL};"><div class="k" style="color:{TEAL};">One season in the old cars</div><div class="v">THE LEAST TO UNLEARN</div></div>""")
A.scene("a4-open", 0, 25.1, r1h + f"""
<div class="gridbg" id="og" style="z-index:7;">
  <div id="o1" class="bebas" style="position:absolute; left:160px; top:380px; font-size:200px; opacity:0;">HOW HE <span class="gold">DID IT</span></div></div>
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  <div id="o2" class="mid">FROM FALLING APART<br/><span class="gold">TO UNSTOPPABLE?</span></div></div>
<div class="gridbg" id="o3g" style="opacity:0; z-index:7;">
  <div id="o3" class="bebas" style="position:absolute; left:160px; top:400px; font-size:180px; opacity:0;">THREE <span class="gold">REASONS.</span></div></div>""", """
  tl.set("#og", { opacity: 0 }, @2.9);
  rise("#o2", @7.0, 30); out("#o2", @11.55, 0.12); tl.set("#o3g", { opacity: 0 }, @13.0);
  tl.set("#o3g", { opacity: 1 }, @11.7); rise("#o3", @11.8, 30);
""" + r1j + """
  tl.fromTo(["#xb0", "#xb1", "#xb2"], { scaleX: 0 }, { scaleX: 1, duration: 0.6, stagger: 0.25, ease: "power3.out" }, @13.6);
  tl.to(["#xb0", "#xb1"], { scaleX: 0.12, duration: 1.0, ease: "power2.inOut" }, @15.4);
  tl.to("#xb2", { scaleX: 1.0, duration: 1.0 }, @15.4);
  rise("#xn", @15.6, 20); out("#xn", @20.0, 0.12); rise("#xm", @20.3, 20);
""")

# ---------------------------------------------------------------- mindset 25.1-45.5
s0 = 25.1
QK = "“Next year, I'm much more prepared and much more in control of the situation.”"
kh, kj = quote_card("qk", "Kimi Antonelli · end of 2025", QK, [("f_632.jpg", "55% 25%"), ("f_284.jpg", "50% 25%")], 28.2 - s0, 36.1 - s0, word_at=0.3)
row25 = "".join(f'<div class="chip" style="background:rgba(236,228,204,.1); color:rgba(236,228,204,.6); border:2px solid rgba(236,228,204,.3);">BAD WEEKEND</div><div class="bebas" style="font-size:56px; color:rgba(236,228,204,.4);">→</div>' for _ in range(3))
mch, mcj = card("mc", 37.2, 45.5, f"""
  <div class="htitle"><div class="k">REASON TWO</div><div class="t">THE <span class="gold">MINDSET</span></div></div>
  <div id="m25" style="position:absolute; left:160px; top:420px; opacity:0;"><div class="cap" style="color:rgba(236,228,204,.6);">2025</div>
    <div style="display:flex; gap:20px; align-items:center; margin-top:16px;">{row25}<div class="chip" style="color:rgba(236,228,204,.6);">…</div></div></div>
  <div id="m26" style="position:absolute; left:160px; top:660px; opacity:0;"><div class="cap gold">2026</div>
    <div style="display:flex; gap:20px; align-items:center; margin-top:16px;">
      <div class="chip" style="background:rgba(236,228,204,.1); color:#ECE4CC; border:2px solid rgba(236,228,204,.4);">SETBACK</div><div class="bebas gold" style="font-size:56px;">→</div>
      <div class="chip" style="background:#FCCE20; color:#0A0A08;">FIGHT BACK</div></div></div>""")
A.scene("a4-mindset", s0, 45.5, kh + mch + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("n1", "Reason two", "THE MINDSET")}
  <div id="n2" class="big">HE WAS <span class="gold">RIGHT.</span></div></div>""",
         seq(("#n1", 25.2, 28.2), ("#n2", 36.15, 37.2)) + "\n" + kj + "\n" + mcj + """
  rise("#m25", @37.4, 24); rise("#m26", @40.6, 24);
""")

# ---------------------------------------------------------------- patience 45.5-63.8
s0 = 45.5
QT = "“I said from the start that he had tremendous talent and a great personality, but that he would need a season in F1 to grow.”"
th, tj = quote_card("qt", "Toto Wolff", QT, [("f_556.jpg", "55% 30%"), ("f_255.jpg", "55% 35%")], 51.3 - s0, 59.9 - s0, word_at=0.3)
A.scene("a4-patience", s0, DUR, th + f"""
<div class="ov" style="z-index:6;"><div class="scrim"></div>
  {box("p1", "Reason three", "PATIENCE")}
  {tbox("p2", "When things went wrong", "MERCEDES DIDN'T DROP HIM")}
  <div id="p3" class="mid">ONE SEASON<br/><span class="gold">TO GROW.</span></div>
  <div id="p4" class="mid">THAT'S EXACTLY<br/><span class="gold">WHAT IT TOOK.</span></div></div>""",
         seq(("#p1", 45.6, 47.5), ("#p2", 47.6, 51.3), ("#p3", 59.95, 61.6), ("#p4", 61.7, None)) + "\n" + tj,
         css=".qtx { top:250px; } .qtx .q { font-size:58px; }")

TAGS = [(0.0, 2.9, "PART IV", "HOW"), (2.9, 13.0, "MERCEDES", "2025 → 2026"), (13.0, 25.1, "DIAGRAM", "ILLUSTRATIVE"),
        (25.1, 28.2, "MERCEDES", "2025"), (28.2, 36.1, "QUOTE", "KIMI ANTONELLI"), (36.1, 37.2, "MERCEDES", "2026"),
        (37.2, 45.5, "DIAGRAM", "ILLUSTRATIVE"), (45.5, 51.3, "MERCEDES", "2026"), (51.3, 59.9, "QUOTE", "TOTO WOLFF"),
        (59.9, DUR, "MERCEDES", "2026")]
FRAME = frame_a(DUR, 4, "HOW HE DID IT", TAGS)

if __name__ == "__main__":
    from pff_reveal import reveal
    A.write(FRAME, reveals=[reveal("rv-how", 0.0, 2.95, "HOW", sub="He did it")])   # covers o1 title (cut @2.9)
