"""오모이데요코초의 벽과 바닥 표면. 재질 하나가 그림 두 장: 이름.png는 색, 이름_n.png는 R·G 기울기(그림 좌표의 오른쪽·아래로 오를 때의 비탈, 0.5가 평평)와 B 광택 배율.
사진은 무엇이 어디에 끼고 흐르는지 보는 데만 썼고, 그림은 잡음과 도형으로 새로 그림(추정). field, step, warp, cracks, mould, drips는 구룡성채 저장소의 tools/surface/textures.py에서 가져와 고침.
사용: python3 zoy_surf.py [이름 ...]"""
import os, sys, zlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../game/tex/")
N = 0; rng = None


def start(name, n):
    global N, FX, FY, X, Y, rng
    N = n; FX, FY = np.meshgrid(np.fft.rfftfreq(N) * N, np.fft.fftfreq(N) * N); Y, X = (np.mgrid[0:N, 0:N] / N).astype("f4"); rng = np.random.default_rng(zlib.crc32(name.encode()))


def field(low, high, slope=1.0, sx=1.0, sy=1.0):
    """이어지는 잡음을 0~1로 고르게 편 값. low~high는 한 장에 들어가는 굴곡 수, sx·sy가 1보다 작으면 그 방향으로 길어짐"""
    k = np.hypot(FX / sx, FY / sy); g = np.where((k >= low) & (k <= high * 2), np.maximum(k, 1e-6) ** -slope * np.exp(-((k / high) ** 2)), 0)
    a = np.fft.irfft2(np.fft.rfft2(rng.standard_normal((N, N), "f4")) * g, (N, N)); e = np.quantile(a[::4, ::4], np.linspace(0, 1, 257))
    return np.interp(a, e, np.linspace(0, 1, 257)).astype("f4")


def step(a, lo, hi):
    t = np.clip((a - lo) / (hi - lo), 0, 1); return t * t * (3 - 2 * t)


blur = lambda a, s: nd.gaussian_filter(a, s, mode="wrap")
flat = lambda *c: np.ones((N, N, 3), "f4") * np.array(c, "f4")


def mix(a, b, t): return a + (np.asarray(b, "f4") - a) * (t[..., None] if np.ndim(t) == 2 else t)


def cracks(low, high, width=0.012, keep=0.5):
    dx, dy = ((field(2, high * 2, 1.5) - 0.5) * 0.55 / low for _ in "xy")
    q = np.stack([(X + dx) % 1, (Y + dy) % 1], -1).reshape(-1, 2) % 1.0; near, _ = cKDTree(rng.random((max(5, int(low * low)), 2)), boxsize=1.0).query(q, k=2, workers=-1)
    gap = (near[:, 1] - near[:, 0]).reshape(N, N) * N; return np.exp(-((gap / (width * 160)) ** 2)).astype("f4") * step(field(2, 7, 1.2), 1 - keep, 1 - keep + 0.15)


def mould(amount=0.002, size=1.6, where=None):
    """무리 지어 핀 검은 점"""
    w = step(field(3, 14, 1.3), 0.5, 1.0) if where is None else where; f = field(30, 420, .75); grain = step(f + .42 * w, 1.33 - 20 * amount, 1.40 - 20 * amount) * step(w, .02, .4)
    a, b = ((rng.random((N, N)) < amount * k * w * w).astype("f4") for k in (5, .5)); return np.clip(grain * .85 + blur(a, size * .75) * size**2 * 3 + blur(b, size * 1.6) * size**2 * 11, 0, 1)


def drips(sx=1.0, start_=0.62): return step(field(5, 40, 0.7, sx, 0.045) * 0.6 + field(20, 160, 0.4, sx, 0.02) * 0.4, start_, 0.98)


def runs(seed, length, wander=0.35):
    """seed(0~1)에서 아래로 흘러내린 자국. length는 옅어지는 거리(픽셀)"""
    out = np.zeros_like(seed); acc = np.zeros(N, "f4"); d = np.exp(-1 / (length * np.interp(np.arange(N), np.linspace(0, N, 90), rng.uniform(0.35, 1.6, 90))))
    for i in range(N):
        acc = np.maximum(acc * d, seed[i])
        if rng.random() < wander: j = rng.random(N) < 0.10; acc = np.where(j, np.roll(acc, int(rng.choice([-1, 1]))), acc)
        out[i] = acc
    return blur(out, 0.8)


