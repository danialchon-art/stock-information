t=open('template11.html',encoding='utf8').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:60],t.count(a))
    t=t.replace(a,b)
# CSS
rep('.app{max-width:560px;margin:0 auto;padding-bottom:48px}.app.m{max-width:760px}.app.w{max-width:1200px}',
 '.app{max-width:560px;margin:0 auto;padding-bottom:48px}.app.m{max-width:760px}.app.w{max-width:1200px}.app.dsh{max-width:1760px}'
 '.dg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:6px}'
 '.dp{background:var(--card);border-radius:18px;box-shadow:var(--shadow);overflow:hidden;min-width:0}'
 '.dh{display:flex;align-items:baseline;justify-content:space-between;padding:14px 16px 8px}.dh b{font-size:16px;font-weight:800;letter-spacing:-.01em}.dh a{font-size:12.5px;color:var(--mute);text-decoration:none}.dh a:hover{color:var(--acc)}'
 '.dr{display:grid;grid-template-columns:22px minmax(0,1fr) auto;gap:10px;align-items:center;width:100%;text-align:left;padding:0 16px;height:41px}.dr:hover,.dr.sel{background:color-mix(in srgb,var(--acc) 9%,transparent)}'
 '.dr .k{color:var(--mute);font-size:13px;font-weight:700}.dr .nm{min-width:0;display:flex;flex-direction:column;line-height:1.25}.dr .nm b{font-size:14px;color:var(--fg)}.dh b{color:var(--fg)}.dr .nm small{font-size:11.5px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 '.dr .r{display:flex;flex-direction:column;align-items:flex-end;line-height:1.25}.dr .r b{font-size:13.5px}.dr .r small{font-size:11.5px}'
 '.dw{position:fixed;top:0;right:0;bottom:0;width:min(580px,94vw);background:var(--bg);box-shadow:-12px 0 40px rgba(0,0,0,.22);z-index:60;overflow:auto;padding:14px 16px 40px}.dw .x{display:inline-block;margin:0 0 10px;padding:7px 14px;border-radius:999px;background:var(--chip);color:var(--sub);text-decoration:none;font-size:13.5px;font-weight:600}.dcols{max-width:1080px;margin:8px auto 0}.brand b{font-size:25px;letter-spacing:-.035em;color:var(--fg)}.rk{color:var(--mute)}.dsub{display:flex;align-items:center;gap:10px;margin:6px 2px 12px;color:var(--mute);font-size:13px}.dsub i{width:7px;height:7px;border-radius:50%;background:var(--up);box-shadow:0 0 0 4px color-mix(in srgb,var(--up) 18%,transparent)}.dsub b{color:var(--fg);font-weight:700}.dp{border:1px solid var(--line);border-radius:20px;box-shadow:0 10px 30px rgba(25,31,40,.06)}.dh{padding:16px 20px 12px;border-bottom:1px solid var(--line)}.dh b{display:flex;align-items:center;gap:9px;font-size:17px;font-weight:800;letter-spacing:-.02em}.dh b::before{content:"";width:9px;height:9px;border-radius:3px;background:var(--dot,var(--mute))}.dh a{font-weight:600}.dp .row{padding:9px 20px;grid-template-columns:22px 34px minmax(0,1fr) auto;gap:12px}.dp .row .rk{font-size:14px;font-weight:700;color:var(--mute)}.dp .row:nth-child(-n+4) .rk{color:var(--fg);font-weight:800}.dp .nm b{font-size:15px;font-weight:800;letter-spacing:-.01em;color:var(--fg)}.dp .nm b .z{font-weight:500}.dp .rt b{font-size:15.5px;font-weight:800;color:var(--fg)}.dp .rt small{display:inline-block;padding:1px 8px;border-radius:6px;font-weight:700;margin-top:3px}.dp .rt small.u{background:color-mix(in srgb,var(--up) 11%,transparent)}.dp .rt small.d{background:color-mix(in srgb,var(--down) 11%,transparent)}.dp .av{width:34px;height:34px}.dcols .card{border:1px solid var(--line);border-radius:24px;margin-bottom:18px;box-shadow:0 10px 30px rgba(25,31,40,.05)}.dcols .dt{padding:30px 34px 0}.dcols .dt .tk{gap:16px}.dcols .av{width:60px;height:60px;font-size:17px}.dcols .dt h2{font-size:38px;letter-spacing:-.04em;line-height:1.05;color:var(--fg)}.dcols .dt .tk .z{font-size:16px!important}.dcols .dt .px{font-size:68px;line-height:1.05;margin-top:22px;letter-spacing:-.05em;color:var(--fg)}.dcols .dt .ch{font-size:24px;margin-top:6px}.dcols .grid{grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin-top:22px}.dcols .grid div{padding:22px 34px}.dcols .grid small{font-size:13px;margin-bottom:4px}.dcols .grid b{font-size:28px;font-weight:800;letter-spacing:-.03em;color:var(--fg)}.dcols .sec{font-size:21px;padding:30px 34px 10px;letter-spacing:-.02em}.dcols .why,.dcols .pad20,.dcols .bar,.dcols .ohlc,.dcols .wk{padding-left:34px;padding-right:34px}.dcols .why li{font-size:16.5px;line-height:1.7;padding:14px 0}.dcols .why i{margin-top:11px}.dcols .chartwrap{padding:0 20px 6px}.dcols .sc{padding:30px 34px}.dcols .sc h3{font-size:26px}.dcols .ring{width:110px;height:110px}.dcols .ring svg{width:110px;height:110px}.dcols .ring b{font-size:34px}.dcols .nws,.dcols .ev,.dcols .sq,.dcols .fd,.dcols .cand{padding-left:34px;padding-right:34px}.dcols .sqg b{font-size:22px;font-weight:800}.dcols .back{font-size:15px}.dcols .grid{background:var(--card)}.dcols .grid div{border-top:1px solid var(--line);border-right:1px solid var(--line);margin:0 -1px -1px 0}.back{display:inline-block;margin-top:6px}')
