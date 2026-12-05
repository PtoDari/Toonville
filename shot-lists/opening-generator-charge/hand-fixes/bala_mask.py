import sys, numpy as np
from collections import deque
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
im=np.asarray(Image.open(D+'gen/element_fix1.png')).astype(int)
H,W,_=im.shape
R,G,B=im[...,0],im[...,1],im[...,2]
L=im.mean(2)
x0,x1,y0,y1=795,1075,105,545
thr=float(sys.argv[1]) if len(sys.argv)>1 else 17
passable=(L>=thr)&(L<125)&~((G-R>25)&(G-B>15))
def flood(seeds,ok):
    m=np.zeros((H,W),bool); q=deque()
    for s in seeds:
        if ok[s[1],s[0]]: m[s[1],s[0]]=True; q.append(s)
    while q:
        x,y=q.popleft()
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            X,Y=x+dx,y+dy
            if x0<=X<x1 and y0<=Y<y1 and not m[Y,X] and ok[Y,X]:
                m[Y,X]=True; q.append((X,Y))
    return m
fab=flood([(900,180),(880,400),(930,470),(870,520),(980,500)],passable)
eye=flood([(900,280)],passable)
print('fabric',fab.sum(),'eye',eye.sum(),'overlap',(fab&eye).sum())
vis=(im*0.35).astype(np.uint8)
vis[fab]=[60,120,255]; vis[eye]=[255,120,60]
Image.fromarray(vis[y0:y1,x0:x1]).resize(((x1-x0)*2,(y1-y0)*2),Image.NEAREST).save(D+'masks/fab_vis.png')
np.save(D+'masks/fab_raw.npy',fab); np.save(D+'masks/eye_raw.npy',eye)
