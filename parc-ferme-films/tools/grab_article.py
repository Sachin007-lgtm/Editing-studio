"""Article screenshot via headless Chrome (CDP). For each (name, url, regex): load, dismiss cookie walls, find the
text node matching regex, screenshot a 1320px-wide region around it (headline area if close), save the match box.
usage: python grab_article.py jobs.json outdir"""
import base64, json, shutil, subprocess, sys, time, urllib.request
from pathlib import Path
import websocket


def _find_chrome() -> Path:
    candidates = []
    for pat in (
        ".cache/puppeteer/chrome/win64-*/chrome-win64/chrome.exe",
        ".cache/puppeteer/chrome/mac_arm-*/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        ".cache/puppeteer/chrome/mac-*/chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        ".cache/puppeteer/chrome/linux-*/chrome-linux64/chrome",
        ".cache/hyperframes/**/chrome*",
    ):
        candidates.extend(sorted(Path.home().glob(pat)))
    for sys_path in (
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
    ):
        if sys_path.exists():
            candidates.append(sys_path)
    for exe in ("google-chrome", "chromium", "chromium-browser"):
        hit = shutil.which(exe)
        if hit:
            candidates.append(Path(hit))
    candidates = [p for p in candidates if p.is_file()]
    if not candidates:
        raise FileNotFoundError("Chrome/Chromium not found. Run `hyperframes browser ensure` or install Google Chrome.")
    return candidates[-1]


CHROME = _find_chrome()
PORT = 9333
JS_FIND = r"""
(() => {
  const kill = ['[id*="cookie" i]','[class*="cookie" i]','[id*="consent" i]','[class*="consent" i]','[id*="sp_message" i]','[class*="cmp" i]','[id*="onetrust" i]','[class*="paywall" i]','[class*="modal" i]','[id*="didomi" i]','iframe'];
  for (const btn of document.querySelectorAll('button,a')) { const t=(btn.innerText||'').trim().toLowerCase(); if (/^(reject all|reject|decline|only necessary|necessary only|refuse|continue without accepting)/.test(t)) { try{btn.click()}catch(e){} } }
  kill.forEach(s => document.querySelectorAll(s).forEach(e => { if (e.tagName!=='BODY' && e.tagName!=='HTML') e.remove(); }));
  document.documentElement.style.overflow='auto'; document.body.style.overflow='auto';
  document.querySelectorAll('header, nav, [class*="sticky" i], [class*="advert" i], [class*="ad-" i], [id*="ad-" i]').forEach(e => { const p=getComputedStyle(e).position; if (p==='fixed'||p==='sticky') e.remove(); });
  const re = new RegExp(%s, 'i');
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) {
    const m = n.textContent.match(re); if (!m) continue;
    const el = n.parentElement; if (!el || !el.offsetParent) continue;
    const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
    el.scrollIntoView({block:'center'});
    const rects = [...r.getClientRects()].map(b => ({x:b.left+scrollX, y:b.top+scrollY, w:b.width, h:b.height}));
    const blk = el.closest('p,li,blockquote,div') || el; const bb = blk.getBoundingClientRect();
    const h1 = document.querySelector('h1'); const hb = h1 ? h1.getBoundingClientRect() : null;
    return JSON.stringify({rects, block:{x:bb.left+scrollX, y:bb.top+scrollY, w:bb.width, h:bb.height}, h1: hb ? {y:hb.top+scrollY, h:hb.height, t:h1.innerText} : null, text: m[0]});
  }
  return null;
})()
"""


def main(jobs_path, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    prof = Path(out) / "_prof"
    proc = subprocess.Popen([str(CHROME), "--headless=new", f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}", "--window-size=1440,2000",
                             "--hide-scrollbars", f"--remote-allow-origins=http://127.0.0.1:{PORT}", "--mute-audio", "--no-first-run", "--disable-extensions", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json")); break
            except Exception:
                time.sleep(0.2)
        ws = websocket.create_connection([t for t in tabs if t["type"] == "page"][0]["webSocketDebuggerUrl"], timeout=60, suppress_origin=True)
        mid = [0]

        def cdp(method, **params):
            mid[0] += 1; ws.send(json.dumps({"id": mid[0], "method": method, "params": params}))
            while True:
                msg = json.loads(ws.recv())
                if msg.get("id") == mid[0]:
                    return msg.get("result", msg.get("error"))
        cdp("Emulation.setDeviceMetricsOverride", width=1440, height=2000, deviceScaleFactor=1, mobile=False)
        cdp("Network.enable"); cdp("Network.setUserAgentOverride", userAgent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0 Safari/537.36")
        res = {}
        for name, url, rx in json.load(open(jobs_path, encoding="utf-8")):
            cdp("Page.navigate", url=url); time.sleep(7)
            r = None
            for _ in range(3):
                v = cdp("Runtime.evaluate", expression=JS_FIND % json.dumps(rx), returnByValue=True)
                r = (v.get("result") or {}).get("value"); 
                if r: break
                time.sleep(2)
            if not r:
                print("MISS", name); continue
            r = json.loads(r); b = r["block"]
            x0 = max(0, b["x"] - 40); w = 1320
            y0 = max(0, b["y"] - 220); 
            if r["h1"] and 0 < b["y"] - r["h1"]["y"] < 520:
                y0 = max(0, r["h1"]["y"] - 30)
            hgt = min(740, max(420, b["y"] + b["h"] + 120 - y0))
            shot = cdp("Page.captureScreenshot", format="png", captureBeyondViewport=True, clip={"x": x0, "y": y0, "width": w, "height": hgt, "scale": 1})
            (out / f"{name}.png").write_bytes(base64.b64decode(shot["data"]))
            marks = [[round(q["x"] - x0), round(q["y"] - y0), round(q["w"]), round(q["h"])] for q in r["rects"]]
            res[name] = {"url": url, "marks": marks, "size": [w, hgt], "match": r["text"], "h1": (r["h1"] or {}).get("t")}
            print("OK", name, r["text"][:70], marks)
        (out / "articles.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    finally:
        proc.terminate()


if __name__ == "__main__":
    main(*sys.argv[1:])
