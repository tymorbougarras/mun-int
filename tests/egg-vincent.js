const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const D='/tmp/munint-tests/';
for(const [n,vp] of [['pc',{width:1440,height:860}],['tel',{width:390,height:844}]]){
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/simulations/');await p.waitForTimeout(1300);
const li=p.locator('.aw[data-who="vincent"]').first();await li.scrollIntoViewIfNeeded();await p.waitForTimeout(300);
for(let k=0;k<15;k++){await li.click({force:true});await p.waitForTimeout(90)}
await p.waitForTimeout(1500);await p.screenshot({path:D+'vin-'+n+'-1.png'});
await p.waitForTimeout(1500);await p.screenshot({path:D+'vin-'+n+'-2.png'});
await p.waitForTimeout(4500);console.log(n,'fée restante',await p.locator('.fee').count(),'payettes',await p.locator('.payette').count(),'débordement',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),errs)}
await b.close()})();
