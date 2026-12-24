"""구역의 .bin을 읽어 데칼, 벽 밑의 때 띠, 트림을 저절로 놓고 game/data/surf/<구역>.bin/.json을 쓴다.
사용: python3 tools/surf/place.py <data 폴더> <구역 ...|all> [-j 동시에 돌릴 수]
구역의 .bin은 읽기만 한다. 구역을 다시 구우면 다시 돌린다(한 구역 5~40초).
규칙은 아래 RATE와 tools/surf/override.json의 "zones": {"구역": {"wear": 낡은 정도, "seed": 난수, "rate": {"gum": 배율}, "trims": [...], "add": [...], "skip": [[x0,x1,y0,y1,z0,z1], ...]}}.
trims 한 줄: {"on": "base" 또는 "corner", "style": 트림 이름, "mats": 재질 정규식, "min": 벽의 최소 높이(m), "box": [지도 x0,x1,y0,y1,z0,z1](없으면 전체)}
            모서리는 "from", "to"로 바닥에서의 높이(기본 .1~1.4). 손으로 긋는 줄은 {"on": "line", "style": "conduit", "pts": [[x,y,z], ...], "n": [법선 x,y,z]}
add 한 줄(손으로 놓기): {"decal": "leak0", "at": [x,y,z], "n": [법선 x,y,z], "size": [가로,세로], "turn": 각도, "a": 짙기}. 좌표는 지도 좌표(북쪽 +y), 지은 높이.
놓은 자리는 모두 지어낸 것(추정)이다. 사진을 따라 놓지 않는다."""
import sys, os, json, re, zlib
import numpy as np
from embreex import rtcore_scene
from embreex.mesh_construction import TriangleMesh
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = 24.0; NEAR = 14.0
AT = json.load(open(f"{HERE}/atlas.json")); NAME = {d["name"]: i for i, d in enumerate(AT["decals"])}; KIND = {}
for i, d in enumerate(AT["decals"]): KIND.setdefault(re.sub(r"\d+$", "", d["name"]), []).append(i)
FLOORC = {"floor", "stone", "tile", "tactile", "concrete", "asphalt", "wood"}; WALLC = {"paint", "concrete", "tile", "stone", "metal", "ribbed", "wood", "facade"}; CEILC = {"ceil", "paint", "concrete", "ribbed"}
# 이름: [1m2마다의 수, 놓는 면, 재질 묶음, 바닥(벽이면 벽 밑)에서의 높이 범위, 짙기 범위, 크기 배율 범위]
RATE = {
 "gum":   [.060, "floor", {"floor", "stone", "asphalt", "tile", "concrete"}, None, (.35, .75), (.7, 1.2)],
 "spill": [.012, "floor", {"floor", "stone", "tile", "concrete", "asphalt"}, None, (.22, .55), (.5, 1.3)],
 "scuff": [.045, "floor", FLOORC, None, (.18, .5), (.7, 1.4)],
 "dirt":  [.016, "floor", FLOORC, None, (.15, .38), (.6, 1.3)],
 "scuffw":[.050, "wall", WALLC - {"facade", "ribbed"}, (.10, .55), (.2, .5), (.6, 1.1)],
 "hand":  [.022, "wall", WALLC - {"facade", "ribbed"}, (.9, 1.35), (.25, .55), (.7, 1.2)],
 "tape":  [.007, "wall", {"paint", "tile", "concrete"}, (1.35, 1.65), (.35, .8), (.7, 1.1)],
 "chip":  [.012, "wall", {"paint", "concrete"}, (.1, 1.2), (.35, .8), (.3, .9)],
 "drip":  [.035, "top", {"paint", "concrete", "tile", "stone"}, None, (.25, .6), (.6, 1.2)],
 "rust":  [.008, "top", {"concrete", "metal"}, None, (.3, .7), (.5, 1.1)],
 "crackf":[.012, "floor", {"concrete", "asphalt"}, None, (.4, .8), (.7, 1.5)],
 "crackw":[.012, "wall", {"concrete"}, (.8, 2.6), (.35, .7), (.7, 1.4)],
 "leak":  [.0025, "ceil", CEILC, None, (.3, .7), (.5, 1.3)],
 "dirtc": [.006, "ceil", CEILC, None, (.12, .3), (.4, .9)],
 "patch": [.010, "floor", {"asphalt"}, None, (.5, .9), (.8, 1.6)],
 "oil":   [.014, "floor", {"asphalt"}, None, (.25, .6), (.6, 1.2)],
}
INDOOR = {"gum": .22, "spill": .4, "scuff": .6, "dirt": .5, "drip": .6, "tape": .6, "hand": .7}      # 날마다 닦는 역 안은 적게(사진에서 바닥이 깨끗하게 비친다). 바깥은 그대로
ALIAS = {"scuffw": "scuff", "crackf": "crack", "crackw": "crack", "dirtc": "dirt"}


