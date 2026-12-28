// Captura las paginas de config.json ("pages": [[nombre, url, texto que debe aparecer, texto hasta el que bajar (opcional)]]). Uso: node pages_capture.js <outdir> [0,2]
const { chromium } = require('playwright'); const C = require('./config.json'); const out = process.argv[2], only = process.argv[3] && process.argv[3].split(',');
(async () => {
  const b = await chromium.launch(); let bad = 0;
  await Promise.all(C.pages.map(async ([n, u, must, to], i) => {
    if (only && !only.includes(String(i))) return;
    for (let k = 0; k < 3; k++) {
    const c = await b.newContext({ viewport: { width: 1440, height: 1200 }, deviceScaleFactor: 2 }); const p = await c.newPage();
    try {
      const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 25000 });
      await p.waitForFunction(m => new RegExp(m).test(document.body.innerText.replace(/\s+/g, ' ')), must, { timeout: 25000 }); await p.waitForTimeout(3500);
      if (to) { const q = await p.getByText(new RegExp(to)).last().boundingBox({ timeout: 8000 }); await p.mouse.move(720, 700); await p.mouse.wheel(0, q.y - 160); await p.waitForTimeout(1500); }
      await p.screenshot({ path: `${out}/page_${String(i).padStart(2, '0')}.png` }); console.log(n, r.status(), 'ok', new Date().toISOString().slice(0, 19)); await c.close(); return;
    } catch (e) { console.log(n, k < 2 ? 'reintento' : 'FALLO', e.message.split('\n')[0]); if (k == 2) bad++; }
    await c.close();
    }
  })); await b.close(); process.exit(bad ? 1 : 0);
})();
