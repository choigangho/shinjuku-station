"""재질마다 어떤 결을 입힐지 정해 game/data/surface.json을 쓴다.
사용: python3 tools/surf/classify.py game/data
이름과 그림, 광택으로 고르고, 틀린 것은 tools/surf/override.json({"재질": "결 묶음"})에 적어 바로잡는다. 구역마다의 세기는 같은 파일의 "zones"에 적는다."""
import json, re, sys, os, collections
D = sys.argv[1] if len(sys.argv) > 1 else "game/data"; here = os.path.dirname(os.path.abspath(__file__))
# 묶음: tex 결, m 결 한 장의 크기(m), n 기울기, a 색 변화, g 광택 변화, blot 뭉게 얼룩, strk 흘러내린 자국, scuf 긁힘, rel 그림의 밝기로 만든 요철
CLS = {
 "none":    None,
 "sign":    dict(tex="glaze", m=.8, n=0.1, a=.2, g=.6, blot=.03, strk=.03, scuf=.0, rel=0),
 "paint":   dict(tex="paint", m=.55, n=1.08, a=0.5, g=0.4, blot=0.041, strk=0.041, scuf=0.04, rel=0),
 "ribbed":  dict(tex="paint", m=.55, n=0.81, a=0.7, g=0.5, blot=0.081, strk=0.095, scuf=0.05, rel=1.4),
 "metal":   dict(tex="metal", m=.45, n=0.41, a=0.7, g=0.22, blot=0.03, strk=0.027, scuf=0.09, rel=0),
 "concrete":dict(tex="concrete", m=1.3, n=1.49, a=1, g=1., blot=0.203, strk=0.243, scuf=0.05, rel=.5),
 "stone":   dict(tex="stone", m=.6, n=1.08, a=0.8, g=0.7, blot=0.108, strk=0.081, scuf=0.06, rel=1.0),
 "floor":   dict(tex="stone", m=.6, n=0.94, a=0.7, g=1.3, blot=0.135, strk=0, scuf=0.08, rel=2.0),
 "tile":    dict(tex="glaze", m=.7, n=.2, a=0.8, g=0.7, blot=0.061, strk=0.095, scuf=0.02, rel=1.6),
 "asphalt": dict(tex="asphalt", m=.42, n=1.2, a=1, g=1., blot=0.17, strk=0, scuf=0.1, rel=.3),
 "ceil":    dict(tex="board", m=.6, n=1.08, a=.35, g=.4, blot=0.03, strk=0, scuf=0, rel=.8),
 "wood":    dict(tex="grain", m=.5, n=1.08, a=0.6, g=0.5, blot=0.068, strk=0.054, scuf=0.05, rel=.5),
 "plastic": dict(tex="paint", m=.35, n=0.68, a=0.5, g=0.4, blot=0.041, strk=0.027, scuf=0.05, rel=0),
 "tactile": dict(tex="paint", m=.35, n=0.81, a=0.8, g=1., blot=0.203, strk=0, scuf=0.12, rel=4.0),
 "facade":  dict(tex="concrete", m=2.2, n=0.68, a=0.6, g=.6, blot=0.121, strk=0.216, scuf=0, rel=.3),
}
RULES = [            # (정규식을 볼 곳, 정규식, 묶음). 먼저 맞는 것
 ("both", r"leaf|hedge|grass|ivy|conif|_aut$|flower|soil|_pool$|sky|dome|evg|glass|\bwin|_win|lens|screen|mirror|kglass|zu_shelf|people", "none"),
 ("both", r"asph|ballast|track|yard|dirt|_road$|earth", "asphalt"),
 ("both", r"tac(tile|t)?$|tactile|bdots|_tac", "tactile"),
 ("tex", r"_f\d+$|_f(pan|lou|gl|whi|bei|brn|gry|drk|crm|pnk|hor|rib|scr|plain|old|rok)|bldg|_b\d$|_tow|_ua$|skl", "facade"),
 ("tex", r"atlas|_at$|goods|_bus|_art$|_wb$|plate$|sheet", "sign"),
 ("both", r"seat", "plastic"),
 ("both", r"wood|trunk|bark|deck$|herr", "wood"),
 ("both", r"shut|slat(?!e)|louv|rib|corr|perf|grip|fold|frok|wave|edgerib|grid|slit", "ribbed"),
 ("both", r"ceil|soffit|cpan|kceil", "ceil"),
 ("both", r"brick|block|concrete|conc|pit$|wall_?c|curb|kerb", "concrete"),
 ("both", r"pave|plz|slab|walk|floor|terr$|cobble|plat$|hall$|jrdark", "floor"),
 ("both", r"tile|mint|mwall|j10wall|cream$", "tile"),
 ("both", r"stone|granite|slate|marble|speck|step", "stone"),
 ("both", r"steel|sus$|alum|metal|chrome|rail$|hand|pipe|duct|duc", "metal"),
]


