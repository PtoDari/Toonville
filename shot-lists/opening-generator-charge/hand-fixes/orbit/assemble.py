# Assemble the 145 hand-fixed frames with the generator's lights switched off.
import sys,os,cv2,numpy as np
sys.path.insert(0,os.path.dirname(__file__)); from lights import lights_mask,lights_off
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/'
os.makedirs(D+'final/f',exist_ok=True)
def comp(f):
    if f<=46: return D+'mural/compA3/c_%03d.png'%f
    if f<=70: return D+'mural/compB/c_%03d.png'%f
    if f<=75: return D+'mural/compC/c_%03d.png'%f       # memorial wall leaving view behind the generator
    if f<=103: return D+'handfix/s1/f_%03d.png'%f
    return D+'mural/compD/c_%03d.png'%f
for f in [int(x) for x in sys.argv[1:]] or range(1,146):
    s=cv2.imread(D+'handfix/s1/f_%03d.png'%f); c=cv2.imread(comp(f))
    k=lights_mask(s)                                  # lights found on the original, where no mural paint exists
    I=s.astype(np.int32); B,G,R=I[...,0],I[...,1],I[...,2]
    lc=((R<45)&(G>80)&(G>=B-6)).astype(np.uint8)       # lens colour only (teal-green), never cyan-blue crackle
    near=cv2.dilate(k,np.ones((61,61),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(lc,8)
    for i in range(1,n):
        if st[i,4]>=8 and near[lab==i].mean()>0.9: k[lab==i]=1   # slivers of the same lights, cut by a leg or a bolt
    o,_=lights_off(c,k=k)
    painted=(np.abs(c.astype(np.int16)-s.astype(np.int16)).max(2)>12)  # pixels the mural pass painted (tiny edits by its blending pass excluded)
    o[painted]=c[painted]
    cv2.imwrite(D+'final/f/f_%03d.png'%f,o)
    print(f,int(k.sum()),int(painted.sum()))