# shell chips
rep('const on=k==="mk"?MK.some(x=>x[0]===tab):k===tab;return `<a class="chip" href="#${k==="mk"?mkLast:k}"',
    'const on=k==="mk"?(tab==="mk"||MK.some(x=>x[0]===tab)):k===tab;return `<a class="chip" href="#${k==="mk"?(innerWidth>=1100?"mk":mkLast):k}"')
rep('${MK.some(x=>x[0]===tab)?`<nav class="chips sub"','${MK.some(x=>x[0]===tab)?`<nav class="chips sub"')
rep('const TABS=[["up","급상승"]','const TABS=[["mk","시장"],["up","급상승"]')
# dashboard view
dash=r'''
const dRow=(i,t,name,a,b,pct)=>`<button class="dr${t===selNow?" sel":""}" data-go="${esc(t)}"><span class="num k">${i+1}</span><span class="nm"><b>${esc(t)}</b><small>${esc(name||"")}</small></span><span class="num r"><b>${a}</b><small class="${cls(pct)}">${b}</small></span></button>`;
const dPanel=(title,key,rows,dot)=>`<section class="dp" style="--dot:${dot||"var(--mute)"}" aria-label="${title}"><div class="dh"><b>${title}</b><a href="#${key}">전체 보기 →</a></div>${rows||`<div class="empty">자료 없음</div>`}</section>`;
function viewDash(){
  const N=7,mv=d=>mvList(d).slice(0,N).map((m,i)=>mvRow(m,i)).join("");
  const rk=k=>(RK[k]||[]).slice(0,N).map((r,i)=>rkRow(r,i,k)).join("");
  const rs=dil=>(RK.risk||[]).filter(r=>dil?r.c==="희석":r.c!=="희석").slice(0,N).map((r,i)=>`<${r.t?`button data-go="${esc(r.t)}"`:'div'} class="row${r.t===selNow?" sel":""}"><span class="rk num">${i+1}</span>${av({t:r.t||"?"})}<span class="nm"><b>${esc(r.t||"티커 미확인")} <span class="z" style="font-weight:500;font-size:13px">${esc(r.n||"")}</span></b><small>${esc(r.c||"")}${r.d?" · "+esc(r.d):""}</small></span><span class="rt num"><b>위험 ${esc(r.lv||"")}</b></span></${r.t?"button":"div"}>`).join("");
  return `<div class="dsub"><i></i><span><b>나스닥 소형주</b> · 2026-12-04 마감 기준 · 시총 1억 달러 미만(바이오 10억 달러 미만)</span></div><div class="dg">${dPanel("급상승","up",mv(1),"var(--up)")}${dPanel("급하락","down",mv(-1),"var(--down)")}${dPanel("거래량","vol",rk("vol"),"var(--fg)")}${dPanel("거래대금","val",rk("val"),"var(--fg)")}${dPanel("상폐·위험","risk",rs(0),"var(--warn)")}${dPanel("희석 위험","dil",rs(1),"var(--warn)")}</div>`;
}
'''
rep('function route(){',dash+'function route(){')
# route
rep('''  const h=location.hash.slice(1)||"up",isDet=h.startsWith("s-");
  const tab=isDet?curTab:(TABS.some(x=>x[0]===h)?h:"up");''',
'''  const wideD=innerWidth>=1100,h=location.hash.slice(1)||(wideD?"mk":"up"),isDet=h.startsWith("s-");
  let tab=isDet?curTab:(TABS.some(x=>x[0]===h)?h:(wideD?"mk":"up"));
  if(tab==="mk"&&!wideD){tab="up";curTab="up"}
  if(tab==="mk"){
    curTab="mk";const tk=isDet?cleanT(h.slice(2)):"";selNow=tk;
    $("#app").className="app dsh";const y=scrollY;
    $("#app").innerHTML=shell("mk",(tk?"":viewDash())+(tk?`<a class="back" href="#mk">← 시장</a><div class="dcols">${detailBody(tk)}</div>`:""));
    const s0=S.find(x=>x.t===tk);if(s0)mountChart(s0);
    scrollTo(0,isDet?y:0);return}''')
