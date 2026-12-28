// Capturas de SNX, stXTZ y GRAM. Uso: node positions_capture.js <outdir> [snx,stxtz,gram_member,gram_wallet]
const { chromium } = require('playwright'); const C = require('./config.json'); const out = process.argv[2];
const clean = s => s.replace(/\s+/g, ' ');

// SNX (SIP-423). Solo lectura: entrega la direccion publica a la web y rechaza cualquier firma o transaccion.
async function snx(c) {
  await c.addInitScript(a => {
    const pr = { isMetaMask: true, selectedAddress: a, chainId: '0x1', networkVersion: '1', on() { return pr; }, once() { return pr; }, removeListener() { return pr; }, removeAllListeners() { return pr; }, emit() {}, isConnected: () => true,
      request: async ({ method }) => {
        if (/^eth_(requestAccounts|accounts)$/.test(method)) return [a];
        if (method == 'eth_chainId') return '0x1'; if (method == 'net_version') return '1'; if (method == 'eth_getBalance') return '0x0';
        const e = new Error('view-only: ' + method + ' not supported'); e.code = 4200; throw e;
      } };
    Object.defineProperty(window, 'ethereum', { value: pr, writable: false });
  }, C.main_wallet.toLowerCase());
  const p = await c.newPage(); await p.goto('https://susd.synthetix.io/', { waitUntil: 'domcontentloaded', timeout: 25000 });
  await p.getByRole('button', { name: 'Connect Wallet' }).first().click({ timeout: 12000 });
  await p.waitForFunction(() => { const o = document.querySelector('onboard-v2'); const b = o && o.shadowRoot && [...o.shadowRoot.querySelectorAll('button')].find(e => /MetaMask\s*$/.test(e.textContent)); if (b) b.click(); return !!b; }, null, { timeout: 10000, polling: 700 });
  await p.waitForFunction(() => /Total SNX entitlement\s*[\d,.]+/i.test(document.body.innerText.replace(/\s+/g, ' ')), null, { timeout: 15000 }); await p.waitForTimeout(1200);
  const v = clean(await p.innerText('body')).match(/Total SNX entitlement\s*([\d,.]+)/i)[1]; await p.screenshot({ path: `${out}/snx.png` }); return v + ' SNX';
}

async function stxtz(c) {
  const p = await c.newPage(); await p.goto('https://explorer.etherlink.com/address/' + C.main_wallet, { waitUntil: 'domcontentloaded', timeout: 25000 });
  const b = p.locator('button:visible', { hasText: /^\s*\d+\s*\(\$[\d.,]+\)\s*$/ }).first(); await b.waitFor({ timeout: 20000 }); await b.click();
  await p.getByText(/[\d,]+\.\d+\s*stXTZ/).first().waitFor({ timeout: 8000 }); await p.waitForTimeout(700);
  const v = clean(await p.innerText('body')).match(/([\d,]+\.\d+)\s*stXTZ/)[1]; await p.screenshot({ path: `${out}/stxtz.png` }); return v + ' stXTZ';
}

// Saldo stakeado leido en el contrato del pool (get_member)
async function gram_member(c) {
  const p = await c.newPage(); await p.goto('https://tonviewer.com/' + C.ton_pool_raw + '?section=method', { waitUntil: 'domcontentloaded', timeout: 20000 });
  const g = p.getByText('Getters', { exact: true }).first(); await g.waitFor({ timeout: 15000 }); await g.click(); await p.getByText('get_member()').first().waitFor({ timeout: 6000 });
  await p.getByRole('button', { name: 'Add argument' }).nth(4).click(); await p.waitForTimeout(700);
  await p.getByText('Number', { exact: true }).last().click(); await p.waitForTimeout(500); await p.getByText(/^(Address|Slice)$/).last().click({ timeout: 4000 }); await p.waitForTimeout(400);
  await p.locator('input:visible').nth(1).fill(C.ton_wallet); await p.waitForTimeout(400); await p.getByRole('button', { name: 'Run' }).nth(4).click();
  await p.getByText(/member_balance/).first().waitFor({ timeout: 12000 }); await p.waitForTimeout(500);
  const v = clean(await p.innerText('body')).match(/"member_balance":\s*(\d+)/)[1];
  const q = await p.getByText('get_member()').first().boundingBox(); await p.mouse.wheel(0, Math.max(0, q.y - 420)); await p.waitForTimeout(700);
  await p.screenshot({ path: `${out}/gram_member.png`, clip: { x: 130, y: 0, width: 1180, height: 1000 } }); return Number(v) / 1e9 + ' GRAM';
}

async function gram_wallet(c) {
  const p = await c.newPage(); await p.goto('https://tonscan.org/address/' + C.ton_wallet, { waitUntil: 'domcontentloaded', timeout: 20000 });
  await p.getByText(/Sent GRAM|Received GRAM/).first().waitFor({ timeout: 15000 }); await p.waitForTimeout(2000);
  const v = clean(await p.innerText('body')).match(/Balance ([\d ,.]+)/)[1]; await p.screenshot({ path: `${out}/gram_wallet.png` }); return v.trim() + ' GRAM (liquido)';
}

(async () => {
  const H = { snx: [snx, 1100], stxtz: [stxtz, 1000], gram_member: [gram_member, 1250], gram_wallet: [gram_wallet, 1100] };
  const want = process.argv[3] ? process.argv[3].split(',') : Object.keys(H); const b = await chromium.launch(); let bad = 0;
  await Promise.all(want.map(async n => {
    let r; for (let k = 0; k < 2 && !r; k++) { const c = await b.newContext({ viewport: { width: 1440, height: H[n][1] }, deviceScaleFactor: 2 }); try { r = await H[n][0](c); } catch (e) { var m = e.message.split('\n')[0]; } await c.close(); }
    if (!r) bad++; console.log(n, r || 'FALLO ' + m, new Date().toISOString().slice(0, 19));
  })); await b.close(); process.exit(bad ? 1 : 0);
})();
