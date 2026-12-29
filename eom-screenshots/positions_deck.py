"""Slides de SNX, stXTZ, GRAM y NEAR. Uso: positions_deck.py stake.json capdir salida.pptx 'fecha'"""
import json,sys,os,time
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.dml.color import RGBColor
R=json.load(open(sys.argv[1])); D=sys.argv[2]
P=Presentation(sys.argv[3]) if os.path.exists(sys.argv[3]) else Presentation(); P.slide_width=Pt(720); P.slide_height=Pt(405); blank=P.slide_layouts[6]; G=(110,110,110)
def run(p,t,sz,url=None,b=False,c=(0,0,0)):
    u=p.add_run(); u.text=t; u.font.size=Pt(sz); u.font.name='Arial'; u.font.bold=b; u.font.color.rgb=RGBColor(*c)
    if url: u.hyperlink.address=url
def box(s,x,y,w,h,al=PP_ALIGN.LEFT):
    f=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)).text_frame; f.word_wrap=True; f.paragraphs[0].alignment=al; return f.paragraphs[0]
def shot(title,sub,f,url,crop=None,note=''):
    s=P.slides.add_slide(blank); p=box(s,14,6,692,22); run(p,title,14,b=True); run(p,'   '+sub,9,c=(89,89,89)); g=D+'/'+f; im=Image.open(g).convert('RGB')
    if crop: im=im.crop(crop); g=D+'/_c_'+f; im.save(g)
    k=min(692/im.width,346/im.height); w,h=im.width*k,im.height*k; s.shapes.add_picture(g,Pt((720-w)/2),Pt(32+(346-h)/2),Pt(w),Pt(h)); p=box(s,14,383,692,16); run(p,url,7,url,c=G); run(p,f'   ·   captured {time.strftime('%Y-%m-%d %H:%M',time.gmtime(os.path.getmtime(D+'/'+f)))} UTC{note}',7,c=G)
def table(r):
    s=P.slides.add_slide(blank); p=box(s,14,8,692,24); run(p,f"{r['token']} staking",18,b=True); run(p,f"   {r['pool']}   ·   block {r['block']}   ·   {r['time']} UTC",9,c=(89,89,89))
    rows=[('Stake',d['time'],d['amount'],'transaction',d['url']) for d in r['deposits']]+[('Total staked','',r['principal'],'',None),('Staking rewards','since first stake above',r['rewards'],'',None),('Balance at this close',f"{r['time']}",r['total'],'pool contract' if r['proof_url'] else 'validator contract',r['proof_url'] or r['pool_url']),('Balance at previous EOM',r['prev_time'],r['prev'],'',None),('Rewards since previous EOM','',r['rewards_period'],'',None)]+([('Liquid in wallet','not staked',r['liquid'],'wallet',r['wallet_url'])] if r.get('liquid') is not None else [])
    W=[190,170,190,130]; T=s.shapes.add_table(len(rows)+1,4,Pt(20),Pt(48),Pt(680),Pt(25*(len(rows)+1))).table
    for j,w in enumerate(W): T.columns[j].width=Pt(w)
    for i in range(len(rows)+1):
        T.rows[i].height=Pt(25)
        for j in range(4):
            c=T.cell(i,j); c.margin_left=c.margin_right=Pt(6); c.margin_top=c.margin_bottom=Pt(2); c.vertical_anchor=MSO_ANCHOR.MIDDLE; bold=i>0 and rows[i-1][0].startswith(('Balance at 14','Staking'))
            c.fill.solid(); c.fill.fore_color.rgb=RGBColor(*((38,50,56) if i==0 else (225,238,231) if bold else (255,255,255) if i%2 else (244,246,247))); p=c.text_frame.paragraphs[0]
            if j==2: p.alignment=PP_ALIGN.RIGHT
            if i==0: run(p,['','Date (UTC)',r['token'],'On-chain proof'][j],9,b=True,c=(255,255,255)); continue
            k=rows[i-1]; run(p,f'{k[2]:,.6f}' if j==2 else k[0] if j==0 else k[1] if j==1 else k[3],9,k[4] if j==3 else None,b=bold and j!=3)
    p=box(s,14,372,692,24); run(p,'Wallet: ',7,c=G); run(p,r['wallet_url'],7,r['wallet_url'],c=G)
s=P.slides.add_slide(blank); run(box(s,20,150,680,60,PP_ALIGN.CENTER),'Other positions and rewards',36); run(box(s,20,212,680,30,PP_ALIGN.CENTER),sys.argv[4],16,c=(89,89,89))
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json'))); W1=C['main_wallet']; L1=C['main_wallet_label']
shot('SNX locked',L1+' · '+W1,'snx.png','https://susd.synthetix.io/',crop=(250,0,2630,1640),note=' · view-only read of the address, nothing signed')
shot('stXTZ',L1+' · '+W1,'stxtz.png','https://explorer.etherlink.com/address/'+W1,crop=(500,90,2880,1830))
for r in R:
    table(r)
    if r['token']=='GRAM':
        if os.path.exists(D+'/gram_member.png'): shot('GRAM staked','get_member, first value ÷ 10⁹ = balance','gram_member.png',r['pool_url'],crop=(30,800,2330,1920))
        shot('GRAM wallet',r['wallet'],'gram_wallet.png',r['wallet_url'],crop=(200,120,2680,2200))
