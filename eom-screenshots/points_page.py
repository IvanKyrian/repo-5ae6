"""Pagina HTML autonoma con los puntos Mellow y Symbiotic: desglose, valoracion, cruce con el PMS y respuestas originales.
Uso: points_page.py 2026-12-31T14:00:00 carpeta salida.html [--cached]   (hora UTC del cierre; lee "points" de config.json)
La carpeta guarda live/ (respuestas de hoy) y prev/ (las del periodo anterior, mismos nombres)."""
import csv, datetime as DT, html, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import rates_at as R

HERE = os.path.dirname(os.path.abspath(__file__))
API = 'https://api.mellow.finance/v1/'          # points.mellow.finance dejo de responder (error 1016) en dic-2026
DOCS = 'https://docs.mellow.finance/'
close = DT.datetime.fromisoformat(sys.argv[1]).replace(tzinfo=DT.timezone.utc)
folder, out = sys.argv[2], sys.argv[3]
C = json.load(open(os.path.join(HERE, 'config.json')))['points']
live, prev = os.path.join(folder, 'live'), os.path.join(folder, 'prev')
os.makedirs(live, exist_ok=True)
fname = lambda path: path.replace('/', '_') + '.json'
utc = lambda t, f='%d %b %Y %H:%M UTC': DT.datetime.fromtimestamp(t, DT.timezone.utc).strftime(f)


def fetch(path):
    f = os.path.join(live, fname(path))
    r = subprocess.run(['curl', '-sS', '-m', '40', '-w', '\n%{http_code}', API + path], capture_output=True, text=True)
    body, code = r.stdout.rsplit('\n', 1)
    if code != '200':
        raise SystemExit(f'{path}: HTTP {code}')
    json.loads(body)
    open(f, 'w').write(body)


paths = [p + a for _, a in C['wallets'] for p in ('users/', 'defi/users/')]
if '--cached' not in sys.argv:
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(fetch, paths + ['vaults']))
    json.dump({'at': int(DT.datetime.now(DT.timezone.utc).timestamp())}, open(os.path.join(live, 'when.json'), 'w'))
read_at = json.load(open(os.path.join(live, 'when.json')))['at']
load = lambda d, p: json.load(open(os.path.join(d, fname(p))))
vaults = load(live, 'vaults')
SYM = {v['address'].lower(): v['symbol'] for v in vaults}

# --- posiciones
rows = []
for label, addr in C['wallets']:
    for p in ('users/', 'defi/users/'):
        key = lambda x: (x['vault_address'].lower(), (x.get('defi_protocol_address') or '').lower())
        old = {key(x): x for x in load(prev, p + addr)}
        new = load(live, p + addr)
        if set(old) - {key(x) for x in new}:
            raise SystemExit(f'{label}: faltan posiciones que estaban en el periodo anterior')
        for x in new:
            boost = float(x.get('boost') or 1)
            m, s = float(x['user_mellow_points']), float(x['user_symbiotic_points'])
            o = old.get(key(x), {'user_mellow_points': 0, 'user_symbiotic_points': 0})
            rows.append({'w': label, 'addr': addr, 'path': p + addr, 'vault': x['vault_address'], 'sym': SYM.get(x['vault_address'].lower(), '?'),
                         'venue': x.get('protocol') or 'Direct deposit', 'pool': x.get('name') if x.get('protocol') == 'Pendle' else '',
                         'holder': x.get('defi_holder_address') or addr, 'bal': int(x['user_vault_balance']), 'boost': boost, 'm': m, 'mb': m * boost, 's': s,
                         'dm': (m - float(o['user_mellow_points'])) * boost, 'ds': s - float(o['user_symbiotic_points']), 'ts': x['timestamp']})
rows.sort(key=lambda r: ([w for w, _ in C['wallets']].index(r['w']), r['venue'] != 'Direct deposit', -r['mb']))
stamp = max(r['ts'] for r in rows)