rep('addEventListener("hashchange",route);','addEventListener("hashchange",route);document.addEventListener("keydown",e=>{if(e.key==="Escape"&&curTab==="mk"&&location.hash.startsWith("#s-"))location.hash="#mk"});')
rep('canSplit=["up","down","acc","vol","val"].includes(tab),split=canSplit&&innerWidth>=980;','canSplit=false,split=false;')
rep('let selNow="",curTab="up",','let selNow="",curTab=innerWidth>=1100?"mk":"up",')
rep('$("#app").className="app";$("#app").innerHTML=`<div class="pad"><a class="back" href="#${curTab}">← 목록</a></div><main class="pad">${detailBody(tk)}</main>`;','$("#app").className=wideD?"app dsh":"app";$("#app").innerHTML=`<div class="pad"><a class="back" href="#${curTab}">← 목록</a></div><main class="pad">${wideD?`<div class="dcols">${detailBody(tk)}</div>`:detailBody(tk)}</main>`;')
t12=open('template12.html',encoding='utf8').read().split('\n')
blk='\n'.join(t12[414:429])+'\n'
assert blk.startswith('const FS=') and 'function detailBody' not in blk and 'function fsCard' in blk
rep('function detailBody(t){',blk+'function detailBody(t){')
rep("+newsCards(t)+nCard(t)+evCards(t)}\n  const m=MV.get(t);","+fsCard(t)+newsCards(t)+nCard(t)+evCards(t)}\n  const m=MV.get(t);")
rep("return (m?mvCard(m):uniCard(t))+rest;","return (m?mvCard(m):uniCard(t))+fsCard(t)+rest;")
rep('mvMode="ok"','mvMode="all"')
# 조건 충족 버튼 제거: template12 의 viewMov 사용
a=t.index('function viewMov(dir){');b=t.index('\n',t.index('return `<section class="hero"><h1>${dir>0?"상승률',a))
a2=''.join(l+'\n' for l in t12)
x=a2.index('function viewMov(dir){');y=a2.index('\n',a2.index('return `<section class="hero"><h1>${dir>0?"상승률',x))
t=t[:a]+a2[x:y]+t[b:]
rep('<title>소형주 호재 레이더</title>','<title>STOCKRADAR</title>')
rep('<div class="brand"><b>소형주 호재 레이더</b>','<div class="brand"><a class="logo" href="${innerWidth>=1100?"#mk":"#up"}" aria-label="STOCKRADAR 홈"><b>STOCKRADAR</b></a>')
rep('.brand b{font-size:25px;letter-spacing:-.035em;color:var(--fg)}','.brand b{font-size:25px;font-weight:800;letter-spacing:.02em;color:var(--fg)}.logo{text-decoration:none;color:var(--fg)}')
rep('  if(split)inner=`<div class="split">','  if(wideD)inner=`<div class="wgrid">${inner}</div>`;\n  if(split)inner=`<div class="split">')
rep('$("#app").className="app"+(split?" w":innerWidth>=760?" m":"");','$("#app").className=wideD?"app dsh":"app"+(split?" w":innerWidth>=760?" m":"");')
rep('.dcols .back{font-size:15px}','.dcols .back{font-size:15px}'
 '.wgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start;margin-top:4px}'
 '.wgrid>.hero,.wgrid>.seg,.wgrid>.note{grid-column:1/-1}'
 '.wgrid .hero{padding:10px 2px 6px}.wgrid .hero h1{font-size:30px;letter-spacing:-.035em}.wgrid .hero h1 br{display:none}.wgrid .hero p{font-size:14.5px;margin-top:6px}'
 '.wgrid .card{margin-bottom:0;border:1px solid var(--line);border-radius:20px;box-shadow:0 10px 30px rgba(25,31,40,.05)}'
 '.wgrid>.card:has(>.row,>.nws,>.sq,>.cand,>.fd,>.ev){grid-column:1/-1}.wgrid>.card:has(>:nth-child(7)),.wgrid>.card:has(>.ev:nth-child(3),>.nws:nth-child(3),>.sq:nth-child(3),>.cand:nth-child(3),>.fd:nth-child(3)){column-count:2;column-gap:0}.wgrid>.card>.ev,.wgrid>.card>.nws,.wgrid>.card>.sq,.wgrid>.card>.fd,.wgrid>.card>.cand{border-top:1px solid var(--line)}.wgrid .rk{color:var(--mute)}'
 '.wgrid>.card:has(>.row,>.nws,>.sq,>.cand,>.fd,>.ev)>*{break-inside:avoid}'
 '.wgrid .row{padding:12px 22px;gap:14px;grid-template-columns:24px 40px minmax(0,1fr) auto}.wgrid .av{width:40px;height:40px}.wgrid .nm b{font-size:16px;font-weight:800;color:var(--fg)}.wgrid .rt b{font-size:16px;font-weight:800;color:var(--fg)}.wgrid .nm small{font-size:12.5px}'
 '.wgrid .nws,.wgrid .ev,.wgrid .sq,.wgrid .fd,.wgrid .cand{padding-left:26px;padding-right:26px}')
