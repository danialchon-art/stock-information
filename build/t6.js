const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const errs=[];
for(const [w,n] of [[1280,'d'],[400,'m']]){const p=await(await b.newContext({viewport:{width:w,height:900}})).newPage();p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/claude/build/page9.html');
for(const h of ['up','down','acc','news','ev','mna','sq']){await p.evaluate(h=>location.hash=h,h);await p.waitForTimeout(250);
 const hs=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);console.log(n,h,'hscroll',hs,'rows',await p.evaluate(()=>document.querySelectorAll('.row').length));}
await p.evaluate(()=>location.hash='news');await p.waitForTimeout(200);await p.screenshot({path:'f-news-'+n+'.png'});
await p.evaluate(()=>location.hash='s-JLHL');await p.waitForTimeout(250);await p.screenshot({path:'f-uni-'+n+'.png'});
await p.evaluate(()=>location.hash='s-LINK');await p.waitForTimeout(250);await p.screenshot({path:'f-link-'+n+'.png'});
await p.evaluate(()=>location.hash='s-ZZZZ');await p.waitForTimeout(250);console.log(n,'unknown ok',(await p.evaluate(()=>document.body.innerText)).includes('수록되지 않은'));
}
console.log(JSON.stringify(errs));await b.close()})();
