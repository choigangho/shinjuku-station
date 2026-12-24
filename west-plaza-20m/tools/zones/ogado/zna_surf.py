"""서쪽 출구 북쪽 길(N4)과 골목 남쪽 마당의 표면. 만드는 법과 요철 그림의 형식은 zoy_surf.py와 같다. 사진은 무엇이 어디에 끼는지 보는 데만 썼고 그림은 잡음과 도형으로 새로 그림(추정).
사용: python3 zna_surf.py [이름 ...]"""
import sys
import numpy as np
import zoy_surf as Z
from zoy_surf import start, field, step, blur, flat, mix, cracks, mould, drips, runs, save, paint


def grid(nx, ny, w, h, off=0., jit=.03):
    """줄눈 있는 칸. 돌려주는 값: 칸 번호 두 개, 칸 안의 자리(0~1) 두 개, 끝까지의 거리(mm)"""
    j = np.floor(Z.Y * ny).astype(int) % ny; ux = Z.X * nx + (j % 2) * off; i = np.floor(ux).astype(int) % nx; a, b = (field(6, 60, 1) - .5) * jit, (field(6, 60, 1) - .5) * jit
    u, v = ux % 1 + a * .4, (Z.Y * ny) % 1 + b * .4; return i, j, u, v, np.minimum(np.minimum(u, 1 - u) * w, np.minimum(v, 1 - v) * h)


def gums(n, lo, hi, m):
    g = np.zeros((Z.N, Z.N), "f4"); c = field(30, 200, .8)
    for _ in range(n): x, y, s = Z.rng.random(), Z.rng.random(), Z.rng.uniform(lo, hi); g = np.maximum(g, step(s + (c - .5) * 9 - np.hypot(((Z.X - x + .5) % 1 - .5) * m, ((Z.Y - y + .5) % 1 - .5) * m), 0, 3))
    return g


def pavers(name, nx, ny, m, base, p, off, wide, rough, dirt, gum, n=2048, tilt=.010):
    """보도 블록: 갈아 끼운 색, 기운 장, 닳은 모서리, 껌, 줄눈의 때와 풀"""
    start(name, n); w, h = m * 1000 / nx, m * 1000 / ny; i, j, u, v, e = grid(nx, ny, w, h, off); r = Z.rng; pick = lambda a: a[j, i]; chip = field(30, 220, .8); wd = wide + 5 * np.clip(chip - .8, 0, 1) * 5 * step(field(2, 9, 1.2), .3, .8); b = step(e, wd * .4, wd * 1.3 + 1)
    base = np.array(base, "f4"); sp = field(200, 900, 0); col = base[pick(r.choice(len(base), (ny, nx), p=p))] * (1 + pick(r.normal(0, .055, (ny, nx))) + rough * (sp - .5) + .13 * (field(3, 40, 1.1) - .5))[..., None]; col[field(300, 900, 0) > .99] *= 1.35
    H = b * (4 + pick(r.normal(0, tilt, (ny, nx))) * (u - .5) * w + pick(r.normal(0, tilt, (ny, nx))) * (v - .5) * h + pick(r.normal(0, .7, (ny, nx)))) + .5 * sp * b + (1 - b) * field(60, 400, .5) + 3 * field(1, 5, 1.8)
    col = mix(col, flat(.13, .122, .11) * (.7 + .6 * field(60, 500, .4))[..., None], (1 - b) * .88); col = mix(col, (.17, .16, .14), np.exp(-e / 10) * step(chip, .3, 1) * .4)
    k = cracks(2, 14, .010, .12); col = mix(col, (.09, .085, .08), k * .8); H -= 3 * k; g = gums(gum, 7, 14, m * 1000); col = mix(col, (.16, .155, .15), g * .7); H += g * .7
    big = step(field(1, 7, 1.4), .5, 1.0); col *= (1 - dirt * big)[..., None]; moss = (1 - b) * step(field(3, 30, 1), .8, 1); col = mix(col, (.20, .24, .11), moss * .6)
    save(name, col, H, b * (.15 + .06 * pick(r.random((ny, nx))) + .05 * field(2, 90, 1.6)) + .05, m)


def zna_pav(): pavers("zna_pav", 12, 24, 2.4, [(.52, .515, .50), (.48, .48, .475), (.565, .555, .535), (.44, .44, .44)], [.45, .3, .15, .1], .5, 3.0, .24, .20, 40)
def zna_plz(): pavers("zna_plz", 8, 16, 4.8, [(.50, .49, .47), (.43, .43, .43), (.57, .555, .535), (.37, .37, .38), (.45, .435, .415)], [.30, .24, .16, .16, .14], .5, 4.0, .26, .16, 60)
def zna_slb(): pavers("zna_slb", 4, 8, 4.8, [(.545, .545, .54), (.49, .495, .495), (.60, .595, .58)], [.5, .32, .18], .5, 4.5, .34, .20, 22, tilt=.004)


