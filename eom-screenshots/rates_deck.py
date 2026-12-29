"""Slides de ratios. Uso: rates_deck.py rates.json capdir salida.pptx 'titulo fecha'"""
import json,sys,os
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.dml.color import RGBColor
R=json.load(open(sys.argv[1])); cap={c['token']:c for c in json.load(open(sys.argv[2]+'/cap.json'))}
P=Presentation(sys.argv[3]) if os.path.exists(sys.argv[3]) else Presentation(); P.slide_width=Pt(720); P.slide_height=Pt(405); blank=P.slide_layouts[6]
def run(p,t,sz,url=None,b=False,c=(0,0,0)):
    u=p.add_run(); u.text=t; u.font.size=Pt(sz); u.font.name='Arial'; u.font.bold=b; u.font.color.rgb=RGBColor(*c)
    if url: u.hyperlink.address=url
def box(s,x,y,w,h,al=PP_ALIGN.LEFT):
    f=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)).text_frame; f.word_wrap=True; f.paragraphs[0].alignment=al; return f.paragraphs[0]
s=P.slides.add_slide(blank); run(box(s,20,160,680,60,PP_ALIGN.CENTER),'Exchange Rates',40); run(box(s,20,215,680,30,PP_ALIGN.CENTER),sys.argv[4],16,c=(89,89,89))
s=P.slides.add_slide(blank); run(box(s,20,12,680,28),'Exchange rates',18,b=True); W=[52,118,62,150,150,148]; H=['Token','Rate','Block','Block time (UTC)','Source','Proof at that block']
T=s.shapes.add_table(len(R)+1,6,Pt(20),Pt(46),Pt(680),Pt(27*(len(R)+1))).table
def proof(r):
    if r.get('tx_url'): return [('Update transaction',r['tx_url'])]
    if r['token']=='stXTZ': return [('Balance',r['block_url']),(' / ',None),('supply',r['supply_url'])]
    if r.get('block_url'): return [('Block '+str(r['block']),r['block_url'])]
    return [('Screenshot' if r['token'] in cap else 'Contract account',None if r['token'] in cap else r['source_url'])]
src={'kHYPE':'kinetiq.xyz','stXTZ':'stacy.fi','ONyc':'OnRe contract (Solana)'}
for j,w in enumerate(W): T.columns[j].width=Pt(w)
for i in range(len(R)+1):
    T.rows[i].height=Pt(27)
    for j in range(6):
        c=T.cell(i,j); c.margin_left=c.margin_right=Pt(5); c.margin_top=c.margin_bottom=Pt(2); c.vertical_anchor=MSO_ANCHOR.MIDDLE; c.fill.solid(); c.fill.fore_color.rgb=RGBColor(*((38,50,56) if i==0 else (255,255,255) if i%2 else (244,246,247))); p=c.text_frame.paragraphs[0]
        if i==0: run(p,H[j],9,b=True,c=(255,255,255)); continue
        r=R[i-1]
        if j==0: run(p,r['token'],9,b=True)
        elif j==1: run(p,f"{r['value']:.9f} {r['unit']}",9)
        elif j==2: run(p,str(r['block']),8)
        elif j==3: run(p,r['time'],8)
        elif j==4: run(p,src.get(r['token'],r['fn']+' (Blockscout)'),8,r['source_url'])
        else:
            for t,u in proof(r): run(p,t,8,u)
for r in R:
    f=f"{sys.argv[2]}/{r['token']}.png"
    if r['token'] not in cap or not os.path.exists(f): continue
    s=P.slides.add_slide(blank); p=box(s,14,6,692,22); run(p,f"{r['token']}  {r['value']:.9f} {r['unit']}",14,b=True); run(p,f"   block {r['block']} · {r['time']} UTC",9,c=(89,89,89))
    im=Image.open(f); k=min(692/im.width,346/im.height); w,h=im.width*k,im.height*k; s.shapes.add_picture(f,Pt((720-w)/2),Pt(32+(346-h)/2),Pt(w),Pt(h))
    p=box(s,14,383,692,16); run(p,r['source_url'],7,r['source_url'],c=(110,110,110)); run(p,f"   ·   captured {cap[r['token']]['time'][:16]} UTC",7,c=(110,110,110))
P.save(sys.argv[3])
for r in R:
    c=cap.get(r['token'],{}).get('screen'); print(r['token'],'pantalla',c,'dif', '%.1e'%abs(c/r['value']-1) if c else 'sin captura')
