"""Hand-cleanup pass on the assembled frames, no generator.
Rebuilds fist silhouette edges left stepped by the "$"/watch paint-outs (smoothed silhouette,
anti-aliased, ink outline redrawn in the fist's own outline colour), and removes small leftover
"$" marks inside the skin. Reads final/f, writes final2/f. Only pixels inside each fix window change."""
import sys,os,json,cv2,numpy as np
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/'
os.makedirs(D+'final2/f',exist_ok=True)
def lum(a): return (0.299*a[...,2]+0.587*a[...,1]+0.114*a[...,0]).astype(np.float32)
def ell(r): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
SS=4
def edge_fix(o,s1,src,W,outline=True,dbg=None):
    """W: uint8 mask of pixels allowed to change (full frame)."""
    H,Wd=o.shape[:2]; ys,xs=np.nonzero(W)
    if not len(xs): return o
    x0,y0=max(0,xs.min()-14),max(0,ys.min()-14); x1,y1=min(Wd,xs.max()+15),min(H,ys.max()+15)
    O=o[y0:y1,x0:x1].copy(); w=W[y0:y1,x0:x1].copy(); S1=s1[y0:y1,x0:x1]; SR=src[y0:y1,x0:x1]
    # leave the jacket sleeve and cuff alone
    Is=SR.astype(np.int32); Ls=lum(SR)
    sleeve=((Ls>120)&(Is[...,2]<Is[...,0]+15)).astype(np.uint8)
    w&=(1-cv2.dilate(sleeve,ell(2)))
    I=O.astype(np.int32); B,G,R=I[...,0],I[...,1],I[...,2]; L=lum(O)
    bg=((B>=R+5)&(L<115)).astype(np.uint8)
    fg=1-bg
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,ell(1)); fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,ell(2))
    # keep the original silhouette outside the fix window; smooth it inside
    f=fg.astype(np.float32); sm=cv2.GaussianBlur(f,(0,0),1.6)
    wsoft=cv2.GaussianBlur(w.astype(np.float32),(0,0),1.5); wsoft=np.clip(wsoft*1.6,0,1)
    fl=f*(1-wsoft)+sm*wsoft
    h,wd=fl.shape
    up=cv2.resize(fl,(wd*SS,h*SS),interpolation=cv2.INTER_CUBIC)
    S4=(up>0.5).astype(np.uint8)
    inner=cv2.erode(S4,ell(int(round(1.6*SS)))) if outline else S4
    ring4=S4&(1-inner)
    aS=cv2.resize(S4.astype(np.float32),(wd,h),interpolation=cv2.INTER_AREA)[...,None]
    aR=cv2.resize(ring4.astype(np.float32),(wd,h),interpolation=cv2.INTER_AREA)[...,None]
    S=(aS[...,0]>0.5).astype(np.uint8)
    skin=((R>B+15)&(L>55)).astype(np.uint8); light=((L>130)).astype(np.uint8)
    # background plate: extend bg into the silhouette area
    known_bg=((bg>0)&(cv2.dilate(S,ell(1))==0))|((w==0)&(S==0))
    bgimg=cv2.inpaint(O,(~known_bg).astype(np.uint8),4,cv2.INPAINT_TELEA)
    # foreground plate: good skin/light pixels inside the silhouette, interior only
    inS=cv2.erode(S,ell(2))
    good=(((skin|light)>0)|(w==0))&(inS>0)
    fgimg=cv2.inpaint(O,(~good).astype(np.uint8),4,cv2.INPAINT_TELEA)
    # outline colour from the fist's own ink ring outside the window
    Lsk=np.median(L[skin>0]) if skin.sum()>20 else 150.
    ringpx=(aR[...,0]>0.5)&(w==0)&(R>=B)&(L<0.55*Lsk)
    if ringpx.sum()<6: ringpx=(cv2.dilate(S,ell(2))>0)&(R>=B)&(L<0.55*Lsk)&(w==0)
    col=np.median(O[ringpx],axis=0) if ringpx.sum()>=6 else np.array([28,31,50.])
    out=bgimg*(1-aS)+col*aR+fgimg*(aS-aR)
    out=np.clip(out,0,255).astype(np.uint8)
    m=(wsoft*cv2.dilate(w,ell(1)))[...,None]
    O2=(out*m+O*(1-m)).astype(np.uint8)
    res=o.copy(); res[y0:y1,x0:x1]=O2
    if dbg is not None: dbg.append((x0,y0,x1,y1))
    return res
