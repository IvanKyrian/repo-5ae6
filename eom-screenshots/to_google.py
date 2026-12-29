"""Version del deck que cabe en la subida a Google Slides (unos 7 MB). Uso: to_google.py <entrada.pptx> <salida.pptx> [MB maximos]
Mantiene la resolucion que conserva Google (2046 px de ancho) y usa la paleta de 256 colores de cada imagen; solo baja la calidad si no cabe."""
import io,os,sys,zipfile
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import imagequant,oxipng,numpy as np
LV=[(256,100),(160,95),(96,90)]
def f(a):
    n,b=a; im=Image.open(io.BytesIO(b)).convert('RGB')
    if im.width>2046: im=im.resize((2046,round(im.height*2046/im.width)),Image.LANCZOS)
    x=np.asarray(im,dtype=np.int16); R=[]
    for c,q in LV:
        p=imagequant.quantize_pil_image(im,dithering_level=0.0,max_colors=c,min_quality=0,max_quality=q); o=io.BytesIO(); p.save(o,'PNG'); o=oxipng.optimize_from_memory(o.getvalue(),level=2)
        R.append((len(o),o,int((np.abs(x-np.asarray(p.convert('RGB'),dtype=np.int16)).max(axis=2)>40).sum())))
    return n,R
if __name__=='__main__':
    src,dst=sys.argv[1:3]; lim=float(sys.argv[3] if len(sys.argv)>3 else 6.9)*1e6; z=zipfile.ZipFile(src); m=[(i.filename,z.read(i)) for i in z.infolist() if i.filename.startswith('ppt/media/')]
    with ProcessPoolExecutor(os.cpu_count()) as ex: R=dict(ex.map(f,m,chunksize=2))
    pick={n:0 for n in R}
    def write():
        with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as o:
            for i in z.infolist(): o.writestr(i.filename,R[i.filename][pick[i.filename]][1] if i.filename in R else z.read(i))
        return os.path.getsize(dst)
    s=write(); full=s
    while s>lim:
        c=[((R[n][p+1][2]-R[n][p][2]+1)/max(1,R[n][p][0]-R[n][p+1][0]),n) for n,p in pick.items() if p+1<len(LV) and R[n][p][0]>R[n][p+1][0]]
        if not c: break
        need=s-lim
        for _,n in sorted(c):
            need-=R[n][pick[n]][0]-R[n][pick[n]+1][0]; pick[n]+=1
            if need<0: break
        s=write()
    print(f'{len(R)} imagenes; con 256 colores {full/1e6:.2f} MB; final {s/1e6:.2f} MB; niveles',[list(pick.values()).count(k) for k in range(len(LV))],'peor imagen: pixeles con cambio visible',max(R[n][pick[n]][2] for n in R)); sys.exit(s>lim)
