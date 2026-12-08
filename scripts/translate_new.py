"""allnews.json·fast.json 의 영어 제목 중 build/tr.json 에 없는 것을 기계번역(영→한)해 tr.json 에 추가한다. 기존 번역은 건드리지 않는다."""
import json, sys, time, pathlib, urllib.request, urllib.parse, concurrent.futures as cf

ROOT = pathlib.Path(__file__).resolve().parent.parent
TRF = ROOT / "build" / "tr.json"


def tx(s):
    u = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=ko&dt=t&q=" + urllib.parse.quote(s)
    for i in range(4):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())
            out = "".join(x[0] for x in r[0] if x[0])
            if out and out != s:
                return out.strip()
            return None
        except Exception:
            time.sleep(1.5 * (i + 1))
    return None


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
    todo = sorted(t for t in titles if t not in tr)
    print("번역 대상", len(todo))
    ok = 0
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for t, k in zip(todo, ex.map(tx, todo)):
            if k:
                tr[t] = k
                ok += 1
    json.dump(tr, open(TRF, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    print("ok 번역", ok, "/", len(todo))
    return 0


sys.exit(main())
