"""매시간 GitHub Actions에서 실행: 나스닥 소형주 실시간(프리·정규·애프터) 급등락/거래량 상위와 SEC 최신 공시를 받아 live.json 으로 저장.
Yahoo Finance 스크리너 + stockanalysis.com 표(보조) + SEC EDGAR 최신 공시 피드. 아무것도 못 받으면 기존 파일을 덮어쓰지 않는다."""
import json, re, sys, time, pathlib, datetime, urllib.request, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "live.json"
UA = {"User-Agent": "STOCKRADAR stockradar-bot@users.noreply.github.com", "Accept-Encoding": "identity"}
KST = datetime.timezone(datetime.timedelta(hours=9))
CAP_MAX = 1e9


def get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def num(x):
    try:
        v = float(x)
        return None if v != v else v
    except (TypeError, ValueError):
        return None


def yahoo_lists():
    import yfinance as yf
    from yfinance import EquityQuery as EQ
    res = {}
    for key, field, asc in (("gain", "percentchange", False), ("lose", "percentchange", True), ("act", "dayvolume", False)):
        quotes = []
        try:
            base = [EQ("eq", ["region", "us"]), EQ("is-in", ["exchange", "NMS", "NCM", "NGM"]),
                    EQ("lt", ["intradaymarketcap", CAP_MAX]), EQ("gt", ["intradayprice", 0.2])]
            if key == "gain":
                base.append(EQ("gt", ["percentchange", 3]))
            if key == "lose":
                base.append(EQ("lt", ["percentchange", -3]))
            q = yf.screen(EQ("and", base), sortField=field, sortAsc=asc, size=100)
            quotes = q.get("quotes", [])
        except Exception as e:
            print("yahoo custom", key, repr(e)[:200], file=sys.stderr)
        if quotes:
            print("키", key, sorted(k for k in quotes[0] if "vernight" in k or "arket" in k.lower())[:30])
        print("yahoo", key, len(quotes), (quotes[0].get("symbol"), quotes[0].get("marketCap"), quotes[0].get("marketState")) if quotes else "")
        res[key] = quotes
    return res


def live_pct(q):
    st = q.get("marketState", "")
    if st.startswith("PRE") and num(q.get("preMarketChangePercent")) is not None:
        return num(q["preMarketChangePercent"]), num(q.get("preMarketPrice")), "프리마켓"
    if st.startswith("POST") and num(q.get("postMarketChangePercent")) is not None:
        return num(q["postMarketChangePercent"]), num(q.get("postMarketPrice")), "애프터마켓"
    if st == "REGULAR":
        return num(q.get("regularMarketChangePercent")), num(q.get("regularMarketPrice")), "정규장"
    return num(q.get("regularMarketChangePercent")), num(q.get("regularMarketPrice")), "마감"


def norm(q):
    pct, price, sess = live_pct(q)
    cap = num(q.get("marketCap"))
    vol = num(q.get("regularMarketVolume"))
    return {"t": q.get("symbol", "").replace("-", "."), "name": q.get("shortName") or q.get("longName") or "",
            "price": price, "pct": pct, "vol": vol, "cap": cap, "sess": sess,
            "dv": (vol * price) if vol and price else None, "x": q.get("fullExchangeName", "")}


def keep(x):
    if x.get("sa"):
        return bool(x["t"] and x["pct"] is not None and x["price"] and (x["cap"] is None or x["cap"] < CAP_MAX))
    return x["t"] and x["pct"] is not None and x["price"] and x["cap"] and x["cap"] < CAP_MAX and "Nasdaq" in (x["x"] or "Nasdaq")


