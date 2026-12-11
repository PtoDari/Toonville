# Segment B (f047-f070): same wall, mapped with the SIFT-chained homographies from f046 (MB_L; R derived from L).
import cv2,numpy as np,json,sys,os
sys.path.insert(0,'/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/tools')
from genmask import segc
from genB import genB
import gcut
GC={}
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/'
S,OX,OY=2,1500,500
TEX=cv2.GaussianBlur(cv2.imread(D+'mural/tex/texA.png'),(3,3),0)
MA=json.load(open(D+'mural/MA.json')); MBL=json.load(open(D+'mural/MB_L.json'))
_L46=np.array(MA['L']['46']); _R46=np.array(MA['R']['46'])
def HB(side,f):
    if f<=46: return np.array(MA[side][str(f)])
    L=np.array(MBL[str(f)])
    return L if side=='L' else L@np.linalg.inv(_L46)@_R46
def fgmaskB(g,a):
    I=a.astype(np.int32); B,R=I[...,0],I[...,2]; V=I.max(2)
    seg=cv2.imread(D+'mural/segc/m_%03d.png'%g,0)>40
    crk=(B>R+15)&(V>110)
    m=cv2.dilate((seg|crk).astype(np.uint8),np.ones((21,21),np.uint8))>0
    gm=cv2.dilate((genB(g)>0.5).astype(np.uint8),np.ones((9,9),np.uint8))>0
    return m|gm
def bgwall(f,side='L',rad=30,step=2,lo=47,hi=70):
    Mf=HB(side,f); stack=[]
    for g in range(max(lo,f-rad),min(hi,f+rad)+1,step):
        if g==f: continue
        a=cv2.imread(D+'handfix/src/f_%03d.png'%g)
        W=Mf@np.linalg.inv(HB(side,g))
        w=cv2.warpPerspective(a,W,(1280,720),flags=cv2.INTER_LINEAR,borderValue=(0,0,0)).astype(np.float32)
        v=cv2.warpPerspective(np.ones((720,1280),np.uint8),W,(1280,720),flags=cv2.INTER_NEAREST)>0
        m=cv2.warpPerspective(fgmaskB(g,a).astype(np.uint8),W,(1280,720),flags=cv2.INTER_NEAREST)>0
        w[~v|m]=np.nan; stack.append(w)
    S_=np.stack(stack); med=np.nanmedian(S_,0); cnt=np.isfinite(S_[...,0]).sum(0)
    return med,cnt
Sc=np.array([[S,0,S*OX],[0,S,S*OY],[0,0,1]],np.float64)
INS=float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].startswith('i') is False and '.' in sys.argv[1] else 6.0
def bann(x): return 412.0+0.006*x
def topl(x): return 0.0053*x-25.7
CORN=np.array([-290.0,-27.0]); LDIR=np.array([-0.41,0.91])
XA,XS0,XB=704,667,797
def cpoly(pts):
    th,tw=TEX.shape[:2]; m=np.zeros((th,tw),np.uint8)
    cv2.fillPoly(m,[np.int32([[(x+OX)*S,(y+OY)*S] for x,y in pts])],255); return m
def regionL(ins):
    xs=np.linspace(-700,XA,60)
    # left edge: x = cx + LDIR.x/LDIR.y*(y-cy) ; inset to the right
    def lx(y): return CORN[0]+LDIR[0]/LDIR[1]*(y-CORN[1])+ins
    cx=CORN[0]+ins
    top=[(x,topl(x)+ins) for x in np.linspace(cx,XA,40)]
    bot=[(x,bann(x)) for x in np.linspace(XA,lx(bann(lx(400))),40)]
    ys=np.linspace(bann(lx(400)),topl(cx)+ins,20)
    left=[(lx(y),y) for y in ys]
    return cpoly(top+bot+left)
def regionR():
    xs=np.linspace(XB,2600,40)
    return cpoly([(x,-500) for x in xs]+[(x,bann(x)) for x in xs[::-1]])
def bandmask():
    th,tw=TEX.shape[:2]; m=np.zeros((th,tw),np.float32)
    x0,x1=(XS0+OX)*S,(XA+OX)*S; m[:,x0:x1]=1
    return cv2.GaussianBlur(m,(0,0),3*S)
