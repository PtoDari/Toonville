import numpy as np, hashlib
from PIL import Image, ImageFilter
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
src='/home/user/toonville-prototypes/characters/ozzy/objects/ozzy-balaclava.jpg'
print('source sha', hashlib.sha256(open(src,'rb').read()).hexdigest())
b=Image.open(src).convert('RGB')
box=(720,192,868,248)
c4=b.crop(box).resize((148*4,56*4),Image.BICUBIC)
L=np.asarray(c4).astype(float).mean(2)
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
A=ss(L,85,135)
A[:, :18]=0; A[:, 566:]=0; A[200:,:]=0; A[:12,:]=0
# smooth the knit-wobbled edges into clean cel edges
Ai=Image.fromarray((A*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))
A2=ss(np.asarray(Ai).astype(float)/255,0.38,0.62)
ys,xs=np.where(A2>0.02); A2=A2[ys.min():ys.max()+1, xs.min():xs.max()+1]
print('stencil 4x size', A2.shape[::-1])
np.save(D+'masks/stencil.npy',A2)
Image.fromarray((A2*255).astype(np.uint8)).save(D+'masks/stencil.png')
