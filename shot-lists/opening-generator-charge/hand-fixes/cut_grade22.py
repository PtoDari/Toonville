import numpy as np, hashlib, sys
from PIL import Image
D=sys.argv[1]
im=np.asarray(Image.open(D+'/element_fix1.png').convert('RGB')).astype(float); H,W,_=im.shape
bg=np.load(D+'/bg_flood.npy'); fig=~bg
k=np.array([1.5,172.6,60.9])
def dil(m,n):
    for _ in range(n):
        d=m.copy(); d[1:,:]|=m[:-1,:]; d[:-1,:]|=m[1:,:]; d[:,1:]|=m[:,:-1]; d[:,:-1]|=m[:,1:]; m=d
    return m
# 1. cut-out: unmix the edge band from the flat green
band=fig&dil(bg,3)
alpha=fig.astype(float); rgb=im.copy()
ys,xs=np.where(band)
p=im[ys,xs]; c=np.broadcast_to(k,p.shape)
# pixel = a*fg + (1-a)*k ; estimate a from the green excess against the figure's own neighbours
G_ex=(p[:,1]-np.maximum(p[:,0],p[:,2]))            # green dominance
t=np.clip((G_ex-10)/(k[1]-max(k[0],k[2])-10),0,1)   # share of green in the pixel
a=1-t
fg=(p-t[:,None]*k)/np.maximum(a[:,None],1e-3)
fg=np.clip(fg,0,255)
alpha[ys,xs]=a; rgb[ys,xs]=np.where(a[:,None]>0.02,fg,0)
# despill: no green may stay greener than red and blue anywhere on him
g=rgb[...,1]; lim=np.maximum(rgb[...,0],rgb[...,2])
spill=fig&(g>lim+6)
rgb[...,1]=np.where(spill,lim+6,g)
print('despilled px',int(spill.sum()))
cut=np.dstack([rgb,alpha*255]); cut[bg&~band]=0
Image.fromarray(np.round(np.clip(cut,0,255)).astype(np.uint8),'RGBA').save(D+'/element_cut.png')
print('cut sha256',hashlib.sha256(open(D+'/element_cut.png','rb').read()).hexdigest())
# 2. grade to the plate's light, the same recipe as beat 21's element, rescaled to this figure's size
A=alpha; fig2=A>0.5
L=rgb.mean(2); mx=rgb.max(2); mn=rgb.min(2); R,G,B=rgb[...,0],rgb[...,1],rgb[...,2]
ink=L<38
blue=fig2&~ink&(B>R+15)&(B>G)&(L<170)
jb=np.array([59,97,148.0]); ratio=jb/jb.mean()
v=np.clip((R-G*0.70)/55,0,1)*blue
neutral=L[...,None]*ratio[None,None,:]
rgb=np.where(v[...,None]>0, rgb*(1-v[...,None])+neutral*v[...,None], rgb)
jk=fig2&~ink&(L>120)&~((B-R)>35)&(mx-mn>12)
skinlike=(R>G+25)&(G>B+5)&(L<170)
goldlike=(G-B>30)&(R>B+40)&(R-G<45)
jk&=~skinlike&~goldlike
gL=rgb.mean(2)
rgb[jk]=np.stack([gL[jk]*0.985,gL[jk]*1.0,gL[jk]*1.025],1)
f=np.array([0.60,0.51,0.64]); base=rgb*f
def box1(a,r,axis):
    a=np.moveaxis(a,axis,0); n=a.shape[0]
    c=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(a,0)],0)
    i=np.arange(n); lo=np.clip(i-r,0,n); hi=np.clip(i+r+1,0,n)
    return np.moveaxis((c[hi]-c[lo])/(hi-lo).reshape((-1,)+(1,)*(a.ndim-1)),0,axis)
def blur(a,r):
    a=a.astype(float)
    for _ in range(3): a=box1(box1(a,r,0),r,1)
    return a
sa=blur(fig2,5); gy,gx=np.gradient(sa); nn=np.hypot(gx,gy)+1e-9
nx,ny=-gx/nn,-gy/nn
dist=np.full((H,W),99,np.int16); cur=fig2.copy()
for d in range(1,30):
    e=cur.copy(); e[1:,:]&=cur[:-1,:]; e[:-1,:]&=cur[1:,:]; e[:,1:]&=cur[:,:-1]; e[:,:-1]&=cur[:,1:]
    dist[cur&~e]=d; cur=e
yy=np.arange(H)[:,None]*np.ones((1,W))
amber=np.array([248,147,43.0])/255
dirA=nx*0.85-ny*0.45
height=np.clip((1233-yy)/619,0.25,1.0)
bandA=(dist<=17)&~ink&fig2&(dirA>0.30)
wA=np.clip((dirA-0.30)/0.06,0,1)*bandA*height
rimA=np.clip(rgb*amber*1.35,0,255)
violet=np.array([102,88,251.0])/255
dirV=-nx*0.85+ny*0.35
low=np.clip((yy-649)/172,0,1)
bandV=(dist<=12)&~ink&fig2&(dirV>0.35)
wV=np.clip((dirV-0.35)/0.06,0,1)*bandV*low*0.8
rimV=np.clip(rgb*violet*1.25,0,255)
out=base*(1-wA[...,None])+rimA*wA[...,None]
out=out*(1-wV[...,None])+rimV*wV[...,None]
out=np.where(ink[...,None],rgb*np.array([0.6,0.55,0.7]),out)
res=np.dstack([np.clip(out,0,255),A*255]).round().astype(np.uint8)
res[A<=0]=0
Image.fromarray(res,'RGBA').save(D+'/element_graded.png')
print('graded sha256',hashlib.sha256(open(D+'/element_graded.png','rb').read()).hexdigest())
pl=Image.new('RGBA',(W,H),(48,37,65,255)); pl.alpha_composite(Image.open(D+'/element_graded.png'))
pl.convert('RGB').resize((512,768),Image.LANCZOS).save(D+'/graded_small.png')
pl2=Image.new('RGBA',(W,H),(48,37,65,255)); pl2.alpha_composite(Image.open(D+'/element_cut.png'))
pl2.convert('RGB').crop((150,0,850,700)).save(D+'/cut_edge_dark.png')
