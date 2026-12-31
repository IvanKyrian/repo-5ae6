"""Prestamos a otros fondos: una slide de principal y otra de intereses por prestamo, reconstruidas desde las transacciones.
Uso: loans_deck.py 2026-12-31 capdir salida.pptx   (config.json -> loans; importes, wallets y horas se leen on-chain)"""
import sys,os,json,datetime as DT
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.dml.color import RGBColor
from rates_at import AR,rpc,K
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json'))); END=DT.date.fromisoformat(sys.argv[1]); D,F=sys.argv[2:4]; X='https://eth.blockscout.com'; G=(110,110,110); LAB={k.lower():(k,v) for k,v in C['loan_wallets'].items()}
CAP={c['tx']:c for c in json.load(open(D+'/cap.json'))}; TR=K('Transfer(address,address,uint256)'); USDC='0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48'
def leer(h):
    R=rpc(AR,'eth_getTransactionReceipt',[h]); b=rpc(AR,'eth_getBlockByNumber',[R['blockNumber'],False]); assert R['status']=='0x1',h
    L=[l for l in R['logs'] if l['topics'][0]==TR and l['address'].lower()==USDC]; assert len(L)==1,h; l=L[0]
    return dict(tx=h,t=DT.datetime.fromtimestamp(int(b['timestamp'],16),DT.timezone.utc),f='0x'+l['topics'][1][26:],to='0x'+l['topics'][2][26:],v=int(l['data'],16)/1e6)
def calcular(l):
    M=sorted((leer(h) for h in l['txs']),key=lambda m:m['t']); bal=0
    for m in M:
        assert m['f'] in LAB and m['to'] in LAB,m; m['int']=l.get('interest_paid',{}).get(m['tx'],0); m['loan']=m['to']==l['wallet'].lower(); bal+=m['v'] if m['loan'] else m['int']-m['v']; m['bal']=bal
    P=[]; d=M[0]['t'].date()
    while d<=END:   # cada dia natural devenga sobre el saldo al final del dia; cuentan el dia de salida y el del cierre
        b=[m['bal'] for m in M if m['t'].date()<=d][-1]
        if P and P[-1]['b']==b: P[-1]['z']=d; P[-1]['n']+=1
        else: P.append(dict(a=d,z=d,n=1,b=b))
        d+=DT.timedelta(1)
    for p in P: p['d']=p['b']*l['rate']/365; p['i']=p['d']*p['n']
    acc=sum(p['i'] for p in P); paid=sum(m['int'] for m in M); return dict(M=M,P=P,acc=acc,paid=paid,due=acc-paid,bal=bal)
Q=[(l,calcular(l)) for l in C['loans']]
P=Presentation(); P.slide_width=Pt(720); P.slide_height=Pt(405); blank=P.slide_layouts[6]
n2=lambda v:f'{v:,.2f}'; dm=lambda d:f'{d.day} {d:%b}'; end=f'{END.day} {END:%b %Y}'; close=C.get('loan_close','14:00 UTC')
def run(p,t,sz,url=None,b=False,c=(0,0,0)):
    u=p.add_run(); u.text=t; u.font.size=Pt(sz); u.font.name='Arial'; u.font.bold=b; u.font.color.rgb=RGBColor(*c)
    if url: u.hyperlink.address=url
def box(s,x,y,w,h):
    f=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)).text_frame; f.word_wrap=True; return f.paragraphs[0]
def slide(title,sub):
    s=P.slides.add_slide(blank); p=box(s,14,6,692,24); run(p,title,18,b=True); run(p,'   '+sub,9,c=(89,89,89)); return s
def table(s,x,y,h,W,rows,right=(),strong=(),sz=9):
    T=s.shapes.add_table(len(rows),len(W),Pt(x),Pt(y),Pt(sum(W)),Pt(h*len(rows))).table
    for j,w in enumerate(W): T.columns[j].width=Pt(w)
    for i,r in enumerate(rows):
        T.rows[i].height=Pt(h)
        for j,v in enumerate(r):
            c=T.cell(i,j); c.margin_left=c.margin_right=Pt(6); c.margin_top=c.margin_bottom=Pt(1); c.vertical_anchor=MSO_ANCHOR.MIDDLE; hd=i==0; st=i in strong
            c.fill.solid(); c.fill.fore_color.rgb=RGBColor(*((38,50,56) if hd else (225,238,231) if st else (255,255,255) if i%2 else (244,246,247)))
            t,u=v if isinstance(v,tuple) else (v,None); p=c.text_frame.paragraphs[0]
            if j in right: p.alignment=PP_ALIGN.RIGHT
            run(p,t or '\u00a0',sz,u,b=hd or st,c=(255,255,255) if hd else (0,0,0))
    return y+h*len(rows)
