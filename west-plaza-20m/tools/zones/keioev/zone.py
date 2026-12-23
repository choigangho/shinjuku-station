# 게이오 승강기 복도(지하 1층, 바닥 +0.60). 평면과 승강기 자리는 국교성 실내지도(확인), 천장 높이와 벽판·문·점자 블록은 사진 한 곳(2017-01)의 각도로 계산, 승강기 안쪽은 추정. 근거는 NOTES.md
Z0,CH,CD=.60,2.50,2.30                                                    # 바닥, 천장, 입구의 낮은 천장
A0,A1=(-150.2,42.01),(-149.22,41.97);COR=Polygon([A0,(-149.38,35.01),(-147.92,35.18),(-148.27,38.2),(-148.6,41.02),(-149.11,40.96),A1])
def pl(z,up,mat,g,uvm,res=.08):b=g.bounds;Flat(z,up,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),res).put(mat,g,uvm)
r=np.array(orient(COR).exterior.coords)
for a,b in zip(r,r[1:]):
    if LineString([A0,A1]).buffer(.02).contains(LineString([a,b])):continue
    d=(b-a)/np.hypot(*(b-a));L=float(np.hypot(*(b-a)));F=PR.Fr(B,(a+b)/2,(-d[1],d[0]),Z0);F.quad('zev_wall',(-L/2,0,0),(L,0,0),(0,0,CH),res=.08,collide=True);F.box('zev_dark',-L/2,L/2,-.012,0,0,.10,'yZ')
    for i in range(1,int(round(L/1.2))):x=-L/2+L*i/round(L/1.2);F.box('zev_joint',x-.003,x+.003,-.003,0,.10,CH,'y')
low=COR.intersection(box(-151,40.2,-148,43));hi_=COR.difference(low);pl(Z0+CD,False,'zev_ceil',low,1.);pl(Z0+CH,False,'zev_ceil',hi_,1.)      # 입구 쪽은 들보처럼 낮다(사진)
x0,x1=[p[0] for p in COR.intersection(LineString([(-152,40.2),(-147,40.2)])).coords];B.quad('zev_ceil',(x1,40.2,Z0+CD),(x0-x1,0,0),(0,0,CH-CD),res=.08) if 0 else PR.Fr(B,((x0+x1)/2,40.2),(0,-1),Z0).quad('zev_ceil',(-(x1-x0)/2,0,CD),(x1-x0,0,0),(0,0,CH-CD),res=.08)
TL=LineString([(-149.75,42.0),(-149.35,38.6),(-149.18,36.9)]).buffer(.15,cap_style=2,join_style=2);TP=Polygon([(-149.33,37.0),(-149.27,36.4),(-148.30,36.5),(-148.36,37.1)]);TC_=unary_union([TL,TP]).intersection(COR);pl(Z0,True,'zev_fl',COR.difference(TC_),1.6);pl(Z0,True,'zev_tac',TC_,.3)
v,f=tri(COR);B.col.append(np.c_[v,np.full(len(v),Z0)][f])
# 승강기: 동쪽 벽의 파란 두 짝 문(실내지도의 승강기 칸 한가운데)
a,b=np.array((-147.92,35.18)),np.array((-148.27,38.2));d=(b-a)/np.hypot(*(b-a));c=np.array((-148.09,36.69));F=PR.Fr(B,c,(-d[1],d[0]),Z0)
F.box('zev_steel',-.62,.62,-.05,0,0,2.22,'xXyZ',res=.08);F.box('zev_blue',-.52,.52,-.056,-.05,.02,2.10,'yZ',res=.08);F.box('zev_dark',-.004,.004,-.058,-.056,.02,2.10,'y')
for x in(-.24,.24):F.box('zev_dark',x-.09,x+.09,-.059,-.056,.95,1.85,'y')
F.box('zev_steel',.74,.90,-.03,0,.85,1.45,'xXyzZ');F.box('zev_dark',.78,.86,-.034,-.03,1.25,1.38,'y')
SW=a+(b-a)*0
# 활짝 열린 회색 문(동쪽 벽에 붙음)과 입구의 노란 문, 스테인리스 기둥
q=np.array((-148.42,39.55));F=PR.Fr(B,q,(-d[1],d[0]),Z0);F.box('zev_door',-.45,.45,-.09,-.045,.01,2.05,'xXyYZ',res=.08);F.tube('zev_steel',[(-.36,-.09,1.0),(-.36,-.14,1.0),(-.26,-.14,1.0)],.012,6)
F=PR.Fr(B,(-149.165,41.46),(-1.01,-.11),Z0);F.box('zev_yel',-.44,.44,-.04,0,.02,2.02,'xXyZ',res=.08)
F=PR.Fr(B,(-148.53,40.45),(-d[1],d[0]),Z0);F.box('zev_steel',-.09,.09,-.02,0,0,CH,'xXy',res=.10)
for y in(38.9,36.2):
    x=-149.02+(y-36.2)*-.115;B.box('zev_steel',(x,y,Z0+CH-.03),(.16,0),(0,.62),.03,bottom=True);[B.box('zev_glow',(x+o,y,Z0+CH-.036),(.035,0),(0,.57),.006,bottom=True) for o in(-.07,.07)]
    for o in(-.3,.3):LAMPS.append((x,y+o,Z0+CH-.12,3))
LAMPS.append((-149.7,42.6,Z0+2.4,3))                                        # 통로에서 넘어오는 빛(보이지 않는 등, 추정)
OUTZ=COR
