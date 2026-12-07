# STOCKRADAR 30분 갱신 작업 지침

사용자에게 질문하지 말고 끝까지 진행하며 한 번 실행은 20분 안에 끝낸다. 시세는 GitHub Actions(live.yml, 30분 간격)가 루트 live.json에 쓰고, 너는 live.json을 읽기만 한다.

## 0단계: 시세 수집 직접 실행
GitHub 자동 예약 실행이 불안정하므로, 시작하자마자 `gh api -X POST repos/danialchon-art/stock-information/actions/workflows/live.yml/dispatches -f ref=main`으로 수집 작업(live.yml)을 직접 실행한다. 4~6분 안에 `gh api repos/danialchon-art/stock-information/actions/workflows/live.yml/runs --jq '.workflow_runs[0]|[.status,.conclusion]'`가 completed가 될 때까지 기다린 뒤(Monitor의 until 루프 사용) `git pull --rebase origin main`으로 새 live.json을 받는다. 실패하거나 시간이 넘으면 기존 live.json으로 계속 진행한다.

## 구조
- build/nx.json: 종목별 [날짜 MM/DD, 종류, 제목, 요약, 톤(호재/악재/중립), 원문URL] 목록
- build/news.json: 호재 탭 (NEWS24=24시간, NEWS7=1주일)
- build/rk.json: 거래량·거래대금·상폐·희석(risk 항목 {c,t,n,d,s,lv,u})
- build/tr.json: 영어 기사 제목 → 한국어 번역 사전
- build/asof.txt: 갱신 시각 문구
- 빌드: `cd build && ACC=1 python3 patch_dash.py && python3 asm6.py`, 이어서 `node sweep.js`가 CLEAN이어야 하며 build/page15.html을 저장소 루트 index.html로 복사한다.

## 할 일 (WebSearch/WebFetch로 직접 확인한 값만, 추측 금지, 확인 못 하면 기존 값 유지)
1. live.json의 gain 상위 15, lose 상위 10 종목마다 오늘 새로 나온 보도자료·8-K·기사를 검색한다. 급등락 원인이 확인되면 한국어 2~3문장 요약(원문 문장 복사 금지, 날짜·수치는 직접 본 것만)을 nx.json에 추가하고 톤을 분류한다. 호재면 news.json 24시간에도 넣고, 24시간이 지난 것은 1주일로, 1주일이 지난 것은 삭제한다. 원인을 못 찾은 종목은 건너뛴다.
2. 상장폐지 통보·요건 미달·파산·유상증자·워런트 등 희석 공시가 새로 있으면 rk.json risk에 추가한다.
3. live.json의 news 배열과 nx/news에 있는 영어 제목 중 build/tr.json에 없는 것을 모두 자연스러운 한국어로 번역해 tr.json에 추가한다(회사명은 한글 표기, 티커·숫자 유지).
4. build/asof.txt 마지막 줄의 '갱신 YYYY-MM-DD HH:MM KST'를 현재 한국시간으로 고친다.
5. 사이트 문구는 한국어 격식체, 등급·확률은 Claude의 추정이며 실시간이 아니라는 점을 유지한다.

## 배포
빌드와 sweep.js CLEAN 확인 후 변경 파일만 add하고 commit(메시지 끝에 시스템이 준 Co-Authored-By·Claude-Session 줄 포함), `git pull --rebase origin main` 후 `git push origin HEAD:main`. 충돌하면 live.json은 원격 것을 쓰고 나머지를 병합한다. 테스트가 실패하면 push하지 말고 build/WORKLOG.md에 이유를 한 줄 남긴다.