# 티커 클릭 → 종목 상세
rep('const av=s=>`<span class="av"','const tkL=(t,inner)=>`<a class="tl" href="#s-${esc(String(t).toUpperCase().replace(/[^A-Z0-9.\\-]/g,"").slice(0,10))}">${inner}</a>`;\nconst av=s=>`<span class="av"')
rep('<div class="ev"><div class="hd"><span class="av" style="--h:${hue(x.t)}">${x.t.slice(0,3)}</span><div><b>${x.t}</b> <span class="z">','<div class="ev"><div class="hd">${tkL(x.t,`<span class="av" style="--h:${hue(x.t)}">${x.t.slice(0,3)}</span>`)}<div>${tkL(x.t,`<b>${x.t}</b>`)} <span class="z">')
rep('<div class="tp"><span class="rk num" style="width:22px">${i==null?"":i+1}</span>${av(n)}<div style="min-width:0"><b>${esc(n.t)}</b>','<div class="tp"><span class="rk num" style="width:22px">${i==null?"":i+1}</span>${tkL(n.t,av(n))}<div style="min-width:0">${tkL(n.t,`<b>${esc(n.t)}</b>`)}')
rep('<div class="sq"><div class="hd"><span class="av" style="--h:${hue(t)}">${t.slice(0,3)}</span><div><b>${t}</b></div>','<div class="sq"><div class="hd">${tkL(t,`<span class="av" style="--h:${hue(t)}">${t.slice(0,3)}</span>`)}<div>${tkL(t,`<b>${t}</b>`)}</div>')
rep('<div class="cand"><b class="t">${r[0]}</b> <b>${esc(r[1])}</b>','<div class="cand">${tkL(r[0],`<b class="t">${r[0]}</b>`)} <b>${esc(r[1])}</b>')
rep('<div class="cand"><b class="t">${t}</b> <span class="z">${esc(h)}</span>','<div class="cand">${tkL(t,`<b class="t">${t}</b>`)} <span class="z">${esc(h)}</span>')
rep('.dcols .back{font-size:15px}','.dcols .back{font-size:15px}.tl{color:inherit;text-decoration:none}.tl:hover b{text-decoration:underline}.tl:focus-visible{outline:2px solid var(--acc);outline-offset:2px;border-radius:6px}')
old_item=t[t.index('${L.filter(r=>r.c===c).map(r=>`<div class="fd">'):]
old_item=old_item[:old_item.index('.join("")}</div>`).join("")')+len('.join("")}')]
new_item='${L.filter(r=>r.c===c).map((r,i)=>`<div class="row rr"${r.t?` data-go="${esc(r.t)}" tabindex="0" role="link"`:""}><span class="rk num">${i+1}</span>${av({t:r.t||"?"})}<span class="nm"><b>${esc(r.t||"티커 미확인")} <span class="z" style="font-weight:500;font-size:13px">${esc(r.n||"")}</span></b><small>${esc(r.c||"")} · ${esc(r.d||"날짜 미확인")}</small></span><span class="rt num"><b>위험 ${esc(r.lv||"")}</b></span><span class="rd">${esc(r.s)}${r.u?` <a href="${esc(r.u)}" target="_blank" rel="noopener">원문</a>`:""}</span></div>`).join("")}'
assert t.count(old_item)==1
t=t.replace(old_item,new_item)
rep('  if(t.dataset.go){location.hash="s-"+t.dataset.go;return}','  if(e.target.closest("a[target]"))return;\n  if(t.dataset.go){location.hash="s-"+t.dataset.go;return}')
rep('addEventListener("hashchange",route);','addEventListener("hashchange",route);document.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.matches&&e.target.matches("div[data-go]"))e.target.click()});')
rep('.dcols .back{font-size:15px}','.dcols .back{font-size:15px}.rr{cursor:pointer}.wgrid .rr .rt b,.rr .rt b{font-size:13px;color:var(--warn);font-weight:700}.rr:hover{background:color-mix(in srgb,var(--acc) 6%,transparent)}.rr .rd{grid-column:3/-1;font-size:12.5px;color:var(--sub);line-height:1.55;margin-top:-4px;padding-bottom:4px}.rr .rd a{margin-left:6px;white-space:nowrap}')

