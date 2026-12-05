"""EP01 intro preview: approved card text timed to the narration, over the
approved background, with drawn comet copies streaking behind the text and
behind the gold constellation. Non-generative editing only.

usage: python3 -I intro_preview.py REPO OUT.mp4 [--stills t1,t2,...]
"""
import sys, csv, json, math, subprocess
import numpy as np
from PIL import Image

REPO, OUT = sys.argv[1], sys.argv[2]
STILLS = None
if len(sys.argv) > 3 and sys.argv[3] == '--stills':
    STILLS = [float(x) for x in sys.argv[4].split(',')]

W, H, FPS = 1280, 720, 60
TOTAL = 113.0
I = REPO + '/intro/'

def load_rgb(p):
    im = Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

def load_rgba_premul(p):
    im = Image.open(p).convert('RGBA').convert('RGBa').resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255.0
    return a[..., :3], a[..., 3]

bg = load_rgb(I + 'Intro_Space_GoldLepus_V02_DRAFT_1920x1080.png')
_, lepus_a = load_rgba_premul(I + 'Intro_Lepus_Gold_V02_Overlay_DRAFT.png')
behind = 1.0 - np.clip(lepus_a, 0, 1)   # comets pass behind the constellation

# ---- cards -------------------------------------------------------------
rows = list(csv.DictReader(open(I + 'Narration_Card_Manifest.csv', encoding='utf-8')))
layers = []
for r in rows:
    name = r['text_layer'].split('/')[-1]
    rgb, a = load_rgba_premul(I + name)
    ys, xs = np.nonzero(a > 0)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    layers.append((rgb[y0:y1, x0:x1].copy(), a[y0:y1, x0:x1].copy(), y0, x0))

# pauses between cards (start, end) in the narration take, seconds
PAUSES = [(8.14, 8.61), (20.55, 21.03), (28.19, 28.66), (36.74, 37.14),
          (42.78, 43.20), (48.76, 49.31), (57.13, 57.52), (64.09, 64.55),
          (74.43, 74.77), (79.95, 80.40), (86.85, 87.23), (93.03, 93.40),
          (95.56, 96.02), (99.17, 99.62), (104.32, 104.76), (105.52, 105.64)]
# each card: fade in (a,b), fade out (c,d)
fin = [(1.70, 2.40)]
fout = []
for i, (p0, p1) in enumerate(PAUSES):
    m = (p0 + p1) / 2
    if i == len(PAUSES) - 1:           # "This is..." -> title, tight gap
        fout.append((105.38, 105.60)); fin.append((105.50, 105.95))
    else:
        fout.append((p0 - 0.10, m)); fin.append((m, p1 + 0.05))
fout.append((TOTAL - 1.0, TOTAL))       # title fades with the picture

def ramp(t, a, b):
    return 0.0 if t <= a else 1.0 if t >= b else (t - a) / (b - a)

def card_w(i, t):
    return ramp(t, *fin[i]) * (1.0 - ramp(t, *fout[i]))

# ---- comets ------------------------------------------------------------
HEAD = np.array([255, 255, 254]) / 255.0      # sampled from painted head
TAIL0 = np.array([210, 240, 255]) / 255.0     # sampled near the head
TAIL1 = np.array([143, 180, 223]) / 255.0     # sampled mid-tail
HALO = np.array([190, 215, 255]) / 255.0

rng = np.random.default_rng(20261204)
DIRS = [(145, 3), (35, 3), (168, 2), (12, 2), (115, 1.5), (65, 1.5), (205, 1), (-25, 1)]
angs, wts = zip(*DIRS)
wts = np.array(wts) / sum(wts)
comets = []
t = 0.6
last = None
while t < TOTAL - 2.5:
    k = rng.choice(len(angs), p=wts)
    while k == last:
        k = rng.choice(len(angs), p=wts)
    last = k
    ang = math.radians(angs[k] + rng.uniform(-9, 9))
    d = np.array([math.cos(ang), math.sin(ang)])
    dur = rng.uniform(0.9, 1.6)
    speed = rng.uniform(650, 1100)
    travel = speed * dur
    c = np.array([rng.uniform(0.12, 0.88) * W, rng.uniform(0.12, 0.85) * H])
    start = c - d * travel / 2
    comets.append(dict(t0=t, dur=dur, start=start, d=d, speed=speed,
                       L=rng.uniform(70, 170), bright=rng.uniform(0.55, 1.0),
                       width=rng.uniform(1.1, 1.6)))
    t += rng.uniform(1.1, 2.5)

