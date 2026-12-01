# 24 little winter pictures of Gaston (and friends) for the Advent calendar. 112 x 84 each -> advent_pics.json + contact sheet.
import json, re, math, random, io, base64
from lib import G
from PIL import Image, ImageDraw, ImageFont
W, H = 112, 84
K = '#3a2414'
HM = json.load(open('ham2.json')); XH = json.load(open('xmas_hat.json')); AN = json.load(open('../mock2/animals3.json'))
SNOW, SNOW2, SNOW3 = '#ffffff', '#e4eef8', '#c4d4e6'
SKY, SKY2, SKY3 = '#bfe3f7', '#d4ecfa', '#e6f4fc'
NIGHT, NIGHT2, NIGHT3 = '#1c2450', '#243064', '#2e3c78'
WD, WD2, WD3 = '#a8683c', '#7a4428', '#c88a50'
RED, RED2, RED3 = '#d8483c', '#a8302a', '#f07a6a'
GRN, GRN2, GRN3 = '#4e8a4a', '#2e5e34', '#7ab05a'
YEL, YEL2 = '#ffd84a', '#e8a830'
BLU, BLU2, BLU3 = '#4a7ac8', '#2e5498', '#7aa8e8'
CRM = '#fff6e0'

def svgblit(g, svg, ox, oy, flip=False, w=48):
    for col, d in re.findall(r'<path fill="(#[0-9a-fA-F]{6})" d="([^"]*)"', svg):
        for x, y, ww, hh in re.findall(r'M(-?\d+) (-?\d+)h(\d+)v(\d+)', d):
            for yy in range(int(y), int(y) + int(hh)):
                for xx in range(int(x), int(x) + int(ww)):
                    X = ox + (w - 1 - xx if flip else xx)
                    g.put(X, oy + yy, col)
