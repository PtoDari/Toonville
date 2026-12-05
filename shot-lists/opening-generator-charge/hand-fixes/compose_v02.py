import numpy as np, hashlib, json, sys
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
PLATE=D+'gen/EP01_Generator_Charge_KF01_Plate_Rev01_Contact_Reflection_DRAFT_1920x1080.png'
FEET_Y,CX,HORIZON=880,1330,700
el=np.asarray(Image.open(D+'gen/element_graded.png')).astype(float)
rgb=el[...,:3]; A=el[...,3]/255; H,W=A.shape
fig=A>0.5
ck=np.load(D+'masks/crackle_fit.npy').astype(float)
# trim the spiky arcs around his head
ck[0:430,760:1120]=0
# silhouette distance, for the arcs that cross in front of him
dist=np.full((H,W),99,np.int16); cur=fig.copy()
for d in range(1,70):
    e=cur.copy(); e[1:,:]&=cur[:-1,:]; e[:-1,:]&=cur[1:,:]; e[:,1:]&=cur[:,:-1]; e[:,:-1]&=cur[:,1:]
    dist[cur&~e]=d; cur=e
yy,xx=np.mgrid[0:H,0:W]
front_zone=(((yy<900)&((xx<480)|(xx>1320)))|(yy>1700))
front=ck*((fig&(dist<=60)&front_zone)[...,None])
back=ck
# the crackle's light on him, added inside his mask only
lum=ck.max(2)/255
def box1(a,r,axis):
    a=np.moveaxis(a,axis,0); n=a.shape[0]
    c=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(a,0)],0)
    i=np.arange(n); lo=np.clip(i-r,0,n); hi=np.clip(i+r+1,0,n)
    return np.moveaxis((c[hi]-c[lo])/(hi-lo).reshape((-1,)+(1,)*(a.ndim-1)),0,axis)
def blur(a,r):
    for _ in range(3): a=box1(box1(a,r,0),r,1)
    return a
lumF=front.max(2)/255                         # arcs in front light his front, close to them
lumB=lum*(~fig)                                # arcs behind him only rim his silhouette
gF=np.clip(blur(lumF,4)/0.35,0,1)**1.5
gB=np.clip(blur(lumB,4)/0.35,0,1)**1.5*(dist<=16)
glow=np.maximum(gF,gB)
ink=rgb.mean(2)<30
# light, not paint: the crackle's colour scaled by the surface's own brightness, only beside an arc
albedo=np.clip(rgb.mean(2)/255*1.6+0.25,0,1)[...,None]
add=np.array([125,249,255.0])*glow[...,None]*albedo*0.45
lit=np.where((fig&~ink)[...,None],np.clip(rgb+add,0,255),rgb)
# scale to his height at his depth: camera ~0.4 m, horizon y~700, posed crown height ~1.82 m
figH=2328-117; target=(FEET_Y-HORIZON)*1.82/0.4; s=target/figH
ew,eh=round(W*s),round(H*s); ox=round(CX-886*s); oy=round(FEET_Y-2328*s)
print('scale',round(s,4),'size',ew,eh,'offset',ox,oy,'height px',round(target))
def rs(a,mode=Image.LANCZOS):
    return np.asarray(Image.fromarray(a.astype(np.float32)).resize((ew,eh),mode)).astype(float)
pm=lit*A[...,None]
Ar=np.clip(rs(A),0,1); Ar[Ar<2/255]=0
pmr=np.stack([np.clip(rs(pm[...,i]),0,255) for i in range(3)],2)
backr=np.stack([np.clip(rs(back[...,i]),0,255) for i in range(3)],2); backr[backr<2]=0
frontr=np.stack([np.clip(rs(front[...,i]),0,255) for i in range(3)],2); frontr[frontr<2]=0
plate=np.asarray(Image.open(PLATE).convert('RGB')).astype(float)
PH,PW,_=plate.shape
mask=np.zeros((PH,PW),bool)
reg=(slice(oy,oy+eh),slice(ox,ox+ew))
mask[reg]=(Ar>0)|(backr.max(2)>0)|(frontr.max(2)>0)
mp=D+'masks/EP01_generator_charge_KF01_V02_mask.png'
Image.fromarray((mask*255).astype(np.uint8)).save(mp)
msha=hashlib.sha256(open(mp,'rb').read()).hexdigest(); print('mask sha (declared before compositing)',msha)
out=plate.copy(); sub=out[reg]
sub=255-(255-sub)*(255-backr)/255                       # crackle behind him, added by its light
sub=pmr+sub*(1-Ar[...,None])                            # Ozzy over it
sub=255-(255-sub)*(255-frontr)/255                      # the arcs that cross in front of him
out[reg]=sub
res=np.where(mask[...,None],np.round(np.clip(out,0,255)),plate).astype(np.uint8)
op=D+'gen/EP01_Generator_Charge_KF01_Ozzy_Charged_V02_DRAFT_1920x1080.png'
Image.fromarray(res).save(op)
print('out sha',hashlib.sha256(open(op,'rb').read()).hexdigest())
