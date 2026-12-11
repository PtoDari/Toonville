# Drained generator: switch off its teal indicator lights (cores plus their spill), by hand, no generator.
import cv2,numpy as np
OFF=np.array([47,24,11],np.float32)   # #0B182F, the unlit lens colour on the approved drained plate (BGR)
def lights_mask(a):
    I=a.astype(np.int32); B,G,R=I[...,0],I[...,1],I[...,2]
    core=((R<45)&(G>80)&(G>=B-10)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(core,8)
    keep=np.zeros_like(core)
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if not(ar>=12 and w*h<=4000 and ar/(w*h)>0.35): continue
        c=(lab==i).astype(np.uint8)
        ring=cv2.dilate(c,np.ones((13,13),np.uint8))-cv2.dilate(c,np.ones((5,5),np.uint8))
        v=a.max(2)[ring>0]
        # a lens sits in a dark slot; crackle bits are wrapped in bright glow
        px=a[c>0].astype(np.float32); mb,mg,mr=px.mean(0)
        green=mg>=mb-6 and mr<35                                          # lenses are teal-green; crackle is cyan-blue (B>G, R~40)
        dark_slot=len(v) and v.mean()<110 and (v>170).mean()<0.05
        lens_col=ar>=60 and ar/(w*h)>0.4                                  # a lens partly behind a bolt
        if green and (dark_slot or lens_col):
            Ii=I[lab==i]; keep[lab==i]=(Ii[:,1]>=Ii[:,0]-8).astype(np.uint8)   # leave any bolt glow merged into it
    return keep
def lights_off(a,dbg=False,k=None):
    if k is None: k=lights_mask(a)
    if k.sum()==0: return a.copy(),k
    f=a.astype(np.float32)
    lum=f.max(2)
    core=cv2.dilate(k,np.ones((5,5),np.uint8)).astype(np.float32)
    # lens: unlit colour, keeping a little of the drawn shading
    sh=np.clip(0.75+0.5*(lum/255.0),0.75,1.2)[...,None]
    lens=OFF[None,None,:]*sh
    ca=cv2.GaussianBlur(core,(0,0),1.2)[...,None]
    out=f*(1-ca)+lens*ca
    # spill: teal glow on the housing round each lens, pulled back to a neutral dark grey of its own brightness
    ring=cv2.GaussianBlur(cv2.dilate(k,np.ones((21,21),np.uint8)).astype(np.float32),(0,0),3)[...,None]
    B,G,R=out[...,0],out[...,1],out[...,2]
    teal=np.clip((np.maximum(G,B)-R-4)/20,0,1)[...,None]*np.clip((G-B+30)/30,0,1)[...,None]
    grey=np.stack([R*0.95+8,R*0.9+6,R*0.85+4],-1)
    w=ring*teal
    out=out*(1-w)+np.minimum(out,grey)*w
    return np.clip(out,0,255).astype(np.uint8),k
if __name__=='__main__':
    import sys
    D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/'
    t=[]
    for f in [int(x) for x in sys.argv[1:]]:
        a=cv2.imread(D+'handfix/s1/f_%03d.png'%f); o,k=lights_off(a)
        ys,xs=np.nonzero(k)
        if len(xs)==0: print(f,'none'); continue
        x0,x1=max(0,xs.min()-60),min(1280,xs.max()+60); y0,y1=max(0,ys.min()-50),min(720,ys.max()+50)
        print(f,'lights px',k.sum(),'box',x0,y0,x1,y1)
        c=np.hstack([a[y0:y1,x0:x1],o[y0:y1,x0:x1]]); s=420/max(c.shape[0],1)
        c=cv2.resize(c,None,fx=min(s,2.5),fy=min(s,2.5)); cv2.putText(c,'f%03d'%f,(5,20),0,0.6,(0,255,0),2); t.append(c)
    W=max(x.shape[1] for x in t)
    cv2.imwrite(D+'mural/lights_test.png',np.vstack([cv2.copyMakeBorder(x,0,4,0,W-x.shape[1],cv2.BORDER_CONSTANT) for x in t]))