def spots(o,W,maxarea=70,maxdim=16,k=0.78):
    """inpaint small dark or bluish marks on skin within W (judged by the skin around each mark)"""
    I=o.astype(np.int32); B,R=I[...,0],I[...,2]; L=lum(o)
    skin=((R>B+12)&(L>55)).astype(np.uint8)
    bg=((B>=R+5)&(L<115)).astype(np.uint8)
    med=cv2.medianBlur(o,15); Lm=lum(med)
    cand=((L<k*Lm)|((B>=R-8)&(L<0.95*Lm)))&(W>0)&(skin==0)
    n,lab,st,_=cv2.connectedComponentsWithStats(cand.astype(np.uint8),8)
    m=np.zeros(o.shape[:2],np.uint8)
    for i in range(1,n):
        if st[i,4]>maxarea or max(st[i,2],st[i,3])>maxdim: continue
        x,y,w,h=st[i,:4]; x0,y0=max(0,x-4),max(0,y-4)
        c=(lab[y0:y+h+4,x0:x+w+4]==i).astype(np.uint8)
        ring=cv2.dilate(c,ell(3))&(1-c)
        sk=skin[y0:y+h+4,x0:x+w+4][ring>0].mean(); b=bg[y0:y+h+4,x0:x+w+4][ring>0].mean()
        if sk>=0.55 and b<0.1: m[lab==i]=1
    if m.any(): o=cv2.inpaint(o,cv2.dilate(m,ell(1)),3,cv2.INPAINT_TELEA)
    return o,int(m.sum())
