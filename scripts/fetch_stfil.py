"""StockTitan 공시 목록(요약 포함)을 받아 stfil.json 으로 저장. 인자 sample 이면 원본 HTML 일부만 저장."""
import json, re, sys, time, pathlib, html
import urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "StockRadar/1.0 (research; https://github.com/danialchon-art/stock-information)"
def get(u):
    for i in range(2):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=25)
            return r.status, r.read().decode("utf-8", "ignore")
        except Exception as e:
            err = str(e)[:100]; time.sleep(1.5)
    return 0, err
if len(sys.argv) > 1 and sys.argv[1] == "sample":
    out = {}
    for t, u in [("p1", "https://www.stocktitan.net/sec-filings/AAME/"), ("p2", "https://www.stocktitan.net/rss/sec-filings"), ("p3", "https://www.stocktitan.net/rss/sec-filings/AAME"), ("p4", "https://www.stocktitan.net/rss/AAME"), ("p5", "https://www.stocktitan.net/sec-filings/"), ("p6", "https://www.stocktitan.net/rss")]:
        s, b = get(u)
        out[t] = {"s": s, "len": len(b), "html": b[:60000] if s == 200 else b}
    (ROOT / "stfil_sample.json").write_text(json.dumps(out, ensure_ascii=False))
    print({k: (v["s"], v["len"]) for k, v in out.items()})
    sys.exit()