def save(name, rgb, h, gloss, metres, tall=None, bump=1.0):
    """h는 mm, metres는 그림 한 장의 폭, tall은 높이(없으면 폭과 같음)"""
    kx, ky = bump * N / (metres * 1000), bump * N / ((tall or metres) * 1000)
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 0.5 * kx; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 0.5 * ky; s = 1 / np.maximum(1, np.hypot(dx, dy) / 0.95)
    q = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype("u1")); q(rgb).save(OUT + name + ".png"); q(np.dstack([dx * s * .5 + .5, dy * s * .5 + .5, np.broadcast_to(gloss, (N, N))])).save(OUT + name + "_n.png"); print(name, np.round(rgb.mean((0, 1)), 3))


def zoy_ilb():
    """골목 벽돌 바닥(2.4m). 이가 닳고 기울고 갈아 끼운 벽돌, 검은 때가 찬 줄눈, 낮은 데 고인 물기"""
    start("ilb2", 2048); r = np.floor(Y * 24).astype(int) % 24; o = (r % 2) * 0.5; jx, jy = (field(6, 60, 1.0) - .5) * .05, (field(6, 60, 1.0) - .5) * .09
    ux = X * 12 + o; c = np.floor(ux).astype(int) % 12; u, v = ux % 1 + jx * .5, (Y * 24) % 1 + jy * .5; pick = lambda a: a[r, c]
    e = np.minimum(np.minimum(u, 1 - u) * 200, np.minimum(v, 1 - v) * 100)                                       # 벽돌 끝까지의 거리(mm)
    chip = field(30, 200, .8); wide = 3.2 + 5 * np.clip(chip - .80, 0, 1) * 5 * step(field(2, 9, 1.2), .35, .8); body = step(e, wide * .55, wide * 1.5 + 1.5)
    kind = rng.choice(4, (24, 12), p=[.55, .22, .15, .08]); base = np.array([(.335, .262, .232), (.285, .245, .232), (.395, .300, .252), (.250, .235, .235)], "f4")
    col = base[pick(kind)] * (1 + pick(rng.normal(0, .10, (24, 12))) + .30 * (field(200, 900, 0) - .5) + .22 * (field(20, 160, .8) - .5))[..., None]; col[field(300, 900, 0) > .985] *= 1.5
    tilt = pick(rng.normal(0, .010, (24, 12))) * (u - .5) * 200 + pick(rng.normal(0, .012, (24, 12))) * (v - .5) * 100; low = pick(rng.normal(0, 1.1, (24, 12)))
    h = body * (4.2 + tilt + low) + (1 - body) * .9 * field(60, 400, .5) + body * (.55 * field(150, 800, .3) + .8 * field(10, 60, 1)) + 3.5 * field(1, 5, 1.8)
    for p in range(9):                                                                                          # 깨진 벽돌의 금
        i, j = rng.integers(24), rng.integers(12); t = np.abs((u - .5) * np.cos(p) * 200 + (v - .5) * 100 * 1.6 + (chip - .5) * 26); k = np.exp(-(t / 1.6) ** 2) * ((r == i) & (c == j)); h -= 2.4 * k; col = mix(col, (.07, .06, .055), k * .8)
    dirt = np.clip((1 - body) * .92 + .45 * np.exp(-e / 7) * step(field(4, 30, 1), .3, .9), 0, 1); col = mix(col, flat(.105, .092, .082) * (.7 + .6 * field(60, 500, .4))[..., None], dirt)
    gum = np.zeros((N, N), "f4")
    for _ in range(34): x, y, s = rng.random(), rng.random(), rng.uniform(6, 13); q = np.hypot(((X - x + .5) % 1 - .5) * 2400, ((Y - y + .5) % 1 - .5) * 2400 * rng.uniform(.8, 1.25)); gum = np.maximum(gum, step(s + (chip - .5) * 9 - q, 0, 2.5))
    col = mix(col, (.13, .12, .115), gum * .72); h += gum * .8
    save("zoy_ilb", col, h, .10 + .22 * body * field(8, 60, .8) + .10 * body, 2.4, bump=1.15)


