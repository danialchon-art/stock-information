"""보도자료(PR Newswire)·StockTitan 피드·나스닥 거래정지 목록에서 우리 종목 관련 항목만 골라 fast.json 으로 저장."""
import json, re, sys, time, pathlib, datetime, urllib.request, email.utils
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "StockRadar/1.0 (research; https://github.com/danialchon-art/stock-information)"
FEEDS = [
    ("PR Newswire", "https://www.prnewswire.com/rss/news-releases-list.rss"),
    ("StockTitan", "https://www.stocktitan.net/rss"),
    ("GlobeNewswire", "https://www.globenewswire.com/RssFeed/orgclass/1/feedTitle/GlobeNewswire%20-%20News%20about%20Public%20Companies"),
    ("Business Wire", "https://feed.businesswire.com/rss/home/?rss=G22"),
    ("ACCESS Newswire", "https://www.accessnewswire.com/newsroom/rss"),
]
HALT = "https://www.nasdaqtrader.com/rss.aspx?feed=tradehalts"
EX = re.compile(r'\((?:Nasdaq|NASDAQ|NYSE|NYSE American|NYSE Arca|OTC[A-Z]*|TSX[V]?|CSE)[A-Za-z ]*[:：]\s*([A-Z][A-Z.]{0,5})\)')
ST = re.compile(r"\s*\|\s*([A-Z][A-Z.]{0,5}) Stock News\s*\|?\s*$")
TK = re.compile(r'^\s*([A-Z]{1,5})\s*[:\-–]\s+')


def get(u):
    r = urllib.request.Request(u, headers={"User-Agent": UA})
    return urllib.request.urlopen(r, timeout=30).read()


def ln(t):
    return t.split("}")[-1]


def items(raw):
    root = ET.fromstring(raw)
    for it in root.iter():
        if ln(it.tag) in ("item", "entry"):
            d = {ln(c.tag): (c.text or "").strip() for c in it}
            for c in it:
                if ln(c.tag) == "link" and c.get("href"):
                    d["link"] = c.get("href")
            yield d


def ts(s):
    try:
        return email.utils.parsedate_to_datetime(s).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    except Exception:
        return (s or "")[:16]


def main():
    tk = set(json.load(open(ROOT / "scripts" / "tickers.json")))
    try:
        lv = json.load(open(ROOT / "live.json"))
        for k in ("gain", "lose", "act"):
            tk |= {x["t"] for x in lv.get(k, [])}
    except Exception:
        pass
    news, seen, stat = [], set(), {}
    for src, u in FEEDS:
        try:
            raw = get(u)
            its = list(items(raw))
            stat[src] = len(its)
            if its:
                print(src, "필드:", sorted(its[0].keys()), "예:", (its[0].get("title", "")+" | "+its[0].get("content", ""))[:300])
            for d in its:
                title = d.get("title", "")
                body = title + " " + d.get("description", "") + " " + d.get("summary", "") + " " + d.get("content", "")
                cands = EX.findall(body)
                ms = ST.search(title)
                if ms:
                    cands.append(ms.group(1))
                    title = title[:ms.start()]
                m = TK.match(title)
                if m:
                    cands.append(m.group(1))
                    title = title[m.end():]
                for t in cands:
                    if t in tk and (t, title) not in seen:
                        seen.add((t, title))
                        news.append([ts(d.get("pubDate") or d.get("published") or d.get("updated")), t, title, src, d.get("link", "")])
        except Exception as e:
            stat[src] = "오류 " + str(e)[:60]
    halts = []
    try:
        its = list(items(get(HALT)))
        stat["halts"] = len(its)
        if its:
            print("halts 필드:", sorted(its[0].keys()))
        for d in its:
            s = d.get("IssueSymbol") or ""
            if s in tk:
                halts.append([d.get("HaltDate", ""), d.get("HaltTime", ""), s, d.get("IssueName", ""), d.get("ReasonCode", ""), d.get("ResumptionDate", "")])
    except Exception as e:
        stat["halts"] = "오류 " + str(e)[:60]
    kst = datetime.timezone(datetime.timedelta(hours=9))
    try:  # 피드에는 최근 글만 있으므로 이전에 받은 글을 5일간 이어서 보관한다
        old0 = json.load(open(ROOT / "fast.json", encoding="utf8"))
        cut = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=5)).strftime("%Y-%m-%dT%H:%M")
        for n in old0.get("news", []):
            if n[0] >= cut and (n[1], n[2]) not in seen:
                seen.add((n[1], n[2]))
                news.append(n)
    except Exception:
        pass
    news.sort(reverse=True)
    try:
        old = json.load(open(ROOT / "fast.json", encoding="utf8"))
        if old.get("news") == news and old.get("halts") == halts:
            print("변경 없음", stat)
            return 0
    except Exception:
        pass
    json.dump({"asof": datetime.datetime.now(kst).strftime("%Y-%m-%d %H:%M"), "news": news, "halts": halts}, open(ROOT / "fast.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    print("ok", stat, "관련 기사", len(news), "거래정지", len(halts))
    return 0


sys.exit(main())