def ghosts(o,cx,cy,half=24,k=0.88,maxdim=34,maxarea=120):
    """faint traces of the old "$" and its redrawn hull line, inside the skin near where the "$" was"""
    H,W=o.shape[:2]; x0,y0=max(0,int(cx-half)),max(0,int(cy-half)); x1,y1=min(W,int(cx+half)),min(H,int(cy+half))
    O=o[y0:y1,x0:x1]; I=O.astype(np.int32); B,R=I[...,0],I[...,2]; L=lum(O)
    skin=((R>B+12)&(L>55)).astype(np.uint8); bg=((B>=R+5)&(L<115)).astype(np.uint8)
    pad=cv2.copyMakeBorder(O,8,8,8,8,cv2.BORDER_REFLECT); Lm=lum(cv2.medianBlur(pad,15))[8:-8,8:-8]
    cand=((L<k*Lm)&(skin==0)|(L<k*Lm)&(R<B+30)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(cand,8)
    m=np.zeros(O.shape[:2],np.uint8)
    for i in range(1,n):
        if st[i,4]>maxarea or max(st[i,2],st[i,3])>maxdim: continue
        c=(lab==i).astype(np.uint8); ring=cv2.dilate(c,ell(3))&(1-c)
        if ring.sum()==0: continue
        if skin[ring>0].mean()>=0.5 and bg[ring>0].mean()<=0.12: m[lab==i]=1
    if m.any():
        full=np.zeros((H,W),np.uint8); full[y0:y1,x0:x1]=cv2.dilate(m,ell(1))
        o=cv2.inpaint(o,full,3,cv2.INPAINT_TELEA)
    return o,int(m.sum())
def normfill(O,valid,cand,sig=3.0):
    v=valid.astype(np.float32); out=O.copy().astype(np.float32)
    for s in (sig,2*sig,4*sig):
        num=cv2.GaussianBlur(O.astype(np.float32)*v[...,None],(0,0),s); den=cv2.GaussianBlur(v,(0,0),s)
        ok=(cand>0)&(den>0.08)
        out[ok]=(num[ok]/den[ok][:,None]); cand=cand&~ok
        if not cand.any(): break
    return np.clip(out,0,255).astype(np.uint8)
def seamink(o,m,src,cx,cy,half=26,seam=True,ink=True,ks=0.95,ki=0.86,dbg=None):
    """remove the inpaint seam along the edit mask and any part of the old "$" the mask missed"""
    H,W=o.shape[:2]; x0,y0=max(0,int(cx-half)),max(0,int(cy-half)); x1,y1=min(W,int(cx+half)),min(H,int(cy+half))
    O=o[y0:y1,x0:x1]; I=O.astype(np.int32); rb=I[...,2]-I[...,0]; L=lum(O)
    M=(m[y0:y1,x0:x1]>0).astype(np.uint8)
    bg=(rb<-22).astype(np.uint8); sleeve=(M&(rb<-2)&(L>100)).astype(np.uint8)
    skin=((rb>-26)&(L>70)&(bg==0)&(sleeve==0)).astype(np.uint8)
    v=skin.astype(np.float32); Lref=cv2.GaussianBlur(L*v,(0,0),5)/np.maximum(cv2.GaussianBlur(v,(0,0),5),1e-3)
    cand=np.zeros_like(M)
    near=cv2.dilate(bg|sleeve,ell(1))
    if seam and M.any():
        band=cv2.dilate(M,ell(3))&(1-cv2.erode(M,ell(2)))
        cand|=(band&(L<ks*Lref)&(rb>-18)&(1-near)).astype(np.uint8)
    if ink:
        S=src[y0:y1,x0:x1]; Is=S.astype(np.int32); Ls=lum(S); rbs=Is[...,2]-Is[...,0]
        sk=((rbs>8)&(Ls>70)).astype(np.float32)
        Lrs=cv2.GaussianBlur(Ls*sk,(0,0),5)/np.maximum(cv2.GaussianBlur(sk,(0,0),5),1e-3)
        dk=((Ls<0.7*Lrs)&(rbs>-20)).astype(np.uint8)
        n,lab,st,cen=cv2.connectedComponentsWithStats(dk,8)
        dol=np.zeros_like(dk)
        for i in range(1,n):
            if st[i,4]>=6 and np.hypot(cen[i][0]+x0-cx,cen[i][1]+y0-cy)<14: dol[lab==i]=1
        if dol.any():
            cand|=(cv2.dilate(dol,ell(2))&(L<ki*Lref)&(1-bg)&(1-sleeve)).astype(np.uint8)
    cand=cv2.dilate(cand,ell(1))&(1-bg)&(1-sleeve)
    if cand.any():
        o=o.copy(); o[y0:y1,x0:x1]=normfill(O,skin&(1-cand),cand>0)
    if dbg is not None: dbg.append((x0,y0,cand))
    return o,int(cand.sum())
def holes(o,m,cx,cy,x0o=-20,y0o=-20,w=50,h=50):
    """dark chunks left where the watch strap met the cuff: filled from the nearest skin or sleeve pixel"""
    x0,y0=int(cx+x0o),int(cy+y0o); O=o[y0:y0+h,x0:x0+w]; I=O.astype(np.int32); L=lum(O); rb=I[...,2]-I[...,0]
    M=(m[y0:y0+h,x0:x0+w]>0).astype(np.uint8)
    skin=((rb>15)&(L>70)).astype(np.uint8); sleeve=((L>110)&(rb<5)&(rb>-25)).astype(np.uint8)
    cand=((L<80).astype(np.uint8))&cv2.dilate(skin,ell(3))&cv2.dilate(sleeve,ell(3))&cv2.dilate(M,ell(4))
    cand=cv2.dilate(cand,ell(1))&(1-skin)&(1-sleeve)
    if not cand.any(): return o,0
    valid=(skin|sleeve)&(1-cand)
    _,lab=cv2.distanceTransformWithLabels((1-valid).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.nonzero(valid); src=np.zeros((lab.max()+1,3),np.uint8)
    src[lab[ys,xs]]=O[ys,xs]
    O2=O.copy(); O2[cand>0]=src[lab[cand>0]]
    O2=np.where(cand[...,None]>0,cv2.GaussianBlur(O2,(3,3),0),O2)
    o=o.copy(); o[y0:y0+h,x0:x0+w]=O2
    return o,int(cand.sum())
def tint(o,cx,cy,r=12,drb=9,dL=4):
    """cool grey patch left by an earlier fill on the skin: refilled from the skin around it"""
    H,W=o.shape[:2]; h=r+12; x0,y0=max(0,int(cx-h)),max(0,int(cy-h)); x1,y1=min(W,int(cx+h)),min(H,int(cy+h))
    O=o[y0:y1,x0:x1]; I=O.astype(np.int32); L=lum(O); rb=(I[...,2]-I[...,0]).astype(np.float32)
    skin=((rb>20)&(L>55)).astype(np.uint8)
    yy,xx=np.mgrid[y0:y1,x0:x1]; disk=((xx-cx)**2+(yy-cy)**2<=r*r)
    v=skin&(~disk).astype(np.uint8)|((rb>52)&(L>70)).astype(np.uint8)
    vf=v.astype(np.float32); den=np.maximum(cv2.GaussianBlur(vf,(0,0),6),1e-3)
    rbr=cv2.GaussianBlur(rb*vf,(0,0),6)/den; Lr=cv2.GaussianBlur(L*vf,(0,0),6)/den
    cand=(disk&(skin>0)&((rb<rbr-drb)|(L<Lr-dL))).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(cand,8)
    keep=np.zeros_like(cand)
    for i in range(1,n):
        if st[i,4]>=4: keep[lab==i]=1
    keep=cv2.dilate(keep,ell(1))&skin
    if not keep.any(): return o,0
    o=o.copy(); o[y0:y1,x0:x1]=normfill(O,v&(1-keep),keep>0,sig=2.5)
    return o,int(keep.sum())
def comps(m):
    n,lab,st,_=cv2.connectedComponentsWithStats((m>0).astype(np.uint8),8)
    return [(lab==i).astype(np.uint8) for i in range(1,n)],st
CFG=json.load(open(D+'tools/cleanhand_cfg.json'))
if __name__=='__main__':
    frames=[int(x) for x in sys.argv[1:]] or range(1,146)
    for f in frames:
        o=cv2.imread(D+'final/f/f_%03d.png'%f)
        s1=cv2.imread(D+'handfix/s1/f_%03d.png'%f); src=cv2.imread(D+'handfix/src/f_%03d.png'%f)
        m=cv2.imread(D+'handfix/s1mask/f_%03d.png'%f,0)
        info=[]
        c=CFG.get(str(f),{})
        for box in c.get('edge',[]):
            x0,y0,x1,y1=box[:4]; W=np.zeros(o.shape[:2],np.uint8); W[y0:y1,x0:x1]=1
            W&=cv2.dilate((m>0).astype(np.uint8),ell(box[4] if len(box)>4 else 4))
            o=edge_fix(o,s1,src,W,outline=c.get('outline',True)); info.append('edge')
        if m is not None and m.any():
            Ws=cv2.dilate((m>0).astype(np.uint8),ell(c.get('spotdil',6)))
            if 'spotbox' in c:
                x0,y0,x1,y1=c['spotbox']; z=np.zeros_like(Ws); z[y0:y1,x0:x1]=1; Ws&=z
            o,n=spots(o,Ws,k=c.get('k',0.78)); info.append('spots%d'%n)
        for g in c.get('seamink',[]):
            o,n=seamink(o,m,src,*g); info.append('seamink%d'%n)
        for g in c.get('tint',[]):
            o,n=tint(o,*g); info.append('tint%d'%n)
        for g in c.get('hole',[]):
            o,n=holes(o,m,*g); info.append('hole%d'%n)
        cv2.imwrite(D+'final2/f/f_%03d.png'%f,o); print(f,' '.join(info))
