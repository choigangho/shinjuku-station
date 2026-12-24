"""표면 묶음의 공용 그림을 만든다. 사진은 쓰지 않고 모두 계산으로 그린다(무늬는 지어낸 것).
사용: python3 tools/surf/tex.py game/tex   (약 20초)
 surf_<결>.png    512 x 512      결 여덟 가지(paint metal concrete stone glaze asphalt board grain). RG 기울기, B 색 변화(.5가 그대로), A 광택 변화(.5가 그대로)
 surf_macro.png   1024 x 1024    넓은 얼룩. R 뭉게 얼룩, G 세로로 흘러내린 자국, B 긁힘과 신발 자국, A 옅은 먼지
 surf_decal.png   2048 x 2048    데칼 8x8칸. RGB 색, A 덮는 정도
 surf_trim.png    2048 x 2048    트림 시트. RGB 색, A 광택. surf_trim_n.png 요철(RG)
모두 끝이 이어진다(트림은 가로로만, 데칼은 칸마다 따로)."""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1] if len(sys.argv) > 1 else "game/tex"
R = np.random.default_rng(20261223)


def fb(h, w, lo, hi, slope=1.0, ax=1.0, ay=1.0):
    """이어지는 잡음. 그림 하나에 lo~hi번 되풀이되는 무늬만 남긴다. ax, ay가 1보다 작으면 그 방향으로 늘어난다. 평균 0, 표준편차 1"""
    f = np.fft.rfft2(R.standard_normal((h, w)))
    y = np.fft.fftfreq(h)[:, None] * h / ay; x = np.fft.rfftfreq(w)[None] * w / ax
    r = np.hypot(x, y); m = np.where((r >= lo) & (r <= hi), 1 / np.maximum(r, 1) ** slope, 0)
    n = np.fft.irfft2(f * m, (h, w)); return (n - n.mean()) / (n.std() + 1e-9)


def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def spots(n, count, r0, r1, soft=.5):
    """둥근 점. 이어지게 그린다"""
    a = np.zeros((n, n), np.float32)
    for _ in range(count):
        x, y = R.uniform(0, n, 2); r = R.uniform(r0, r1); k = int(r + 2)
        ix = np.arange(int(x) - k, int(x) + k + 1); iy = np.arange(int(y) - k, int(y) + k + 1)
        d = np.hypot(ix[None] - x, iy[:, None] - y); v = np.clip((r - d) / (r * soft + .5), 0, 1)
        s = np.ix_(iy % n, ix % n); a[s] = np.maximum(a[s], v)
    return a


def lines(h, w, count, length, wid, ang, jit, blur=0.0):
    """긁힌 선. 이어지게 아홉 번 옮겨 그린다"""
    im = Image.new("L", (w, h)); d = ImageDraw.Draw(im)
    for _ in range(count):
        x, y = R.uniform(0, w), R.uniform(0, h); t = np.radians(ang + R.normal(0, jit)); L = length * R.uniform(.3, 1.4); c = int(R.uniform(70, 255)); b = R.normal(0, .12)
        p = [(x + np.cos(t + b * s) * L * s, y + np.sin(t + b * s) * L * s) for s in np.linspace(0, 1, 7)]
        for ox in (-w, 0, w):
            for oy in (-h, 0, h): d.line([(a + ox, b_ + oy) for a, b_ in p], fill=c, width=int(max(1, round(wid * R.uniform(.6, 1.6)))))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(im, np.float32) / 255


def pack(h, alb, glo, k):
    """높이 h를 기울기로. k는 기울기 세기"""
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
    f = lambda v: np.clip(v * 255 + .5, 0, 255).astype(np.uint8)
    alb = alb - alb.mean(); glo = glo - glo.mean()                      # 평균을 0으로: 전체 밝기는 달라지지 않는다
    return np.dstack([f(.5 + gx * .5), f(.5 + gy * .5), f(.5 + alb * .5), f(.5 + glo * .5)])