def conf(zones, name, inf):
    """구역의 설정. 나눈 구역에 제 것이 없으면 묶음의 것을 쓴다"""
    return zones.get(name) or zones.get(inf.get("group", ""), {})


class Zone:
    def __init__(s, D, name):
        s.inf = json.load(open(f"{D}/{name}.json")); b = np.memmap(f"{D}/{name}.bin", np.uint8, "r")
        cut = lambda a, t: np.frombuffer(b[int(a[0]):int(a[0]) + int(a[1])].tobytes(), t)
        cls = json.load(open(f"{D}/surface.json")); zm = conf(cls["zones"], name, s.inf).get("mats", {}); s.names = [q["name"] for q in s.inf["surfaces"]]
        s.cl = [zm.get(n, cls["mats"].get(n, "none")) for n in s.names]; V = []; N = []; U = []; C = []; I = []; M = []; o = 0
        for k, q in enumerate(s.inf["surfaces"]):
            v = cut(q["v"], "<f4").reshape(-1, 3); V.append(v); N.append(cut(q["nm"], "<f4").reshape(-1, 3)); U.append(cut(q["uv2"], "<f4").reshape(-1, 2)); C.append(cut(q["c"], np.uint8).reshape(-1, 4)[:, :3])
            i = cut(q["i"], "<i4").reshape(-1, 3); I.append(i + o); M.append(np.full(len(i), k)); o += len(v)
        s.V, s.N, s.U, s.C, s.I, s.M = map(np.concatenate, (V, N, U, C, I, M)); L = s.inf["lightmap"]
        s.lm = cut(L["d"], "<f2").reshape(int(L["h"]), int(L["w"]), 4)
        s.T = s.V[s.I].astype(np.float32); s.n = s.N[s.I[:, 0]]; e = np.cross(s.T[:, 1] - s.T[:, 0], s.T[:, 2] - s.T[:, 0]); s.ar = np.linalg.norm(e, axis=1) / 2
        s.sc = rtcore_scene.EmbreeScene(); TriangleMesh(s.sc, s.T); s.cls = np.array(s.cl)[s.M]
        r = np.array(s.inf.get("route") or [[*p, 0, 0] for p in []], np.float32).reshape(-1, 3)
        q = [r[i] + (r[i + 1] - r[i]) * t for i in range(len(r) - 1) if np.linalg.norm(r[i + 1] - r[i]) < 60 for t in np.arange(0, 1, 4 / max(4, np.linalg.norm(r[i + 1] - r[i])))]
        s.route = np.array(q if len(q) else r)

    def ray(s, o, d, far):
        o = np.asarray(o, np.float32); d = np.broadcast_to(np.asarray(d, np.float32), o.shape).copy()
        if len(o) == 0: return np.zeros(0, int), np.zeros(0), np.zeros(0), np.zeros(0)
        r = s.sc.run(o, d, dists=np.full(len(o), far, np.float32), query="INTERSECT", output=True); return r["primID"].astype(int), r["tfar"], r["u"], r["v"]

    def light(s, p, u, v):
        """맞은 자리의 구운 빛(지도에 저장된 세기)"""
        i = s.I[p]; w = np.stack([1 - u - v, u, v], 1)[..., None]; uv = (s.U[i] * w).sum(1); c = ((s.C[i] / 255.) * w).sum(1); a = c * c * 16; h, W = s.lm.shape[:2]
        x = np.clip((uv[:, 0] * W).astype(int), 0, W - 1); y = np.clip((uv[:, 1] * h).astype(int), 0, h - 1); return np.where(s.U[i[:, 0], 0][:, None] < -.5, a, s.lm[y, x, :3].astype(np.float32))

    def near(s, p):
        """걷는 길에서 가까운가"""
        if len(s.route) == 0: return np.ones(len(p), bool)
        out = np.zeros(len(p), bool)
        for k in range(0, len(p), 20000):
            q = p[k:k + 20000, None] - s.route[None]; out[k:k + 20000] = ((np.hypot(q[..., 0], q[..., 2]) < NEAR) & (np.abs(q[..., 1]) < 6)).any(1)
        return out