def pic(s,m,x,y,w,extra=''):
    g=f"{D}/{m['tx'][:10]}.png"; im=Image.open(g); h=w*im.height/im.width; p=box(s,x-7,y-3,w+14,14)
    run(p,f"{dm(m['t'])}: {n2(m['v'])} USDC {'lent' if m['loan'] else 'repaid'}{extra}",8,b=True); run(p,'   ',7); run(p,'open',7,f"{X}/tx/{m['tx']}",c=G)
    q=s.shapes.add_picture(g,Pt(x),Pt(y+14),Pt(w),Pt(h)); q.line.color.rgb=RGBColor(205,210,212); q.line.width=Pt(.5); return y+14+h
def foot(s,l,M):
    p=box(s,14,386,692,14); A=[]
    for a in [l['wallet'].lower()]+[a for m in M for a in (m['f'],m['to'])]:
        if a not in A: A.append(a)
    for k,a in enumerate(A): run(p,('   ·   ' if k else '')+LAB[a][1]+': ',7,c=G); run(p,LAB[a][0],7,f'{X}/address/{a}',c=G)
for l,q in Q:
    M=q['M']; s=slide(f"{l['name']}: principal",f"outstanding at {end}, {close}")
    rows=[['Date (UTC)','Movement','From','To','USDC','Principal outstanding','Proof']]
    for m in M: rows.append([f"{dm(m['t'])} {m['t']:%H:%M}",'Loan' if m['loan'] else f"Repayment ({n2(m['v']-m['int'])} principal + {n2(m['int'])} interest)",LAB[m['f']][1],LAB[m['to']][1],n2(m['v']),n2(m['bal']),('transaction',f"{X}/tx/{m['tx']}")])
    rows.append([f'{END.day} {END:%b} {close[:5]}','Principal outstanding','','','',n2(q['bal']),''])
    y=table(s,20,35,17,[72,208,84,72,72,104,68],rows,right=(4,5),strong=(len(rows)-1,),sz=8)+8
    if len(M)==1: e=pic(s,M[0],70,y+4,580)
    else:
        w=262
        for k,m in enumerate(M): e=pic(s,m,(82,370)[k%2],y+(k//2)*(14+w*Image.open(f"{D}/{m['tx'][:10]}.png").height/Image.open(f"{D}/{m['tx'][:10]}.png").width+5),w)
    foot(s,l,M); print(l['name'],'fondo de las capturas',round(e),'| principal',n2(q['bal']),'| devengado',n2(q['acc']),'| pagado',n2(q['paid']),'| pendiente',f"{q['due']:.6f}")
    s=slide(f"{l['name']}: accrued interest",f"at {end}   ·   {l['rate']*100:g}% a year")
    rows=[['Period','Days','Principal (USDC)','Interest per day','Interest (USDC)','Proof']]
    for p in q['P']: rows.append([dm(p['a']) if p['a']==p['z'] else f"{dm(p['a'])} to {dm(p['z'])}",str(p['n']),n2(p['b']),n2(p['d']),n2(p['i']),''])
    rows.append(['Interest accrued',str(sum(p['n'] for p in q['P'])),'','',n2(q['acc']),''])
    for m in M:
        if m['int']: rows.append([f"Interest paid on {dm(m['t'])}",'','','','-'+n2(m['int']),('transaction',f"{X}/tx/{m['tx']}")])
    if not q['paid']: rows.append(['Interest paid','','','','0.00',''])
    rows.append([f'Interest outstanding at {dm(END)}','','','',n2(q['due']),''])
    y=table(s,20,40,20,[170,50,120,110,120,110],rows,right=(1,2,3,4),strong=(len(rows)-1,))+14
    last=l is Q[-1][0]; H=['Receivable','Principal','Interest','Total (USDC)']; row=lambda n,b,i:[n,n2(b),n2(i),n2(round(b,2)+round(i,2))]
    R=[H]+[row(a['short'],b['bal'],b['due']) for a,b in (Q if last else [(l,q)])]
    if last and len(Q)>1: R.append(row('Total',sum(b['bal'] for _,b in Q),sum(b['due'] for _,b in Q)))
    pago=[m for m in M if m['int']]; x,W=(372,[96,82,68,82]) if pago else (20,[170,120,110,120])
    if pago: m=pago[0]; e=pic(s,m,20,y,334,f": {n2(m['v']-m['int'])} principal + {n2(m['int'])} interest"); print('fondo de la captura de intereses',round(e)); y+=14
    y=table(s,x,y,20,W,R,right=(1,2,3),strong=(len(R)-1,))+8
    p=box(s,x-6,y,sum(W)+12 if pago else 692,40); run(p,f"Interest = principal × {l['rate']*100:g}% ÷ 365 × days. Simple interest, by calendar day. The day of the loan and {dm(END)} both count as full days"+('; a repayment lowers the principal from the day it is made.' if q['paid'] else '.'),8,c=(60,60,60))
    foot(s,l,M)
P.save(F); print(len(P.slides),'slides')
