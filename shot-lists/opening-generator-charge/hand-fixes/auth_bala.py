import numpy as np, hashlib
from PIL import Image
D='/tmp/claude-0/-home-user/c6051cdf-310d-5d81-b050-6329e8ef71b1/scratchpad/gen_fix/'
fab=np.load(D+'masks/fab_raw.npy')
def erode(m,n):
    for _ in range(n):
        e=m.copy()
        e[1:,:]&=m[:-1,:]; e[:-1,:]&=m[1:,:]; e[:,1:]&=m[:,:-1]; e[:,:-1]&=m[:,1:]
        m=e
    return m
auth=erode(fab,2)
auth[317:366,1009:1054]=False   # New Era flag plus an 8 px margin stays untouched
auth[540:,:]=False              # nothing below the balaclava's hem
Image.fromarray((auth*255).astype(np.uint8)).save(D+'masks/auth_balaclava_lettering.png')
print('auth pixels', int(auth.sum()))
print('sha256', hashlib.sha256(open(D+'masks/auth_balaclava_lettering.png','rb').read()).hexdigest())
print('source sha256', hashlib.sha256(open(D+'gen/element_fix1.png','rb').read()).hexdigest())
