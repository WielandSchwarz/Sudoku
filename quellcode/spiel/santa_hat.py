# Santa hat for the detailed hamster (48 x 46 sprite space): front and back (tip flops the other way), as svg paths -> xmas_hat.json
import json
from lib import G
K = '#3a2414'; R, R2, R3 = '#d8382e', '#a8241e', '#f05a4a'; WH, WH2 = '#fbf7f0', '#dcd2c4'
def hat_grid(mirror=False):
    g = G(48, 46)
    g.poly([(13, 9), (16, 4), (21, 1), (27, 0), (32, 1), (37, 3), (41, 6), (42, 9), (39, 9), (36, 7), (35, 9)], R)
    for y in range(0, 10):                       # shading: lighter left, darker right edge of the cone
        for x in range(48):
            if g.p[y][x] == R:
                if x < 18 + y // 3 and y > 2: g.p[y][x] = R3
                elif x > 31 and y < 6: g.p[y][x] = R2
    g.rect(22, 2, 25, 2, R3)
    for y in range(8, 13):                       # the white fur band, round at both ends
        x0, x1 = (12, 35) if 9 <= y <= 11 else (13, 34)
        g.rect(x0, y, x1, y, WH)
    for x in range(13, 35, 3): g.put(x, 12, WH2); g.put(x + 1, 8, WH2)
    for y in range(7, 13):
        for x in range(38, 46):
            if (x + .5 - 42) ** 2 + (y + .5 - 9.5) ** 2 <= 7.5: g.put(x, y, WH)
    g.put(43, 11, WH2); g.put(42, 11, WH2)
    g.outline(K)
    if mirror:
        m = G(48, 46)
        for y in range(46):
            for x in range(48): m.p[y][x] = g.p[y][47 - x]
        g = m
    return g
def svg(g): return ''.join('<path fill="%s" d="%s"/>' % (c, ''.join(p)) for c, p in g.paths().items())
if __name__ == '__main__':
    json.dump({'hat': svg(hat_grid()), 'hat_back': svg(hat_grid(True))}, open('xmas_hat.json', 'w')); print('ok')
