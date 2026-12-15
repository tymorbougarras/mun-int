// MUN Panel : parcours complet sur ordinateur, téléphone, petit téléphone et animations coupées. Doit finir par « ERREURS: [] ».
// Serveur : cd site && python3 -m http.server 8765 ; puis : node tests/panel.js
const {chromium,devices}=require('playwright');const fs=require('fs');
const R='http://localhost:8765/',URL=R+'panel/',OUT='/tmp/munint-tests/';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const errs=[];const ok=(c,m)=>{if(!c)errs.push(m)};
for(const [n,opt] of [['pc',{viewport:{width:1440,height:900}}],['tel',devices['iPhone 13']],['petit',{viewport:{width:340,height:640},isMobile:true,hasTouch:true}],['calme',{viewport:{width:1280,height:800},reducedMotion:'reduce'}]]){
 const c=await b.newContext(opt);const p=await c.newPage();const t=s=>p.textContent(s);const w=ms=>p.waitForTimeout(ms);
 p.on('pageerror',e=>errs.push(n+' '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(n+' '+m.text())});
 p.on('requestfailed',r=>errs.push(n+' requête échouée '+r.url()));
 const over=async l=>ok(await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth)<=0,n+' débordement '+l);
 const sansTrack=async l=>{const x=await p.evaluate(()=>[...document.querySelectorAll('button,a')].filter(e=>!e.dataset.track).map(e=>e.outerHTML.slice(0,70)));ok(!x.length,n+' sans data-track '+l+' '+x.join(' | '))};
 const fermer=async()=>{await p.click('#box [data-a="ferme"] >> nth=0');await w(320)};
 const hist=async()=>{await p.click('[data-a="ovMenu"]');await w(300);await p.click('[data-a="ovHist"]');await w(300);const h=await t('#box');await fermer();return h};
 // départ : choix du preset, avec les pays cités dans le study guide
 await p.goto(URL);await w(700);ok(await p.isVisible('#ov.on'),n+' fenêtre de départ');await sansTrack('départ');await over('départ');
 await p.click('#cites');await p.click('[data-a="preset"][data-v="04"]');await w(400);
 ok(/\/panel\/g20\/$/.test(p.url()),n+' adresse du preset '+p.url());ok((await t('#titre')).includes('2008'),n+' titre');
 ok(await p.locator('#pane .it').count()===26,n+' 20 délégations + 6 citées '+await p.locator('#pane .it').count());
 // appel : seuils, un absent retiré de la bande
 ok((await t('#stats')).replace(/\D+/g,' ').trim()==='26 14 18',n+' seuils '+await t('#stats'));
 await p.click('[data-a="apTous"]');await p.click('[data-a="appel"][data-v$=":a"] >> nth=0');await w(200);
 ok((await t('#stats')).replace(/\D+/g,' ').trim()==='25 13 17',n+' seuils après absence '+await t('#stats'));
 ok(await p.locator('#marq .pz').count()>=25,n+' bande');await sansTrack('appel');await over('appel');
 // étapes : « Étape suivante » et la fenêtre des étapes
 await p.click('[data-a="suiv"]');ok((await t('#et-n')).startsWith('2.'),n+' étape suivante');
 await p.click('[data-a="ovEt"]');await w(300);await sansTrack('étapes');await p.click('#box [data-a="etape"][data-v="2"]');await w(300);ok((await t('#et-n')).startsWith('3.'),n+' choix d’étape');
 // orateurs et chrono (espace, clic sur l'anneau)
 await p.click('[data-a="tab"][data-v="sp"]');await p.click('[data-a="spTous"]');ok(await p.locator('#pane .it').count()===25,n+' orateurs');
 await p.click('[data-a="spOuvre"] >> nth=1');await p.click('#pane [data-a="spUp"]');await p.click('[data-a="spSuiv"]');
 ok((await t('#who h2'))==='Arabie saoudite',n+' orateur '+await t('#who h2'));ok(await p.locator('#marq .pz.on').count()>=1,n+' orateur animé dans la bande');
 await p.keyboard.press('Space');await w(1300);ok((await t('.tm'))==='0:59',n+' chrono '+await t('.tm'));
 await p.click('#ring');const t0=await t('.tm');await w(600);ok(await t('.tm')===t0,n+' clic sur l’anneau = pause');
 // point d'ordre : délégation, pause, badge dans la bande
 await p.click('#ring');await w(200);await p.click('[data-a="ovPo"]');await w(300);await sansTrack('point d’ordre');await p.click('#box [data-a="point"] >> nth=2');await w(400);
 const t1=await t('.tm');await w(700);ok(await t('.tm')===t1&&await p.isVisible('#ban'),n+' point d’ordre = pause');
 ok(await p.locator('#marq .po').count()>=1,n+' point d’ordre dans la bande');
 await p.click('#b-go');ok(!(await p.isVisible('#ban')),n+' reprise après le point');
 // céder le temps
 await p.click('[data-a="ovCede"]');await w(300);await p.click('[data-a="yQuest"]');await w(300);ok((await t('#sg-d')).includes('questions'),n+' céder aux questions');
 await p.click('[data-a="ovCede"]');await w(300);await p.click('[data-a="yDel"] >> nth=0');await w(300);ok((await t('#who h2'))==='Allemagne',n+' céder à une délégation '+await t('#who h2'));
 await p.click('[data-a="finOr"]');
 // fenêtre Temps : curseur et durées ; chrono orange puis rouge et dépassement
 await p.click('[data-a="ovTps"]');await w(300);await sansTrack('temps');await p.fill('#tps-r','120');ok((await t('#tps-v'))==='2:00',n+' curseur du temps');
 await p.click('#box [data-a="dur"][data-v="30"]');await p.click('#box [data-a="moins"]');await fermer();
 await p.keyboard.press('Space');await w(300);ok(await p.locator('#ring.warn').count()===1,n+' orange sous 15 s');
 await p.evaluate(()=>{const o=Date.now;Date.now=()=>o()+14600});await w(500);ok(await p.locator('#ring.over').count()===1,n+' rouge à zéro');
 await w(1900);ok(/^\+0:0[12]$/.test(await t('.tm')),n+' dépassement '+await t('.tm'));await p.screenshot({path:OUT+`panel-${n}-chrono.png`});await p.keyboard.press('Space');
 // motions : deux motions, la première rejetée, la seconde adoptée et lancée
 await p.click('[data-a="tab"][data-v="mo"]');await p.click('[data-a="moForm"]');await p.fill('#fm-ti','Le FMI');await p.selectOption('#fm-by',{index:2});await p.click('[data-a="moAdd"]');
 await p.click('[data-a="moForm"]');await p.fill('#fm-ti','Les banques');await p.fill('#fm-tm','5');await p.fill('#fm-per','90');ok((await t('#fm-n')).startsWith('3 '),n+' nombre d’orateurs '+await t('#fm-n'));await p.click('[data-a="moAdd"]');
 ok(await p.isVisible('#st-x'),n+' indicateur vote des motions');await sansTrack('motions');await over('motions');
 await p.click('[data-a="moNon"] >> nth=0');for(let i=0;i<13;i++)await p.click('[data-a="moPlus"]');await p.click('[data-a="moOui"]');
 await p.click('[data-a="moGo"]');ok(await p.isVisible('#mo-bar'),n+' temps restant de la motion');ok((await t('.tm'))==='1:30',n+' chrono de la motion '+await t('.tm'));
 await p.click('[data-a="tab"][data-v="mo"]');await p.click('[data-a="moHist"]');ok(await p.locator('#pane .tag.ko').count()===1,n+' historique des motions');
 await p.screenshot({path:OUT+`panel-${n}-motions.png`,fullPage:true});await p.click('#sp-act [data-a="finMotion"]');
 // vote nominal
 await p.click('[data-a="tab"][data-v="vo"]');await p.fill('#fv-ti','Déclaration de Washington');
 const pour=p.locator('[data-a="voix"][data-v$=":p"]');for(let i=0;i<13;i++)await pour.nth(i).click();await p.click('[data-a="voix"][data-v$=":c"] >> nth=14');
 ok(await p.locator('#vres .tag.ok').count()===1,n+' vote adopté à 13 sur 25');ok((await t('#vstats')).replace(/\D+/g,' ').trim()==='13 1 0',n+' décompte');await over('vote');await sansTrack('vote');await p.click('[data-a="voFin"]');
 // historique ligne par ligne
 const h=await hist();for(const x of ['Séance ouverte','Étape : Appel','Parole à Arabie saoudite','Point d’ordre de','cède son temps aux questions','a parlé','Chrono lancé','Motion proposée','Motion rejetée','Motion adoptée','Début de la motion','Vote de','Déclaration de Washington adopté'])ok(h.includes(x),n+' historique : '+x);
 // récap imprimable
 await p.click('[data-a="ovMenu"]');await w(300);await sansTrack('menu');await p.click('[data-a="ovRecap"]');await w(300);await p.evaluate(()=>{window.print=()=>{window.__imp=1}});await p.click('#box [data-a="imprimer"]');
 const imp=await t('#imp');ok(await p.evaluate(()=>window.__imp===1)&&imp.includes('Déclaration de Washington')&&imp.includes('Les banques')&&imp.includes('Parole à Allemagne'),n+' récap');
 await p.emulateMedia({media:'print'});ok(await p.isVisible('#imp')&&!(await p.isVisible('#stage')),n+' impression');if(n==='pc')await p.screenshot({path:OUT+'panel-impression.png',fullPage:true});await p.emulateMedia({media:'screen'});await fermer();
 // délégations : recherche FR et EN, sur mesure
 await p.click('[data-a="ovMenu"]');await w(300);await p.click('[data-a="ovDel"]');await w(300);await p.fill('#q','germany');ok((await t('#cat')).includes('Allemagne'),n+' recherche EN');
 await p.fill('#q','suède');await p.click('#cat button >> nth=0');ok((await t('#mes')).includes('Suède'),n+' ajout');
 await p.fill('#cu-n','Syldavie');await p.selectOption('#cu-nb','2');await p.selectOption('#cu-or','v');await p.click('[data-a="cuAdd"]');ok((await t('#mes')).includes('Syldavie'),n+' sur mesure');
 await sansTrack('délégations');await over('délégations');await p.screenshot({path:OUT+`panel-${n}-delegations.png`});await fermer();
 // paramètres : thème neutre (adresse /panel/neutre/g20/), nom de conférence, bande et conseils
 await p.click('[data-a="ovMenu"]');await w(300);await p.click('[data-a="ovSet"]');await w(300);await sansTrack('paramètres');await p.click('input[data-o="neutre"]');
 ok(/\/panel\/neutre\/g20\/$/.test(p.url())&&await p.evaluate(()=>document.body.classList.contains('neutre')),n+' neutre '+p.url());
 await p.fill('#set-conf','TSP MUN');ok((await t('#marque'))==='TSP MUN',n+' nom de conférence');
 await p.click('input[data-o="marq"]');ok(!(await p.isVisible('#marq')),n+' bande coupée');await p.click('input[data-o="tips"]');ok(!(await p.isVisible('#tips')),n+' conseils coupés');
 await p.screenshot({path:OUT+`panel-${n}-neutre.png`});await fermer();
 // anglais
 await p.click('[data-a="ovMenu"]');await w(300);await p.click('[data-a="lang"][data-v="en"]');await fermer();ok((await t('[data-a="suiv"]')).includes('Next step')&&(await t('#et-n')).includes('Opening speeches'),n+' anglais');await over('anglais');
 await p.click('[data-a="ovMenu"]');await w(300);await p.click('[data-a="lang"][data-v="fr"]');await fermer();
 // tout réinitialiser : séance et paramètres
 await p.click('[data-a="ovMenu"]');await w(300);await p.click('[data-a="ovReset"]');await w(300);await p.click('[data-a="toutRaz"]');await w(400);
 ok(/\/panel\/$/.test(p.url())&&!(await p.evaluate(()=>document.body.classList.contains('neutre')))&&(await t('#marque'))==='MUN Panel'&&await p.isVisible('[data-a="preset"]'),n+' tout réinitialiser '+p.url());
 await p.click('[data-a="preset"][data-v="04"]');await w(300);ok(await p.isVisible('#tips')&&await p.locator('#pane .it').count()===20,n+' paramètres remis à zéro');
 // adresses directes : neutre + procès (objection), crise (flash info), anciens liens
 const q=await c.newPage();q.on('pageerror',e=>errs.push(n+' '+e.message));
 await q.goto(URL+'neutre/truman/');await q.waitForTimeout(500);ok(await q.evaluate(()=>document.body.classList.contains('neutre')),n+' adresse neutre');
 ok((await q.textContent('#typ')).includes('Procès')&&(await q.textContent('#pane')).includes('Juges'),n+' preset procès');
 await q.click('#b-spec');ok(await q.isVisible('#flash.obj'),n+' objection');await q.click('[data-a="motif"] >> nth=2');await q.click('[data-a="objFin"] >> nth=0');ok(!(await q.isVisible('#flash')),n+' objection tranchée');
 await q.goto(URL+'?preset=04&neutre');await q.waitForTimeout(500);ok(/\/panel\/neutre\/g20\/$/.test(q.url()),n+' ancien lien '+q.url());
 await q.goto(URL);await q.waitForTimeout(400);await q.click('[data-a="vierge"][data-v="crise"]');await q.waitForTimeout(400);await q.click('#box [data-a="ferme"] >> nth=0');await q.waitForTimeout(300);
 await q.click('#b-spec');await q.waitForTimeout(300);await q.fill('#fl-t','Un navire a été arraisonné.');await q.click('[data-a="flash"]');ok(await q.isVisible('#flash.on'),n+' flash info');
 await q.screenshot({path:OUT+`panel-${n}-flash.png`});await q.click('[data-a="flashFin"]');
 for(let i=0;i<4;i++)await q.click('[data-a="suiv"]');ok((await q.textContent('#typ')).includes('2'),n+' boucle de crise '+await q.textContent('#typ'));
 await c.close();
}
// le bouton du site, et /panel sans barre finale
const c=await b.newContext({viewport:{width:1440,height:900}});const p=await c.newPage();p.on('pageerror',e=>errs.push('site '+e.message));
await p.goto(R+'simulations/');await p.waitForTimeout(2200);
ok(await p.isVisible('.panel-b[data-track="simulations-mun-panel"]'),'bouton MUN Panel');
await p.click('.panel-b');await p.waitForTimeout(800);ok(/\/panel\/$/.test(p.url()),'bouton -> /panel/ '+p.url());
await p.goto(R+'404.html');await p.evaluate(()=>history.replaceState(null,'','/panel/inconnu'));await p.goto(R+'404.html');
console.log('ERREURS:',JSON.stringify(errs));await b.close()})();
