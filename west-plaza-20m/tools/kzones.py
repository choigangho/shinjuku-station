# 광장 남쪽과 게이오선 서쪽 출구의 평면. 외곽·계단·기둥 자리는 실내지도(확인).
# 게이오 바닥 +0.60m(계단 4단 x 0.15m), 천장 높이는 사진 두 곳(Xy1v…, XWDH…, 2017)의 방위와 내려본 각도로 계산(오차 약 0.1m)
KZ,KC1,KC2=.60,3.56,5.0                      # 바닥, 계단 쪽 낮은 천장, 개찰구 쪽 높은 천장
KE=np.array([.995,.0994]);KS=np.array([.0994,-.995])       # 게이오 쪽 축: 동쪽, 남쪽
KO1=np.array([-135.1,140.2]);KO2=np.array([-136.04,100.3])  # 사진 두 곳의 고친 위치(기록보다 약 6m 서쪽)
KM=('kfloor','kapron','kceil');kv=lambda v:np.c_[(v-KO1)@KE,(v-KO1)@KS]
_find=lambda cat,x,y:min((Polygon(ps[0]).buffer(0) for c,ps in sp if c==cat),key=lambda q:q.distance(Point(x,y))+q.area*1e-5)
K1=_find('B029',-136,120);K2=_find('B029',-115.9,155.);STA=_find('B021',-139,140.7);STB=_find('B021',-115.5,157.8);STE=_find('B021',-127.8,130.);RAMP=_find('B025',-155,135.5)
STA=Polygon([(-146.83,136.24),(-147.23,137.01),(-131.17,145.2),(-130.9,144.35)])
PLFULL=_find('B029',-170,155)
PLS=Polygon(PLFULL.exterior).intersection(box(-164.2,130.9,-108,Y0)).buffer(0);PLS=max(polys(PLS),key=lambda q:q.area)
PLS=unary_union([PLS,Polygon([(-164.2,Y0),(-152,Y0),(-152,Y0-.05),(-164.2,Y0-.05)]).intersection(box(X0,0,0,Y0))]).buffer(0);PLS=max(polys(PLS),key=lambda q:q.area)
# 개찰구 안쪽(실내지도에 구역이 없어 벽선과 사진으로 정함)과 승강장으로 내려가는 두 구멍
KN=95.9;ku=lambda u,t:KO2+KE*u-KS*t                           # u 동쪽, t 북쪽(개찰구 안 사진 기준)
WELLS=[Polygon([ku(a,-4.6),ku(b,-4.6),ku(b,-11.5),ku(a,-11.5)]) for a,b in((-9.6,-.9),(1.6,10.3))]
PAIDK=Polygon([(-156.2,99.6),(-153.1,99.9),(-153.3,101.93),(-150.46,102.19),(-150.68,104.12),(-144.17,104.77),(-144.39,106.7),(-138.1,107.9),(-135.9,108.1),(-128.6,108.35),(-128.4,106.8),(-125.04,106.4),(-122.9,106.6),(-121.35,90.5),(-155.2,87.2)])
KFLOOR=unary_union([K1,K2,PAIDK]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
KREG=unary_union([KFLOOR,STA,STB,RAMP]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
PLS=PLS.difference(KREG.buffer(.01));PLS=max(polys(PLS),key=lambda q:q.area)
_n=np.array([-.4543,.8909]);S1,S2=np.array([-147.23,137.01]),np.array([-131.17,145.2]);CANW=.95      # 계단 앞 0.95m까지는 게이오 쪽 높은 천장(사진)
CANOPY=Polygon([S1,S2,S2+_n*CANW,S1+_n*CANW]).buffer(.02)
PLB=(-164.6,130.5,-116.,Y0+.05)
KSKIP=[(q.centroid.x,q.centroid.y) for q in(STB,STE,RAMP,_find('B021',-139,140.7),_find('B021',-158.2,106.4),_find('B021',-124.2,135.5))]