def detail():
    n = 512; L = []
    # 0 칠한 면: 롤러 자국과 옅은 손때
    peel = fb(n, n, 30, 110, .4); L.append(pack(peel, .035 * fb(n, n, 2, 12, 1.2) + .012 * peel, .16 * fb(n, n, 2, 20, 1), .10))
    # 1 금속: 가로 결, 손자국
    br = fb(n, n, 3, 250, .25, ax=.02, ay=1); sc = lines(n, n, 26, 90, 1, 8, 50)
    L.append(pack(br + sc * 1.5, .06 * br + .16 * sc, .15 * br - .30 * np.clip(fb(n, n, 2, 14, 1.2), 0, 2) + .3 * sc, .085))
    # 2 콘크리트: 기포, 구름 무늬
    po = spots(n, 420, .8, 4.2); cl = fb(n, n, 2, 60, 1.1); g = fb(n, n, 60, 250, .3)
    L.append(pack(-po * 3 + .35 * g + .5 * cl, .075 * cl + .035 * g - .20 * po, -.2 * po + .1 * cl, .13))
    # 3 돌: 알갱이
    a = fb(n, n, 40, 200, .3); b = fb(n, n, 14, 90, .5); sp = smooth(1.1, 1.9, a) - smooth(1.0, 1.8, b)
    L.append(pack(.5 * a, .055 * a + .10 * sp + .03 * fb(n, n, 2, 8, 1), .16 * fb(n, n, 2, 24, .9) + .12 * sp, .035))
    # 4 유약 타일: 아주 완만한 물결
    wv = fb(n, n, 3, 14, 1.0); L.append(pack(wv * 6, .02 * fb(n, n, 2, 10, 1) - .10 * spots(n, 30, .8, 1.8), .12 * fb(n, n, 2, 24, .8), .045))
    # 5 아스팔트: 자갈
    ag = spots(n, 5200, 2.0, 5.5, .8); lt = spots(n, 420, 1.5, 4.5, .4); g = fb(n, n, 30, 200, .5)
    L.append(pack(ag * 2.4 + .4 * g, .13 * (ag - .45) + .22 * lt + .05 * fb(n, n, 2, 10, 1), .3 * (ag - .45), .20))
    # 6 천장판: 벌레 먹은 듯한 잔구멍
    w = fb(n, n, 34, 90, .4); ho = smooth(1.45, 2.0, w) + .8 * spots(n, 900, .7, 1.7); L.append(pack(-ho * 1.6, -.13 * ho + .02 * fb(n, n, 2, 8, 1), -.2 * ho, .12))
    # 7 나무와 수지: 가는 세로 결
    gr = fb(n, n, 6, 250, .5, ax=1, ay=.03); L.append(pack(gr, .06 * gr + .03 * fb(n, n, 2, 8, 1), .14 * gr, .07))
    for nm, a in zip(("paint", "metal", "concrete", "stone", "glaze", "asphalt", "board", "grain"), L): Image.fromarray(a).save(f"{OUT}/surf_{nm}.png")


def macro():
    n = 1024
    cl = fb(n, n, 2, 90, 1.25); R_ = smooth(.1, 2.4, cl + .35 * fb(n, n, 12, 160, .8))
    st = fb(n, n, 10, 220, .55, ax=1, ay=.028); st2 = fb(n, n, 3, 14, .8, ax=1, ay=.4); G = smooth(.7, 2.6, st + .7 * st2) * (.6 + .4 * smooth(-1, 1, fb(n, n, 2, 9, .8)))
    B = np.clip(lines(n, n, 90, 120, 1.2, 6, 26, .7) * .9 + lines(n, n, 26, 60, 5, 10, 30, 1.8) * .8 + lines(n, n, 140, 40, 1, 60, 80, .6) * .5, 0, 1)
    A = smooth(-1.6, 1.9, fb(n, n, 2, 24, 1.1))
    Image.fromarray(np.dstack([np.clip(c * 255, 0, 255).astype(np.uint8) for c in (R_, G, B, A)])).save(f"{OUT}/surf_macro.png")


