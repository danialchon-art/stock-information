const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const out=[];
for(const [w,h,dark] of [[1920,1080,false],[1920,1080,true],[1280,800,false],[1100,800,false],[800,900,false],[390,844,false]]){
const ctx=await b.newContext({viewport:{width:w,height:h},colorScheme:dark?'dark':'light'});const p=await ctx.newPage();const errs=[];
p.on('pageerror',e=>errs.push(e.message));
for(const hsh of ['','up','down','vol','val','risk','dil','acc','news','ev','mna','live','bad','fil','sq','mine','watch','s-FRHC','s-CSIQ','s-EVRL','s-CALC','s-GOVX']){
 await p.goto(''+'file://'+require('path').resolve(__dirname,'page15.html')+''+(hsh?'#'+hsh:''));await p.reload();await p.waitForTimeout(250);
 const o=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,len:document.body.innerText.length}));
 if(o.sw>o.cw+1||o.len<200)out.push(`${w}${dark?'D':''} #${hsh} overflow ${o.sw}>${o.cw} len ${o.len}`);}
if(errs.length)out.push(w+' errs '+errs.join('|'));await ctx.close()}
console.log(out.length?out.join('\n'):'CLEAN');await b.close()})();