def zoy_asp():
    """가운데 골목 아스팔트(3m). 드러난 골재, 덧댄 자국, 금, 기름과 물기"""
    start("asp2", 2048); big, fine = field(120, 420, .2), field(400, 1000, 0); st = step(big, .62, .90); col = flat(.262, .258, .262) * (.78 + .30 * fine + .30 * field(2, 14, 1.4))[..., None]
    tone = field(100, 380, .2); col = mix(col, flat(.44, .43, .42) * (.6 + .7 * tone)[..., None], st * step(field(2, 12, 1.2), -.2, .8) * .8); h = 1.5 * st + .7 * fine + 6 * field(1, 6, 1.8)
    x, y = X * 3, Y * 3; e = (field(10, 90, .8) - .5) * .03; pt = np.minimum(np.minimum(x - .45, 1.35 - x), np.minimum(y - .9, 2.2 - y)) + e; m = step(pt, 0, .008); col = mix(col, col * .70, m); h += m * 3.2; lip = np.exp(-(pt / .012) ** 2); col = mix(col, (.07, .07, .07), lip * .75); h -= lip * 3
    k = cracks(3, 14, .016, .5); col = mix(col, (.06, .058, .055), k * .8); h -= k * 4; oil = step(field(2, 40, 1.2), .78, 1.05); col *= (1 - .45 * oil)[..., None]; dust = step(field(1, 9, 1.3), .6, 1); col = mix(col, (.42, .39, .35), dust * .18)
    save("zoy_asp", col, h, .12 + .12 * fine + .35 * oil, 3., bump=1.1)


def paint(c, chips=.5, dirt=1.):
    """여러 번 칠한 철판: 색, 높이, 벗겨진 자리"""
    f = field(8, 260, .9); w = step(f * .72 + .28 * field(2, 12, 1.4), 1.0 - .13 * chips, 1.02 - .10 * chips); col = flat(*c) * (.90 + .09 * field(2, 14, 1.4) + .035 * field(60, 600, .3))[..., None]
    old = step(f, .70, .73) * .5; col = mix(col, np.array(c) * (.90, .90, .86), old); rust = flat(.36, .185, .095) * (.55 + .8 * field(30, 400, .6))[..., None]; col = mix(col, rust, w); lip = np.clip(blur(w, 1.2) - w, 0, 1); col = mix(col, (.90, .87, .80), lip * .5)
    return col, .22 * field(10, 40, .8) * dirt + .35 * (1 - w) + .18 * w * field(200, 900, 0) + .10 * old, w


