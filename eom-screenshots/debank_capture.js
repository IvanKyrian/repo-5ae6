// Captura cada wallet EVM en DeBank con todo desplegado. Uso: node debank_capture.js <outdir>
const { chromium } = require('playwright'); const fs=require('fs');
const out=process.argv[2]; const W=require('./config.json').wallets.map((w,i)=>[i,...w]).filter(w=>!process.argv[3]||process.argv[3].split(',').includes(String(w[0])));
(async()=>{ const t0=Date.now(); const b=await chromium.launch(); const res=[]; const q=[...W];
const w=async()=>{ let t; while(t=q.shift()){ const [i,label,a]=t; const s=Date.now(); const c=await b.newContext({viewport:{width:1440,height:1000},deviceScaleFactor:2}); const p=await c.newPage(); const r={i,label,a};
 try{ const g=await p.goto('https://debank.com/profile/'+a.toLowerCase(),{waitUntil:'domcontentloaded',timeout:20000}); r.http=g.status();
  await p.waitForFunction(()=>/Data updated/.test(document.body.innerText)&&(/USD Value/.test(document.body.innerText)||/No assets yet/.test(document.body.innerText)),null,{timeout:25000}).catch(()=>r.slow=true);
  await p.getByText('Reject',{exact:true}).click({timeout:3000}).catch(()=>{}); await p.waitForTimeout(2500);
  // DeBank refresca solo al abrir si los datos son viejos: se espera a que acabe. No se pulsa su boton: lanza cientos de peticiones por wallet y se atascan.
  await p.waitForFunction(()=>/Data updated/.test(document.body.innerText)&&!/Updating data/.test(document.body.innerText),null,{timeout:25000}).catch(()=>{r.stale=true}); await p.waitForTimeout(800);
  const cnt=()=>p.evaluate(()=>[document.querySelectorAll('[class*="Project_project_"]').length,document.querySelectorAll('[class*="TokenWallet_container"] [class*="db-table-row"],[class*="TokenWallet_container"] [class*="row"]').length].join('/')); const c0=await cnt();
 for(const q of ['[class*="Portfolio_toggleCentiBtn"]','[class*="TokenWallet_showAll"] span']){ const l=p.locator(q).first(); if(await l.count()) await l.evaluate(e=>e.click(),null,{timeout:2500}).catch(()=>{}); await p.waitForTimeout(900);} r.showall=c0+' -> '+await cnt(); await p.waitForTimeout(800);
  r.info=await p.evaluate(()=>{const T=document.body.innerText; const y=e=>{const b=e.getBoundingClientRect();return{x:b.x,y:b.y+scrollY,w:b.width,h:b.height,c:String(e.className).slice(0,60),t:e.innerText.replace(/\s+/g,' ')}};
   return {total:(T.match(/\n\$[\d,]+/)||[''])[0].trim(),upd:(T.match(/Data updated\s*([^\n]*)/)||[])[1],sec:[...document.querySelectorAll('[class*="TokenWallet_container"],[class*="Project_project_"],[class*="Project_project"]')].map(y),H:document.documentElement.scrollHeight}});
  r.failed=await p.evaluate(()=>/Failed to load some protocols/.test(document.body.innerText)); r.time=new Date().toISOString().slice(0,19).replace('T',' ');
  await p.screenshot({path:`${out}/w${String(i).padStart(2,'0')}.png`,fullPage:true,timeout:15000}); }catch(e){r.err=e.message.split('\n')[0]}
 r.ms=Date.now()-s; res.push(r); await c.close(); } };
await Promise.all([w(),w(),w(),w(),w()]); await b.close(); res.sort((a,b)=>a.i-b.i); fs.writeFileSync(out+'/res.json',JSON.stringify(res,null,1));
for(const r of res) console.log(r.i,r.label||'-',r.http,r.err||'',r.slow?'SLOW':'',r.stale?'SIN TERMINAR DE ACTUALIZAR':'',r.failed?'PROTOCOLOS SIN CARGAR':'',r.info&&r.info.total,'| upd',r.info&&r.info.upd,'| sec',r.info&&r.info.sec.length,'H',r.info&&r.info.H,'showall',r.showall,(r.info?r.info.sec.filter(x=>/^Merkl/.test(x.t)).map(x=>x.t.slice(0,14)+x.t.slice(41,75)).join(' ; '):'')); console.log('total s',(Date.now()-t0)/1000);  })();
