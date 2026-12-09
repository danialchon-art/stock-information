"""allnews.json 의 공시 링크 본문 앞부분을 받아 filing_text.json 으로 저장(공시 해석 참고용)."""
import json, re, time, pathlib, html, concurrent.futures as cf
import urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (compatible; stockradar-research; +https://github.com/danialchon-art/stock-information)"
def strip(h):
    h = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", h)
    h = re.sub(r"(?s)<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()
def get(u):
    for i in range(2):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=25)
            return r.status, r.read().decode("utf-8", "ignore")
        except Exception as e:
            err = str(e)[:80]; time.sleep(1)
    return 0, err
a = json.load(open(ROOT / "allnews.json"))
jobs = [(t, x[3], x[1]) for t, v in a["items"].items() for x in v.get("f", [])]
def work(j):
    t, u, f = j
    s, b = get(u)
    return u, {"t": t, "form": f, "s": s, "txt": strip(b)[:3000] if s == 200 else b}
out = {}
with cf.ThreadPoolExecutor(6) as ex:
    for u, r in ex.map(work, jobs):
        out[u] = r
ok = sum(1 for r in out.values() if r["s"] == 200)
print(ok, "/", len(out))
(ROOT / "filing_text.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