def zoy_emb():
    """동쪽 둑 벽 한 장(6.4m x 6.4m). 위에서부터 남쪽 위 철판 .95, 남쪽 아래 철판 .85, 남쪽 밑벽 1.60, 북쪽 철판 .90, 북쪽 모르타르 위 1.25, 아래 .85"""
    start("emb2", 2048); ym, xm = Y * 6.4, X * 6.4; col, h, w = paint((.860, .835, .790), .35); h += 7 * field(1, 7, 2.0); gloss = .34 - .28 * w - .10 * field(4, 40, 1); seed = np.zeros((N, N), "f4"); seed += .55 * w * (rng.random((N, N)) < .25)
    def bolt(x, y, r=.013):
        nonlocal col, h, seed
        a = np.hypot((xm - x + 3.2) % 6.4 - 3.2, ym - y); k = step(r + .003 - a, 0, .003); h += 6 * np.sqrt(np.clip(1 - (a / r) ** 2, 0, 1)); q = rng.random(); col = mix(col, (.34, .19, .11), step(r * 1.9 - a + (chip - .5) * .02, 0, .008) * (.25 + .7 * q)); col = mix(col, (.62, .59, .55), k * (1 - q * .8)); s = rng.random() ** 1.6; seed = np.maximum(seed, step(r * 1.2 - np.abs((xm - x + 3.2) % 6.4 - 3.2), 0, .01) * (np.abs(ym - y - r) < .004) * s)
    chip = field(30, 200, .8)
    def panels(y0, y1, w_, off, ys):
        nonlocal col, h, seed
        m = (ym >= y0) & (ym < y1); u = (xm - off) % w_; e = np.minimum(u, w_ - u); id_ = np.floor((xm - off) / w_).astype(int) % 16; t = rng.normal(0, .028, 16)[id_]; col = np.where(m[..., None], col * (1 + t)[..., None], col); g = np.exp(-(e / .0045) ** 2) * m; h -= 9 * g; col = mix(col, (.10, .085, .075), g * .9); col = mix(col, col * (.80, .74, .66), np.exp(-e / .03) * m * .55 * step(chip, .2, .8)); d = np.abs(ym - y1); f = np.exp(-np.minimum(d, np.abs(ym - y0)) / .02) * m; col = mix(col, (.30, .20, .14), f * .75 * step(chip, .25, .75)); seed = np.maximum(seed, .6 * g * (rng.random((N, N)) < .012))
        for i in range(round(6.4 / w_)):
            for dx in (.07, .20, w_ - .20, w_ - .07):
                for y in ys: bolt(off + i * w_ + dx, y + rng.normal(0, .006))
    panels(0, .95, 1.6, .25, (.22, .74)); panels(.95, 1.80, 1.28, .5, (1.10, 1.70)); panels(3.40, 4.30, 1.6, .7, (3.52, 3.86, 4.20))
    R_ = runs(seed, 95); edge = np.ones((N, N), "f4")
    for y in (.95, 1.80, 3.40, 4.30): edge *= 1 - np.exp(-(np.clip(ym - y, 0, 9) / .5) ** 2) * (ym > y) * .0
    R_ = np.where(((ym < 1.8) | ((ym > 3.4) & (ym < 4.3))), R_, 0); col = mix(col, (.42, .235, .115), np.clip(R_ * 1.5, 0, 1) * .78); col = mix(col, col * (.70, .69, .64), np.where(ym < 4.3, drips(1.2, .68), 0) * .45)
    # 밑벽과 모르타르: 흙손 자국, 뜬 칠, 금, 떨어진 자리
    mor = ((ym >= 1.80) & (ym < 3.40)) | (ym >= 4.30); sand = field(300, 1000, 0); cloud = field(2, 40, 1.4); c2 = flat(.830, .775, .705) * (.80 + .22 * cloud + .10 * sand)[..., None]; h2 = 1.0 * field(20, 120, .9) + .6 * sand + 9 * field(2, 10, 1.9)
    peel = step(field(3, 120, 1.05), .69, .705); c2 = mix(c2, flat(.62, .575, .51) * (.8 + .3 * sand)[..., None], peel * .45); h2 -= peel * 1.1
    hg = np.where(ym >= 4.30, 6.40 - ym, 3.35 - ym)                                                              # 땅에서의 높이(m)
    n1 = field(4, 60, 1.1); top = np.where(ym >= 4.30, ym - 4.30, ym - 1.80); streak = field(6, 60, .6, 1.0, .03); fall = np.exp(-top / (.25 + .9 * streak)) * step(streak, .50, 1.05)
    c2 = mix(c2, (.20, .175, .145), fall * .60 * np.where(ym >= 4.3, 1, .40)); c2 = mix(c2, (.11, .10, .085), step(field(5, 34, .5, 1.0, .02), .90, .97) * np.exp(-top / 1.0) * np.where(ym >= 4.3, .85, .35))
    for y, d in ((4.36, .030), (5.55, .012), (2.62, .010)):                                                       # 물끊기 턱과 이어 바른 줄
        t = ym - y + (chip - .5) * .008; h2 += d * 420 * step(t, -d, 0) * (1 - step(t, 0, .006)); a = np.exp(-np.clip(t, 0, 9) / .05) * (t > 0) + np.exp(-np.abs(t) / .006); c2 = mix(c2, (.10, .085, .070), np.clip(a, 0, 1) * (.35 + .55 * step(field(4, 40, .8, 1, .2), .2, .8)))
    sp = step(field(3, 90, .95) + .75 * np.exp(-np.clip(hg, 0, 9) / .30) - .30 * step(hg, .5, .9), .93, .96) * (hg < 1.0); rough = field(60, 420, .35, 1., .55); c2 = mix(c2, flat(.40, .355, .30) * (.45 + .95 * rough)[..., None], sp * .92); h2 = h2 - sp * 9 + sp * 9 * rough
    k = cracks(5, 24, .010, .42); c2 = mix(c2, (.085, .075, .065), k * .85); h2 -= k * 4; m = mould(.0045, 1.5, step(n1 * .55 + .75 * np.exp(-np.clip(hg, 0, 9) / .45) + .35 * np.exp(-top / .25), .55, 1.05)); c2 = mix(c2, (.065, .062, .052), m * .9)
    c2 = mix(c2, (.075, .072, .058), step(np.exp(-np.clip(hg, 0, 9) / (.07 + .30 * n1)), .22, .85) * .90); c2 = mix(c2, (.17, .20, .10), step(field(5, 60, 1), .72, .98) * np.exp(-np.clip(hg, 0, 9) / .28) * .55)
    M = mor.astype("f4"); col = mix(col, c2, M); h = h * (1 - M) + h2 * M; gloss = np.where(mor, .06 + .45 * np.exp(-np.clip(hg, 0, 9) / .12), gloss); save("zoy_emb", col, h, gloss, 6.4)


