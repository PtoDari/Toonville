import numpy as np, hashlib, sys
from PIL import Image, ImageFilter
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
src=Image.open(D+'gen/element_fix1.png').convert('RGB')
im=np.asarray(src).astype(float); H,W,_=im.shape
fab=np.load(D+'masks/fab_raw.npy')
auth=np.asarray(Image.open(D+'masks/auth_balaclava_lettering.png'))>0
st=np.load(D+'masks/stencil.npy')            # 4x stencil, 540x177
WORD=float(sys.argv[1]) if len(sys.argv)>1 else 135.0
PITCH=WORD*1.30
ROWS=[(150,0.0),(206,0.5),(362,0.0),(418,0.5),(474,0.0),(530,0.5)]
sh,sw=st.shape; scale=WORD/sw; wh=sh*scale
# head centre and half-width per row from the fabric silhouette (+6 px of outline)
cx=np.full(H,np.nan); R=np.full(H,np.nan)
for y in range(105,545):
    xs=np.where(fab[y])[0]
    if len(xs): cx[y]=(xs.min()+xs.max())/2; R[y]=(xs.max()-xs.min())/2+6
def smooth(a,k=15):
    out=a.copy(); idx=np.where(~np.isnan(a))[0]
    for i in idx:
        w=a[max(idx[0],i-k):min(idx[-1],i+k)+1]; out[i]=np.nanmean(w)
    return out
cx=smooth(cx); R=smooth(R)
alpha=np.zeros((H,W))
ys,xs=np.where(auth)
for (yc,off) in ROWS:
    top=yc-wh/2
    sel=(ys>=top-1)&(ys<=top+wh+1)
    yy=ys[sel]; xx=xs[sel]
    c=cx[yy]; r=R[yy]
    u=r*np.arcsin(np.clip((xx-c)/r,-1,1))          # surface arc position
    k=np.round(u/PITCH-off)                          # nearest word slot
    lu=u-(k+off)*PITCH                               # position inside that word
    sx=(lu/scale+sw/2); sy=(yy-top)/scale
    ok=(sx>=0)&(sx<sw-1)&(sy>=0)&(sy<sh-1)
    x0=np.floor(sx[ok]).astype(int); y0=np.floor(sy[ok]).astype(int); fx=sx[ok]-x0; fy=sy[ok]-y0
    v=(st[y0,x0]*(1-fx)*(1-fy)+st[y0,x0+1]*fx*(1-fy)+st[y0+1,x0]*(1-fx)*fy+st[y0+1,x0+1]*fx*fy)
    alpha[yy[ok],xx[ok]]=np.maximum(alpha[yy[ok],xx[ok]],v)
alpha*=auth
# the New Era flag takes the slot of row 3's right-hand word, so that word is left out
alpha[330:400,1005:]=0
# local fabric tone: smoothed fabric colour, so letters take the fabric's shading
fabf=fab.astype(float)
def box1(a,r,axis):
    a=np.moveaxis(a,axis,0); n=a.shape[0]
    c=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(a,0)],0)
    i=np.arange(n); lo=np.clip(i-r,0,n); hi=np.clip(i+r+1,0,n)
    return np.moveaxis((c[hi]-c[lo])/(hi-lo)[:,None],0,axis)
def blur(a,r=3):
    a=a.astype(float)
    for _ in range(3): a=box1(box1(a,r,0),r,1)
    return a
den=blur(fabf)+1e-6
smoothc=np.stack([blur(im[...,i]*fabf)/den for i in range(3)],2)
Lsm=smoothc.mean(2)
base=np.median(Lsm[auth]); print('fabric base L', base)
s=np.clip(Lsm/base,0.30,1.15)
white=np.array([227,225,240.0])
grain=(im-smoothc).mean(2,keepdims=True)
letter=white[None,None,:]*(s**0.85)[...,None]+grain
# keep a trace of the fabric's colour cast (e.g. the warm rim at his left) in the letters
cast=smoothc-smoothc.mean(2,keepdims=True)
letter+=cast*1.2
letter=np.clip(letter,0,255)
out=im*(1-alpha[...,None])+letter*alpha[...,None]
out=np.where(auth[...,None],out,im)
o=Image.fromarray(np.round(out).astype(np.uint8))
o.save(D+'gen/element_fix2.png')
print('out sha', hashlib.sha256(open(D+'gen/element_fix2.png','rb').read()).hexdigest())
o.crop((780,100,1100,580)).resize((640,960),Image.LANCZOS).save(D+'gen/bala_letter_zoom.png')
