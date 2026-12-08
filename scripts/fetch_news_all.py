"""사이트가 다루는 모든 종목의 최근 기사·SEC 공시를 모아 allnews.json 으로 저장.
출처: Yahoo Finance RSS(종목별) + yfinance 뉴스·공시 + (Yahoo에 관련 기사가 없을 때) Google News RSS.
제목에 티커 또는 회사명이 들어 있는 기사만 남긴다."""
import json, sys, time, re, pathlib, datetime, urllib.request, urllib.parse, email.utils, xml.etree.ElementTree as ET, concurrent.futures as cf
import yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parent.parent
DAYS = 7
cut = time.time() - DAYS * 86400
UA = "Mozilla/5.0 (compatible; StockRadar/1.0; +https://github.com/danialchon-art/stock-information)"
NSUF = re.compile(r"\b(inc|corp|corporation|ltd|limited|holdings?|group|co|company|plc|llc|lp|sa|ag|nv|class|cl|ord|ads|adr|common|stock|shares|the|international|technologies|technology|therapeutics|pharmaceuticals|pharma|biosciences|bio|and|of)\b\.?", re.I)
NAMES = {}
STAT = {"rss_ok": 0, "rss_err": 0, "g_ok": 0, "g_err": 0}


def nrm(s):
    s = re.sub(r"[’'`]", "", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9& ]+", " ", s)).strip().lower()


def core(t):
    w = [x for x in nrm(NSUF.sub(" ", NAMES.get(t, ""))).split(" ") if x]
    return " ".join(w[:2]), (w[0] if w and len(w[0]) >= 6 else "")


STOP = set("AI PC IT US EU UK CEO CFO SEC FDA IPO ETF USA NEW ALL ARE CAN FOR ONE TOP GDP CPI ESG API INC LTD AND THE NOT ANY OUT NOW BIG WIN FAST MAN".split())


def rel(t, title):
    e = re.escape(t)
    if re.search(r"\(\s*(?:[A-Za-z ]{0,12}[:.]\s*)?" + e + r"\s*\)|^\s*\$?" + e + r"\b|[:$|]\s*" + e + r"(?![A-Za-z0-9])", title):
        return True
    p, f = core(t)
    x = nrm(title)
    if (p and p in x) or (f and f in x):
        return True
    return len(t) >= 3 and t not in STOP and bool(re.search(r"(^|[^A-Za-z0-9])" + e + r"($|[^A-Za-z0-9])", title))


JUNK = re.compile(r"Stock Price|Stock Chart|Technical Analysis|Price Forecast|Historical Quotes|Price Dynamics|Stock Quote|Live Chart|Price Action|Technical Signals|Stock Analysis|Stock News & |Stock Forecast|Share Price|Dividend Analysis|Valuation Review|Without Company News|Tactical Trading|BC-Most Active|Sector Update|Top Midday|Weekly Roundup|Key Takeaways for Long-Term|stock comparison|options chain|insider trades and holdings|revenue estimate|Form 144|SEC Filing \(|Financials: Revenue|Earnings Call Transcript|Earnings Snapshot|Crosses Critical|Technical Indicator|Price Target & Analyst|Stock Quote|Stock Page|Insider Trading Activity|Advanced Charts|Stock Grades|returns chart|^Form [0-9]|\\bForm 4\\b|Form 3\\b|files Form|insider (sold|bought|buys|sells)|\\b(sells|buys|sold|bought)\\b[^|]{0,40}\\b(shares|stock)\\b|Shares (Down|Up|Gap|Climb|Fall|Drop|Rise|Jump|Slip)[^|]{0,20}%|What's Next|Maintained|Upgraded|Downgraded|Rating (Lowered|Raised|Upgraded)|Price Target|Target Price|passive stake|proposed sale|vested|withholding|S-8|DEF ?14|PRE ?14|ethics code|Filings -|inducement|stock grant|(sold|bought|acquired|disposed) [0-9,]+|beneficial ownership|SC 13|Schedule 13|10% owner|\\b(stock|shares?)\\b[^|]{0,25}\\b(drops?|falls?|fell|sinks?|sank|plunges?|plunged|tumbles?|tumbled|slides?|slumps?|crash(es|ed)?|surges?|surged|jumps?|jumped|soars?|soared|rises?|rose|climbs?|climbed|gains?|rallies|rallied|spikes?|skyrockets?|craters?|dips?|slips?)\\b|\\b(soars?|plunges?|sinks?|tumbles?|skyrockets?|surges?|crashes)\\b|\\b(down|up|lower|higher) [0-9.]+%|Why (Is|Did|Are|Does)[^|]{0,60}(Stock|Shares)|[0-9.]+% (Drop|Jump|Surge|Plunge|Fall|Gain|Rally|Decline|Slide|Selloff)|Wall Street Analysts?|Analysts? (Say|See|Think|Predict|Believe|Expect|Cut|Raise|Lift|Lower)|Price Prediction|Initiates Coverage|Coverage (Initiated|of)|Outperform|Overweight|Underweight|Strong (Buy|Sell)|Top Pick|Is It (Time|Worth)|Should You (Buy|Sell)|Buy, Sell|Buy or Sell|Moving Average|Hammer Chart|Bargain|Undervalued|Overvalued|Fair Value|Stock Is (Down|Up)|Stock (Rises|Falls) [0-9.]+% (in|over)", re.I)
JUNK_SRC = {"Traders Union", "Stock Traders Daily", "StockInvest.us", "Quantisnow", "kalkine.com", "Kalkine Media", "Kalkine", "MarketBeat", "GuruFocus", "Minichart", "MLQ.ai", "Moomoo"}


