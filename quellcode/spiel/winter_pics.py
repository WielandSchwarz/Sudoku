# 24 little winter pictures of Gaston (and friends) for the Advent calendar. 112 x 84 each -> advent_pics.json + contact sheet.
import json, re, math, random, io, base64
from lib import G
from PIL import Image, ImageDraw, ImageFont
W, H = 112, 84
K = '#3a2414'
HM = json.load(open('ham2.json')); AN = json.load(open('../mock2/animals3.json'))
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
    return cx - w // 2, bottom - h        # origin of the sprite, for hats and scarves
def animal(g, k, cx, bottom, flip=False):
    vb = [int(v) for v in AN[k]['vb'].split()]; w, h = vb[2], vb[3]
    svgblit(g, AN[k]['svg'], cx - w // 2, bottom - h, flip, w); return cx - w // 2, bottom - h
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

@pic("Erster Schnee")
def p1(g):
    sky_day(g); hills(g, 54); comp(g, pines(g, [10, 20, 92, 102], 50, random.Random(1))); ground(g, 62)
    sprite(g, lambda l: ham(l, 56, 80, FACE('wide', 'open', 'up')))
    flakes(g, 34, 1); ell(g, 56, 34, 1.2, 1.2, SNOW)
@pic("Schneemann bauen")
def p2(g):
    sky_day(g); hills(g, 52); ground(g, 60)
    def sm(l):
        ell(l, 82, 70, 13, 10, SNOW); ell(l, 82, 54, 10, 8, SNOW); ell(l, 82, 40, 7, 7, SNOW)
        for (x, y) in ((80, 38), (85, 38), (82, 52), (82, 56), (82, 60)): l.put(x, y, K)
        l.rect(83, 41, 88, 41, '#f08a30'); l.rect(83, 42, 86, 42, '#f08a30')
        line(l, 72, 52, 62, 44, WD2); line(l, 92, 52, 102, 45, WD2); line(l, 65, 46, 63, 42, WD2)
        l.rect(75, 46, 89, 48, BLU); l.rect(86, 48, 89, 55, BLU)
        l.rect(76, 31, 88, 33, K); l.rect(78, 26, 86, 31, '#4a3a5a')
    comp(g, lay(sm))
    def h(l):
        ox, oy = ham(l, 36, 80, FACE('happy', 'grin', 'up')); hat(l, ox, oy)
    sprite(g, h); flakes(g, 14, 2)
@pic("Heißer Kakao")
def p3(g):
    room(g); comp(g, window(g, 70, 10, night_=False))
    def h(l):
        ox, oy = ham(l, 40, 80, ['body', 'ears_up', 'cheeks_s', 'eyes_happy', 'nose', 'mouth_smile', 'whisk0', 'blush', 'blanket0'])
    sprite(g, h)
    m = lay(lambda l: mug(l, 35, 58)); comp(g, m); steam(g, 37, 56)
@pic("Schlittenfahrt")
def p4(g):
    sky_day(g)
    for x in range(W):
        top = int(40 + x * .32)
        for y in range(top, H): g.p[y][x] = SNOW3 if y == top else SNOW
    comp(g, pines(g, [96, 106], 64, random.Random(4)))
    def sled(l):
        l.poly([(22, 60), (64, 73), (64, 76), (22, 63)], WD)                     # seat
        for x in range(26, 62, 6): line(l, x, 61 + (x - 22) * 13 // 42, x, 63 + (x - 22) * 13 // 42, WD2)
        line(l, 20, 67, 66, 81, '#8a8a96'); line(l, 20, 68, 66, 82, '#5a5a66')     # runner
        line(l, 66, 81, 69, 78, '#8a8a96'); line(l, 69, 78, 67, 76, '#8a8a96')
        for x in (28, 54): line(l, x, 63 + (x - 22) * 13 // 42, x, 68 + (x - 20) * 14 // 46, WD2)
    sprite(g, lambda l: ham(l, 44, 73, ['walk0']))
    comp(g, lay(sled))
    for k in range(4): line(g, 4 + k * 5, 50 + k * 2, 14 + k * 5, 53 + k * 2, SNOW)
@pic("Eislaufen mit Pinguin")
def p5(g):
    sky_day(g); hills(g, 44); comp(g, pines(g, [6, 16, 100], 42, random.Random(5)))
    for y in range(46, H):
        for x in range(W): g.p[y][x] = '#bfe0f0' if (x + y * 2) % 23 else '#e8f6ff'
    for x in range(W): g.p[46][x] = SNOW; g.p[47][x] = SNOW2
    for (x, y) in ((20, 70), (70, 76), (40, 60)): line(g, x, y, x + 14, y - 3, '#ffffff')
    sprite(g, lambda l: animal(l, 'peng', 80, 78))
    def h(l):
        ox, oy = ham(l, 38, 76, FACE('happy', 'grin', 'side_l')); scarf(l, ox, oy, BLU, BLU3)
    sprite(g, h)
    def sk(l):
        for x in (28, 44): l.rect(x, 76, x + 8, 77, '#c8c8d0'); l.rect(x + 1, 74, x + 6, 75, '#f4f4f8')
    comp(g, lay(sk))
@pic("Schneeballschlacht")
def p6(g):
    sky_day(g); hills(g, 50); ground(g, 60)
    def fort(l):
        for i in range(5): ell(l, 92 + (i % 3) * 7 - 7, 70 - (i // 3) * 6, 5, 4, SNOW)
    sprite(g, lambda l: animal(l, 'squirrel', 88, 74, flip=True)); comp(g, lay(fort))
    sprite(g, lambda l: ham(l, 32, 80, FACE('happy', 'teeth', 'up')))
    def balls(l):
        ell(l, 32, 32, 3.4, 3.4, SNOW); ell(l, 62, 30, 3, 3, SNOW)
    comp(g, lay(balls))
    for k in range(3): g.put(56 - k * 3, 31 + k, SNOW3)
    flakes(g, 8, 6)
@pic("Plätzchen backen")
def p7(g):
    room(g, '#f8e8d0', '#f0dcc0', 58)
    def counter(l):
        l.rect(0, 62, W - 1, 83, '#e8dcc8'); l.rect(0, 60, W - 1, 62, WD3)
        l.rect(56, 62, 104, 68, '#8a8a96'); l.rect(57, 62, 103, 63, '#b8b8c4')
    comp(g, lay(counter))
    def cookies(l):
        l.rect(14, 52, 26, 61, '#f4f4f8'); l.rect(14, 52, 26, 53, '#ffffff'); l.rect(16, 50, 24, 52, '#e8c8a0')   # flour bowl
    comp(g, lay(cookies))
    def ck(l):
        for i, (x, y) in enumerate(((64, 57), (76, 56), (88, 57), (99, 56))):
            if i % 2 == 0:
                l.poly([(x, y - 5), (x + 2, y - 1), (x + 5, y - 1), (x + 3, y + 1), (x + 4, y + 5), (x, y + 3), (x - 4, y + 5), (x - 3, y + 1), (x - 5, y - 1), (x - 2, y - 1)], '#e0a050')
                l.put(x, y, '#ffffff'); l.put(x - 2, y + 2, RED3); l.put(x + 2, y + 2, '#7aa8e8')
            else:
                ell(l, x, y, 4.5, 4.5, '#e0a050'); ell(l, x + 2, y - 2, 3.6, 3.6, None); l.put(x - 2, y + 1, '#ffffff'); l.put(x - 1, y + 3, '#ffffff')
    comp(g, lay(ck))
    def h(l):
        ox, oy = ham(l, 40, 80, FACE('happy', 'grin', 'hold'))
        l.put(ox + 15, oy + 13, '#ffffff'); l.put(ox + 16, oy + 13, '#ffffff'); l.put(ox + 16, oy + 14, '#ffffff')
    sprite(g, h)
    for (x, y) in ((70, 54), (90, 53), (66, 52)): g.put(x, y, '#ffffff')
@pic("Vogelfutter")
def p8(g):
    sky_day(g); ground(g, 64)
    def tree(l):
        l.rect(4, 10, 10, 83, WD2); l.rect(10, 22, W - 20, 25, WD2); l.rect(4, 10, 6, 83, WD)
        l.rect(10, 21, W - 20, 21, SNOW)
        l.rect(74, 26, 74, 32, K); l.poly([(66, 33), (82, 33), (78, 38), (70, 38)], WD3); l.rect(68, 38, 80, 42, WD)
        for x in range(69, 80, 2): l.put(x, 39, YEL2)
    comp(g, lay(tree))
    sprite(g, lambda l: animal(l, 'robin', 92, 72, flip=True))
    sprite(g, lambda l: ham(l, 40, 82, FACE('happy', 'smile', 'up', extra=['seed'])))
    flakes(g, 10, 8)
@pic("Lesen am Kamin")
def p9(g):
    room(g, '#e8d0c0', '#dcc0b0')
    def fire(l):
        l.rect(66, 18, 108, 61, '#b8685a'); l.rect(64, 16, 110, 20, WD2)
        for y in range(22, 61, 4):
            for x in range(66, 108):
                if (x + (y // 4) * 4) % 8 == 0: l.put(x, y, '#9a5248')
        l.rect(74, 34, 100, 61, '#3a2a2a')
        l.poly([(78, 60), (82, 44), (86, 54), (88, 40), (92, 54), (95, 46), (98, 60)], '#f08a24'); l.poly([(82, 60), (85, 50), (88, 56), (91, 48), (94, 60)], YEL)
        l.rect(76, 58, 98, 60, WD2)
    comp(g, lay(fire))
    def rug(l): ell(l, 44, 76, 34, 5, '#c8463c'); ell(l, 44, 76, 28, 3.6, '#e8b84a')
    comp(g, lay(rug))
    def h(l):
        ox, oy = ham(l, 42, 80, FACE('down', 'smile', 'hold')); svgblit(l, HM['art']['book_open'], ox + 13, oy + 26)
    sprite(g, h)
@pic("Schal stricken")
def p10(g):
    room(g, '#e0e8d8', '#d4dcc8'); comp(g, window(g, 74, 8))
    def basket(l):
        l.poly([(76, 66), (100, 66), (98, 78), (78, 78)], WD3);
        for x in range(78, 98, 3): l.rect(x, 67, x, 77, WD)
        ell(l, 82, 64, 5, 4, '#e8706a'); ell(l, 92, 63, 5, 4, '#7aa8e8')
    comp(g, lay(basket))
    def h(l):
        ox, oy = ham(l, 40, 80, FACE('happy', 'smile', 'hold'))
        l.rect(ox + 12, oy + 30, ox + 35, oy + 36, YEL);
        for x in range(ox + 13, ox + 35, 3): l.rect(x, oy + 31, x, oy + 35, YEL2)
        line(l, ox + 10, oy + 26, ox + 20, oy + 34, '#a8a8b0'); line(l, ox + 38, oy + 26, ox + 28, oy + 34, '#a8a8b0')
        line(l, ox + 35, oy + 33, 60, 72, YEL2); line(l, 60, 72, 80, 64, YEL2)
    sprite(g, h)
@pic("Nordlichter")
def p11(g):
    night(g)
    for x in range(W):
        for k, c in enumerate(('#3ac88a', '#5ae8a8', '#8a6ae8')):
            y0 = int(12 + k * 5 + 6 * math.sin(x / 13 + k) + 3 * math.sin(x / 5))
            for y in range(y0, y0 + 4 - k): g.put(x, y, c if (x + y) % 3 else '#a8f8d0')
    hills(g, 60, ('#c8d4ea', '#aab8d8')); ground(g, 66)
    sprite(g, lambda l: animal(l, 'owl', 86, 78))
    sprite(g, lambda l: ham(l, 40, 82, ['back0']))
@pic("Iglu")
def p12(g):
    sky_day(g); hills(g, 48); ground(g, 64)
    def ig(l):
        for y in range(34, 67):
            for x in range(52, 112):
                if ((x + .5 - 82) / 28) ** 2 + ((y + .5 - 66) / 30) ** 2 <= 1:
                    row = (y - 34) // 5; edge = (y - 34) % 5 == 0 or (x + (row % 2) * 5) % 10 == 0
                    l.put(x, y, SNOW3 if edge else (SNOW2 if x > 92 else SNOW))
        for y in range(46, 67):
            for x in range(70, 95):
                if ((x + .5 - 82) / 11) ** 2 + ((y + .5 - 66) / 18) ** 2 <= 1: l.put(x, y, '#3a4a6a')
    comp(g, lay(ig)); ground(g, 66, 1)
    sprite(g, lambda l: animal(l, 'peng', 82, 78))
    def h(l):
        ox, oy = ham(l, 32, 82, FACE('happy', 'grin', 'side_r')); earmuffs(l, ox, oy)
    sprite(g, h); flakes(g, 10, 12)
@pic("Eisfischen mit Otter")
def p13(g):
    sky_day(g); hills(g, 46)
    for y in range(48, H):
        for x in range(W): g.p[y][x] = SNOW if (x * 3 + y) % 17 else SNOW2
    ell(g, 66, 72, 9, 3, '#3a6a9a'); ell(g, 66, 72, 7, 2, '#4a8ac0')
    sprite(g, lambda l: animal(l, 'otter', 90, 74, flip=True))
    def h(l):
        ox, oy = ham(l, 36, 80, FACE('look_r', 'smile', 'hold')); hat(l, ox, oy, BLU, BLU2)
        line(l, ox + 30, oy + 30, 62, 40, WD2); line(l, 62, 40, 66, 72, '#ffffff')
    sprite(g, h)
@pic("Spuren im Schnee")
def p14(g):
    sky_day(g); comp(g, pines(g, [8, 20, 98], 46, random.Random(14))); ground(g, 50, 1)
    for i in range(7): x = 4 + i * 7; ell(g, x, 76 - (i % 2) * 3, 1.2, 1, SNOW3); ell(g, x + 2, 76 - (i % 2) * 3, 1, .8, SNOW3)
    sprite(g, lambda l: animal(l, 'hare', 92, 70, flip=True))
    def h(l):
        ox, oy = ham(l, 60, 80, ['walk1']);
    sprite(g, h)
    def sc(l): l.rect(70, 58, 78, 60, RED); l.rect(68, 60, 72, 66, RED)
    comp(g, lay(sc))
@pic("Teezeit im Warmen")
def p15(g):
    room(g, '#f0dcd0', '#e4ccc0'); comp(g, window(g, 8, 8))
    def table(l):
        l.rect(66, 58, 104, 61, WD); l.rect(70, 61, 72, 78, WD2); l.rect(98, 61, 100, 78, WD2)
        l.rect(78, 50, 90, 58, '#7aa8c8'); l.rect(90, 52, 93, 55, '#7aa8c8'); l.rect(76, 48, 92, 50, '#5a88a8'); l.rect(83, 46, 85, 48, '#5a88a8')
    comp(g, lay(table)); steam(g, 81, 45)
    sprite(g, lambda l: ham(l, 44, 80, ['body', 'ears_up', 'cheeks_s', 'eyes_half', 'nose', 'mouth_smile', 'whisk0', 'blush', 'blanket1']))
    comp(g, lay(lambda l: mug(l, 40, 60, '#f4d8e0', '#c87a3a')))
@pic("Laternenspaziergang")
def p16(g):
    for y in range(H):
        for x in range(W): g.p[y][x] = '#3a3a78' if y < 20 else '#5a4a88' if y < 36 else '#8a5a90'
    flakes(g, 20, 16); hills(g, 56, ('#c4c8e0', '#a8acd0')); ground(g, 64)
    sprite(g, lambda l: animal(l, 'fox', 86, 78, flip=True))
    def h(l):
        ox, oy = ham(l, 40, 82, FACE('happy', 'smile', 'up')); scarf(l, ox, oy, RED, RED3)
        line(l, ox + 24, oy + 2, ox + 24, oy - 8, WD2)
        l.rect(ox + 19, oy - 20, ox + 29, oy - 8, '#f0a040'); l.rect(ox + 18, oy - 21, ox + 30, oy - 20, RED2); l.rect(ox + 18, oy - 8, ox + 30, oy - 7, RED2)
        l.rect(ox + 22, oy - 17, ox + 26, oy - 11, YEL)
    sprite(g, h)
    for (x, y, r) in ((40, 46, 9),):
        for yy in range(y - r, y + r):
            for xx in range(x - r, x + r):
                if 0 <= xx < W and 0 <= yy < H and (xx - x) ** 2 + (yy - y) ** 2 < r * r and g.p[yy][xx] in ('#3a3a78', '#5a4a88', '#8a5a90'): g.p[yy][xx] = '#a87aa0'
@pic("Geschenke einpacken")
def p17(g):
    room(g, '#e8e0f0', '#dcd4e8')
    def gifts(l):
        l.rect(66, 56, 86, 74, '#4a8ac8'); l.rect(75, 56, 77, 74, YEL); l.rect(66, 64, 86, 66, YEL)
        ell(l, 73, 54, 3, 2, YEL); ell(l, 79, 54, 3, 2, YEL)
        l.rect(88, 64, 104, 78, '#e8706a'); l.rect(95, 64, 97, 78, '#7ab05a'); l.rect(88, 70, 104, 71, '#7ab05a')
        l.rect(4, 72, 30, 78, '#f4d8a8');
        for x in range(6, 30, 4): l.put(x, 74, RED)
    comp(g, lay(gifts))
    sprite(g, lambda l: ham(l, 40, 80, FACE('happy', 'grin', 'hold')))
@pic("Bratäpfel")
def p18(g):
    room(g, '#f8e4cc', '#f0d8bc')
    def oven(l):
        l.rect(62, 20, 108, 78, '#6a6a78'); l.rect(66, 30, 104, 64, '#2a2a32'); l.rect(68, 32, 102, 62, '#4a2a22')
        for x in (76, 88, 98): ell(l, x, 54, 5, 5, RED); l.rect(x, 47, x, 49, WD2); ell(l, x - 1, 52, 1.5, 1.5, RED3)
        l.rect(64, 22, 106, 26, '#8a8a96');
        for x in (70, 80, 90, 100): ell(l, x, 24, 1.6, 1.6, '#2a2a32')
    comp(g, lay(oven))
    def h(l):
        ox, oy = ham(l, 36, 80, FACE('wide', 'open', 'cover'))
    sprite(g, h)
    for x in (76, 88): steam(g, x - 2, 44)
@pic("Flocke auf der Nase")
def p19(g):
    sky_day(g); flakes(g, 30, 19); ground(g, 70, 1)
    def h(l):
        ox, oy = ham(l, 56, 84, FACE('look_l', 'open', 'up')); earmuffs(l, ox, oy, '#7ab05a')
    sprite(g, h)
    def fl(l):
        x, y = 56, 52
        for d in range(-3, 4): l.put(x + d, y, SNOW); l.put(x, y + d, SNOW)
        for d in (-2, 2): l.put(x + d, y + d, SNOW); l.put(x + d, y - d, SNOW)
    f = G(W, H); fl(f); comp(g, f)
@pic("Ski-Ausflug")
def p20(g):
    sky_day(g); hills(g, 40, ('#e8f0f8', '#d0dcec'))
    for x in range(W):
        top = int(56 - x * .18)
        for y in range(top, H): g.p[y][x] = SNOW3 if y == top else SNOW
    comp(g, pines(g, [10, 90, 100], 40, random.Random(20)))
    def skis(l):
        line(l, 22, 74, 60, 67, BLU); line(l, 22, 75, 60, 68, BLU2); line(l, 20, 72, 22, 74, BLU)
        line(l, 52, 50, 60, 70, '#8a8a96'); line(l, 30, 52, 26, 72, '#8a8a96')
    comp(g, lay(skis))
    def h(l):
        ox, oy = ham(l, 42, 72, ['stand0']);
    sprite(g, h)
    def hb(l): l.rect(40, 26, 50, 30, RED); ell(l, 45, 25, 2, 2, CRM)
    comp(g, lay(hb))
@pic("Maronen mit Freunden")
def p21(g):
    for y in range(H):
        for x in range(W): g.p[y][x] = NIGHT2 if y < 30 else NIGHT3
    flakes(g, 14, 21); ground(g, 60)
    def fire(l):
        l.rect(48, 64, 66, 70, '#6a6a78'); l.rect(46, 62, 68, 64, '#8a8a96')
        l.poly([(50, 62), (53, 52), (56, 58), (58, 48), (61, 58), (64, 52), (66, 62)], '#f08a24'); l.poly([(53, 62), (56, 55), (58, 59), (61, 54), (63, 62)], YEL)
        for x in (50, 56, 62): ell(l, x, 64, 2, 1.5, WD2)
    sprite(g, lambda l: animal(l, 'igel', 92, 80, flip=True))
    comp(g, lay(fire))
    sprite(g, lambda l: ham(l, 22, 82, FACE('happy', 'chew', 'hold')))
    for k in range(10):
        r = 18 - k
        for a in range(0, 360, 20):
            x, y = int(57 + math.cos(math.radians(a)) * r * 1.6), int(56 + math.sin(math.radians(a)) * r)
            if 0 <= x < W and 0 <= y < H and g.p[y][x] in (NIGHT2, NIGHT3) and k > 4: g.p[y][x] = '#3a3a6a' if k < 8 else '#4a4070'
@pic("Kuschelschlaf")
def p22(g):
    room(g, '#dcd8ec', '#d0cce4'); comp(g, window(g, 70, 8, night_=True))
    def nest(l):
        ell(l, 44, 72, 30, 9, '#c8a878'); ell(l, 44, 70, 26, 6, '#e8d0a0')
        for x in range(16, 74, 4): l.put(x, 74, '#a88858')
    comp(g, lay(nest))
    sprite(g, lambda l: ham(l, 44, 74, ['curl0']))
    def zz(l): svgblit(l, HM['art']['zz'], 60, 38); svgblit(l, HM['art']['zz'], 66, 32)
    f = G(W, H); zz(f); comp(g, f)
@pic("Schneekugel")
def p23(g):
    for y in range(H):
        for x in range(W): g.p[y][x] = '#e8d8f0' if (x + y) % 12 else '#dccce8'
    def globe(l):
        l.poly([(30, 72), (82, 72), (86, 82), (26, 82)], WD); l.rect(26, 80, 86, 82, WD2)
        ell(l, 56, 44, 30, 30, '#d4ecfa')
        for y in range(56, 74):
            for x in range(26, 87):
                if l.p[y][x] == '#d4ecfa': l.p[y][x] = SNOW
    comp(g, lay(globe))
    sprite(g, lambda l: ham(l, 56, 66, FACE('happy', 'smile', 'side_l')))
    rnd = random.Random(23)
    for i in range(22):
        a = rnd.random() * 6.28; r = rnd.random() * 26
        g.put(int(56 + math.cos(a) * r), int(40 + math.sin(a) * r * .8), SNOW)
    for (x, y) in ((40, 22), (41, 22), (40, 23), (42, 21)): g.put(x, y, '#ffffff')
@pic("Winterfest mit allen")
def p24(g):
    night(g); moon(g, 96, 10); ground(g, 62)
    for x in range(W):
        y = int(8 + 6 * math.sin(x / 18)); g.put(x, y, '#5a4a3a')
        if x % 7 == 0: ell(g, x, y + 2, 1.5, 1.6, (YEL, RED3, '#7ab05a', '#7aa8e8')[(x // 7) % 4])
    sprite(g, lambda l: animal(l, 'squirrel', 18, 72))
    sprite(g, lambda l: animal(l, 'hare', 94, 72, flip=True))
    def cake(l):
        l.rect(44, 70, 68, 80, '#f4d8e0'); l.rect(44, 70, 68, 72, '#ffffff'); l.rect(46, 75, 66, 75, RED3)
        for x in (50, 56, 62): l.rect(x, 64, x, 69, '#7aa8e8'); l.put(x, 63, YEL)
    sprite(g, lambda l: ham(l, 56, 74, FACE('happy', 'grin', 'up', extra=['heart'])))
    comp(g, lay(cake))
    for (x, y) in ((30, 20), (80, 24), (60, 14)):
        for a in range(0, 360, 45): g.put(int(x + math.cos(math.radians(a)) * 4), int(y + math.sin(math.radians(a)) * 4), (YEL, RED3, '#a8f8d0')[(x // 10) % 3])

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