# ---------------------------------------------------------------- 데칼
C = 256
YY, XX = np.mgrid[0:C, 0:C].astype(np.float32); U = (XX + .5) / C * 2 - 1; V_ = (YY + .5) / C * 2 - 1; RR = np.hypot(U, V_)
FADE = (1 - smooth(.72, .97, np.abs(U))) * (1 - smooth(.72, .97, np.abs(V_)))
CELLS = []          # (이름, 쓰는 곳, 가로 m, 세로 m)


def cell(rgb, a): return np.dstack([np.broadcast_to(np.asarray(rgb, np.float32), (C, C, 3)) if np.ndim(rgb) == 1 else rgb, np.clip(a, 0, 1)])


def decals():
    cs = []
    def add(name, where, w, h, rgb, a): CELLS.append(dict(name=name, on=where, w=w, h=h)); cs.append(cell(rgb, a))
    N = lambda lo, hi, s=1., ax=1., ay=1.: fb(C, C, lo, hi, s, ax, ay)
    for i in range(4):                                          # 바닥에 눌어붙은 껌. 한 칸에 몇 개
        a = np.zeros((C, C), np.float32)
        for _ in range(R.integers(1, 7)):
            x, y = R.uniform(-.65, .65, 2); r = R.uniform(.05, .12); e = R.uniform(.7, 1.3); a = np.maximum(a, (1 - smooth(r * .7, r * 1.15, np.hypot((U - x) * e, V_ - y) + .012 * N(5, 20, .5))) * R.uniform(.55, .95))
        add(f"gum{i}", "floor", .45, .45, (.07, .065, .06), a)
    for i in range(6):                                          # 물이나 음료를 흘린 자국: 가장자리가 짙다
        d = RR + .16 * N(2, 9, 1.2); e = R.uniform(.45, .68); a = (1 - smooth(e - .05, e, d)) * (.22 + .5 * smooth(e - .16, e - .03, d)) + .0
        if i > 2:
            for _ in range(5): x, y = R.uniform(-.75, .75, 2); r = R.uniform(.03, .08); a = np.maximum(a, .4 * (1 - smooth(r * .7, r, np.hypot(U - x, V_ - y))))
        add(f"spill{i}", "floor", .8, .8, (.13, .105, .08) if i % 2 else (.10, .10, .10), a * FADE)
    for i in range(6):                                          # 신발과 바퀴가 끈 자국
        a = np.zeros((C, C), np.float32)
        for _ in range(R.integers(2, 6)):
            o = R.uniform(-.6, .6); k = R.normal(0, .5); w = R.uniform(.012, .05); c = R.uniform(-.4, .4); l = R.uniform(.15, .45)
            a = np.maximum(a, np.exp(-((V_ - o - k * U - .15 * U * U) / w) ** 2) * (1 - smooth(l * .5, l, np.abs(U - c))) * smooth(-1.0, .8, N(6, 80, .5, .15, 1)) * R.uniform(.4, .9))
        add(f"scuff{i}", "floor wall_low", .7, .7, (.05, .05, .05), a * FADE)
    for i in range(4):                                          # 넓은 때
        a = smooth(-.5, 2.8, .8 * N(2, 30, 1.3) + 1.6 * (1 - RR * 1.25)) * .6; add(f"dirt{i}", "floor ceil", 2.2, 2.2, (.12, .105, .09), a * FADE * (1 - smooth(.6, .98, RR)))
    for i in range(8):                                          # 벽을 타고 내린 물자국. 위(V=-1)에서 아래로 옅어진다
        st = smooth(.2, 2.0, N(5, 60, .5, 1, .03) + .5 * N(2, 6, .6, 1, .3)); ln = .55 + .35 * N(2, 10, .8, 1, .05)
        a = st * (1 - smooth(-.6, np.clip(ln, -.2, .95), V_)) * smooth(-1, -.93, V_); rust = i >= 5
        add(f"{'rust' if rust else 'drip'}{i}", "wall_top", 1.1 if not rust else .5, 1.5 if not rust else 1.0, (.30, .15, .06) if rust else (.14, .125, .10), a * (1 - smooth(.7, .98, np.abs(U))) * (.8 if rust else .6))
    for i in range(4):                                          # 새는 천장의 누런 고리
        d = RR + .13 * N(2, 10, 1.2); a = 0
        for e in sorted(R.uniform(.3, .72, 3)): a = np.maximum(a, (1 - smooth(e - .02, e, d)) * (.12 + .5 * smooth(e - .10, e - .015, d)))
        add(f"leak{i}", "ceil", .9, .9, (.42, .28, .12), a * FADE)
    for i in range(4):                                          # 금
        a = np.zeros((C, C), np.float32); im = Image.new("L", (C * 2, C * 2)); dr = ImageDraw.Draw(im)
        def walk(x, y, t, L, w):
            while L > 0:
                s = R.uniform(8, 22); t2 = t + R.normal(0, .45); nx, ny = x + np.cos(t2) * s, y + np.sin(t2) * s; dr.line([x, y, nx, ny], fill=int(150 + 100 * R.random()), width=max(1, int(w)))
                if R.random() < .10 and w > 1.4: walk(nx, ny, t2 + R.choice([-1, 1]) * R.uniform(.5, 1.1), L * .4, w * .6)
                x, y, L = nx, ny, L - s; w = max(1, w * .985)
        walk(30, C * R.uniform(.6, 1.4), R.normal(0, .3), C * 1.75, 3.2)
        a = np.asarray(im.resize((C, C), Image.BOX), np.float32) / 255; add(f"crack{i}", "floor wall concrete", 1.3, 1.3, (.05, .045, .04), a * FADE * .9)
    for i in range(4):                                          # 손이 닿는 높이의 손때
        a = smooth(-.6, 2.6, .55 * N(3, 30, 1.2) + 1.7 * (1 - RR * 1.25)) * .34; add(f"hand{i}", "wall_hand", .8, .6, (.16, .13, .10), a * FADE)
    for i in range(4):                                          # 떼어 낸 종이의 접착제 자국과 색 바랜 네모
        w, h = R.uniform(.5, .8), R.uniform(.55, .8); m = (np.abs(U) < w) & (np.abs(V_) < h); ed = np.zeros((C, C), np.float32)
        for sx in (-1, 1):
            for sy in (-1, 1): ed = np.maximum(ed, ((np.abs(U - sx * (w - .12)) < .11) & (np.abs(V_ - sy * (h - .05)) < .05)) * smooth(-.6, .8, N(8, 90, .5)))
        a = m * .10 + ed * .5; add(f"tape{i}", "wall", .35, .45, (.80, .77, .68), a)
    for i in range(4):                                          # 칠이 벗겨진 곳
        n = N(3, 60, .9) + 1.0 * (1 - RR * 1.6); a = smooth(.95, 1.02, n) ; rim = smooth(.80, .95, n) * (1 - a); col = np.dstack([.36 * a + .1 * rim + .0] * 3) / np.maximum(a + rim, 1e-3)[..., None]
        add(f"chip{i}", "wall_edge", .30, .30, col.astype(np.float32), (a + rim * .5) * .85 * FADE)
    for i in range(4):                                          # 바닥을 메운 자리(다른 색 땜질)
        w, h = R.uniform(.55, .85), R.uniform(.5, .85); d = np.maximum(np.abs(U) - w, np.abs(V_) - h) + .012 * N(3, 30, .8); a = 1 - smooth(-.01, .005, d); e = np.exp(-(d / .018) ** 2)
        c = (.20 + .02 * N(20, 120, .3) + .012 * N(2, 9, 1))[..., None] * np.array([1, .98, .95]) * (1 - .55 * e[..., None]); add(f"patch{i}", "asphalt", 1.4, 1.1, c.astype(np.float32), np.maximum(a * .82, e * .7))
    for i in range(4):                                          # 기름 얼룩
        a = 0
        for _ in range(9): x, y = R.normal(0, .3, 2); r = R.uniform(.06, .28); a = np.maximum(a, (1 - smooth(r * .4, r, np.hypot(U - x, V_ - y) + .03 * N(4, 20, .8))) * R.uniform(.35, .8))
        add(f"oil{i}", "asphalt track", .9, .9, (.03, .028, .026), a * FADE)
    while len(cs) < 64: cs.append(np.zeros((C, C, 4), np.float32))
    A = np.vstack([np.hstack(cs[r * 8:r * 8 + 8]) for r in range(8)]); assert len(cs) == 64, len(cs)
    Image.fromarray(np.clip(A * 255 + .5, 0, 255).astype(np.uint8)).save(f"{OUT}/surf_decal.png")


