// Effet isolé de chaque race : tous les héros du groupe ont la même race (classes et familiers au hasard).
// Usage : node monorace.js [parties par race, taille et chemin] [fichier html]
const { chromium } = require('playwright');const path=require('path');
const N=+process.argv[2]||300;const FILE=path.resolve(process.argv[3]||path.join(__dirname,'../../jeu/index.html'));
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file://'+FILE);await p.waitForTimeout(300);
 const res=await p.evaluate((N)=>{const C=['rempart','tisseur','lamesort','pisteur','elementaliste','passeombre'],RA=['humain','marque','mah','oiseau','loutre','astreen'],FA=['gecko','hibou','lynx','chacal','tatou','panda'];
  const pick=(a)=>a[Math.floor(Math.random()*a.length)];const shuf=(a)=>a.slice().sort(()=>Math.random()-.5);const out={};
  for(const ra of RA)for(const k of [2,3,4,5])for(const route of ['raccourci','detour']){const key=ra;out[key]=out[key]||{w:0,n:0,down:0,revel:0,gadgets:0,upgrades:0,fouine:0,charge:0};
   for(let i=0;i<N;i++){const cls=shuf(C).slice(0,k);const cfg=cls.map((c,j)=>({name:'H'+j,cls:c,race:ra,fam:pick(FA)}));const r=window.PG_HEADLESS(cfg,route);const o=out[key];
    o.n++;o.w+=r.over==='victoire'?1:0;o.down+=r.down>0?1:0;o.revel+=r.revel;o.gadgets+=r.gadgets;o.upgrades+=r.upgrades;o.fouine+=r.fouine;o.charge+=r.charge;}}
  return out;},N);
 await b.close();console.log('erreurs JS :',errs.length?errs.slice(0,3).join(' | '):'aucune');
 console.log('race        réussite  ≥1 à terre  charge  | par partie : révélations gadgets améliorations fouineuse');
 for(const [k,o] of Object.entries(res))console.log(`${k.padEnd(10)} ${(100*o.w/o.n).toFixed(1).padStart(7)}% ${(100*o.down/o.n).toFixed(1).padStart(9)}% ${(o.charge/o.n).toFixed(1).padStart(7)}  | ${(o.revel/o.n).toFixed(2)} ${(o.gadgets/o.n).toFixed(2)} ${(o.upgrades/o.n).toFixed(2)} ${(o.fouine/o.n).toFixed(2)}`);})();
