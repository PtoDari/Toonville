import numpy as np, hashlib, sys
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
PLATE='/home/user/toonville-prototypes/locations/midtown/midtown-generator-mural-drained-night.png'
STAGE=sys.argv[1]                      # 'mask' declares and hashes the mask; 'apply' makes the revision
YC=879
P=np.asarray(Image.open(PLATE).convert('RGB')).astype(float); H,W,_=P.shape
z=np.load(D+'masks/layers.npz'); ox,oy,ew,eh=[int(z[k]) for k in ('ox','oy','ew','eh')]
figA=np.zeros((H,W)); figP=np.zeros((H,W,3)); crk=np.zeros((H,W,3))
figA[oy:oy+eh,ox:ox+ew]=z['Ar']; figP[oy:oy+eh,ox:ox+ew]=z['pmr']
crk[oy:oy+eh,ox:ox+ew]=np.maximum(z['backr'],z['frontr'])
# mirror about the ground contact line
def flip(a):
    out=np.zeros_like(a)
    for y in range(YC,H):
        s=2*YC-y
        if 0<=s<H: out[y]=a[s]
    return out
fA,fP,fC=flip(figA),flip(figP),flip(crk)
# wet pavement blurs a reflection more the farther it falls from the contact: vertical smear grows with distance
def vbox(a,r):
    if r==0: return a.copy()
    c=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(a,0)],0); n=a.shape[0]
    i=np.arange(n); lo=np.clip(i-r,0,n); hi=np.clip(i+r+1,0,n)
    return (c[hi]-c[lo])/(hi-lo).reshape((-1,)+(1,)*(a.ndim-1))
def hbox(a,r):
    return np.swapaxes(vbox(np.swapaxes(a,0,1),r),0,1)
RS=[1,4,8,13,19]
def smear(a):
    bl=[hbox(vbox(a,r),1) for r in RS]
    out=np.zeros_like(a)
    for y in range(YC,H):
        d=y-YC; t=min(d/220,1)*(len(RS)-1); i=min(int(t),len(RS)-2); f=t-i
        out[y]=bl[i][y]*(1-f)+bl[i+1][y]*f
    return out
sA,sP,sC=smear(fA),smear(fP[...,:]),smear(fC)
# contact shadows: a hard-edged dark ellipse under each sole
yy,xx=np.mgrid[0:H,0:W].astype(float)
def ell(cx,cy,a,b):
    r=np.sqrt(((xx-cx)/a)**2+((yy-cy)/b)**2)
    return np.clip((1-r)*min(a,b)/1.2+0.5,0,1)
E=np.maximum(ell(1073,881,38,5.5),ell(1581,878,36,5.5))
mask=((sA>0.004)|(sC.max(2)>1.0)|(E>0))&(yy>=YC-4)
mp=D+'masks/plate_rev01_mask.png'
if STAGE=='mask':
    Image.fromarray((mask*255).astype(np.uint8)).save(mp)
    print('mask pixels',int(mask.sum()),'sha256',hashlib.sha256(open(mp,'rb').read()).hexdigest())
    print('plate sha256',hashlib.sha256(open(PLATE,'rb').read()).hexdigest()); sys.exit()
declared=np.asarray(Image.open(mp))>0
print('declared mask sha256',hashlib.sha256(open(mp,'rb').read()).hexdigest(),'same as recomputed',bool((declared==mask).all()))
Lp=P.mean(2)
def blur2(a,r):
    for _ in range(2): a=hbox(vbox(a,r),r)
    return a
seam=np.clip(Lp/(blur2(Lp,6)+1e-6),0.35,1.0)            # tile seams and dry spots break the reflection
fade=np.clip(1-(yy-YC)/420,0.5,1.0)
aR=np.clip(sA*0.92*fade*seam,0,1)
col=np.where(sA[...,None]>1e-4,sP/np.maximum(sA[...,None],1e-4),0)*0.80
mix=P*0.15+col*0.85
P1=P*(1-aR[...,None])+mix*aR[...,None]
cR=np.clip(sC*0.60*fade[...,None]*seam[...,None],0,255)
P2=255-(255-P1)*(255-cR)/255
P3=P2*(1-0.62*E[...,None])
out=np.where(declared[...,None],np.round(np.clip(P3,0,255)),P).astype(np.uint8)
op=D+'gen/EP01_Generator_Charge_KF01_Plate_Rev01_Contact_Reflection_DRAFT_1920x1080.png'
Image.fromarray(out).save(op)
print('revision sha256',hashlib.sha256(open(op,'rb').read()).hexdigest())
