# Non-generative paint-out on the K01 draft: every change stays inside Ozzy's figure.
import sys
from PIL import Image, ImageDraw
import numpy as np
src, out = sys.argv[1], sys.argv[2]
im=np.asarray(Image.open(src).convert('RGB')).astype(float)
H,W,_=im.shape
def harmonic(img, m):
    ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min()-2,ys.max()+3,xs.min()-2,xs.max()+3
    sub=img[y0:y1,x0:x1].copy(); sm=m[y0:y1,x0:x1]
    sub[sm]=sub[~sm].mean(axis=0)
    for _ in range(4000):
        avg=(np.roll(sub,1,0)+np.roll(sub,-1,0)+np.roll(sub,1,1)+np.roll(sub,-1,1))/4
        sub[sm]=avg[sm]
    img[y0:y1,x0:x1]=sub
def maskof(shape_fn):
    mk=Image.new('L',(W,H),0); shape_fn(ImageDraw.Draw(mk)); return np.asarray(mk)>0
res=im.copy()
# 1. New Era flag on the right side of the mask (it belongs on the left side, turned away here): fill with the mask's navy
m_flag=maskof(lambda d:d.ellipse([453.5,432.5,468.5,447.5],fill=255)); harmonic(res,m_flag)
# 2. "$" on the back of the left hand (it belongs on the thumb-index web, not visible here): fill with skin
m_dol=maskof(lambda d:d.rectangle([568,675,579,689],fill=255)); harmonic(res,m_dol)
# 3. Raised chip on the outside of the left wrist (it's flush inside the wrist, turned away here):
#    extend the ribbed cuff over it, end the cuff on a line across the forearm, skin below
m_chip=maskof(lambda d:d.ellipse([549.9,655.5,568.9,674.5],fill=255))
yy,xx=np.mgrid[0:H,0:W]
# cuff end line from (551,671) to (569,658); cuff side is above/left of it
side=(xx-551)*(658-671)-(yy-671)*(569-551)   # >0 on the upper-left side
cuff=m_chip&(side>0); skin=m_chip&(side<=0)
dy,dx=-7,-13
res[cuff]=im[np.nonzero(cuff)[0]+dy, np.nonzero(cuff)[1]+dx]
skin_mid=np.array([0xBB,0x5E,0x3C]); skin_sh=np.array([0x77,0x44,0x32])
for (y,x) in zip(*np.nonzero(skin)):
    res[y,x]=skin_sh if x<559 else skin_mid
# outline: skin pixels touching cuff pixels get the ink colour
ink=np.array([0x21,0x16,0x19])
edge=skin&(np.roll(cuff,1,0)|np.roll(cuff,-1,0)|np.roll(cuff,1,1)|np.roll(cuff,-1,1))
res[edge]=ink
allm=m_flag|m_dol|m_chip
Image.fromarray(np.clip(res.round(),0,255).astype('uint8')).save(out)
Image.fromarray((allm*255).astype('uint8')).save(out.replace('.png','_mask.png'))
print('edit mask px',allm.sum())
