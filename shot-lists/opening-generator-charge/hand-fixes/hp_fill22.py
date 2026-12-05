import numpy as np, hashlib, sys
from PIL import Image
D=sys.argv[1]
src=np.asarray(Image.open(D+'/src.png').convert('RGB')).astype(float); H,W,_=src.shape
mp=D+'/mask-high-power-collar-b22.png'
auth=np.asarray(Image.open(mp))>0
print('declared mask sha256',hashlib.sha256(open(mp,'rb').read()).hexdigest())
clean=src[352:368,488:532].reshape(-1,3)
Lc=clean.mean(1); clean=clean[(Lc>18)&(Lc<60)]
base=np.median(clean,0); sd=clean.std(0)
print('shirt base',base.round(1),'grain sd',sd.round(2),len(clean))
rng=np.random.default_rng(1205)
out=src.copy()
ys,xs=np.where(auth)
out[ys,xs]=base+rng.normal(0,1,len(ys))[:,None]*1.2+rng.normal(0,1,(len(ys),3))*0.4
ink=np.array([8,8,12.0])
def ynew(x): return 323-0.0010*(x-510)**2
for y,x in zip(ys,xs):
    d=abs((y+0.5)-ynew(x+0.5))
    w=np.clip(1.6-d,0,1)                          # the new crew-neck edge, about 2.2 px
    d2=abs((y+0.5)-(ynew(x+0.5)+8))
    w=max(w,np.clip(0.9-d2,0,1)*0.8)              # the rib band's line, 8 px lower, about 1.3 px
    if w>0: out[y,x]=out[y,x]*(1-w)+ink*w
out=np.where(auth[...,None],out,src)
op=D+'/element_fix1.png'
Image.fromarray(np.round(np.clip(out,0,255)).astype(np.uint8)).save(op)
print('out sha256',hashlib.sha256(open(op,'rb').read()).hexdigest())
a=src.astype(int); b=np.asarray(Image.open(op)).astype(int)
ch=np.any(a!=b,2); print('changed inside',int((ch&auth).sum()),'outside',int((ch&~auth).sum()))
Image.open(op).crop((420,280,620,370)).resize((1000,450),Image.LANCZOS).save(D+'/collar_after.png')
