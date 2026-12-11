# Segment D (f104-f145): same wall texture, mapped with the D track (hd.py); R limited to the old billboard; hand-outlined generator in front.
import cv2,numpy as np,sys
TD='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/tools'
sys.path.insert(0,TD); _argv=sys.argv; sys.argv=['x']
import compB as C
sys.argv=_argv
from hd import HD,norm,front
from genD import genD
import lbD
import genfix
D=C.D
def HDn(side,f): return norm(HD(side,f),side)
C.HB=HDn; C.genB=genD
_bg=C.bgwall
BGC={}
def _bgc(f,side='L',rad=30,step=2,lo=104,hi=145):
    k=(f,side)
    if k not in BGC: BGC[k]=_bg(f,side,rad,step,lo,hi)
    return BGC[k]
C.bgwall=_bgc
def rglow(f,side,src,w,occ):
    # glow measured as a light ratio over the old wall (new/old), so the old painting's letters and edges cancel out
    a=src.astype(np.float32); med,cnt=BGC[(f,side)]
    ok=np.isfinite(med[...,0]); bgi=np.where(ok[...,None],med,a)
    rat=(a+6)/(bgi+6)
    rat=cv2.erode(rat,np.ones((9,9),np.uint8))     # thin streaks where an old edge is a pixel or two off are not light
    rat=cv2.GaussianBlur(rat,(0,0),4)
    rB,rG,rR=rat[...,0],rat[...,1],rat[...,2]
    gb=np.clip((np.minimum(rB,rG)-rR-0.04)/0.25,0,1)          # the added light is blue-white
    lit=np.clip((rat.min(2)-1.03)/0.25,0,1)                  # and it brightens every channel
    sg,so=C.segc(f),cv2.imread(D+'mural/seg/m_%03d.png'%f,0).astype(np.float32)
    person=np.maximum(np.clip((sg-90)/110,0,1),np.clip((so-120)/80,0,1))
    crk=(occ>0.3)&(person<0.5)
    near=cv2.GaussianBlur(cv2.dilate(crk.astype(np.uint8),np.ones((41,41),np.uint8)).astype(np.float32),(0,0),8)
    okf=cv2.GaussianBlur(ok.astype(np.float32),(0,0),2)
    m=cv2.GaussianBlur(gb*lit,(0,0),4)*near*okf*(1-occ)
    add=np.clip(rat-1,0,1.5)
    return np.clip(w,0,255)*add*m[...,None]
bann=C.bann
# old billboard, frame included: left at the pipe, right edge slants with the drawn frame
def bbx(y): return 1318+(1438-1318)*(y-8)/(bann(1438)-8)
BOT=70   # the old caption strip and the billboard's pale bottom frame hang ~65 canvas units below the banner line
def bbx2(y): return bbx(min(y,bann(1438)))+0.0
RRB=C.cpoly([(797,4),(bbx(4)+6,4)]+[(bbx(y)+6,y) for y in np.linspace(4,bann(1440),10)][1:]+[(bbx(bann(1440))+6,bann(1446)+BOT)]+[(x,bann(x)+BOT) for x in np.linspace(1446,797,20)])
def haze(f,src,occ):
    # the crackle's light on the old billboard: the track drifts there, so no old-wall reference; take the source's own blue cast, smoothed
    I=src.astype(np.float32); B,R=I[...,0],I[...,2]
    sg,so=C.segc(f),cv2.imread(D+'mural/seg/m_%03d.png'%f,0).astype(np.float32)
    person=np.maximum(np.clip((sg-90)/110,0,1),np.clip((so-120)/80,0,1))
    crk=(occ>0.3)&(person<0.5)
    near=cv2.GaussianBlur(cv2.dilate(crk.astype(np.uint8),np.ones((61,61),np.uint8)).astype(np.float32),(0,0),12)
    e=cv2.GaussianBlur(np.clip(B-R-6,0,120),(0,0),10)*near*(1-occ)
    return e[...,None]*np.float32([1.0,0.95,0.7])