def http(u):
    for i in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=25).read()
        except Exception:
            time.sleep(1 + i)
    return None


def rss_items(raw):
    out = []
    try:
        for it in ET.fromstring(raw).iter("item"):
            d = {c.tag: (c.text or "").strip() for c in it}
            try:
                ts = email.utils.parsedate_to_datetime(d.get("pubDate", "")).astimezone(datetime.timezone.utc)
            except Exception:
                continue
            if ts.timestamp() < cut or not d.get("title"):
                continue
            out.append((ts.strftime("%Y-%m-%dT%H:%M"), d["title"], d.get("link", ""), d.get("source", "")))
    except Exception:
        pass
    return out


def iso(ts):
    try:
        return datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp()
    except Exception:
        return 0


def one(t):
    seen, n_out, f_out = set(), [], []

    def add(ts, title, pub, url):
        title = re.sub(r"\s+By Investing\.com$", "", title).strip()
        k = re.sub(r"\W+", "", title.lower())[:80]
        if k in seen or JUNK.search(title) or pub in JUNK_SRC or not rel(t, title):
            return
        seen.add(k)
        n_out.append([ts, title, pub, url])
    raw = http("https://feeds.finance.yahoo.com/rss/2.0/headline?s=%s&region=US&lang=en-US" % urllib.parse.quote(t))
    if raw:
        STAT["rss_ok"] += 1
        for ts, title, url, _ in rss_items(raw):
            add(ts, title, "Yahoo Finance", url)
    else:
        STAT["rss_err"] += 1
    tk = yf.Ticker(t.replace(".", "-"))
    try:
        for n in (tk.news or [])[:10]:
            c = n.get("content", n)
            title = c.get("title") or ""
            ts = c.get("pubDate") or c.get("displayTime") or ""
            if not title or iso(ts) < cut:
                continue
            url = ((c.get("canonicalUrl") or {}).get("url")) or ((c.get("clickThroughUrl") or {}).get("url")) or c.get("link") or ""
            add(ts[:16], title, (c.get("provider") or {}).get("displayName") or c.get("publisher") or "", url)
    except Exception:
        pass
    p, _ = core(t)
    if len(n_out) < 3 and p and len(p) >= 4:
        q = urllib.parse.quote('"%s" %s when:%dd' % (NAMES.get(t, p), t, DAYS))
        raw = http("https://news.google.com/rss/search?q=%s&hl=en-US&gl=US&ceid=US:en" % q)
        if raw:
            STAT["g_ok"] += 1
            for ts, title, url, src in rss_items(raw)[:15]:
                pub = src
                m = re.match(r"^(.*) - ([^-]{2,40})$", title)
                if m:
                    title, pub = m.group(1), m.group(2)
                add(ts, title, pub or "Google News", url)
        else:
            STAT["g_err"] += 1
        time.sleep(0.3)
    n_out.sort(reverse=True)
    try:
        for f in (tk.sec_filings or [])[:8]:
            ds = str(f.get("date"))[:10]
            try:
                tsf = time.mktime(time.strptime(ds, "%Y-%m-%d"))
            except Exception:
                continue
            if tsf < cut:
                continue
            f_out.append([ds, f.get("type") or "", f.get("title") or "", f.get("edgarUrl") or ""])
    except Exception:
        pass
    return t, n_out[:12], f_out


def main():
    tickers = json.load(open(ROOT / "scripts" / "tickers.json"))
    try:
        NAMES.update(json.load(open(ROOT / "build" / "names.json")))
    except Exception:
        pass
    try:
        for r in json.load(open(ROOT / "build" / "uni2.json")):
            NAMES.setdefault(r[0], r[1])
    except Exception:
        pass
    try:
        live = json.load(open(ROOT / "live.json"))
        for k in ("gain", "lose", "act"):
            for x in live.get(k, []):
                tickers.append(x["t"])
                if x.get("name"):
                    NAMES.setdefault(x["t"], x["name"])
    except Exception:
        pass
    tickers = sorted(set(tickers))
    out = {}
    nn = nf = 0
    t0 = time.time()
    with cf.ThreadPoolExecutor(max_workers=10) as ex:
        for t, n, f in ex.map(one, tickers):
            if n or f:
                out[t] = {"n": n, "f": f}
                nn += len(n)
                nf += len(f)
    if not out:
        print("받은 자료가 없어 기존 파일 유지", file=sys.stderr)
        return 1
    kst = datetime.timezone(datetime.timedelta(hours=9))
    json.dump({"asof": datetime.datetime.now(kst).strftime("%Y-%m-%d %H:%M"), "days": DAYS, "items": out}, open(ROOT / "allnews.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    print("ok", len(tickers), "종목 중", len(out), "종목", nn, "기사", nf, "공시", round(time.time() - t0), "초", STAT, "HUBC", out.get("HUBC", {}).get("n", [])[:3])
    return 0


if __name__ == "__main__":
    sys.exit(main())
