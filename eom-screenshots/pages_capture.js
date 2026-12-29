// Captura las paginas de config.json ("pages": [[nombre, url, texto que debe aparecer, texto hasta el que bajar o null, alto en px]]). Uso: node pages_capture.js <outdir> [0,2]
const { chromium } = require('playwright'); const C = require('./config.json'); const out = process.argv[2], only = process.argv[3] && process.argv[3].split(',');
(async () => {
  const b = await chromium.launch(); let bad = 0;
  const one = async ([n, u, must, to, h], i) => {
    if (only && !only.includes(String(i))) return;
    for (let k = 0; k < 3; k++) {
    const c = await b.newContext({ viewport: { width: 1440, height: h || 1200 }, deviceScaleFactor: 2 }); const p = await c.newPage();
    try {
      const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 40000 });
      await p.waitForFunction(m => new RegExp(m).test(document.body.innerText.replace(/\s+/g, ' ')), must, { timeout: 25000 }); await p.waitForTimeout(2500);
      await p.waitForFunction(() => !/Loading the|Loading\.\.\./i.test(document.body.innerText), null, { timeout: 25000 }); await p.waitForTimeout(2000);
      await p.getByText('Dismiss', { exact: true }).first().click({ timeout: 800 }).catch(() => {});
      if (to) { const q = await p.getByText(new RegExp(to)).last().boundingBox({ timeout: 8000 }); await p.mouse.move(720, 700); await p.mouse.wheel(0, q.y - 160); await p.waitForTimeout(1500); }
      await p.screenshot({ path: `${out}/page_${String(i).padStart(2, '0')}.png` }); console.log(n, r.status(), 'ok', new Date().toISOString().slice(0, 19)); await c.close(); return;
    } catch (e) { console.log(n, k < 2 ? 'reintento' : 'FALLO', e.message.split('\n')[0]); if (k == 2) bad++; }
    await c.close();
    }
  };
  const q = C.pages.map((x, i) => [x, i]); const w = async () => { let t; while ((t = q.shift())) await one(...t); };   // de 4 en 4 para no saturar la maquina
  await Promise.all([w(), w(), w(), w()]); await b.close(); process.exit(bad ? 1 : 0);
})();