def ham(g, cx, bottom, parts, flip=False):
    w, h = HM['size'][parts[0]]
    for k in parts:
        if k in HM['art']: svgblit(g, HM['art'][k], cx - w // 2, bottom - h, flip, w)
    if parts[0] in ('body', 'back0'): svgblit(g, XH['hat_back' if parts[0] == 'back0' else 'hat'], cx - w // 2, bottom - h)   # the Santa hat, always in December
    return cx - w // 2, bottom - h        # origin of the sprite, for hats and scarves
def animal(g, k, cx, bottom, flip=False):
    # tails that run into the sprite's edge (fox, squirrel, mouse, hedgehog) get a rounded tip, so nothing looks cut off
    vb = [int(v) for v in AN[k]['vb'].split()]; w, h = vb[2], vb[3]
    t = G(w + 8, h); svgblit(t, AN[k]['svg'], 4, 0, False, w)
    for edge, dirn in ((4 + w - 1, 1), (4, -1)):
        rows = [y for y in range(h) if t.p[y][edge] and t.p[y][edge] != K]
        if not rows: continue
        segs = []; cur = [rows[0]]
        for y in rows[1:]:
            if y == cur[-1] + 1: cur.append(y)
            else: segs.append(cur); cur = [y]
        segs.append(cur)
        add = G(w + 8, h)
        for sg in segs:
            cy, hh = (sg[0] + sg[-1]) / 2, max(1, len(sg) / 2)
            for y in sg:
                L = int(round(3.4 * max(0, 1 - ((y - cy) / (hh + .5)) ** 2) ** .5))
                for i in range(1, L + 1): add.put(edge + dirn * i, y, t.p[y][edge])
        add.outline(K)
        for y in range(h):
            for x in range(w + 8):
                if add.p[y][x] and not t.p[y][x]: t.p[y][x] = add.p[y][x]
        for y in sg if False else []: pass
    for y in range(h):
        for x in range(w + 8):
            c = t.p[y][x]
            if c: g.put(cx - w // 2 - 4 + ((w + 7 - x) if flip else x), bottom - h + y, c)
    return cx - w // 2, bottom - h
def FACE(eyes='happy', mouth='smile', paws='down', ears='up', extra=()):
    return ['body', 'ears_' + ears, 'cheeks_s', 'eyes_' + eyes, 'nose', 'mouth_' + mouth, 'whisk0', 'blush', 'paws_' + paws] + list(extra)
def ell(g, cx, cy, rx, ry, c):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1: g.put(x, y, c)
def line(g, x0, y0, x1, y1, c):
    n = max(abs(x1 - x0), abs(y1 - y0)) or 1
    for i in range(n + 1): g.put(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)
def lay(fn):
    l = G(W, H); fn(l); l.outline(K); return l
def comp(g, *ls):
    for l in ls:
        for y in range(H):
            for x in range(W):
                if l.p[y][x] is not None: g.p[y][x] = l.p[y][x]
    return g
def sprite(g, fn):   # draw something that already carries its outline (hamster, animals) on top
    l = G(W, H); fn(l); comp(g, l)

# ---------------- backgrounds
def sky_day(g, horizon=52):
    for y in range(H):
        for x in range(W): g.p[y][x] = SKY if y < 18 else SKY2 if y < 34 else SKY3
def hills(g, y0=50, c=('#dce8f4', '#c8d8ea')):
    for x in range(W):
        h1 = int(y0 - 6 - 5 * math.sin(x / 17) - 3 * math.sin(x / 7 + 1))
        for y in range(h1, H): g.p[y][x] = c[1] if y < h1 + 1 else c[0]
def pines(g, xs, base, rnd):
    def f(l):
        for x in xs:
            h = rnd.randint(14, 20)
            for k in range(h):
                hw = (k * 6) // h + 1
                l.rect(x - hw, base - h + k, x + hw, base - h + k, GRN2 if (k % 4) < 2 else '#3e6e42')
            for k in range(0, h, 4): l.rect(x - (k * 6) // h, base - h + k, x + (k * 6) // h, base - h + k, SNOW)
            l.rect(x, base, x, base + 2, WD2)
    return lay(f)
def ground(g, y0=60, wave=2):
    for x in range(W):
        top = int(y0 + wave * math.sin(x / 11))
        for y in range(top, H): g.p[y][x] = SNOW3 if y == top else SNOW2 if y < top + 2 else SNOW
def night(g):
    rnd = random.Random(3)
    for y in range(H):
        for x in range(W): g.p[y][x] = NIGHT if y < 22 else NIGHT2 if y < 40 else NIGHT3
    for i in range(30): g.put(rnd.randint(0, W - 1), rnd.randint(0, 44), '#fff6c8' if i % 3 else '#ffffff')
def moon(g, x, y):
    ell(g, x, y, 5, 5, '#fff6c8'); ell(g, x + 2, y - 1, 4, 4, None)
def flakes(g, n=26, seed=1, area=(0, 0, W, H), dark=False):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.randint(area[0], area[2] - 1), rnd.randint(area[1], area[3] - 1)
        g.put(x, y, SNOW)
        if i % 4 == 0: g.put(x - 1, y, SNOW); g.put(x + 1, y, SNOW); g.put(x, y - 1, SNOW); g.put(x, y + 1, SNOW)
def room(g, wall='#f4dcc0', wall2='#ead0b0', floor_y=62):
    for y in range(H):
        for x in range(W):
            if y < floor_y: g.p[y][x] = wall2 if (x // 6 + y // 6) % 2 == 0 and (x % 6 == 0 or y % 6 == 0) else wall
            else: g.p[y][x] = WD3 if (y - floor_y) % 6 else WD
    g.rect(0, floor_y - 2, W - 1, floor_y - 1, '#fff6e8'); g.rect(0, floor_y, W - 1, floor_y, K)
def window(g, x0, y0, w=30, h=26, night_=False):
    def f(l):
        l.rect(x0, y0, x0 + w, y0 + h, WD)
        for y in range(y0 + 2, y0 + h - 1):
            for x in range(x0 + 2, x0 + w - 1): l.put(x, y, NIGHT2 if night_ else SKY2)
        for x in range(x0 + 2, x0 + w - 1):
            for y in range(y0 + h - 7, y0 + h - 1): l.put(x, y, SNOW)
        l.rect(x0 + w // 2, y0, x0 + w // 2, y0 + h, WD); l.rect(x0, y0 + h // 2, x0 + w, y0 + h // 2, WD)
        l.rect(x0 - 2, y0 + h, x0 + w + 2, y0 + h + 2, WD3)
        rnd = random.Random(x0)
        for i in range(10): l.put(rnd.randint(x0 + 3, x0 + w - 3), rnd.randint(y0 + 3, y0 + h - 8), SNOW)
    return lay(f)

# ---------------- props on the hamster
def hat(l, ox, oy, c=RED, c2=RED2, band=CRM):
    return   # replaced by the Santa hat
def _knit_hat(l, ox, oy, c=RED, c2=RED2, band=CRM):
    for y in range(3, 10):
        hw = [6, 9, 11, 12, 12, 13, 13][y - 3]
        l.rect(ox + 24 - hw, oy + y, ox + 23 + hw, oy + y, c if (y + 0) % 2 else c2 if y < 6 else c)
    l.rect(ox + 10, oy + 9, ox + 37, oy + 11, band)
    for x in range(ox + 11, ox + 37, 3): l.put(x, oy + 10, '#e8d8b8')
    ell(l, ox + 24, oy + 2, 2.6, 2.6, band)
def scarf(l, ox, oy, c=GRN, c2=GRN3):
    l.rect(ox + 9, oy + 27, ox + 38, oy + 30, c)
    for x in range(ox + 10, ox + 38, 4): l.rect(x, oy + 27, x + 1, oy + 30, c2)
    l.rect(ox + 30, oy + 30, ox + 34, oy + 39, c); l.rect(ox + 30, oy + 33, ox + 34, oy + 33, c2); l.rect(ox + 30, oy + 36, ox + 34, oy + 36, c2)
    for x in range(ox + 30, ox + 35, 2): l.put(x, oy + 40, c)
def earmuffs(l, ox, oy, c='#e8706a'):
    return
def _earmuffs(l, ox, oy, c='#e8706a'):
    for x in range(ox + 11, ox + 37): l.put(x, oy + 2 + int(abs(x - ox - 24) * .25), '#8a8a96')
    ell(l, ox + 9, oy + 9, 4, 4.5, c); ell(l, ox + 38, oy + 9, 4, 4.5, c)
def mug(l, x, y, c='#e8f0f8', drink='#8a5030'):
    l.rect(x, y, x + 9, y + 9, c); l.rect(x + 1, y, x + 8, y + 1, drink); l.rect(x + 10, y + 2, x + 11, y + 6, c)
    l.rect(x + 2, y + 4, x + 7, y + 5, RED3)
def steam(g, x, y):
    for k in range(3):
        for j in range(6): g.put(x + k * 3 + (1 if (j // 2) % 2 else 0), y - j, '#ffffff')

PICS = []
def pic(title):
    def deco(fn): PICS.append((title, fn)); return fn
    return deco

# ---------------- small helpers for busier scenes
def fence(g, y, x0=0, x1=W, c=WD3):
    def f(l):
        l.rect(x0, y + 3, x1 - 1, y + 4, c); l.rect(x0, y + 8, x1 - 1, y + 9, c)
        for x in range(x0 + 2, x1, 8): l.rect(x, y, x + 2, y + 13, c); l.rect(x, y - 1, x + 2, y - 1, SNOW)
        l.rect(x0, y + 2, x1 - 1, y + 2, SNOW)
    return lay(f)
def bird(l, x, y, c=RED, belly='#f0a070', flip=False):     # a tiny round bird, 7 x 5
    d = -1 if flip else 1
    ell(l, x, y, 3.2, 2.6, c); l.put(x + 2 * d, y - 1, K); l.put(x + 4 * d, y, '#f0a030'); l.rect(x - 1, y + 1, x + 1, y + 1, belly)
    l.put(x - 4 * d, y - 1, c); l.put(x, y + 3, K); l.put(x + 1, y + 3, K)
def lights(g, y0, amp=3, step=7, seed=0):
    for x in range(W):
        y = int(y0 + amp * math.sin(x / 9 + seed)); g.put(x, y, '#4a3a2a')
        if x % step == 3: ell(g, x, y + 2, 1.4, 1.6, (YEL, RED3, '#7ab05a', '#7aa8e8', '#f8a8d8')[(x // step) % 5])
def frame(l, x, y, w, h, inner):
    l.rect(x, y, x + w, y + h, WD2); l.rect(x + 1, y + 1, x + w - 1, y + h - 1, inner)
def plant(l, x, y):
    l.poly([(x - 4, y), (x + 4, y), (x + 3, y + 6), (x - 3, y + 6)], '#c86a3a')
    for dx, dy in ((-3, -3), (0, -6), (3, -3), (-1, -4), (2, -5)): ell(l, x + dx, y + dy, 2, 1.5, GRN)
def shelf(l, x, y, w, items):
    l.rect(x, y, x + w, y + 1, WD2)
    for i, c in enumerate(items):
        xx = x + 2 + i * 6
        if c == 'jar': l.rect(xx, y - 6, xx + 4, y - 1, '#e8f0f8'); l.rect(xx, y - 4, xx + 4, y - 1, (RED, YEL2, '#a85a30')[i % 3]); l.rect(xx, y - 7, xx + 4, y - 7, WD3)
        elif c == 'book': l.rect(xx, y - 7, xx + 1, y - 1, (BLU, RED, GRN)[i % 3]); l.rect(xx + 2, y - 6, xx + 3, y - 1, (YEL2, BLU2, RED2)[i % 3])
        elif c == 'plant': plant(l, xx + 2, y - 7)
        elif c == 'cup': l.rect(xx, y - 4, xx + 3, y - 1, '#f4d8e0'); l.put(xx + 4, y - 3, '#f4d8e0')
def mouse(l, x, y, flip=False):     # tiny mouse, 9 x 6
    d = -1 if flip else 1
    ell(l, x, y, 4, 2.8, '#a8a0a8'); ell(l, x + 3 * d, y - 3, 1.8, 1.8, '#c8b8c0'); l.put(x + 3 * d, y - 3, '#f0a8b8')
    l.put(x + 4 * d, y - 1, K); l.put(x + 6 * d, y, '#f0a8b8'); line(l, x - 4 * d, y + 1, x - 8 * d, y - 1, '#c8a8b0')
def sparkles(g, pts):
    for x, y in pts:
        for d in (-1, 1): g.put(x + d, y, '#ffffff'); g.put(x, y + d, '#ffffff')
        g.put(x, y, YEL)
def footprints(g, pts):
    for x, y in pts: ell(g, x, y, 1.3, .9, SNOW3); ell(g, x + 3, y - 1, 1.3, .9, SNOW3)
def houses(g, base, night_=True):
    def f(l):
        for i, (x, w, h) in enumerate(((2, 16, 14), (20, 14, 18), (38, 18, 12), (70, 16, 16), (90, 18, 13))):
            l.rect(x, base - h, x + w, base, ('#6a4a5a', '#5a4a6a', '#7a5a5a')[i % 3])
            l.poly([(x - 2, base - h), (x + w // 2, base - h - 7), (x + w + 2, base - h)], SNOW)
            for wx in range(x + 3, x + w - 2, 6): l.rect(wx, base - h + 4, wx + 2, base - h + 6, YEL if night_ else SKY2)
    return lay(f)

def ground_detail(g, y0=60, seed=0):
    ground(g, y0); rnd = random.Random(seed)
    for i in range(14): x = rnd.randint(0, W - 4); y = rnd.randint(y0 + 4, H - 2); g.rect(x, y, x + rnd.randint(2, 5), y, SNOW2)
    for i in range(6): g.put(rnd.randint(0, W - 1), rnd.randint(y0 + 3, H - 1), '#ffffff')

@pic("Erster Schnee")
def p1(g):
    sky_day(g); hills(g, 50); comp(g, pines(g, [8, 17, 95, 104], 48, random.Random(1))); comp(g, fence(g, 48)); ground_detail(g, 60, 1)
    def bits(l):
        bird(l, 14, 33); bird(l, 98, 34, '#4a7ac8', '#f4f0d0', True)
        l.rect(84, 52, 86, 64, WD2); l.poly([(80, 52), (90, 52), (88, 50), (82, 50)], '#7a4428')   # bird house post
        l.rect(81, 44, 89, 51, WD3); l.poly([(79, 45), (85, 40), (91, 45)], RED); l.rect(84, 47, 86, 49, K); l.rect(80, 44, 90, 44, SNOW)
    comp(g, lay(bits))
    footprints(g, [(20, 78), (26, 74), (32, 79)])
    sprite(g, lambda l: ham(l, 56, 82, FACE('wide', 'open', 'up')))
    flakes(g, 40, 1); sparkles(g, [(40, 66), (92, 70)])
@pic("Schneemann bauen")
def p2(g):
    sky_day(g); hills(g, 50); comp(g, pines(g, [104], 46, random.Random(2))); ground_detail(g, 60, 2)
    def sm(l):
        ell(l, 84, 70, 13, 10, SNOW); ell(l, 84, 54, 10, 8, SNOW); ell(l, 84, 40, 7, 7, SNOW)
        for (x, y) in ((82, 38), (87, 38), (84, 52), (84, 56), (84, 60)): l.put(x, y, K)
        l.rect(85, 41, 90, 41, '#f08a30'); l.rect(85, 42, 88, 42, '#f08a30')
        line(l, 74, 52, 64, 44, WD2); line(l, 94, 52, 103, 45, WD2); line(l, 67, 46, 65, 42, WD2); line(l, 100, 46, 101, 42, WD2)
        ell(l, 103, 44, 2.4, 2.4, RED); l.rect(77, 46, 91, 48, BLU); l.rect(88, 48, 91, 56, BLU); l.rect(88, 51, 91, 51, BLU3)
        l.rect(77, 31, 91, 33, K); l.rect(79, 25, 89, 31, '#4a3a5a'); l.rect(79, 29, 89, 29, RED)
        ell(l, 66, 76, 5, 3.6, SNOW); ell(l, 60, 79, 3, 2.2, SNOW)                          # extra snowballs
        l.poly([(4, 70), (18, 70), (16, 78), (6, 78)], '#c8a070'); l.rect(5, 66, 17, 70, '#f08a30')   # carrot basket
        for x in range(7, 17, 3): l.rect(x, 64, x, 66, GRN)
    comp(g, lay(sm))
    def h(l):
        ox, oy = ham(l, 36, 82, FACE('happy', 'grin', 'up')); hat(l, ox, oy); scarf(l, ox, oy, RED, RED3)
    sprite(g, h); comp(g, lay(lambda l: bird(l, 84, 23, RED, '#f0a070', True))); flakes(g, 18, 2)
@pic("Heißer Kakao")
def p3(g):
    room(g, '#f4dcc0', '#ead0b0'); comp(g, window(g, 70, 8))
    def deco(l):
        plant(l, 76, 34); l.rect(92, 31, 96, 34, '#f4d8e0'); frame(l, 8, 10, 18, 14, '#bfe3f7'); l.rect(10, 18, 24, 22, SNOW); ell(l, 17, 14, 3, 3, YEL)
        shelf(l, 30, 22, 30, ['book', 'book', 'cup', 'jar', 'plant'])
        l.rect(66, 60, 108, 64, WD); l.rect(70, 64, 72, 78, WD2); l.rect(102, 64, 104, 78, WD2)    # little table
        ell(l, 86, 58, 8, 2.4, '#f4f4f8'); 
        for x in (81, 86, 91): ell(l, x, 56, 2, 1.5, '#d89a50')
    comp(g, lay(deco)); flakes(g, 8, 3, (72, 10, 99, 28))
    def rug(l): ell(l, 40, 78, 34, 5, '#7aa8c8'); ell(l, 40, 78, 26, 3.4, '#c8e0f0')
    comp(g, lay(rug))
    sprite(g, lambda l: ham(l, 40, 80, ['body', 'ears_up', 'cheeks_s', 'eyes_happy', 'nose', 'mouth_smile', 'whisk0', 'blush', 'blanket0']))
    comp(g, lay(lambda l: mug(l, 35, 58))); steam(g, 37, 56); comp(g, lay(lambda l: mouse(l, 96, 77, True)))
@pic("Schlittenfahrt")
def p4(g):
    sky_day(g); hills(g, 40, ('#e8f0f8', '#d0dcec')); comp(g, pines(g, [6, 14, 98, 107], 44, random.Random(4)))
    for x in range(W):
        top = int(46 + abs(x - 56) * .08)
        for y in range(top, H): g.p[y][x] = SNOW3 if y == top else SNOW
    for k in range(5): line(g, 22 - k * 3, 58 + k * 4, 34 - k * 2, 66 + k * 3, SNOW3); line(g, 90 + k * 3, 58 + k * 4, 78 + k * 2, 66 + k * 3, SNOW3)
    def h(l):
        ox, oy = ham(l, 56, 72, FACE('wide', 'grin', 'up')); hat(l, ox, oy, BLU, BLU2); scarf(l, ox, oy, RED, RED3)
    sprite(g, h)
    def sled(l):    # the sled seen from the front, Gaston sits in it
        l.rect(30, 66, 82, 74, WD); l.rect(30, 66, 82, 67, WD3)
        for x in range(34, 80, 6): l.rect(x, 68, x + 3, 73, WD3)
        l.rect(28, 74, 32, 80, '#8a8a96'); l.rect(80, 74, 84, 80, '#8a8a96'); l.rect(24, 79, 36, 80, '#8a8a96'); l.rect(76, 79, 88, 80, '#8a8a96')
        line(l, 34, 66, 26, 54, '#c8463c'); line(l, 78, 66, 86, 54, '#c8463c')
    comp(g, lay(sled))
    for x, y in ((20, 80), (92, 80), (16, 76), (96, 76), (24, 83), (88, 83)): ell(g, x, y, 2, 1.5, SNOW)
    flakes(g, 16, 4)
@pic("Eislaufen mit Pinguin")
def p5(g):
    sky_day(g); hills(g, 42); comp(g, pines(g, [6, 14, 96, 106], 40, random.Random(5)))
    for y in range(44, H):
        for x in range(W): g.p[y][x] = '#bfe0f0' if (x + y * 2) % 23 else '#e8f6ff'
    for x in range(W): g.p[44][x] = SNOW; g.p[45][x] = SNOW2
    for (x, y) in ((8, 70), (60, 80), (30, 58), (90, 62)): line(g, x, y, x + 16, y - 4, '#ffffff'); line(g, x + 4, y + 2, x + 18, y - 1, '#d8eef8')
    def bench(l):
        l.rect(4, 48, 26, 50, WD); l.rect(6, 50, 7, 56, WD2); l.rect(23, 50, 24, 56, WD2); l.rect(4, 47, 26, 47, SNOW)
        l.rect(10, 45, 14, 47, RED); l.rect(16, 45, 20, 47, RED)        # mittens on the bench
        l.rect(88, 46, 89, 56, WD2); l.rect(89, 46, 98, 50, YEL)         # little flag
    comp(g, lay(bench))
    def fish(l): l.rect(62, 70, 66, 71, '#7a9ab8'); l.put(61, 70, '#7a9ab8'); l.put(67, 69, '#7a9ab8'); l.put(67, 72, '#7a9ab8')
    f = G(W, H); fish(f); comp(g, f)
    sprite(g, lambda l: animal(l, 'peng', 82, 78))
    def h(l):
        ox, oy = ham(l, 36, 78, FACE('happy', 'grin', 'side_l')); scarf(l, ox, oy, BLU, BLU3); earmuffs(l, ox, oy, '#f8a8d8')
    sprite(g, h)
    def sk(l):
        for x in (24, 40): l.rect(x, 78, x + 9, 79, '#c8c8d0'); l.rect(x + 1, 76, x + 7, 77, '#f4f4f8')
    comp(g, lay(sk)); sparkles(g, [(50, 60), (100, 74)])
@pic("Schneeballschlacht")
def p6(g):
    sky_day(g); hills(g, 48); comp(g, pines(g, [52, 60], 46, random.Random(6))); ground_detail(g, 58, 6)
    def tree(l): l.rect(104, 20, 108, 60, WD2); line(l, 104, 30, 94, 22, WD2); l.rect(94, 21, 100, 21, SNOW); l.rect(104, 19, 108, 19, SNOW)
    comp(g, lay(tree)); comp(g, lay(lambda l: bird(l, 97, 19, RED, '#f0a070', True)))
    def fort(l):
        for i in range(7): ell(l, 74 + (i % 4) * 8, 72 - (i // 4) * 6, 5, 4, SNOW if i % 2 else SNOW2)
    sprite(g, lambda l: animal(l, 'squirrel', 88, 74, flip=True)); comp(g, lay(fort))
    def pile(l):
        for i, (x, y) in enumerate(((6, 78), (12, 78), (9, 74), (18, 79))): ell(l, x, y, 3, 3, SNOW)
    comp(g, lay(pile))
    sprite(g, lambda l: ham(l, 36, 82, FACE('happy', 'teeth', 'up')))
    def balls(l): ell(l, 36, 34, 3.4, 3.4, SNOW); ell(l, 62, 30, 3, 3, SNOW); ell(l, 52, 50, 2.4, 2.4, SNOW)
    comp(g, lay(balls))
    for k in range(4): g.put(57 - k * 3, 31 + k, SNOW3); g.put(66 + k, 28 - k, '#ffffff')
    flakes(g, 10, 6)
@pic("Plätzchen backen")
def p7(g):
    room(g, '#f8e8d0', '#f0dcc0', 58); comp(g, window(g, 74, 6, 28, 22))
    def wall(l):
        shelf(l, 6, 22, 40, ['jar', 'jar', 'jar', 'cup', 'plant', 'jar'])
        for i, x in enumerate((52, 58, 64)): l.rect(x, 10, x, 14, '#8a8a96'); ell(l, x, 17, 2.4, 3, ('#c8c8d0', '#e8a830', '#c86a3a')[i])
    comp(g, lay(wall))
    def counter(l):
        l.rect(0, 62, W - 1, 83, '#e8dcc8'); l.rect(0, 60, W - 1, 62, WD3)
        for x in range(0, W, 12): l.rect(x, 64, x, 83, '#d8ccb8')
        l.rect(58, 61, 106, 66, '#8a8a96'); l.rect(59, 61, 105, 62, '#b8b8c4')
        l.rect(4, 52, 18, 61, '#f4f4f8'); l.rect(4, 52, 18, 53, '#ffffff'); l.rect(6, 50, 16, 52, '#e8c8a0')
        l.rect(20, 58, 44, 60, '#e8c8a0'); l.rect(24, 57, 40, 57, '#d8b890'); l.rect(16, 58, 19, 59, WD); l.rect(45, 58, 48, 59, WD)
    comp(g, lay(counter))
    def ck(l):
        for i, (x, y) in enumerate(((64, 57), (75, 56), (86, 57), (97, 56))):
            if i % 2 == 0:
                l.poly([(x, y - 5), (x + 2, y - 1), (x + 5, y - 1), (x + 3, y + 1), (x + 4, y + 5), (x, y + 3), (x - 4, y + 5), (x - 3, y + 1), (x - 5, y - 1), (x - 2, y - 1)], '#e0a050')
                l.put(x, y, '#ffffff'); l.put(x - 2, y + 2, RED3); l.put(x + 2, y + 2, '#7aa8e8')
            else:
                ell(l, x, y, 4.5, 4.5, '#e0a050'); ell(l, x + 2, y - 2, 3.6, 3.6, None); l.put(x - 2, y + 1, '#ffffff'); l.put(x - 1, y + 3, '#ffffff')
    comp(g, lay(ck))
    def h(l):
        ox, oy = ham(l, 34, 82, FACE('happy', 'grin', 'hold'))
        for d in ((15, 13), (16, 13), (16, 14), (31, 16), (32, 16)): l.put(ox + d[0], oy + d[1], '#ffffff')
    sprite(g, h)
    for (x, y) in ((22, 48), (26, 46), (30, 49), (18, 45)): g.put(x, y, '#ffffff')
@pic("Vogelfutter")
def p8(g):
    sky_day(g); hills(g, 52); comp(g, fence(g, 52, 50, W)); ground_detail(g, 64, 8)
    def tree(l):
        l.rect(4, 6, 10, 83, WD2); l.rect(10, 18, 80, 21, WD2); l.rect(4, 6, 6, 83, WD); l.rect(10, 17, 80, 17, SNOW); line(l, 50, 18, 60, 8, WD2); l.rect(56, 8, 61, 8, SNOW)
        l.rect(64, 22, 64, 28, K); l.poly([(56, 29), (72, 29), (68, 34), (60, 34)], WD3); l.rect(58, 34, 70, 38, WD)
        for x in range(59, 70, 2): l.put(x, 35, YEL2)
        l.rect(30, 22, 30, 30, K); ell(l, 30, 33, 3, 3, '#d8b878')
        for (x, y) in ((61, 41), (64, 44), (66, 47), (62, 50)): l.put(x, y, YEL2)
    comp(g, lay(tree))
    comp(g, lay(lambda l: (bird(l, 40, 15, '#4a7ac8', '#f4f0d0'), bird(l, 70, 15, RED, '#f0a070', True), bird(l, 33, 38, '#e8c040', '#f4f0d0'))))
    sprite(g, lambda l: animal(l, 'robin', 92, 74, flip=True))
    sprite(g, lambda l: ham(l, 40, 82, FACE('happy', 'smile', 'up')))
    flakes(g, 12, 8)
@pic("Lesen am Kamin")
def p9(g):
    room(g, '#e8d0c0', '#dcc0b0')
    def fire(l):
        l.rect(62, 18, 108, 61, '#b8685a'); l.rect(60, 15, 110, 19, WD2)
        for y in range(22, 61, 4):
            for x in range(62, 108):
                if (x + (y // 4) * 4) % 8 == 0: l.put(x, y, '#9a5248')
        l.rect(72, 34, 98, 61, '#3a2a2a')
        l.poly([(76, 60), (80, 44), (84, 54), (86, 40), (90, 54), (93, 46), (96, 60)], '#f08a24'); l.poly([(80, 60), (83, 50), (86, 56), (89, 48), (92, 60)], YEL)
        l.rect(74, 58, 96, 60, WD2)
        l.rect(66, 8, 70, 15, '#e8e0d0'); ell(l, 68, 7, 1, 1.5, YEL); l.rect(98, 8, 102, 15, '#e8e0d0'); ell(l, 100, 7, 1, 1.5, YEL)   # candles on the mantel
        ell(l, 84, 10, 4, 4, '#f4f0e8'); l.put(84, 8, K); l.put(85, 10, K); l.rect(80, 14, 88, 15, WD3)          # mantel clock
        l.poly([(100, 62), (110, 62), (109, 74), (101, 74)], '#c8a070'); 
        for x in (102, 105, 108): l.rect(x, 58, x + 1, 62, WD)     # log basket
    comp(g, lay(fire))
    def wall(l): frame(l, 10, 10, 20, 16, '#a8c8e0'); l.poly([(12, 24), (20, 14), (28, 24)], '#ffffff'); shelf(l, 34, 20, 22, ['book', 'book', 'plant'])
    comp(g, lay(wall))
    def rug(l): ell(l, 44, 76, 36, 5.5, '#c8463c'); ell(l, 44, 76, 30, 4, '#e8b84a'); ell(l, 44, 76, 22, 2.6, '#c8463c')
    comp(g, lay(rug))
    def h(l):
        ox, oy = ham(l, 40, 80, FACE('down', 'smile', 'hold')); svgblit(l, HM['art']['book_open'], ox + 13, oy + 26)
    sprite(g, h); comp(g, lay(lambda l: mouse(l, 66, 76)))
@pic("Schal stricken")
def p10(g):
    room(g, '#e0e8d8', '#d4dcc8'); comp(g, window(g, 74, 6))
    def wall(l):
        shelf(l, 6, 18, 30, ['jar', 'book', 'book', 'plant', 'cup'])
        frame(l, 44, 10, 16, 12, '#f8e0b0'); ell(l, 52, 16, 3, 3, RED3)
        l.rect(66, 46, 110, 50, '#a8c090'); l.rect(66, 50, 110, 64, '#c8dcb4'); l.rect(68, 64, 70, 70, WD2); l.rect(106, 64, 108, 70, WD2)   # couch
    comp(g, lay(wall)); flakes(g, 8, 10, (76, 8, 103, 26))
    def basket(l):
        l.poly([(78, 64), (102, 64), (100, 78), (80, 78)], WD3)
        for x in range(80, 100, 3): l.rect(x, 65, x, 77, WD)
        ell(l, 84, 62, 5, 4, '#e8706a'); ell(l, 94, 61, 5, 4, '#7aa8e8'); ell(l, 89, 58, 4, 3.4, '#a8dc6a')
    comp(g, lay(basket))
    def h(l):
        ox, oy = ham(l, 38, 80, FACE('happy', 'smile', 'hold'))
        l.rect(ox + 12, oy + 30, ox + 35, oy + 38, YEL)
        for x in range(ox + 13, ox + 35, 3): l.rect(x, oy + 31, x, oy + 37, YEL2)
        line(l, ox + 10, oy + 26, ox + 20, oy + 34, '#a8a8b0'); line(l, ox + 38, oy + 26, ox + 28, oy + 34, '#a8a8b0')
        line(l, ox + 35, oy + 35, 62, 74, YEL2); line(l, 62, 74, 82, 64, YEL2)
    sprite(g, h); comp(g, lay(lambda l: mouse(l, 64, 79)))
@pic("Nordlichter")
def p11(g):
    night(g)
    for x in range(W):
        for k, c in enumerate(('#3ac88a', '#5ae8a8', '#8a6ae8')):
            y0 = int(10 + k * 5 + 6 * math.sin(x / 13 + k) + 3 * math.sin(x / 5))
            for y in range(y0, y0 + 4 - k): g.put(x, y, c if (x + y) % 3 else '#a8f8d0')
    line(g, 12, 6, 22, 10, '#ffffff'); g.put(11, 6, YEL)
    hills(g, 58, ('#c8d4ea', '#aab8d8'))
    def sil(l):
        for x, h in ((4, 16), (12, 22), (100, 20), (108, 14)):
            for k in range(h): hw = (k * 5) // h; l.rect(x - hw, 56 - h + k, x + hw, 56 - h + k, '#1a2a3a')
        l.poly([(60, 64), (70, 52), (80, 64)], '#c8463c'); l.rect(68, 58, 72, 64, '#ffd870')      # little tent
    comp(g, lay(sil)); ground_detail(g, 64, 11)
    def owl_back(l):   # the owl seen from behind, looking up at the lights too
        cx, b = 88, 80
        B, B2, B3 = '#8a6440', '#6a4a2c', '#a8845a'
        ell(l, cx, b - 14, 14, 14.5, B)                                          # round body
        for side in (-1, 1): ell(l, cx + side * 9, b - 13, 6.5, 12, B2); ell(l, cx + side * 9, b - 15, 5, 9, '#7a5634')   # folded wings
        for y in range(b - 22, b - 4, 4):
            for side in (-1, 1): l.put(cx + side * 9, y, B2); l.put(cx + side * 10, y + 1, B2)
        ell(l, cx, b - 32, 12, 10, B)                                            # head, a little wider than tall
        l.poly([(cx - 11, b - 36), (cx - 10, b - 45), (cx - 5, b - 40)], B); l.poly([(cx + 11, b - 36), (cx + 10, b - 45), (cx + 5, b - 40)], B)   # ear tufts
        l.rect(cx - 6, b - 41, cx + 6, b - 41, B3)
        for (x, y) in ((cx - 5, b - 36), (cx + 1, b - 37), (cx - 2, b - 31), (cx + 4, b - 32), (cx - 6, b - 27), (cx + 2, b - 26), (cx - 2, b - 18), (cx + 1, b - 10)):
            l.put(x, y, B2); l.put(x + 1, y + 1, B2); l.put(x + 2, y, B2)            # little V-shaped feather marks
        l.poly([(cx - 4, b - 1), (cx + 4, b - 1), (cx + 2, b + 2), (cx - 2, b + 2)], B2)   # tail tip
    comp(g, lay(owl_back))
    sprite(g, lambda l: ham(l, 38, 82, ['back0']))
    def h2(l): ox, oy = 38 - 24, 82 - 52; hat(l, ox, oy + 2, BLU, BLU2)
    comp(g, lay(h2))
@pic("Iglu")
def p12(g):
    sky_day(g); hills(g, 46); comp(g, pines(g, [6, 104], 44, random.Random(12))); ground(g, 64)
    def ig(l):
        for y in range(32, 67):
            for x in range(52, 112):
                if ((x + .5 - 82) / 28) ** 2 + ((y + .5 - 66) / 32) ** 2 <= 1:
                    row = (y - 32) // 5; edge = (y - 32) % 5 == 0 or (x + (row % 2) * 5) % 10 == 0
                    l.put(x, y, SNOW3 if edge else (SNOW2 if x > 92 else SNOW))
        for y in range(46, 67):
            for x in range(70, 95):
                if ((x + .5 - 82) / 11) ** 2 + ((y + .5 - 66) / 18) ** 2 <= 1: l.put(x, y, '#3a4a6a')
        l.rect(100, 30, 101, 40, WD2); l.rect(101, 30, 107, 34, RED)    # flag on the igloo
    comp(g, lay(ig)); ground_detail(g, 66, 12)
    def bits(l):
        l.poly([(4, 72), (16, 72), (15, 80), (5, 80)], '#8a8a96'); l.rect(6, 69, 14, 72, '#7a9ab8'); l.put(8, 68, '#7a9ab8'); l.put(12, 68, '#7a9ab8')   # fish bucket
        for i in range(4): l.rect(46 + (i % 2) * 6, 74 - (i // 2) * 4, 51 + (i % 2) * 6, 77 - (i // 2) * 4, SNOW)   # snow bricks
    comp(g, lay(bits))
    sprite(g, lambda l: animal(l, 'peng', 82, 78))
    def h(l):
        ox, oy = ham(l, 28, 82, FACE('happy', 'grin', 'side_r')); earmuffs(l, ox, oy)
    sprite(g, h); flakes(g, 12, 12)
@pic("Eisfischen mit Otter")
def p13(g):
    sky_day(g); hills(g, 44); comp(g, pines(g, [6, 14, 106], 42, random.Random(13)))
    for y in range(46, H):
        for x in range(W): g.p[y][x] = SNOW if (x * 3 + y) % 17 else SNOW2
    def bits(l):
        l.poly([(92, 50), (104, 38), (112, 50)], '#e8b84a'); l.rect(100, 44, 104, 50, '#8a5a2a')       # little tent
        l.poly([(4, 70), (16, 70), (15, 78), (5, 78)], '#8a8a96'); l.rect(6, 67, 14, 70, '#7a9ab8'); l.put(9, 66, '#7a9ab8')
    comp(g, lay(bits))
    ell(g, 64, 74, 10, 3.4, '#3a6a9a'); ell(g, 64, 74, 8, 2.4, '#4a8ac0'); g.rect(60, 74, 63, 74, '#8ac0e8')
    footprints(g, [(30, 52), (36, 56), (42, 52)])
    sprite(g, lambda l: animal(l, 'otter', 90, 78, flip=True))
    def h(l):
        ox, oy = ham(l, 32, 82, FACE('look_r', 'smile', 'hold')); hat(l, ox, oy, BLU, BLU2)
        line(l, ox + 30, oy + 30, 60, 42, WD2); line(l, 60, 42, 64, 74, '#ffffff'); ell(l, 64, 60, 1, 1.2, RED)
    sprite(g, h); flakes(g, 10, 13)
@pic("Spuren im Schnee")
def p14(g):
    sky_day(g); hills(g, 40); comp(g, pines(g, [6, 16, 30, 86, 98, 108], 44, random.Random(14))); ground_detail(g, 48, 14)
    footprints(g, [(54, 50), (58, 52), (53, 55), (58, 58), (52, 61), (58, 64), (52, 67)])
    footprints(g, [(20, 54), (26, 56), (32, 54)])
    def bits(l):
        l.rect(10, 52, 12, 62, WD2); l.rect(4, 48, 18, 53, WD3); l.rect(4, 47, 18, 47, SNOW)       # signpost
        bird(l, 98, 30, RED, '#f0a070', True)
    comp(g, lay(bits))
    sprite(g, lambda l: animal(l, 'hare', 92, 76, flip=True))
    def h(l):
        ox, oy = ham(l, 56, 84, FACE('happy', 'grin', 'side_l')); scarf(l, ox, oy, RED, RED3); hat(l, ox, oy, GRN, GRN2)
    sprite(g, h); flakes(g, 20, 14)
@pic("Teezeit im Warmen")
def p15(g):
    room(g, '#f0dcd0', '#e4ccc0'); comp(g, window(g, 6, 6))
    def wall(l):
        plant(l, 12, 26); shelf(l, 44, 18, 30, ['cup', 'cup', 'jar', 'book', 'book'])
        frame(l, 82, 8, 16, 14, '#d8e8c8'); ell(l, 90, 15, 4, 3, GRN3)
        l.rect(64, 58, 108, 61, WD); l.rect(68, 61, 70, 78, WD2); l.rect(102, 61, 104, 78, WD2)
        l.rect(76, 50, 88, 58, '#7aa8c8'); l.rect(88, 52, 92, 55, '#7aa8c8'); l.rect(74, 48, 90, 50, '#5a88a8'); l.rect(81, 46, 83, 48, '#5a88a8'); l.rect(73, 53, 75, 55, '#7aa8c8')
        ell(l, 98, 56, 6, 2, '#f4f4f8'); 
        for x in (95, 98, 101): ell(l, x, 54, 1.6, 1.2, '#d89a50')
    comp(g, lay(wall)); steam(g, 79, 45); flakes(g, 8, 15, (8, 8, 35, 24))
    sprite(g, lambda l: ham(l, 40, 80, ['body', 'ears_up', 'cheeks_s', 'eyes_half', 'nose', 'mouth_smile', 'whisk0', 'blush', 'blanket1']))
    comp(g, lay(lambda l: mug(l, 36, 60, '#f4d8e0', '#c87a3a'))); comp(g, lay(lambda l: mouse(l, 86, 77, True)))
@pic("Laternenspaziergang")
def p16(g):
    for y in range(H):
        for x in range(W): g.p[y][x] = '#3a3a78' if y < 20 else '#5a4a88' if y < 36 else '#8a5a90'
    comp(g, houses(g, 58)); lights(g, 26, 2, 6, 1); ground_detail(g, 60, 16); flakes(g, 20, 16)
    sprite(g, lambda l: animal(l, 'fox', 82, 80))
    def lan(l, x, y):
        line(l, x, y + 12, x, y + 20, WD2); l.rect(x - 5, y, x + 5, y + 11, '#f0a040'); l.rect(x - 6, y - 1, x + 6, y, RED2); l.rect(x - 6, y + 11, x + 6, y + 12, RED2); l.rect(x - 2, y + 3, x + 2, y + 8, YEL)
    def h(l):
        ox, oy = ham(l, 36, 82, FACE('happy', 'smile', 'up')); scarf(l, ox, oy, RED, RED3); lan(l, ox + 24, oy - 18)
    sprite(g, h)
    comp(g, lay(lambda l: (line(l, 96, 44, 96, 52, WD2), l.rect(92, 34, 100, 43, '#a8d8f8'), l.rect(91, 33, 101, 33, BLU2), l.rect(94, 37, 98, 41, YEL))))
    for (x, y, r) in ((36, 38, 10), (96, 38, 8)):
        for yy in range(y - r, y + r):
            for xx in range(x - r, x + r):
                if 0 <= xx < W and 0 <= yy < H and (xx - x) ** 2 + (yy - y) ** 2 < r * r and g.p[yy][xx] in ('#3a3a78', '#5a4a88', '#8a5a90'): g.p[yy][xx] = '#a87aa0'
@pic("Geschenke einpacken")
def p17(g):
    room(g, '#e8e0f0', '#dcd4e8')
    def bits(l):
        shelf(l, 8, 20, 30, ['book', 'plant', 'jar', 'cup', 'book']); frame(l, 50, 10, 18, 12, '#f8d8e8'); ell(l, 59, 16, 3, 3, '#e8706a')
        l.rect(66, 56, 86, 74, '#4a8ac8'); l.rect(75, 56, 77, 74, YEL); l.rect(66, 64, 86, 66, YEL); ell(l, 73, 54, 3, 2, YEL); ell(l, 79, 54, 3, 2, YEL)
        l.rect(88, 64, 104, 78, '#e8706a'); l.rect(95, 64, 97, 78, '#7ab05a'); l.rect(88, 70, 104, 71, '#7ab05a')
        l.rect(72, 42, 82, 52, '#a8dc6a'); l.rect(76, 42, 78, 52, RED); ell(l, 77, 40, 2.4, 1.6, RED)
        l.rect(4, 72, 30, 78, '#f4d8a8')
        for x in range(6, 30, 4): l.put(x, 74, RED); l.put(x + 2, 76, '#7ab05a')
        ell(l, 96, 52, 4, 4, '#e8c040'); ell(l, 96, 52, 1.5, 1.5, '#8a6a20')                           # ribbon roll
        line(l, 20, 66, 26, 70, '#8a8a96'); line(l, 26, 66, 20, 70, '#8a8a96'); ell(l, 19, 65, 1.5, 1.5, RED); ell(l, 27, 65, 1.5, 1.5, RED)   # scissors
    comp(g, lay(bits))
    sprite(g, lambda l: ham(l, 42, 80, FACE('happy', 'grin', 'hold')))
@pic("Bratäpfel")
def p18(g):
    room(g, '#f8e4cc', '#f0d8bc')
    def oven(l):
        l.rect(62, 20, 108, 78, '#6a6a78'); l.rect(66, 30, 104, 64, '#2a2a32'); l.rect(68, 32, 102, 62, '#4a2a22')
        for x in (76, 88, 98): ell(l, x, 54, 5, 5, RED); l.rect(x, 47, x, 49, WD2); ell(l, x - 1, 52, 1.5, 1.5, RED3); l.put(x + 1, 46, GRN)
        l.rect(64, 22, 106, 26, '#8a8a96')
        for x in (70, 80, 90, 100): ell(l, x, 24, 1.6, 1.6, '#2a2a32')
        l.rect(66, 68, 104, 70, '#8a8a96')
    comp(g, lay(oven))
    def wall(l):
        shelf(l, 6, 18, 36, ['jar', 'jar', 'cup', 'jar', 'plant', 'jar'])
        l.poly([(6, 66), (24, 66), (22, 76), (8, 76)], '#c8a070')
        for x, y in ((10, 63), (15, 62), (20, 63), (13, 60)): ell(l, x, y, 2.6, 2.6, RED if x != 13 else '#7ab05a')
        l.rect(48, 34, 52, 44, RED2); l.rect(47, 32, 53, 34, '#e8e0d0')             # oven mitt on a hook
    comp(g, lay(wall))
    sprite(g, lambda l: ham(l, 36, 82, FACE('wide', 'open', 'cover')))
    for x in (76, 88): steam(g, x - 2, 44)
@pic("Flocke auf der Nase")
def p19(g):
    sky_day(g); hills(g, 52); comp(g, pines(g, [8, 18, 94, 104], 54, random.Random(19))); comp(g, fence(g, 56)); ground_detail(g, 68, 19)
    comp(g, lay(lambda l: (bird(l, 20, 52, RED, '#f0a070'), bird(l, 92, 53, '#4a7ac8', '#f4f0d0', True))))
    flakes(g, 34, 19)
    def h(l):
        ox, oy = ham(l, 56, 84, FACE('look_l', 'open', 'up')); earmuffs(l, ox, oy, '#7ab05a'); scarf(l, ox, oy, '#f8a8d8', '#ffd0e8')
    sprite(g, h)
    def fl(l):
        x, y = 56, 52
        for d in range(-3, 4): l.put(x + d, y, SNOW); l.put(x, y + d, SNOW)
        for d in (-2, 2): l.put(x + d, y + d, SNOW); l.put(x + d, y - d, SNOW)
    f = G(W, H); fl(f); comp(g, f)
@pic("Ski-Ausflug")
def p20(g):
    sky_day(g); hills(g, 36, ('#e8f0f8', '#d0dcec'))
    def mt(l): l.poly([(30, 40), (52, 14), (76, 40)], '#a8b8d8'); l.poly([(46, 21), (52, 14), (58, 21), (55, 23), (52, 20), (49, 23)], SNOW)
    comp(g, lay(mt))
    for x in range(W):
        top = int(44 + abs(x - 56) * .05)
        for y in range(top, H): g.p[y][x] = SNOW3 if y == top else SNOW
    comp(g, pines(g, [8, 16, 96, 106], 50, random.Random(20)))
    def lift(l): line(l, 0, 20, W - 1, 30, K); l.rect(84, 27, 85, 32, K); l.rect(80, 32, 90, 36, RED)
    comp(g, lay(lift))
    for k in range(4): line(g, 40 - k * 6, 82, 48 - k * 4, 60, SNOW3); line(g, 72 + k * 6, 82, 64 + k * 4, 60, SNOW3)
    def h(l):
        ox, oy = ham(l, 56, 78, FACE('happy', 'grin', 'side_l')); hat(l, ox, oy, RED, RED2); scarf(l, ox, oy, YEL, '#fff0a0')
    sprite(g, h)
    def skis(l):   # skis in a snowplough, seen from the front, poles on both sides
        line(l, 38, 82, 54, 76, BLU); line(l, 38, 83, 54, 77, BLU2); line(l, 74, 82, 58, 76, BLU); line(l, 74, 83, 58, 77, BLU2)
        line(l, 30, 54, 26, 80, '#8a8a96'); ell(l, 26, 80, 2, 1, '#8a8a96'); line(l, 82, 54, 86, 80, '#8a8a96'); ell(l, 86, 80, 2, 1, '#8a8a96')
    comp(g, lay(skis)); flakes(g, 12, 20)
@pic("Maronen mit Freunden")
def p21(g):
    for y in range(H):
        for x in range(W): g.p[y][x] = NIGHT2 if y < 30 else NIGHT3
    rnd = random.Random(21)
    for i in range(16): g.put(rnd.randint(0, W - 1), rnd.randint(0, 30), '#fff6c8')
    lights(g, 10, 3, 7, 2); ground_detail(g, 60, 21)
    def fire(l):
        l.rect(48, 64, 66, 70, '#6a6a78'); l.rect(46, 62, 68, 64, '#8a8a96')
        l.poly([(50, 62), (53, 52), (56, 58), (58, 48), (61, 58), (64, 52), (66, 62)], '#f08a24'); l.poly([(53, 62), (56, 55), (58, 59), (61, 54), (63, 62)], YEL)
        for x in (50, 56, 62): ell(l, x, 64, 2, 1.5, WD2)
        l.rect(44, 76, 70, 80, WD); l.rect(44, 76, 70, 76, WD3)                                        # log bench
        l.rect(70, 64, 76, 70, '#f4d8e0'); l.put(77, 66, '#f4d8e0')
    sprite(g, lambda l: animal(l, 'igel', 94, 80, flip=True))
    comp(g, lay(fire)); comp(g, lay(lambda l: mouse(l, 60, 74)))
    sprite(g, lambda l: ham(l, 22, 82, FACE('happy', 'chew', 'hold')))
    for k in range(10):
        r = 18 - k
        for a in range(0, 360, 20):
            x, y = int(57 + math.cos(math.radians(a)) * r * 1.6), int(56 + math.sin(math.radians(a)) * r)
            if 0 <= x < W and 0 <= y < H and g.p[y][x] in (NIGHT2, NIGHT3) and k > 4: g.p[y][x] = '#3a3a6a' if k < 8 else '#4a4070'
    flakes(g, 10, 21)
@pic("Kuschelschlaf")
def p22(g):
    room(g, '#dcd8ec', '#d0cce4'); comp(g, window(g, 70, 6, night_=True))
    def wall(l):
        shelf(l, 8, 18, 30, ['book', 'book', 'plant', 'cup', 'book']); frame(l, 46, 10, 14, 12, '#2a3a6a'); ell(l, 53, 16, 3, 3, '#fff6c8')
        l.rect(18, 40, 20, 60, '#c8a040'); ell(l, 19, 38, 6, 3, '#f8d8a0')                   # night lamp
    comp(g, lay(wall)); flakes(g, 8, 22, (72, 8, 99, 26))
    def nest(l):
        ell(l, 50, 74, 34, 10, '#c8a878'); ell(l, 50, 72, 30, 7, '#e8d0a0')
        for x in range(18, 84, 4): l.put(x, 77, '#a88858')
    comp(g, lay(nest))
    sprite(g, lambda l: ham(l, 50, 80, ['body', 'ears_up', 'cheeks_s', 'eyes_sleep', 'nose', 'mouth_smile', 'whisk0', 'blush', 'blanket2']))
    def zz(l): svgblit(l, HM['art']['zz'], 72, 36); svgblit(l, HM['art']['zz'], 78, 30); svgblit(l, HM['art']['zz'], 83, 24)
    f = G(W, H); zz(f); comp(g, f); comp(g, lay(lambda l: mouse(l, 96, 78, True)))
@pic("Schneekugel")
def p23(g):
    room(g, '#e8d8f0', '#dccce8', 64); comp(g, window(g, 8, 8, 28, 24))
    def wall(l):
        shelf(l, 44, 18, 30, ['book', 'book', 'plant', 'cup', 'jar']); frame(l, 92, 8, 14, 12, '#f8e0b0'); ell(l, 99, 14, 3, 3, RED3)
        l.rect(68, 58, 108, 61, WD); l.rect(72, 61, 74, 80, WD2); l.rect(102, 61, 104, 80, WD2)          # little table
    comp(g, lay(wall)); flakes(g, 8, 23, (10, 10, 35, 28))
    def globe(l):      # a snow globe on the table: wooden foot, glass ball, a tiny snowy house and pine inside
        l.poly([(78, 58), (98, 58), (96, 52), (80, 52)], WD); l.rect(80, 52, 96, 53, WD3)
        ell(l, 88, 40, 13, 13, '#d4ecfa')
        for y in range(44, 53):
            for x in range(75, 102):
                if l.p[y][x] == '#d4ecfa': l.p[y][x] = SNOW
        l.rect(83, 38, 91, 44, '#c86a4a'); l.poly([(81, 38), (87, 33), (93, 38)], SNOW); l.rect(86, 40, 88, 44, '#5a3a22'); l.put(84, 40, YEL); l.put(90, 40, YEL)
        for k in range(5): l.rect(95 - k // 2, 36 + k * 2, 97 + k // 2, 37 + k * 2, '#3e6e42')
    comp(g, lay(globe))
    rnd = random.Random(23)
    for i in range(14):
        a = rnd.random() * 6.28; r = rnd.random() * 11
        g.put(int(88 + math.cos(a) * r), int(38 + math.sin(a) * r * .8), SNOW)
    for (x, y) in ((80, 31), (81, 31), (80, 32)): g.put(x, y, '#ffffff')
    sparkles(g, [(70, 30), (104, 46)])
    sprite(g, lambda l: ham(l, 40, 82, FACE('look_r', 'open', 'up')))
    comp(g, lay(lambda l: mouse(l, 92, 79, True)))
@pic("Winterfest mit allen")
def p24(g):
    night(g); moon(g, 98, 9); comp(g, houses(g, 54)); ground_detail(g, 60, 24)
    lights(g, 8, 6, 7, 0); lights(g, 22, 3, 6, 2)
    for (x, y) in ((30, 14), (76, 18), (56, 10)):
        for a in range(0, 360, 45): g.put(int(x + math.cos(math.radians(a)) * 4), int(y + math.sin(math.radians(a)) * 4), (YEL, RED3, '#a8f8d0')[(x // 10) % 3])
    sprite(g, lambda l: animal(l, 'owl', 56, 58))
    sprite(g, lambda l: animal(l, 'squirrel', 18, 74))
    sprite(g, lambda l: animal(l, 'hare', 96, 74, flip=True))
    def gifts(l):
        l.rect(70, 72, 80, 80, '#7aa8e8'); l.rect(74, 72, 75, 80, YEL); l.rect(30, 74, 38, 80, '#a8dc6a'); l.rect(33, 74, 34, 80, RED)
    comp(g, lay(gifts))
    sprite(g, lambda l: ham(l, 56, 78, FACE('happy', 'grin', 'up')))
    def cake(l):
        l.rect(46, 72, 66, 82, '#f4d8e0'); l.rect(46, 72, 66, 74, '#ffffff'); l.rect(48, 77, 64, 77, RED3)
        for x in (51, 56, 61): l.rect(x, 66, x, 71, '#7aa8e8'); l.put(x, 65, YEL)
    comp(g, lay(cake))
    rnd = random.Random(240)
    for i in range(24): g.put(rnd.randint(0, W - 1), rnd.randint(30, 70), (YEL, RED3, '#a8f8d0', '#f8a8d8')[i % 4])

def png(g, scale=1):
    im = Image.new('RGB', (W, H)); P = im.load()
    for y in range(H):
        for x in range(W):
            c = g.p[y][x] or '#ffffff'; P[x, y] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    return im
out = []; ims = []
for i, (t, fn) in enumerate(PICS):
    g = G(W, H); fn(g)
    # frame
    im = png(g); ims.append((t, im))
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True); out.append({'t': t, 'img': 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()})
json.dump(out, open('advent_pics.json', 'w'), ensure_ascii=False)
S = 2; cols = 4; FT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
sheet = Image.new('RGB', (cols * (W * S + 16) + 16, 6 * (H * S + 34) + 16), (250, 246, 238)); d = ImageDraw.Draw(sheet)
for i, (t, im) in enumerate(ims):
    x = 16 + (i % cols) * (W * S + 16); y = 16 + (i // cols) * (H * S + 34)
    d.text((x, y), f"{i + 1}. {t}", fill=(58, 36, 20), font=FT); sheet.paste(im.resize((W * S, H * S), Image.NEAREST), (x, y + 18))
sheet.save('winter_sheet.png'); print(len(out), 'pics', sum(len(o['img']) for o in out) // 1024, 'KB')