def zna_rda():
    """차도 아스팔트(6m). 드러난 골재, 이어 메운 금, 기름"""
    start("zna_rda", 2048); big, fine = field(260, 900, .1), field(500, 1000, 0); st = step(big, .55, .9); col = flat(.275, .275, .28) * (.80 + .26 * fine + .26 * field(2, 14, 1.4))[..., None]; col = mix(col, flat(.50, .49, .475) * (.6 + .7 * field(300, 900, 0))[..., None], st * .62); H = 1.6 * st + .7 * fine + 5 * field(1, 5, 1.8)
    k = cracks(3, 18, .006, .35); col = mix(col, (.12, .118, .115), k * .6); H -= 1.5 * k; s = cracks(1.6, 6, .030, .16); col = mix(col, (.10, .10, .105), step(s, .35, .6) * .85); H += step(s, .35, .6) * 1.2          # 실금과, 검은 채움재로 메운 굵은 금
    oil = step(field(2, 50, 1.2), .82, 1.05); col *= (1 - .20 * oil)[..., None]; dust = step(field(1, 9, 1.3), .55, 1); col = mix(col, (.45, .43, .40), dust * .22); save("zna_rda", col, H, .12 + .10 * fine + .12 * oil + .1 * step(s, .35, .6), 6., bump=1.1)


def zna_lin():
    """닳은 흰 도로 표시(2m). 벗겨진 자리에는 아스팔트가 보임"""
    start("zna_lin", 1024); f = field(6, 300, .75); k = step(f + .22 * step(field(2, 10, 1.3), .4, 1), .97, 1.03); c = cracks(5, 24, .008, .3); k = np.clip(k + c, 0, 1); col = flat(.86, .86, .84) * (.86 + .12 * field(3, 30, 1) + .05 * field(100, 500, 0))[..., None]; tyre = step(field(2, 14, 1.2, .15, 1), .55, 1); col = mix(col, (.50, .49, .47), tyre * .35)
    a = flat(.26, .26, .265) * (.75 + .5 * field(200, 500, .1))[..., None]; save("zna_lin", mix(col, a, k * .92), 1.6 * (1 - k) + .5 * field(200, 500, 0), .16 + .10 * (1 - k), 2.)


def zna_pan():
    """백화점 벽의 흰 법랑 강판(4.8m x 4.8m, 1.2m x 0.8m 장). 장마다 출렁이는 면, 검은 줄눈, 볼트 밑 물때"""
    start("zna_pan", 2048); i, j, u, v, e = grid(4, 6, 1200, 800, 0, 0); r = Z.rng; pick = lambda a: a[j, i]; col = flat(.84, .82, .80) * (1 + pick(r.normal(0, .014, (6, 4))) + .05 * (field(2, 14, 1.4) - .5))[..., None]; g = np.exp(-(e / 4.5) ** 2); q = np.sin(u * np.pi) * np.sin(v * np.pi)
    H = q * pick(r.normal(0, 7, (6, 4))) + 6 * np.sin(u * 2 * np.pi * 1 + pick(r.uniform(0, 6, (6, 4)))) * np.sin(v * np.pi) * pick(r.normal(0, .55, (6, 4))) - 9 * g; col = mix(col, (.34, .33, .32), g * .85); dr = drips(1.6, .60) * np.exp(-v / .55); col = mix(col, (.42, .41, .385), dr * .13); col = mix(col, (.36, .35, .33), np.exp(-v * 800 / 14) * .22)
    dirt = field(1, 9, 1.6); col = mix(col, (.60, .59, .56), dirt * .05); save("zna_pan", col, H, (.42 - .06 * dirt - .05 * dr) * (1 - g), 4.8, bump=1.)


def zna_grn():
    """잿빛 돌벽(3.6m, 0.9m x 0.6m 판). 잔 알갱이, 판마다 다른 빛깔, 흘러내린 물자국, 흰 백화"""
    start("zna_grn", 1024); i, j, u, v, e = grid(4, 6, 900, 600, .5, .004); r = Z.rng; sp = field(150, 500, 0); col = flat(.50, .505, .505) * (1 + r.normal(0, .045, (6, 4))[j, i] + .42 * (sp - .5) + .10 * (field(2, 30, 1.2) - .5))[..., None]; g = np.exp(-(e / 5) ** 2); col = mix(col, (.20, .20, .20), g * .8); col = mix(col, (.24, .245, .25), drips(1.3, .58) * .26); lime = step(field(3, 90, 1), .80, 1.02) * np.exp(-(e / 26) ** 2); col = mix(col, (.62, .62, .61), lime * .30)
    save("zna_grn", col, .5 * sp - 5 * g + r.normal(0, .8, (6, 4))[j, i], (.15 + .04 * field(2, 60, 1.6)) * (1 - g), 3.6)


