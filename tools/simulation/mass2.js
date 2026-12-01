const { chromium } = require('playwright');const fs=require('fs');
(async () => {
 const b = await chromium.launch(); const p = await b.newPage();
 const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file:///home/user/PoundaGame/jeu/index.html'); await p.waitForTimeout(300);
 const N=+process.argv[2]||60;
 const res = await p.evaluate(([N,ROUTE])=>{
  const C=['rempart','tisseur','lamesort','pisteur','elementaliste','passeombre'],RA=['humain','marque','mah','oiseau','loutre','astreen'],FA=['salamandre','hibou','lynx','hermine','herisson','loir'];
  const combos=[];const rec=(st,k,acc)=>{if(acc.length===k){combos.push(acc.slice());return;}for(let i=st;i<C.length;i++){acc.push(C[i]);rec(i+1,k,acc);acc.pop();}};
  for(const k of [2,3,4,5])rec(0,k,[]);
  const out=[];const pick=(a)=>a[Math.floor(Math.random()*a.length)];
  for(const cb of combos)for(let i=0;i<N;i++){const RAS=RA.map((r)=>[Math.random(),r]).sort((a,b)=>a[0]-b[0]).map((x)=>x[1]);const cfg=cb.map((c,j)=>({name:'H'+j,cls:c,race:RAS[j],fam:pick(FA)}));
   const r=window.PG_HEADLESS(cfg,ROUTE);out.push({cls:cb,races:cfg.map(c=>c.race),fams:cfg.map(c=>c.fam),...r});}
  return out;},[N,process.argv[3]]);
 fs.writeFileSync('mass_'+process.argv[3]+'.json',JSON.stringify(res));
 console.log('parties',res.length,'erreurs',JSON.stringify(errs.slice(0,3)));
 await b.close();
})();
