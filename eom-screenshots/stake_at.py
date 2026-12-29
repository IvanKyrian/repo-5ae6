"""Staking de GRAM y NEAR en el bloque de una hora dada. Uso: stake_at.py 2026-12-31T14:00:00 2026-11-30T14:00:00 salida.json (UTC; la segunda es el cierre anterior)"""
import json,os,subprocess,sys,time,struct,base64,datetime as DT
from concurrent.futures import ThreadPoolExecutor
def g(u,b=None):
    for k in range(5):
        c=['curl','-s','-m','15',u]+(['-H','content-type: application/json','-d',json.dumps(b)] if b else [])
        try:
            d=json.loads(subprocess.run(c,capture_output=True,text=True).stdout)
            if d.get('code')!=429: return d
        except Exception: pass
        time.sleep(1.2)
    raise RuntimeError('sin respuesta '+u[:60])
T=lambda s:int(DT.datetime.fromisoformat(s+'+00:00').timestamp()); iso=lambda t:time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(t))
now,prev=T(sys.argv[1]),T(sys.argv[2])
# ---- GRAM (TON), pool de P2P.org
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json'))); W,P,UW=C['ton_wallet_raw'],C['ton_pool_raw'],C['ton_wallet']
def slice_boc():
    bits='100'+'0'*8+''.join(format(b,'08b') for b in bytes.fromhex(W[2:])); n=len(bits); bits+='1'; bits+='0'*(-len(bits)%8); d=bytes(int(bits[i:i+8],2) for i in range(0,len(bits),8)); cell=bytes([0,n//8+(n+7)//8])+d; b=bytes.fromhex('b5ee9c72')+bytes([0x41,1,1,1,0,len(cell),0])+cell; c=0xffffffff
    for x in b:
        c^=x
        for _ in range(8): c=(c>>1)^(0x82F63B78 if c&1 else 0)
    return base64.b64encode(b+struct.pack('<I',c^0xffffffff)).decode()
def ton():
    TC='https://toncenter.com/api/v2/'; B=slice_boc(); R={}
    for k,t in (('now',now),('prev',prev)):
        s=g(TC+f'lookupBlock?workchain=-1&shard=-9223372036854775808&unixtime={t}')['result']['seqno']; time.sleep(1.1)
        r=g(TC+'runGetMethod',{'address':P,'method':'get_member','stack':[['tvm.Slice',B]],'seqno':s})['result']; time.sleep(1.1)
        if r.get('exit_code')!=0: raise RuntimeError(str(r)[:150])
        R[k]=dict(block=s,bal=[int(x[1],16)/1e9 for x in r['stack']])
    ev=g(f'https://tonapi.io/v2/accounts/{W}/events?limit=100')['events']; dep=[]
    for e in sorted(ev,key=lambda e:e['timestamp']):
        for a in e['actions']:
            x=a.get('TonTransfer')
            if not x or e['timestamp']>now: continue
            c=x.get('comment') or ''
            if x['sender']['address']==P and c.startswith('Stake ') and c.endswith('accepted'): dep.append(dict(time=iso(e['timestamp']),amount=float(c.split()[1]),url='https://tonviewer.com/transaction/'+e['event_id']))
            if x['sender']['address']==P and c=='Withdraw completed': dep=[]   # retirada total: el pool vuelve a 0
    b=R['now']['bal']
    return dict(token='GRAM',wallet=UW,wallet_url=f'https://tonscan.org/address/{UW}',pool='P2P.org nominator pool',pool_url=f'https://tonviewer.com/{P}',proof_url=f'https://tonapi.io/v2/blockchain/accounts/{P}/methods/get_member?args={W}',block=R['now']['block'],time=iso(now),total=sum(b),pending=sum(b[1:]),prev=sum(R['prev']['bal']),prev_time=iso(prev),deposits=dep)
# ---- NEAR, validador de P2P.org
N,V=C['near_wallet'],C['near_validator']; A='https://archival-rpc.mainnet.fastnear.com'
def hd(x):
    d=g(A,{'jsonrpc':'2.0','id':1,'method':'block','params':x}); return (d['result']['header']['height'],d['result']['header']['timestamp']/1e9) if 'result' in d else None
def below(h):
    x=hd({'block_id':h})
    while x is None: h-=1; x=hd({'block_id':h})
    return x
def nblock(t):
    hi=hd({'finality':'final'}); lo=below(hi[0]-int((hi[1]-t)/.55)-3000)
    while lo[1]>t: hi=lo; lo=below(lo[0]-200000)
    while hi[0]-lo[0]>1:
        m=min(hi[0]-1,max(lo[0]+1,lo[0]+int((t-lo[1])/(hi[1]-lo[1])*(hi[0]-lo[0])))); x=below(m)
        if x[0]<=lo[0]:
            y=hd({'block_id':m+1}) if m+1<hi[0] else None
            if y is None: return lo
            x=y
        if x[1]<=t: lo=x
        else: hi=x
        if t-lo[1]<2:   # cerca: avanza de uno en uno
            h=lo[0]+1
            while h<hi[0]:
                y=hd({'block_id':h}); h+=1
                if y and y[1]<=t: lo=y
                elif y: break
            return lo
    return lo
def nacc(h):
    r=g(A,{'jsonrpc':'2.0','id':1,'method':'query','params':dict(request_type='call_function',account_id=V,method_name='get_account',args_base64=base64.b64encode(json.dumps({'account_id':N}).encode()).decode(),block_id=h)})['result']; d=json.loads(bytes(r['result'])); return int(d['staked_balance'])/1e24,int(d['unstaked_balance'])/1e24
def near():
    with ThreadPoolExecutor(2) as ex: (h,t),(h0,t0)=ex.map(nblock,(now,prev))
    s,u=nacc(h); s0,u0=nacc(h0); L=[]; cur=''
    for _ in range(4):
        d=g(f'https://api.nearblocks.io/v1/account/{N}/txns?per_page=25&order=desc'+(f'&cursor={cur}' if cur else '')); L+=d.get('txns',[]); cur=d.get('cursor')
        if not cur or any(y.get('method')=='withdraw_all' for x in d['txns'] for y in x['actions']): break
    dep=[]; seen=set()
    for x in sorted(L,key=lambda x:int(x['block_timestamp'])):
        ts=int(x['block_timestamp'])/1e9; m=[y.get('method') for y in x['actions']]
        if x['receiver_account_id']!=V or ts>now or x['receipt_id'] in seen: continue
        seen.add(x['receipt_id'])
        if 'withdraw_all' in m or 'unstake_all' in m: dep=[]
        if 'deposit_and_stake' in m and x['receipt_outcome']['status']: dep.append(dict(time=iso(ts),amount=round(x['actions_agg']['deposit']/1e24,6),url='https://nearblocks.io/txns/'+x['transaction_hash']))
    q=g(A,{'jsonrpc':'2.0','id':1,'method':'query','params':{'request_type':'view_account','block_id':h,'account_id':N}})['result']   # saldo liquido en el mismo bloque
    return dict(token='NEAR',liquid=int(q['amount'])/1e24,wallet=N,wallet_url=f'https://nearblocks.io/address/{N}',pool=V,pool_url=f'https://nearblocks.io/address/{V}',proof_url=None,block=h,time=iso(t),total=s+u,pending=u,prev=s0+u0,prev_time=iso(t0),deposits=dep)
out=[]
with ThreadPoolExecutor(2) as ex:
    for k,f in [(f.__name__,ex.submit(f)) for f in (ton,near)]:
        try: out.append(f.result())
        except Exception as e: print('FALLO',k,repr(e)[:200])
for r in out:
    r['principal']=sum(d['amount'] for d in r['deposits']); r['rewards']=r['total']-r['principal']; r['rewards_period']=r['total']-r['prev']-sum(d['amount'] for d in r['deposits'] if d['time']>r['prev_time'])
    print(r['token'],'bloque',r['block'],r['time'],'| total %.6f | stakeado %.6f (%d tx) | rewards %.6f | desde %s %.6f | pendiente %.6f'%(r['total'],r['principal'],len(r['deposits']),r['rewards'],r['prev_time'],r['rewards_period'],r['pending']))
json.dump(out,open(sys.argv[3],'w'),indent=1); print(len(out),'de 2')
