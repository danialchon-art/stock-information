"""fast.json·allnews.json·live.json 의 영어 제목 중 build/tr.json(사이트에 내장된 번역)에 없는 것을 기계번역해 trx.json 에 저장한다.
사이트는 trx.json 을 실행 중에 불러와 '자동번역' 표시와 함께 보여준다. 현재 목록에 없는 제목은 정리한다."""
import json, sys, time, pathlib, urllib.request, urllib.parse, concurrent.futures as cf

ROOT = pathlib.Path(__file__).resolve().parent.parent
HAN = lambda s: any("가" <= c <= "힣" for c in s)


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
    return [(o.strip() if o and o.strip() != t and HAN(o) else None) for t, o in zip(ts, out)]


def load(p, default):
    try:
        return json.load(open(ROOT / p, encoding="utf8"))
    except Exception:
        return default


def main():
    tr = load("build/tr.json", {})
    trx = load("trx.json", {})
    titles = set()
    for v in load("allnews.json", {"items": {}})["items"].values():
        titles |= {n[1] for n in v.get("n", [])}
    titles |= {n[2] for n in load("fast.json", {"news": []})["news"]}
    titles |= {n["title"] for n in load("live.json", {"news": []}).get("news", [])}
    titles = {t for t in titles if t and not HAN(t)}
    keep = {t: k for t, k in trx.items() if t in titles}
    todo = sorted(t for t in titles if t not in tr and t not in keep)
    print("번역 대상", len(todo), "유지", len(keep), flush=True)
    groups = [todo[i:i + 10] for i in range(0, len(todo), 10)]
    ok = 0
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        for g, res in zip(groups, ex.map(batch, groups)):
            for t, k in zip(g, res):
                if k:
                    keep[t] = k
                    ok += 1
    if keep != trx:
        json.dump(keep, open(ROOT / "trx.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    print("번역 성공", ok, "/", len(todo), "저장 항목", len(keep))
    return 0


sys.exit(main())
