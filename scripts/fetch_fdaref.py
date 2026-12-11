"""FDA·임상 일정 종목의 현재가, 시총, 과거 일일 등락 통계를 받아 fdaref.json 으로 저장(상세 페이지의 시나리오 추정에 사용)."""
import json, pathlib, statistics
import yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = "VNDA ANAB CORT CAMX.ST HNSA.ST MLYS ACLX GILD VTRS PRAX COGT ALVO NVO IMUX IBRX DYN INSM PHAR AGIO BBIO VSTM BLTE ARQT CGEM BMRN SRPT PVLA VRTX ZLAB VRCA MBRX CALC BIIB ARGX INCY EXEL NTLA AQST UNCY ETON ATRA APMD CRMD RPRX TEVA TAK REGN BMY MRK RHHBY RZLT KRYS SNDX AXSM ANNX TARA PHAT ABCL RGNX VYGR OGEN NKTR ARTL CMPX SGMO SLS VERA RAPP CLLS OSTX CLYM GPCR AZTR NMRA HCWB CADL ATAI TNYA IRON IMRX".split()
out = {}
for t in T:
    try:
        tk = yf.Ticker(t)
        h = tk.history(period="3y", auto_adjust=False)
        c = h["Close"].dropna()
        r = (c.pct_change().dropna() * 100)
        try:
            fi = tk.fast_info
            cap, px = fi["marketCap"], fi["lastPrice"]
        except Exception:
            cap, px = None, float(c.iloc[-1])
        ups = r.sort_values(ascending=False).head(4)
        dns = r.sort_values().head(4)
        out[t] = {
            "px": round(float(px), 2), "cap": cap,
            "med": round(float(r.abs().median()), 2), "p95": round(float(r.abs().quantile(0.95)), 2),
            "ups": [[i.strftime("%Y-%m-%d"), round(float(v), 1)] for i, v in ups.items()],
            "dns": [[i.strftime("%Y-%m-%d"), round(float(v), 1)] for i, v in dns.items()],
            "r1m": round(float(c.iloc[-1] / c.iloc[-22] * 100 - 100), 1) if len(c) > 22 else None,
            "r3m": round(float(c.iloc[-1] / c.iloc[-64] * 100 - 100), 1) if len(c) > 64 else None,
            "n": int(len(c)),
        }
    except Exception as e:
        out[t] = {"err": str(e)[:80]}
(ROOT / "fdaref.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
print(sum(1 for v in out.values() if "px" in v), "/", len(T))
