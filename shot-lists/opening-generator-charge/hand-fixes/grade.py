import numpy as np, hashlib, sys
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
cut=np.asarray(Image.open(D+'gen/element_cut.png')).astype(float)
rgb=cut[...,:3].copy(); A=cut[...,3]/255; H,W,_=rgb.shape
fig=A>0.5
L=rgb.mean(2); mx=rgb.max(2); mn=rgb.min(2); R,G,B=rgb[...,0],rgb[...,1],rgb[...,2]
ink=L<38
# 1. undo the generator's coloured spill so his canon colours come back
#    blue garments (joggers, Cortez): violet/pink cast pulled back to the joggers' own blue
blue=fig&~ink&(B>R+15)&(B>G)&(L<170)
jb=np.array([59,97,148.0]); ratio=jb/jb.mean()
v=np.clip((R-G*0.70)/55,0,1)*blue
neutral=L[...,None]*ratio[None,None,:]
rgb=np.where(v[...,None]>0, rgb*(1-v[...,None])+neutral*v[...,None], rgb)
#    light-grey jacket: yellow/lilac cast pulled back to grey (the royal blue lining is left alone)
jk=fig&~ink&(L>120)&~((B-R)>35)&(mx-mn>12)
skinlike=(R>G+25)&(G>B+5)&(L<170)
jk&=~skinlike
goldlike=(G-B>30)&(R>B+40)&(R-G<45)
jk&=~goldlike
gL=rgb.mean(2)
rgb[jk]=np.stack([gL[jk]*0.985,gL[jk]*1.0,gL[jk]*1.025],1)
# 2. his front is in shade under the plate's light: down and cooler, with the pavement's pink-violet bounce
f=np.array([0.60,0.51,0.64])
base=rgb*f
# 3. silhouette normals and distance from the background
def box1(a,r,axis):
    a=np.moveaxis(a,axis,0); n=a.shape[0]
    c=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(a,0)],0)
    i=np.arange(n); lo=np.clip(i-r,0,n); hi=np.clip(i+r+1,0,n)
    return np.moveaxis((c[hi]-c[lo])/(hi-lo).reshape((-1,)+(1,)*(a.ndim-1)),0,axis)
def blur(a,r):
    a=a.astype(float)
    for _ in range(3): a=box1(box1(a,r,0),r,1)
    return a
sa=blur(fig,7); gy,gx=np.gradient(sa); nn=np.hypot(gx,gy)+1e-9
nx,ny=-gx/nn,-gy/nn          # outward normal (x right, y down)
dist=np.full((H,W),99,np.int16); cur=fig.copy()
for d in range(1,40):
    e=cur.copy(); e[1:,:]&=cur[:-1,:]; e[:-1,:]&=cur[1:,:]; e[:,1:]&=cur[:,:-1]; e[:,:-1]&=cur[:,1:]
    dist[cur&~e]=d; cur=e
yy=np.arange(H)[:,None]*np.ones((1,W))
# 4. amber rim from the lamp behind him, above and to the viewer's right: on his up/right-facing edges
amber=np.array([248,147,43.0])/255
dirA=nx*0.85-ny*0.45
height=np.clip((1900-yy)/900,0.25,1.0)            # the lamp is high, so the rim fades down his legs
bandA=(dist<=24)&~ink&fig&(dirA>0.30)
wA=np.clip((dirA-0.30)/0.06,0,1)*bandA*height
rimA=np.clip(rgb*amber*1.35,0,255)
# 5. violet bounce from the plinth glow and puddles, low behind him on the viewer's left
violet=np.array([102,88,251.0])/255
dirV=-nx*0.85+ny*0.35
low=np.clip((yy-1050)/250,0,1)
bandV=(dist<=18)&~ink&fig&(dirV>0.35)
wV=np.clip((dirV-0.35)/0.06,0,1)*bandV*low*0.8
rimV=np.clip(rgb*violet*1.25,0,255)
out=base*(1-wA[...,None])+rimA*wA[...,None]
out=out*(1-wV[...,None])+rimV*wV[...,None]
out=np.where(ink[...,None],rgb*np.array([0.6,0.55,0.7]),out)
res=np.dstack([np.clip(out,0,255),cut[...,3]]).round().astype(np.uint8)
res[~(cut[...,3]>0)]=0
Image.fromarray(res,'RGBA').save(D+'gen/element_graded.png')
print('graded sha', hashlib.sha256(open(D+'gen/element_graded.png','rb').read()).hexdigest())
pl=Image.new('RGBA',(W,H),(48,37,65,255)); pl.alpha_composite(Image.open(D+'gen/element_graded.png'))
pl.convert('RGB').resize((448,600),Image.LANCZOS).save(D+'gen/graded_small.png')
pl.convert('RGB').crop((560,60,1700,1100)).resize((570,520),Image.LANCZOS).save(D+'gen/graded_upper.png')