def stockanalysis_lists():
    """야후가 비었을 때 보조: stockanalysis.com 프리·애프터·정규 급등락 표"""
    import pandas as pd, io
    res = {"gain": [], "lose": []}
    for key, path in (("gain", "gainers"), ("lose", "losers")):
        for pre in ("premarket/", "afterhours/", ""):
            try:
                html = get(f"https://stockanalysis.com/markets/{pre}{path}/")
                df = pd.read_html(io.StringIO(html))[0]
                for _, r in df.iterrows():
                    res[key].append({"symbol": str(r.get("Symbol")), "shortName": str(r.get("Company Name", r.get("Company", ""))),
                                     "regularMarketChangePercent": float(str(r.get("% Change")).replace("%", "").replace("+", "").replace(",", "")),
                                     "regularMarketPrice": num(r.get("Stock Price", r.get("Price"))), "marketState": "REGULAR",
                                     "marketCap": parse_cap(r.get("Market Cap")), "regularMarketVolume": parse_cap(r.get("Volume")), "fullExchangeName": "Nasdaq"})
                break
            except Exception as e:
                print("sa", pre, path, repr(e)[:100], file=sys.stderr)
    return res


def sa_session(sess):
    """프리마켓/애프터마켓일 때 stockanalysis.com 의 해당 세션 급등·급락 표를 직접 사용(야후 스크리너는 정규장 등락률로만 정렬되기 때문)"""
    import pandas as pd, io
    pre = {"프리마켓": "premarket/", "애프터마켓": "afterhours/", "정규장": ""}.get(sess)
    out = {"gain": [], "lose": []}
    if pre is None:
        return out
    for key, path in (("gain", "gainers"), ("lose", "losers")):
        try:
            df = pd.read_html(io.StringIO(get(f"https://stockanalysis.com/markets/{pre}{path}/")))[0]
            print("SA 열", pre, path, list(df.columns), len(df))
            for _, r in df.iterrows():
                try:
                    pct = float(str(r.get("% Change")).replace("%", "").replace("+", "").replace(",", ""))
                    price = num(str(next((r[c] for c in df.columns if "Price" in str(c)), None)).replace("$", "").replace(",", ""))
                    vol = parse_cap(next((r[c] for c in df.columns if "Volume" in str(c)), None))
                    cap = parse_cap(r.get("Market Cap"))
                    out[key].append({"t": str(r["Symbol"]).upper().replace("-", "."), "name": str(r.get("Company Name", r.get("Company", ""))), "price": price, "pct": pct,
                                     "vol": vol, "cap": cap, "sess": sess, "dv": (vol * price) if vol and price else None, "x": "Nasdaq", "sa": True})
                except Exception as e:
                    print("SA 행", repr(e)[:60], file=sys.stderr)
        except Exception as e:
            print("SA", path, repr(e)[:100], file=sys.stderr)
    return out


def parse_cap(s):
    s = str(s).replace(",", "").strip()
    m = re.match(r"^([\d.]+)\s*([KMBT]?)$", s)
    if not m:
        return None
    return float(m.group(1)) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9, "T": 1e12}[m.group(2)]


ITEM_TONE = {"3.01": ("상장 유지 요건 미달·상장폐지 통보", "악재"), "1.03": ("파산·회생 절차", "악재"), "3.02": ("비등록 주식 발행(희석 가능)", "악재"),
             "2.04": ("채무 가속 조건 발생", "악재"), "4.02": ("재무제표 재작성(신뢰성 문제)", "악재"), "4.01": ("감사인 변경", "중립"),
             "1.01": ("중요 계약 체결", "중립"), "1.02": ("중요 계약 종료", "악재"), "2.01": ("자산 인수·처분 완료", "중립"),
             "2.02": ("실적 발표", "중립"), "5.02": ("임원·이사 변동", "중립"), "5.07": ("주주총회 결과", "중립"), "8.01": ("기타 주요 사항", "중립"),
             "7.01": ("공정공시(Reg FD)", "중립"), "3.03": ("주주 권리 변경", "중립"), "5.03": ("정관 변경(액면병합 등 가능)", "중립")}


