"""Deuda real de un prestamo a tipo fijo en Morpho Midnight. Uso: midnight_at.py 2026-12-31T14:00:00 salida.json
El contrato solo guarda lo que se debe a vencimiento: debt() no cambia mientras corre el interes.
La deuda a una hora sale de los prestamos (evento Take: USDC recibidos y a devolver) descontando a su tipo fijo:
a devolver / (1 + tipo * tiempo hasta vencimiento / 365 dias). Falla si los prestamos de config no suman debt()."""
import sys,os,json,datetime as DT
import rates_at as r
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json')))['midnight']; Y=365*86400
T=int(DT.datetime.fromisoformat(sys.argv[1]+'+00:00').timestamp()); iso=lambda t:DT.datetime.fromtimestamp(t,DT.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
TAKE=r.K('Take(address,bytes32,bytes32,bool,address,bytes32,address,bytes,uint256,address,uint256,uint256,uint256,uint256,uint256,int256,address,address)')
call=lambda d,b:r.rpc(r.AR,'eth_call',[{'to':C['contract'],'data':d},b]); ts=lambda b:int(r.rpc(r.AR,'eth_getBlockByNumber',[b,False])['timestamp'],16)
w=C['wallet'][2:].lower().zfill(64); m=C['market'][2:]
def loan(h):
    R=r.rpc(r.AR,'eth_getTransactionReceipt',[h]); s=ts(R['blockNumber']); out=[]
    for l in R['logs']:
        if l['address'].lower()!=C['contract'].lower() or l['topics'][0]!=TAKE or l['topics'][1]!=C['market'] or l['topics'][3][2:]!=w: continue
        g=lambda i:int(l['data'][2+64*i:66+64*i],16)/1e6; out.append({'tx':h,'block':int(R['blockNumber'],16),'ts':s,'time':iso(s),'received':g(8),'due':g(6)})
    if len(out)!=1 or R['status']!='0x1': sys.exit(f'{h}: esperaba un prestamo y hay {len(out)}')
    return out[0]
def main():
    L=[loan(h) for h in C['loans']]; b=r.block_at(r.AR,T); b=b[0] if isinstance(b,(tuple,list)) else b; B=hex(b)
    x=call(r.sel('toMarket(bytes32)')+m,B)[2:]; W=[int(x[i:i+64],16) for i in range(0,len(x),64)]; M=W[1+4]   # maturity: quinto campo de Market
    debt=int(call(r.sel('debt(bytes32,address)')+m+w,B),16)/1e6; due=sum(l['due'] for l in L)
    if abs(debt-due)>1e-5: sys.exit(f'debt() = {debt:,.6f} y los prestamos de config suman {due:,.6f}: falta un prestamo o hubo una devolucion')
    for l in L: l['apr']=(l['due']/l['received']-1)*Y/(M-l['ts']); l['debt']=l['due']/(1+l['apr']*(M-T)/Y)
    J={**C,'time':iso(T),'block':b,'block_time':iso(ts(B)),'maturity':iso(M),'maturity_ts':M,'contract_debt':debt,'received':sum(l['received'] for l in L),'debt':sum(l['debt'] for l in L),'loans':L}
    J['accrued']=J['debt']-J['received']; J['to_accrue']=debt-J['debt']; json.dump(J,open(sys.argv[2],'w'),indent=1)
    print(f"bloque {b} {J['block_time']} | vence {J['maturity']} | a vencimiento {debt:,.6f} | recibido {J['received']:,.2f} | deuda real {J['debt']:,.4f} | devengado {J['accrued']:,.4f}")
if __name__=='__main__': main()
