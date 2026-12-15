const {chromium,devices}=require('playwright');
const URL='http://localhost:8765/';
(async()=>{const b=await chromium.launch();const errs=[];const rep={push:x=>console.log(x),join:()=>""};
const pages=["accueil","prochaine","mun","mun-proces","mun-crise","simulations","guide-g20","guide-truman","bureau","contact","mentions-legales"];
for(const [n,opt] of [['pc',{viewport:{width:1440,height:900},deviceScaleFactor:1}],['tab',{viewport:{width:900,height:1100}}],['tel',devices['iPhone 13']],['petit',{viewport:{width:340,height:640},isMobile:true,hasTouch:true}]]){
 const c=await b.newContext(opt);const p=await c.newPage();
 p.on('pageerror',e=>errs.push(n+' '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(n+' '+m.text())});
 p.on('requestfailed',r=>errs.push(n+' requête échouée '+r.url()));
 for(const pg of pages){
  await p.goto(URL+(pg==='accueil'?'':pg+'/'));await p.waitForTimeout(2100);
  await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,30))}scrollTo(0,0)});
  await p.evaluate(()=>document.querySelectorAll('.rv').forEach(e=>e.classList.add('in')));await p.waitForTimeout(900);
  const r=await p.evaluate(()=>{const W=innerWidth;const on=document.querySelector('main.page.on');
    const wide=[...on.querySelectorAll('*')].filter(e=>{const s=getComputedStyle(e);if(s.position==='fixed'||e.closest('.marq,.ghost-word,.rd-scroll,.subnav,.tabs'))return false;const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+1||r.left<-1)}).slice(0,4).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right));
    const imgs=[...document.querySelectorAll('img')].filter(i=>i.getAttribute("src")&&i.complete&&i.naturalWidth===0&&i.loading!=="lazy").map(i=>i.src);
    const ids=new Set([...document.querySelectorAll('main.page')].map(m=>m.id.slice(2)));const al=["mun-classique","mun-proces","mun-crise"];
    const dead=[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(v=>/^#|^[a-z0-9-]+\/$/.test(v)).map(v=>v.replace(/^#|\/$/g,'')).filter(h=>h&&!ids.has(h)&&!al.includes(h)&&h!=="panel");
    const nolink=[...document.querySelectorAll('a')].filter(a=>!a.getAttribute('href')).map(a=>a.outerHTML.slice(0,80));
    return {page:on.id,over:document.documentElement.scrollWidth-W,wide,imgs,dead:[...new Set(dead)],nolink,h:document.documentElement.scrollHeight,vh:innerHeight}});
  rep.push(n+' '+pg+' '+JSON.stringify(r));
  await p.screenshot({path:`apercus/v3-${n}-${pg}.png`,fullPage:pg!=='accueil'&&!pg.startsWith('guide-')});
 }
 // sous-onglets MUN
 await p.goto(URL+'mun/');await p.waitForTimeout(2200);
 for(const tab of ['classique','proces','crise']){
  await p.click(`.tabs button[data-tab="${tab}"]`);await p.waitForTimeout(300);
  const sps=await p.$$eval(`#mun-${tab} .subnav button`,bs=>bs.map(b=>b.dataset.sp));
  for(const sp of sps){await p.click(`button[data-sp="${sp}"]`);await p.waitForTimeout(650);
   await p.evaluate(()=>document.querySelectorAll('.rv').forEach(e=>e.classList.add('in')));await p.waitForTimeout(500);
   const r=await p.evaluate(sp=>{const el=document.getElementById(sp);const W=innerWidth;
     const wide=[...el.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+1||r.left<-1)}).slice(0,3).map(e=>e.tagName+'.'+e.className);
     return {visible:el.offsetHeight>0,over:document.documentElement.scrollWidth-W,wide}},sp);
   rep.push(n+' sous-onglet '+sp+' '+JSON.stringify(r));
   const el=await p.$('#'+sp);if(n==='pc'||n==='tel')await el.screenshot({path:`apercus/v3-${n}-sp-${sp}.png`});}
 }
 if(n==='tel'||n==='petit'){await p.goto(URL);await p.waitForTimeout(2300);await p.click('#burger');await p.waitForTimeout(900);await p.screenshot({path:`apercus/v3-${n}-menu.png`});
   const mo=await p.evaluate(()=>{const W=innerWidth;return [...document.querySelectorAll('.menu *')].filter(e=>e.getBoundingClientRect().right>W+1).map(e=>e.className).slice(0,3)});rep.push(n+' menu débordements '+JSON.stringify(mo));
   await p.click('.menu a[href="bureau/"]');await p.waitForTimeout(2300);rep.push(n+' menu->bureau '+await p.evaluate(()=>document.querySelector('main.page.on').id+' menu-on='+document.body.classList.contains('menu-on')));}
 // lecteur + zoom
 await p.goto(URL+'guide-g20/');await p.waitForTimeout(2200);await p.click('.rd-p[data-i="3"]');await p.waitForTimeout(800);
 rep.push(n+' lightbox '+await p.evaluate(()=>document.getElementById('lb').classList.contains('on')+' '+document.querySelector('#lb img').naturalWidth));
 if(n==='tel')await p.screenshot({path:'apercus/v3-tel-zoom.png'});
 await p.keyboard.press('Escape');await p.waitForTimeout(300);
 // affiche simulations -> lightbox
 await p.goto(URL+'simulations/');await p.waitForTimeout(2200);await p.click('.sim-p .hang >> nth=0');await p.waitForTimeout(600);
 rep.push(n+' affiche zoom '+await p.evaluate(()=>document.getElementById('lb').classList.contains('on')));
 // navigation par clic avec rideau
 await p.goto(URL);await p.waitForTimeout(2300);
 if(n==='pc'){await p.click('.links a[href="contact/"]');await p.waitForTimeout(2300);rep.push(n+' clic nav -> '+await p.evaluate(()=>document.querySelector('main.page.on').id+' '+location.pathname));}
 // MUN Panel (page à part) : départ, preset G20, débordements, boutons sans data-track. Parcours complet : tests/panel.js
 await p.goto(URL+'panel/');await p.waitForTimeout(700);await p.screenshot({path:`apercus/v3-${n}-panel-depart.png`});
 await p.click('[data-a="preset"][data-v="04"]');await p.waitForTimeout(400);await p.click('[data-a="suiv"]');await p.click('[data-a="suiv"]');await p.click('[data-a="spTous"]');await p.click('[data-a="spSuiv"]');await p.waitForTimeout(500);
 rep.push(n+' panel '+JSON.stringify(await p.evaluate(()=>({over:document.documentElement.scrollWidth-innerWidth,delegations:document.querySelectorAll('#pane .it').length,
   imgs:[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.loading!=="lazy").map(i=>i.src),sansTrack:[...document.querySelectorAll('button,a')].filter(e=>!e.dataset.track).length}))));
 await p.screenshot({path:`apercus/v3-${n}-panel.png`,fullPage:true});
 await c.close();
}
console.log(rep.join('\n'));console.log('ERREURS:',JSON.stringify(errs));await b.close()})();
