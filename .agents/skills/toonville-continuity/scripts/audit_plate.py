#!/usr/bin/env python3
"""Verify that RGB pixels outside a full-frame alpha/edit mask are unchanged.
Requires Pillow and NumPy. Exit 0 = pass, 1 = mismatch, 2 = invalid input.
"""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('plate', type=Path)
p.add_argument('composite', type=Path)
p.add_argument('mask', type=Path, help='Full-frame L mask or RGBA image with actual alpha; nonzero is affected.')
p.add_argument('--kind', choices=['composite','revision'], default='composite')
a = p.parse_args()
try:
    with Image.open(a.plate) as src, Image.open(a.composite) as out, Image.open(a.mask) as mask:
        if src.format != 'PNG' or out.format != 'PNG' or mask.format != 'PNG':
            raise ValueError('Use lossless PNG source, output and mask.')
        if src.size != (1920,1080) or out.size != src.size or mask.size != src.size:
            raise ValueError('Source, output and mask must all be 1920x1080.')
        if src.mode not in ('RGB','RGBA') or out.mode not in ('RGB','RGBA'):
            raise ValueError('Source and output must be RGB or RGBA.')
        if 'A' in mask.getbands(): m = np.asarray(mask.getchannel('A'))
        elif mask.mode in ('L','1'): m = np.asarray(mask)
        else: raise ValueError('Mask must have an alpha channel or be grayscale/binary.')
        x = np.asarray(src.convert('RGBA')); y = np.asarray(out.convert('RGBA'))
        affected = m > 0
        if affected.all() or not affected.any():
            raise ValueError('Mask must contain both affected and unaffected pixels.')
        changed = np.any(x != y, axis=2)
        outside = int(np.count_nonzero(changed & ~affected))
        report = {'kind':a.kind,'status':'PASS' if outside == 0 else 'FAIL',
                  'resolution':[1920,1080], 'affected_mask_pixels':int(affected.sum()),
                  'changed_pixels_inside_mask':int(np.count_nonzero(changed & affected)),
                  'changed_pixels_outside_mask':outside,
                  'sha256':{k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in [('plate',a.plate),('output',a.composite),('mask',a.mask)]},
                  'limitation':'Only tests pixel equality outside supplied mask; mask validity, visual continuity and canon require separate review.'}
    print(json.dumps(report,indent=2)); sys.exit(0 if outside == 0 else 1)
except (OSError,ValueError) as e:
    print(json.dumps({'status':'NOT VERIFIED','error':str(e)})); sys.exit(2)
