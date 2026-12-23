# 신주쿠도리 지상 거리: 동쪽 출구 광장 끝에서 신주쿠산초메 사거리까지 (흐린 겨울 낮)
# 근거: 땅 높이·연석·건널목은 도쿄도 점군, 건물 크기는 PLATEAU, 출구 자리는 OpenStreetMap, 앞면 모양은 2018~2025년 거리 사진을 보고 계산하거나 추정. 자세한 구분은 NOTES.md
from zdo_plan import *
exec(compile(open(ZDIR+'/zdo_kit.py').read(),'zdo_kit','exec'))
rg=np.random.default_rng(21);cos,sin,rad=np.cos,np.sin,np.radians;GU=json.load(open(ZDIR+'/goods_uv.json'));gz=lambda F,u:float(Fz(*F.p(u,.4,0)[:2]))
BG=json.load(open(ZDIR+'/bldg.json'));FOOT={}
for b in BG:FOOT[b['id']]=unary_union([Polygon(np.array(R[0])[:,:2]).buffer(.01) for t,R in b['P'] if t=='R']).buffer(.05).buffer(-.05)
KB=Polygon([(186.5,10.6),(183.7,13.1),(185.3,14.9),(188.1,12.3)])              # 파출소
BLD=unary_union([FOOT[b['id']] for b in BG if b['f']]+[bx(-95.5,-89.,12.2,25)]).buffer(.02);ALLB=unary_union(list(FOOT.values())+[KB])
EX_=[Exit(*e,Fz) for e in EX]
exec(compile(open(ZDIR+'/fronts.py').read(),'fronts','exec'))
exec(compile(open(ZDIR+'/street.py').read(),'street','exec'))
exec(compile(open(ZDIR+'/walkarea.py').read(),'walkarea','exec'))