# --- saldo on-chain al cierre: depositos directos y credit accounts de Gearbox (los demas son contratos compartidos)
cf = os.path.join(live, 'chain.json')               # lo ya leido se reutiliza: un saldo de un bloque pasado no cambia
K = json.load(open(cf)) if os.path.exists(cf) else {}
if K.get('close') != int(close.timestamp()):
    b, t = R.block_at(R.PN, int(close.timestamp()))
    K = {'close': int(close.timestamp()), 'block': b, 'ts': t, 'bal': {}}
block, block_ts = K['block'], K['ts']
for r in rows:
    r['chain'] = None
    if r['venue'] in ('Direct deposit', 'Gearbox'):
        k = (r['vault'] + ':' + r['holder']).lower()
        if k not in K['bal']:
            K['bal'][k] = str(int(R.rpc(R.AR, 'eth_call', [{'to': r['vault'], 'data': '0x70a08231' + r['holder'][2:].lower().rjust(64, '0')}, hex(block)]), 16))
            json.dump(K, open(cf, 'w'))
        r['chain'] = int(K['bal'][k])
        if r['chain'] != r['bal']:
            print('AVISO: saldo on-chain distinto del de la API', r['w'], r['sym'], r['chain'], r['bal'])

# --- totales, valoracion y PMS
pms = list(csv.DictReader(open(C['pms_csv'])))
T = {}
for k, f, d in (('mellow', 'mb', 'dm'), ('symbiotic', 's', 'ds')):
    c = C[k]
    pts = sum(r[f] for r in rows)
    share = pts / c['total']
    line = [x for x in pms if x['Token Symbol'] == c['pms_symbol']]
    if len(line) != 1:
        raise SystemExit(f'PMS: {len(line)} lineas de {c["pms_symbol"]}')
    T[k] = {**c, 'pts': pts, 'delta': sum(r[d] for r in rows), 'share': share, 'est': share * c['supply'] * c['to_points'] * c['fdv'], 'pms': line[0],
            'by': {w: sum(r[f] for r in rows if r['w'] == w) for w, _ in C['wallets']}}
    T[k]['ok'] = float(line[0]['USD Value']) == c['sheet_mark']
vp = {(v['name'], v['chain_id'], v['address']): sum(float(q['value'] or 0) for q in v.get('points') or [] if q['id'] == 'mellow') for v in vaults}
odd = {n: x for n, x in vp.items() if x > 10e9}         # valor imposible frente al total del programa
now_total = sum(x for n, x in vp.items() if n not in odd)

# --- HTML
e = html.escape
n0 = lambda x: f'{x:,.0f}'
n2 = lambda x: f'{x:,.2f}'
usd = lambda x: f'${x:,.0f}'
a = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
mono = lambda u, h: f'<a class="mono" href="{e(u)}" target="_blank" rel="noopener">{e(h[:6])}…{e(h[-4:])}</a>'
scan = 'https://etherscan.io/'
sign = lambda x: '0' if abs(x) < 0.005 else f'{x:+,.2f}'
M, S = T['mellow'], T['symbiotic']
NM = {'mellow': 'Mellow', 'symbiotic': 'Symbiotic'}


def tokens(v):
    return '0' if v == 0 else f'{v / 1e18:.4f}' if v > 1e14 else f'{v} wei'


