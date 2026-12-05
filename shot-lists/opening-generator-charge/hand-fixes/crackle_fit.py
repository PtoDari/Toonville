import numpy as np
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
c=np.asarray(Image.open(D+'gen/crackle_raw.png').convert('RGB')).astype(float)
c=np.clip((c-8)*255/247,0,255)                       # near-black noise cleared to pure black
H,W,_=c.shape
# fit the crackle's figure box to his: arcs bbox x146-1591,y228-2231 -> figure x110-1662,y117-2328
sx=(1662-110+40)/(1591-146); sy=(2328-117+20)/(2231-228)
ox=110-20-146*sx; oy=117-10-228*sy
# inverse map with bilinear sampling
yy,xx=np.mgrid[0:H,0:W].astype(float)
u=(xx-ox)/sx; v=(yy-oy)/sy
x0=np.clip(np.floor(u).astype(int),0,W-2); y0=np.clip(np.floor(v).astype(int),0,H-2); fx=(u-x0)[...,None]; fy=(v-y0)[...,None]
out=(c[y0,x0]*(1-fx)*(1-fy)+c[y0,x0+1]*fx*(1-fy)+c[y0+1,x0]*(1-fx)*fy+c[y0+1,x0+1]*fx*fy)
inside=(u>=0)&(u<W-1)&(v>=0)&(v<H-1); out[~inside]=0
np.save(D+'masks/crackle_fit.npy',out.astype(np.float32))
g=np.asarray(Image.open(D+'gen/element_graded.png')).astype(float)
ov=np.maximum(g[...,:3]*0.5,out)
Image.fromarray(ov.astype(np.uint8)).resize((448,600),Image.LANCZOS).save(D+'gen/crackle_fit_overlay.png')
print('scale',round(sx,3),round(sy,3))