for i,(n,u,*_) in enumerate(C.get('pages',[])):
    if os.path.exists(f'{D}/page_{i:02d}.png'): shot(n,'',f'page_{i:02d}.png',u)
def grid(title,sub,head,rows,W,foot,total=False):
    s=P.slides.add_slide(blank); p=box(s,14,8,692,24); run(p,title,18,b=True); run(p,'   '+sub,9,c=(89,89,89)); T=s.shapes.add_table(len(rows)+1,len(W),Pt(20),Pt(48),Pt(680),Pt(27*(len(rows)+1))).table
    for j,w in enumerate(W): T.columns[j].width=Pt(w)
    for i in range(len(rows)+1):
        T.rows[i].height=Pt(27)
        for j in range(len(W)):
            c=T.cell(i,j); c.margin_left=c.margin_right=Pt(6); c.margin_top=c.margin_bottom=Pt(2); c.vertical_anchor=MSO_ANCHOR.MIDDLE; tot=total and i==len(rows); c.fill.solid(); c.fill.fore_color.rgb=RGBColor(*((38,50,56) if i==0 else (225,238,231) if tot else (255,255,255) if i%2 else (244,246,247))); p=c.text_frame.paragraphs[0]
            v=head[j] if i==0 else rows[i-1][j]; t,u=v if isinstance(v,tuple) else (v,None)
            if head[j].endswith('Amount') or head[j].startswith('Claimable'): p.alignment=PP_ALIGN.RIGHT
            run(p,t,9,u,b=i==0 or tot,c=(255,255,255) if i==0 else (0,0,0))
    p=box(s,14,372,692,24)
    for t,u in foot: run(p,t,7,u,c=G)
f=os.path.join(os.path.dirname(sys.argv[1]),'starknet.json')
if os.path.exists(f):
    J=json.load(open(f)); rows=[]
    for q in J['positions']: rows+=[(f"Ekubo {q['t0']} / {q['t1']}",q['t0'],f"{q['a0']:,.2f}",('position',q['url'])),('',q['t1'],f"{q['a1']:,.2f}",f"1 {q['t0']} = {q['price']:.6f} {q['t1']}")]
    rows+=[('Rewards allocated, '+q['campaign'],q['token'],f"{q['amount']:,.2f}",('claims',J['claims_url'])) for q in J['rewards']]
    grid('Starknet',f"Ekubo   ·   read {J['time'][:16]} UTC",['Position','Token','Amount','Source'],rows,[230,110,150,190],[('Wallet: ',None),(J['wallet'],J['pos_url'])])
f=os.path.join(os.path.dirname(sys.argv[1]),'tac.json')
if os.path.exists(f):
    J=json.load(open(f)); rows=[(f"Request {q['id']}",q['time'],f"{q['amount']:,.6f}",'Pending' if not q['resolved'] else 'Processed '+q['resolved'][:10],('transaction',q['tx'])) for q in J['requests']]
    pend=sum(q['amount'] for q in J['requests'] if not q['resolved']); rows+=[('Total pending','',f"{pend:,.6f}",'',''),('Held by redemption contract','',f"{J['vault_balance']:,.6f}",'',('contract',J['vault_url']))]
    grid(J['token']+' redemptions on TAC',f"Status at block {J['tip']}   ·   {J['tip_time']} UTC"+(' (latest block available)' if J['stalled'] else ''),['','Requested (UTC)','Amount','Status','On-chain proof'],rows,[170,140,140,120,110],[('Wallet: ',None),(J['wallet'],J['wallet_url'])])
f=os.path.join(os.path.dirname(sys.argv[1]),'crv.json')
if os.path.exists(f):
    J=json.load(open(f)); Q=J['rows']
    grid('Unclaimed CRV rewards on Curve gauges',f"Ethereum   ·   block {J['block']}   ·   {J['time']} UTC",['Wallet','Curve pool','Gauge','Claimable CRV'],[(r['label'],r['pool'],(r['gauge'],'https://etherscan.io/address/'+r['gauge']+'#readContract'),f"{r['crv']:,.4f}") for r in Q]+[('Total','','',f"{sum(r['crv'] for r in Q):,.4f}")],[110,130,320,120],[('To check: open the gauge, Read Contract, claimable_tokens with the wallet address (18 decimals).',None)],True)
P.save(sys.argv[3]); print(len(P.slides),'slides')
