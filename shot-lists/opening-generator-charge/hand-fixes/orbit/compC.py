# Segment C, frames 71-75: the memorial wall is still in view behind the generator before the orbit turns past it.
# Same pipeline as segment B, with the wall track chained on from f070 (MC_L) and the generator keep-outline carried forward
# by the warning triangle's measured motion (+12 x, -21 y per frame).
import sys,json,cv2,numpy as np
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/'
sys.path.insert(0,D+'tools')
import genB
for _f,(_dx,_dy) in {71:(12,-21),72:(22,-44),73:(30,-66),74:(38,-88),75:(46,-110)}.items():
    genB.KF[_f]=[(x+_dx,y+_dy) for x,y in genB.KF[70]]
genB._C.clear()
import compB as C
MC=json.load(open(D+'mural/MC_L.json')); MX=json.load(open(D+'mural/MC_Lx.json'))
C.MBL['71']=MC['71']                       # f071: SIFT-tracked
for k in ('72','73','74','75'): C.MBL[k]=MX[k]   # f072-075: wall corners on a quadratic fitted to f058-071 (texture runs out as the wall leaves view)
_bg=C.bgwall
C.bgwall=lambda f,side='L',rad=30,step=2,lo=47,hi=75: _bg(f,side,rad,step,lo,hi)
if __name__=='__main__':
    import os; os.makedirs(D+'mural/compC',exist_ok=True)
    for f in [int(x) for x in sys.argv[1:]]:
        src=cv2.imread(D+'handfix/s1/f_%03d.png'%f)
        o=C.comp(f,src); cv2.imwrite(D+'mural/compC/c_%03d.png'%f,o); print(f,flush=True)
