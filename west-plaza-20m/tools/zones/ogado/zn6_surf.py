"""철길 밑 굴다리 구역(N6)의 되풀이되는 표면. 만드는 법과 요철 그림의 형식은 zoy_surf.py와 같다. 사진은 무엇이 어디에 끼는지 보는 데만 썼고 그림은 잡음과 도형으로 새로 그림(추정).
사용: python3 zn6_surf.py [이름 ...]"""
import sys
import numpy as np
import zoy_surf as Z
from zoy_surf import start, field, step, blur, flat, mix, cracks, mould, drips, paint, save
from zna_surf import grid, pavers, tiles


def zn6_gir():
    """다리 들보의 초록 칠(4m x 2m). 위 0~.5는 배 부분, 아래쪽은 리벳 두 줄이 박힌 날개. 칠이 일어나 녹이 비치고 그을음이 앉음"""
    start("zn6_gir", 2048); x, y = Z.X * 4, Z.Y * 2; col, h, w = paint((.13, .42, .28), .75); d = field(2, 30, 1.2); col = mix(col, (.045, .17, .115), d * .32); col = mix(col, (.24, .48, .35), step(field(20, 300, .6), .84, 1) * .5); sp = field(200, 900, 0); col *= (.93 + .14 * sp)[..., None]
    for y0, p in ((.10, .16), (.24, .16), (1.62, .11), (1.88, .11)):                                              # 리벳
        a = np.hypot((x / p % 1 - .5) * p, y - y0); k = step(.017 - a, 0, .003); h += 7 * np.sqrt(np.clip(1 - (a / .017) ** 2, 0, 1)); ring = np.exp(-((a - .021) / .004) ** 2); col = mix(col, (.13, .075, .045), ring * (.35 + .5 * field(8, 90, .7))); col = mix(col, (.13, .42, .28), k * .4)
    for y0 in (.0, .5, 1.5): col = mix(col, (.05, .05, .045), np.exp(-(np.abs(y - y0) / .012) ** 2) * .7); h -= 2 * np.exp(-(np.abs(y - y0) / .006) ** 2)
    dr = drips(1.2, .58); col = mix(col, (.23, .12, .065), dr * step(field(2, 12, 1.2), .55, .95) * .55); col = mix(col, (.055, .06, .055), step(field(1, 7, 1.3), .45, 1) * .42); save("zn6_gir", col, h, .32 - .24 * w - .10 * d, 4., 2., bump=.9)


def zn6_sof():
    """다리 밑의 골판(2.4m). 가로로 골이 지고, 겹친 이음매와 나사, 흘러내린 녹물"""
    start("zn6_sof", 1024); x, y = Z.X * 2.4, Z.Y * 2.4; p = .15; f = np.abs((y / p) % 1 - .5) * 2; pr = step(f, .28, .52); col, h, w = paint((.15, .33, .235), .5); col = mix(col, (.07, .12, .09), (1 - pr) * .55); d = field(2, 14, 1.3); col = mix(col, (.10, .11, .10), d * .55); h = h * .5 + 26 * pr; e = np.abs((x / 1.2) % 1 - .5) * 1.2; col = mix(col, (.05, .05, .045), np.exp(-(e / .006) ** 2) * .8)
    a = np.hypot((x / .3 % 1 - .5) * .3, (y / p % 1 - .0) * p); col = mix(col, (.22, .12, .07), step(.018 - a, 0, .008) * .8); st = step(field(2, 22, 1.1, 1., .4), .74, 1.0); col = mix(col, (.30, .19, .11), st * .5); lime = step(field(3, 30, 1), .86, 1); col = mix(col, (.52, .52, .47), lime * .14); save("zn6_sof", col, h, .14 - .1 * w, 2.4, bump=.55)


