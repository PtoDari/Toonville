# The clip's start and end frames on flat chroma green, built with no generator from the
# approved keyframes' own element layers, so the clip starts and ends on Ozzy exactly as in
# KF01 and KF02. Usage:
#   python3 -I clip_green_frames.py <KF01 graded element: drafts/ozzy-charged-element-cut-graded-DRAFT.png> \
#       <KF02 layers: layers22.npz, written by layers22.py> <output folder>
import numpy as np, hashlib, sys
from PIL import Image
EL,LAYERS,O=sys.argv[1],sys.argv[2],sys.argv[3].rstrip('/')+'/'
G=np.array([0,177,64.0])   # #00B140
FEET_Y,CX,HORIZON=880,1330,700
# KF01: the same scale and offset as compose_v02.py, Ozzy only (no crackle, no crackle light)
el=np.asarray(Image.open(EL)).astype(float)
rgb=el[...,:3]; A=el[...,3]/255; H,W=A.shape
figH=2328-117; target=(FEET_Y-HORIZON)*1.82/0.4; s=target/figH
ew,eh=round(W*s),round(H*s); ox=round(CX-886*s); oy=round(FEET_Y-2328*s)
def rs(a,size):
    return np.asarray(Image.fromarray(a.astype(np.float32)).resize(size,Image.LANCZOS)).astype(float)
pm=rgb*A[...,None]
Ar=np.clip(rs(A,(ew,eh)),0,1); Ar[Ar<2/255]=0
pmr=np.stack([np.clip(rs(pm[...,i],(ew,eh)),0,255) for i in range(3)],2)
def place(ox,oy,Ar,pmr,name):
    out=np.tile(G,(1080,1920,1)); eh,ew=Ar.shape
    reg=(slice(oy,oy+eh),slice(ox,ox+ew))
    out[reg]=pmr+out[reg]*(1-Ar[...,None])
    p=O+name; Image.fromarray(np.round(np.clip(out,0,255)).astype(np.uint8)).save(p)
    print(name,'offset',ox,oy,'size',ew,eh,'sha256',hashlib.sha256(open(p,'rb').read()).hexdigest())
place(ox,oy,Ar,pmr,'EP01_Generator_Charge_Clip_Start_Green_DRAFT_1920x1080.png')
# KF02: the exact layers compose22.py used
z=np.load(LAYERS)
place(int(z['ox']),int(z['oy']),z['Ar'],z['pmr'],'EP01_Generator_Charge_Clip_End_Green_DRAFT_1920x1080.png')
