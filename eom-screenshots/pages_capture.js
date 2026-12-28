// Captura las paginas de config.json ("pages": [[nombre, url, texto que debe aparecer, texto hasta el que bajar (opcional)]]). Uso: node pages_capture.js <outdir>
const { chromium } = require('playwright'); const C = require('./config.json'); const out = process.argv[2];
(async () => {
  const b = await chromium.launch(); let bad = 0;
  await Promise.all(C.pages.map(async ([n, u, must, to], i) => {
    const c = await b.newContext({ viewport: { width: 1440, height: 1200 }, deviceScaleFactor: 2 }); const p = await c.newPage();
    try {
      const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 25000 });
      await p.waitForFunction(m => new RegExp(m).test(document.body.innerText.replace(/\s+/g, ' ')), must, { timeout: 25000 }); await p.waitForTimeout(3500);
      if (to) { const q = await p.getByText(new RegExp(to)).last().boundingBox({ timeout: 8000 }); await p.mouse.move(720, 700); await p.mouse.wheel(0, q.y - 160); await p.waitForTimeout(1500); }
      await p.screenshot({ path: `${out}/page_${String(i).padStart(2, '0')}.png` }); console.log(n, r.status(), 'ok', new Date().toISOString().slice(0, 19));
    } catch (e) { bad++; console.log(n, 'FALLO', e.message.split('\n')[0]); }
    await c.close();
  })); await b.close(); process.exit(bad ? 1 : 0);
})();
