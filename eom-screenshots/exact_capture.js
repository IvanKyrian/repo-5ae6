// Hyperliquid y Lighter a una hora exacta. Uso: node exact_capture.js 2026-12-31T14:00:00 <outdir>  (UTC)
// Lee las APIs en el segundo 0 y, a la vez, recarga y captura las webs.
const { chromium } = require('playwright'); const { execFile } = require('child_process'); const fs = require('fs'); const C = require('./config.json');
const T = Date.parse(process.argv[2] + 'Z'), out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
const iso = t => new Date(t).toISOString().slice(0, 23).replace('T', ' '); const sleep = ms => new Promise(r => setTimeout(r, ms));
const curl = (u, body) => new Promise((ok, ko) => { const s = Date.now(); execFile('curl', ['-s', '-m', '10', u, ...(body ? ['-H', 'content-type: application/json', '-d', JSON.stringify(body)] : [])], { maxBuffer: 5e7 }, (e, o) => { try { ok({ sent: s, received: Date.now(), data: JSON.parse(o) }); } catch (x) { ko(new Error('respuesta no valida: ' + String(o).slice(0, 80))); } }); });
const HL = 'https://api.hyperliquid.xyz/info', LI = 'https://mainnet.zklighter.elliot.ai/api/v1/account?by=index&value=' + C.lighter_account;
const SCALE = 2;
// DeBank: refrescar la posicion si tiene mas de 30 s, como en debank_capture.js
const F={snapshot_elapse:30,auto_refresh_strategy:'snapshot',manual_refresh_strategy:'snapshot',can_manual_refresh:true,can_load_24h_history:true}; const CFG={level:0,unavailable_chains:[],portfolio:{self:F,other:F},nft:{can_load:true},history:{can_load:true}};
const gap=(pg,buf)=>pg.evaluate(async([d,k])=>{ const m=new Image(); m.src='data:image/png;base64,'+d; await m.decode(); const w=240,h=Math.round(m.height/4),c=new OffscreenCanvas(w,h).getContext('2d'); c.drawImage(m,0,0,w,h); const a=c.getImageData(0,0,w,h).data; let y=h-1;
 for(;y>=0;y--){ let lo=255,hi=0; for(let x=0;x<w;x++){ const v=a[(y*w+x)*4+1]; if(v<lo) lo=v; if(v>hi) hi=v; } if(hi-lo>6) break; } return Math.round((h-1-y)*4/k); },[buf.toString('base64'),SCALE]);
