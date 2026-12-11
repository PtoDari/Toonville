import sys; sys.path.insert(0,'tools'); sys.argv=['x']
import cv2,numpy as np, compA2 as C
from genfix import patchA
for f in range(1,47):
    src=cv2.imread('handfix/s1/f_%03d.png'%f); o=C.comp(f,src)
    if f>=26:
        k=patchA(f,src)[...,None]; o=(o*(1-k)+src*k+0.5).astype(np.uint8)
    cv2.imwrite('mural/compA3/c_%03d.png'%f,o); print(f,flush=True)
print('all',flush=True)
