"""CRV sin reclamar en los gauges de Curve, en el bloque de Ethereum que ya fijo rates_at.py. Uso: crv_at.py rates.json salida.json
config.json: "curve_gauges": [[etiqueta de la wallet, pool, direccion del gauge], ...]"""
import json,os,subprocess,sys,time
SEL='0x33134583'   # claimable_tokens(address)
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json'))); W={w[0]:w[1] for w in C['wallets']}
b=next(r for r in json.load(open(sys.argv[1])) if r['token']=='sUSDe'); N=int(b['block']); out=[]
def call(to,data):
    for k in range(6):
        u=('https://ethereum-rpc.publicnode.com','https://eth.drpc.org')[k%2]
        try:
            r=json.loads(subprocess.run(['curl','-s','-m','10',u,'-H','content-type: application/json','-d',json.dumps({'jsonrpc':'2.0','id':1,'method':'eth_call','params':[{'to':to,'data':data},hex(N)]})],capture_output=True,text=True).stdout)
            if r.get('result','0x')!='0x': return int(r['result'],16)/1e18
        except Exception: pass
        time.sleep(1)
    raise RuntimeError('sin respuesta para el gauge '+to)
for l,p,g in C.get('curve_gauges',[]): out.append(dict(label=l,wallet=W[l],pool=p,gauge=g,crv=call(g,SEL+W[l][2:].lower().rjust(64,'0')))); print(l,p,out[-1]['crv'])
json.dump(dict(block=N,time=b['time'],rows=out),open(sys.argv[2],'w'),indent=1)
