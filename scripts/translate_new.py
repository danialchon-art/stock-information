"""allnews.json·fast.json 의 영어 제목 중 build/tr.json 에 없는 것을 기계번역(영→한)해 tr.json 에 추가한다. 기존 번역은 건드리지 않는다."""
import json, sys, time, pathlib, urllib.request, urllib.parse, concurrent.futures as cf

ROOT = pathlib.Path(__file__).resolve().parent.parent
TRF = ROOT / "build" / "tr.json"


def req(qs):
    u = "https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=en&tl=ko&" + "&".join("q=" + urllib.parse.quote(q) for q in qs)
    for i in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read())
            if isinstance(r, list) and len(r) == len(qs):
                return [(x[0] if isinstance(x, list) else x) for x in r]
        except Exception:
            pass
        time.sleep(1 + i)
    return None


def batch(ts):
    out = req(ts)
    if out is None:
        out = [(req([t]) or [None])[0] for t in ts]
    return [(o.strip() if o and o.strip() != t else None) for t, o in zip(ts, out)]


def main():
    tr = json.load(open(TRF, encoding="utf8"))
    titles = set()
    try:
        for v in json.load(open(ROOT / "allnews.json"))["items"].values():
            titles |= {n[1] for n in v["n"]}
    except Exception:
        pass
    try:
        titles |= {n[2] for n in json.load(open(ROOT / "fast.json"))["news"]}
    except Exception:
        pass
    import os
    todo = sorted(t for t in titles if t not in tr)[: int(os.environ.get("MAXN", "300"))]
    print("번역 대상", len(todo), flush=True)
    groups = [todo[i:i + 10] for i in range(0, len(todo), 10)]
    ok = 0
    with cf.ThreadPoolExecutor(max_workers=10) as ex:
        for i, (g, res) in enumerate(zip(groups, ex.map(batch, groups))):
            for t, k in zip(g, res):
                if k:
                    tr[t] = k
                    ok += 1
            if i % 40 == 0:
                print("진행", i * 10, "/", len(todo), "성공", ok, flush=True)
    json.dump(tr, open(TRF, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    print("ok 번역", ok, "/", len(todo))
    return 0


sys.exit(main())
