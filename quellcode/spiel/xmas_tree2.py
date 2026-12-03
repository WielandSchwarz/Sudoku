# Detailed design of the tree-decorating close-up (180 x 135 pixels, shown 4x).
import math, random
from lib import G
from PIL import Image
import winter_pics as WP
K = '#3a2414'; W, H = 180, 135
rnd = random.Random(12)
g = G(W, H)
def hexrgb(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def rgbhex(t): return '#%02x%02x%02x' % tuple(max(0, min(255, int(v))) for v in t)
def mix(a, b, t): A, B = hexrgb(a), hexrgb(b); return rgbhex([A[i] + (B[i] - A[i]) * t for i in range(3)])
def stamp(dst, src):
    for y in range(H):
        for x in range(W):
            if src.p[y][x] is not None: dst.p[y][x] = src.p[y][x]
def lay(fn, outline=True):
    l = G(W, H); fn(l)
    if outline: l.outline(K)
    return l
def ell(l, cx, cy, rx, ry, c):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1: l.put(x, y, c)

# ---------------- room: wallpaper with a small pattern, wood panelling, floor with planks and grain
FLOOR = 104
for y in range(H):
    for x in range(W):
        if y < 58:
            c = '#f6e2c8'
            if (x % 12 == 6 and y % 12 == 6) or ((x + 6) % 12 == 6 and (y + 6) % 12 == 6): c = '#e8c8a8'
            if ((x % 12 in (5, 7) and y % 12 == 6) or (x % 12 == 6 and y % 12 in (5, 7))) and (x // 12 + y // 12) % 2 == 0: c = '#efd4b6'
        elif y < 61: c = '#8a4e2c' if y == 58 else '#b06a3c'
        elif y < FLOOR:
            c = '#a8643a' if x % 22 not in (0, 1) else '#7a4428'
            if x % 22 == 2: c = '#c07c4a'
            if (y - 61) % 14 == 13: c = '#7a4428'
        else:
            pl = (y - FLOOR) // 6; off = (pl * 17) % 40
            c = '#c88a50' if (y - FLOOR) % 6 else '#8a5430'
            if (x + off) % 40 == 0 and (y - FLOOR) % 6: c = '#8a5430'
            if (x * 7 + y * 3) % 29 == 0 and (y - FLOOR) % 6: c = '#b47a44'
        g.p[y][x] = c
g.rect(0, FLOOR - 2, W - 1, FLOOR - 1, '#6a3a20'); g.rect(0, FLOOR, W - 1, FLOOR, K)

# window with curtains, frost in the corners, snow outside, a candle on the sill
def window(l):
    x0, y0, x1, y1 = 6, 10, 46, 52
    l.rect(x0, y0, x1, y1, '#f4ece0')
    for y in range(y0 + 2, y1 - 1):
        for x in range(x0 + 2, x1 - 1):
            l.put(x, y, '#1e2a5a' if y < 26 else '#2a3a72' if y < 38 else '#3a4a88')
    for x in range(x0 + 2, x1 - 1):
        h = int(4 + 2 * math.sin(x / 3))
        for y in range(y1 - 1 - h, y1 - 1): l.put(x, y, '#ffffff' if y > y1 - h else '#dde6f4')
    for (fx, fy) in ((x0 + 2, y0 + 2), (x1 - 2, y0 + 2), (x0 + 2, y1 - 2), (x1 - 2, y1 - 2)):   # frost
        for k in range(14):
            a = rnd.random() * 1.6; r = rnd.random() * 5
            l.put(int(fx + (1 if fx < 20 else -1) * math.cos(a) * r), int(fy + (1 if fy < 30 else -1) * math.sin(a) * r), '#e8f4ff')
    l.rect(26, y0, 26, y1, '#f4ece0'); l.rect(x0, 31, x1, 31, '#f4ece0')
    l.rect(x0 - 3, y1, x1 + 3, y1 + 3, '#e8dccc'); l.rect(x0 - 3, y1 + 3, x1 + 3, y1 + 3, '#c8b8a0')
    # curtains with folds and tie-backs
    for side, cx in ((-1, x0 - 1), (1, x1 + 1)):
        for y in range(y0 - 4, y1 + 8):
            w = 6 if y < 30 else 4 if y < 34 else 6
            for i in range(w):
                x = cx + side * (i - 2)
                l.put(x, y, '#c8463c' if (i + y // 9) % 3 else '#a8302a')
        l.rect(cx - 3, 31, cx + 3, 33, '#e8b84a')
    l.rect(x0 - 6, y0 - 6, x1 + 6, y0 - 4, '#8a5a30'); ell(l, x0 - 6, y0 - 5, 2, 2, '#e8b84a'); ell(l, x1 + 6, y0 - 5, 2, 2, '#e8b84a')
    # candle and a little house figure on the sill
    l.rect(10, y1 - 6, 13, y1 - 1, '#f4ece0'); l.put(11, y1 - 7, '#ffd84a'); l.put(11, y1 - 8, '#fff6c8')
    l.rect(36, y1 - 6, 42, y1 - 1, '#c86a4a'); l.poly([(35, y1 - 6), (39, y1 - 10), (43, y1 - 6)], '#ffffff'); l.put(38, y1 - 4, '#ffd84a'); l.put(40, y1 - 4, '#ffd84a')
stamp(g, lay(window))
for i in range(26):
    x, y = rnd.randint(9, 43), rnd.randint(13, 44)
    if g.p[y][x] in ('#1e2a5a', '#2a3a72', '#3a4a88'): g.put(x, y, '#ffffff')
for (x, y) in ((11, 43), (11, 42)): g.put(x, y, '#ffe9a0')      # candle glow on the glass
# warm glow of the candle on the wall
for y in range(30, 56):
    for x in range(0, 24):
        d = math.hypot(x - 11, y - 44)
        if d < 12 and g.p[y][x] in ('#f6e2c8', '#efd4b6', '#e8c8a8'): g.p[y][x] = mix(g.p[y][x], '#ffe0a0', .35 * (1 - d / 12))

# a garland with lights along the top of the wall, a framed picture and a shelf on the right
def deco(l):
    for x in range(0, W):
        y = int(4 + 3 * math.sin(x / 11)); l.put(x, y, '#2e5e34'); l.put(x, y + 1, '#3e7a44')
        if x % 4 == 0: l.put(x, y - 1, '#4e8a4a'); l.put(x + 1, y + 2, '#2e5e34')
    l.rect(150, 12, 172, 30, '#8a5a30'); l.rect(152, 14, 170, 28, '#bfe3f7')
    l.poly([(152, 28), (158, 20), (163, 25), (166, 22), (170, 28)], '#ffffff'); ell(l, 166, 17, 2, 2, '#ffd84a')
    l.rect(140, 42, 176, 43, '#7a4428')
    for i, c in enumerate(('#c8463c', '#3e7ad8', '#4e8a4a', '#e8b84a')): l.rect(142 + i * 3, 34, 143 + i * 3, 41, c)
    l.rect(156, 36, 162, 41, '#f4d8e0'); l.rect(162, 37, 163, 39, '#f4d8e0')
    l.rect(167, 33, 169, 41, '#f4ece0'); l.put(168, 32, '#ffd84a'); l.put(168, 31, '#fff6c8')
stamp(g, lay(deco))
for x in range(2, W, 6):
    y = int(4 + 3 * math.sin(x / 11)) + 2
    c = ('#ffd84a', '#ff8a8a', '#a8e8ff', '#c8ff9a')[(x // 6) % 4]
    g.put(x, y, c); g.put(x, y + 1, c)
    for dx, dy in ((-1, 1), (1, 1), (0, 3)):
        if g.p[y + dy][x + dx] in ('#f6e2c8', '#efd4b6', '#e8c8a8'): g.p[y + dy][x + dx] = mix(g.p[y + dy][x + dx], c, .35)

# rug with border and pattern
def rug(l):
    for y in range(108, 134):
        for x in range(10, 170):
            u, v = (x - 90) / 78, (y - 121) / 12.5
            r = u * u + v * v
            if r <= 1:
                c = '#a8302a'
                if r > .78: c = '#e8b84a'
                elif r > .7: c = '#a8302a'
                elif r > .55: c = '#f4ece0' if (x // 3 + y // 2) % 2 else '#a8302a'
                elif r < .2: c = '#3e7a44'
                l.put(x, y, c)
stamp(g, lay(rug))

# ---------------- the tree: drooping fronds with needles, lit from the left, darker towards the trunk
TC, TOP, TBOT = 92, 14, 106
GREENS = ['#173a22', '#1f4a2a', '#285a32', '#30693a', '#3a7a44', '#4a8c50', '#5ea05e', '#7ab872']
tree = G(W, H)
tiers = [(14, 32, 14), (25, 48, 23), (39, 64, 32), (53, 80, 41), (67, 95, 49), (81, 106, 55)]   # (top, bottom, half width)
for (t0, t1, hw) in reversed(tiers):      # bottom tier first, so each upper tier hangs over the one below
    for y in range(t0, t1):
        f = (y - t0) / (t1 - t0); w = hw * (.12 + .88 * f ** .75)
        for x in range(int(TC - w) - 1, int(TC + w) + 2):
            dx = (x - TC) / max(1, w)
            if abs(dx) > 1: continue
            frond = math.sin((x - TC) * .55 + y * .9)                       # needle stripes running down and out
            shade = 3.6 - dx * 1.8 + f * 1.4 - (1 - abs(dx)) * .8 + frond * .9
            if y > t1 - 4 - 2 * abs(math.sin(x * .7)): shade -= 1.6            # dark underside of each tier
            if abs(dx) > .9 and (x + y) % 2: shade -= 1
            idx = int(max(0, min(len(GREENS) - 1, shade + rnd.random() * .9)))
            tree.p[y][x] = GREENS[idx]
    # ragged tips hanging down at the bottom edge of the tier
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
stamp(g, tree)
# the stand: a woven basket
def stand(l):
    l.poly([(TC - 15, 108), (TC + 15, 108), (TC + 12, 120), (TC - 12, 120)], '#c8a070')
    for y in range(109, 120, 3):
        for x in range(TC - 14, TC + 15):
            if l.p[y][x]: l.p[y][x] = '#a8804a'
    for x in range(TC - 13, TC + 14, 4):
        for y in range(109, 120):
            if l.p[y][x] and (y // 3) % 2: l.p[y][x] = '#a8804a'
    l.rect(TC - 16, 107, TC + 16, 109, '#e8c890'); l.rect(TC - 6, 107, TC + 6, 109, '#c8463c')
stamp(g, lay(stand))

# beaded garland draped in arcs
def drape(x0, y0, x1, y1, sag):
    pts = []
    for i in range(0, 41):
        t = i / 40; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t + sag * math.sin(t * math.pi)
        pts.append((int(x), int(y)))
    return pts
for (x0, y0, x1, y1, sag) in ((74, 38, 110, 44, 5), (64, 56, 120, 63, 6), (56, 74, 128, 82, 7), (50, 92, 134, 99, 7)):
    for i, (x, y) in enumerate(drape(x0, y0, x1, y1, sag)):
        if g.p[y][x] in GREENS: g.p[y][x] = '#f0c040' if i % 2 else '#fff0a0'

# lights: little bulbs with a warm halo on the needles
bulbs = []
for (t0, t1, hw) in tiers[1:]:
    for k in range(int(hw / 6)):
        x = int(TC - hw * .8 + k * 6 + (t0 % 5)); y = int(t0 + (t1 - t0) * (.35 + .5 * ((k * 37) % 10) / 10))
        if 0 <= x < W and g.p[y][x] in GREENS: bulbs.append((x, y, ('#ffd84a', '#ff9a8a', '#a8e8ff', '#ffe0a0', '#c8ff9a')[(k + t0) % 5]))
for x, y, c in bulbs:
    for yy in range(y - 4, y + 5):
        for xx in range(x - 4, x + 5):
            d = math.hypot(xx - x, yy - y)
            if d < 4.5 and 0 <= xx < W and 0 <= yy < H and g.p[yy][xx] in GREENS: g.p[yy][xx] = mix(g.p[yy][xx], c, .45 * (1 - d / 4.5))
    g.put(x, y, c); g.put(x, y - 1, '#ffffff'); g.put(x, y + 1, mix(c, '#000000', .2))

# ornaments: glass baubles with shine and reflection, straw stars, cones, bells, birds, candy canes, gingerbread, a small lantern
def bauble(l, x, y, base, r=3.6):
    l.rect(x, y - int(r) - 4, x, y - int(r) - 2, '#d8c8a0')                     # thread
    l.rect(x - 1, y - int(r) - 1, x + 1, y - int(r), '#e8c860')                 # cap
    for yy in range(int(y - r) - 1, int(y + r) + 2):
        for xx in range(int(x - r) - 1, int(x + r) + 2):
            u, v = (xx + .5 - x) / r, (yy + .5 - y) / r
            if u * u + v * v <= 1:
                t = (u * .6 + v * .8 + 1) / 2
                c = mix(base, '#ffffff', .45) if t < .25 else base if t < .6 else mix(base, '#000000', .3) if t < .85 else mix(base, '#000000', .5)
                l.put(xx, yy, c)
    l.put(int(x - r * .4), int(y - r * .4), '#ffffff'); l.put(int(x - r * .4) + 1, int(y - r * .4), mix(base, '#ffffff', .7))
    l.put(int(x + r * .3), int(y + r * .5), mix(base, '#fff6c8', .5))         # reflected light
def strawstar(l, x, y):
    l.rect(x, y - 6, x, y - 4, '#d8c8a0')
    for d in range(-3, 4): l.put(x + d, y, '#f0d888'); l.put(x, y + d, '#f0d888')
    for d in range(-2, 3): l.put(x + d, y + d, '#e8c060'); l.put(x + d, y - d, '#e8c060')
    l.put(x, y, '#c83a30')
def cone(l, x, y):
    l.rect(x, y - 4, x, y - 2, '#d8c8a0')
    for k in range(6):
        w = [1, 2, 2, 2, 1, 1][k]
        for i in range(-w, w + 1): l.put(x + i, y - 1 + k, '#8a5428' if (i + k) % 2 else '#b07040')
    l.put(x, y + 5, '#6a3a1a')
def bell(l, x, y):
    l.rect(x, y - 4, x, y - 3, '#c83a30'); l.put(x - 1, y - 3, '#c83a30'); l.put(x + 1, y - 3, '#c83a30')
    for k in range(5):
        w = [1, 1, 2, 2, 3][k]
        for i in range(-w, w + 1): l.put(x + i, y - 2 + k, '#f8d860' if i < 0 else '#e0a828')
    l.put(x, y + 3, '#a8782a')
def birdo(l, x, y):
    ell(l, x, y, 3.4, 2.4, '#e8e0d0'); l.put(x + 3, y - 1, '#e8e0d0'); l.put(x + 4, y - 2, '#c83a30')
    l.put(x - 3, y - 2, '#e8e0d0'); l.put(x - 4, y - 3, '#e8e0d0'); l.put(x + 2, y - 1, K); l.rect(x - 1, y, x + 1, y, '#c8b8a0')
    l.put(x, y - 3, '#d8c8a0'); l.put(x, y - 4, '#d8c8a0')
def cane(l, x, y):
    l.put(x + 1, y - 4, '#ffffff'); l.put(x + 2, y - 4, '#e2382e'); l.put(x + 3, y - 3, '#ffffff'); l.put(x + 3, y - 2, '#e2382e')
    for k in range(7): l.put(x, y - 3 + k, '#ffffff' if k % 2 else '#e2382e')
def ginger(l, x, y):
    ell(l, x, y - 2, 1.8, 1.8, '#c8803a'); l.rect(x - 1, y, x + 1, y + 3, '#c8803a'); l.put(x - 2, y + 1, '#c8803a'); l.put(x + 2, y + 1, '#c8803a')
    l.put(x - 1, y + 4, '#c8803a'); l.put(x + 1, y + 4, '#c8803a'); l.put(x, y + 1, '#ffffff'); l.put(x, y + 2, '#ffffff'); l.put(x - 1, y - 2, K); l.put(x + 1, y - 2, K)
    l.rect(x, y - 6, x, y - 5, '#d8c8a0')
def lantern(l, x, y):
    l.rect(x, y - 5, x, y - 4, '#d8c8a0'); l.rect(x - 2, y - 3, x + 2, y - 3, '#3a3a48'); l.rect(x - 2, y - 2, x + 2, y + 2, '#ffd870'); l.rect(x, y - 2, x, y + 2, '#3a3a48')
    l.rect(x - 2, y + 3, x + 2, y + 3, '#3a3a48'); l.put(x - 1, y, '#fff6c8')
orns = [(bauble, 84, 36, '#d8302a'), (strawstar, 100, 34), (bauble, 76, 52, '#e8b030'), (cone, 92, 50), (bell, 106, 54), (bauble, 116, 56, '#3e6ad0'),
        (ginger, 68, 68), (bauble, 86, 70, '#c0c8d8'), (birdo, 102, 68), (cane, 118, 70), (strawstar, 128, 76), (bauble, 60, 86, '#3e9a5a'),
        (lantern, 76, 88), (bauble, 98, 86, '#d8302a'), (cone, 112, 90), (bauble, 126, 92, '#e8b030'), (bell, 70, 100), (bauble, 138, 100, '#d8302a'), (birdo, 52, 102)]
ol = G(W, H)
for o in orns: o[0](ol, *o[1:])
ol.outline(K); stamp(g, ol)
for o in orns:   # a soft glint on the needles next to the glass
    x, y = o[1], o[2]
    for dx, dy in ((-5, 1), (5, 1)):
        if g.p[y + dy][x + dx] in GREENS: g.p[y + dy][x + dx] = GREENS[min(7, GREENS.index(g.p[y + dy][x + dx]) + 2)]

# the star on top with rays of light
def star(l):
    cx, cy, r = TC, 11, 7.5
    pts = [(cx + math.cos(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .42), cy + math.sin(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .42)) for i in range(10)]
    l.poly(pts, '#f8d040')
    for y in range(H):
        for x in range(W):
            if l.p[y][x] == '#f8d040' and x < cx and y < cy + 1: l.p[y][x] = '#fff0a0'
            elif l.p[y][x] == '#f8d040' and x > cx + 1 and y > cy: l.p[y][x] = '#e0a828'
    l.put(cx - 1, cy - 2, '#ffffff')
stamp(g, lay(star))
for a in range(0, 360, 30):
    for d in (10, 11, 13) if a % 60 == 0 else (10,):
        x, y = int(TC + math.cos(math.radians(a)) * d), int(11 + math.sin(math.radians(a)) * d * .8)
        if 0 <= x < W and 0 <= y < H and g.p[y][x] not in GREENS and g.p[y][x] != K: g.p[y][x] = mix(g.p[y][x], '#fff6c8', .7)

# presents under the tree with ribbons, bows and tags; a mouse peeks out
def presents(l):
    l.rect(56, 106, 74, 120, '#3e6ad0'); l.rect(56, 106, 74, 108, '#5a8ae8'); l.rect(64, 106, 66, 120, '#f0c040'); l.rect(56, 112, 74, 113, '#f0c040')
    ell(l, 62, 104, 3, 2, '#f0c040'); ell(l, 68, 104, 3, 2, '#f0c040'); l.rect(64, 104, 66, 105, '#e0a828')
    l.rect(108, 110, 124, 122, '#4e9a5a'); l.rect(108, 110, 124, 111, '#6ab878'); l.rect(115, 110, 117, 122, '#e2382e'); l.rect(108, 115, 124, 116, '#e2382e')
    ell(l, 113, 108, 2.6, 1.8, '#e2382e'); ell(l, 119, 108, 2.6, 1.8, '#e2382e')
    l.rect(120, 117, 125, 120, '#f4ece0'); l.put(121, 118, '#e2382e')
    l.rect(76, 112, 86, 121, '#f4ece0'); l.rect(80, 112, 82, 121, '#c8463c'); l.rect(76, 116, 86, 117, '#c8463c')
    for x in range(77, 86, 3): l.put(x, 114, '#e8b84a'); l.put(x + 1, 119, '#e8b84a')
stamp(g, lay(presents))
ms = G(W, H); WP.mouse(ms, 100, 116, False); ms.outline(K); stamp(g, ms)

# the tray at the bottom: a wooden box lined with red velvet, every compartment holds an ornament
def tray(l):
    l.rect(2, 121, 177, 134, '#7a4a28'); l.rect(4, 123, 175, 133, '#a8302a')
    for x in range(4, 176):
        for y in range(123, 134):
            if (x + y) % 5 == 0: l.p[y][x] = '#8a2420'
    for x in range(23, 175, 19): l.rect(x, 123, x + 1, 133, '#7a4a28'); l.put(x, 123, '#a8683c')
    l.rect(2, 121, 177, 121, '#a8683c')
stamp(g, lay(tray))
tl = G(W, H)
items = [(bauble, '#d8302a'), (bauble, '#e8b030'), (bauble, '#3e6ad0'), (strawstar,), (cone,), (bell,), (ginger,), (birdo,), (cane,)]
for i, it in enumerate(items):
    x = 13 + i * 19; y = 129
    it[0](tl, x, y, *it[1:])
tl.outline(K); stamp(g, tl)

# Gaston on the right with his Santa hat, holding up a bauble; a bauble on its way to a free hook (glowing)
hg = G(W, H); ox, oy = WP.ham(hg, 152, 116, WP.FACE('happy', 'grin', 'up')); stamp(g, hg)
fl = G(W, H); bauble(fl, 138, 62, '#c83a8a'); fl.outline(K); stamp(g, fl)
for k in range(5): g.put(141 + k * 2, 68 + k * 3, '#fff6c8')
for (x, y) in ((122, 60),):
    for d in range(-2, 3): g.put(x + d, y, '#fff6c8'); g.put(x, y + d, '#fff6c8')

im = Image.new('RGB', (W, H)); P = im.load()
for y in range(H):
    for x in range(W): P[x, y] = hexrgb(g.p[y][x] or '#ffffff')
im.resize((W * 4, H * 4), Image.NEAREST).save('tree_closeup2.png'); print('ok')
