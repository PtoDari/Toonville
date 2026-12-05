import numpy as np, hashlib, sys
from PIL import Image
D=sys.argv[1]
REV=D+'/EP01_Generator_Charge_KF02_Plate_Rev02_Contact_Reflection_DRAFT_1920x1080.png'
P=np.asarray(Image.open(REV).convert('RGB')).astype(float); H,W,_=P.shape
z=np.load(D+'/layers22.npz'); ox,oy,ew,eh=[int(z[k]) for k in ('ox','oy','ew','eh')]
Ar,pmr=z['Ar'],z['pmr']
mask=np.zeros((H,W),bool); mask[oy:oy+eh,ox:ox+ew]=Ar>0
mp=D+'/EP01_Generator_Charge_KF02_Mask_1920x1080.png'
Image.fromarray((mask*255).astype(np.uint8)).save(mp)
print('mask sha256 (declared before compositing)',hashlib.sha256(open(mp,'rb').read()).hexdigest(),'px',int(mask.sum()))
out=P.copy(); reg=(slice(oy,oy+eh),slice(ox,ox+ew))
out[reg]=pmr+out[reg]*(1-Ar[...,None])
res=np.where(mask[...,None],np.round(np.clip(out,0,255)),P).astype(np.uint8)
op=D+'/EP01_Generator_Charge_KF02_Ozzy_Chip_Line_V01_DRAFT_1920x1080.png'
Image.fromarray(res).save(op)
print('keyframe sha256',hashlib.sha256(open(op,'rb').read()).hexdigest())
# union mask against the drained plate: his mask and the revision's mask together
rm=np.asarray(Image.open(D+'/plate_rev02_mask.png'))>0
um=D+'/EP01_Generator_Charge_KF02_V01_Union_Mask_1920x1080.png'
Image.fromarray(((mask|rm)*255).astype(np.uint8)).save(um)
print('union mask sha256',hashlib.sha256(open(um,'rb').read()).hexdigest())
Image.open(op).resize((960,540),Image.LANCZOS).save(D+'/kf02_small.png')
Image.open(op).crop((1060,0,1640,960)).save(D+'/kf02_figure.png')
