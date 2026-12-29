"""Peticiones de redeem de Midas en TAC que siguen sin resolver. Uso: tac_at.py salida.json
config.json: "tac_vault": contrato de redeem, "tac_token": simbolo del token. Lee los eventos en el explorador de TAC: una peticion esta pendiente si no hay ningun evento posterior con su numero."""
import json,os,subprocess,sys,time
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json'))); V=C.get('tac_vault'); W=C['main_wallet']
if not V: sys.exit(0)
E='https://explorer.tac.build'; REQ='0x55ba94d231fa70a45e82b0a1c6a60ef72e41bb2455385128ee5cf8d98c0c1c0e'   # RedeemRequest(requestId, user, tokenOut, amountMTokenIn, feeAmount)
def g(p):
    for k in range(5):
        try: return json.loads(subprocess.run(['curl','-s','-m','15',E+p],capture_output=True,text=True).stdout)
        except Exception: time.sleep(1+k)
    raise RuntimeError('sin respuesta del explorador de TAC')
iso=lambda t:time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(t))
def logs(q):
    r=g(f'/api?module=logs&action=getLogs&fromBlock=0&toBlock=latest&address={V}&{q}'); L=r.get('result')
    if not isinstance(L,list): raise RuntimeError(str(r)[:120])
    if len(L)>=1000: raise RuntimeError('demasiados eventos: revisar')
    return L
R=[]
for l in logs(f"topic0={REQ}&topic2=0x{W[2:].lower().rjust(64,'0')}&topic0_2_opr=and"):
    if l['topics'][0]!=REQ or l['topics'][2][-40:]!=W[2:].lower(): continue
    n=l['topics'][1]; later=[x for x in logs('topic1='+n) if x['topics'][0]!=REQ and x['topics'][1]==n]
    R.append(dict(id=int(n,16),time=iso(int(l['timeStamp'],16)),block=int(l['blockNumber'],16),amount=int(l['data'][2:66],16)/1e18,tx=E+'/tx/'+l['transactionHash'],resolved=iso(int(later[0]['timeStamp'],16)) if later else None))
b=g('/api/v2/main-page/blocks')[0]; bal=[t for t in g(f'/api/v2/addresses/{V}/token-balances') if (t['token'].get('symbol') or '').upper()==C['tac_token'].upper()]
tip=b['timestamp'][:19].replace('T',' '); age=time.time()-__import__('calendar').timegm(time.strptime(tip,'%Y-%m-%d %H:%M:%S'))
json.dump(dict(wallet=W,vault=V,vault_url=E+'/address/'+V,wallet_url=E+'/address/'+W,tip=b['height'],tip_time=tip,stalled=age>3600,token=C['tac_token'],requests=R,vault_balance=sum(int(t['value'])/1e18 for t in bal)),open(sys.argv[1],'w'),indent=1)
for r in R: print(r['id'],r['time'],f"{r['amount']:,.6f}",'resuelta '+r['resolved'] if r['resolved'] else 'PENDIENTE')
print('ultimo bloque',b['height'],tip,'RED PARADA' if age>3600 else '','| saldo del contrato',sum(int(t['value'])/1e18 for t in bal))
