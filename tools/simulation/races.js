// Simulation en masse : toutes les compositions de classes (2 à 5 héros), races et familiers tirés au hasard,
// les deux chemins forcés à tour de rôle. Usage : node races.js [parties par composition et par chemin] [fichier html]
const { chromium } = require('playwright');
const path = require('path');
const N = +process.argv[2] || 40;
const FILE = path.resolve(process.argv[3] || path.join(__dirname, '../../jeu/index.html'));
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + FILE); await p.waitForTimeout(300);
  const res = await p.evaluate((N) => {
    const C = ['rempart','tisseur','lamesort','pisteur','elementaliste','passeombre'], RA = ['humain','marque','mah','oiseau','loutre','astreen'], FA = ['salamandre','hibou','lynx','hermine','herisson','loir'];
    const combos = []; const rec = (st,k,acc) => { if (acc.length===k){combos.push(acc.slice());return;} for (let i=st;i<C.length;i++){acc.push(C[i]);rec(i+1,k,acc);acc.pop();} };
    for (const k of [2,3,4,5]) rec(0,k,[]);
    const pick = (a) => a[Math.floor(Math.random()*a.length)]; const out = [];
    for (const cb of combos) for (const route of ['raccourci','detour']) for (let i=0;i<N;i++) {
      const RAS=RA.map((r)=>[Math.random(),r]).sort((a,b)=>a[0]-b[0]).map((x)=>x[1]);const cfg = cb.map((c,j) => ({name:'H'+j, cls:c, race:RAS[j], fam:pick(FA)}));
      const r = window.PG_HEADLESS(cfg, route); out.push({cls:cb, races:cfg.map(c=>c.race), fams:cfg.map(c=>c.fam), w:r.over==='victoire'?1:0, cause:r.cause, route:r.route, down:r.down, charge:r.charge, rapport:r.rapport, items:r.items});
    }
    return out;
  }, N);
  await b.close();
  const pct = (a) => a.length ? (100*a.reduce((x,y)=>x+y,0)/a.length).toFixed(1)+'%' : '—';
  const avg = (a) => a.length ? (a.reduce((x,y)=>x+y,0)/a.length).toFixed(2) : '—';
  console.log(`${res.length} parties · erreurs JS : ${errs.length ? errs.slice(0,3).join(' | ') : 'aucune'}`);
  console.log('\nPar taille et par chemin (réussite · échec lanterne · échec héros · au moins 1 héros à terre)');
  for (const k of [2,3,4,5]) for (const rt of ['raccourci','detour']) {
    const s = res.filter(r => r.cls.length===k && r.route===rt);
    console.log(`  ${k} héros ${rt.padEnd(9)} ${pct(s.map(r=>r.w)).padStart(6)} · lanterne ${pct(s.map(r=>r.cause==='lanterne'?1:0)).padStart(6)} · héros ${pct(s.map(r=>r.cause==='heros'?1:0)).padStart(6)} · ≥1 à terre ${pct(s.map(r=>r.down>0?1:0)).padStart(6)} · charge finale ${avg(s.filter(r=>r.w).map(r=>r.charge))}`);
  }
  const by = (getter, keys, label) => {
    console.log(`\nPar ${label} (réussite des groupes qui en comptent au moins un · sans)`);
    for (const k of keys) { const w = res.filter(r => getter(r).includes(k)).map(r=>r.w), wo = res.filter(r => !getter(r).includes(k)).map(r=>r.w);
      console.log(`  ${k.padEnd(14)} ${pct(w).padStart(6)} · ${pct(wo).padStart(6)}  (écart ${((parseFloat(pct(w))-parseFloat(pct(wo)))).toFixed(1)})`); }
  };
  by(r=>r.races, ['humain','marque','mah','oiseau','loutre','astreen'], 'race');
  by(r=>r.cls, ['rempart','tisseur','lamesort','pisteur','elementaliste','passeombre'], 'classe');
  by(r=>r.fams, ['salamandre','hibou','lynx','hermine','herisson','loir'], 'familier');
  console.log(`\nRapport moyen ${avg(res.map(r=>r.rapport))}/4 · objets trouvés en moyenne ${avg(res.map(r=>r.items))}`);
})();
