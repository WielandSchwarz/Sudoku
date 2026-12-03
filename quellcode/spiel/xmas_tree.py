# Christmas tree for the living room (small, replaces the plant) and the decorating close-up (big). Design mock -> PNGs.
import json, re, math, random
from lib import G
from PIL import Image
import winter_pics as WP     # reuse sprite helpers (hamster with Santa hat, flakes, window ...)
K = '#3a2414'
T1, T2, T3, T4 = '#2e5e34', '#3e7a44', '#5a9a5a', '#244a2a'

def tree(g, cx, top, h, w, tiers=5, stand=True):
    """a layered fir: tiers that get wider downwards, light left edge, dark undersides; returns hook spots"""
    hooks = []
    th = h / tiers
    for t in range(tiers):
        y0 = top + int(t * th * .82); y1 = top + int((t + 1) * th * .82 + th * .35)
        wt = w * (.28 + .72 * (t + 1) / tiers) / 2
        for y in range(y0, y1):
            f = (y - y0) / max(1, y1 - y0); hw = int(wt * (.18 + .82 * f))
            for x in range(cx - hw, cx + hw + 1):
                c = T2
                if x < cx - hw * .55: c = T3
                if x > cx + hw * .45: c = T1
                if y > y1 - 3: c = T4 if (x + y) % 4 else T1
                g.put(x, y, c)
            if y == y1 - 1:                                  # zig-zag branch tips at the bottom of each tier
                for x in range(cx - hw, cx + hw + 1, 4): g.put(x, y + 1, T4); g.put(x + 1, y + 1, T4)
        for k in range(1 + t):                               # hook spots, spread over the tier
            fx = (k + .5) / (1 + t) - .5
            hooks.append((int(cx + fx * wt * 1.5), int(y1 - (y1 - y0) * .35)))
    trunk_y = top + int(h * .82 + th * .35)
    if stand:
        g.rect(cx - 3, trunk_y, cx + 3, trunk_y + 4, '#7a4428')
        g.poly([(cx - 10, trunk_y + 4), (cx + 10, trunk_y + 4), (cx + 8, trunk_y + 13), (cx - 8, trunk_y + 13)], '#c8463c')
        g.rect(cx - 10, trunk_y + 4, cx + 10, trunk_y + 5, '#e8706a'); g.rect(cx - 8, trunk_y + 8, cx + 8, trunk_y + 8, '#ffd84a')
    g.outline(K)
    return hooks