def zn6_cvr():
    """들보 밑을 덮은 잿빛 판(3.6m). 이음매마다 나사, 처진 자국, 물 얼룩"""
    start("zn6_cvr", 1024); i, j, u, v, e = grid(2, 4, 1800, 900, 0, 0); r = Z.rng; pick = lambda a: a[j, i]; col = flat(.36, .40, .37) * (1 + pick(r.normal(0, .05, (4, 2))) + .16 * (field(2, 18, 1.3) - .5) + .06 * (field(100, 500, 0) - .5))[..., None]; g = np.exp(-(e / 5) ** 2); col = mix(col, (.08, .085, .08), g * .9); H = 9 * np.sin(u * np.pi) * np.sin(v * np.pi) * pick(r.normal(0, 1, (4, 2))) - 7 * g
    uu, vv = u * 1800, v * 900; a = np.minimum(np.hypot((uu % 300) - 150, np.minimum(vv, 900 - vv) - 32), np.hypot((vv % 300) - 150, np.minimum(uu, 1800 - uu) - 32)); k = step(9 - a, 0, 3); col = mix(col, (.18, .17, .15), step(17 - a, 0, 10) * .5); H += 3 * k; st = step(field(1, 12, 1.4), .62, .72); rim = np.clip(st - blur(st, 9), 0, 1); col = mix(col, (.29, .30, .26), st * .22); col = mix(col, (.22, .18, .12), rim * .45); col = mix(col, (.12, .125, .12), field(1, 6, 1.5) * .35); save("zn6_cvr", col, H, .16 * (1 - g), 3.6)


def zn6_red():
    """버스 차로의 붉은 포장(4m x 4m, 가로가 차로를 가로지르는 쪽). 바퀴가 지난 줄을 따라 붉은 칠이 벗겨져 검은 아스팔트가 드러남"""
    start("zn6_red", 2048); big, fine = field(260, 900, .1), field(500, 1000, 0); st = step(big, .55, .9); a = flat(.19, .185, .19) * (.80 + .3 * fine + .2 * field(2, 14, 1.4))[..., None]; a = mix(a, flat(.40, .39, .375) * (.6 + .7 * field(300, 900, 0))[..., None], st * .5); red = flat(.40, .19, .175) * (.84 + .22 * fine + .16 * field(3, 40, 1.2))[..., None]; red = mix(red, flat(.52, .27, .24), st * .4)
    ln = field(4, 34, .9, 1., .05); ln2 = field(20, 160, .7, 1., .05); w = step(ln * .74 + ln2 * .26 + .10 * (field(60, 500, .4) - .5), .50, .60); ed = field(100, 600, .3); w = np.clip(w - .35 * (ed > .9), 0, 1); col = mix(red * 1.12, a, w * .55); H = 1.6 * st + .7 * fine + .9 * (1 - w) + 4 * field(1, 5, 1.8); k = cracks(4, 18, .008, .3); col = mix(col, (.07, .065, .065), k * .7); H -= 2 * k; save("zn6_red", col, H, .11 + .10 * fine + .05 * w, 4., bump=1.1)


def zn6_brk():
    """역 앞마당의 색 섞인 벽돌 바닥(2.4m)"""
    pavers("zn6_brk", 12, 24, 2.4, [(.47, .33, .27), (.55, .44, .36), (.40, .37, .35), (.60, .52, .44), (.36, .25, .22)], [.34, .24, .18, .14, .10], .5, 3.2, .22, .20, 34)


def zn6_rbr():
    """철길 둑의 오래된 돌담(3m). 이끼와 물때, 흰 백화, 빠진 줄눈"""
    start("zn6_rbr", 2048); r = Z.rng; i, j, u, v, e = grid(8, 12, 375, 250, .5, .10); pick = lambda a: a[j, i]; chip = field(20, 200, .8); wd = 7 + 16 * step(chip, .75, 1); b = step(e, wd * .4, wd); base = np.array([(.52, .35, .27), (.45, .31, .245), (.57, .42, .33), (.39, .30, .255)], "f4"); col = base[pick(r.integers(0, 4, (12, 8)))] * (1 + pick(r.normal(0, .09, (12, 8))) + .34 * (field(60, 600, .4) - .5) + .22 * (field(3, 40, 1.1) - .5))[..., None]
    col = mix(col, flat(.24, .22, .19) * (.6 + .7 * field(60, 400, .4))[..., None], (1 - b) * .85); H = b * (16 + 10 * chip + pick(r.normal(0, 3, (12, 8)))) + 3 * field(60, 400, .5); ms = step(field(1, 14, 1.2) + .3 * (1 - b), .60, .95); col = mix(col, flat(.17, .21, .085) * (.6 + .8 * field(60, 600, .3))[..., None], ms * .30); H += ms * 3 * field(100, 500, .3); col = mix(col, (.11, .10, .085), drips(1.4, .55) * .55); lime = step(field(4, 70, 1), .83, 1); col = mix(col, (.62, .60, .55), lime * .42); save("zn6_rbr", col, H, .07 + .10 * (1 - ms) * field(2, 40, 1), 3., bump=.75)