const retry = async f => { for (let k = 0; ; k++) try { return await f(); } catch (e) { if (k == 3) throw e; await sleep(300); } };
(async () => {
  const dex = (await retry(() => curl(HL, { type: 'perpDexs' }))).data.map(d => d ? d.name : ''); const b = await chromium.launch();
  const mk = async h => (await b.newContext({ viewport: { width: 1440, height: h }, deviceScaleFactor: 2 })).newPage(); const pl = await mk(1100), pd = await mk(1000), chk = await pd.context().newPage(); await pd.bringToFront(); let hlAt = 0;
  await pd.route('https://static.debank.com/api/config.json*', q => q.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, contentType: 'application/json', body: JSON.stringify({ data: CFG }) }));
  // Hyperliquid llega en app_list, que DeBank calcula en el momento
  pd.on('response', async q => { if (!/api\.debank\.com\/portfolio\/app_list/.test(q.url()) || q.request().method() != 'GET') return; try { const m = [...(await q.text()).matchAll(/"update_at":\s*([\d.]+)/g)].map(x => +x[1]); if (m.length) hlAt = Math.max(...m); } catch (e) {} });
  const lu = 'https://app.lighter.xyz/explorer/accounts/' + C.lighter_account, du = 'https://debank.com/profile/' + C.main_wallet.toLowerCase();
  await Promise.all([pl.goto(lu, { waitUntil: 'domcontentloaded' }), pd.goto('https://debank.com/', { waitUntil: 'domcontentloaded' })]).catch(e => console.log('precarga', e.message.split('\n')[0]));
  await pd.getByText('Reject', { exact: true }).click({ timeout: 5000 }).catch(() => {});
  console.log('listo', iso(Date.now()), 'espera', ((T - Date.now()) / 1000).toFixed(1), 's'); if (Date.now() > T) console.log('AVISO: la hora ya ha pasado');
  while (T - Date.now() > 40) await sleep(Math.min(T - Date.now() - 30, 1000)); while (Date.now() < T);
  const J = { target: iso(T) }; const job = async (n, f) => { try { await f(); console.log(n, 'ok', iso(Date.now())); } catch (e) { J[n + '_error'] = e.message.split('\n')[0]; console.log(n, 'FALLO', J[n + '_error']); } };
  await Promise.all([
    job('hyperliquid_api', async () => { const u = C.main_wallet; const [spot, mids, ...pp] = await Promise.all([retry(() => curl(HL, { type: 'spotClearinghouseState', user: u })), retry(() => curl(HL, { type: 'allMids' })), ...dex.map(d => retry(() => curl(HL, { type: 'clearinghouseState', user: u, dex: d })))]); J.hyperliquid = { spot, mids: { sent: mids.sent }, perps: pp.map((p, i) => ({ dex: dex[i], ...p })).filter((p, i) => !i || (p.data.assetPositions || []).length || Number(p.data.marginSummary?.accountValue)) }; }),
    job('lighter_api', async () => { J.lighter = await retry(() => curl(LI)); }),
    job('lighter_web', async () => { await pl.reload({ waitUntil: 'domcontentloaded', timeout: 20000 }); await pl.waitForFunction(() => /SHORT|LONG/i.test(document.body.innerText) && /USDC/.test(document.body.innerText), null, { timeout: 15000 }); await sleep(300); J.lighter_web = iso(Date.now()); await pl.screenshot({ path: out + '/lighter.png' }); }),
    job('hyperliquid_debank', async () => { await pd.goto(du, { waitUntil: 'domcontentloaded', timeout: 20000 }); const s = pd.locator('[class*="Project_project_"]').filter({ hasText: /^\s*Hyperliquid/ }).first(); await s.waitFor({ timeout: 25000 }); await pd.waitForFunction(() => /Data updated/.test(document.body.innerText), null, { timeout: 8000 }).catch(() => {}); for (let k = 0; k < 20 && !(hlAt && hlAt * 1000 >= T - 30000); k++) await sleep(250); await sleep(1200); J.hl_debank_age = hlAt ? Math.round(Date.now() / 1000 - hlAt) : null; console.log('hyperliquid en debank, edad', J.hl_debank_age, 's'); J.debank_updated = ((await pd.innerText('body')).match(/Data updated\s*([^\n]*)/) || [])[1]; J.debank_web = iso(Date.now()); const H = await pd.evaluate(() => document.documentElement.scrollHeight); await pd.setViewportSize({ width: 1440, height: Math.min(H, 16000) });
      for (let k = 0; ; k++) { await pd.evaluate(() => new Promise(o => requestAnimationFrame(() => requestAnimationFrame(o)))); await sleep(300); const r = await s.evaluate(e => { const q = e.getBoundingClientRect(); return { x: q.x + scrollX, y: q.y + scrollY, width: q.width, height: q.height }; });
        const img = await pd.screenshot({ path: out + '/hyperliquid.png', clip: r }); const g = await gap(chk, img); console.log('hyperliquid hueco', g); if (g <= 250) break; if (k == 4) throw new Error('captura de Hyperliquid en blanco'); await sleep(1000); } }),
  ]);
  fs.writeFileSync(out + '/exact.json', JSON.stringify(J)); await b.close(); process.exit(J.hyperliquid && J.lighter ? 0 : 1);
})();
