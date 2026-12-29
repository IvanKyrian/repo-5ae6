"""Slides de DeBank. Uso: debank_deck.py <outdir> <salida.pptx> <fecha y hora>"""
import json,sys,os,io
from PIL import Image
import numpy as np
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
d=sys.argv[1]; out=sys.argv[2]; stamp=sys.argv[3]; MAX=680; K=1.65; Z=lambda v:int(round(v*K))
P=Presentation(out) if os.path.exists(out) else Presentation(); P.slide_width=Pt(720); P.slide_height=Pt(405); blank=P.slide_layouts[6]
def text(s,t,x,y,w,h,sz,c=(0,0,0),al=PP_ALIGN.CENTER):
    r=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)).text_frame; r.word_wrap=True; p=r.paragraphs[0]; p.alignment=al; u=p.add_run(); u.text=t; u.font.size=Pt(sz); u.font.name='Arial'; u.font.color.rgb=RGBColor(*c)
def cut(a,y0,y1):
    parts=[]
    while y1-y0>MAX*1.12:
        t=y0+MAX; best=None
        for lim in ('fila','texto'):   # primero una franja del todo lisa; si no hay, una sin texto
            for y in range(t,t-160,-1):
                g=a[Z(y)-5:Z(y)+5,250:-250]
                if (g.std()<1 if lim=='fila' else g.std(axis=0).max()<3): best=y;break
            if best: break
        best=best or t
        parts.append((y0,best)); y0=best
    return parts+[(y0,y1)]
n=0
for r in json.load(open(d+'/res.json')):
    s=P.slides.add_slide(blank)
    if r['label']: text(s,r['label'],20,130,680,70,40)
    text(s,r['a'],20,205,680,40,18,(89,89,89))
    im=Image.open(f"{d}/w{r['i']:02d}.png").convert('RGB'); a=np.asarray(im.convert('L')).astype(float)
    sec=r['info']['sec']; bl=[(80,(sec[0]['y']+sec[0]['h']) if sec else 640)]+[(q['y'],q['y']+q['h']) for q in sec[1:]]
    chunks=[]
    for y0,y1 in bl:
        for c in cut(a,int(y0),int(y1)):
            if chunks and c[1]-chunks[-1][0]<=MAX: chunks[-1]=(chunks[-1][0],c[1])
            else: chunks.append(c)
    for y0,y1 in chunks:
        g=im.crop((Z(100),Z(y0),Z(1340),min(Z(y1),im.height))); b=io.BytesIO(); g.save(b,'PNG',optimize=True); b.seek(0)
        s=P.slides.add_slide(blank); f=min(700/g.width,378/g.height); w,h=g.width*f,g.height*f
        s.shapes.add_picture(b,Pt((720-w)/2),Pt(6+(378-h)/2),Pt(w),Pt(h)); n+=1
        text(s,f"debank.com/profile/{r['a']}  ·  captured {r['time'][:16]} UTC",10,386,700,16,7,(140,140,140))
P.save(out); print('slides',len(P.slides),'captures',n,os.path.getsize(out)//1024,'KB')