import os
if os.environ.get('ACC','1')=='1':
    _rd=lambda f:open(f,encoding='utf8').read().rstrip('\n')
    rep('</section>${listBlock(arr,"acc")}<p class="note">종목을 선택하면',_rd('acc_form.txt'))
    rep('addEventListener("hashchange",route);','addEventListener("hashchange",route);const aqGo=()=>{const i=$("#aq"),r=$("#ares");if(i&&r)r.innerHTML=aqRes(i.value)};document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest("#abtn"))aqGo()});document.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.id==="aq"){e.preventDefault();aqGo()}});')
    rep('const tkL=(t,inner)=>',_rd('acc_fn.js.txt')+'\nconst tkL=(t,inner)=>')
    rep('.dcols .back{font-size:15px}',_rd('acc_css.txt'))

rep('let rz=0;addEventListener("resize",()=>{clearTimeout(rz);rz=setTimeout(()=>{if(document.activeElement&&document.activeElement.id==="q")return;route()},200)});','let rz=0,bk=innerWidth>=1100?2:innerWidth>=980?1:0;addEventListener("resize",()=>{clearTimeout(rz);rz=setTimeout(()=>{const k=innerWidth>=1100?2:innerWidth>=980?1:0;if(k===bk)return;bk=k;route()},200)});')