summary = ''.join(f'''<tr><th scope="row">{NM[k]}</th><td>{n0(t['pts'])}</td><td>{sign(t['delta'])}</td><td>{t['share']:.3%}</td><td>{usd(t['est'])}</td>
<td class="strong">{usd(t['sheet_mark'])}</td><td class="strong">{usd(float(t['pms']['USD Value']))}</td><td class="{'ok' if t['ok'] else 'bad'}">{'Match' if t['ok'] else 'Does not match'}</td></tr>''' for k, t in T.items())
wallets = ''.join(f'''<tr><th scope="row">{e(w)} {mono(scan + 'address/' + ad, ad)}</th><td>{n2(M['by'][w])}</td><td>{M['by'][w] / M['pts']:.2%}</td><td>{n2(S['by'][w])}</td><td>{S['by'][w] / S['pts']:.2%}</td>
<td class="left">{a(API + 'users/' + ad, 'Vaults')} · {a(API + 'defi/users/' + ad, 'DeFi')}</td></tr>''' for w, ad in C['wallets'])
detail, last = '', None
for r in rows:
    if r['w'] != last:
        detail += f'<tr class="group"><th scope="rowgroup" colspan="9">{e(r["w"])}</th></tr>'
        last = r['w']
    where = e(r['venue']) + (f'<small>{e(r["pool"])}</small>' if r['pool'] else '')
    held = tokens(r['chain'] if r['chain'] is not None else r['bal']) + ('' if r['chain'] is not None else '<sup>a</sup>')
    detail += f'''<tr><th scope="row">{a(scan + 'address/' + r['vault'], r['sym'])}</th><td class="left">{where}</td><td>{held}</td><td>{n2(r['m'])}</td><td>×{r['boost']:g}</td>
<td class="strong">{n2(r['mb'])}</td><td class="strong">{n2(r['s'])}</td><td>{sign(r['dm'])}</td><td>{sign(r['ds'])}</td></tr>'''
val = ''.join(f'<tr><th scope="row">{n}</th><td>{f(M)}</td><td>{f(S)}</td></tr>' for n, f in (
    ('Points held', lambda t: n0(t['pts'])),
    ('Total points issued', lambda t: n0(t['total'])),
    ('Share of total', lambda t: f"{t['share']:.4%}"),
    ('Assumed supply for the airdrop', lambda t: f"{t['supply']:.0%}"),
    ('Assumed fully diluted value', lambda t: usd(t['fdv'])),
    ('Indicative value', lambda t: usd(t['est'])),
    ('Mark in the valuation sheet', lambda t: usd(t['sheet_mark'])),
    ('Mark as % of indicative value', lambda t: f"{t['sheet_mark'] / t['est']:.1%}")))
recon = ''.join(f'''<tr><th scope="row">{e(t['pms']['Token Symbol'])}</th><td class="left">{e(t['pms']['Wallet Label'])}</td><td>{n0(float(t['pms']['Amount']))}</td><td>{usd(float(t['pms']['USD Price']))}</td>
<td>{usd(float(t['pms']['USD Value']))}</td><td>{usd(t['sheet_mark'])}</td><td>{usd(float(t['pms']['USD Value']) - t['sheet_mark'])}</td><td class="left">{e(t['pms']['Price Timestamp'][:10])}</td></tr>''' for t in T.values())
raw = ''.join(f'<details><summary>{e(w)}: {"DeFi" if "defi" in p else "vault"} points <span class="mono">{e(API + p + ad)}</span></summary><pre>{e(json.dumps(load(live, p + ad), indent=2))}</pre></details>'
              for w, ad in C['wallets'] for p in ('users/', 'defi/users/'))
