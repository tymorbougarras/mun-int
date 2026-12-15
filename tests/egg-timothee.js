const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,vp] of [['pc',{width:1440,height:860}],['tel',{width:390,height:844}]]){
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/bureau/');await p.waitForTimeout(1500);
const st=p.locator('.mandat:not([hidden]) .mb[data-ph="timothee"] .mb-st');await st.scrollIntoViewIfNeeded();await p.waitForTimeout(400);
for(let k=0;k<14;k++){await st.click({force:true});await p.waitForTimeout(90)}
console.log(n,'après 14 clics bonbons:',await p.locator('.bonbon').count());
await st.click({force:true});await p.waitForTimeout(1300);console.log(n,'après 15 clics bonbons:',await p.locator('.bonbon').count());
await p.screenshot({path:'/tmp/munint-tests/timo-'+n+'.png'});
await p.waitForTimeout(6000);console.log(n,'à la fin:',await p.locator('.bonbon').count(),errs)}
await b.close()})();