enc = lambda l: np.clip(np.sqrt(np.maximum(l, 0) / 16), 0, 1)          # 정점색과 같은 눌러 담기


def sample(z, idx, rate, rng):
    """세모들 위에 넓이대로 점을 뿌린다"""
    if len(idx) == 0: return np.zeros((0, 3)), idx
    n = rng.poisson(z.ar[idx].sum() * rate)
    if n == 0: return np.zeros((0, 3)), idx[:0]
    c = np.cumsum(z.ar[idx]); t = idx[np.minimum(np.searchsorted(c, rng.uniform(0, c[-1], n)), len(idx) - 1)]; a, b = rng.random(n), rng.random(n); f = a + b > 1; a[f], b[f] = 1 - a[f], 1 - b[f]
    q = z.T[t]; return q[:, 0] + (q[:, 1] - q[:, 0]) * a[:, None] + (q[:, 2] - q[:, 0]) * b[:, None], t


def put(z, out, p, n, down, kind, siz, alpha, rng, on_cls, tight=True):
    """점마다 데칼 하나. 네 귀와 가운데가 같은 평평한 면 위에 있고 앞이 트여 있을 때만 놓는다"""
    ids = np.array(KIND[kind]); c = ids[rng.integers(0, len(ids), len(p))]; w = np.array([AT["decals"][i]["w"] for i in c]) * siz; h = np.array([AT["decals"][i]["h"] for i in c]) * siz
    rt = np.cross(down, n); ok = np.ones(len(p), bool); L = np.zeros((len(p), 3), np.float32); k = .47 if tight else .40
    for a, b in ((0, 0), (-k, -k), (k, -k), (k, k), (-k, k), (0, k), (0, -k), (k, 0), (-k, 0)):
        q = p + rt * (a * w)[:, None] + down * (b * h)[:, None] + n * .06; pr, t, u, v = z.ray(q, -n, .12); hit = pr >= 0; ok &= hit & (np.abs(t - .06) < .004); j = np.where(hit, pr, 0); ok &= np.isin(z.cls[j], list(on_cls))
        if a == 0 and b == 0: L = z.light(j, u, v)
        elif a and b: L = np.minimum(L, z.light(j, u, v) * 1.25)                                          # 밝기가 급히 바뀌는 자리에서 데칼만 빛나지 않게
    pr, t, _, _ = z.ray(p + n * .02, n, .30); ok &= pr < 0
    for i in np.where(ok)[0]: out.append((p[i] + n[i] * .001, rt[i] * w[i], n[i], down[i] * h[i], enc(L[i]), c[i], alpha[i]))
    return int(ok.sum())


