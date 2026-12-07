// 매집 의심 분석 엔진. 입력은 일봉(오래된 날짜부터). 결과는 규칙 기반 점수이며 세력의 존재를 증명하지 않는다.
function parseRows(text) {
  const out = [];
  for (const line of String(text).split(/\r?\n/)) {
    const p = line.trim().split(/[|,\t]/).map(s => s.trim().replace(/,/g, ""));
    if (p.length < 6) continue;
    const d = p[0], n = p.slice(1, 6).map(Number);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d) || n.some(x => !isFinite(x)) || n[1] <= 0) continue;
    out.push({ d, o: n[0], h: n[1], l: n[2], c: n[3], v: n[4] });
  }
  out.sort((a, b) => a.d < b.d ? -1 : 1);
  return out.filter((r, i) => i === 0 || r.d !== out[i - 1].d);
}
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const sum = a => a.reduce((s, x) => s + x, 0);
const median = a => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };

function analyze(rows) {
  if (rows.length < 25) return null;
  const n = rows.length, W = 20;
  const cap = 4 * median(rows.slice(-40).map(r => r.v));          // 거래량 이상치(공모·합병 등)가 점수를 왜곡하지 않게 상한
  const v = rows.map(r => Math.min(r.v, cap));
  const last = rows[n - 1], prev = rows[n - 2];
  const pct = (a, b) => (a / b - 1) * 100;
  const m = {
    ret1: pct(last.c, prev.c), ret5: pct(last.c, rows[n - 6].c), ret20: pct(last.c, rows[n - 21].c),
    gapOpen: pct(last.o, prev.c), volRatio1: last.v / median(rows.slice(-21, -1).map(r => r.v))
  };
  // 1) 매수 압력: 종가가 당일 범위 위쪽에서 마감한 정도를 거래량으로 가중
  let ad = 0, vv = 0;
  for (let i = n - W; i < n; i++) { const r = rows[i], rg = r.h - r.l; ad += (rg > 0 ? ((r.c - r.l) - (r.h - r.c)) / rg : 0) * v[i]; vv += v[i]; }
  m.flow = vv ? ad / vv : 0;
  // 2) 상승일 거래량 비중
  let up = 0, dn = 0;
  for (let i = n - W; i < n; i++) { if (rows[i].c > rows[i - 1].c) up += v[i]; else if (rows[i].c < rows[i - 1].c) dn += v[i]; }
  m.upShare = up + dn ? up / (up + dn) : 0.5;
  // 3) 변동폭 축소
  const rng = (a, b) => { const s = rows.slice(a, b); return (Math.max(...s.map(r => r.h)) - Math.min(...s.map(r => r.l))) / (sum(s.map(r => r.c)) / s.length); };
  m.range20 = rng(n - W, n) * 100; m.range20prev = rng(n - 2 * W, n - W) * 100; m.squeeze = m.range20 / m.range20prev;
  // 4) 저점 상승
  const minL = (a, b) => Math.min(...rows.slice(a, b).map(r => r.l));
  m.lowRise = pct(minL(n - 10, n), minL(n - 20, n - 10));
  // 5) 최근 거래량 증가
  m.volPickup = (sum(v.slice(-5)) / 5) / (sum(v.slice(-W)) / W);
  m.dollarVol = sum(rows.slice(-W).map(r => r.c * r.v)) / W;   // 일평균 거래대금(달러)

  const A = clamp((m.flow + 0.15) / 0.40) * 30;
  const B = clamp((m.upShare - 0.40) / 0.25) * 25;
  const C = clamp((1.3 - m.squeeze) / 0.7) * 20;
  const D = clamp((m.lowRise + 3) / 6) * 10;
  const x = m.volPickup;
  const E = x < 0.6 ? 0 : x < 1 ? (x - 0.6) / 0.4 * 8 : x < 1.8 ? 8 + (x - 1) / 0.8 * 7 : x < 3 ? 15 - (x - 1.8) / 1.2 * 5 : 6;
  let pen = 0; const tags = [];
  if (m.ret5 > 25) { pen -= 20; tags.push(["warn", "최근 5일 " + m.ret5.toFixed(0) + "% 급등. 이미 움직인 뒤라 매집 구간으로 보기 어려움"]); }
  if (m.ret20 < -25 && m.upShare < 0.5) { pen -= 10; tags.push(["warn", "20일간 " + m.ret20.toFixed(0) + "% 하락, 하락일 거래량이 더 큼"]); }
  if (m.volPickup < 0.5) { pen -= 12; tags.push(["warn", "최근 5일 거래량이 20일 평균의 " + m.volPickup.toFixed(1) + "배로 말라 있어 신호를 낮춰 반영"]); }
  if (m.dollarVol < 100000) tags.push(["warn", "일평균 거래대금 " + Math.round(m.dollarVol / 1000) + "천 달러. 적은 주문으로도 주가가 움직이는 구간"]);
  const score = Math.round(clamp(A + B + C + D + E + pen, 0, 100));
  if (m.flow > 0.12) tags.push(["good", "종가가 일중 상단에서 마감하는 날이 많고 거래량이 실림 (매수 압력 " + (m.flow * 100).toFixed(0) + ")"]);
  if (m.flow > 0.08 && m.ret20 < 5) tags.push(["good", "가격은 제자리인데 매수 압력은 쌓이는 중 (다이버전스)"]);
  if (m.upShare > 0.58) tags.push(["good", "상승한 날의 거래량이 " + (m.upShare * 100).toFixed(0) + "%로 우세"]);
  if (m.squeeze < 0.7) tags.push(["good", "최근 20일 변동폭이 직전 20일의 " + (m.squeeze * 100).toFixed(0) + "%로 축소"]);
  if (m.lowRise > 2) tags.push(["good", "최근 10일 저점이 직전 10일보다 " + m.lowRise.toFixed(1) + "% 높아짐"]);
  if (m.volPickup > 1.2 && m.volPickup < 3) tags.push(["good", "최근 5일 거래량이 20일 평균의 " + m.volPickup.toFixed(1) + "배"]);
  if (m.flow < -0.1) tags.push(["bad", "종가가 일중 하단에서 마감하는 날이 많음 (매도 압력)"]);
  if (m.upShare < 0.42) tags.push(["bad", "하락한 날의 거래량이 우세 (" + ((1 - m.upShare) * 100).toFixed(0) + "%)"]);
  const label = score >= 70 ? "매집 신호 강함" : score >= 55 ? "매집 신호" : score >= 40 ? "중립" : "매집 신호 약함";
  // 차트용 이동평균
  const ma = rows.map((_, i) => i < 19 ? null : sum(rows.slice(i - 19, i + 1).map(r => r.c)) / 20);
  return { m, score, label, parts: { A, B, C, D, E, pen }, tags, ma, last, prev };
}
if (typeof module !== "undefined") module.exports = { parseRows, analyze };