# ---------------------------------------------------------------- 트림 시트
W = H = 2048; PX = 1024          # 1m에 1024칸: 그림 한 장이 가로 2m
TRIMS = {}


def trim():
    alb = np.zeros((H, W, 3), np.float32); glo = np.full((H, W), .4, np.float32); hei = np.zeros((H, W), np.float32); y = 0
    def band(name, mm, col, gloss, prof, wear=.05, stretch=.02, note=""):
        """prof: 높이 단면(위 0 -> 아래 1), 단위 mm"""
        nonlocal y
        h = int(round(mm / 1000 * PX)); s = slice(y, y + h); t = (np.arange(h) + .5) / h
        z = np.interp(t, *zip(*prof)) * PX / 1000; hei[s] = z[:, None] + .10 * fb(h, W, 4, 400, .4, stretch, 1)
        c = np.broadcast_to(np.array(col, np.float32), (h, W, 3)).copy(); n = fb(h, W, 2, 60, 1.0, .5, 1); f = fb(h, W, 20, 900, .2, stretch, 1)
        c *= (1 + wear * .6 * n + wear * .5 * f)[..., None]
        slope = np.abs(np.gradient(z)); edge = np.convolve((slope > .5).astype(float), np.ones(5) / 5, "same"); c *= (1 - .25 * edge[:, None, None])
        alb[s] = c; glo[s] = np.clip(gloss + .10 * n + .05 * f, 0, 1); TRIMS[name] = dict(v0=y / H, v1=(y + h) / H, mm=mm, note=note); y += h + 8
    flat = lambda d: [(0, 0), (.03, d), (.97, d), (1, 0)]
    band("base_rubber", 100, (.055, .055, .058), .45, [(0, 0), (.04, 4), (.72, 4), (.92, 9), (1, 12)], .10, note="검은 고무 걸레받이, 아래가 둥글게 나옴")
    band("base_steel", 120, (.62, .63, .64), .85, flat(3), .08, .006, note="스테인리스 걸레받이")
    band("base_stone", 100, (.20, .19, .185), .7, flat(10), .22, .6, note="짙은 화강암 걸레받이")
    band("base_paint", 100, (.33, .34, .35), .35, flat(5), .08, note="회색 칠 걸레받이")
    band("base_tile", 100, (.50, .48, .45), .7, flat(6), .10, .5, note="타일 걸레받이, 300mm마다 줄눈")
    s = slice(int(TRIMS["base_tile"]["v0"] * H), int(TRIMS["base_tile"]["v1"] * H))
    for k in range(0, W, W // 7): hei[s, k:k + 5] = 0; alb[s, k:k + 5] *= .45
    band("corner_steel", 60, (.60, .61, .62), .85, [(0, 0), (.04, 2), (.48, 2), (.5, 3), (.52, 2), (.96, 2), (1, 0)], .10, .006, note="모서리 보호대. 가운데가 꺾이는 선")
    band("corner_rubber", 90, (.07, .07, .072), .4, [(0, 0), (.06, 6), (.94, 6), (1, 0)], .10, note="고무 모서리 보호대")
    band("corner_hazard", 100, (.62, .47, .05), .4, [(0, 0), (.05, 6), (.95, 6), (1, 0)], .10, .5, note="노랑과 검정 빗금 보호대")
    s = slice(int(TRIMS["corner_hazard"]["v0"] * H), int(TRIMS["corner_hazard"]["v1"] * H)); hh = s.stop - s.start
    st = ((np.arange(W)[None] + np.arange(hh)[:, None]) % 128) < 64; alb[s] = np.where(st[..., None], alb[s], alb[s] * np.array([.08, .10, .9]))
    band("joint_dark", 20, (.05, .05, .05), .2, [(0, 0), (.2, -6), (.8, -6), (1, 0)], .1, note="벽판 사이의 어두운 홈")
    band("joint_seal", 16, (.36, .36, .35), .3, [(0, 0), (.3, -1.5), (.7, -1.5), (1, 0)], .12, note="줄눈 실란트")
    band("expansion", 120, (.55, .56, .57), .8, [(0, 0), (.02, 3), (.30, 3), (.32, -4), (.68, -4), (.70, 3), (.98, 3), (1, 0)], .10, .006, note="바닥 신축 이음쇠")
    band("crown_alum", 40, (.68, .69, .70), .7, [(0, 0), (.1, 6), (.5, 6), (.55, 2), (.95, 2), (1, 0)], .05, .006, note="천장과 벽이 만나는 알루미늄 몰딩")
    band("conduit", 32, (.60, .60, .585), .5, [(0, 0), (.15, 9), (.3, 14), (.5, 16), (.7, 14), (.85, 9), (1, 0)], .06, note="전선관")
    band("conduit3", 120, (.60, .60, .585), .5, sum([[(k / 3 + .01, 0), (k / 3 + .07, 9), (k / 3 + .167, 15), (k / 3 + .26, 9), (k / 3 + .325, 0)] for k in range(3)], []), .06, note="나란한 전선관 세 줄")
    band("cable_tray", 160, (.52, .53, .54), .7, [(0, 0), (.02, 12), (.10, 12), (.12, 3), (.88, 3), (.90, 12), (.98, 12), (1, 0)], .08, .01, note="케이블 트레이 옆면, 긴 구멍")
    s = slice(int(TRIMS["cable_tray"]["v0"] * H), int(TRIMS["cable_tray"]["v1"] * H)); hh = s.stop - s.start
    for k in range(0, W, 64): r = slice(s.start + int(hh * .42), s.start + int(hh * .58)); hei[r, k + 8:k + 48] = -6; alb[r, k + 8:k + 48] = .03; glo[r, k + 8:k + 48] = 0
    band("handrail", 40, (.64, .65, .66), .95, [(0, 0), (.15, 12), (.5, 20), (.85, 12), (1, 0)], .05, .006, note="둥근 손잡이")
    band("kick", 200, (.58, .59, .60), .75, flat(2), .16, .03, note="문 아래 발판. 긁힘이 많음")
    s = slice(int(TRIMS["kick"]["v0"] * H), int(TRIMS["kick"]["v1"] * H)); sc = lines(s.stop - s.start, W, 160, 90, 1, 5, 30, .5); alb[s] *= (1 - .35 * sc[..., None]); glo[s] -= .3 * sc
    band("wall_guard", 150, (.44, .40, .34), .5, [(0, 0), (.06, 14), (.2, 20), (.8, 20), (.94, 14), (1, 0)], .10, .1, note="벽 충돌 보호대")
    band("nosing", 50, (.10, .10, .10), .3, sum([[(k / 6 + .01, 0), (k / 6 + .04, 2), (k / 6 + .12, 2), (k / 6 + .155, 0)] for k in range(6)], []), .08, note="계단코 미끄럼막이")
    assert y <= H, y
    gx = (np.roll(hei, -1, 1) - np.roll(hei, 1, 1)) * .5; gy = np.gradient(hei, axis=0); k = 1 / np.sqrt(1 + gx * gx + gy * gy)
    f = lambda v: np.clip(v * 255 + .5, 0, 255).astype(np.uint8)
    Image.fromarray(np.dstack([f(alb), f(glo)])).save(f"{OUT}/surf_trim.png"); Image.fromarray(np.dstack([f(.5 + gx * k * .5), f(.5 + gy * k * .5), f(k)])).save(f"{OUT}/surf_trim_n.png")
    print("trim", y, "/", H)


os.makedirs(OUT, exist_ok=True)
detail(); macro(); decals(); trim()
json.dump(dict(decals=CELLS, trims=TRIMS, trim_m=W / PX), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "atlas.json"), "w"), ensure_ascii=False, indent=1)