def sec_feed(form, cik2t, uni, limit=100):
    out = []
    url = f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&type={form}&company=&dateb=&owner=include&start=0&count={limit}&output=atom"
    try:
        root = ET.fromstring(get(url))
    except Exception as e:
        print("sec", form, repr(e)[:150], file=sys.stderr)
        return out
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for e in root.findall("a:entry", ns):
        title = e.findtext("a:title", "", ns)
        link = (e.find("a:link", ns).get("href") if e.find("a:link", ns) is not None else "")
        summ = re.sub(r"<[^>]+>", " ", e.findtext("a:summary", "", ns) or "")
        upd = e.findtext("a:updated", "", ns)
        m = re.search(r"\((\d{10})\)", title)
        if not m:
            continue
        t = cik2t.get(int(m.group(1)))
        if not t or t not in uni:
            continue
        name = re.sub(r"^.*? - ", "", title).split(" (")[0]
        items = re.findall(r"Item\s+(\d\.\d\d)", summ)
        tone, desc = "중립", ""
        for it in items:
            if it in ITEM_TONE:
                desc, tn = ITEM_TONE[it]
                if tn == "악재":
                    tone = "악재"
                    break
                tone = tn
        if form.startswith("424B") or form.startswith("S-1") or form.startswith("S-3"):
            tone, desc = "악재", "신주 발행·공모 서류(희석 가능)"
        out.append({"t": t, "name": name, "form": form, "items": items, "desc": desc, "tone": tone, "ts": upd, "url": link})
    return out


def split_recent(t, days=10):
    """최근 days일 안에 주식 병합·분할이 있었는지 (등락률이 병합 때문에 부풀려진 종목 제외용)"""
    import yfinance as yf
    try:
        sp = yf.Ticker(t.replace(".", "-")).splits
        if sp is None or len(sp) == 0:
            return False
        last = sp.index[-1]
        age = (datetime.datetime.now(datetime.timezone.utc) - last.tz_convert("UTC")).days if last.tzinfo else 999
        return age <= days
    except Exception as e:
        print("splits", t, repr(e)[:80], file=sys.stderr)
        return False


def inconsistent(x):
    """야후 등락률이 실제 일봉과 크게 어긋나는 종목(병합 직후 전일 종가 미보정 등) 판별: 일봉 기준 등락률의 1/3 미만이거나 부호가 다르면 제외"""
    import yfinance as yf
    if x.get("sess") not in ("마감", "정규장"):
        return False
    try:
        c = yf.Ticker(x["t"].replace(".", "-")).history(period="10d")["Close"].dropna()
        if len(c) < 2:
            return False
        calc = (c.iloc[-1] / c.iloc[-2] - 1) * 100
        bad = abs(calc) < abs(x["pct"]) / 3 or calc * x["pct"] < 0
        if bad:
            print("불일치", x["t"], round(x["pct"]), round(calc))
        return bad
    except Exception as e:
        print("hist", x["t"], repr(e)[:80], file=sys.stderr)
        return False


def sa_symbols():
    """stockanalysis.com 급등·급락 표(정규장·프리·애프터)에 오른 티커: 야후 자료의 병합 오류 교차검증용"""
    import pandas as pd, io
    out = {}
    for path in ("gainers", "losers"):
        for pre in ("", "premarket/", "afterhours/"):
            try:
                df = pd.read_html(io.StringIO(get(f"https://stockanalysis.com/markets/{pre}{path}/")))[0]
                for _, r in df.iterrows():
                    try:
                        out.setdefault(str(r["Symbol"]).upper().replace("-", "."), float(str(r["% Change"]).replace("%", "").replace("+", "").replace(",", "")))
                    except Exception:
                        pass
            except Exception as e:
                print("sa_symbols", pre, path, repr(e)[:80], file=sys.stderr)
    return out