def contacts(z, wmin, mats=None, minlen=.18):
    """벽과 바닥이 만나는 선: [끝점 a, b, 벽의 법선, 벽 높이, 재질]"""
    m = (np.abs(z.n[:, 1]) < .05) & (z.cls != "none") & (z.cls != "facade"); m &= (np.ptp(z.T[..., 1], axis=1) > wmin)
    if mats: m &= np.array([bool(re.search(mats, q)) for q in z.names])[z.M]
    i = np.where(m)[0]; res = []
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        A, B, C_ = z.T[i, a], z.T[i, b], z.T[i, c]; g = (np.abs(A[:, 1] - B[:, 1]) < .003) & (C_[:, 1] > A[:, 1] + wmin) & (np.linalg.norm(A - B, axis=1) > .02); res.append((A[g], B[g], z.n[i[g]], i[g]))
    A, B, N, T = (np.concatenate(q) for q in zip(*res))
    if len(A) == 0: return []
    # 한 줄에 놓인 토막을 잇는다
    N = N / np.linalg.norm(N, axis=1, keepdims=True); d = np.stack([-N[:, 2], np.zeros(len(N)), N[:, 0]], 1); ang = np.round(np.degrees(np.arctan2(N[:, 2], N[:, 0])) / 1.5).astype(int); off = np.round((A * N).sum(1) / .02).astype(int); y = np.round(A[:, 1] / .02).astype(int)
    key = {}
    for k in range(len(A)): key.setdefault((ang[k], off[k], y[k]), []).append(k)
    segs = []
    for ks in key.values():
        k0 = ks[0]; e = d[k0]; nn = N[k0]; o = A[k0]; iv = sorted((min(p, q), max(p, q)) for p, q in (((A[k] - o) @ e, (B[k] - o) @ e) for k in ks)); cur = list(iv[0]); done = []
        for s0, s1 in iv[1:]:
            if s0 <= cur[1] + .01: cur[1] = max(cur[1], s1)
            else: done.append(cur); cur = [s0, s1]
        for s0, s1 in done + [cur]:
            if s1 - s0 < minlen: continue
            m_ = max(1, int(np.ceil((s1 - s0) / 1.5))); t = np.linspace(s0, s1, m_ + 1)
            for q in range(m_): segs.append((o + e * t[q], o + e * t[q + 1], nn, T[k0]))
    if not segs: return []
    A, B, N, T = (np.array(q) for q in zip(*segs)); mid = (A + B) / 2; up = np.array([0, 1, 0]); ok = z.near(mid)
    pr, t, _, _ = z.ray(mid + N * .05 + up * .05, -up, .09); fl = pr >= 0; j = np.where(fl, pr, 0); ok &= fl & (np.abs(t - .05) < .02) & (z.n[j, 1] > .9) & (z.cls[j] != "none")          # 앞에 바닥이 있다
    pr, t, _, _ = z.ray(mid + N * .05 + up * .05, -N, .07); ok &= (pr >= 0) & (np.abs(t - .05) < .012)                                                                               # 그 벽이 맨 앞이다
    return [(A[k], B[k], N[k], T[k]) for k in np.where(ok)[0]]


def corners(z, mats, wmin):
    """볼록한 세로 모서리: [아래 점, 위 점, 법선 1, 법선 2]"""
    m = (np.abs(z.n[:, 1]) < .05) & np.array([bool(re.search(mats, q)) for q in z.names])[z.M]; E = {}
    for i in np.where(m)[0]:
        for a, b in ((0, 1), (1, 2), (2, 0)):
            p, q = z.T[i, a], z.T[i, b]
            if np.hypot(p[0] - q[0], p[2] - q[2]) < .002 and abs(p[1] - q[1]) > .2: E.setdefault((round(p[0] * 100), round(p[2] * 100)), []).append((min(p[1], q[1]), max(p[1], q[1]), i, z.T[i].mean(0)))
    out = []
    for (x, y), l in E.items():
        for i in range(len(l)):
            for j in range(i):
                n1, n2 = z.n[l[i][2]], z.n[l[j][2]]
                if abs(n1 @ n2) > .3: continue
                lo, hi = max(l[i][0], l[j][0]), min(l[i][1], l[j][1])
                if hi - lo < wmin or (l[j][3] - np.array([x / 100, l[j][3][1], y / 100])) @ n1 > 0: continue          # 오목하면 뺀다
                out.append((np.array([x / 100, lo, y / 100]), np.array([x / 100, hi, y / 100]), n1, n2))
    seen = {}
    for c in out: seen.setdefault((round(c[0][0], 2), round(c[0][2], 2), round(c[0][1], 1)), c)
    return [c for c in seen.values() if z.near(c[0][None])[0]]


class Strip:
    def __init__(s): s.v, s.n, s.t, s.c, s.i = [], [], [], [], []
    def quad(s, P, N, T, C):
        k = len(s.v); s.v += list(P); s.n += [N] * 4 if np.ndim(N) == 1 else list(N); s.t += list(T); s.c += list(C)
        f = np.cross(P[1] - P[0], P[2] - P[0]) @ (N if np.ndim(N) == 1 else N[0]); s.i += [k, k + 2, k + 1, k, k + 3, k + 2] if f > 0 else [k, k + 1, k + 2, k, k + 2, k + 3]          # Godot는 시계 방향이 앞


def inbox(p, b): x, y, h = p[0] - 120, 200 - p[2], p[1]; return b[0] <= x <= b[1] and b[2] <= y <= b[3] and b[4] <= h <= b[5]


