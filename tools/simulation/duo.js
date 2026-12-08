// Simulation du jeu à deux : les 15 paires de classes, races (4 du jeu de base) et familiers tirés
// au hasard et toujours différents entre les deux héros, les deux chemins à tour de rôle.
// Usage : node duo.js [parties par paire et par chemin] '[{"name":"...","tune":{...}}, ...]'
const { chromium } = require('playwright');
const path = require('path');
const N = +process.argv[2] || 200;
const VARIANTS = JSON.parse(process.argv[3] || '[{"name":"référence","tune":{}}]');
const FILE = path.resolve(path.join(__dirname, '../../jeu/index.html'));
(async () => {
  const b = await chromium.launch(); const errs = []; const all = {};
  for (const V of VARIANTS) {
    const p = await b.newPage(); p.on('pageerror', e => errs.push(e.message));
    await p.goto('file://' + FILE); await p.waitForTimeout(200);
    const res = await p.evaluate(([V, N]) => {
      window.PG_TUNE(V);
      const C = ['rempart','tisseur','lamesort','pisteur','elementaliste','passeombre'];
      const RA = V.races || ['humain','marque','mah','astreen'];
      const FA = ['salamandre','hibou','lynx','hermine','herisson','loir'];
      const two = (a) => { const s = a.slice().sort(() => Math.random() - 0.5); return [s[0], s[1]]; };
      const out = [];
      for (let i = 0; i < C.length; i++) for (let j = i + 1; j < C.length; j++)
        for (const route of ['raccourci','detour']) for (let k = 0; k < N; k++) {
          const ra = two(RA), fa = two(FA);
          const cfg = [{name:'A',cls:C[i],race:ra[0],fam:fa[0]},{name:'B',cls:C[j],race:ra[1],fam:fa[1]}];
          const r = window.PG_HEADLESS(cfg, route);
          out.push({cls:[C[i],C[j]],races:ra,fams:fa,route,w:r.over==='victoire'?1:0,cause:r.cause,down:r.down,charge:r.charge,rapport:r.rapport,raised:r.raised||0,famKo:r.famKo||0,minR:r.minR,po:r.po,rounds:r.fights.map(f=>f[1]||0)});
        }
      return out;
    }, [V, N]);
    await p.close(); all[V.name] = res;
    const pct = (a) => a.length ? Math.round(100 * a.reduce((x, y) => x + y, 0) / a.length) : NaN;
    const avg = (a) => a.length ? (a.reduce((x, y) => x + y, 0) / a.length).toFixed(1) : '—';
    console.log(`\n### ${V.name} (${res.length} parties)`);
    console.log(`  victoire ${pct(res.map(r=>r.w))} % · raccourci ${pct(res.filter(r=>r.route==='raccourci').map(r=>r.w))} % · détour ${pct(res.filter(r=>r.route==='detour').map(r=>r.w))} %`);
    console.log(`  échecs : lanterne ${pct(res.map(r=>r.cause==='lanterne'?1:0))} % · héros ${pct(res.map(r=>r.cause==='heros'?1:0))} % · ≥1 héros à terre à la fin ${pct(res.map(r=>r.down>0?1:0))} %`);
    console.log(`  relevés par partie ${avg(res.map(r=>r.raised))} · familiers épuisés par partie ${avg(res.map(r=>r.famKo))} · charge finale (victoires) ${avg(res.filter(r=>r.w).map(r=>r.charge))} · rapport ${avg(res.map(r=>r.rapport))}/4`);
    console.log(`  PV le plus bas atteint par un héros : ${Math.round(100*avg(res.map(r=>r.minR)))/1} % en moyenne · parties où un héros passe sous 25 % : ${pct(res.map(r=>r.minR<=0.25?1:0))} %`);
    const po=res.filter(r=>r.cls.includes('passeombre'));if(po.length){const sum=(k)=>(po.reduce((a,r)=>a+((r.po&&r.po[k])||0),0)/po.length).toFixed(2);console.log(`  Passe-Ombre, par partie : Échange pour sauver ${sum('echange')} · Pas d'ombre pour fuir ${sum('fuite')} · pour approcher ${sum('approche')}`);}
    const pairs = {};
    res.forEach(r => { const k = r.cls.join('+'); (pairs[k] = pairs[k] || []).push(r.w); });
    const sorted = Object.entries(pairs).map(([k, a]) => [k, pct(a)]).sort((a, b) => a[1] - b[1]);
    console.log('  paires : ' + sorted.map(([k, v]) => `${k.replace('elementaliste','élém').replace('passeombre','p-ombre')} ${v}`).join(' · '));
    const by = (get, keys, label) => console.log(`  ${label} : ` + keys.map(k => `${k} ${pct(res.filter(r => get(r).includes(k)).map(r => r.w))}`).join(' · '));
    by(r => r.cls, ['rempart','tisseur','lamesort','pisteur','elementaliste','passeombre'], 'classes');
    by(r => r.races, V.races || ['humain','marque','mah','astreen'], 'races');
    by(r => r.fams, ['salamandre','hibou','lynx','hermine','herisson','loir'], 'familiers');
  }
  require('fs').writeFileSync(path.join(__dirname, 'duo_resultats.json'), JSON.stringify(all));
  console.log('\nerreurs JS :', errs.length ? errs.slice(0, 3).join(' | ') : 'aucune');
  await b.close();
})();