def oldboard(src,r,occ,fr):
    # the old billboard's pale frame and caption where the drifting track leaves them just outside the outline
    hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV); V=hsv[...,2].astype(np.int32); Sa=hsv[...,1].astype(np.int32)
    I=src.astype(np.int32)
    pale=(V>135)&(Sa<110)&(occ<0.1)&fr&(I[...,2]>=I[...,0]+20)   # the old frame is warm pinkish white (red 30-60 over blue); the crackle and the wall it lights are blue-white or lilac
    r0=(r>0.5).astype(np.uint8)
    band=cv2.dilate(r0,np.ones((61,61),np.uint8))>0
    cand=(pale&band).astype(np.uint8)
    cand=cv2.morphologyEx(cand,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))   # takes in the caption letters
    seed=cv2.dilate(r0,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(cand,8)
    keep=np.zeros_like(cand)
    for i in range(1,n):
        mm=lab==i
        if (seed[mm]>0).any(): keep[mm]=1
    ext=cv2.dilate(keep,np.ones((5,5),np.uint8)).astype(np.float32)*(occ<0.5)
    return np.maximum(r,cv2.GaussianBlur(ext,(0,0),1.0))
def postmask(src):
    # the gold-capped post that stands in front of the wall below the old billboard: pole plus cap, kept from the source
    h=cv2.cvtColor(src,cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
    g=((H>=8)&(H<=30)&(S>70)&(V>90)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(g,8)
    m=np.zeros(g.shape,np.uint8)
    for i in range(1,n):
        x,y,w,hh,a=st[i]
        if hh>=25 and w<=32 and 430<=y<=520 and a>=150:          # the pole
            x0,x1,top=x,x+w,y
            win=g[max(0,top-40):top,max(0,x0-40):x1+40]
            ys,xs=np.nonzero(win)
            if len(xs):
                rx0,rx1=xs.min()+max(0,x0-40),xs.max()+max(0,x0-40); ry0=ys.min()+max(0,top-40)
                cv2.rectangle(m,(min(rx0,x0)-2,ry0-7),(max(rx1,x1)+2,top),1,-1)
            else: cv2.rectangle(m,(x0-2,top-12),(x1+2,top),1,-1)
            cv2.rectangle(m,(x0-3,top),(x1+3,y+hh+2),1,-1)
    return cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0)
def comp(f,src,log=None):
    a=src.astype(np.float32); out=a.copy()
    g0=lbD.apply(f,(genD(f)>0.5).astype(np.float32))
    g1=lbD.apply(f,genfix.refine(src,g0>0.5,band=18).astype(np.float32))   # outline re-applied after the colour refine
    C.MET=cv2.GaussianBlur(g1,(0,0),0.8)
    BGC.clear()
    for nm,R,relight in (('L',C.RL,0.35),('R',RRB,1.0)):
        H=HDn(nm,f); M=H@np.linalg.inv(C.Sc)
        r=cv2.warpPerspective(R,M,(1280,720),flags=cv2.INTER_LINEAR).astype(np.float32)/255
        fr=front(M); r*=fr
        if r.max()<0.5: continue
        occ,glow=C.matte(f,nm,src,C.MET)
        if nm=='R':
            occ=np.maximum(occ,postmask(src))
            r=oldboard(src,r,occ,fr)
        bmode=cv2.BORDER_REPLICATE if nm=='R' else cv2.BORDER_CONSTANT   # R: the wall texture ends at canvas y 460; the extended bottom frame carries its last row down
        w=cv2.warpPerspective(C.TEX,M,(1280,720),flags=cv2.INTER_LINEAR,borderMode=bmode).astype(np.float32)
        if relight>0:
            Lsrc=C.fitlight(a,(r>0.9)&(occ<0.05)); Ltex=C.fitlight(w,(r>0.9))
            if Lsrc is not None and Ltex is not None:
                g=np.clip(Lsrc/np.maximum(Ltex,8),0.2,3.0); w=w*(1-relight+relight*g)
        if nm=='L':
            bm=cv2.warpPerspective(C.BAND,M,(1280,720),flags=cv2.INTER_LINEAR)*front(M)
            fac=np.array([0.449,0.476,0.2])
            w=w*(1-bm[...,None])+w*bm[...,None]*fac
        if nm=='R': glow=haze(f,src,occ)   # billboard: the plain difference glow copies the old caption's letters, and the track drifts there
        al=(r*(1-occ))[...,None]
        out=out*(1-al)+(np.clip(w,0,255)+glow)*al
        if log is not None: log.append((nm,float(r.sum()/255)))
    return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    import os; os.makedirs(D+'mural/compD',exist_ok=True)
    fs=[int(x) for x in sys.argv[1:]]; t=[]
    for f in fs:
        src=cv2.imread(D+'handfix/s1/f_%03d.png'%f)
        o=comp(f,src); cv2.imwrite(D+'mural/compD/c_%03d.png'%f,o); print(f,flush=True)
        t.append(cv2.resize(np.hstack([src,o]),(1280,360))); cv2.putText(t[-1],'f%03d'%f,(5,20),0,0.6,(0,255,0),2)
    cv2.imwrite(D+'mural/compD_prev.png',np.vstack(t))
