import numpy as np, hashlib
from collections import deque
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
im=np.asarray(Image.open(D+'gen/element_fix3.png')).astype(float); H,W,_=im.shape
L=im.mean(2)
passable=L>58
bg=np.zeros((H,W),bool); q=deque()
for x in range(W):
    for y in (0,H-1):
        if passable[y,x] and not bg[y,x]: bg[y,x]=True; q.append((x,y))
for y in range(H):
    for x in (0,W-1):
        if passable[y,x] and not bg[y,x]: bg[y,x]=True; q.append((x,y))
while q:
    x,y=q.popleft()
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        X,Y=x+dx,y+dy
        if 0<=X<W and 0<=Y<H and passable[Y,X] and not bg[Y,X]: bg[Y,X]=True; q.append((X,Y))
# enclosed pockets of background the edge flood can't reach (gaps between arm and body)
R_,G_,B_=im[...,0],im[...,1],im[...,2]
greenish=(~bg)&(G_>R_+40)&(G_>B_+25)
seen=np.zeros((H,W),bool)
for y,x in zip(*np.where(greenish)):
    if seen[y,x]: continue
    q=deque([(x,y)]); seen[y,x]=True; pts=[]
    while q:
        a,b=q.popleft(); pts.append((a,b))
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            A,Bb=a+dx,b+dy
            if 0<=A<W and 0<=Bb<H and greenish[Bb,A] and not seen[Bb,A]: seen[Bb,A]=True; q.append((A,Bb))
    if len(pts)>=20:
        q=deque(pts)
        for a,b in pts: bg[b,a]=True
        while q:                      # take in the pocket's soft edge too
            a,b=q.popleft()
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                A,Bb=a+dx,b+dy
                if passable[Bb,A] and not bg[Bb,A] and G_[Bb,A]>R_[Bb,A]+15: bg[Bb,A]=True; q.append((A,Bb))
        print('pocket', len(pts), min(p[0] for p in pts), min(p[1] for p in pts))
print('bg px',int(bg.sum()),'fig px',int((~bg).sum()))
np.save(D+'masks/cut_bg.npy',bg)
vis=im.copy(); vis[bg]=[255,0,255]
Image.fromarray(vis.astype(np.uint8)).resize((448,600),Image.NEAREST).save(D+'masks/cut_vis.png')
