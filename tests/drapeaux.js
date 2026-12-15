const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,vp,mob] of [['pc',{width:1440,height:860},false],['tel',{width:390,height:844},true]]){
const p=await b.newPage({viewport:vp,hasTouch:mob,isMobile:mob});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#accueil');await p.waitForTimeout(1500);let res=[];
for(let essai=0;essai<5;essai++){
 const nm=await p.evaluate(i=>[...document.querySelectorAll('.marq .pz')].filter(e=>{const r=e.getBoundingClientRect();return r.left>0&&r.left<innerWidth-60})[0].textContent,essai);
 for(let k=0;k<7;k++){const bb=await p.evaluate(n=>{const pz=[...document.querySelectorAll('.marq .pz')].find(e=>e.textContent===n&&e.getBoundingClientRect().left>0);const r=pz.querySelector('.fl').getBoundingClientRect();return {x:r.left+22,y:r.top+18}},nm);
  if(mob)await p.touchscreen.tap(bb.x,bb.y);else await p.mouse.click(bb.x,bb.y);await p.waitForTimeout(120)}
 await p.waitForTimeout(1100);
 res.push(await p.evaluate(n=>{const pop=document.getElementById('pop'),img=pop.querySelector('.pop-fl img');const pz=[...document.querySelectorAll('.marq .pz')].find(e=>e.textContent===n&&e.getBoundingClientRect().left>0);
   return [n.slice(0,12),pop.classList.contains('on'),img.complete&&img.naturalWidth>0,getComputedStyle(img).opacity,getComputedStyle(pz.querySelector('.fl')).visibility,!!document.querySelector('.fl-fx')].join(' ')},nm));
 if(essai===0)await p.screenshot({path:'/tmp/munint-tests/t4-'+n+'.png'});
 await p.keyboard.press('Escape');await p.mouse.click(5,200);await p.waitForTimeout(1900)}
console.log(n,res.join(' | '),errs)}
await b.close()})();
