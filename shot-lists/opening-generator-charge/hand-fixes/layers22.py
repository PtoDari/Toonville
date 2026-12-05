import numpy as np, sys
from PIL import Image
D=sys.argv[1]
FEET_Y,CX,HORIZON,POSED=880,1330,700,1.89
el=np.asarray(Image.open(D+'/element_graded.png')).astype(float)
rgb=el[...,:3]; A=el[...,3]/255; H,W=A.shape
fig=A>0.5
ys,xs=np.where(fig); top,bot=ys.min(),ys.max()
# the two soles: the figure's columns in its lowest 14 rows, split at the gap between the shoes
low=fig[bot-13:bot+1].any(0); cols=np.where(low)[0]
gaps=np.where(np.diff(cols)>5)[0]
assert len(gaps)==1, gaps
L0,L1=cols[0],cols[gaps[0]]; R0,R1=cols[gaps[0]+1],cols[-1]
mid=(L0+L1+R0+R1)/4
target=(FEET_Y-HORIZON)*POSED/0.4; s=target/(bot-top+1)
ew,eh=round(W*s),round(H*s); ox=round(CX-mid*s); oy=round(FEET_Y-(bot+1)*s)
print('soles',(L0,L1),(R0,R1),'scale',round(s,4),'size',ew,eh,'offset',ox,oy,'height px',round(target))
def rs(a): return np.asarray(Image.fromarray(a.astype(np.float32)).resize((ew,eh),Image.LANCZOS)).astype(float)
Ar=np.clip(rs(A),0,1); Ar[Ar<2/255]=0
pmr=np.stack([np.clip(rs(rgb[...,i]*A),0,255) for i in range(3)],2)*(Ar>0)[...,None]
soles=[(ox+(L0+L1)/2*s,(L1-L0)*s),(ox+(R0+R1)/2*s,(R1-R0)*s)]
print('soles on plate (centre x, width)',[(round(a,1),round(b,1)) for a,b in soles])
np.savez(D+'/layers22.npz',Ar=Ar,pmr=pmr,ox=ox,oy=oy,ew=ew,eh=eh,soles=np.array(soles))
