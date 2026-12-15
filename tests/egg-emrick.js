const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [nom,opt] of [["pc",{viewport:{width:1440,height:900}}],["tel",{...devices["iPhone 13"]}]]){const ctx=await b.newContext(opt);const p=await ctx.newPage();const err=[];p.on("pageerror",e=>err.push(e.message));p.on("console",m=>m.type()==="error"&&err.push(m.text()));
 await p.goto("http://localhost:8765/bureau/");await p.waitForTimeout(1200);
 const st=p.locator('.mb[data-ph="emrick"] .mb-st');await st.scrollIntoViewIfNeeded();await p.waitForTimeout(1200);
 for(let i=0;i<15;i++){await st.click({force:true});await p.waitForTimeout(80)}
 const l=[];const t0=Date.now();
 for(const [t,shot] of [[1000,1],[2400,1],[3200,0],[6000,0],[10600,1],[12500,0],[14500,0]]){await p.waitForTimeout(Math.max(0,t-(Date.now()-t0)));
  if(shot)await p.screenshot({path:`/tmp/munint-tests/trot-${nom}-${t}.png`});
  l.push(t+":"+await p.evaluate(()=>{const d=document.querySelector(".part");if(!d)return "absent";const r=d.getBoundingClientRect();return Math.round(r.left)+(r.right<0||r.left>innerWidth?" hors":" visible")+" sw="+document.documentElement.scrollWidth}))}
 const sel=await p.evaluate(()=>[getComputedStyle(document.body).userSelect,getComputedStyle(document.querySelector("h1,h2")).userSelect,document.querySelector("input,textarea")?getComputedStyle(document.querySelector("input,textarea")).userSelect:"-"]);
 await p.goto("http://localhost:8765/contact/");await p.waitForTimeout(800);
 const sel2=await p.evaluate(()=>[...document.querySelectorAll("input,textarea")].map(e=>getComputedStyle(e).userSelect));
 console.log(nom,JSON.stringify({l,sel,sel2,err}));await ctx.close()}
await b.close()})();