def run(D, name):
    inf = json.load(open(f"{D}/{name}.json")); ov = conf(json.load(open(f"{HERE}/override.json"))["zones"], name, inf); wear = float(ov.get("wear", 1)); rng = np.random.default_rng(ov.get("seed", zlib.crc32(name.encode()))); z = Zone(D, name); out = []; cnt = {}; up = np.array([0, 1., 0])
    face = {"floor": z.n[:, 1] > .985, "ceil": z.n[:, 1] < -.985}; face["wall"] = face["top"] = np.abs(z.n[:, 1]) < .02; cen = z.T.mean(1)
    big = np.ptp(z.T, axis=1).max(1); nr = np.zeros(len(z.T), bool); q = np.where(z.cls != "none")[0]; nr[q] = z.near(cen[q]) | (big[q] > 8)
    out_ = json.load(open(f"{D}/surface.json"))["zones"]; out_ = conf(out_, name, inf).get("outdoor", False)
    for kind, (rate, on, cl, hr, al, sr) in RATE.items():
        r = rate * (1 if out_ else INDOOR.get(kind, 1)) * wear * float(ov.get("rate", {}).get(kind, 1)); idx = np.where(face[on] & np.isin(z.cls, list(cl)) & nr & (z.ar > .02))[0]; p, t = sample(z, idx, r * (3 if hr else 1), rng)          # 벽은 높이 띠에 맞춰 옮기므로 넉넉히
        if len(p) == 0: continue
        k = z.near(p); p, t = p[k], t[k]; n = z.n[t].astype(float); n /= np.linalg.norm(n, axis=1, keepdims=True); m = len(p); siz = rng.uniform(*sr, m); a = rng.uniform(*al, m)
        if on in ("floor", "ceil"): th = rng.uniform(0, 2 * np.pi, m); dn = np.stack([np.cos(th), np.zeros(m), np.sin(th)], 1); dn -= n * (dn * n).sum(1)[:, None]; dn /= np.linalg.norm(dn, axis=1, keepdims=True)
        else:
            dn = np.broadcast_to(-up, (m, 3)).copy(); f = p + n * .10
            if on == "wall": pr, tt, _, _ = z.ray(f, -up, 6.); g = (pr >= 0) & (z.n[np.where(pr >= 0, pr, 0), 1] > .9); p[:, 1] = p[:, 1] - tt + rng.uniform(*hr, m)
            else: pr, tt, _, _ = z.ray(f, up, 8.); g = pr >= 0; hh = np.array([AT["decals"][KIND[ALIAS.get(kind, kind)][0]]["h"]]) * siz; p[:, 1] = p[:, 1] + tt - hh / 2 - .01
            if kind == "scuffw": pass
            p, n, dn, siz, a = p[g], n[g], dn[g], siz[g], a[g]
        cnt[kind] = put(z, out, p, n, dn, ALIAS.get(kind, kind), siz, a, rng, cl)
    for e in ov.get("add", []):
        p = np.array([[e["at"][0] + 120, e["at"][2], 200 - e["at"][1]]], float); n = np.array([[e["n"][0], e["n"][2], -e["n"][1]]], float); n /= np.linalg.norm(n); i = NAME[e["decal"]]; w, h = e.get("size", [AT["decals"][i]["w"], AT["decals"][i]["h"]]); th = np.radians(e.get("turn", 0))
        d = np.array([[np.sin(th), 0, np.cos(th)]]) if abs(n[0, 1]) > .7 else -up[None] * np.cos(th) + np.cross(n, up[None]) * np.sin(th); pr, t, u, v = z.ray(p + n * .3, -n, .8)
        if pr[0] < 0: print(name, "add: 붙일 면이 없음", e); continue
        p = p + n * (.301 - t[0]); L = z.light(pr, u, v)[0]; out.append((p[0], np.cross(d, n)[0] * w, n[0], d[0] * h, enc(L), i, e.get("a", .7)))
    out = [o for o in out if not any(inbox(o[0], b) for b in ov.get("skip", []))]
    # 벽 밑의 때
    lv = sorted((z.inf.get("zone") or {}).get("levels", [0.])); cell = lambda p: (int(np.floor(p[0] / CELL)), int(np.floor(p[2] / CELL)), max([i for i, l in enumerate(lv) if p[1] >= l - .5] or [0])); strips = {}
    def lit(P, n): pr, t, u, v = z.ray(np.array(P) + n * .03, -n, .08); L = z.light(np.where(pr >= 0, pr, 0), u, v); L[pr < 0] = np.nan; return L
    con = contacts(z, .25)
    if con:
        A, B, N, _ = (np.array(q) for q in zip(*con)); W = .16; e = B - A; e /= np.linalg.norm(e, axis=1, keepdims=True); Lf = [lit(P + N * .06, np.broadcast_to(up, A.shape)) for P in (A + e * .03, B - e * .03)]; Lw = [lit(P + up * .06, N) for P in (A + e * .03, B - e * .03)]
        far = lit((A + B) / 2 + N * W, np.broadcast_to(up, A.shape)); al = rng.uniform(.32, .62, len(A)) * min(wear, 1.4)
        for k in range(len(A)):
            s = strips.setdefault(("grime",) + cell(A[k]), Strip()); u = [A[k] @ e[k], B[k] @ e[k]]
            for L, D2, nn, ok in ((Lf, N[k] * W, up, not np.isnan(far[k]).any()), (Lw, up * .13, N[k], True)):
                l = [L[0][k], L[1][k]]
                if not ok or np.isnan(l).any(): continue
                c = [[*enc(l[0]), al[k]], [*enc(l[1]), al[k]]]; s.quad([A[k], B[k], B[k] + D2, A[k] + D2], nn, [[u[0], 0], [u[1], 0], [u[1], 1], [u[0], 1]], [c[0], c[1], c[1], c[0]])
    ntrim = 0
    for tr in ov.get("trims", []):
        st = AT["trims"][tr["style"]]; hh = st["mm"] / 1000; M = AT["trim_m"]; bx = tr.get("box"); v0, v1 = st["v0"], st["v1"]
        if tr["on"] == "base":
            q = [c for c in contacts(z, tr.get("min", .8), tr.get("mats", "."), tr.get("minlen", .3)) if not bx or inbox(c[0], bx)]
            if not q: continue
            A, B, N, _ = (np.array(k) for k in zip(*q)); d = tr.get("depth", .008); La, Lb = lit(A + up * hh, N), lit(B + up * hh, N)
            for k in range(len(A)):
                l = [La[k], Lb[k]]; l = [l[1] if np.isnan(l[0]).any() else l[0], l[0] if np.isnan(l[1]).any() else l[1]]
                if np.isnan(l).any(): continue
                ee = (B[k] - A[k]) / np.linalg.norm(B[k] - A[k]); u = [A[k] @ ee / M, B[k] @ ee / M]; s = strips.setdefault(("trim",) + cell(A[k]), Strip()); c = [[*enc(x), 1] for x in l]; o = N[k] * d; a_, b_ = A[k] + o, B[k] + o; t = up * hh
                s.quad([a_ + t, b_ + t, b_, a_], N[k], [[u[0], v0], [u[1], v0], [u[1], v1], [u[0], v1]], [c[0], c[1], c[1], c[0]]); s.quad([A[k] + t, B[k] + t, b_ + t, a_ + t], up, [[u[0], v0], [u[1], v0], [u[1], v0 + .002], [u[0], v0 + .002]], [c[0], c[1], c[1], c[0]]); ntrim += 1
        elif tr["on"] == "line":
            G = [np.array([x + 120, h, 200 - y], float) for x, y, h in tr["pts"]]; n = np.array([tr["n"][0], tr["n"][2], -tr["n"][1]], float); n /= np.linalg.norm(n); us = 0.; d = tr.get("depth", .006)
            for A, B in zip(G, G[1:]):
                L_ = np.linalg.norm(B - A); ee = (B - A) / L_; sd = np.cross(n, ee) * hh / 2
                for q in range(max(1, int(np.ceil(L_ / 1.5)))):
                    m_ = max(1, int(np.ceil(L_ / 1.5))); a_, b_ = A + (B - A) * q / m_ + n * d, A + (B - A) * (q + 1) / m_ + n * d; l = lit([a_ + ee * .03, b_ - ee * .03], np.stack([n, n])); l = l if not np.isnan(l).any() else np.where(np.isnan(l), l[::-1], l)
                    if np.isnan(l).any(): print(name, "line: 뒤에 면이 없음", tr["style"], q); continue
                    s = strips.setdefault(("trim",) + cell(a_), Strip()); c = [[*enc(x), 1] for x in l]; u0, u1 = us + L_ * q / m_, us + L_ * (q + 1) / m_; s.quad([a_ + sd, b_ + sd, b_ - sd, a_ - sd], n, [[u0 / M, v0], [u1 / M, v0], [u1 / M, v1], [u0 / M, v1]], [c[0], c[1], c[1], c[0]]); ntrim += 1
                us += L_
        else:
            for P, Q, n1, n2 in corners(z, tr.get("mats", "."), tr.get("min", 1.2)):
                if bx and not inbox(P, bx): continue
                h0, h1 = P[1] + tr.get("from", .1), min(Q[1], P[1] + tr.get("to", 1.4)); s = strips.setdefault(("trim",) + cell(P), Strip()); o = (n1 + n2) * .004; vm = (v0 + v1) / 2
                for na, nb, va in ((n1, n2, v0), (n2, n1, v1)):
                    w_ = -nb * hh / 2; p0 = np.array([P[0], h0, P[2]]); p1 = np.array([P[0], h1, P[2]]); l = lit([p0 + w_ / 2, p1 + w_ / 2], np.stack([na, na]))
                    if np.isnan(l).any(): continue
                    c = [[*enc(x), 1] for x in l]; s.quad([p0 + o, p1 + o, p1 + o + w_, p0 + o + w_], na, [[h0 / M, vm], [h1 / M, vm], [h1 / M, va], [h0 / M, va]], [c[0], c[1], c[1], c[0]]); ntrim += 1
    # 쓰기
    os.makedirs(f"{D}/surf", exist_ok=True); buf = bytearray(); J = dict(decals=[], strips=[], count=cnt)
    def w(a): o = len(buf); buf.extend(np.ascontiguousarray(a).tobytes()); return [o, len(buf) - o]
    g = {}
    for o in out: g.setdefault(cell(o[0]), []).append(o)
    for c in sorted(g):
        a = np.zeros((len(g[c]), 20), "<f4"); P = np.array([o[0] for o in g[c]])
        for k, (p, r, n, d, l, i, al) in enumerate(g[c]): a[k, :12] = np.stack([r, n, d, p], 1).ravel(); a[k, 12:15] = l; a[k, 15] = 1; a[k, 16:18] = i, al
        lo, hi = P.min(0) - 1.2, P.max(0) + 1.2; J["decals"].append(dict(cell=c, n=len(a), d=w(a), box=[round(float(x), 2) for x in (*lo, *(hi - lo))]))
    for k in sorted(strips):
        s = strips[k]
        if s.v: J["strips"].append(dict(kind=k[0], cell=k[1:], v=w(np.array(s.v, "<f4")), nm=w(np.array(s.n, "<f4")), uv=w(np.array(s.t, "<f4")), c=w(np.array(s.c, "<f4")), i=w(np.array(s.i, "<i4"))))
    open(f"{D}/surf/{name}.bin", "wb").write(buf); json.dump(J, open(f"{D}/surf/{name}.json", "w"), separators=(",", ":"))
    return f"{name}: 데칼 {len(out)} {cnt}, 때 띠 {len(con)}, 트림 {ntrim}, 칸 {len(g)}, {len(buf) / 1e6:.2f}MB"


if __name__ == "__main__":
    a = sys.argv[1:]; j = 1
    if "-j" in a: k = a.index("-j"); j = int(a[k + 1]); del a[k:k + 2]
    D = a[0]; zs = a[1:]
    if zs == ["all"]: zs = ["plaza"] + json.load(open(f"{D}/plaza.json")).get("parts", []) + json.load(open(f"{D}/zones.json"))
    zs = [q for n in zs for q in json.load(open(f"{D}/{n}.json")).get("units", [n]) if not q.endswith("_far")]      # tools/split.py가 나눈 구역은 작업 구역마다
    from concurrent.futures import ProcessPoolExecutor, as_completed
    if len(zs) == 1 or j == 1:
        for q in zs: print(run(D, q), flush=True)
    else:
        with ProcessPoolExecutor(j) as ex:
            for f in as_completed([ex.submit(run, D, q) for q in zs]): print(f.result(), flush=True)
