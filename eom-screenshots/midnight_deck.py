"""Slides de la deuda real en Morpho Midnight. Uso: midnight_deck.py midnight.json capdir salida.pptx [cifra_PMS 'hora de lectura del PMS']
Si la presentacion ya tiene las capturas de DeBank de esa wallet, las slides van justo detras; si no existe, crea una solo con ellas."""
import sys,os,json,datetime as DT
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.dml.color import RGBColor
J=json.load(open(sys.argv[1])); D,F=sys.argv[2:4]; PMS=(float(sys.argv[4]),sys.argv[5]) if len(sys.argv)>5 else None; CAP={c['name']:c for c in json.load(open(D+'/cap.json'))}
X='https://eth.blockscout.com'; G=(110,110,110); CU=f"{X}/address/{J['contract']}?tab=read_contract"; L=J['loans']; R=PP_ALIGN.RIGHT
P=Presentation(F) if os.path.exists(F) else Presentation(); P.slide_width=Pt(720); P.slide_height=Pt(405); blank=P.slide_layouts[6]; new=[]
def run(p,t,sz,url=None,b=False,c=(0,0,0)):
    u=p.add_run(); u.text=t; u.font.size=Pt(sz); u.font.name='Arial'; u.font.bold=b; u.font.color.rgb=RGBColor(*c)
    if url: u.hyperlink.address=url
def box(s,x,y,w,h):
    f=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)).text_frame; f.word_wrap=True; return f.paragraphs[0]
def slide(title,sub):
    s=P.slides.add_slide(blank); new.append(len(P.slides)-1); p=box(s,14,8,692,24); run(p,title,18,b=True); run(p,'   '+sub,9,c=(89,89,89)); return s
def table(s,y,h,W,rows,head=True,strong=()):
    T=s.shapes.add_table(len(rows),len(W),Pt(20),Pt(y),Pt(sum(W)),Pt(h*len(rows))).table; T.first_row=head
    for j,w in enumerate(W): T.columns[j].width=Pt(w)
    for i,r in enumerate(rows):
        T.rows[i].height=Pt(h)
        for j,v in enumerate(r):
            c=T.cell(i,j); c.margin_left=c.margin_right=Pt(6); c.margin_top=c.margin_bottom=Pt(2); c.vertical_anchor=MSO_ANCHOR.MIDDLE; hd=head and i==0; st=i in strong
            c.fill.solid(); c.fill.fore_color.rgb=RGBColor(*((38,50,56) if hd else (225,238,231) if st else (255,255,255) if i%2 else (244,246,247)))
            t,u=v if isinstance(v,tuple) else (v,None); p=c.text_frame.paragraphs[0]
            if (j in (1,2,4) if head else j==1): p.alignment=R
            if hd and not head: continue
            run(p,t,9,u,b=hd or st,c=(255,255,255) if hd else (0,0,0))
