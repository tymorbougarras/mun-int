const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:860}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
const D='/tmp/munint-tests/';
await p.goto('http://localhost:8765/');await p.waitForTimeout(1600);await p.screenshot({path:D+'fan-0.png',clip:{x:780,y:120,width:640,height:560}});
const pos=()=>p.evaluate(()=>[...document.querySelectorAll('.fan a')].map(a=>a.dataset.sim.slice(4)+':'+a.dataset.pos).join(' '));
console.log('début',await pos());
{const r=await p.locator('.fan a[data-pos="1"] img').boundingBox();await p.mouse.click(r.x+r.width-25,r.y+r.height/2);}await p.waitForTimeout(380);await p.screenshot({path:D+'fan-mid.png',clip:{x:780,y:120,width:640,height:560}});
await p.waitForTimeout(900);console.log('clic droite',await pos(),new URL(p.url()).pathname);await p.screenshot({path:D+'fan-1.png',clip:{x:780,y:120,width:640,height:560}});
{const r=await p.locator('.fan a[data-pos="2"] img').boundingBox();await p.mouse.click(r.x+25,r.y+r.height/2);}await p.waitForTimeout(1500);console.log('clic gauche',await pos(),new URL(p.url()).pathname);
// fps pendant rotation
const cdp=await p.context().newCDPSession(p);await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
const fps=await p.evaluate(()=>new Promise(r=>{let n=0;const t0=performance.now();document.querySelector('.fan-b[data-dir="1"]').click();(function f(t){n++;if(t-t0<900)requestAnimationFrame(f);else r(Math.round(n/((t-t0)/1000)))})(t0)}));
console.log('fps rotation x4',fps);await cdp.send('Emulation.setCPUThrottlingRate',{rate:1});
await p.waitForTimeout(1200);await p.click('.fan a[data-pos="0"]',{force:true});await p.waitForTimeout(1500);console.log('clic devant ->',new URL(p.url()).pathname,errs);
await b.close()})();
