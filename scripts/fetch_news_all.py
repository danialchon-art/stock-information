"""사이트가 다루는 모든 종목(scripts/tickers.json + 실시간 목록)의 최근 기사·SEC 공시를 야후 파이낸스에서 빠르게 받아 allnews.json 으로 저장."""
import json, sys, time, pathlib, datetime, concurrent.futures as cf
import yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parent.parent
DAYS = 5
cut = time.time() - DAYS * 86400


def iso(ts):
    try:
        return datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp()
    except Exception:
        return 0


def one(t):
    n_out, f_out = [], []
    tk = yf.Ticker(t.replace(".", "-"))
    try:
        for n in (tk.news or [])[:10]:
            c = n.get("content", n)
            title = c.get("title") or ""
            ts = c.get("pubDate") or c.get("displayTime") or ""
            if not title or iso(ts) < cut:
                continue
            url = ((c.get("canonicalUrl") or {}).get("url")) or ((c.get("clickThroughUrl") or {}).get("url")) or c.get("link") or ""
            n_out.append([ts[:16], title, (c.get("provider") or {}).get("displayName") or c.get("publisher") or "", url])
    except Exception:
        pass
    try:
        for f in (tk.sec_filings or [])[:8]:
            ds = str(f.get("date"))[:10]
            try:
                ts = time.mktime(time.strptime(ds, "%Y-%m-%d"))
            except Exception:
                continue
            if ts < cut:
                continue
            f_out.append([ds, f.get("type") or "", f.get("title") or "", f.get("edgarUrl") or ""])
    except Exception:
        pass
    return t, n_out, f_out


def main():
    tickers = json.load(open(ROOT / "scripts" / "tickers.json"))
    try:
        live = json.load(open(ROOT / "live.json"))
        for k in ("gain", "lose", "act"):
            tickers += [x["t"] for x in live.get(k, [])]
    except Exception:
        pass
    tickers = sorted(set(tickers))
    out = {}
    nn = nf = 0
    t0 = time.time()
    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        for t, n, f in ex.map(one, tickers):
            if n or f:
                out[t] = {"n": n, "f": f}
                nn += len(n)
                nf += len(f)
    if not out:
        print("받은 자료가 없어 기존 파일 유지", file=sys.stderr)
        return 1
    kst = datetime.timezone(datetime.timedelta(hours=9))
    json.dump({"asof": datetime.datetime.now(kst).strftime("%Y-%m-%d %H:%M"), "days": DAYS, "items": out}, open(ROOT / "allnews.json", "w", encoding="utf8"),
              ensure_ascii=False, separators=(",", ":"))
    print("ok", len(tickers), "종목 중", len(out), "종목", nn, "기사", nf, "공시", round(time.time() - t0), "초")
    return 0


if __name__ == "__main__":
    sys.exit(main())
