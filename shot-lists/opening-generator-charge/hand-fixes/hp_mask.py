import numpy as np, hashlib
from collections import deque
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
im=np.asarray(Image.open(D+'gen/element_fix2.png')).astype(int)
H,W,_=im.shape
R,G,B=im[...,0],im[...,1],im[...,2]; L=im.mean(2); sat=im.max(2)-im.min(2)
Y=np.arange(H)[:,None]; X=np.arange(W)[None,:]
gold=(R>120)&(G-B>40)&(R-G<40)&(Y>480)&(Y<660)&(X>800)&(X<1000)
# keep only large connected pieces (the chain itself)
lab=np.zeros((H,W),int); keep=np.zeros((H,W),bool); n=0
for y,x in zip(*np.where(gold)):
    if lab[y,x]: continue
    n+=1; q=deque([(x,y)]); lab[y,x]=n; pts=[]
    while q:
        a,b=q.popleft(); pts.append((a,b))
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                A,Bb=a+dx,b+dy
                if gold[Bb,A] and not lab[Bb,A]: lab[Bb,A]=n; q.append((A,Bb))
    if len(pts)>=6:
        for a,b in pts: keep[b,a]=True
def dil(m,k):
    for _ in range(k):
        d=m.copy(); d[1:,:]|=m[:-1,:]; d[:-1,:]|=m[1:,:]; d[:,1:]|=m[:,:-1]; d[:,:-1]|=m[:,1:]; m=d
    return m
chain=dil(keep,3)
shirt=(L<58)&(sat<22)
jacket=((L>135)&(sat<40))|(B>R+60)
def collar(x): return 556-0.00194*(x-905)**2
auth=np.zeros((H,W),bool)
bots={}
for x in range(830,997):
    top=int(np.floor(collar(x)))-2
    y=top
    while y<612:
        if all(shirt[y+k,x] for k in range(4)): break
        y+=1
    if 612>y>top:
        z=y
        while z<y+8 and L[z,x]>=33: z+=1      # step onto the old neckline's ink line
        while z<y+12 and L[z,x]<33: z+=1      # and past it, so it is covered too
        bots[x]=z
# a column stopped early by a dark tattoo stroke takes the median of its neighbours
xs=sorted(bots)
for x in range(xs[0],xs[-1]+1):
    nb=[bots[k] for k in range(x-3,x+4) if k in bots]
    b=int(np.median(nb))
    top=int(np.floor(collar(x)))-2
    auth[top:max(b,bots.get(x,0))+2,x]=True
# the old collar band line, about 13 px under the old neckline, moves up with the collar, so it's covered here
for x in range(846,969):
    b=bots.get(x)
    if b is None: continue
    for y in range(b+6,b+20):
        if L[y,x]<30 and not chain[y,x]: auth[y-1:y+2,x]=True
auth&=~chain; auth&=~jacket
# keep the jacket's own ink edges: dark pixels hugging the jacket stay
auth&=~(dil(jacket,4)&(L<30))
# nothing left of the chain's left strand: that's the lapel's ink edge, not the neckline
for y in range(530,615):
    cxs=np.where(chain[y,815:875])[0]
    if len(cxs): auth[y,:815+cxs.min()]=False
# drop isolated specks (anything under 40 px that isn't part of the collar fill)
seen=np.zeros((H,W),bool)
for y,x in zip(*np.where(auth)):
    if seen[y,x]: continue
    q=deque([(x,y)]); seen[y,x]=True; pts=[]
    while q:
        a,b=q.popleft(); pts.append((a,b))
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            A,Bb=a+dx,b+dy
            if auth[Bb,A] and not seen[Bb,A]: seen[Bb,A]=True; q.append((A,Bb))
    if len(pts)<40:
        for a,b in pts: auth[b,a]=False
np.save(D+'masks/chain_protect.npy',chain)
Image.fromarray((auth*255).astype(np.uint8)).save(D+'masks/auth_high_power_collar_r3.png')
print('chain pieces kept', int(keep.sum()),'auth pixels',int(auth.sum()))
print('sha256',hashlib.sha256(open(D+'masks/auth_high_power_collar_r3.png','rb').read()).hexdigest())
vis=(im*0.5).astype(np.uint8); vis[auth]=[60,200,255]; vis[chain]=[255,60,60]
Image.fromarray(vis[500:660,800:1000]).resize((800,640),Image.NEAREST).save(D+'masks/hp_vis.png')
