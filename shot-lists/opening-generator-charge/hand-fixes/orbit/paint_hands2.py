import cv2, numpy as np, json, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import watch_edge
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/handfix/'
os.makedirs(D+'s1',exist_ok=True); os.makedirs(D+'s1mask',exist_ok=True)
T={n:{int(k):v for k,v in json.load(open(D+f'track_{n}.json')).items()} for n in ('dollarL','watchL','dollarR')}
P=json.load(open(D+'hand_params.json'))
RANGES={'dollarL':(34,86),'watchL':(38,93),'dollarR':(87,145)}
def disk(shape,c,r):
    m=np.zeros(shape,np.uint8); cv2.circle(m,(int(round(c[0])),int(round(c[1]))),r,1,-1); return m
lastu=None
def lum(a): return (0.299*a[...,2]+0.587*a[...,1]+0.114*a[...,0]).astype(np.float32)
def dollar_mask(img,c,pp):
    H,W=img.shape[:2]; R=pp['R']
    cc=(c[0]+pp['off'][0],c[1]+pp['off'][1])
    reg=disk((H,W),cc,R)
    I=img.astype(np.int32); B,G,Rr=I[...,0],I[...,1],I[...,2]
    L=lum(img)
    skin=((Rr>B+25)&(L>60)&(reg>0)).astype(np.uint8)
    pts=cv2.findNonZero(skin)
    if pts is None: return np.zeros((H,W),np.uint8),None,None
    hullm=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(hullm,cv2.convexHull(pts),1)
    bright=np.percentile(L[skin>0],80)
    dark=((L<pp['k']*bright)&(Rr>=B-3)&(hullm>0)&(reg>0)).astype(np.uint8)
    n,lab,st,cen=cv2.connectedComponentsWithStats(dark,8)
    m=np.zeros((H,W),np.uint8)
    for i in range(1,n):
        if st[i,4]<4: continue
        if np.hypot(cen[i][0]-cc[0],cen[i][1]-cc[1])>pp['near']: continue
        if max(st[i,2],st[i,3])>pp['maxlen']: continue
        m[lab==i]=1
    if not m.any(): return m,None,None
    pts=cv2.findNonZero(m); hm=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(hm,cv2.convexHull(pts),1)
    hm=cv2.dilate(hm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*pp['dil']+1,2*pp['dil']+1)))
    if not pp.get('restrict'): return hm,None,None
    hm=hm&hullm
    inside=disk((H,W),cc,R-3)
    return hm,(hullm,inside),np.median(img[(skin>0)&(L>np.percentile(L[skin>0],30))],axis=0)
