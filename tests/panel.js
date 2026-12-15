// MUN Panel : parcours complet sur ordinateur, téléphone et petit téléphone. Doit finir par « ERREURS: [] ».
// Serveur : cd site && python3 -m http.server 8765 ; puis : node tests/panel.js
const {chromium,devices}=require('playwright');const fs=require('fs');
const URL='http://localhost:8765/panel/',OUT='/tmp/munint-tests/';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const errs=[];const ok=(c,m)=>{if(!c)errs.push(m)};
for(const [n,opt] of [['pc',{viewport:{width:1440,height:900}}],['tel',devices['iPhone 13']],['petit',{viewport:{width:340,height:640},isMobile:true,hasTouch:true}],['calme',{viewport:{width:1280,height:800},reducedMotion:'reduce'}]]){
 const c=await b.newContext(opt);const p=await c.newPage();const t=s=>p.textContent(s);
 p.on('pageerror',e=>errs.push(n+' '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(n+' '+m.text())});
 p.on('requestfailed',r=>errs.push(n+' requête échouée '+r.url()));
 const over=async l=>ok(await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth)<=0,n+' débordement '+l);
 const sansTrack=async l=>{const x=await p.evaluate(()=>[...document.querySelectorAll('button,a')].filter(e=>!e.dataset.track).map(e=>e.outerHTML.slice(0,70)));ok(!x.length,n+' sans data-track '+l+' '+x.join(' | '))};
 // accueil du panel, preset G20
 await p.goto(URL);await p.waitForTimeout(600);ok(await p.isVisible('#ov.on'),n+' fenêtre de départ');await sansTrack('départ');await over('départ');
 await p.click('[data-a="preset"][data-v="04"]');await p.waitForTimeout(300);
 ok(/preset=04/.test(p.url()),n+' adresse du preset');ok((await t('#titre')).includes('2008'),n+' titre');ok(await p.isVisible('#b-guide'),n+' study guide');
 ok(await p.getAttribute('#b-guide','href')==='guide-g20/',n+' lien study guide');
 // appel : 20 présents, majorité 11, un absent retiré de la bande
 ok((await t('.stats')).replace(/\D+/g,' ').trim()==='20 11 14',n+' seuils '+await t('.stats'));
 await p.click('[data-a="apTous"]');await p.click('[data-a="appel"][data-v$=":a"] >> nth=0');
 ok((await t('.stats')).replace(/\D+/g,' ').trim()==='19 10 13',n+' seuils après absence');
 ok(await p.locator('#marq .pz').count()>=19,n+' bande');await sansTrack('appel');await over('appel');
 // orateurs et chrono (espace)
 await p.click('[data-a="etape"][data-v="2"]');await p.click('[data-a="spTous"]');ok(await p.locator('#pane .it').count()===19,n+' orateurs');
 await p.click('[data-a="spDn"] >> nth=0');await p.click('[data-a="spSuiv"]');
 ok((await t('.sg-who h1'))==='Arabie saoudite',n+' orateur '+await t('.sg-who h1'));ok(await p.locator('#marq .pz.on').count()>=1,n+' orateur animé dans la bande');
 await p.keyboard.press('Space');await p.waitForTimeout(1300);ok((await t('.tm'))==='0:59',n+' chrono '+await t('.tm'));
 await p.click('[data-a="point"][data-v="o"]');const t1=await t('.tm');await p.waitForTimeout(700);ok(await t('.tm')===t1&&await p.isVisible('.ban'),n+' point = pause');
 await p.click('[data-a="reprendre"]');await p.click('[data-a="yQuest"]');ok(await p.isVisible('.sg-q'),n+' yield questions');
 await p.selectOption('#yl',{index:1});ok((await t('.sg-who h1'))==='Allemagne',n+' yield délégation');
 await p.click('[data-a="yChair"]');
 // débordement du chrono : orange puis rouge, +0:0x
 await p.click('[data-a="dur"][data-v="30"]');await p.click('[data-a="moins"]');await p.keyboard.press('Space');await p.waitForTimeout(300);ok(await p.locator('#ring.warn').count()===1,n+' orange sous 15 s');await p.evaluate(()=>{const o=Date.now;Date.now=()=>o()+14600});await p.waitForTimeout(500);
 ok(await p.locator('#ring.over').count()===1,n+' rouge à zéro');await p.waitForTimeout(1900);ok(/^\+0:0[12]$/.test(await t('.tm')),n+' dépassement '+await t('.tm'));
 await p.screenshot({path:OUT+`panel-${n}-chrono.png`});await p.keyboard.press('Space');
 // motions : deux motions, la première rejetée, la seconde adoptée et lancée
 await p.click('[data-a="tab"][data-v="mo"]');await p.fill('#fm-ti','Le FMI');await p.selectOption('#fm-by',{index:2});await p.click('[data-a="moAdd"]');
 await p.fill('#fm-ti','Les banques');await p.fill('#fm-tm','5');await p.fill('#fm-ps','30');ok((await t('#fm-n')).startsWith('3 '),n+' nombre d’orateurs '+await t('#fm-n'));await p.click('[data-a="moAdd"]');
 ok(await p.isVisible('#st-x'),n+' indicateur vote des motions');await sansTrack('motions');await over('motions');
 await p.click('[data-a="moNon"] >> nth=0');for(let i=0;i<10;i++)await p.click('[data-a="moPlus"]');await p.click('[data-a="moOui"]');
 await p.click('[data-a="moGo"]');ok(await p.isVisible('#mo-bar'),n+' temps restant de la motion');ok((await t('.tm'))==='1:30',n+' chrono de la motion '+await t('.tm'));
 await p.click('[data-a="tab"][data-v="mo"]');ok(await p.locator('#pane .tag.ko').count()===1&&await p.locator('#pane .tag.ok').count()>=1,n+' historique des motions');
 await p.screenshot({path:OUT+`panel-${n}-motions.png`,fullPage:true});await p.click('[data-a="finMotion"] >> nth=0');
 // vote nominal
 await p.click('[data-a="tab"][data-v="vo"]');await p.fill('#fv-ti','Déclaration de Washington');
 const pour=p.locator('[data-a="voix"][data-v$=":p"]');for(let i=0;i<10;i++)await pour.nth(i).click();await p.click('[data-a="voix"][data-v$=":c"] >> nth=11');
 ok(await p.locator('#pane .hint .tag.ok').count()===1,n+' vote adopté à 10 sur 19');await over('vote');await sansTrack('vote');await p.click('[data-a="voFin"]');
 // récap imprimable
 await p.click('[data-a="tab"][data-v="re"]');await p.evaluate(()=>{window.print=()=>{window.__imp=1}});await p.click('[data-a="imprimer"]');
 const imp=await t('#imp');ok(await p.evaluate(()=>window.__imp===1)&&imp.includes('Déclaration de Washington')&&imp.includes('Les banques')&&imp.includes('Allemagne'),n+' récap');
 await p.emulateMedia({media:'print'});ok(await p.isVisible('#imp')&&!(await p.isVisible('#stage')),n+' impression');if(n==='pc')await p.screenshot({path:OUT+'panel-impression.png',fullPage:true});await p.emulateMedia({media:'screen'});
 // délégations : recherche FR et EN, sur mesure
 await p.click('[data-a="ovDel"]');await p.fill('#q','germany');ok((await t('#cat')).includes('Allemagne'),n+' recherche EN');
 await p.fill('#q','suède');await p.click('#cat button >> nth=0');ok((await t('#mes')).includes('Suède'),n+' ajout');
 await p.fill('#cu-n','Syldavie');await p.selectOption('#cu-nb','2');await p.selectOption('#cu-or','v');await p.click('[data-a="cuAdd"]');ok((await t('#mes')).includes('Syldavie'),n+' sur mesure');
 await sansTrack('délégations');await over('délégations');await p.screenshot({path:OUT+`panel-${n}-delegations.png`});await p.click('#box [data-a="ferme"] >> nth=0');
 // paramètres : thème neutre, nom de conférence, bande et conseils
 await p.click('[data-a="ovSet"]');await sansTrack('paramètres');await p.click('input[data-o="neutre"]');ok(/neutre/.test(p.url())&&await p.evaluate(()=>document.body.classList.contains('neutre')),n+' neutre');
 ok(!(await p.isVisible('.pb-brand img')),n+' logo masqué');await p.fill('#set-conf','TSP MUN');ok((await t('#marque'))==='TSP MUN',n+' nom de conférence');
 await p.click('input[data-o="marq"]');ok(!(await p.isVisible('#marq')),n+' bande coupée');await p.click('input[data-o="tips"]');ok(await p.locator('.tips').count()===0,n+' conseils coupés');
 await p.screenshot({path:OUT+`panel-${n}-neutre.png`});await p.click('#box [data-a="ferme"] >> nth=0');
 // anglais
 await p.click('#b-en');ok((await t('[data-a="suiv"]')).includes('Next step')&&(await t('#steps')).includes('Roll call'),n+' anglais');await over('anglais');await p.click('#b-fr');
 // liens directs : neutre, procès (objection), crise (flash info)
 const q=await c.newPage();q.on('pageerror',e=>errs.push(n+' '+e.message));
 await q.goto(URL+'?neutre&preset=03');await q.waitForTimeout(500);ok(await q.evaluate(()=>document.body.classList.contains('neutre')),n+' lien neutre');
 ok((await q.textContent('#typ')).includes('Procès')&&(await q.textContent('#pane')).includes('Juges'),n+' preset procès');
 await q.click('[data-a="objection"]');ok(await q.isVisible('#flash.obj'),n+' objection');await q.click('[data-a="motif"] >> nth=2');await q.click('[data-a="objFin"] >> nth=0');ok(!(await q.isVisible('#flash')),n+' objection tranchée');
 await q.goto(URL);await q.waitForTimeout(400);await q.click('[data-a="vierge"][data-v="crise"]');await q.click('#box [data-a="ferme"] >> nth=0');
 await q.click('[data-a="ovFlash"]');await q.fill('#fl-t','Un navire a été arraisonné.');await q.click('[data-a="flash"]');ok(await q.isVisible('#flash.on'),n+' flash info');
 await q.screenshot({path:OUT+`panel-${n}-flash.png`});await q.click('[data-a="flashFin"]');
 for(let i=0;i<4;i++)await q.click('[data-a="suiv"]');ok((await q.textContent('.sg-et')).includes('2'),n+' boucle de crise '+await q.textContent('.sg-et'));
 await c.close();
}
// le bouton du site
const c=await b.newContext({viewport:{width:1440,height:900}});const p=await c.newPage();await p.goto('http://localhost:8765/simulations/');await p.waitForTimeout(2200);
ok(await p.isVisible('.panel-b[data-track="simulations-mun-panel"]'),'bouton MUN Panel');await p.screenshot({path:OUT+'panel-bouton.png'});
await p.click('.panel-b');await p.waitForTimeout(800);ok(/\/panel\/$/.test(p.url()),'bouton -> /panel/ '+p.url());
console.log('ERREURS:',JSON.stringify(errs));await b.close()})();