dust = [r for r in rows if r['bal'] > 1e14]
odd_txt = ', '.join(f'{e(n[0])}, {x / 1e9:.1f}bn' for n, x in odd.items())
notes = [
    f'<b>What PMS holds.</b> The PMS amount is the mark in US dollars at a price of $1, not the number of points. The PMS lines sit under {e(" and ".join(sorted({t["pms"]["Wallet Label"] for t in T.values()})))} and cover all {len(C["wallets"])} wallets.',
    f'<b>Boost.</b> DeFi positions carry a ×2 multiplier on Mellow points only ({a(DOCS + "points/defi-points-integration-instructions", "Mellow docs")}: “Mellow points multiplier”). The API gives the multiplier in a separate field, and it is applied here, as in the valuation sheet. {e(C.get("boost_check", ""))}',
    f'<b>Timing.</b> The API was read on {utc(read_at)}; its own data is dated {utc(stamp)}. Vault balances were read on Ethereum at the close (block {a(scan + "block/" + str(block), n0(block))}, {utc(block_ts, "%d %b %Y %H:%M:%S UTC")}).'
    + (f' The only balance still earning is {tokens(dust[0]["bal"])} {e(dust[0]["sym"])} on {e(dust[0]["venue"])}, worth less than one point a day.' if len(dust) == 1 else ''),
    f'<b>Total points issued.</b> The totals are the figures the teams gave: {e(M["total_source"])}; {e(S["total_source"])}. The points held no longer grow, so the share falls as others keep earning. '
    + f'Adding up the Mellow points that the API shows per vault today gives {now_total / 1e9:.2f}bn' + (f' (leaving out an implausible figure: {odd_txt})' if odd else '')
    + f'. On that unconfirmed total the share would be {M["pts"] / now_total:.2%} and the indicative value {usd(M["pts"] / now_total * M["supply"] * M["to_points"] * M["fdv"])}.',
    '<b>Assumptions.</b> No confirmed token, airdrop size or conversion rate was found for either programme. Supply and fully diluted value are internal assumptions from the valuation sheet.',
]
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(C['title'])} - {close:%d %b %Y}</title>
<style>
:root{{--ink:#17212b;--soft:#5b6874;--line:#d9dfe5;--band:#f3f6f8;--link:#0b5cad;--ok:#17693f;--bad:#b3261e}}
*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}}
main{{max-width:1120px;margin:0 auto;padding:40px 28px 64px}}h1{{font-size:28px;line-height:1.2;margin:0 0 6px}}h2{{font-size:18px;margin:40px 0 10px}}p{{margin:0 0 10px;max-width:80ch}}.sub{{color:var(--soft)}}
a{{color:var(--link)}}.mono{{font:12.5px/1.4 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;overflow-wrap:anywhere}}.wrap{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}th,td{{padding:8px 10px;border-bottom:1px solid var(--line);text-align:right;vertical-align:top}}
thead th{{font-size:12.5px;line-height:1.35;color:var(--soft);font-weight:600;border-bottom:1.5px solid var(--ink);vertical-align:bottom}}th:first-child,.left{{text-align:left!important}}tbody th{{font-weight:600}}
sup{{line-height:0}}td small{{display:block;color:var(--soft);font-size:12px}}.strong{{font-weight:650}}.ok{{color:var(--ok);font-weight:650}}.bad{{color:var(--bad);font-weight:650}}.group th{{background:var(--band);font-size:13px}}tfoot th,tfoot td{{border-top:1.5px solid var(--ink);border-bottom:0;font-weight:700}}
.narrow{{max-width:640px}}ul{{margin:0;padding-left:20px;max-width:88ch}}li{{margin:0 0 8px}}details{{border-bottom:1px solid var(--line);padding:9px 0}}summary{{cursor:pointer}}pre{{background:var(--band);padding:14px;overflow-x:auto;font:12px/1.5 ui-monospace,Menlo,Consolas,monospace}}.foot{{font-size:13px;color:var(--soft);margin-top:8px}}
@media print{{main{{padding:0;max-width:none}}body{{font-size:11px}}h2{{break-after:avoid}}tr{{break-inside:avoid}}}}
</style></head><body><main>
<h1>{e(C['title'])}, {close.day} {close:%B %Y}</h1>
<p class="sub">{e(C['subject'])}. Points read from the Mellow API on {utc(read_at)}, balances checked on Ethereum at the {close:%H:%M} UTC close.</p>
<h2>Summary</h2><div class="wrap"><table><thead><tr><th>Programme</th><th>Points held</th><th>Change since {e(C['prev_label'])}</th><th>Share of total</th><th>Indicative value</th><th>Mark in valuation sheet</th><th>PMS value</th><th>PMS vs sheet</th></tr></thead><tbody>{summary}</tbody></table></div>
<h2>Points by wallet</h2><div class="wrap"><table><thead><tr><th>Wallet</th><th>Mellow points</th><th>% of Mellow</th><th>Symbiotic points</th><th>% of Symbiotic</th><th class="left">Check at source</th></tr></thead><tbody>{wallets}</tbody>
<tfoot><tr><th>Total</th><td>{n2(M['pts'])}</td><td>100%</td><td>{n2(S['pts'])}</td><td>100%</td><td></td></tr></tfoot></table></div>
<h2>Points by position</h2><div class="wrap"><table><thead><tr><th>Vault</th><th class="left">Where it was held</th><th>Tokens held at close</th><th>Mellow points in API</th><th>Boost</th><th>Mellow points</th><th>Symbiotic points</th><th>Mellow change</th><th>Symbiotic change</th></tr></thead><tbody>{detail}</tbody>
<tfoot><tr><th colspan="3">Total</th><td>{n2(sum(r['m'] for r in rows))}</td><td></td><td>{n2(M['pts'])}</td><td>{n2(S['pts'])}</td><td>{sign(M['delta'])}</td><td>{sign(S['delta'])}</td></tr></tfoot></table></div>
<p class="foot">Changes are against {e(C['prev_label'])}. <sup>a</sup> Balance as reported by the API, because the pool contract holds tokens for many users. The other balances were read on Ethereum.</p>
<h2>Valuation</h2><p>Indicative value = share of total points × supply assumed for the airdrop × assumed fully diluted value.</p><div class="wrap narrow"><table><thead><tr><th></th><th>Mellow</th><th>Symbiotic</th></tr></thead><tbody>{val}</tbody></table></div>
<h2>PMS reconciliation</h2><div class="wrap"><table><thead><tr><th>PMS line</th><th class="left">Wallet in PMS</th><th>PMS amount</th><th>PMS price</th><th>PMS value</th><th>Mark in valuation sheet</th><th>Difference</th><th class="left">PMS price dated</th></tr></thead><tbody>{recon}</tbody></table></div>
<h2>Where to check it</h2><ul>
<li><b>Points:</b> {a(API + 'users/' + C['wallets'][0][1], 'api.mellow.finance/v1/users/<wallet>')} for vault deposits and {a(API + 'defi/users/' + C['wallets'][-1][1], 'api.mellow.finance/v1/defi/users/<wallet>')} for DeFi. The September links used points.mellow.finance, which returned error 1016 on {utc(read_at, '%d %b %Y')}.</li>
<li><b>How points are earned:</b> {a(DOCS + 'points/overview', 'Mellow points overview')} (0.00025 Mellow points per US dollar per hour) and {a(DOCS + 'points/points-in-symbiotic-pre-deposit-contracts', 'Symbiotic points in Mellow vaults')}.</li>
<li><b>Valuation, assumptions and the teams’ messages with the totals:</b> {a(C['sheet'][1], C['sheet'][0])}.</li><li><b>Previous snapshot:</b> {a(C['prev_folder'][1], C['prev_folder'][0])}.</li></ul>
<h2>Notes</h2><ul>{''.join(f'<li>{x}</li>' for x in notes)}</ul>
<h2>Original API responses</h2><p>Exactly as returned on {utc(read_at)}, only indented.</p>{raw}
</main></body></html>'''
open(out, 'w').write(page)
for k, t in T.items():
    print(k, n2(t['pts']), 'delta', sign(t['delta']), f"{t['share']:.4%}", usd(t['est']), 'PMS', t['pms']['USD Value'], 'OK' if t['ok'] else 'NO CUADRA')
print('bloque', block, utc(block_ts), '| dato API', utc(stamp), '| total por vaults', n0(now_total), '| anomalos', odd_txt)