def zn6_bar():
    """선로 옆 방음벽(2m x 2m). 가로로 골이 진 바랜 알루미늄 판"""
    start("zn6_bar", 1024); x, y = Z.X * 2, Z.Y * 2; p = .25; f = (y / p) % 1; pr = np.where(f < .12, 0, np.where(f < .22, (f - .12) * 10, np.where(f < .88, 1, 1 - (f - .88) / .12))); n = np.floor(y / p).astype(int) % 8; col = flat(.70, .69, .655) * (1 + Z.rng.normal(0, .03, 8)[n] + .10 * (field(2, 20, 1.3) - .5) + .04 * (field(100, 500, 0) - .5))[..., None]; col = mix(col, (.13, .13, .125), (1 - pr) * .55)
    dr = drips(1.2, .52); col = mix(col, (.32, .30, .26), dr * .50); col = mix(col, (.22, .23, .17), step(field(2, 16, 1.2), .66, 1) * .18); e = np.abs(x % 2 - 1); col = mix(col, (.10, .10, .10), np.exp(-((1 - e) / .008) ** 2)); s = np.hypot((x / .25 % 1 - .5) * .25, (f - .17) * p); col = mix(col, (.3, .22, .15), step(.012 - s, 0, .005) * .7); save("zn6_bar", col, 22 * pr + 2 * field(2, 14, 1.4), .30 * pr - .12 * dr * pr, 2., bump=.8)


def zn6_ceil():
    """보행 굴 천장의 노란 법랑 판(3m x 3m, 1.5m x 1.0m 장). 우그러져 불빛이 일그러져 비침"""
    start("zn6_ceil", 1024); i, j, u, v, e = grid(2, 3, 1500, 1000, 0, 0); r = Z.rng; col = flat(.80, .70, .46) * (1 + r.normal(0, .02, (3, 2))[j, i] + .05 * (field(2, 14, 1.4) - .5))[..., None]; g = np.exp(-(e / 4) ** 2); col = mix(col, (.30, .25, .15), g * .85); st = step(field(2, 20, 1.2), .80, 1); col = mix(col, (.48, .36, .19), st * .35); H = 16 * field(2, 8, 2.) * step(e, 0, 120) - 6 * g; save("zn6_ceil", col, H, (.95 - .12 * st) * (1 - g), 3.)


def zn6_stn():
    """보행 굴의 갈색 벽돌 타일(1.6m)"""
    tiles("zn6_stn", 8, 26, 1.6, 1.59, (.47, .315, .185), .17, 6, .5, .34, drip=.16, fall=.004)


def zn6_tac():
    """노란 점자블록(1.2m, 한 장 30cm). 앞 방향을 알리는 네 줄 돌기. 닳은 자리와 때"""
    start("zn6_tac", 1024); r = Z.rng; x, y = Z.X * 4, Z.Y * 4; fx, fy = x % 1, y % 1; tn = r.normal(0, .06, (5, 5))[np.floor(y).astype(int) % 4, np.floor(x).astype(int) % 4]
    d = np.abs((fy * 4) % 1 - .5) / 4 * .3; e = np.maximum(np.abs(fx - .5) * .3 - .118, 0); h = step(.0145 - np.hypot(d, e), 0, .005); g = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)) * .3; j = 1 - step(g, .0015, .004)
    col = flat(.72, .53, .12) * (1 + tn + .16 * (field(20, 300, .5) - .5) + .12 * (field(2, 14, 1.2) - .5))[..., None]; col = mix(col, (.30, .25, .13), (1 - h) * step(field(3, 40, .9), .35, .9) * .55); col = mix(col, flat(.80, .66, .34), h * .28); col = mix(col, (.13, .12, .10), j * .85); col = mix(col, (.24, .22, .18), step(field(2, 24, 1.1), .62, .95) * .4); save("zn6_tac", col, 16 * h - 6 * j + 1.2 * field(100, 500, 0), .10 + .16 * h, 2., bump=.8)

ALL = "tac gir sof cvr red brk rbr bar ceil stn".split()
if __name__ == "__main__":
    for q in sys.argv[1:] or ALL: globals()["zn6_" + q]()
