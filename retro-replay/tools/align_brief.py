"""Editor brief .docx + word transcript -> scenes.json (scene no., VO text, visual note, start/end, word times).
 python tools/align_brief.py <episode_dir>"""
import sys, re, json, zipfile, html, difflib
from pathlib import Path
R = Path(sys.argv[1]) / "research"
x = zipfile.ZipFile(R / "editor_brief.docx").read("word/document.xml").decode("utf8")
L = [html.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in re.sub(r"</w:p>", "\n", x).split("\n")]
S = []
for l in L:
    if m := re.match(r"Scene (\d+)\b", l): S.append(dict(n=int(m[1])))
    elif S and l.startswith("VO ("): S[-1]["vo"] = l.split(": ", 1)[1]
    elif S and l.startswith("Visual ("): S[-1]["visual"] = l.split(": ", 1)[1]
    elif S and l.startswith("Look"): S[-1]["look"] = l.split(": ", 1)[1]
W = json.loads((R / "master_transcript.json").read_text("utf8"))["words"]
nz = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
a, own = [], []
for i, s in enumerate(S):
    for w in re.split(r"[\s\-]+", s["vo"]):
        if nz(w): a.append(nz(w)); own.append(i)
b = [nz(w["word"]) for w in W]
hit = {}
for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
    for k in range(m.size): hit[m.a + k] = m.b + k
for i, s in enumerate(S):
    idx = [hit[k] for k in range(len(a)) if own[k] == i and k in hit]
    s["hit"] = round(len(idx) / own.count(i), 2); s["_i"] = (min(idx), max(idx)) if idx else None
for i, s in enumerate(S):
    if not s["_i"]: print("NO MATCH", s["n"]); continue
    lo, hi = s["_i"]
    plo = S[i - 1]["_i"][1] + 1 if i and S[i - 1].get("_i") else 0
    s["words"] = [[w["word"], w["start"], w["end"]] for w in W[(plo if i else 0):hi + 1]]
    s["start"], s["end"] = s["words"][0][1], s["words"][-1][2]
for s in S: s.pop("_i", None)
(R / "scenes.json").write_text(json.dumps(S, indent=1), "utf8")
for s in S: print(s["n"], s.get("start"), s.get("end"), s["hit"], " ".join(w[0] for w in s.get("words", []))[:400])
