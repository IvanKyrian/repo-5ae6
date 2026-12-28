"""Ratios en el bloque de una hora dada. Uso: rates_at.py 2026-12-31T14:00:00 salida.json  (hora UTC)"""
import json,subprocess,sys,time,struct,base64,datetime as DT
from concurrent.futures import ThreadPoolExecutor
from Crypto.Hash import keccak
K=lambda s:'0x'+keccak.new(digest_bits=256,data=s.encode()).hexdigest(); sel=lambda s:K(s)[:10]; ONE=hex(10**18)[2:].rjust(64,'0')
def http(u,body=None):
    c=['curl','-s','-m','12',u]+(['-H','content-type: application/json','-d',json.dumps(body)] if body else [])
    for k in range(4):
        try:
            d=json.loads(subprocess.run(c,capture_output=True,text=True).stdout)
            if not (isinstance(d,dict) and d.get('error') and 'rate limit' in str(d['error']).lower()): return d
        except Exception: pass
        time.sleep(1+k)
    raise RuntimeError('sin respuesta '+u)
def rpc(u,m,p):
    d=http(u,{'jsonrpc':'2.0','id':1,'method':m,'params':p})
    if d.get('error'): raise RuntimeError(str(d['error'])[:120])
    return d['result']
AR='https://eth.drpc.org'; PN='https://ethereum-rpc.publicnode.com'; HL='https://rpc.hyperliquid.xyz/evm'; SO='https://api.mainnet-beta.solana.com'; TZ='https://api.tzkt.io/v1/'
def block_at(u,tg):
    hi=int(rpc(u,'eth_blockNumber',[]),16); ts=lambda n:int(rpc(u,'eth_getBlockByNumber',[hex(n),False])['timestamp'],16)
    lo=hi-250000; tl,th=ts(lo),ts(hi)
    if not tl<=tg<=th: raise RuntimeError('hora fuera de rango')
    while hi-lo>1:
        m=min(hi-1,max(lo+1,lo+int((tg-tl)/(th-tl)*(hi-lo)))) if th>tl else (lo+hi)//2
        t=ts(m)
        if t<=tg:
            lo,tl=m,t
            if tg-t<12:
                if ts(m+1)>tg: return m,t
        else: hi,th=m,t
    return lo,tl
iso=lambda t:time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(t)); BS='https://eth.blockscout.com/'
ETH=[('sUSDe','USDe','0x9D39A5DE30e57443BfF2A8307A4256c8797A3497','convertToAssets','read_contract'),('sENA','ENA','0x8bE3460A480c80728a8C4D7a5D5303c85ba7B3b9','convertToAssets','read_proxy'),('stUSDS','USDS','0x99CD4Ec3f88A45940936F469E4bB72A2A701EEB9','convertToAssets','read_proxy'),('wstETH','stETH','0x7f39C581F595B53c5cb19bD0b3f8dA6c935E2Ca0','stEthPerToken','read_contract'),('rsETH','ETH','0x349A73444b1a310BAe67ef67973022020d70020d','rsETHPrice','read_proxy')]
def eth(tg):
    n,t=block_at(AR,tg); R=[]
    def ev(a,topic):
        L=rpc(PN,'eth_getLogs',[{'address':a,'fromBlock':hex(n-9000),'toBlock':hex(n),'topics':[topic]}]); return L[-1] if L else None
    w=lambda d,i:int(d[2+64*i:66+64*i],16)
    for s,un,a,fn,tab in ETH:
        d=sel(fn+'(uint256)')+ONE if fn=='convertToAssets' else sel(fn+'()')
        v=int(rpc(AR,'eth_call',[{'to':a,'data':d},hex(n)]),16)/1e18; r=dict(token=s,unit=un,value=v,fn=fn,contract=a,block=n,time=iso(t),block_url=f'{BS}block/{n}',source_url=f'{BS}address/{a}?tab={tab}')
        if s=='wstETH':
            e=ev('0xae7ab96520DE3A18E5e111B5EaAb095312D7fE84',K('TokenRebased(uint256,uint256,uint256,uint256,uint256,uint256,uint256)'))
            if e: r.update(tx=e['transactionHash'],tx_value=w(e['data'],4)/w(e['data'],3))
        if s=='rsETH':
            e=ev(a,K('RsETHPriceUpdate(uint256,uint256)'))
            if e: r.update(tx=e['transactionHash'],tx_value=w(e['data'],0)/1e18)
        if r.get('tx'): r['tx_url']=f"{BS}tx/{r['tx']}?tab=logs"
        R.append(r)
    return R
def khype(tg):   # el RPC publico de Hyperliquid ignora el bloque pedido y responde con el actual: se anota la hora real de lectura
    a='0x9209648Ec9D448EF57116B73A2f081835643dc7A'; v=int(rpc(HL,'eth_call',[{'to':a,'data':sel('kHYPEToHYPE(uint256)')+ONE},'latest']),16); b=rpc(HL,'eth_getBlockByNumber',['latest',False])
    return [dict(token='kHYPE',unit='HYPE',value=v/1e18,fn='kHYPEToHYPE',contract=a,block=int(b['number'],16),time=iso(int(b['timestamp'],16)),source_url='https://kinetiq.xyz/stake-hype',note='leido en el momento')]
def onyc(tg):
    a='BuPMet2URHuTVKSHpj32AjsXxHgdsqeA1i82dr1b4Mi5'; r=rpc(SO,'getAccountInfo',[a,{'encoding':'base64'}]); b=base64.b64decode(r['value']['data'][0]); u=struct.unpack_from('<5Q',b,8); n=(tg-1789776000)//86400+1
    return [dict(token='ONyc',unit='USD',value=u[2]/1e9,fn='NAV',contract=a,block=r['context']['slot'],time=iso(time.time()),note='leido en el momento',formula=1.146935367*(1+0.104555/365)**n,source_url=f'https://explorer.solana.com/address/{a}')]
def stxtz(tg):
    p='KT1FRN2RmitUkyyovtjRMrU1G9zwKzgESXm8'; b=http(TZ+f'blocks?timestamp.le={iso(tg).replace(" ","T")}Z&sort.desc=level&limit=1&select=level,timestamp')[0]; lv=b['level']; u1=TZ+f'contracts/{p}/storage?level={lv}'; u2=TZ+f'bigmaps/729398/historical_keys/{lv}'
    return [dict(token='stXTZ',unit='XTZ',value=int(http(u1)['global_balance'])/int(http(u2)[0]['value']),fn='global_balance / supply',contract=p,block=lv,time=b['timestamp'].replace('T',' ').rstrip('Z'),block_url=u1,supply_url=u2,source_url='https://stacy.fi/unstake')]
if __name__=='__main__':
    tg=int(DT.datetime.fromisoformat(sys.argv[1]+'+00:00').timestamp()); out=[]
    with ThreadPoolExecutor(4) as ex:
        F={f.__name__:ex.submit(f,tg) for f in (eth,khype,onyc,stxtz)}
        for k,f in F.items():
            try: out+=f.result()
            except Exception as e: print('FALLO',k,e)
    json.dump(out,open(sys.argv[2],'w'),indent=1)
    for r in out: print(f"{r['token']:<7}{r['value']:.9f} {r['unit']:<6}bloque {r['block']} {r['time']}",'| tx',('%.9f'%r['tx_value']) if r.get('tx') else '-','| formula %.9f'%r['formula'] if r.get('formula') else '',r.get('note',''))
    print(len(out),'de 8')
