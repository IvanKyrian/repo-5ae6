// Captura en el explorador cada transaccion de los prestamos entre fondos (config.json -> loans). Uso: node loans_capture.js salida/
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2],C=JSON.parse(fs.readFileSync(path.join(__dirname,'config.json'))),X='https://eth.blockscout.com';
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch(),R=[];
await Promise.all(C.loans.flatMap(l=>l.txs).map(async h=>{const c=await b.newContext({viewport:{width:1440,height:1200},deviceScaleFactor:3,timezoneId:'UTC',locale:'en-GB'}),p=await c.newPage();
 await p.goto(`${X}/tx/${h}`,{waitUntil:'domcontentloaded',timeout:45000});await p.waitForSelector('text=Tokens transferred',{timeout:40000});await p.waitForTimeout(6000);
 const y=t=>p.evaluate(t=>{const e=[...document.querySelectorAll('*')].find(x=>!x.children.length&&x.textContent.trim()==t);return e.getBoundingClientRect().y},t);
 const a=await y('Transaction hash'),z=await y('Tokens transferred');await p.mouse.move(5,5);
 await p.screenshot({path:`${out}/${h.slice(0,10)}.png`,clip:{x:270,y:a-14,width:910,height:z-a+52}});
 const s=await p.evaluate(()=>document.body.innerText);R.push({tx:h,ok:s.includes(h)&&/\nSuccess\n/.test(s),time:new Date().toISOString()})}));
fs.writeFileSync(out+'/cap.json',JSON.stringify(R,null,1));console.log(R.length,'capturas;',R.filter(r=>!r.ok).length,'con problemas');await b.close()})();