def zoy_tin():
    """칠한 골함석(3.2m, 골 40개). 골 그늘은 요철 그림이 맡고, 색은 누런 흰 칠과 녹, 흘러내린 때"""
    start("tin2", 1024); col, h, w = paint((.800, .765, .695), .15); t = np.sin(X * 40 * 2 * np.pi); h = h + 9 * t * .5; seed = w * (rng.random((N, N)) < .3) * .8; R_ = runs(seed, 110); col = mix(col, (.40, .215, .105), np.clip(R_ * 1.4, 0, 1) * .8); col = mix(col, (.23, .20, .165), drips(1.6, .62) * .5)
    col *= (.90 + .10 * step(t, -1, .6))[..., None]; col = mix(col, (.13, .12, .10), mould(.001, 1.2) * .5); save("zoy_tin", col, h, .34 - .3 * w, 3.2, bump=.8)


def boards(name, c, m, seam, seed, worn, polish, metres=1.1):
    """세로 널. 널마다 다른 나뭇결과 옹이, 벌어진 틈, 손때와 그을음"""
    start(name, 1024); i = np.floor(X * m).astype(int) % m; u = X * m % 1; off = rng.random(m)[i]; tone = rng.normal(0, .13, m)[i]; warm = rng.normal(0, .04, m)[i]; shift = (rng.integers(0, N, m))[i]; yy = (np.arange(N)[:, None] + shift) % N; xx = np.broadcast_to(np.arange(N), (N, N))
    wob = field(1, 6, 1.6)[yy, xx]; rings = .5 + .5 * np.sin((u * (5 + 5 * off) + wob * 5 + off * 9) * 2 * np.pi); fib = field(40, 500, .2, 1.0, .02)[yy, xx]; knots = np.zeros((N, N), "f4")
    for _ in range(int(m * .6)):
        j, y, s = rng.integers(m), rng.random(), rng.uniform(.006, .014); a = np.hypot((X - (j + rng.uniform(.25, .75)) / m), ((Y - y + .5) % 1 - .5) * .62); knots = np.maximum(knots, step(s - a, 0, .006)); rings = rings + (.5 + .5 * np.sin(a / s * 5) - rings) * np.exp(-(a / s / 1.7) ** 2)
    col = flat(*c) * (1 + tone + .13 * (rings - .5) + .36 * (fib - .5))[..., None] * np.stack([1 + warm, 1 + 0 * warm, 1 - warm], -1); col = mix(col, np.array(c) * .33, knots * .75); g = np.exp(-(np.minimum(u, 1 - u) / seam) ** 2); h = .9 * fib + .5 * rings - 6 * g - .7 * knots + rng.normal(0, .9, m)[i] + 1.4 * rng.normal(0, 1, m)[i] * (u - .5); col = mix(col, (.035, .025, .02), g * .92)
    bare = step(field(4, 200, .8, 1., .12) + worn * .1, .88, 1.08); col = mix(col, np.array(c) * 1.5 + .06, bare * .30); soot = step(field(1, 10, 1.4), .45, 1.); col *= (1 - .16 * soot)[..., None]; col = mix(col, (.06, .045, .035), drips(1.4, .66) * .55 * worn); split = step(field(20, 120, .3, 1., .015), .985, .995); col = mix(col, (.04, .03, .025), split * .8); h -= split * 2.5
    save(name, col, h, polish * (.5 + .7 * field(3, 30, 1)) * (1 - bare * .6) * (1 - g), metres)


def zoy_wdk(): boards("zoy_wdk", (.330, .215, .145), 12, .045, 5, 1., .45)
def zoy_whn(): boards("zoy_whn", (.655, .430, .235), 10, .030, 6, .45, .55)


