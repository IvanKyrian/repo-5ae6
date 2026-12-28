"""Rewards sin reclamar en Merkl y rFLR (SparkDEX) para cada wallet, para comparar con DeBank. Uso: check_rewards.py"""
import json,os,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from Crypto.Hash import keccak
W=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json')))['wallets']
def g(u,b=None):
    c=['curl','-s','-m','20',u]+(['-H','content-type: application/json','-d',json.dumps(b)] if b else []); o=subprocess.run(c,capture_output=True,text=True).stdout
    try: return json.loads(o)
    except Exception: return {'error':o[:150]}
M='https://api.merkl.xyz/v4/'; ids=[c['id'] for c in g(M+'chains')]
Q=lambda a:g(f'{M}users/{a}/rewards?'+'&'.join(f'chainId={c}' for c in ids))
while True:   # la API rechaza las cadenas que no soporta: se quitan una a una
    q=Q(W[0][1]); m=re.search(r'Chain (\d+) not supported',str(q)) if not isinstance(q,list) else None
    if not m: break
    ids.remove(int(m[1]))
assert isinstance(q,list),q
sel=lambda s:keccak.new(digest_bits=256,data=s.encode()).hexdigest()[:8]
def rflr(a):
    r=g('https://flare-api.flare.network/ext/C/rpc',{'jsonrpc':'2.0','id':1,'method':'eth_call','params':[{'to':'0x26d460c3Cf931Fb2014FA436a49e3Af08619810e','data':'0x'+sel('getBalancesOf(address)')+a[2:].lower().rjust(64,'0')},'latest']}); v=r.get('result')
    if v and len(v)>=130: return f'{int(v[66:130],16)/1e18:,.2f}'
    return 'sin cuenta' if 'revert' in str(r.get('error')) else 'ERROR '+str(r.get('error'))[:80]
def one(w): return w,Q(w[1]),rflr(w[1])
with ThreadPoolExecutor(5) as ex:
    for (l,a),r,f in ex.map(one,W):
        L=[]
        for c in (r if isinstance(r,list) else []):
            for x in c.get('rewards',[]):
                t=x['token']; d=10**t['decimals']; n=(int(x['amount'])-int(x['claimed'])+int(x.get('pending') or 0))/d; u=n*(t.get('price') or 0)
                if u>=1: L.append(f"{c['chain']['name']} {t['symbol']} {n:,.4f} (${u:,.2f})")
        print(l or a[:8],'| Merkl:',' ; '.join(L) if isinstance(r,list) else 'ERROR '+str(r)[:80],'| rFLR:',f)