def draw_comet(frame, cm, t):
    u = (t - cm['t0']) / cm['dur']
    if u < 0 or u > 1:
        return
    env = cm['bright'] * min(1.0, u / 0.15) * (1.0 - max(0.0, (u - 0.7) / 0.3))
    trav = cm['speed'] * (t - cm['t0'])
    head = cm['start'] + cm['d'] * trav
    Lc = min(cm['L'], trav)
    tail = head - cm['d'] * Lc
    pad = 12
    x0 = int(max(0, math.floor(min(head[0], tail[0]) - pad)))
    x1 = int(min(W, math.ceil(max(head[0], tail[0]) + pad)))
    y0 = int(max(0, math.floor(min(head[1], tail[1]) - pad)))
    y1 = int(min(H, math.ceil(max(head[1], tail[1]) + pad)))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    rx, ry = xx + 0.5 - head[0], yy + 0.5 - head[1]
    s = -(rx * cm['d'][0] + ry * cm['d'][1])        # along tail, 0 at head
    p = rx * -cm['d'][1] + ry * cm['d'][0]          # across
    r2 = rx * rx + ry * ry
    Lc = max(Lc, 1.0)
    f = np.clip(s / Lc, 0, 1)
    wdt = cm['width'] * (1.0 - 0.6 * f)
    tail_i = np.where((s >= 0) & (s <= Lc), (1 - f) ** 1.6, 0.0) * np.exp(-(p / wdt) ** 2)
    col = TAIL0[None, None, :] * (1 - f[..., None]) + TAIL1[None, None, :] * f[..., None]
    light = tail_i[..., None] * col
    light += np.exp(-r2 / 2.2 ** 2)[..., None] * HEAD[None, None, :]
    light += 0.35 * np.exp(-r2 / 7.0 ** 2)[..., None] * HALO[None, None, :]
    light *= env * behind[y0:y1, x0:x1, None]
    light = np.clip(light, 0, 1)
    reg = frame[y0:y1, x0:x1]
    frame[y0:y1, x0:x1] = 1 - (1 - reg) * (1 - light)

def render(t):
    fr = bg.copy()
    for cm in comets:
        draw_comet(fr, cm, t)
    for i, (rgb, a, y0, x0) in enumerate(layers):
        w = card_w(i, t)
        if w <= 0:
            continue
        h, wd = a.shape
        reg = fr[y0:y0 + h, x0:x0 + wd]
        fr[y0:y0 + h, x0:x0 + wd] = reg * (1 - a[..., None] * w) + rgb * w
    k = min(1.0, t / 1.0) * (1.0 - ramp(t, TOTAL - 1.0, TOTAL))
    if k < 1.0:
        fr *= k
    return (np.clip(fr, 0, 1) * 255 + 0.5).astype(np.uint8)

if STILLS:
    print([(round(c["t0"],2),round(c["dur"],2)) for c in comets])
    for t in STILLS:
        Image.fromarray(render(t)).save(OUT.replace('.mp4', '_t%06.2f.png' % t))
    sys.exit(0)

json.dump(dict(cards=[dict(card=i + 1, fade_in=fin[i], fade_out=fout[i]) for i in range(len(fin))],
               comets=[dict(t0=round(c['t0'], 3), dur=round(c['dur'], 3),
                            angle_deg=round(math.degrees(math.atan2(c['d'][1], c['d'][0])), 1),
                            start=[round(v, 1) for v in c['start']], length_px=round(c['L'], 1))
                       for c in comets]),
          open(OUT.replace('.mp4', '_timing.json'), 'w'), indent=1)

cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
       '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
       '-i', I + 'audio/EP01_IN_Narration_Skye_Take01_DRAFT.wav',
       '-filter_complex', f'[1:a]apad=whole_dur={TOTAL}[a]', '-map', '0:v', '-map', '[a]',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '192k', '-t', str(TOTAL), '-movflags', '+faststart', OUT]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
N = int(round(TOTAL * FPS))
for n in range(N):
    pr.stdin.write(render(n / FPS).tobytes())
pr.stdin.close()
sys.exit(pr.wait())