DOTS={49:(0,-10,6),50:(0,-10,6),51:(-1,-10,6)}
def specks(img,c,pp,blue=False):
    # leftover small dark marks inside the fist, near where the "$" was
    H,W=img.shape[:2]; cc=(c[0]+pp['off'][0],c[1]+pp['off'][1]); reg=disk((H,W),cc,pp['R']+8)
    I=img.astype(np.int32); B,Rr=I[...,0],I[...,2]; L=lum(img)
    skin=((Rr>B+25)&(L>60)&(reg>0)).astype(np.uint8)
    pts=cv2.findNonZero(skin); m=np.zeros((H,W),np.uint8)
    if pts is None: return img,m
    hullm=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(hullm,cv2.convexHull(pts),1)
    hullm=cv2.erode(hullm,np.ones((7,7),np.uint8))
    bright=np.percentile(L[skin>0],70)
    dark=((L<0.72*bright)&(Rr>=B-3)&(hullm>0)&(reg>0)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(dark,8)
    for i in range(1,n):
        if st[i,4]<=60 and max(st[i,2],st[i,3])<=12: m[lab==i]=1
    if blue:
        reg2=disk((H,W),cc,pp['R'])
        crk=cv2.dilate(((L>1.05*bright)).astype(np.uint8),np.ones((5,5),np.uint8))
        bl=((B>Rr-12)&(L<0.95*bright)&(hullm>0)&(reg2>0)&(crk==0)).astype(np.uint8)
        n,lab,st,_=cv2.connectedComponentsWithStats(bl,8)
        for i in range(1,n):
            if st[i,4]<=260 and max(st[i,2],st[i,3])<=18: m[lab==i]=1
    if m.any():
        m=cv2.dilate(m,np.ones((3,3),np.uint8)); img=cv2.inpaint(img,m,4,cv2.INPAINT_TELEA)
    return img,m
for f in range(1,146):
    img=cv2.imread(D+f'src/f_{f:03d}.png'); H,W=img.shape[:2]; allm=np.zeros((H,W),np.uint8)
    for n,key in (('dollarL','dL'),('dollarR','dR')):
        lo,hi=RANGES[n]
        if lo<=f<=hi and f in T[n]:
            m,inner,med=dollar_mask(img,T[n][f],P[key])
            if m.any():
                allm|=m
                if inner is None:
                    img=cv2.inpaint(img,m,5,cv2.INPAINT_TELEA)
                else:
                    inner,inside=inner
                    tmp=img.copy(); tmp[inner==0]=med.astype(np.uint8)
                    fill=cv2.inpaint(tmp,m,5,cv2.INPAINT_TELEA)
                    orig=img.copy(); img[m>0]=fill[m>0]
                    # redraw the fist outline where the mask touched the hull edge
                    cnts,_=cv2.findContours(inner,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
                    line=np.zeros(inner.shape,np.uint8); cv2.drawContours(line,cnts,-1,1,2)
                    band=line&(cv2.dilate(m,np.ones((3,3),np.uint8)))&inside
                    # outline colour: dark warm pixels on the contour outside the mask
                    Lo=lum(orig); ring=(line>0)&(m==0)&(Lo<np.percentile(Lo[inner>0],25))
                    col=np.median(orig[ring],axis=0) if ring.sum()>3 else np.array([45,45,70])
                    img[band>0]=col.astype(np.uint8)
            img,sm=specks(img,T[n][f],P[key],blue=(n=="dollarL" and 46<=f<=53)); allm|=sm
            if n=='dollarL' and f in DOTS:
                dx,dy,rr=DOTS[f]; c0=T[n][f]; cc0=(int(round(c0[0]+P[key]['off'][0]+dx)),int(round(c0[1]+P[key]['off'][1]+dy)))
                dm=np.zeros(img.shape[:2],np.uint8); cv2.circle(dm,cc0,rr,1,-1)
                img=cv2.inpaint(img,dm,5,cv2.INPAINT_TELEA); allm|=dm
    lo,hi=RANGES['watchL']
    if 38<=f<=51:
        img,wm=watch_edge.fix(img,f); allm|=wm
    elif lo<=f<=hi and f in T['watchL']:
        w=np.array(T['watchL'][f],float)
        if f in T['dollarL'] and f<=86:
            d=np.array(T['dollarL'][f],float); u=(w-d)/np.linalg.norm(w-d); lastu=u
        else: u=lastu
        wc=w+u*P['w']['shift_c']
        ang=np.degrees(np.arctan2(u[1],u[0]))
        m=np.zeros((H,W),np.uint8)
        a,b=P['w']['a_along'],P['w']['b_across']
        if f<=58:
            a,b=a+2,b+6; nrm=np.array([u[1],-u[0]]); wc=wc+nrm*5
        k=P['w']['k']; uu=u
        if 52<=f<=55:
            # the watch's own round outline only, filled with sleeve from straight below
            cv2.circle(m,(int(round(w[0]-3)),int(round(w[1]-1))),17,1,-1)
            k=38
        else:
            cv2.ellipse(m,(int(round(wc[0])),int(round(wc[1]))),(a,b),ang,0,360,1,-1)
        M=np.float32([[1,0,-uu[0]*k],[0,1,-uu[1]*k]])
        src=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if 52<=f<=55:
            # sleeve copied along the arm (as on frames 56 on); where that lands on the
            # teal background, take the sleeve from just below instead
            M2=np.float32([[1,0,-0.25*40],[0,1,-0.97*40]])
            src2=cv2.warpAffine(img,M2,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            S=src.astype(np.int32); teal=(S[...,0]>S[...,2]+15)&(S[...,1]>S[...,2])&(lum(src)<115)
            teal=cv2.dilate(teal.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)
            src=src.copy(); src[teal]=src2[teal]
            soft=cv2.GaussianBlur(m.astype(np.float32),(5,5),0)[...,None]
            orig=img.copy()
            img=(src*soft+img*(1-soft)).astype(np.uint8)
            # the cuff's ink edge where the new sleeve meets the skin of the wrist
            cx0,cy0=int(round(w[0]-3)),int(round(w[1]-1))
            Io=orig.astype(np.int32); Lo=lum(orig)
            ringd=np.zeros((H,W),np.uint8); cv2.circle(ringd,(cx0,cy0+14),22,1,-1); ringd&=(1-m)
            dk=(ringd>0)&(Lo<np.percentile(Lo[ringd>0],2))
            ink=np.median(orig[dk],axis=0) if dk.sum()>5 else np.array([60,40,50])
            for t in range(150,331,2):
                a0=np.radians(t); a1=np.radians(t+2)
                ox,oy=cx0+20*np.cos(a0),cy0+20*np.sin(a0)
                xi,yi=int(round(ox)),int(round(oy))
                if 0<=xi<W and 0<=yi<H and Io[yi,xi,2]>Io[yi,xi,0]+25 and Lo[yi,xi]>60:
                    p0=(int(round(cx0+17*np.cos(a0))),int(round(cy0+17*np.sin(a0))))
                    p1=(int(round(cx0+17*np.cos(a1))),int(round(cy0+17*np.sin(a1))))
                    cv2.line(img,p0,p1,tuple(int(v) for v in ink),1,cv2.LINE_AA)
        else:
            soft=cv2.GaussianBlur(m.astype(np.float32),(5,5),0)[...,None]
            img=(src*soft+img*(1-soft)).astype(np.uint8)
        allm|=m
    cv2.imwrite(D+f's1/f_{f:03d}.png',img); cv2.imwrite(D+f's1mask/f_{f:03d}.png',allm*255)
print('done')