def per_ticker(movers):
    """급등락·거래량 상위 종목별 최근 기사(야후 뉴스)와 SEC 공시(야후 경유). SEC 사이트는 클라우드 IP를 막아 직접 받지 않는다."""
    import yfinance as yf
    seen, fil, news = set(), [], []
    cut = time.time() - 7 * 86400
    for x in movers:
        t = x["t"]
        if t in seen:
            continue
        seen.add(t)
        tk = yf.Ticker(t.replace(".", "-"))
        try:
            for n in (tk.news or [])[:4]:
                c = n.get("content", n)
                title = c.get("title") or ""
                url = ((c.get("canonicalUrl") or {}).get("url")) or ((c.get("clickThroughUrl") or {}).get("url")) or c.get("link") or ""
                ts = c.get("pubDate") or c.get("displayTime") or ""
                pub = (c.get("provider") or {}).get("displayName") or c.get("publisher") or ""
                if title:
                    news.append({"t": t, "name": x["name"], "title": title, "pub": pub, "ts": ts, "url": url})
        except Exception as e:
            print("news", t, repr(e)[:80], file=sys.stderr)
        try:
            for f in (tk.sec_filings or [])[:6]:
                d = f.get("date")
                ds = str(d)[:10]
                ts = time.mktime(time.strptime(ds, "%Y-%m-%d")) if ds[:2] == "20" else 0
                if ts and ts < cut:
                    continue
                form = f.get("type") or ""
                tone = "악재" if re.match(r"(424B|S-1|S-3|F-1|F-3|NT 10)", form) else "중립"
                fil.append({"t": t, "name": x["name"], "form": form, "desc": f.get("title") or "", "tone": tone, "ts": ds, "url": f.get("edgarUrl") or ""})
        except Exception as e:
            print("sec", t, repr(e)[:80], file=sys.stderr)
    fil.sort(key=lambda z: z["ts"], reverse=True)
    news.sort(key=lambda z: z["ts"], reverse=True)
    return fil, news


def probe():
    import yfinance as yf
    for t in ("ZCMD", "EVRL"):
        try:
            q = yf.Ticker(t).get_info()
            print("probe", t, {k: q.get(k) for k in q if "vernight" in k or k in ("marketState", "regularMarketPrice", "preMarketPrice", "postMarketPrice", "regularMarketChangePercent")})
        except Exception as e:
            print("probe", t, repr(e)[:100])