_r2=lambda f:open(f,encoding='utf8').read().rstrip('\n')
rep('function build(){',_r2('bars_decl.js.txt'))
rep('const src=Object.entries(RAW).map(','const bs=barSrc(),src=Object.entries(RAW).filter(([t])=>!SUP.has(t)).map(')
rep('rows:parseRows(m.rows),own:true})));','rows:parseRows(m.rows),own:true}))).concat(bs);')
rep('\nbuild();route();','\nbuild();route();fetch("bars.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.rows){BARS=j.rows;BARSASOF=j.asof||"";build();route()}}).catch(()=>{});')
rep('const arr=ordered(S,s=>s.a.score,1),n=S.filter(s=>s.a.score>=55).length;','const arr=ordered(S,s=>s.a.score,1).slice(0,60),n=S.filter(s=>s.a.score>=55).length;')
rep('매집 의심 이상 ${n}종목','${S.length>12?`일봉이 있는 ${S.length}종목 중 `:""}매집 의심 이상 ${n}종목${S.length>12?" (상위 60종목 표시)":""}')

rep('<title>STOCKRADAR</title>','<meta charset="utf-8">\n<title>STOCKRADAR</title>')

t=t.replace('2026-12-04 마감 기준',open('asof.txt',encoding='utf8').read().strip())

rep('const tkL=(t,inner)=>',_r2('feed.js.txt')+'\nconst tkL=(t,inner)=>')
rep('.dcols .back{font-size:15px}','.dcols .back{font-size:15px}'+_r2('feed.css.txt'))
rep('tab==="news"?viewNews():','tab==="news"?viewNews():tab==="bad"?viewBad():tab==="fil"?viewFil():')
rep('const TABS=[["mk","시장"],','const TABS=[["bad","악재"],["fil","공시 모음"],["mk","시장"],')
rep('const MAIN=[["mk","시장"],["acc","매집 의심"],["news","호재"],["ev","이벤트"]','const MAIN=[["mk","시장"],["acc","매집 의심"],["news","호재"],["bad","악재"],["fil","공시 모음"],["ev","이벤트"]')

rep('const tkL=(t,inner)=>',_r2('live.js.txt').replace('__TR__',open('tr.json',encoding='utf8').read())+'\nconst tkL=(t,inner)=>')
rep('tab==="bad"?viewBad():','tab==="bad"?viewBad():tab==="live"?viewLive():')
rep('const TABS=[["bad","악재"],','const TABS=[["live","실시간"],["bad","악재"],')
rep('["acc","매집 의심"],["news","호재"],["bad","악재"],["fil","공시 모음"]','["live","실시간"],["acc","매집 의심"],["news","호재"],["bad","악재"],["fil","공시 모음"]')
rep('fetch("bars.json?"+Date.now())','fetch("live.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.asof){LIVE=j;route()}}).catch(()=>{});fetch("bars.json?"+Date.now())')

rep('const tkL=(t,inner)=>',_r2('score.js.txt')+'\nconst tkL=(t,inner)=>')
rep('function detailBody(t){','function detailBody(t){return placeScore(detailBody0(t),scoreCard(cleanT(t)))}\nfunction detailBody0(t){')

