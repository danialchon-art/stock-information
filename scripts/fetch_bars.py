"""매일 장 마감 후 GitHub Actions에서 실행: 사이트 종목들의 최근 일봉(OHLCV)을 받아 bars.json 으로 저장.
Yahoo Finance 비공식 접근(yfinance)을 쓰므로 일부 종목은 비어 있을 수 있고, 절반 미만만 받으면 기존 파일을 덮어쓰지 않는다."""
import json, sys, time, datetime, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEEP_DAYS = 45
BATCH = 80


def rows_from_frame(df):
    out = []
    for idx, r in df.iterrows():
        try:
            o, h, l, c, v = (float(r["Open"]), float(r["High"]), float(r["Low"]), float(r["Close"]), float(r["Volume"]))
        except (KeyError, TypeError, ValueError):
            continue
        if any(math.isnan(x) for x in (o, h, l, c, v)) or c <= 0 or h <= 0:
            continue
        out.append([idx.strftime("%Y-%m-%d"), round(o, 4), round(h, 4), round(l, 4), round(c, 4), int(v)])
    return out[-KEEP_DAYS:]


def fetch(tickers, download):
    result = {}
    for i in range(0, len(tickers), BATCH):
        batch = tickers[i:i + BATCH]
        ysyms = [t.replace(".", "-") for t in batch]
        try:
            data = download(ysyms)
        except Exception as e:  # 한 묶음이 실패해도 계속
            print("batch failed", i, repr(e)[:120], file=sys.stderr)
            continue
        for t, y in zip(batch, ysyms):
            try:
                df = data[y] if len(ysyms) > 1 else data
                df = df.dropna(how="all")
            except Exception:
                continue
            rows = rows_from_frame(df)
            if len(rows) >= 5:
                result[t] = rows
        time.sleep(1.5)
    return result


def yf_download(syms):
    import yfinance as yf
    return yf.download(tickers=" ".join(syms), period="4mo", interval="1d", group_by="ticker",
                       auto_adjust=False, threads=True, progress=False)


def main():
    tickers = json.loads((ROOT / "scripts" / "tickers.json").read_text())
    res = fetch(tickers, yf_download)
    print(f"받은 종목 {len(res)} / {len(tickers)}")
    if len(res) < len(tickers) * 0.5:
        print("절반 미만만 받아 기존 bars.json 을 유지합니다.", file=sys.stderr)
        sys.exit(1)
    payload = {"asof": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"), "n": len(res), "rows": res}
    (ROOT / "bars.json").write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    main()
