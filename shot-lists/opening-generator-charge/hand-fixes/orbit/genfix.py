# Generator top-right + right pipe: rough hand outlines (frame coords) refined by GrabCut on colour.
import cv2,numpy as np
KFA={26:[(880,228),(965,258),(978,333),(990,400),(1000,470),(880,470)],
     31:[(915,0),(955,0),(968,195),(1000,215),(1020,255),(1032,330),(1045,400),(1055,470),(880,470),(880,235),(925,200)],
     36:[(955,0),(1018,0),(1022,196),(1064,214),(1085,240),(1105,320),(1118,367),(1132,470),(900,470),(900,212),(975,200)],
     41:[(1006,0),(1066,0),(1082,160),(1102,193),(1132,212),(1158,320),(1175,380),(1192,470),(900,470),(900,198),(1022,170)],
     44:[(1043,0),(1094,0),(1125,150),(1142,170),(1180,186),(1208,300),(1228,380),(1242,470),(900,470),(900,207),(1068,160)],
     46:[(1081,0),(1140,0),(1172,136),(1202,156),(1215,164),(1238,260),(1254,340),(1272,470),(900,470),(900,230),(1100,143)]}
def _sdf(poly):
    m=np.zeros((720,1280),np.uint8); cv2.fillPoly(m,[np.int32(poly)],1)
    return cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(1-m,cv2.DIST_L2,5)
_C={}
def interp(KF,f,tag):
    ks=sorted(KF)
    def s(k):
        if (tag,k) not in _C: _C[(tag,k)]=_sdf(KF[k])
        return _C[(tag,k)]
    if f<=ks[0]: return s(ks[0])
    if f>=ks[-1]: return s(ks[-1])
    a=max(k for k in ks if k<=f); b=min(k for k in ks if k>=f)
    t=0 if a==b else (f-a)/(b-a); return (1-t)*s(a)+t*s(b)
def refine(img,poly,band=18,iters=5):
    pm=poly.astype(np.uint8)
    k=lambda r: np.ones((2*r+1,2*r+1),np.uint8)
    fg=cv2.erode(pm,k(band)); out=cv2.dilate(pm,k(band))
    lab=np.full(pm.shape,cv2.GC_BGD,np.uint8)
    lab[out>0]=cv2.GC_PR_BGD; lab[pm>0]=cv2.GC_PR_FGD; lab[fg>0]=cv2.GC_FGD
    ys,xs=np.nonzero(cv2.dilate(pm,k(band+30)))
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    L=lab[y0:y1,x0:x1].copy(); bg=np.zeros((1,65),np.float64); fgm=np.zeros((1,65),np.float64)
    cv2.grabCut(np.ascontiguousarray(img[y0:y1,x0:x1]),L,None,bg,fgm,iters,cv2.GC_INIT_WITH_MASK)
    r=np.zeros(pm.shape,np.uint8); r[y0:y1,x0:x1]=((L==cv2.GC_FGD)|(L==cv2.GC_PR_FGD))
    # keep the piece(s) touching the sure-foreground, fill small holes
    n,lb=cv2.connectedComponents(r,8); ids=np.unique(lb[fg>0]); ids=ids[ids>0]
    r=np.isin(lb,ids).astype(np.uint8)
    r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,k(3))
    return r
def patchA(f,img):
    d=interp(KFA,f,'A'); poly=(d>0)
    if f<26: return np.zeros((720,1280),np.float32)
    return cv2.GaussianBlur(refine(img,poly).astype(np.float32),(0,0),0.8)