rep('const tkL=(t,inner)=>',_r2('watch.js.txt')+'\nconst tkL=(t,inner)=>')
rep('tab==="bad"?viewBad():','tab==="bad"?viewBad():tab==="watch"?viewWatch():')
rep('["live","실시간"],','["live","실시간"],["watch","관심종목"],',2)

rep('const tkL=(t,inner)=>',_r2('close.js.txt')+'\nconst tkL=(t,inner)=>')
rep('fetch("live.json?"+Date.now())','fetch("close.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.date)applyClose(j)}).catch(()=>{});fetch("live.json?"+Date.now())')

rep('const tkL=(t,inner)=>',_r2('allnews.js.txt')+'\nconst tkL=(t,inner)=>')
rep('return placeScore(detailBody0(t),scoreCard(cleanT(t)))','return placeScore(detailBody0(t),scoreCard(cleanT(t))+allnCard(t))')
rep('return out.sort((a,b)=>dkey(b.d)-dkey(a.d))}','allnList().forEach(add);return out.filter(oldKeep).map(oldEnrich).sort((a,b)=>dkey(b.d)-dkey(a.d))}')
rep('fetch("close.json?"+Date.now())','fetch("allnews.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.items){ALLN=j;route()}}).catch(()=>{});fetch("close.json?"+Date.now())')

rep('fetch("allnews.json?"+Date.now())','fetch("fast.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.asof){FAST=j;route()}}).catch(()=>{});fetch("allnews.json?"+Date.now())')

rep('fetch("fast.json?"+Date.now())','fetch("aa.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j){AA=j;route()}}).catch(()=>{});fetch("fast.json?"+Date.now())')
rep('fetch("aa.json?"+Date.now())','fetch("trx.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j){TRX=j;route()}}).catch(()=>{});fetch("aa.json?"+Date.now())')
rep('fetch("close.json?"+Date.now())','setInterval(()=>{if(document.hidden||/^#(a-|e-|s-)/.test(location.hash))return;Promise.all([fetch("fast.json?"+Date.now()).then(r=>r.ok?r.json():null),fetch("trx.json?"+Date.now()).then(r=>r.ok?r.json():null)]).then(([f,x])=>{let c=0;if(f&&f.asof&&(!FAST||FAST.asof!==f.asof)){FAST=f;c=1}if(x){const n=Object.keys(x).length;if(n!==Object.keys(TRX).length){TRX=x;c=1}}if(c)route()}).catch(()=>{})},300000);fetch("close.json?"+Date.now())')
rep('fetch("aa.json?"+Date.now())','fetch("intra.json?"+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j){INTRA=j}}).catch(()=>{});fetch("aa.json?"+Date.now())')
rep('<div class="card">${s.fresh?"":`<div style="height:16px"></div>','${intraCard(s)}<div class="card">${s.fresh?"":`<div style="height:16px"></div>')
rep('isDet=h.startsWith("s-");\n  let tab=','isDet=h.startsWith("s-");\n  if(h.startsWith("a-")){showArt(h.slice(2));return}if(h.startsWith("e-")){showEv(h.slice(2));return}\n  let tab=')

# 하단 안내문의 고정 날짜 제거, 점수를 계산할 수 없는 종목은 매집 순위에서 제외
_a=t.index('급상승은 stockanalysis.com');_b=t.index('실시간이 아닙니다.',_a)
t=t[:_a]+'급상승·급하락·거래량·거래대금 순위는 정규장 마감 자동 수집 값(야후 파이낸스·stockanalysis.com)이며, 다른 출처로 맞춰 본 값에는 교차 확인을 표시했습니다. '+t[_b:]
rep('const arr=ordered(S,s=>s.a.score,1).slice(0,60)','const arr=ordered(S.filter(s=>Number.isFinite(s.a.score)),s=>s.a.score,1).slice(0,60)')

import re
t=re.sub(r'<br>(?=[^<`]*</h1>)','<br> ',t)
open('template15.html','w',encoding='utf8').write(t)
