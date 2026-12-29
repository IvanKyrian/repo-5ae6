"""Avisa de imagenes en blanco o repetidas en una presentacion. Uso: check_deck.py deck.pptx   (sale con 1 si encuentra alguna)"""
import io,os,sys,hashlib
from concurrent.futures import ProcessPoolExecutor
from PIL import Image; import numpy as np
from pptx import Presentation
def f(x):
    n,b=x; a=np.asarray(Image.open(io.BytesIO(b)).convert('L')).astype(float); u=a.std(axis=1)<.8; m=c=0
    for k in u: c=c+1 if k else 0; m=max(m,c)
    return n,a.shape,m/len(u),hashlib.md5(b).hexdigest()
if __name__=='__main__':
    P=Presentation(sys.argv[1]); L=[(i,s.image.blob) for i,sl in enumerate(P.slides,1) for s in sl.shapes if s.shape_type==13]; seen={}; bad=0
    with ProcessPoolExecutor(os.cpu_count()) as ex: R=list(ex.map(f,L,chunksize=4))
    for n,sh,h,md in R:
        w=[]
        if h>.55 and sh[0]>250: w.append(f'hueco liso del {h:.0%}')
        if md in seen: w.append(f'igual que la slide {seen[md]}')
        seen.setdefault(md,n)
        if w: bad+=1; print('REVISAR slide',n,sh,'; '.join(w))
    print(len(R),'imagenes comprobadas,',bad,'con aviso'); sys.exit(bad>0)
