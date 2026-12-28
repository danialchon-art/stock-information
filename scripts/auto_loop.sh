#!/usr/bin/env bash
# 약 50분 동안 1분마다 스톡타이탄·보도자료를 받아 번역하고, 바뀐 것이 있으면 바로 저장한다.
set -u
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
end=$((SECONDS+3000))
while [ $SECONDS -lt $end ]; do
  git pull -q --rebase origin main || true
  python scripts/fetch_fast.py || true
  python scripts/translate_runtime.py || true
  git add fast.json trx.json
  if ! git diff --cached --quiet; then
    git commit -q -m "자동 갱신: 새 기사 수집·번역"
    for i in 1 2 3 4; do git pull -q --rebase origin main && git push -q origin main && break; sleep $((i*3)); done
  fi
  sleep 45
done