n2=lambda v:f'{v:,.2f}'; n4=lambda v:f'{v:,.4f}'; hhmm=J['time'][11:16]
s=slide(f'Morpho Midnight loan: debt at {hhmm}',f"{J['label']}   ·   {J['time']} UTC   ·   fixed rate, matures {J['maturity'][:16]} UTC")
table(s,44,22,[130,115,125,80,125,105],[['Loan taken (UTC)','USDC received','USDC due at maturity','Fixed APR',f'Debt at {hhmm} (USDC)','On-chain proof']]+[[l['time'],n2(l['received']),n2(l['due']),f"{l['apr']*100:.3f}%",n2(l['debt']),('transaction',f"{X}/tx/{l['tx']}?tab=logs")] for l in L]+[['Total',n2(J['received']),n2(J['contract_debt']),'',n2(J['debt']),'']],strong=(len(L)+1,))
y=44+22*(len(L)+2)+14
rows=[['Shown on DeBank: amount due at maturity',n4(J['contract_debt']),('contract, debt()',CU)],[f"Interest not yet accrued, {J['time'][:16]} to {J['maturity'][:16]}",'-'+n4(J['to_accrue']),'due at maturity less debt'],[f'Debt at {hhmm}',n4(J['debt']),f"{n2(J['received'])} received + {n2(J['accrued'])} accrued interest"]]
if PMS: rows.append([f'PMS, read at {PMS[1]} UTC',n4(PMS[0]),'same formula, at its own read time'])
table(s,y,22,[290,120,270],rows,head=False,strong=(2,))
y+=22*len(rows)+10
p=box(s,14,y,692,50); run(p,f"The contract stores only the amount due at maturity; it does not change as interest accrues. debt() at block {J['block']} ({J['block_time']} UTC) equals the sum of the loans above, so nothing had been repaid.",8,c=(60,60,60))
p=box(s,14,y+27,692,30); run(p,'Debt at a given time = due at maturity ÷ (1 + APR × days to maturity ÷ 365). APR = (due ÷ received − 1) × 365 ÷ days from loan to maturity.',8,c=(60,60,60))
p=box(s,14,378,692,20); run(p,'Wallet: ',7,c=G); run(p,J['wallet'],7,f"{X}/address/{J['wallet']}",c=G); run(p,'   ·   Contract: ',7,c=G); run(p,J['contract'],7,CU,c=G)
s=slide('Morpho Midnight loan: contract and transactions',f"{J['label']}   ·   USDC has 6 decimals")
def pic(f,x,y,w,cap,url,crop=None):
    im=Image.open(f'{D}/{f}.png').convert('RGB'); g=f'{D}/{f}.png'
    if crop: im=im.crop(crop(im)); g=f'{D}/_c_{f}.png'; im.save(g)
    h=w*im.height/im.width; p=box(s,x-7,y,w+14,16); run(p,cap,8,b=True); run(p,'   ',7); run(p,'open',7,url,c=G); q=s.shapes.add_picture(g,Pt(x),Pt(y+17),Pt(w),Pt(h)); q.line.color.rgb=RGBColor(205,210,212); q.line.width=Pt(.5); return y+17+h
b=pic('debt',150,34,420,f"debt() on the contract: {n2(J['contract_debt'])} USDC due at maturity",CU)
half=335
def corte(im):   # quita la cola de ratifierData: se queda desde la linea 'units' (las 9 ultimas)
    a=im.convert('L').point(lambda v:255 if v<120 else 0); w=[a.crop((0,y,a.width,y+1)).getbbox() is not None for y in range(a.height)]; top=[y for y in range(1,a.height) if w[y] and not w[y-1]]
    return (0,max(0,top[-9]-8),im.width,im.height)
for i,l in enumerate(L): e=pic(f'loan_{i}',20+(i%2)*(half+10),b+6+(i//2)*((b2-b-6)+5 if i//2 else 0),half,f"{l['time'][5:]}   units: {n2(l['due'])} due   ·   sellerAssets: {n2(l['received'])} received",f"{X}/tx/{l['tx']}?tab=logs",corte); b2=e if i==0 else b2
p=box(s,14,385,692,16); run(p,f"eth.blockscout.com   ·   captured {CAP['debt']['time'][:16]} UTC. debt() was the same at block {J['block']}, {J['block_time']} UTC.",7,c=G); print('fondo de las capturas',round(e))
ids=P.slides._sldIdLst; at=[i for i,q in enumerate(P.slides) if i not in new and any(h.has_text_frame and 'debank.com/profile/'+J['wallet'].lower() in h.text_frame.text.lower() for h in q.shapes)]
if at:
    E=[ids[i] for i in new]
    for k,e in enumerate(E): ids.remove(e); ids.insert(at[-1]+1+k,e)
P.save(F); print(len(P.slides),'slides; nuevas en',[at[-1]+2+k for k in range(len(new))] if at else [i+1 for i in new])