def zoy_sid():
    """가로로 겹친 흰 널(1.1m, 널 10장). 겹친 턱 밑의 그늘과 때, 벗겨진 칠"""
    start("sid2", 1024); v = Y * 10 % 1; j = np.floor(Y * 10).astype(int) % 10; col, h, w = paint((.820, .790, .730), .4); wood = field(30, 400, .3, .03, 1.); col = mix(col, flat(.44, .36, .28) * (.55 + .8 * wood)[..., None], w * .85); col *= (1 + rng.normal(0, .045, 10)[j])[..., None]
    lap = np.exp(-(1 - v) / .035); h = h + 9 * v - .0 + .5 * wood; under = np.exp(-v / .10); col = mix(col, (.17, .14, .11), under * (.30 + .5 * step(field(3, 30, 1., 1, .3), .2, .9))); col = mix(col, (.05, .045, .04), np.exp(-(np.minimum(v, 1 - v) / .025) ** 2) * .85); col = mix(col, (.42, .31, .20), drips(1.3, .50) * .55); col = mix(col, (.09, .08, .065), mould(.0008, 1.2) * .55)
    for x, a, b in ((.32, 0, 4), (.78, 3, 8), (.10, 6, 10)): g = np.exp(-((X - x) / .0018) ** 2) * ((j >= a) & (j < b)); col = mix(col, (.12, .10, .08), g * .8); h -= g * 3
    save("zoy_sid", col, h, .30 - .22 * w, 1.1, bump=.9)


def zoy_mor():
    """기름과 연기에 누렇게 찌든 크림색 벽(3m). 가로 이음 세 줄, 위로 갈수록 진한 갈색 때와 점, 흘러내린 자국"""
    start("mor2", 1024); sand = field(120, 500, 0); col = flat(.800, .690, .500) * (.86 + .17 * field(2, 14, 1.4) + .07 * sand)[..., None]; v = Y * 3 % 1; e = np.minimum(v, 1 - v); sm = field(2, 18, 1.3); smoke = step(sm + .15 * np.exp(-v / .25), .45, 1.05); col = mix(col, (.50, .32, .14), smoke * .42); col = mix(col, (.30, .165, .065), drips(1.2, .60) * (.20 + .5 * np.exp(-v / .35)))
    col = mix(col, (.15, .09, .045), mould(.0035, 1.0, step(sm, .5, 1.15)) * .8); g = np.exp(-(e / .006) ** 2); col = mix(col, (.15, .10, .06), g * .85); col = mix(col, (.36, .21, .09), np.exp(-v / .035) * .6); k = cracks(4, 18, .012, .35); col = mix(col, (.13, .09, .06), k * .8); h = .5 * sand + 2.2 * field(6, 50, 1.2) - 4 * g - 3 * k + 5 * field(1, 6, 1.9); save("zoy_mor", col, h, .16 + .42 * smoke, 3.)


def zoy_til():
    """흰 작은 타일(1m, 10장). 노란 줄눈, 이 빠진 것, 기름때"""
    start("til2", 1024); i, j = np.floor(X * 10).astype(int) % 10, np.floor(Y * 10).astype(int) % 10; u, v = X * 10 % 1, Y * 10 % 1; e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * 100; b = step(e, 1.6, 3.6); col = flat(.79, .775, .715) * (1 + rng.normal(0, .035, (10, 10))[j, i] + .05 * (field(3, 20, 1.2) - .5))[..., None]; miss = np.isin(j * 10 + i, rng.choice(100, 1, False))
    t = rng.normal(0, .012, (2, 10, 10)); h = b * (2.5 + t[0][j, i] * (u - .5) * 100 + t[1][j, i] * (v - .5) * 100) + .2 * field(20, 200, .5); h = np.where(miss, .8 * field(40, 300, .5), h); col = np.where(miss[..., None], flat(.60, .565, .50) * (.7 + .5 * field(40, 300, .5))[..., None], col); gr = field(2, 20, 1.2); col = mix(col, flat(.42, .345, .24) * (.6 + .6 * gr)[..., None], (1 - b) * .9); fat = step(gr, .5, 1.); col = mix(col, (.55, .40, .20), fat * .42); col = mix(col, (.33, .22, .11), drips(1.5, .62) * .5); k = cracks(4, 20, .007, .25); col = mix(col, (.18, .15, .12), k * b * .7)
    save("zoy_til", col, h, np.where(miss, .05, .10 + .85 * b * (1 - .35 * fat)), 1.)


