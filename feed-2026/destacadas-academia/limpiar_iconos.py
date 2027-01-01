import os, numpy as np, cv2
from PIL import Image
def _suave(P, ang=38):
    """P: polígono cerrado (N,2). Vértices suaves -> spline cuadrática entre puntos medios; vértices vivos (giro > ang°) se conservan."""
    n=len(P); out=[]
    def giro(i):
        a=P[i]-P[i-1]; b=P[(i+1)%n]-P[i]; na,nb=np.linalg.norm(a),np.linalg.norm(b)
        if na==0 or nb==0: return 180
        return np.degrees(np.arccos(np.clip(np.dot(a,b)/(na*nb),-1,1)))
    for i in range(n):
        if giro(i)>ang: out.append(P[i]); continue
        A=(P[i]+P[i-1])/2; B=(P[i]+P[(i+1)%n])/2
        for t in np.linspace(0,1,10)[:-1] if False else np.linspace(0,1,9):
            out.append((1-t)**2*A+2*t*(1-t)*P[i]+t**2*B)
    return np.array(out)
def limpio(name, box=350, ss=8, eps=3.6, ang=55):
    a=np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'iconos_limpios',f'{name}_raw.png')).convert('L')); m=(a<128).astype(np.uint8)*255
    ys,xs=np.where(m>0); m=m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h,w=m.shape; k=box*ss/max(h,w)          # del raster al lienzo supermuestreado
    cs,hier=cv2.findContours(np.pad(m,3),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); hier=hier[0]
    H,W=round(h*k),round(w*k); canvas=np.zeros((H,W),np.uint8)
    for i,c in enumerate(cs):
        c=(c[:,0,:].astype(float)-3)*k
        ap=cv2.approxPolyDP(c.astype(np.float32).reshape(-1,1,2), eps*ss, True)[:,0,:].astype(float)
        if len(ap)<3: continue
        S=_suave(ap,ang); hole=hier[i][3]!=-1
        t=np.zeros_like(canvas); cv2.fillPoly(t,[np.round(S).astype(np.int32)],255); canvas=cv2.bitwise_xor(canvas,t)
    out=cv2.resize(canvas,(round(W/ss),round(H/ss)),interpolation=cv2.INTER_AREA)
    return Image.fromarray(out)
if __name__=='__main__':
    c=Image.new('L',(1800,1200),255)
    for i,n in enumerate(['live','docente','calculadora','libros','enlace-roto','certificado']):
        im=limpio(n); inv=Image.eval(im,lambda v:255-v); inv=inv.resize((round(inv.width*1.6),round(inv.height*1.6)),Image.LANCZOS)
        c.paste(inv,((i%3)*600+20,(i//3)*600+20))
    c.save('sm2.jpg',quality=92)
