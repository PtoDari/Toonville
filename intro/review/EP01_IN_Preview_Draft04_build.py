"""EP01 intro preview, Draft 04: the approved Draft 03 cut, kept exactly as it
is, starting 4 seconds later, so 4 seconds of starfield and comets play before
the first word, and the title holds 3 seconds longer at the end. 120 seconds,
four 30-second clips. New comets are added only in the added seconds.
Non-generative editing only.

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
LEAD = 4.0          # starfield and comets before the narration's first word
OLD_TOTAL = 113.0   # the approved Draft 03's length
TOTAL = 120.0       # four 30-second clips, IN01 to IN04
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
# Draft 03's card timing, unchanged, 4 seconds later
fin = [(a + LEAD, b + LEAD) for a, b in fin]
fout = [(a + LEAD, b + LEAD) for a, b in fout]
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
# one direction, top right to bottom left, like the painted streaks
# (degrees, screen space, y down: 145 travels left and down)
ANG, JIT = 145.0, 6.0
# the comet in Ozzy's electric indigo, as the narrator says "Ozzy"
OZZY_T = 105.65                 # onset of "Ozzy" in the narration take
CLEAR = (105.25, 108.30)        # no other comet on screen around it
INDIGO = np.array([111, 0, 255]) / 255.0      # #6F00FF
LAV = np.array([184, 150, 255]) / 255.0       # tail near the head, toward white
HOT = np.array([240, 232, 255]) / 255.0       # head core, white-hot bloom

def crossing(P, d, margin):
    """distances back to the entry edge and on to the exit edge, plus margin"""
    def to_edge(dirv):
        ts = []
        for k, lim in ((0, W), (1, H)):
            if dirv[k] > 1e-6: ts.append((lim - P[k]) / dirv[k])
            elif dirv[k] < -1e-6: ts.append(-P[k] / dirv[k])
        return min(ts) + margin
    return to_edge(-d), to_edge(d)

C = np.array([W / 2, H / 2])
comets = []
t = 0.3
last_o = None
while t < OLD_TOTAL - 3.0:              # Draft 03's approved schedule
    ang = math.radians(ANG + rng.uniform(-JIT, JIT))
    d = np.array([math.cos(ang), math.sin(ang)])
    n = np.array([-d[1], d[0]])
    proj = [np.dot(np.array(c), n) for c in ((0, 0), (W, 0), (0, H), (W, H))]
    lo, hi = min(proj), max(proj)
    while True:                     # spread the paths across the sky
        u = rng.uniform(0.22, 0.78)
        if last_o is None or abs(u - last_o) > 0.14:
            break
    last_o = u
    o = lo + u * (hi - lo)
    P = C + (o - np.dot(C, n)) * n
    L = rng.uniform(300, 470)
    back, fwd = crossing(P, d, 30)
    start = P - d * back
    speed = rng.uniform(650, 900)
    dur = (back + fwd + L) / speed           # head leaves, then the tail
    if t < CLEAR[1] and t + dur > CLEAR[0]:
        t = CLEAR[1]
        continue
    comets.append(dict(t0=t, dur=dur, start=start, d=d, speed=speed, L=L,
                       bright=rng.uniform(0.85, 1.0), width=rng.uniform(2.6, 3.6),
                       u=u, src='draft03'))
    t += rng.uniform(0.9, 1.9)
for c in comets:                           # same comets, 4 seconds later
    c['t0'] += LEAD

# new comets, by the same rules, only in the added seconds
rng2 = np.random.default_rng(20261205)

def make(t0, u, r):
    ang = math.radians(ANG + r.uniform(-JIT, JIT))
    d = np.array([math.cos(ang), math.sin(ang)])
    n = np.array([-d[1], d[0]])
    proj = [np.dot(np.array(c), n) for c in ((0, 0), (W, 0), (0, H), (W, H))]
    lo, hi = min(proj), max(proj)
    P = C + (lo + u * (hi - lo) - np.dot(C, n)) * n
    L = r.uniform(300, 470)
    back, fwd = crossing(P, d, 30)
    speed = r.uniform(650, 900)
    return dict(t0=t0, dur=(back + fwd + L) / speed, start=P - d * back, d=d, speed=speed,
                L=L, bright=r.uniform(0.85, 1.0), width=r.uniform(2.6, 3.6), u=u, src='added')

def pick_u(r, avoid):
    while True:
        u = r.uniform(0.22, 0.78)
        if all(abs(u - a) > 0.14 for a in avoid):
            return u

first, last = comets[0], comets[-1]
# lead-in: from 0.3 s, ending at least 0.9 s before Draft 03's first comet
ts, t = [], 0.3
while t <= first['t0'] - 0.9:
    ts.append(t); t += rng2.uniform(0.9, 1.9)
lead, prev = [], None
for i, t0 in enumerate(ts):
    avoid = ([prev] if prev is not None else []) + ([first['u']] if i == len(ts) - 1 else [])
    prev = pick_u(rng2, avoid)
    lead.append(make(t0, prev, rng2))
# title hold: after Draft 03's last comet, starting before TOTAL - 3 s
tail, prev, t = [], last['u'], last['t0'] + rng2.uniform(0.9, 1.9)
while t < TOTAL - 3.0:
    prev = pick_u(rng2, [prev])
    tail.append(make(t, prev, rng2))
    t += rng2.uniform(0.9, 1.9)
comets = lead + comets + tail

# the Ozzy comet: path through the middle of "OZZY:", head entering at the word
od = np.array([math.cos(math.radians(ANG)), math.sin(math.radians(ANG))])
OP = np.array([640.0, 300.0])
oback, ofwd = crossing(OP, od, 0)
OSPEED, OL = 820.0, 720.0
ozzy = dict(t0=OZZY_T + LEAD, start=OP - od * oback, d=od, speed=OSPEED, L=OL,
            dur=(oback + ofwd + OL + 60) / OSPEED, width=7.0)

def draw_comet(frame, cm, t):
    u = (t - cm['t0']) / cm['dur']
    if u < 0 or u > 1:
        return
    env = cm['bright']
    trav = cm['speed'] * (t - cm['t0'])
    head = cm['start'] + cm['d'] * trav
    Lc = cm['L']
    tail = head - cm['d'] * Lc
    pad = 34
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
    f = np.clip(s / Lc, 0, 1)
    on = (s >= 0) & (s <= Lc)
    wdt = cm['width'] * (1.0 - 0.65 * f)
    core = np.where(on, (1 - f) ** 1.4, 0.0) * np.exp(-(p / wdt) ** 2)
    glow = np.where(on, (1 - f) ** 2.0, 0.0) * np.exp(-(p / (wdt * 3.2)) ** 2) * 0.35
    col = TAIL0[None, None, :] * (1 - f[..., None]) + TAIL1[None, None, :] * f[..., None]
    light = core[..., None] * col + glow[..., None] * HALO[None, None, :]
    light += 1.2 * np.exp(-r2 / 4.0 ** 2)[..., None] * HEAD[None, None, :]
    light += 0.55 * np.exp(-r2 / 15.0 ** 2)[..., None] * HALO[None, None, :]
    light *= env * behind[y0:y1, x0:x1, None]
    light = np.clip(light, 0, 1)
    reg = frame[y0:y1, x0:x1]
    frame[y0:y1, x0:x1] = 1 - (1 - reg) * (1 - light)

def draw_ozzy(frame, cm, t):
    if not (0 <= t - cm['t0'] <= cm['dur']):
        return
    trav = cm['speed'] * (t - cm['t0'])
    head = cm['start'] + cm['d'] * trav
    Lc = cm['L']
    tail = head - cm['d'] * Lc
    pad = 90
    x0 = int(max(0, math.floor(min(head[0], tail[0]) - pad)))
    x1 = int(min(W, math.ceil(max(head[0], tail[0]) + pad)))
    y0 = int(max(0, math.floor(min(head[1], tail[1]) - pad)))
    y1 = int(min(H, math.ceil(max(head[1], tail[1]) + pad)))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    rx, ry = xx + 0.5 - head[0], yy + 0.5 - head[1]
    s = -(rx * cm['d'][0] + ry * cm['d'][1])
    p = rx * -cm['d'][1] + ry * cm['d'][0]
    r2 = rx * rx + ry * ry
    f = np.clip(s / Lc, 0, 1)
    on = (s >= 0) & (s <= Lc)
    wdt = cm['width'] * (1.0 - 0.7 * f)
    core = np.where(on, (1 - f) ** 1.2, 0.0) * np.exp(-(p / wdt) ** 2)
    glow = np.where(on, (1 - f) ** 1.6, 0.0) * np.exp(-(p / (wdt * 4.0)) ** 2) * 0.75
    k = np.clip(f * 2.5, 0, 1)[..., None]           # lavender near the head, indigo along
    col = LAV[None, None, :] * (1 - k) + INDIGO[None, None, :] * k
    light = core[..., None] * col + glow[..., None] * INDIGO[None, None, :]
    light += 1.3 * np.exp(-r2 / 7.0 ** 2)[..., None] * HOT[None, None, :]
    light += 0.9 * np.exp(-r2 / 24.0 ** 2)[..., None] * INDIGO[None, None, :]
    light += 0.35 * np.exp(-r2 / 60.0 ** 2)[..., None] * INDIGO[None, None, :]
    light *= behind[y0:y1, x0:x1, None]
    light = np.clip(light, 0, 1)
    reg = frame[y0:y1, x0:x1]
    frame[y0:y1, x0:x1] = 1 - (1 - reg) * (1 - light)

def render(t):
    fr = bg.copy()
    for cm in comets:
        draw_comet(fr, cm, t)
    draw_ozzy(fr, ozzy, t)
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
    print('ozzy t0 %.2f dur %.2f start %s' % (ozzy['t0'], ozzy['dur'], ozzy['start'].round(1)))
    print('added:', [(round(c['t0'], 2), round(c['dur'], 2), round(c['u'], 2)) for c in comets if c['src'] == 'added'])
    print('draft03 first/last:', round(comets[len(lead)]['t0'], 3), round(comets[len(lead)]['u'], 2),
          round(comets[-len(tail) - 1]['t0'], 3) if tail else None)
    for t in STILLS:
        Image.fromarray(render(t)).save(OUT.replace('.mp4', '_t%06.2f.png' % t))
    sys.exit(0)

json.dump(dict(lead_in_s=LEAD, total_s=TOTAL, cards=[dict(card=i + 1, fade_in=fin[i], fade_out=fout[i]) for i in range(len(fin))],
               comets=[dict(t0=round(c['t0'], 3), dur=round(c['dur'], 3),
                            angle_deg=round(math.degrees(math.atan2(c['d'][1], c['d'][0])), 1),
                            start=[round(v, 1) for v in c['start']], length_px=round(c['L'], 1),
                            source=c['src'])
                       for c in comets],
               ozzy_comet=dict(t0=round(ozzy['t0'], 3), dur=round(ozzy['dur'], 3), angle_deg=ANG,
                               start=[round(v, 1) for v in ozzy['start']], length_px=OL,
                               speed_px_s=OSPEED, colour='#6F00FF')),
          open(OUT.replace('.mp4', '_timing.json'), 'w'), indent=1)

cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
       '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
       '-i', I + 'audio/EP01_IN_Narration_Skye_Take01_DRAFT.wav',
       '-filter_complex', f'[1:a]adelay=delays={int(LEAD * 1000)}:all=1,apad=whole_dur={TOTAL}[a]', '-map', '0:v', '-map', '[a]',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '192k', '-t', str(TOTAL), '-movflags', '+faststart', OUT]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
N = int(round(TOTAL * FPS))
for n in range(N):
    pr.stdin.write(render(n / FPS).tobytes())
pr.stdin.close()
sys.exit(pr.wait())
