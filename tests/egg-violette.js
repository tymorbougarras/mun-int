const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [nom,opt] of [["pc",{viewport:{width:1440,height:900}}],["tel",devices["iPhone 13"]]]){
 const p=await b.newPage(opt);const err=[];p.on("pageerror",e=>err.push(e.message));p.on("console",m=>m.type()==="error"&&err.push(m.text()));
 await p.goto("http://localhost:8765/bureau/");await p.waitForTimeout(1500);
 const st=p.locator('.mb[data-ph="violette"] .mb-st');await st.scrollIntoViewIfNeeded();await p.waitForTimeout(500);
 if(nom==="pc"){} 
 for(let i=0;i<15;i++){await st.click({force:true});await p.waitForTimeout(90)}
 await p.waitForTimeout(2600);await p.screenshot({path:`/tmp/munint-tests/vio-${nom}-1.png`});
 const info=await p.evaluate(()=>({vio:!!document.querySelector(".vio"),bb:document.querySelectorAll(".bonbon").length,sw:document.documentElement.scrollWidth,iw:innerWidth}));
 await p.waitForTimeout(9500);
 const apres=await p.evaluate(()=>({vio:!!document.querySelector(".vio"),op:getComputedStyle(document.querySelector('.mb[data-ph="violette"] img')).opacity}));
 await p.screenshot({path:`/tmp/munint-tests/vio-${nom}-2.png`});
 // re-trigger and leave page
 for(let i=0;i<15;i++){await st.click({force:true});await p.waitForTimeout(90)}
 await p.waitForTimeout(800);await p.evaluate(()=>document.querySelector('a[href="contact/"]').click());await p.waitForTimeout(1500);
 const quit=await p.evaluate(()=>({vio:!!document.querySelector(".vio")}));
 console.log(nom,JSON.stringify({info,apres,quit,err}));await p.close()}
await b.close()})();