def zoy_pol():
    """아케이드 지붕의 누런 반투명 골판(2m, 골 16개). 먼지, 젖은 낙엽 자국, 이끼"""
    start("pol2", 1024); t = np.sin(X * 16 * 2 * np.pi); col = flat(.79, .63, .335) * (.84 + .13 * t + .12 * field(2, 14, 1.3))[..., None]; col = mix(col, (.30, .215, .10), step(field(3, 40, 1.1), .60, .98) * .62); col = mix(col, (.13, .11, .065), step(field(12, 60, .9), .93, .97) * .85); col = mix(col, (.21, .23, .10), step(field(4, 50, 1.2) - .12 * t, .80, 1.02) * .6); save("zoy_pol", col, 5 * t, .3, 2., bump=.8)


def zoy_tfl():
    """상점가 보도의 회색 돌 타일(2.4m, 30cm 여덟 장). 섞어 깐 짙은 장, 닳은 모서리, 금, 껌, 신발 때"""
    start("tfl", 1024); i, j = np.floor(X * 8).astype(int) % 8, np.floor(Y * 8).astype(int) % 8; jx = (field(6, 60, 1) - .5) * .012; u, v = (X * 8 + jx) % 1, (Y * 8 + jx) % 1; e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * 300; chip = field(20, 160, .8); b = step(e - 7 * np.clip(chip - .86, 0, 1) / .14, 1.5, 4.)
    k = rng.choice(3, (8, 8), p=[.62, .24, .14])[j, i]; base = np.array([(.47, .46, .44), (.39, .385, .37), (.235, .235, .235)], "f4"); sp = field(200, 500, 0); col = base[k] * (1 + rng.normal(0, .05, (8, 8))[j, i] + .34 * (sp - .5) + .10 * (field(3, 30, 1.2) - .5))[..., None]
    t = rng.normal(0, .004, (2, 8, 8)); h = b * (3 + t[0][j, i] * (u - .5) * 300 + t[1][j, i] * (v - .5) * 300 + rng.normal(0, .5, (8, 8))[j, i]) + .35 * sp * b + 2 * field(1, 5, 1.9); col = mix(col, flat(.115, .108, .10) * (.7 + .6 * field(40, 300, .5))[..., None], (1 - b) * .92); col = mix(col, (.16, .15, .135), np.exp(-e / 14) * step(chip, .3, 1) * .55)
    c = cracks(2, 12, .010, .16); col = mix(col, (.09, .085, .08), c * .85); h -= 3 * c; gum = np.zeros((N, N), "f4")
    for _ in range(26): x, y, s = rng.random(), rng.random(), rng.uniform(7, 14); q = np.hypot(((X - x + .5) % 1 - .5) * 2400, ((Y - y + .5) % 1 - .5) * 2400); gum = np.maximum(gum, step(s + (chip - .5) * 8 - q, 0, 3))
    col = mix(col, (.14, .135, .13), gum * .75); h += gum * .7; col *= (1 - .22 * step(field(2, 14, 1.3), .55, 1))[..., None]; save("zoy_tfl", col, h, b * (.28 + .25 * field(4, 30, 1)) + .05, 2.4)


def zoy_shut():
    """가게 셔터(3.8m, 살 50단). 살마다 눌린 자국과 긁힘, 아래쪽 녹, 손이 닿는 자리의 때, 위에서 흐른 물자국"""
    start("shut", 1024); v = Y * 50 % 1; row = np.floor(Y * 50).astype(int) % 50; col, h, w = paint((.640, .610, .535), .35); col *= (1 + rng.normal(0, .022, 50)[row])[..., None]; dent = step(field(2, 9, 1.4), .72, 1.0); h += 5 * np.sin(v * np.pi) ** .6 - 7 * dent; g = np.exp(-(np.minimum(v, 1 - v) / .07) ** 2); col = mix(col, (.12, .105, .09), g * .55)
    seed = w * (rng.random((N, N)) < .3) + g * (rng.random((N, N)) < .0012); col = mix(col, (.40, .22, .115), np.clip(runs(seed, 45) * 1.3, 0, 1) * .7); col = mix(col, (.24, .215, .18), drips(1.1, .56) * .55); s = field(20, 260, .3, .03, 1.) * step(field(3, 20, 1.1), .5, 1); col = mix(col, (.86, .84, .78), step(s, .80, .95) * .35); col = mix(col, (.20, .18, .15), step(field(2, 16, 1.2), .6, 1.1) * .16); save("zoy_shut", col, h, .42 - .3 * w - .12 * g, 3.8)


ALL = "ilb asp emb tin wdk whn sid mor til pol tfl shut".split()
if __name__ == "__main__":
    for q in sys.argv[1:] or ALL: globals()["zoy_" + q]()
