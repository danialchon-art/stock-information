t=open('template11.html',encoding='utf8').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:60],t.count(a))
    t=t.replace(a,b)
# CSS
rep('.app{max-width:560px;margin:0 auto;padding-bottom:48px}.app.m{max-width:760px}.app.w{max-width:1200px}',
 '.app{max-width:560px;margin:0 auto;padding-bottom:48px}.app.m{max-width:760px}.app.w{max-width:1200px}.app.d{max-width:1760px}'
 '.dg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:6px}'
 '.dp{background:var(--card);border-radius:18px;box-shadow:var(--shadow);overflow:hidden;min-width:0}'
 '.dh{display:flex;align-items:baseline;justify-content:space-between;padding:14px 16px 8px}.dh b{font-size:16px;font-weight:800;letter-spacing:-.01em}.dh a{font-size:12.5px;color:var(--mute);text-decoration:none}.dh a:hover{color:var(--acc)}'
 '.dr{display:grid;grid-template-columns:22px minmax(0,1fr) auto;gap:10px;align-items:center;width:100%;text-align:left;padding:0 16px;height:41px}.dr:hover,.dr.sel{background:color-mix(in srgb,var(--acc) 9%,transparent)}'
 '.dr .k{color:var(--mute);font-size:13px;font-weight:700}.dr .nm{min-width:0;display:flex;flex-direction:column;line-height:1.25}.dr .nm b{font-size:14px;color:var(--fg)}.dh b{color:var(--fg)}.dr .nm small{font-size:11.5px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 '.dr .r{display:flex;flex-direction:column;align-items:flex-end;line-height:1.25}.dr .r b{font-size:13.5px}.dr .r small{font-size:11.5px}'
 '.dw{position:fixed;top:0;right:0;bottom:0;width:min(580px,94vw);background:var(--bg);box-shadow:-12px 0 40px rgba(0,0,0,.22);z-index:60;overflow:auto;padding:14px 16px 40px}.dw .x{display:inline-block;margin:0 0 10px;padding:7px 14px;border-radius:999px;background:var(--chip);color:var(--sub);text-decoration:none;font-size:13.5px;font-weight:600}.dcols{column-count:2;column-gap:16px;margin-top:10px}.dcols>.card{break-inside:avoid;margin-bottom:16px}.dcols>*{break-inside:avoid}.back{display:inline-block;margin-top:6px}')
# shell chips
rep('const on=k==="mk"?MK.some(x=>x[0]===tab):k===tab;return `<a class="chip" href="#${k==="mk"?mkLast:k}"',
    'const on=k==="mk"?(tab==="mk"||MK.some(x=>x[0]===tab)):k===tab;return `<a class="chip" href="#${k==="mk"?(innerWidth>=1100?"mk":mkLast):k}"')
rep('${MK.some(x=>x[0]===tab)?`<nav class="chips sub"','${MK.some(x=>x[0]===tab)?`<nav class="chips sub"')
rep('const TABS=[["up","급상승"]','const TABS=[["mk","시장"],["up","급상승"]')
# dashboard view
dash=r'''
const dRow=(i,t,name,a,b,pct)=>`<button class="dr${t===selNow?" sel":""}" data-go="${esc(t)}"><span class="num k">${i+1}</span><span class="nm"><b>${esc(t)}</b><small>${esc(name||"")}</small></span><span class="num r"><b>${a}</b><small class="${cls(pct)}">${b}</small></span></button>`;
const dPanel=(title,key,rows)=>`<section class="dp" aria-label="${title}"><div class="dh"><b>${title}</b><a href="#${key}">전체 보기 →</a></div>${rows||`<div class="empty">자료 없음</div>`}</section>`;
function viewDash(){
  const N=7,mv=d=>mvList(d).slice(0,N).map((m,i)=>mvRow(m,i)).join("");
  const rk=k=>(RK[k]||[]).slice(0,N).map((r,i)=>rkRow(r,i,k)).join("");
  const rs=dil=>(RK.risk||[]).filter(r=>dil?r.c==="희석":r.c!=="희석").slice(0,N).map((r,i)=>`<${r.t?`button data-go="${esc(r.t)}"`:'div'} class="row${r.t===selNow?" sel":""}"><span class="rk num">${i+1}</span>${av({t:r.t||"?"})}<span class="nm"><b>${esc(r.t||"티커 미확인")} <span class="z" style="font-weight:500;font-size:13px">${esc(r.n||"")}</span></b><small>${esc(r.c||"")}${r.d?" · "+esc(r.d):""}</small></span><span class="rt num"><b>위험 ${esc(r.lv||"")}</b></span></${r.t?"button":"div"}>`).join("");
  return `<div class="dg">${dPanel("급상승","up",mv(1))}${dPanel("급하락","down",mv(-1))}${dPanel("거래량","vol",rk("vol"))}${dPanel("거래대금","val",rk("val"))}${dPanel("상폐·위험","risk",rs(0))}${dPanel("희석 위험","dil",rs(1))}</div>`;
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
    $("#app").className="app d";const y=scrollY;
    $("#app").innerHTML=shell("mk",(tk?"":viewDash())+(tk?`<a class="back" href="#mk">← 시장</a><div class="dcols">${detailBody(tk)}</div>`:""));
    const s0=S.find(x=>x.t===tk);if(s0)mountChart(s0);
    scrollTo(0,isDet?y:0);return}''')
rep('addEventListener("hashchange",route);','addEventListener("hashchange",route);document.addEventListener("keydown",e=>{if(e.key==="Escape"&&curTab==="mk"&&location.hash.startsWith("#s-"))location.hash="#mk"});')
rep('canSplit=["up","down","acc","vol","val"].includes(tab),split=canSplit&&innerWidth>=980;','canSplit=false,split=false;')
rep('let selNow="",curTab="up",','let selNow="",curTab=innerWidth>=1100?"mk":"up",')
rep('$("#app").className="app";$("#app").innerHTML=`<div class="pad"><a class="back" href="#${curTab}">← 목록</a></div><main class="pad">${detailBody(tk)}</main>`;','$("#app").className=wideD?"app d":"app";$("#app").innerHTML=`<div class="pad"><a class="back" href="#${curTab}">← 목록</a></div><main class="pad">${wideD?`<div class="dcols">${detailBody(tk)}</div>`:detailBody(tk)}</main>`;')
open('template15.html','w',encoding='utf8').write(t)