ORN = {   # ornament sprites for the close-up
    'red':  ["..y..", ".yyy.", "rrrrr", "rwrrr", "rrrrr", "rrrrr", ".rrr."],
    'gold': ["..y..", ".yyy.", "ggggg", "gWggg", "ggggg", "ggggg", ".ggg."],
    'blue': ["..y..", ".yyy.", "bbbbb", "bWbbb", "bbbbb", "bbbbb", ".bbb."],
    'star': ["...s...", "...s...", "sssssss", ".sssss.", "..sss..", ".ss.ss.", ".s...s."],
    'cone': [".c.", "ccc", "CcC", "ccc", "CcC", "ccc", ".c."],
    'bell': ["..y..", ".ggg.", ".ggg.", "ggggg", "ggggg", "..k.."],
    'cookie': [".ddd.", "dwdwd", "ddddd", ".ddd.", "dd.dd", "d...d"],
    'bird': [".rr...", "rrrr.k", "rwrrrr", ".rrrr."],
    'cane': [".ww.", "w..r", "r...", "w...", "r...", "w...", "r..."],
}
OPAL = {'y': '#ffd84a', 'r': '#e2382e', 'w': '#ffffff', 'g': '#f0b828', 'W': '#fff6c8', 'b': '#3e7ad8', 's': '#f0d070', 'c': '#a86a30', 'C': '#7a4a1e', 'k': '#3a2414', 'd': '#d08a40'}
def orn(g, k, x, y):
    rows = ORN[k]; w = len(rows[0])
    l = G(g.w, g.h)
    for yy, row in enumerate(rows):
        for xx, ch in enumerate(row):
            if ch != '.': l.put(x - w // 2 + xx, y + yy, OPAL[ch])
    l.outline(K)
    for yy in range(g.h):
        for xx in range(g.w):
            if l.p[yy][xx]: g.p[yy][xx] = l.p[yy][xx]
def topstar(g, cx, cy, r=6):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .45
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    l = G(g.w, g.h); l.poly(pts, '#ffd84a'); l.put(int(cx) - 1, int(cy) - 1, '#fff6c8'); l.outline(K)
    for yy in range(g.h):
        for xx in range(g.w):
            if l.p[yy][xx]: g.p[yy][xx] = l.p[yy][xx]
def garland_lights(g, hooks_by_tier, on=True):
    rnd = random.Random(5)
    for (x0, y0), (x1, y1) in zip(hooks_by_tier[:-1], hooks_by_tier[1:]):
        n = max(abs(x1 - x0), 1)
        for i in range(0, n, 5):
            x = x0 + (x1 - x0) * i // n; y = y0 + (y1 - y0) * i // n + int(2 * math.sin(i / 3))
            g.put(x, y, (('#ffd84a', '#ff8a8a', '#a8e8ff', '#c8ff9a')[rnd.randint(0, 3)]) if on else '#7a7a6a')

# ---------------- close-up: decorating screen (180 x 135)
W, H = 180, 135
g = G(W, H)
for y in range(H):
    for x in range(W):
        g.p[y][x] = ('#f4dcc0' if (x // 8 + y // 8) % 2 == 0 and (x % 8 == 0 or y % 8 == 0) else '#f8e6cc') if y < 104 else ('#c88a50' if (y - 104) % 7 else '#a8683c')
g.rect(0, 102, W - 1, 103, '#fff6e8'); g.rect(0, 104, W - 1, 104, K)
win = G(W, H)
win.rect(8, 14, 44, 50, '#a8683c')
for y in range(16, 49):
    for x in range(10, 43): win.put(x, y, '#2a3a6a' if y < 40 else '#ffffff')
win.rect(26, 14, 26, 50, '#a8683c'); win.rect(8, 32, 44, 32, '#a8683c'); win.rect(6, 50, 46, 52, '#c88a50'); win.outline(K)
for yy in range(H):
    for xx in range(W):
        if win.p[yy][xx]: g.p[yy][xx] = win.p[yy][xx]
rnd = random.Random(2)
for i in range(14): g.put(rnd.randint(11, 41), rnd.randint(17, 38), '#ffffff')
rug = G(W, H)
for j, c in enumerate(('#c8463c', '#e8b84a', '#c8463c')):
    for y in range(110, 132):
        for x in range(20, 160):
            if ((x - 90) / (70 - j * 12)) ** 2 + ((y - 121) / (10 - j * 2.4)) ** 2 <= 1: rug.put(x, y, c)
rug.outline(K)
for yy in range(H):
    for xx in range(W):
        if rug.p[yy][xx]: g.p[yy][xx] = rug.p[yy][xx]
tl = G(W, H); hooks = tree(tl, 90, 12, 100, 96, 5)
for yy in range(H):
    for xx in range(W):
        if tl.p[yy][xx]: g.p[yy][xx] = tl.p[yy][xx]
garland_lights(g, [(80, 30), (100, 40), (72, 54), (108, 66), (66, 82), (114, 92)])
placed = {0: 'star', 1: 'red', 3: 'gold', 4: 'cone', 6: 'blue', 7: 'cookie', 9: 'red', 11: 'bell', 12: 'bird'}
for i, (x, y) in enumerate(hooks):
    if i in placed: orn(g, placed[i], x, y)
    else:   # free hooks glow softly while you drag
        g.put(x, y, '#fff6c8'); g.put(x - 1, y + 1, '#fff6c8'); g.put(x + 1, y + 1, '#fff6c8'); g.put(x, y + 2, '#fff6c8')
topstar(g, 90, 10, 7)
# presents under the tree
pr = G(W, H)
pr.rect(60, 108, 74, 118, '#4a8ac8'); pr.rect(66, 108, 68, 118, '#ffd84a'); pr.rect(60, 112, 74, 113, '#ffd84a')
pr.rect(106, 110, 118, 119, '#a8dc6a'); pr.rect(111, 110, 112, 119, '#e2382e'); pr.outline(K)
for yy in range(H):
    for xx in range(W):
        if pr.p[yy][xx]: g.p[yy][xx] = pr.p[yy][xx]
# the tray at the bottom with what is still to hang
tray = G(W, H)
tray.rect(4, 120, 175, 134, '#8a5a30'); tray.rect(6, 122, 173, 132, '#c89060')
for x in range(24, 174, 19): tray.rect(x, 122, x, 132, '#8a5a30')
tray.outline(K)
for yy in range(H):
    for xx in range(W):
        if tray.p[yy][xx]: g.p[yy][xx] = tray.p[yy][xx]
for i, k in enumerate(['red', 'gold', 'blue', 'star', 'cone', 'bell', 'cookie', 'bird', 'cane']): orn(g, k, 15 + i * 19, 124)
# Gaston helps, holding a bauble; a bauble on its way to a hook
hg = G(W, H); WP.ham(hg, 148, 112, WP.FACE('happy', 'grin', 'up'))
for yy in range(H):
    for xx in range(W):
        if hg.p[yy][xx]: g.p[yy][xx] = hg.p[yy][xx]
orn(g, 'gold', 128, 56)
for k in range(6): g.put(132 + k * 3, 64 + k * 2, '#ffffff')
def save(g, name, s=4):
    im = Image.new('RGB', (g.w, g.h)); P = im.load()
    for y in range(g.h):
        for x in range(g.w):
            c = g.p[y][x] or '#ffffff'; P[x, y] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    im.resize((g.w * s, g.h * s), Image.NEAREST).save(name); return im
save(g, 'tree_closeup.png')

# ---------------- small room tree (replaces the plant): 44 x 68, transparent, decorations as tiny dots
rt = G(44, 70)
hk = tree(rt, 22, 6, 52, 42, 4)
rnd = random.Random(7)
for i, (x, y) in enumerate(hk):
    c = ('#e2382e', '#f0b828', '#3e7ad8', '#f0d070')[i % 4]; rt.rect(x, y, x + 1, y + 1, c); rt.put(x, y, '#ffffff' if i % 3 == 0 else c)
for (x0, y0, x1, y1) in ((16, 18, 28, 22), (12, 30, 32, 36), (8, 44, 36, 50)):
    for i in range(0, x1 - x0, 3): rt.put(x0 + i, y0 + (y1 - y0) * i // (x1 - x0), ('#ffd84a', '#ff8a8a', '#a8e8ff')[i % 3])
topstar(rt, 22, 5, 4)
im = Image.new('RGBA', (44, 70), (0, 0, 0, 0)); P = im.load()
for y in range(70):
    for x in range(44):
        c = rt.p[y][x]
        if c: P[x, y] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
im.save('room_tree.png'); print('hooks', len(hooks))
