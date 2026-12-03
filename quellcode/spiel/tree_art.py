# Art for the tree-decorating game: layered PNGs (180 x 135) + ornament sprites + hook spots -> tree.json
import math, random, json, io, base64
from lib import G
from PIL import Image
import winter_pics as WP
K = '#3a2414'; W, H = 180, 135
rnd = random.Random(12)
def hexrgb(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def rgbhex(t): return '#%02x%02x%02x' % tuple(max(0, min(255, int(v))) for v in t)
def mix(a, b, t): A, B = hexrgb(a), hexrgb(b); return rgbhex([A[i] + (B[i] - A[i]) * t for i in range(3)])
def stamp(dst, src):
    for y in range(src.h):
        for x in range(src.w):
            if src.p[y][x] is not None: dst.p[y][x] = src.p[y][x]
def lay(fn, w=W, h=H, outline=True):
    l = G(w, h); fn(l)
    if outline: l.outline(K)
    return l
def ell(l, cx, cy, rx, ry, c):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1: l.put(x, y, c)
def png(g, alpha=None):
    im = Image.new('RGBA', (g.w, g.h), (0, 0, 0, 0)); P = im.load()
    for y in range(g.h):
        for x in range(g.w):
            c = g.p[y][x]
            if c: P[x, y] = hexrgb(c) + (255,)
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(), im
OUT = {}

# ---------------- background: the living room behind the tree, matching the real room (window in the middle, gramophone left, bookshelf right)
FLOOR = 104; WX0, WY0, WX1, WY1 = 52, 8, 128, 58
bg = G(W, H)
for y in range(H):
    for x in range(W):
        if y < 62:
            c = '#f6e2c8'
            if (x % 12 == 6 and y % 12 == 6) or ((x + 6) % 12 == 6 and (y + 6) % 12 == 6): c = '#e8c8a8'
            if ((x % 12 in (5, 7) and y % 12 == 6) or (x % 12 == 6 and y % 12 in (5, 7))) and (x // 12 + y // 12) % 2 == 0: c = '#efd4b6'
        elif y < 65: c = '#8a4e2c' if y == 62 else '#b06a3c'
        elif y < FLOOR:
            c = '#a8643a' if x % 22 not in (0, 1) else '#7a4428'
            if x % 22 == 2: c = '#c07c4a'
            if (y - 65) % 13 == 12: c = '#7a4428'
        else:
            pl = (y - FLOOR) // 6; off = (pl * 17) % 40
            c = '#c88a50' if (y - FLOOR) % 6 else '#8a5430'
            if (x + off) % 40 == 0 and (y - FLOOR) % 6: c = '#8a5430'
            if (x * 7 + y * 3) % 29 == 0 and (y - FLOOR) % 6: c = '#b47a44'
        bg.p[y][x] = c
bg.rect(0, FLOOR - 2, W - 1, FLOOR - 1, '#6a3a20'); bg.rect(0, FLOOR, W - 1, FLOOR, K)
def window(l):
    l.rect(WX0, WY0, WX1, WY1, '#f4ece0')
    for y in range(WY0 + 2, WY1 - 1):
        for x in range(WX0 + 2, WX1 - 1): l.put(x, y, '#1e2a5a' if y < 24 else '#2a3a72' if y < 38 else '#3a4a88')
    for x in range(WX0 + 2, WX1 - 1):                               # snowy hills and a little house outside
        h = int(6 + 3 * math.sin(x / 7) + 2 * math.sin(x / 3))
        for y in range(WY1 - 1 - h, WY1 - 1): l.put(x, y, '#ffffff' if y > WY1 - h else '#dde6f4')
    l.rect(110, 44, 118, 50, '#c86a4a'); l.poly([(108, 44), (114, 39), (120, 44)], '#ffffff'); l.put(112, 46, '#ffd84a'); l.put(116, 46, '#ffd84a')
    for k in range(4):
        for i in range(k * 2 + 1): l.put(64 - k + i, 40 + k * 2, '#244a2a'); l.put(64 - k + i, 41 + k * 2, '#244a2a')
    l.put(64, 39, '#ffffff')
    for (fx, fy, sx, sy) in ((WX0 + 2, WY0 + 2, 1, 1), (WX1 - 2, WY0 + 2, -1, 1), (WX0 + 2, WY1 - 2, 1, -1), (WX1 - 2, WY1 - 2, -1, -1)):   # frost flowers
        for k in range(22):
            a = rnd.random() * 1.57; r = rnd.random() * 7
            l.put(int(fx + sx * math.cos(a) * r), int(fy + sy * math.sin(a) * r), '#e8f4ff' if k % 3 else '#ffffff')
    l.rect((WX0 + WX1) // 2, WY0, (WX0 + WX1) // 2, WY1, '#f4ece0'); l.rect(WX0, 33, WX1, 33, '#f4ece0')
    l.rect(WX0 - 3, WY1, WX1 + 3, WY1 + 3, '#e8dccc'); l.rect(WX0 - 3, WY1 + 3, WX1 + 3, WY1 + 3, '#c8b8a0')
    for side, cx in ((-1, WX0 - 2), (1, WX1 + 2)):                  # red curtains with folds and golden tie-backs
        for y in range(WY0 - 4, WY1 + 10):
            w = 8 if y < 30 else 5 if y < 36 else 8
            for i in range(w): l.put(cx + side * (i - 3), y, '#c8463c' if (i + y // 9) % 3 else '#a8302a')
        l.rect(cx - 4, 33, cx + 4, 35, '#e8b84a')
    l.rect(WX0 - 10, WY0 - 6, WX1 + 10, WY0 - 4, '#8a5a30'); ell(l, WX0 - 10, WY0 - 5, 2, 2, '#e8b84a'); ell(l, WX1 + 10, WY0 - 5, 2, 2, '#e8b84a')
    l.rect(WX0 + 2, WY1 - 6, WX0 + 5, WY1 - 1, '#f4ece0'); l.put(WX0 + 3, WY1 - 7, '#ffd84a'); l.put(WX0 + 3, WY1 - 8, '#fff6c8')   # candle on the sill
def gramophone(l):   # left edge: the gramophone on its cabinet
    l.rect(0, 60, 22, 104, '#8a5430'); l.rect(0, 60, 22, 62, '#a86a3c'); l.rect(2, 66, 20, 80, '#7a4428'); l.rect(2, 84, 20, 98, '#7a4428'); ell(l, 11, 73, 1.4, 1.4, '#e8b84a'); ell(l, 11, 91, 1.4, 1.4, '#e8b84a')
    l.rect(0, 52, 20, 59, '#6a3a20'); ell(l, 10, 54, 9, 2.4, '#2a2a32'); ell(l, 10, 54, 2, 1, '#c8463c')
    l.rect(15, 40, 17, 52, '#c8a040')
    for i in range(18):                                   # the horn flares out towards the top right
        t = i / 17; cx, cy, r = 16 + t * 14, 40 - t * 20, 1.2 + t ** 2 * 9
        ell(l, cx, cy, r, r * .8, '#e0b048' if i % 3 else '#c89838')
    ell(l, 31, 19, 7.5, 6, '#6a4a20'); ell(l, 30, 20, 4.5, 3.6, '#3a2a14')
    l.rect(0, 20, 6, 24, '#f4ece0')
def bookshelf(l):    # right edge: the bookshelf
    l.rect(150, 36, 179, 104, '#7a4428'); l.rect(152, 38, 179, 102, '#5a3018')
    for y in (54, 72, 90): l.rect(150, y, 179, y + 2, '#8a5430')
    for i, (x, hgt, c) in enumerate(((153, 14, '#c8463c'), (156, 12, '#3e7ad8'), (159, 15, '#4e8a4a'), (162, 11, '#e8b84a'), (165, 14, '#8a5aa8'), (168, 13, '#c8463c'), (171, 15, '#e8e0d0'), (174, 12, '#3e7ad8'))):
        for row, base in enumerate((54, 72, 90)):
            if (i + row) % 4 != 3: l.rect(x, base - hgt + row, x + 2, base - 1, c if row != 1 else ['#4e8a4a', '#e8b84a', '#c8463c'][i % 3])
    l.rect(160, 26, 166, 35, '#f4ece0'); l.put(163, 25, '#ffd84a'); l.put(163, 24, '#fff6c8')
def garland(l):
    for x in range(0, W):
        y = int(3 + 3 * math.sin(x / 11)); l.put(x, y, '#2e5e34'); l.put(x, y + 1, '#3e7a44')
        if x % 4 == 0: l.put(x, y - 1, '#4e8a4a'); l.put(x + 1, y + 2, '#2e5e34')
def rug(l):
    for y in range(108, 134):
        for x in range(14, 166):
            u, v = (x - 90) / 76, (y - 121) / 12.5; r = u * u + v * v
            if r <= 1:
                c = '#a8302a'
                if r > .78: c = '#e8b84a'
                elif r > .55 and r <= .7: c = '#f4ece0' if (x // 3 + y // 2) % 2 else '#a8302a'
                elif r < .2: c = '#3e7a44'
                l.put(x, y, c)
for f in (window, gramophone, bookshelf, garland, rug): stamp(bg, lay(f))
for x in range(2, W, 6):
    y = int(3 + 3 * math.sin(x / 11)) + 2; c = ('#ffd84a', '#ff8a8a', '#a8e8ff', '#c8ff9a')[(x // 6) % 4]
    bg.put(x, y, c); bg.put(x, y + 1, c)
for y in range(36, 62):   # warm glow of the sill candle on the wall
    for x in range(30, 70):
        d = math.hypot(x - (WX0 + 3), y - (WY1 - 7))
        if d < 14 and bg.p[y][x] in ('#f6e2c8', '#efd4b6', '#e8c8a8'): bg.p[y][x] = mix(bg.p[y][x], '#ffe0a0', .35 * (1 - d / 14))
OUT['bg'], bgim = png(bg); OUT['win'] = [WX0 + 2, WY0 + 2, WX1 - 2, WY1 - 8]

# ---------------- the tree (with the bead garland), hooks and bulb spots
TC = 90
GREENS = ['#173a22', '#1f4a2a', '#285a32', '#30693a', '#3a7a44', '#4a8c50', '#5ea05e', '#7ab872']
tiers = [(14, 32, 14), (25, 48, 23), (39, 64, 32), (53, 80, 41), (67, 95, 49), (81, 106, 55)]
tree = G(W, H)
for (t0, t1, hw) in reversed(tiers):
    for y in range(t0, t1):
        f = (y - t0) / (t1 - t0); w = hw * (.12 + .88 * f ** .75)
        for x in range(int(TC - w) - 1, int(TC + w) + 2):
            dx = (x - TC) / max(1, w)
            if abs(dx) > 1: continue
            frond = math.sin((x - TC) * .55 + y * .9)
            shade = 3.6 - dx * 1.8 + f * 1.4 - (1 - abs(dx)) * .8 + frond * .9
            if y > t1 - 4 - 2 * abs(math.sin(x * .7)): shade -= 1.6
            if abs(dx) > .9 and (x + y) % 2: shade -= 1
            tree.p[y][x] = GREENS[int(max(0, min(7, shade + rnd.random() * .9)))]
    for x in range(int(TC - hw), int(TC + hw) + 1, 3):
        L = 2 + (x * 7) % 3
        for k in range(L):
            yy = t1 + k - 1
            if 0 <= yy < H: tree.p[yy][x] = GREENS[2 if k < L - 1 else 1]
for (t0, t1, hw) in tiers[:-1]:
    for x in range(int(TC - hw), int(TC + hw) + 1):
        for yy in (t1 + 2, t1 + 3):
            if tree.p[yy][x] in GREENS[2:]: tree.p[yy][x] = GREENS[0]
tree.rect(TC - 3, 106, TC + 3, 110, '#6a3a20'); tree.rect(TC - 3, 106, TC - 2, 110, '#8a5430')
tree.outline(K)
def stand(l):
    l.poly([(TC - 15, 108), (TC + 15, 108), (TC + 12, 120), (TC - 12, 120)], '#c8a070')
    for y in range(109, 120, 3):
        for x in range(TC - 14, TC + 15):
            if l.p[y][x]: l.p[y][x] = '#a8804a'
    for x in range(TC - 13, TC + 14, 4):
        for y in range(109, 120):
            if l.p[y][x] and (y // 3) % 2: l.p[y][x] = '#a8804a'
    l.rect(TC - 16, 107, TC + 16, 109, '#e8c890'); l.rect(TC - 6, 107, TC + 6, 109, '#c8463c')
st_ = lay(stand); stamp(st_, tree); tree = st_      # the basket sits behind: the lowest branches hang over its rim
def drape(x0, y0, x1, y1, sag):
    return [(int(x0 + (x1 - x0) * i / 40), int(y0 + (y1 - y0) * i / 40 + sag * math.sin(i / 40 * math.pi))) for i in range(41)]
for (x0, y0, x1, y1, sag) in ((76, 36, 106, 41, 4), (66, 54, 116, 60, 6), (58, 72, 124, 79, 7), (52, 90, 130, 96, 7)):
    for i, (x, y) in enumerate(drape(x0, y0, x1, y1, sag)):
        if tree.p[y][x] in GREENS: tree.p[y][x] = '#f0c040' if i % 2 else '#fff0a0'
OUT['tree'], _ = png(tree)
# hooks: spots on the needles, spread over the tiers (the star sits on top)
hooks = []
for ti, (t0, t1, hw) in enumerate(tiers):
    n = [1, 2, 3, 4, 5, 5][ti]
    for k in range(n):
        fx = (k + .5) / n - .5
        x = int(TC + fx * hw * 1.5); y = int(t0 + (t1 - t0) * (.55 + .12 * ((k + ti) % 2)))
        hooks.append([x, y])
OUT['hooks'] = hooks; OUT['top'] = [TC, 11]
bulbs = []
for ti, (t0, t1, hw) in enumerate(tiers[1:]):
    for k in range(int(hw / 6)):
        x = int(TC - hw * .8 + k * 6 + (t0 % 5)); y = int(t0 + (t1 - t0) * (.3 + .55 * ((k * 37) % 10) / 10))
        if tree.p[y][x] in GREENS and all(abs(x - h[0]) + abs(y - h[1]) > 5 for h in hooks): bulbs.append([x, y, (k + t0) % 5])
OUT['bulbs'] = bulbs; OUT['bulbcol'] = ['#ffd84a', '#ff9a8a', '#a8e8ff', '#ffe0a0', '#c8ff9a']
halos = []
for c in OUT['bulbcol']:
    im = Image.new('RGBA', (11, 11), (0, 0, 0, 0)); P = im.load(); rgb = hexrgb(c)
    for y in range(11):
        for x in range(11):
            d = math.hypot(x - 5, y - 5)
            if d < 5.5: P[x, y] = rgb + (int(120 * (1 - d / 5.5)),)
    b = io.BytesIO(); im.save(b, 'PNG'); halos.append('data:image/png;base64,' + base64.b64encode(b.getvalue()).decode())
OUT['halo'] = halos

# ---------------- ornaments (each its own sprite; anchor = the hook at the top of its thread)
def bauble(base, r=3.6):
    def f(l):
        x, y = 6, 9
        l.rect(x, 0, x, 2, '#d8c8a0'); l.rect(x - 1, 3, x + 1, 4, '#e8c860')
        for yy in range(int(y - r) - 1, int(y + r) + 2):
            for xx in range(int(x - r) - 1, int(x + r) + 2):
                u, v = (xx + .5 - x) / r, (yy + .5 - y) / r
                if u * u + v * v <= 1:
                    t = (u * .6 + v * .8 + 1) / 2
                    l.put(xx, yy, mix(base, '#ffffff', .45) if t < .25 else base if t < .6 else mix(base, '#000000', .3) if t < .85 else mix(base, '#000000', .5))
        l.put(int(x - r * .4), int(y - r * .4), '#ffffff'); l.put(int(x - r * .4) + 1, int(y - r * .4), mix(base, '#ffffff', .7)); l.put(int(x + r * .3), int(y + r * .5), mix(base, '#fff6c8', .5))
    return f
def strawstar(l):
    x, y = 6, 7; l.rect(x, 0, x, 2, '#d8c8a0')
    for d in range(-3, 4): l.put(x + d, y, '#f0d888'); l.put(x, y + d, '#f0d888')
    for d in range(-2, 3): l.put(x + d, y + d, '#e8c060'); l.put(x + d, y - d, '#e8c060')
    l.put(x, y, '#c83a30')
def cone(l):
    x = 6; l.rect(x, 0, x, 2, '#d8c8a0')
    for k in range(7):
        w = [1, 2, 2, 2, 2, 1, 1][k]
        for i in range(-w, w + 1): l.put(x + i, 3 + k, '#8a5428' if (i + k) % 2 else '#b07040')
    l.put(x, 10, '#6a3a1a')
def bell(l):
    x = 6; l.rect(x, 0, x, 1, '#c83a30'); l.put(x - 1, 1, '#c83a30'); l.put(x + 1, 1, '#c83a30')
    for k in range(6):
        w = [1, 1, 2, 2, 3, 3][k]
        for i in range(-w, w + 1): l.put(x + i, 2 + k, '#f8d860' if i < 0 else '#e0a828')
    l.put(x, 8, '#a8782a')
def ginger(l):
    x = 6; l.rect(x, 0, x, 1, '#d8c8a0'); ell(l, x, 4, 1.8, 1.8, '#c8803a'); l.rect(x - 1, 6, x + 1, 9, '#c8803a'); l.put(x - 2, 7, '#c8803a'); l.put(x + 2, 7, '#c8803a')
    l.put(x - 1, 10, '#c8803a'); l.put(x + 1, 10, '#c8803a'); l.put(x, 7, '#ffffff'); l.put(x, 8, '#ffffff'); l.put(x - 1, 4, K); l.put(x + 1, 4, K)
def bird(l):
    x, y = 6, 5; l.put(x, 0, '#d8c8a0'); l.put(x, 1, '#d8c8a0')
    ell(l, x, y, 3.4, 2.4, '#e8e0d0'); l.put(x + 3, y - 1, '#e8e0d0'); l.put(x + 4, y - 2, '#c83a30'); l.put(x - 3, y - 2, '#e8e0d0'); l.put(x - 4, y - 3, '#e8e0d0')
    l.put(x + 2, y - 1, K); l.rect(x - 1, y, x + 1, y, '#c8b8a0')
def candle(l):      # a clip-on candle in a little golden holder (the flame flickers in the game)
    x = 6; l.rect(x - 2, 9, x + 2, 10, '#e8b840'); l.rect(x - 1, 11, x + 1, 11, '#c89830')
    l.rect(x - 1, 3, x + 1, 8, '#f8f0e0'); l.rect(x + 1, 3, x + 1, 8, '#e0d4c0'); l.put(x, 2, K)
def lantern(l):
    x = 6; l.rect(x, 0, x, 1, '#d8c8a0'); l.rect(x - 2, 2, x + 2, 2, '#3a3a48'); l.rect(x - 2, 3, x + 2, 7, '#ffd870'); l.rect(x, 3, x, 7, '#3a3a48'); l.rect(x - 2, 8, x + 2, 8, '#3a3a48'); l.put(x - 1, 5, '#fff6c8')
KINDS = [('red', bauble('#d8302a'), 'rote Kugel'), ('gold', bauble('#e8b030'), 'goldene Kugel'), ('blue', bauble('#3e6ad0'), 'blaue Kugel'), ('silver', bauble('#c0c8d8'), 'silberne Kugel'),
         ('green', bauble('#3e9a5a'), 'grüne Kugel'), ('pink', bauble('#d04a9a'), 'rosa Kugel'), ('straw', strawstar, 'Strohstern'), ('cone', cone, 'Tannenzapfen'), ('bell', bell, 'Glöckchen'),
         ('ginger', ginger, 'Lebkuchenmann'), ('bird', bird, 'Holzvogel'), ('candle', candle, 'Kerze'), ('lantern', lantern, 'Laterne')]
OUT['orn'] = {}; OUT['names'] = {}
for k, fn, nm in KINDS:
    OUT['orn'][k], _ = png(lay(fn, 13, 14)); OUT['names'][k] = nm
def star(l):
    cx, cy, r = 8, 8, 7.5
    pts = [(cx + math.cos(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .42), cy + math.sin(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .42)) for i in range(10)]
    l.poly(pts, '#f8d040')
    for y in range(17):
        for x in range(17):
            if l.p[y][x] == '#f8d040' and x < cx and y < cy + 1: l.p[y][x] = '#fff0a0'
            elif l.p[y][x] == '#f8d040' and x > cx + 1 and y > cy: l.p[y][x] = '#e0a828'
    l.put(cx - 1, cy - 2, '#ffffff')
OUT['star'], _ = png(lay(star, 17, 17))

# ---------------- foreground: presents (from the 24th), the ornament tray, the light switch, Gaston
def presents(l):
    l.rect(56, 106, 74, 120, '#3e6ad0'); l.rect(56, 106, 74, 108, '#5a8ae8'); l.rect(64, 106, 66, 120, '#f0c040'); l.rect(56, 112, 74, 113, '#f0c040')
    ell(l, 62, 104, 3, 2, '#f0c040'); ell(l, 68, 104, 3, 2, '#f0c040'); l.rect(64, 104, 66, 105, '#e0a828')
    l.rect(108, 110, 124, 122, '#4e9a5a'); l.rect(108, 110, 124, 111, '#6ab878'); l.rect(115, 110, 117, 122, '#e2382e'); l.rect(108, 115, 124, 116, '#e2382e')
    ell(l, 113, 108, 2.6, 1.8, '#e2382e'); ell(l, 119, 108, 2.6, 1.8, '#e2382e'); l.rect(120, 117, 125, 120, '#f4ece0'); l.put(121, 118, '#e2382e')
    l.rect(76, 112, 86, 121, '#f4ece0'); l.rect(80, 112, 82, 121, '#c8463c'); l.rect(76, 116, 86, 117, '#c8463c')
    for x in range(77, 86, 3): l.put(x, 114, '#e8b84a'); l.put(x + 1, 119, '#e8b84a')
OUT['presents'], _ = png(lay(presents))
def tray(l):
    l.rect(2, 121, 177, 134, '#7a4a28'); l.rect(4, 123, 175, 133, '#a8302a')
    for x in range(4, 176):
        for y in range(123, 134):
            if (x + y) % 5 == 0: l.p[y][x] = '#8a2420'
    for x in range(23, 175, 19): l.rect(x, 123, x + 1, 133, '#7a4a28'); l.put(x, 123, '#a8683c')
    l.rect(2, 121, 177, 121, '#a8683c')
OUT['tray'], _ = png(lay(tray)); OUT['slots'] = [[13 + i * 19, 124] for i in range(9)]
def switch(l):   # the switch for the fairy lights, on the wall next to the bookshelf
    l.rect(140, 44, 146, 52, '#f4ece0'); l.rect(142, 46, 144, 50, '#d8ccb8')
OUT['switch'], _ = png(lay(switch)); OUT['switchbox'] = [139, 43, 147, 53]
for nm, face in (('ham', WP.FACE('happy', 'smile', 'down')), ('ham_up', WP.FACE('happy', 'grin', 'up')), ('ham_wow', WP.FACE('wide', 'open', 'up'))):
    hg = G(W, H); WP.ham(hg, 154, 118, face); OUT[nm], _ = png(hg)
OUT['hambox'] = [130, 72, 178, 118]

# ---------------- the small tree in the room (replaces the plant): 44 x 70, plus where its decorations go
rt = G(44, 72); rtiers = [(8, 20, 8), (15, 31, 13), (24, 42, 17), (33, 53, 21), (42, 62, 22)]
for (t0, t1, hw) in reversed(rtiers):
    for y in range(t0, t1):
        f = (y - t0) / (t1 - t0); w = hw * (.12 + .88 * f ** .75)
        for x in range(int(22 - w), int(22 + w) + 1):
            dx = (x - 22) / max(1, w)
            shade = 3.4 - dx * 1.8 + f * 1.2 + math.sin(x * .9 + y) * .6
            if y > t1 - 3: shade -= 1.5
            rt.p[y][x] = GREENS[int(max(0, min(7, shade + rnd.random() * .7)))]
    for x in range(int(22 - hw), int(22 + hw) + 1, 3): rt.put(x, t1, GREENS[1])
rt.rect(20, 62, 24, 64, '#6a3a20'); rt.outline(K)
pot = lay(lambda l: (l.poly([(12, 64), (32, 64), (30, 71), (14, 71)], '#c8a070'), l.rect(12, 64, 32, 65, '#e8c890'), l.rect(18, 64, 26, 65, '#c8463c')), 44, 72)
stamp(pot, rt); rt = pot
for (x0, y0, x1, y1) in ((16, 18, 28, 21), (12, 29, 32, 34), (8, 40, 36, 46), (4, 51, 40, 57)):
    for i in range(0, x1 - x0 + 1, 2):
        x = x0 + i; y = y0 + (y1 - y0) * i // (x1 - x0) + int(1.5 * math.sin(i / (x1 - x0) * math.pi))
        if rt.p[y][x] in GREENS: rt.p[y][x] = '#f0c040'
OUT['rtree'], rim = png(rt)
# map the close-up hooks onto the small tree (same tiers, smaller)
def rmap(x, y):
    return [round(22 + (x - TC) * 22 / 55), round(8 + (y - 14) * 54 / 92)]
OUT['rhooks'] = [rmap(x, y) for x, y in hooks]; OUT['rbulbs'] = [rmap(x, y) + [c] for x, y, c in bulbs][::2]
OUT['rcol'] = {'red': '#e2382e', 'gold': '#f0b828', 'blue': '#3e7ad8', 'silver': '#d8dce8', 'green': '#3e9a5a', 'pink': '#e05aa8', 'straw': '#f0d888', 'cone': '#a86a30', 'bell': '#f8d040',
               'ginger': '#c8803a', 'bird': '#f4ece0', 'candle': '#f8f0e0', 'lantern': '#ffd870'}
json.dump(OUT, open('tree.json', 'w'))
# preview: everything stacked with a few ornaments
im = bgim.copy()
for k in ('tree', 'tray', 'switch', 'ham_up'):
    im.alpha_composite(Image.open(io.BytesIO(base64.b64decode(OUT[k].split(',')[1]))))
im.resize((W * 4, H * 4), Image.NEAREST).save('tree_layers.png'); print(len(hooks), 'hooks', len(bulbs), 'bulbs', len(json.dumps(OUT)) // 1024, 'KB')
