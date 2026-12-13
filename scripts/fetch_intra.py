"""분봉(5분) 차트: 거래대금 상위·급등락 종목의 최근 3거래일 5분봉을 받아 intra.json 으로 저장 (Yahoo Finance 비공식 접근)."""
import json, sys, math, pathlib, datetime
import yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parent.parent
N_TOP = 220


def pick():
    b = json.load(open(ROOT / "bars.json", encoding="utf8"))["rows"]
    dv = {t: sum(r[4] * r[5] for r in rs[-20:]) / max(1, len(rs[-20:])) for t, rs in b.items() if len(rs) >= 10}
    top = sorted(dv, key=dv.get, reverse=True)[:N_TOP]
    live = json.load(open(ROOT / "live.json", encoding="utf8"))
    extra = [x["t"] for k in ("gain", "lose", "act") for x in live.get(k, [])]
    try:
        extra += [x for x in json.load(open(ROOT / "scripts" / "manual_movers.json", encoding="utf8")) if isinstance(x, str)]
    except Exception:
        pass
    seen, out = set(), []
    for t in extra + top:
        if t not in seen:
            seen.add(t); out.append(t)
    return out


def main():
    tks = pick()
    out = {}
    for i in range(0, len(tks), 60):
        batch = tks[i:i + 60]
        ys = [t.replace(".", "-") for t in batch]
        try:
            df = yf.download(ys, period="5d", interval="5m", prepost=False, group_by="ticker", progress=False, threads=True, auto_adjust=False)
        except Exception as e:
            print("실패", i, repr(e)[:100], file=sys.stderr); continue
        for t, y in zip(batch, ys):
            try:
                d = (df[y] if len(ys) > 1 else df).dropna(how="all")
                d.index = d.index.tz_convert("America/New_York")
            except Exception:
                continue
            rows = []
            for ts, r in d.iterrows():
                try:
                    o, h, l, c, v = (float(r["Open"]), float(r["High"]), float(r["Low"]), float(r["Close"]), float(r["Volume"]))
                except Exception:
                    continue
                if any(math.isnan(x) for x in (o, h, l, c, v)) or c <= 0:
                    continue
                rows.append([ts.strftime("%Y-%m-%d"), ts.strftime("%H%M"), round(o, 4), round(h, 4), round(l, 4), round(c, 4), int(v)])
            days = sorted({r[0] for r in rows})[-3:]
            rows = [r for r in rows if r[0] in days]
            if len(rows) >= 12:
                out[t] = rows
    if len(out) < len(tks) * 0.4:
        print("받은 종목이 너무 적어 저장하지 않음", len(out), len(tks)); return 1
    kst = datetime.timezone(datetime.timedelta(hours=9))
    json.dump({"asof": datetime.datetime.now(kst).strftime("%Y-%m-%d %H:%M"), "rows": out}, open(ROOT / "intra.json", "w", encoding="utf8"), separators=(",", ":"))
    print("ok", len(out), "종목")
    return 0


sys.exit(main())
