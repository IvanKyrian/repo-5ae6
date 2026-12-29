"""Slides de Hyperliquid y Lighter a la hora exacta. Uso: exact_deck.py <dir de exact_capture> <salida.pptx> <titulo>"""
import json,os,sys,time
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.dml.color import RGBColor
D,out,title=sys.argv[1:4]; J=json.load(open(D+'/exact.json')); C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.json')))
P=Presentation(out) if os.path.exists(out) else Presentation(); P.slide_width=Pt(720); P.slide_height=Pt(405); blank=P.slide_layouts[6]; G=(110,110,110)
iso=lambda ms:time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(ms/1000))+'.%03d'%(ms%1000)
def text(s,t,x,y,w,h,sz,c=(0,0,0),b=False,al=PP_ALIGN.LEFT,url=None):
    f=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)).text_frame; f.word_wrap=True; p=f.paragraphs[0]; p.alignment=al; u=p.add_run(); u.text=t; u.font.size=Pt(sz); u.font.name='Arial'; u.font.bold=b; u.font.color.rgb=RGBColor(*c)
    if url: u.hyperlink.address=url
def table(name,sub,head,rows,foot):
    s=P.slides.add_slide(blank); text(s,name,14,6,692,24,18,b=True); text(s,sub,14,32,692,16,9,(89,89,89)); n=len(rows)+1; h=min(24,310/n)
    T=s.shapes.add_table(n,len(head),Pt(20),Pt(54),Pt(680),Pt(h*n)).table
    for j in range(len(head)): T.columns[j].width=Pt(680/len(head))
    for i,r in enumerate([head]+rows):
        T.rows[i].height=Pt(h)
        for j,v in enumerate(r):
            c=T.cell(i,j); c.margin_left=c.margin_right=Pt(5); c.margin_top=c.margin_bottom=Pt(1); c.vertical_anchor=MSO_ANCHOR.MIDDLE; c.fill.solid(); c.fill.fore_color.rgb=RGBColor(*((38,50,56) if i==0 else (255,255,255) if i%2 else (244,246,247))); p=c.text_frame.paragraphs[0]; p.alignment=PP_ALIGN.LEFT if j==0 else PP_ALIGN.RIGHT; u=p.add_run(); u.text=str(v); u.font.size=Pt(8.5); u.font.name='Arial'; u.font.bold=i==0; u.font.color.rgb=RGBColor(*((255,255,255) if i==0 else (0,0,0)))
    text(s,foot,14,380,692,18,7,G)
def shot(name,sub,f,url,foot):
    if not os.path.exists(D+'/'+f): return
    im=Image.open(D+'/'+f).convert('RGB'); cuts=[(0,im.height)]
    if im.height>im.width:   # muy alta: se parte en dos por una franja sin contenido
        g=im.convert('L'); m=im.height//2; best=min(range(m-im.height//7,m+im.height//7,3),key=lambda y:(lambda e:(e[1]-e[0],-e[0]))(g.crop((0,y-8,im.width,y+8)).getextrema())); cuts=[(0,best),(best,im.height)]
    for q,(y0,y1) in enumerate(cuts):
        c=im.crop((0,y0,im.width,y1)); p=f'{D}/_{q}_{f}'; c.save(p); s=P.slides.add_slide(blank); text(s,name+(f' {q+1}/{len(cuts)}' if len(cuts)>1 else ''),14,6,692,24,18,b=True); text(s,sub,14,30,692,16,9,(89,89,89)); k=min(692/c.width,328/c.height); w,h=c.width*k,c.height*k
        s.shapes.add_picture(p,Pt((720-w)/2),Pt(48+(328-h)/2),Pt(w),Pt(h)); text(s,f'{url}   ·   {foot}',14,383,692,16,7,G,url=url)
import calendar
def at(ms):   # la hora pedida si la lectura salio en ese segundo; si no, la real
    t=calendar.timegm(time.strptime(J['target'][:19],'%Y-%m-%d %H:%M:%S'))*1000; return J['target'][:19] if abs(ms-t)<1000 else iso(ms)[:19]
n2=lambda x:f'{float(x):,.2f}'; px=lambda x:f'{float(x):,.4f}' if float(x)>=1 else f'{float(x):.6f}'; n4=lambda x:f'{float(x):,.4f}'.rstrip('0').rstrip('.')
s=P.slides.add_slide(blank); text(s,'Class A&B Screenshots',20,150,680,60,40,al=PP_ALIGN.CENTER); text(s,title,20,212,680,30,16,(89,89,89),al=PP_ALIGN.CENTER)
if J.get('hyperliquid'):
    h=J['hyperliquid']; sub=f"Read at {at(h['perps'][0]['sent'])} UTC"; ft='Source: api.hyperliquid.xyz, account '+C['main_wallet']
    sp=[b for b in h['spot']['data']['balances'] if float(b['total'])>0.01]
    table('Hyperliquid balances',sub,['Asset','Total','Held as margin'],[[b['coin'],n2(b['total']),n2(b['hold'])] for b in sp]+[['Perps account value '+('('+p['dex']+') ' if p['dex'] else '')+'(part of the USDC total)',n2(p['data']['marginSummary']['accountValue']),n2(p['data']['marginSummary']['totalMarginUsed'])] for p in h['perps']],ft)
    R=[[x['coin'],'Short' if float(x['szi'])<0 else 'Long',n4(abs(float(x['szi']))),px(x['entryPx']),px(float(x['positionValue'])/abs(float(x['szi']))),n2(x['positionValue']),n2(x['unrealizedPnl'])] for p in h['perps'] for x in sorted((q['position'] for q in p['data']['assetPositions']),key=lambda x:-float(x['positionValue']))]
    table('Hyperliquid positions',sub,['Market','Side','Size','Entry price','Mark price','Value, USD','Unrealized PnL'],R,ft)
shot('Hyperliquid (DeBank)',f"Captured {J.get('debank_web','')[:16]} UTC",'hyperliquid.png','https://debank.com/profile/'+C['main_wallet'].lower(),'web screenshot')
if J.get('lighter'):
    q=J['lighter']; a=q['data']; a=a.get('accounts',[a])[0]; sub=f"Read at {at(q['sent'])} UTC"; ft='Source: mainnet.zklighter.elliot.ai, account '+str(C['lighter_account'])
    table('Lighter balances',sub,['','USD'],[['Total account value',n2(a['total_asset_value'])],['Collateral',n2(a['collateral'])],['Available balance',n2(a['available_balance'])]],ft)
    table('Lighter positions',sub,['Market','Side','Size','Entry price','Value, USD','Unrealized PnL','Funding paid'],[[x['symbol'],'Short' if x['sign']<0 else 'Long',n4(x['position']),px(x['avg_entry_price']),n2(x['position_value']),n2(x['unrealized_pnl']),n2(x.get('total_funding_paid_out') or 0)] for x in a['positions'] if float(x['position'])],ft)
shot('Lighter (web)',f"Captured {J.get('lighter_web','')[:16]} UTC",'lighter.png','https://app.lighter.xyz/explorer/accounts/'+str(C['lighter_account']),'web screenshot')
P.save(out); print(len(P.slides),'slides')
