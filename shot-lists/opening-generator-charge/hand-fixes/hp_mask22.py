import numpy as np, hashlib, sys
from PIL import Image
D=sys.argv[1]
a=np.asarray(Image.open(D+'/src.png').convert('RGB')).astype(float); H,W,_=a.shape
R,G,B=a[...,0],a[...,1],a[...,2]; L=a.mean(2); sat=a.max(2)-a.min(2)
skin=(R>G+18)&(G>B+5)&(R>90)
gold=(R>150)&(G>110)&(B<90)&(R-B>80)
grey=(L>100)&(sat<45)
def ynew(x): return 323-0.0010*(x-510)**2
# r2: the strip's ends reach the jacket collars' ink edges, which are dark and harmless to cover with the shirt's black
def lb(y): return 446+(y-310)*0.25
def rb(y): return 578.5-(y-310)*0.25
mask=np.zeros((H,W),bool)
for x in range(440,592):
    rows=[y for y in range(300,348) if skin[y,x] and lb(y)<=x<=rb(y)]
    if len(rows)<3: continue
    bot=max(rows)+4
    for y in range(int(np.floor(ynew(x)))-1,bot+1):
        if not (lb(y)<=x<=rb(y)): continue
        if grey[y,x]: continue
        if gold[y,x] and (x<470 or x>555): continue          # the chain's two ends; stray gold specks in the strip are covered
        mask[y,x]=True
out=D+'/mask-high-power-collar-b22.png'
Image.fromarray((mask*255).astype(np.uint8)).save(out)
print('mask r2 px',int(mask.sum()),'sha256',hashlib.sha256(open(out,'rb').read()).hexdigest())
ys,xs=np.where(mask); print('bbox y',ys.min(),ys.max(),'x',xs.min(),xs.max())
vis=a.copy(); vis[mask]=vis[mask]*0.4+np.array([255,0,255])*0.6
Image.fromarray(vis.astype(np.uint8)).crop((420,280,620,370)).resize((1000,450),Image.NEAREST).save(D+'/mask_vis.png')
