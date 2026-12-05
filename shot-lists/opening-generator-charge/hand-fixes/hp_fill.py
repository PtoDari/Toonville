import numpy as np, hashlib
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
src=np.asarray(Image.open(D+'gen/element_fix2.png')).astype(float); H,W,_=src.shape
auth=np.asarray(Image.open(D+'masks/auth_high_power_collar_r3.png'))>0
chain=np.load(D+'masks/chain_protect.npy')
L=src.mean(2); sat=src.max(2)-src.min(2)
clean=src[597:613,885:926].reshape(-1,3)
clean=clean[(clean.mean(1)>33)&(clean.mean(1)<50)]
base=np.median(clean,0); sd=clean.std(0)
print('shirt base', base.round(1), 'grain sd', sd.round(2), len(clean))
rng=np.random.default_rng(1204)
out=src.copy()
ys,xs=np.where(auth)
g=rng.normal(0,1,len(ys))[:,None]*sd.mean()+rng.normal(0,1,(len(ys),3))*0.4
out[ys,xs]=base+g
# ink the new crew-neck edge
ink=np.array([8,8,12.0])
def collar(x): return 556-0.00194*(x-905)**2
for y,x in zip(ys,xs):
    d=abs((y+0.5)-collar(x+0.5))
    w=np.clip(2.0-d,0,1)          # collar edge, about 3.5 px, like the old neckline's 4 px line
    d2=abs((y+0.5)-(collar(x+0.5)+13))
    w=max(w,np.clip(1.2-d2,0,1)*0.85)   # band line 13 px lower, about 2 px, like the original band
    if w>0: out[y,x]=out[y,x]*(1-w)+ink*w
out=np.where(auth[...,None],out,src)
Image.fromarray(np.round(out).astype(np.uint8)).save(D+'gen/element_fix3.png')
print('out sha', hashlib.sha256(open(D+'gen/element_fix3.png','rb').read()).hexdigest())
a=src.astype(int); b=np.asarray(Image.open(D+'gen/element_fix3.png')).astype(int)
ch=np.any(a!=b,2); print('changed inside',int((ch&auth).sum()),'outside',int((ch&~auth).sum()))
print('mask sha', hashlib.sha256(open(D+'masks/auth_high_power_collar_r3.png','rb').read()).hexdigest())
Image.open(D+'gen/element_fix3.png').crop((800,500,1080,700)).resize((840,600),Image.LANCZOS).save(D+'gen/collar_zoom.png')
