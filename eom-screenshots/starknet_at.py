"""Posicion de Ekubo y rewards de STRK de la wallet de Starknet (API publica de Ekubo, lectura del momento). Uso: starknet_at.py salida.json"""
import json,os,subprocess,sys,time
A=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json'))).get('starknet_wallet')
if not A: sys.exit(0)
B='https://prod-api.ekubo.org/'
def g(u):
    for k in range(5):
        try: return json.loads(subprocess.run(['curl','-s','-m','12',u],capture_output=True,text=True).stdout)
        except Exception: time.sleep(1+k)
    raise RuntimeError('sin respuesta '+u[:40])
T={int(t['address'],16):t for t in g(B+'tokens?chainId=0x534e5f4d41494e&pageSize=1000')}; pos=[]
def tok(a):
    a=int(a,16)
    if a not in T: T[a]=g(B+f'tokens/0x534e5f4d41494e/{hex(a)}')
    return T[a]['symbol'],int(T[a]['decimals'])
d=g(B+'positions/'+A)
if d['pagination']['totalPages']>1: raise RuntimeError('hay mas de una pagina de posiciones: revisar')
for x in d['data']:
    L=int(x['liquidity'])
    if not L: continue
    s=int(x['pool_state']['sqrt_ratio'])/2**128; lo,hi=(1.000001**(x['bounds'][k]/2) for k in ('lower','upper')); c=min(max(s,lo),hi); (n0,d0),(n1,d1)=tok(x['pool_key']['token0']),tok(x['pool_key']['token1'])
    pos.append(dict(id=int(x['id'],16),t0=n0,a0=L*(1/c-1/hi)/10**d0,t1=n1,a1=L*(c-lo)/10**d1,price=s*s*10**d0/10**d1,in_range=lo<=s<=hi,url=x['metadata_url']))
R={}
for c in g(B+'claims/'+A)['claims']: n,dc=tok(c['key']['token']); k=(c['campaign'],n); R[k]=R.get(k,0)+int(c['claim']['amount'])/10**dc
json.dump(dict(wallet=A,time=time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime()),positions=pos,rewards=[dict(campaign=k[0],token=k[1],amount=v) for k,v in R.items()],pos_url=B+'positions/'+A,claims_url=B+'claims/'+A),open(sys.argv[1],'w'),indent=1)
for p in pos: print(p['id'],f"{p['a0']:.2f} {p['t0']} + {p['a1']:.2f} {p['t1']}",'precio',round(p['price'],6),'en rango',p['in_range'])
print(R)