def tiles(name, nx, ny, m, tall, c, var, seam, off, gloss, n=1024, drip=.24, fall=.004):
    """외벽 타일: 칸마다 다른 빛깔, 때 찬 줄눈, 떨어진 장, 흘러내린 자국"""
    start(name, n); w, h = m * 1000 / nx, tall * 1000 / ny; i, j, u, v, e = grid(nx, ny, w, h, off, .02); r = Z.rng; b = step(e, seam * .5, seam * .5 + 1.6); t = r.normal(0, var, (ny, nx)); hue = r.normal(0, var * .35, (ny, nx)); col = flat(*c) * np.stack([1 + (t + hue)[j, i], 1 + t[j, i], 1 + (t - hue)[j, i]], -1) * (1 + .12 * (field(100, 500, .2) - .5))[..., None]
    gone = (r.random((ny, nx)) < fall)[j, i]; col = np.where(gone[..., None], flat(.50, .48, .45) * (.7 + .5 * field(60, 400, .5))[..., None], col); col = mix(col, np.array((.30, .29, .27)) * (.7 + .6 * field(2, 30, 1.1))[..., None], (1 - b) * .62); col = mix(col, np.array(c) * .42, drips(1.2, .60) * drip); col = mix(col, (.12, .115, .10), mould(.0009, 1.2) * .5)
    H = np.where(gone, .5 * field(60, 400, .4), b * (3 + r.normal(0, .008, (ny, nx))[j, i] * (u - .5) * w + r.normal(0, .010, (ny, nx))[j, i] * (v - .5) * h) + .3 * field(100, 500, .2)) + 2 * field(1, 5, 1.8); save(name, col, H, np.where(gone, .05, b * gloss * (.8 + .2 * field(2, 60, 1.6))) + .04, m, tall)


def zna_gtl(): tiles("zna_gtl", 20, 40, 2.0, 2.0, (.76, .73, .68), .04, 5, .5, .55)
def zna_wtl(): tiles("zna_wtl", 40, 40, 2.0, 2.0, (.80, .80, .785), .03, 4, 0, .75, drip=.2)
def zna_brk(): tiles("zna_brk", 8, 24, 2.0, 1.8, (.80, .765, .69), .05, 9, .5, .12, drip=.2, fall=0)
def zna_rbk(): tiles("zna_rbk", 9, 26, 2.0, 1.95, (.42, .235, .175), .12, 9, .5, .14, fall=.004)


def zna_cob():
    """둥근 돌을 박은 벽(1.6m)"""
    start("zna_cob", 1024); from_ = Z.cKDTree; r = Z.rng; P = r.random((150, 2))
    for _ in range(6):                                                                                               # 고르게 벌림
        d, k = from_(P, boxsize=1).query(P, k=2); q = P - P[k[:, 1]]; q -= np.round(q); P = (P + q / np.maximum(d[:, 1:], 1e-6) * .008) % 1
    w = (field(4, 30, 1) - .5) * .02; Q = np.stack([(Z.X + w) % 1, (Z.Y + w) % 1], -1).reshape(-1, 2) % 1.; d, k = from_(P, boxsize=1).query(Q, k=2, workers=-1); gap = ((d[:, 1] - d[:, 0]) * 1600).reshape(Z.N, Z.N); k = k[:, 0].reshape(Z.N, Z.N); b = step(gap, 6, 26); base = np.array([(.47, .44, .40), (.36, .34, .32), (.56, .50, .42), (.42, .33, .27)], "f4")
    col = base[r.integers(0, 4, 150)[k]] * (1 + r.normal(0, .10, 150)[k] + .35 * (field(80, 500, .3) - .5))[..., None]; col = mix(col, flat(.21, .20, .185) * (.7 + .6 * field(50, 400, .4))[..., None], (1 - b) * .9); H = 26 * np.sqrt(np.clip(gap / 70, 0, 1)) + 1.5 * field(60, 400, .6); save("zna_cob", col, H, .10 + .16 * b, 1.6, bump=.8)


def zna_con():
    """칠한 콘크리트 벽(3.6m). 거푸집 자국, 금을 메운 줄, 흘러내린 검은 때"""
    start("zna_con", 1024); y = Z.Y * 3.6; x = Z.X * 3.6; s = field(100, 500, 0); col = flat(.70, .69, .665) * (.84 + .20 * field(2, 16, 1.4) + .06 * s)[..., None]; e = np.minimum(np.abs((x % .9) - .0), .9 - (x % .9)); f = np.minimum(y % 1.8, 1.8 - y % 1.8); g = np.clip(np.exp(-(e / .004) ** 2) * .5 + np.exp(-(f / .004) ** 2), 0, 1); col = mix(col, (.36, .355, .34), g * .5)
    top = drips(1.1, .54); col = mix(col, (.235, .23, .215), top * .32); col = mix(col, (.11, .105, .095), step(field(5, 34, .5, 1., .02), .92, .98) * .22); k = cracks(3, 18, .010, .4); col = mix(col, (.17, .165, .16), k * .8); p = step(cracks(1.6, 6, .05, .3), .3, .6); col = mix(col, (.76, .75, .73), p * .45); col = mix(col, (.10, .10, .085), mould(.002, 1.3, step(field(2, 14, 1.3), .5, 1.1)) * .7)
    save("zna_con", col, .7 * s + 3 * field(2, 40, 1.5) - 2 * g - 3 * k + 1. * p, .10 + .06 * field(3, 30, 1), 3.6)


ALL = "pav plz slb rda lin pan grn gtl wtl brk rbk cob con".split()
if __name__ == "__main__":
    for q in sys.argv[1:] or ALL: globals()["zna_" + q]()
