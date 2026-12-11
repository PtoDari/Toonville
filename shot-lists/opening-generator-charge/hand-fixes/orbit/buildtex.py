# Build the new wall texture (canvas = frame-1 coords, 2x supersampled):
# left of the pipes: the Toriyama memorial from the approved plate on its violet painted wall;
# right of the pipes: orange-lit peeling concrete like the plate's wall.
import cv2,numpy as np,sys
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/'
P=cv2.imread('/home/user/toonville-prototypes/locations/midtown/midtown-generator-mural-night-16x9.png')
S=2
def quilt(h,w,patches,step,seed):
    """Violet painted wall: random overlapping copies of the memorial's own background, soft-blended."""
    r=np.random.default_rng(seed)
    acc=np.zeros((h,w,3),np.float32); wt=np.zeros((h,w,1),np.float32)
    for y in range(-step,h,step):
        for x in range(-step,w,step):
            p=patches[r.integers(len(patches))]
            if r.random()<0.5: p=p[:,::-1]
            ph,pw=p.shape[:2]
            yy,xx=np.mgrid[0:ph,0:pw].astype(np.float32)
            a=np.exp(-(((xx-pw/2)/(pw*0.32))**2+((yy-ph/2)/(ph*0.32))**2))[...,None]
            oy=y+int(r.integers(-step//3,step//3+1)); ox=x+int(r.integers(-step//3,step//3+1))
            y0,x0=max(oy,0),max(ox,0); y1,x1=min(oy+ph,h),min(ox+pw,w)
            if y1<=y0 or x1<=x0: continue
            acc[y0:y1,x0:x1]+=p[y0-oy:y1-oy,x0-ox:x1-ox]*a[y0-oy:y1-oy,x0-ox:x1-ox]
            wt[y0:y1,x0:x1]+=a[y0-oy:y1-oy,x0-ox:x1-ox]
    out=acc/np.maximum(wt,1e-6)
    # restore crispness lost in blending: add back high-frequency detail from a random patch layer
    return np.clip(out,0,255).astype(np.uint8)
def violet(h,w,seed):
    r=np.random.default_rng(seed)
    def noise(sc,s):
        n=r.normal(0,1,(h//sc+3,w//sc+3)).astype(np.float32)
        return cv2.resize(cv2.GaussianBlur(n,(0,0),s),(w,h),interpolation=cv2.INTER_CUBIC)
    base=np.array([72,18,42],np.float32)
    img=base+noise(30*S,1.5)[...,None]*np.array([14,4,8],np.float32)+noise(4*S,1)[...,None]*np.array([6,2,4],np.float32)
    # glitter
    n=int(h*w*0.02); ys=r.integers(0,h,n); xs=r.integers(0,w,n)
    k=r.random(n)
    cols=np.array([[110,40,80],[140,55,110],[170,70,150],[120,30,170],[160,90,70]],np.float32)
    img[ys,xs]=img[ys,xs]*0.4+cols[r.choice(5,n,p=[.4,.25,.15,.12,.08])]*0.6
    # drips from the top, lighter and fading downward, bulb at the end
    dcol=np.array([[130,50,105],[170,60,150],[150,45,120],[190,150,60],[120,40,90]],np.float32)
    for _ in range(0):
        x=int(r.integers(0,w)); y0=int(r.integers(-h//3,int(h*0.8))); L=int(r.integers(30*S,170*S)); wd=int(r.integers(2,5))*S//2+1
        c=dcol[r.choice(5,p=[.35,.2,.25,.06,.14])]
        y1=min(h,y0+L); yc=max(0,y0)
        if y1<=yc or x+wd>=w: continue
        t=((np.arange(yc,y1)-y0)/L)[:,None,None]
        a=0.75*(1-0.6*t)
        img[yc:y1,x:x+wd]=img[yc:y1,x:x+wd]*(1-a)+c*a
        img[yc:y1,x+wd:x+wd+1]=img[yc:y1,x+wd:x+wd+1]*0.7
        if y1<h: cv2.circle(img,(x+wd//2,y1),wd//2+1,tuple(float(v) for v in (c*0.45+base*0.55)),-1)
    img=cv2.GaussianBlur(img,(3,3),0)
    return np.clip(img,0,255).astype(np.uint8)
def concrete(h,w,seed):
    r=np.random.default_rng(seed)
    def noise(sc,s):
        n=r.normal(0,1,(h//sc+3,w//sc+3)).astype(np.float32)
        return cv2.resize(cv2.GaussianBlur(n,(0,0),s),(w,h),interpolation=cv2.INTER_CUBIC)
    n=noise(24*S,1.0)*0.75+noise(6*S,1.0)*0.35+noise(2*S,0.8)*0.12
    paint=(n>0.15).astype(np.uint8)
    base=np.array([78,52,92],np.float32); pc=np.array([60,98,184],np.float32)
    tone=noise(40*S,1.5)[...,None]
    img=np.where(paint[...,None]>0,pc+tone*np.array([14,20,30],np.float32),base+tone*np.array([10,8,12],np.float32))
    sp=r.random((h,w))<0.004; img[sp&(paint>0)]=(45,50,90)
    edge=cv2.morphologyEx(paint,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0
    img[edge]=(38,26,40)
    # rust streaks
    for _ in range(int(w*0.01)):
        x=int(r.integers(0,w)); y0=int(r.integers(0,h)); L=int(r.integers(30*S,120*S))
        img[y0:y0+L,x:x+2]=img[y0:y0+L,x:x+2]*0.6+np.array([40,30,50],np.float32)*0.4
    # panel seams
    for x in range(int(r.integers(0,150*S)),w,150*S):
        img[:,x:x+2*S]=(34,24,38); img[:,x+2*S:x+3*S]=img[:,x+2*S:x+3*S]*1.15
    for y in range(int(r.integers(0,110*S)),h,110*S):
        img[y:y+2*S]=(34,24,38); img[y+2*S:y+3*S]=img[y+2*S:y+3*S]*1.15
    # specks
    n2=int(h*w*0.0006); ys=r.integers(0,h,n2); xs=r.integers(0,w,n2)
    img[ys,xs]=(30,22,32)
    img=cv2.GaussianBlur(img,(3,3),0)
    return np.clip(img,0,255).astype(np.uint8)
def platewall(h,w,seed):
    r=np.random.default_rng(seed)
    src=P[250:425,1172:1450].astype(np.float32)
    lo=cv2.GaussianBlur(src,(0,0),25)
    mean=src.reshape(-1,3).mean(0)
    det=src/np.maximum(lo,1)*mean
    det=cv2.resize(det,None,fx=1.0*S,fy=1.0*S,interpolation=cv2.INTER_CUBIC)
    qh,qw=int(det.shape[0]*0.82),int(det.shape[1]*0.82); ov=int(40*S)
    acc=np.zeros((h+3*qh,w+4*qw,3),np.float32); wt=np.zeros((h+3*qh,w+4*qw),np.float32)
    rx=np.minimum(np.arange(qw),np.arange(qw)[::-1]); ry=np.minimum(np.arange(qh),np.arange(qh)[::-1])
    win=np.clip(np.minimum(rx[None,:],ry[:,None])/ov,0.02,1).astype(np.float32)
    y=0
    while y<h+qh:
        x=-int(r.integers(0,qw))
        while x<w+qw:
            oy=int(r.integers(0,det.shape[0]-qh+1)); ox=int(r.integers(0,det.shape[1]-qw+1))
            q=det[oy:oy+qh,ox:ox+qw]
            acc[y:y+qh,x+qw:x+2*qw]+=q*win[...,None]; wt[y:y+qh,x+qw:x+2*qw]+=win
            x+=qw-ov
        y+=qh-ov
    out=acc[qh//2:qh//2+h,qw:qw+w]/np.maximum(wt[qh//2:qh//2+h,qw:qw+w],1e-3)[...,None]
    return np.clip(out,0,255).astype(np.uint8)
def calmwall(h,w,seed):
    """Plain painted concrete right of the pipes: soft mottling only, no streaks or seams."""
    r=np.random.default_rng(seed)
    def noise(sc,s):
        n=r.normal(0,1,(h//sc+3,w//sc+3)).astype(np.float32)
        return cv2.resize(cv2.GaussianBlur(n,(0,0),s),(w,h),interpolation=cv2.INTER_CUBIC)
    base=P[250:425,1172:1450].reshape(-1,3).astype(np.float32).mean(0)
    img=base+noise(60*S,1.5)[...,None]*base*0.06+noise(12*S,1.2)[...,None]*base*0.035+noise(3*S,0.8)[...,None]*base*0.015
    return np.clip(cv2.GaussianBlur(img,(3,3),0),0,255).astype(np.uint8)
def memorial():
    mx0,mx1,my0,my1=545,1060,0,590
    M=P[my0:my1,mx0:mx1].copy(); h,w=M.shape[:2]
    yy,xx=np.mgrid[0:h,0:w]; X=xx+mx0; Y=yy+my0
    occ=(Y<262-(X-545)*0.80)|(X>=1050)|((X>=975)&(Y>=330))|((X>=752)&(Y>=505))
    occ=cv2.dilate(occ.astype(np.uint8),np.ones((5,5),np.uint8))>0
    return M,occ
def bg_patches():
    ps=[P[2:115,950:1048],P[380:520,548:598],P[0:60,800:950]]
    return ps
if __name__=='__main__':
    which=sys.argv[1]
    if which=='A':
        OX,OY,CW,CH=1500,500,4100,960; xpipe0,xpipe1=712,792; mem=(0,350,385)
    else:
        OX,OY,CW,CH=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); xpipe0,xpipe1=int(sys.argv[6]),int(sys.argv[7]); mem=tuple(map(int,sys.argv[8:11]))
    tex=np.zeros((CH*S,CW*S,3),np.uint8)
    xL1=(xpipe0+OX)*S; xR0=(xpipe1+OX)*S
    ps=[cv2.resize(p,None,fx=0.68*S,fy=0.68*S,interpolation=cv2.INTER_CUBIC) for p in bg_patches()]
    tex[:,:xL1]=violet(CH*S,xL1,3)
    M,occ=memorial(); h,w=M.shape[:2]
    cx0,cx1,cy1=mem; sc=(cx1-cx0)/w; cy0=cy1-h*sc
    sz=(int(round((cx1-cx0)*S)),int(round(h*sc*S)))
    Ms=cv2.resize(M,sz,interpolation=cv2.INTER_CUBIC)
    occs=cv2.resize(occ.astype(np.uint8),sz,interpolation=cv2.INTER_NEAREST)
    tx,ty=int((cx0+OX)*S),int((cy0+OY)*S)
    a=np.ones(Ms.shape[:2],np.float32); a[occs>0]=0
    a=cv2.GaussianBlur(a,(0,0),6*S)
    a=np.minimum(a,(cv2.GaussianBlur((occs==0).astype(np.float32),(0,0),2*S)))
    fe=int(16*S); ramp=np.minimum(np.arange(Ms.shape[1])[None,:],np.arange(Ms.shape[1])[::-1][None,:])
    rampy=np.minimum(np.arange(Ms.shape[0])[:,None],np.arange(Ms.shape[0])[::-1][:,None])
    a=a*np.clip(np.minimum(ramp,rampy)/fe,0,1)
    py=np.arange(Ms.shape[0])/sc/S; px=np.arange(Ms.shape[1])/sc/S
    a=a*np.clip((540-py)/45,0,1)[:,None]*np.clip(px/40,0,1)[None,:]
    a=a[...,None]
    y0c=max(ty,0); roi=tex[y0c:ty+Ms.shape[0],tx:tx+Ms.shape[1]].astype(np.float32)
    sub=Ms[y0c-ty:]; asub=a[y0c-ty:]
    tex[y0c:ty+Ms.shape[0],tx:tx+Ms.shape[1]]=(sub*asub+roi*(1-asub)).astype(np.uint8)
    tex[:,xR0:]=calmwall(CH*S,CW*S-xR0,5)
    tex[:,xL1:xR0]=(40,25,30)
    out=D+'mural/tex/tex%s.png'%which
    cv2.imwrite(out,tex)
    cv2.imwrite(D+'mural/tex/tex%s_small.png'%which,cv2.resize(tex[max(0,(OY-100)*S):,max(0,(OX-300)*S):(OX+1600)*S],None,fx=0.25,fy=0.25))
    print('ok',tex.shape,'mem canvas',cx0,cx1,round(cy0,1),cy1)
