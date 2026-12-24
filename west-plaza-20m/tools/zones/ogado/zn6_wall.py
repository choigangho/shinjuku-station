"""철길 밑 큰 굴다리의 콘크리트 벽 다섯 줄(zn6_wal.png). 되풀이 없이 벽 하나가 그림 한 줄(44.5m x 4.25m, 138px/m).
벽의 구성(거푸집 볼트 구멍, 이음매, 덧칠한 자리, 아래의 초록 띠, 낙서가 많은 것)은 거리 사진을 보고 알았고, 그림과 낙서는 모두 새로 지어 그림(추정). 실제 낙서를 베끼지 않음.
사용: FONTS=글꼴폴더 python3 zn6_wall.py"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
import zoy_surf as Z
from zoy_surf import start, field, step, drips, cracks, mould
W, H, S, NS = 6144, 3072, 600, 5; PX = 138.; FD = os.environ.get("FONTS", "/tmp/w/fonts") + "/"; OUT = Z.OUT
rng = np.random.default_rng(6006)
start("n6wall", 2048); T = dict(big=field(1, 8, 1.5), mid=field(4, 60, 1.1), fin=field(150, 900, .1), drp=drips(1.4, .52), dr2=drips(.8, .60), crk=cracks(3, 14, .012, .4), mld=mould(.0022, 1.3), sp=field(30, 260, .8), chp=field(20, 200, .7))


def tl(k, h=S, w=W):
    """2048 그림을 아무 자리에서나 잘라 h x w로"""
    a = T[k]; a = np.roll(a, (int(rng.integers(2048)), int(rng.integers(2048))), (0, 1)); return np.tile(a, (1, w // 2048 + 1))[:h, :w]


def mix(a, b, t): return a + (np.asarray(b, "f4") - a) * t[..., None]


def warp(im, amp, per, seed):
    """그림을 물결처럼 휘게"""
    a = np.asarray(im).astype("f4"); h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype("f4"); g = np.random.default_rng(seed); p = g.uniform(0, 6.28, 4)
    y2 = y + amp * np.sin(x / per * 6.28 + p[0]) + amp * .4 * np.sin(x / per * 15 + p[1]); x2 = x + amp * .6 * np.sin(y / per * 7 + p[2]); return Image.fromarray(np.stack([nd.map_coordinates(a[..., c], [y2, x2], order=1) for c in range(4)], -1).clip(0, 255).astype("u1"))


def piece(txt, font, h, fill, line, shade, seed, tilt=.0):
    """부풀린 글자 낙서: 글자마다 크기와 기울기가 다르고 서로 겹치며, 두꺼운 테두리와 그림자, 안쪽의 결과 반짝임"""
    g = np.random.default_rng(seed); K = 2; hh = h * K; f = ImageFont.truetype(FD + font, int(hh * .78)); L = Image.new("RGBA", (int(hh * (len(txt) * .82 + 1.2)), int(hh * 1.7)), (0, 0, 0, 0)); x = hh * .4; lay = []
    for i, c in enumerate(txt):
        s = g.uniform(.86, 1.18); t = Image.new("L", (int(hh * 1.5),) * 2, 0); ImageDraw.Draw(t).text((t.width / 2, t.height / 2), c, font=ImageFont.truetype(FD + font, int(hh * .78 * s)), fill=255, anchor="mm", stroke_width=int(hh * .035)); t = t.rotate(g.uniform(-14, 14), resample=2).filter(ImageFilter.GaussianBlur(hh * .018)); w = t.getbbox(); w = (w[2] - w[0]) if w else hh * .5
        lay.append((t, int(x + w * .5 - t.width / 2), int(L.height / 2 - t.height / 2 + g.uniform(-.09, .09) * hh))); x += w * .80
    def put(M, col, dx=0, dy=0, grow=0):
        for t, a, b in lay: yield (t, a + dx, b + dy)
    for k, (t, a, b) in enumerate(lay):                                                                          # 그림자
        m = t.point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.MaxFilter(2 * int(hh * .030) + 1))
        for q in range(int(hh * .10)): L.paste(Image.new("RGBA", t.size, (*shade, 255)), (a + q, b + q), m) if q % 3 == 0 else None
    for t, a, b in lay:
        o = t.point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.MaxFilter(2 * int(hh * .024) + 1)); L.paste(Image.new("RGBA", t.size, (*line, 255)), (a, b), o)
        i = t.point(lambda v: 255 if v > 110 else 0); n = t.width; yy = np.linspace(0, 1, n)[:, None]; c0, c1 = np.array(fill[0], "f4"), np.array(fill[1], "f4"); col = c0 + (c1 - c0) * np.clip((yy - .25) * 2, 0, 1)[..., None]; col = np.broadcast_to(col, (n, n, 3)).copy(); col += 16 * np.sin(np.arange(n) / hh * 40)[None, :, None]
        F = Image.fromarray(np.dstack([col.clip(0, 255), np.full((n, n), 255)]).astype("u1")); L.paste(F, (a, b), i); d = ImageDraw.Draw(L)
        e = Image.fromarray(np.asarray(i)); hl = Image.new("L", e.size, 0); q = np.asarray(e).astype("f4"); hi = (q > 128) & ~(nd.shift(q, (hh * .055, hh * .045), order=0) > 128) & (nd.gaussian_filter(np.random.default_rng(seed + a).standard_normal(q.shape), hh * .03) > .0); L.paste(Image.new("RGBA", t.size, (245, 243, 236, 235)), (a, b), Image.fromarray((nd.binary_erosion(nd.binary_dilation(hi, iterations=1), iterations=2) * 230).astype("u1")))
    L = warp(L.resize((L.width // K, L.height // K), 1), h * .05, h * 3., seed); return L.rotate(tilt, resample=2, expand=True)


def tag(h, col, seed, w=2.6, thick=.045, loops=5):
    """한 번에 휘갈긴 글씨: 되풀이하는 획 + 빠른 밑줄 + 흘러내린 물감"""
    g = np.random.default_rng(seed); K = 3; L = Image.new("RGBA", (int(h * w * K), int(h * 1.8 * K)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); H_ = h * K; x = H_ * .25; P = []
    for i in range(loops):
        r = g.uniform(.20, .36) * H_; kind = g.integers(5); a = np.linspace(0, 1, 40); cx = x + r; cy = H_ * .85
        if kind == 0: q = np.c_[cx + r * .9 * np.cos(a * 6.6 + 1), cy + r * 1.2 * np.sin(a * 6.6 + 1)]
        elif kind == 1: q = np.c_[cx - r * .5 + r * a * 1.2, cy - r * 1.4 * np.abs(np.sin(a * 6.28 * 1.)) + r * .8]
        elif kind == 2: q = np.c_[cx + r * .7 * np.sin(a * 9), cy - r * 1.3 + 2.4 * r * a]
        elif kind == 3: q = np.c_[cx - r * .6 + r * 1.2 * np.abs((a * 3) % 2 - 1), cy + r * 1.2 - 2.2 * r * a]
        else: q = np.c_[cx + r * (.2 + a) * np.cos(a * 9), cy + r * (.2 + a) * np.sin(a * 9)]
        P.append(q); x += r * g.uniform(1.0, 1.5)
    q = np.concatenate(P); q = np.c_[nd.gaussian_filter1d(q[:, 0], 2.2), nd.gaussian_filter1d(q[:, 1], 2.2)]; q[:, 1] -= (q[:, 0] - q[0, 0]) * g.uniform(.02, .14); e = q[-1]; u = np.linspace(0, 1, 30); tail = np.c_[e[0] + (q[0, 0] - e[0]) * u * g.uniform(.6, 1.05), e[1] + H_ * (.35 * np.sin(u * 3.0) + .08)]; q = np.r_[q, tail]
    t = thick * H_ * (.75 + .35 * np.sin(np.arange(len(q)) * .33 + seed)); A = np.array(q)
    for a, b, k in zip(A, A[1:], t): d.line([tuple(a), tuple(b)], fill=(*col, 245), width=max(2, int(k))); d.ellipse([b[0] - k / 2, b[1] - k / 2, b[0] + k / 2, b[1] + k / 2], fill=(*col, 245))
    for i in g.integers(0, len(A), 7): x, y = A[i]; l = g.uniform(.1, .5) * H_; d.line([(x, y), (x, y + l)], fill=(*col, 215), width=max(2, int(thick * H_ * .28)))
    return L.resize((L.width // K, L.height // K), 1)


WORDS = ["NOKO7", "RUSK", "ZEMI", "KAZ3", "MOLT", "HOKU", "BRIM", "TOMO", "GIRO", "SUZU", "OBAK", "PIKO", "VELT", "YORU", "KAMO", "NIJI"]
FT = ["RampartOne-Regular.ttf", "DelaGothicOne-Regular.ttf", "PottaOne-Regular.ttf", "ReggaeOne-Regular.ttf", "MPLUSRounded1c-Black.ttf"][1:]
CO = [(((236, 200, 60), (216, 160, 40)), (92, 60, 96), (60, 44, 60)), (((206, 210, 212), (150, 156, 162)), (26, 26, 30), (60, 62, 66)), (((150, 196, 190), (84, 150, 150)), (24, 44, 52), (30, 60, 66)), (((232, 232, 226), (196, 198, 196)), (150, 34, 42), (90, 24, 30)), (((120, 170, 90), (70, 130, 70)), (28, 34, 28), (40, 60, 40)), (((226, 130, 140), (196, 84, 104)), (60, 26, 40), (70, 34, 48)), (((190, 190, 188), (190, 190, 188)), (20, 20, 22), (190, 190, 188)), (((40, 42, 46), (30, 30, 34)), (206, 208, 208), (110, 112, 114))]


def strip(i):
    """벽 한 줄: (색, 높이mm, 광택)"""
    x = np.arange(W) / PX; y = (np.arange(S) / PX)[:, None]; z = 4.25 - y; big, mid, fin = tl("big"), tl("mid"), tl("fin"); col = np.ones((S, W, 3), "f4") * np.array((.62, .595, .54), "f4"); col *= (.84 + .22 * mid + .10 * fin + .10 * big)[..., None]; h = .5 * fin + 3 * big + 1.2 * mid
    top = step(z + .10 * (mid - .5), 2.62, 2.70); col = mix(col, np.array((.44, .43, .41)) * (.8 + .4 * mid)[..., None], top * .72)                      # 위쪽은 칠하지 않은 시멘트
    for k in range(16):                                                                                        # 낙서를 지우려고 덧칠한 네모
        a = rng.uniform(0, 42); w = rng.uniform(1.2, 4.6); b0, b1 = rng.uniform(.75, 1.2), rng.uniform(1.7, 2.7); m = step(np.minimum(np.minimum(x - a, a + w - x)[None], np.minimum(z - b0, b1 - z)) + .05 * (tl("chp") - .5), 0, .02); c = [(.68, .655, .60), (.58, .565, .53), (.72, .69, .63), (.63, .61, .55)][k % 4]; col = mix(col, np.array(c) * (.93 + .10 * mid)[..., None], m * .8); h += .25 * m
    px = 1.82; e = np.abs((x / px + .5) % 1 - .5) * px; j = np.exp(-(e / .006) ** 2)[None] * .55; hz = np.exp(-((z - 2.66) / .007) ** 2); col = mix(col, (.20, .195, .18), np.clip(j + hz * .7, 0, 1) * np.ones((S, W))); h -= 3 * (j + hz)
    xj = 7.3; e = np.abs((x / xj + .37) % 1 - .5) * xj; j = np.exp(-(e / .016) ** 4)[None] * np.ones((S, 1)); col = mix(col, (.05, .05, .05), j * .92); h -= 14 * j
    gx, gz = .61, .60; hx, hz_ = np.floor(x / gx).astype(int), np.floor(z / gz).astype(int); r = np.hypot((x / gx % 1 - .5) * gx, (z / gz % 1 - .5) * gz); q = rng.random((8, 80))[hz_ % 8, hx % 80]; k = step(.021 - r, 0, .006) * (q > .06); col = mix(col, np.array((.13, .10, .08)), k * .9); h -= 9 * k; halo = step(.085 - r + .05 * (tl("chp") - .5), 0, .05) * q; col = mix(col, (.40, .30, .20), halo * .26 * (field_(9) > .45))
    seed = np.where(k > .5, q, 0).astype("f4") * (rng.random((S, W)) < .5); acc = np.zeros(W, "f4"); run = np.zeros((S, W), "f4"); d = np.exp(-1 / np.interp(np.arange(W), np.linspace(0, W, 900), rng.uniform(16, 130, 900)))
    for n in range(S): acc = np.maximum(acc * d, seed[n]); run[n] = acc
    col = mix(col, (.34, .22, .13), nd.gaussian_filter(run, .9) * .34); dr = tl("drp"); col = mix(col, (.17, .155, .135), dr * step(z, .8, 4.2) * .60); wh = tl("dr2") * step(field_(3), .62, .85); col = mix(col, (.80, .79, .75), wh * .5); lk = step(field_(5), .80, .96) * dr; col = mix(col, (.42, .23, .11), lk * .75)
    c = tl("crk"); col = mix(col, (.12, .11, .10), c * .32 * field_(7)); h -= 1.2 * c
    gz_ = .84 + .012 * np.sin(x * 3.1) + .02 * (field_(14) - .5); g = step(gz_ - z, -.004, .008); gc = np.array((.045, .30, .165)) * (.82 + .26 * mid + .10 * fin)[..., None]; dp = step(field_(40) - (gz_ - z) * 0 - .30 * (z - gz_) / .3, .86, .92) * (z > gz_) * (z < gz_ + .22); g = np.clip(g * (1 - step(tl("chp") + .25 * step(.35 - z, 0, .3), 1.02, 1.08)), 0, 1); col = mix(col, 0 * col + gc, np.clip(g, 0, 1) * .96); h += .3 * g                 # 아래의 초록 띠와 벗겨진 자리
    P = Image.fromarray((np.clip(col, 0, 1) * 255).astype("u1")).convert("RGBA"); G = Image.new("RGBA", P.size, (0, 0, 0, 0)); rr = np.random.default_rng(100 + i * 7); u = rr.uniform(.5, 2.); n = i * 5
    while u < 42.5:                                                                                            # 낙서: 큰 글자와 휘갈긴 글씨를 번갈아, 사이는 비움
        kind = rr.random(); ph = lambda v, zc, im: (int(v * PX), int((4.25 - zc) * PX - im.height / 2))
        if kind < .36:
            c = CO[(n * 3 + i) % len(CO)]; im = piece(WORDS[(n * 7 + i * 3) % 16], FT[n % 4], int(rr.uniform(1.0, 1.75) * PX), *c, seed=n * 13 + i, tilt=rr.uniform(-3, 4)); G.alpha_composite(im, (min(ph(u, 1.35, im)[0], W - im.width - 2), max(0, min(ph(u, rr.uniform(1.15, 1.5), im)[1], S - im.height)))) if im.width < W and im.height < S else None; u += im.width / PX * rr.uniform(.8, 1.0)
        elif kind < .86:
            c = [(22, 22, 26), (26, 26, 30), (186, 188, 190), (120, 24, 30), (24, 60, 110), (28, 30, 32)][rr.integers(6)]; im = tag(int(rr.uniform(.5, 1.15) * PX), c, n * 31 + i, rr.uniform(1.8, 3.0), rr.uniform(.035, .075), int(rr.integers(4, 8))); G.alpha_composite(im, (max(0, min(ph(u, 1.5, im)[0], W - im.width)), max(0, min(ph(u, rr.uniform(1.1, 1.9), im)[1], S - im.height)))); u += im.width / PX * rr.uniform(.3, .8)
        else: u += rr.uniform(.8, 1.8)
        n += 1
    for _ in range(26):
        im = tag(int(rr.uniform(.14, .34) * PX), [(20, 20, 22), (150, 26, 30), (230, 230, 226), (24, 70, 130), (190, 190, 190)][rr.integers(5)], int(rr.integers(9999)), 2.4, .06, int(rr.integers(3, 6))); G.alpha_composite(im, (int(rr.uniform(0, W - im.width)), int(np.clip((4.25 - rr.uniform(.4, 2.1)) * PX, 0, S - im.height))))
    A = np.asarray(G).astype("f4") / 255; a = A[..., 3] * (.86 - .40 * step(tl("chp"), .66, .95)) * (1 - .45 * dr) * (.80 + .25 * mid); col = mix(col, (A[..., :3] * .78 + .05) * (.80 + .30 * mid + .10 * fin)[..., None], a); h += .15 * a
    over = step(field_(2), .72, .80) * step(z, .86, .9) * (1 - step(z, 2.2, 2.6)); col = mix(col, np.array((.60, .585, .54)) * (.92 + .12 * mid)[..., None], over * .55)
    low = np.exp(-z / .16); col = mix(col, (.27, .26, .24), np.clip(low * (.55 + .8 * tl("sp")), 0, 1) * .85); m = tl("mld"); col = mix(col, (.09, .085, .07), m * .5 * step(z, 2.2, 4.2)); soot = step(z, 3.3, 4.25); col = mix(col, (.13, .125, .115), soot * (.35 + .4 * tl("mid")))
    return np.clip(col, 0, 1), h, np.clip(.16 + .22 * a + .14 * g - .10 * low + .05 * mid, .03, .6)


def field_(n):
    """느린 얼룩: n은 44m 안의 굴곡 수"""
    a = nd.zoom(rng.random((max(2, n // 6 + 2), n + 3)), (S / max(2, n // 6 + 2), W / (n + 3)), order=2)[:S, :W]; a = np.pad(a, ((0, S - a.shape[0]), (0, W - a.shape[1])), "edge"); a = nd.zoom(a[::8, ::8], 8, order=1)[:S, :W]; lo, hi = np.quantile(a[::9, ::9], (.02, .98)); return np.clip((a - lo) / (hi - lo), 0, 1).astype("f4") * .8 + .2 * tl("mid")


if __name__ == "__main__":
    C = np.zeros((H, W, 3), "u1"); N_ = np.full((H // 2, W // 2, 3), 128, "u1"); N_[..., 2] = 30
    for i in range(NS):
        c, h, g = strip(i); C[i * S:(i + 1) * S] = (c * 255 + .5).astype("u1"); h = nd.zoom(nd.gaussian_filter(h, .7), .5, order=1); g = nd.zoom(g, .5, order=1); k = PX / 2 / 1000
        dx, dy = np.gradient(h, axis=1) * k, np.gradient(h, axis=0) * k; s = 1 / np.maximum(1, np.hypot(dx, dy) / .95); N_[i * S // 2:(i + 1) * S // 2] = (np.clip(np.dstack([dx * s * .5 + .5, dy * s * .5 + .5, g]), 0, 1) * 255 + .5).astype("u1"); print(i, c.mean((0, 1)).round(3), flush=True)
    C[NS * S:] = C[NS * S - 1]; Image.fromarray(C).save(OUT + "zn6_wal.png"); Image.fromarray(N_).save(OUT + "zn6_wal_n.png")
