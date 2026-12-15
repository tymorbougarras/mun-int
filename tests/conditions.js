const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();
const conds=[["pc-calme",{viewport:{width:1440,height:900},reducedMotion:"reduce"}],["tel-EN",{...devices["iPhone 13"]},"en"],["tablette",{...devices["iPad Mini"]}],["petit-tel",{viewport:{width:320,height:568},isMobile:true,hasTouch:true}],["tel-calme",{...devices["Pixel 7"],reducedMotion:"reduce"}]];
for(const [nom,opt,lang] of conds){const ctx=await b.newContext(opt);const p=await ctx.newPage();const err=[];p.on("pageerror",e=>err.push(e.message));p.on("console",m=>m.type()==="error"&&err.push(m.text()));
 await p.goto("http://localhost:8765/bureau/");await p.waitForTimeout(1200);
 if(lang){await p.evaluate(()=>document.querySelector('[data-lang="en"],button[onclick*="en"]')?.click());await p.waitForTimeout(1500)}
 const res={};
 for(const ph of ["timothee","lou","emrick","violette"]){const st=p.locator(`.mb[data-ph="${ph}"] .mb-st`);await st.scrollIntoViewIfNeeded();await p.waitForTimeout(300);
  for(let i=0;i<15;i++){await st.click({force:true});await p.waitForTimeout(80)}
  await p.waitForTimeout(1500);res[ph]=await p.evaluate(()=>({bb:document.querySelectorAll(".bonbon").length,vio:!!document.querySelector(".vio"),part:!!document.querySelector(".part"),lou:document.querySelector('.mb[data-ph="lou"] img').getAttribute("src").includes("-2")}));
  await p.waitForTimeout(11500)}
 const fin=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,restes:document.querySelectorAll(".bonbon,.vio,.part,.fum-l,.eclair,.fee").length,lou:document.querySelector('.mb[data-ph="lou"] img').getAttribute("src"),lang:document.documentElement.lang}));
 // simulations: Vincent
 await p.goto("http://localhost:8765/simulations/");await p.waitForTimeout(1200);
 const li=p.locator('.aw[data-who="vincent"]').first();let vin="absent";
 if(await li.count()){await li.scrollIntoViewIfNeeded();for(let i=0;i<15;i++){await li.click({force:true});await p.waitForTimeout(80)}await p.waitForTimeout(1000);vin=await p.evaluate(()=>!!document.querySelector(".fee"));await p.waitForTimeout(7000)}
 const fin2=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,restes:document.querySelectorAll(".fee").length}));
 console.log(nom,JSON.stringify({res,fin,vin,fin2,err}));await ctx.close()}
await b.close()})();