def snapshot_close(y):
    """정규장이 끝난 뒤 첫 실행에서 그날(미국 동부시간 기준) 정규장 마감 기준 급상승·급하락·거래량·거래대금 순위를 close.json 에 저장"""
    from zoneinfo import ZoneInfo
    quotes = [q for k in ("gain", "lose", "act") for q in y.get(k, [])]
    if not quotes:
        return
    if any(q.get("marketState") == "REGULAR" for q in quotes):
        print("정규장 진행 중: 마감 스냅샷 건너뜀")
        return
    ts = max((q.get("regularMarketTime") or 0) for q in quotes)
    if not ts:
        return
    d = datetime.datetime.fromtimestamp(ts, ZoneInfo("America/New_York")).date().isoformat()
    path = ROOT / "close.json"
    try:
        if json.load(open(path)).get("date") == d:
            return
    except Exception:
        pass
    def nc(q):
        price, vol, cap = num(q.get("regularMarketPrice")), num(q.get("regularMarketVolume")), num(q.get("marketCap"))
        return {"t": (q.get("symbol") or "").replace("-", "."), "name": q.get("shortName") or q.get("longName") or "", "price": price,
                "pct": num(q.get("regularMarketChangePercent")), "vol": vol, "cap": cap, "sess": "마감",
                "dv": (vol * price) if vol and price else None, "x": q.get("fullExchangeName", "")}
    L = {k: [x for x in map(nc, y.get(k, [])) if keep(x) and (x["dv"] or 0) >= 50000] for k in ("gain", "lose", "act")}
    # 급상승·급하락은 시총 제한 없이 나스닥 전체에서 다시 조회
    import yfinance as yf
    from yfinance import EquityQuery as EQ
    for key, asc, cond in (("gain", False, EQ("gt", ["percentchange", 3])), ("lose", True, EQ("lt", ["percentchange", -3]))):
        try:
            q = yf.screen(EQ("and", [EQ("eq", ["region", "us"]), EQ("is-in", ["exchange", "NMS", "NCM", "NGM"]), EQ("gt", ["intradayprice", 0.2]), cond]),
                          sortField="percentchange", sortAsc=asc, size=100)
            L[key] = [x for x in map(nc, q.get("quotes", [])) if x["t"] and x["pct"] is not None and x["price"] and x["cap"] and (x["dv"] or 0) >= 50000]
            print("마감 전체시총", key, len(L[key]))
        except Exception as e:
            print("마감 전체시총 실패", key, repr(e)[:150], file=sys.stderr)
    sa = sa_symbols()
    # 야후 스크리너가 신규 상장·병합 직후 종목을 놓치거나 틀리게 주는 경우가 있어(예: AGXI), stockanalysis 정규장 급등·급락 표를 함께 합친다
    sa_reg = sa_session("정규장")
    print("마감 SA 정규장 표", {k: len(v) for k, v in sa_reg.items()})
    for key in ("gain", "lose"):
        have = {x["t"]: x for x in L[key]}
        for x in sa_reg[key]:
            if x["t"] and x["price"] and (x["dv"] or 0) >= 50000:
                x["sa"] = True
                have[x["t"]] = x
        L[key] = list(have.values())
    try:  # 자동 수집이 놓치는 신규 상장 종목 등을 확인된 값으로 보충(scripts/manual_movers.json, 날짜별)
        man = json.load(open(ROOT / "scripts" / "manual_movers.json")).get(d, {})
        for key in ("gain", "lose"):
            have = {x["t"]: x for x in L[key]}
            for m in man.get(key, []):
                have[m["t"]] = {"t": m["t"], "name": m["name"], "price": m["price"], "pct": m["pct"], "vol": m.get("vol"), "cap": m.get("cap"), "dv": 1e6, "sa": True, "sess": "마감"}
            L[key] = list(have.values())
    except Exception as e:
        print("manual_movers 읽기 실패", repr(e)[:100], file=sys.stderr)
    gain = sorted([x for x in L["gain"] if x["pct"] > 0], key=lambda x: -x["pct"])
    lose = sorted([x for x in L["lose"] if x["pct"] < 0], key=lambda x: x["pct"])
    for lst in (gain, lose):
        for x in list(lst):
            if x.get("sa"):
                continue
            if abs(x["pct"]) >= 300 and len(sa) >= 20 and not (x["t"] in sa and abs(sa[x["t"]] - x["pct"]) <= abs(x["pct"]) * 0.4):
                lst.remove(x)
            elif abs(x["pct"]) >= 60 and (split_recent(x["t"]) or inconsistent(x)):
                lst.remove(x)
    allx = {}
    for k in ("gain", "lose", "act"):
        for x in L[k]:
            allx[x["t"]] = x
    act = sorted(L["act"], key=lambda x: -(x["vol"] or 0))
    val = sorted(allx.values(), key=lambda x: -(x["dv"] or 0))
    cv = lambda x: {"t": x["t"], "name": x["name"], "price": x["price"], "pct": round(x["pct"], 2), "vol": x["vol"], "cap": round(x["cap"] / 1e6, 2) if x["cap"] else None}
    out = {"date": d, "asof": datetime.datetime.now(KST).strftime("%Y-%m-%d %H:%M"), "gain": [cv(x) for x in gain[:30]], "lose": [cv(x) for x in lose[:30]],
           "vol": [dict(cv(x), v=x["vol"]) for x in act[:30]], "val": [dict(cv(x), v=round(x["dv"] / 1e6, 1)) for x in val[:30]]}
    if len(out["gain"]) + len(out["lose"]) < 6:
        print("마감 스냅샷 자료 부족, 저장 안 함")
        return
    json.dump(out, open(path, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    print("마감 스냅샷 저장", d, len(out["gain"]), len(out["lose"]), len(out["vol"]), len(out["val"]))


def main():
    uni = set(json.load(open(ROOT / "scripts" / "tickers.json")))
    y = yahoo_lists()
    try:
        snapshot_close(y)
    except Exception as e:
        print("마감 스냅샷 실패", repr(e)[:200], file=sys.stderr)
    lists = {k: [norm(q) for q in v] for k, v in y.items()}
    sess0 = next((x["sess"] for v in lists.values() for x in v if x.get("sess")), "")
    sa_s = sa_session(sess0)
    for k in ("gain", "lose"):
        have = {x["t"]: x for x in lists[k]}
        for x in sa_s[k]:
            have[x["t"]] = x
        lists[k] = list(have.values())
    print("세션", sess0, "SA 추가", {k: len(v) for k, v in sa_s.items()})
    print("normalized", {k: len(v) for k, v in lists.items()})
    lists = {k: [x for x in v if keep(x)] for k, v in lists.items()}
    print("kept", {k: len(v) for k, v in lists.items()})
    if not (lists["gain"] or lists["lose"]):
        sa = stockanalysis_lists()
        print("stockanalysis", {k: len(v) for k, v in sa.items()})
        lists = {"gain": [x for x in map(norm, sa["gain"]) if keep(x)], "lose": [x for x in map(norm, sa["lose"]) if keep(x)], "act": lists.get("act", [])}
    liquid = lambda x: (x["dv"] or 0) >= 20000
    gain = sorted([x for x in lists["gain"] if x["pct"] > 0 and liquid(x)], key=lambda x: -x["pct"])
    lose = sorted([x for x in lists["lose"] if x["pct"] < 0 and liquid(x)], key=lambda x: x["pct"])
    dropped = []
    sa = sa_symbols()
    print("stockanalysis 교차검증 티커 수", len(sa))
    if len(sa) >= 20:
        for lst in (gain, lose):
            for x in list(lst):
                if abs(x["pct"]) >= 300 and not (x["t"] in sa and abs(sa[x["t"]] - x["pct"]) <= abs(x["pct"]) * 0.4):
                    lst.remove(x)
                    dropped.append(x["t"])
    for lst in (gain, lose):
        for x in list(lst):
            if abs(x["pct"]) >= 60 and (split_recent(x["t"]) or inconsistent(x)):
                lst.remove(x)
                dropped.append(x["t"])
    print("병합·분할로 제외:", dropped)
    gain, lose = gain[:30], lose[:30]
    act = sorted(lists["act"], key=lambda x: -(x["vol"] or 0))[:30]
    if not (gain or lose or act):
        print("받은 자료가 없어 기존 live.json 유지", file=sys.stderr)
        return 1
    prev = {}
    if OUT.exists():
        try:
            old = json.load(open(OUT))
            for k in ("gain", "lose", "act"):
                for x in old.get(k, []):
                    prev[x["t"]] = x.get("pct")
            prev.update(old.get("prevAll", {}))
        except Exception:
            pass
    for k, v in (("gain", gain), ("lose", lose), ("act", act)):
        for x in v:
            p = prev.get(x["t"])
            x["d1"] = round(x["pct"] - p, 2) if p is not None else None
    allpct = {x["t"]: x["pct"] for v in (gain, lose, act) for x in v}
    for x in gain + lose:
        uni.add(x["t"])
    fil, news = per_ticker(gain + lose + act)
    now = datetime.datetime.now(KST)
    sess = sess0 or next((x["sess"] for x in gain + lose + act if x.get("sess")), "")
    json.dump({"asof": now.strftime("%Y-%m-%d %H:%M"), "sess": sess, "gain": gain, "lose": lose, "act": act, "filings": fil[:150], "news": news[:150], "prevAll": allpct},
              open(OUT, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    print("ok", len(gain), len(lose), len(act), len(fil), sess)
    return 0


if __name__ == "__main__":
    sys.exit(main())
