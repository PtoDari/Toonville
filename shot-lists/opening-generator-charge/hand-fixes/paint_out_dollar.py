import sys, hashlib
import numpy as np
from PIL import Image
from collections import deque
src, out, cmp_out = sys.argv[1:4]
im = Image.open(src).convert('RGB')
a = np.asarray(im).astype(int)
y0, y1, x0, x1 = 632, 690, 210, 258           # box around the stray "$" on his right fist
box = a[y0:y1, x0:x1]
sat = box[..., 0] - box[..., 2]
low = sat < 45                                   # ink reads grey; skin reads red-brown
def grow(seeds):
    g = np.zeros(low.shape, bool); q = deque()
    for sy, sx in seeds:
        if low[sy, sx] and not g[sy, sx]: g[sy, sx] = True; q.append((sy, sx))
    while q:
        y, x = q.popleft()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                ny, nx = y + dy, x + dx
                if 0 <= ny < low.shape[0] and 0 <= nx < low.shape[1] and low[ny, nx] and not g[ny, nx]:
                    g[ny, nx] = True; q.append((ny, nx))
    return g
glyph = grow([(646 - y0, 222 - x0), (658 - y0, 240 - x0)])
assert glyph.any()
mask = glyph.copy()
for _ in range(2):
    m = mask.copy()
    m[1:] |= mask[:-1]; m[:-1] |= mask[1:]; m[:, 1:] |= mask[:, :-1]; m[:, :-1] |= mask[:, 1:]
    mask = m
# keep the mask off the shadow tone at the left edge of the box
assert not mask[:, :3].any(), 'mask reaches the box edge'
lit = (~mask) & (sat >= 45) & (box.mean(2) > 95)
pool = box[lit]
rng = np.random.default_rng(1204)
fill = box.copy()
ys, xs = np.nonzero(mask)
ly, lx = np.nonzero(lit)
for y, x in zip(ys, xs):
    d = (ly - y) ** 2 + (lx - x) ** 2
    near = np.argsort(d)[:40]                    # sample grain from the nearest lit-tone pixels
    pick = near[rng.integers(len(near))]
    fill[y, x] = box[ly[pick], lx[pick]]
b = a.copy(); b[y0:y1, x0:x1] = fill
Image.fromarray(b.astype(np.uint8)).save(out)
diff = np.any(a != b, axis=2)
full_mask = np.zeros(diff.shape, bool); full_mask[y0:y1, x0:x1] = mask
print('changed pixels:', int(diff.sum()), 'outside mask:', int((diff & ~full_mask).sum()))
print('lit tone pool:', len(pool), 'mean', pool.mean(0).round(1))
print('sha256', hashlib.sha256(open(out, 'rb').read()).hexdigest())
c0 = im.crop((140, 500, 340, 760)); c1 = Image.fromarray(b.astype(np.uint8)).crop((140, 500, 340, 760))
cmp_ = Image.new('RGB', (c0.width * 2 + 10, c0.height), (40, 40, 40))
cmp_.paste(c0, (0, 0)); cmp_.paste(c1, (c0.width + 10, 0))
cmp_.resize((cmp_.width * 3, cmp_.height * 3), Image.NEAREST).save(cmp_out)