RL=regionL(INS); RR=regionR(); BAND=bandmask()
def fitlight(img,mask):
    ys,xs=np.nonzero(mask)
    if len(xs)<500: return None
    sel=np.random.default_rng(0).choice(len(xs),min(6000,len(xs)),replace=False); ys,xs=ys[sel],xs[sel]
    X=np.stack([np.ones_like(xs),xs/1280,ys/720,(xs/1280)**2,(ys/720)**2,xs*ys/1280/720],1).astype(np.float64)
    out=[]
    for c in range(3):
        v=cv2.GaussianBlur(img[...,c].astype(np.float32),(0,0),9)[ys,xs]
        out.append(np.linalg.lstsq(X,v,rcond=None)[0])
    yy,xx=np.mgrid[0:720,0:1280]
    F=np.stack([np.ones_like(xx),xx/1280,yy/720,(xx/1280)**2,(yy/720)**2,xx*yy/1280/720],-1)
    return np.stack([F@o for o in out],-1).astype(np.float32)
def occl(f,a,Mb):
    global MET
    import genfix
    MET=cv2.GaussianBlur(genfix.refine(a,genB(f)>0.5,band=10).astype(np.float32),(0,0),0.8)
    return MET
def matte(f,side,src,metal_occ):
    a=src.astype(np.float32); I=a.astype(np.int32); B,R=I[...,0],I[...,2]; V=I.max(2)
    sg=segc(f); so=cv2.imread(D+'mural/seg/m_%03d.png'%f,0).astype(np.float32)
    su=cv2.imread(D+'mural/segu/m_%03d.png'%f,0).astype(np.float32)
    person=np.maximum(np.maximum(np.clip((sg-90)/110,0,1),np.clip((so-120)/80,0,1)),np.clip((su-150)/60,0,1))   # sharp crop matte, the full-frame one, and the upper-body one (holds the fists)
    # keep only Ozzy himself: the segmenters also pick up loose faces from the old mural
    n0,lab0,st0,_=cv2.connectedComponentsWithStats((person>0.5).astype(np.uint8),8)
    if n0>2:
        big=1+int(np.argmax(st0[1:,4]))
        keep=cv2.dilate((lab0==big).astype(np.uint8),np.ones((15,15),np.uint8)).astype(np.float32)
        person=person*cv2.GaussianBlur(keep,(0,0),2)
    # colour-model refinement in a narrow band round him: picks up the lit fists and the bolt cores
    if f not in GC: GC[f]=cv2.GaussianBlur(gcut.refine(src,person,np.ones(person.shape,bool),band=14),(0,0),0.8)
    person=np.maximum(person,GC[f])
    G_=I[...,1]; crk=(np.clip((np.minimum(B,G_)-R-20)/60.0,0,1)*np.clip((V-120)/80.0,0,1)).astype(np.float32)
    # white-blue glow on a lit fist: bright, bluer than red, green close to blue (lavender wall paint fails on G/B)
    pn=cv2.dilate((person>0.5).astype(np.uint8),np.ones((41,41),np.uint8)).astype(np.float32)
    wb=(np.clip((V-190)/40.0,0,1)*np.clip((B-R)/30.0,0,1)*(G_>=0.85*B)).astype(np.float32)*pn
    crk=np.maximum(crk,wb)
    crk=np.maximum(crk,gcut.crackle(src)*cv2.dilate((person>0.3).astype(np.uint8),np.ones((61,61),np.uint8)))
    # fill anything fully enclosed by Ozzy and his crackle (a fist wrapped in bolts)
    solid=((person>0.5)|(crk>0.3)).astype(np.uint8)
    ff=solid.copy(); h_,w_=ff.shape; m_=np.zeros((h_+2,w_+2),np.uint8)
    cv2.floodFill(ff,m_,(0,0),1)
    holes=(ff==0)
    n_,lab_,st_,_=cv2.connectedComponentsWithStats(holes.astype(np.uint8),8)
    small=np.isin(lab_,[i for i in range(1,n_) if st_[i,4]<6000])
    person=np.maximum(person,cv2.GaussianBlur(small.astype(np.float32),(0,0),1.0))
    near=cv2.GaussianBlur(cv2.dilate((crk>0.3).astype(np.uint8),np.ones((41,41),np.uint8)).astype(np.float32),(0,0),8)
    med,cnt=bgwall(f,side)
    ok=np.isfinite(med[...,0]); bgi=np.where(ok[...,None],med,a)
    dp=cv2.GaussianBlur(a-bgi,(0,0),0.8)
    ad=np.clip((np.abs(dp).max(2)-18)/30,0,1)
    adc=cv2.morphologyEx(ad,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    okf=cv2.GaussianBlur(ok.astype(np.float32),(0,0),2)
    # generator: keep it, except metal-coloured bits that match the old wall exactly (dark mural pixels the colour test let in)
    met=metal_occ   # B: the hand outline is exact, no wall-match test
    asol=np.maximum(np.maximum(person,crk),met)
    # lightning glow on the wall: bluish brightening over the old wall, only close to a bolt and away from his body
    g=np.clip((dp[...,0]-dp[...,2]-5)/25,0,1)*np.clip(dp.min(2)/10+1,0,1)*near*(1-person)*(1-met)
    glow=np.clip(dp,0,255)*(ad*g*okf)[...,None]
    return np.clip(asol,0,1),glow
def comp(f,src,dbg=False):
    a=src.astype(np.float32); out=a.copy()
    ML=HB('L',f); MR=HB('R',f)
    occ0=occl(f,src,ML)
    for H,R,relight,nm in ((ML,RL,0.35,'L'),(MR,RR,1.0,'R')):
        occ,glow=matte(f,nm,src,MET)
        M=H@np.linalg.inv(Sc)
        w=cv2.warpPerspective(TEX,M,(1280,720),flags=cv2.INTER_LINEAR).astype(np.float32)
        r=cv2.warpPerspective(R,M,(1280,720),flags=cv2.INTER_LINEAR).astype(np.float32)/255
        if relight>0:
            Lsrc=fitlight(a,(r>0.9)&(occ<0.05)); Ltex=fitlight(w,(r>0.9))
            if Lsrc is not None and Ltex is not None:
                g=np.clip(Lsrc/np.maximum(Ltex,8),0.2,3.0); w=w*(1-relight+relight*g)
        if nm=='L':
            bm=cv2.warpPerspective(BAND,M,(1280,720),flags=cv2.INTER_LINEAR)
            # shadow factor: original band vs original wall just left of it
            ins=(bm>0.8)&(r>0.9)&(occ<0.05)
            lm=cv2.warpPerspective((cpoly([(XS0-45,-500),(XS0-8,-500),(XS0-8,bann(XS0)),(XS0-45,bann(XS0))])).astype(np.float32),M,(1280,720))>128
            lm=lm&(occ<0.05)&(r>0.9)
            if ins.sum()>200 and lm.sum()>200:
                fac=np.clip(a[ins].mean(0)/np.maximum(a[lm].mean(0),1),0.2,1.0)
            else: fac=np.array([0.45,0.5,0.45])
            fac=np.array([0.449,0.476,0.2])   # B: hold the banner shadow at its frame-46 value (the reference strip leaves view after f053)
            w=w*(1-bm[...,None])+w*bm[...,None]*fac
        al=(r*(1-occ))[...,None]
        out=out*(1-al)+(np.clip(w,0,255)+glow)*al
    return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    fs=[int(x) for x in sys.argv[1:] if '.' not in x]; t=[]
    for f in fs:
        src=cv2.imread(D+'handfix/s1/f_%03d.png'%f)
        o=comp(f,src); cv2.imwrite(D+'mural/compB/c_%03d.png'%f,o)
        t.append(cv2.resize(o,(640,360))); cv2.putText(t[-1],'f%03d'%f,(5,20),0,0.6,(0,255,0),2)
    while len(t)%2: t.append(np.zeros_like(t[0]))
    cv2.imwrite(D+'mural/compB_prev.png',np.vstack([np.hstack(t[i:i+2]) for i in range(0,len(t),2)]))
