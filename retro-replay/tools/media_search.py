"""Search Wikimedia Commons / Internet Archive / YouTube from one place.
 python tools/media_search.py commons "query" [n]   python tools/media_search.py ia "query" [n]   ... yt "query" [n]"""
import sys, json, urllib.parse, urllib.request, subprocess
UA = {"User-Agent": "Mozilla/5.0 (media research script)"}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
def commons(q, n=12):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=n, prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1920))
    out = []
    for p in sorted(get(u).get("query", {}).get("pages", {}).values(), key=lambda p: p["index"]):
        i = p["imageinfo"][0]; m = i.get("extmetadata", {})
        out.append(dict(title=p["title"][5:], w=i["width"], h=i["height"], url=i.get("thumburl") or i["url"], lic=m.get("LicenseShortName", {}).get("value", "?"), date=m.get("DateTimeOriginal", {}).get("value", "")[:10], artist=m.get("Artist", {}).get("value", "")))
    return out
def ia(q, n=12):
    u = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": q + " AND mediatype:movies", "rows": n, "output": "json", "sort[]": "downloads desc"}) + "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=licenseurl"
    return get(u)["response"]["docs"]
def yt(q, n=8):
    o = subprocess.run([sys.executable, "-m", "yt_dlp", "--no-warnings", "--flat-playlist", "--dump-single-json", f"ytsearch{n}:{q}"], capture_output=True).stdout
    return [dict(id=e["id"], title=e["title"], dur=e.get("duration"), ch=e.get("channel")) for e in json.loads(o)["entries"]]
if __name__ == "__main__":
    f = {"commons": commons, "ia": ia, "yt": yt}[sys.argv[1]]
    for r in f(sys.argv[2], *(int(x) for x in sys.argv[3:4])):
        r.pop("artist", None); print(" | ".join(str(v)[:110] for v in r.values()))