def pick(k, x):
    if x["emission"] > .3: return "none"
    t = x["tex"]
    if x.get("planar") == 1: return "floor"
    if x.get("planar") == 2: return "ceil"
    for w, r, c in RULES:
        if re.search(r, t) or (w == "both" and re.search(r, k)): return c
    if x["f0"] > .15: return "metal"
    if t: return "tile"
    r, g, b = x["tint"]; l = .3 * r + .6 * g + .1 * b
    if x["gloss"] >= .95 and l < .2: return "none"                       # 검은 유리
    return "plastic" if l < .16 or max(r, g, b) - min(r, g, b) > .35 else "paint"


mats = json.load(open(f"{D}/mats.json")); src = open(f"{D}/../world.gd").read()
for m in re.finditer(r'^\t"(\w+)":\["(\w*)",Color\(([^)]*)\)([^\]]*)\]', src, re.M):          # world.gd의 처음 재질들
    v = [float(a) for a in m[4].split(",") if a.strip()]; v += [0., 0., .04, 2.][len(v):]
    mats.setdefault(m[1], dict(tex=m[2], tint=[float(a) for a in m[3].split(",")][:3], emission=v[0], gloss=v[1], f0=v[2], **({"planar": int(v[4])} if len(v) > 4 else {})))
ov = json.load(open(f"{here}/override.json")) if os.path.exists(f"{here}/override.json") else {}
out = {k: ov.get("mats", {}).get(k) or pick(k, x) for k, x in mats.items()}
bad = {c for c in out.values() if c not in CLS}; assert not bad, bad
OUTDOOR = ["z_westground", "z_eastground", "z_southgate", "z_terrace", "z_kabukist", "z_shindori", "z_ogado"] + [f"z_jrp{i}" for i in ("15", "7s", "5", "3", "1")] + ["z_nishi_d1", "z_nishi_d2", "z_nishi_d3", "z_nishi_d4", "z_odakyu_1f"]
zones = {z: {"fog": [.0010, 25.], "outdoor": True} for z in OUTDOOR}                          # 바깥은 옅게. 실내 기본값은 surface_kit.gd의 FOG
for z, v in ov.get("zones", {}).items(): zones.setdefault(z, {}).update(v)
nofog = [k for k, x in mats.items() if re.search(r"sky|dome|skl|_far$", k + " " + x["tex"])]      # 하늘과 먼 풍경은 안개를 받지 않는다
json.dump(dict(nofog=nofog, classes={k: v for k, v in CLS.items() if v}, mats=out, zones=zones), open(f"{D}/surface.json", "w"), ensure_ascii=False, separators=(",", ":"))
g = collections.defaultdict(list)
for k, c in out.items(): g[c].append(k + (":" + mats[k]["tex"] if mats[k]["tex"] else ""))
for c in g: print(c, len(g[c]), " ".join(g[c]) if len(sys.argv) > 2 else "")
