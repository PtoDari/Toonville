import numpy as np, hashlib
from collections import deque
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
im=np.asarray(Image.open(D+'gen/element_fix3.png')).astype(float); H,W,_=im.shape
bg=np.load(D+'masks/cut_bg.npy'); fig=~bg
def box1(a,r,axis):
    a=np.moveaxis(a,axis,0); n=a.shape[0]
    c=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(a,0)],0)
    i=np.arange(n); lo=np.clip(i-r,0,n); hi=np.clip(i+r+1,0,n)
    sh=(hi-lo).reshape((-1,)+(1,)*(a.ndim-1))
    return np.moveaxis((c[hi]-c[lo])/sh,0,axis)
def blur(a,r):
    for _ in range(2): a=box1(box1(a,r,0),r,1)
    return a
w=bg.astype(float)
den=blur(w,7)+1e-6
cbg=np.stack([blur(im[...,i]*w,7) for i in range(3)],2)/den[...,None]
def dil(m,n):
    for _ in range(n):
        d=m.copy(); d[1:,:]|=m[:-1,:]; d[:-1,:]|=m[1:,:]; d[:,1:]|=m[:,:-1]; d[:,:-1]|=m[:,1:]; m=d
    return m
band=fig&dil(bg,3)
k=np.array([6,6,9.0])
alpha=fig.astype(float)
rgb=im.copy()
ys,xs=np.where(band)
p=im[ys,xs]-k; c=cbg[ys,xs]-k
t=np.clip((p*c).sum(1)/((c*c).sum(1)+1e-6),0,1)          # share of background in the pixel
res=np.linalg.norm(p-t[:,None]*c,axis=1)
mix=res<28
a=np.where(mix,1-t,1.0)
alpha[ys,xs]=a
rgb[ys[mix],xs[mix]]=k
# enclosed pockets: background-coloured pixels the flood couldn't reach
G,R,B=im[...,1],im[...,0],im[...,2]
greenish=fig&(G>R+45)&(G>B+30)
print('greenish px inside figure', int(greenish.sum()))
out=np.dstack([np.clip(rgb,0,255),alpha*255]).round().astype(np.uint8)
out[bg]=0
Image.fromarray(out,'RGBA').save(D+'gen/element_cut.png')
print('cut sha', hashlib.sha256(open(D+'gen/element_cut.png','rb').read()).hexdigest())
# preview edges on mid grey and on the plate's dark violet
for name,col in (('grey',(128,128,128)),('dark',(30,22,60))):
    base=Image.new('RGBA',(W,H),col+(255,)); base.alpha_composite(Image.open(D+'gen/element_cut.png'))
    base.convert('RGB').save(D+f'gen/cut_on_{name}.png')
Image.open(D+'gen/cut_on_dark.png').crop((1300,400,1750,900)).save(D+'gen/cut_edge_dark.png')
Image.open(D+'gen/cut_on_grey.png').resize((448,600),Image.LANCZOS).save(D+'gen/cut_on_grey_small.png')
