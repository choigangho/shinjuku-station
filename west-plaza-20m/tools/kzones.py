# 광장 남쪽과 게이오선 서쪽 출구의 평면. 외곽·계단·기둥 자리는 실내지도(확인).
# 게이오 바닥 +0.60m(계단 4단 x 0.15m), 천장 높이는 사진 두 곳(Xy1v…, XWDH…, 2017)의 방위와 내려본 각도로 계산(오차 약 0.1m)
KZ,KC1,KC2=.60,3.56,5.0                      # 바닥, 계단 쪽 낮은 천장, 개찰구 쪽 높은 천장
KE=np.array([.995,.0994]);KS=np.array([.0994,-.995])       # 게이오 쪽 축: 동쪽, 남쪽
KO1=np.array([-135.1,140.2]);KO2=np.array([-136.04,100.3])  # 사진 두 곳의 고친 위치(기록보다 약 6m 서쪽)
KM=('kfloor','kapron','kceil','bfloor','bhall','bceil');kv=lambda v:np.c_[(v-KO1)@KE,(v-KO1)@KS]
_find=lambda cat,x,y:min((Polygon(ps[0]).buffer(0) for c,ps in sp if c==cat),key=lambda q:q.distance(Point(x,y))+q.area*1e-5)
K1=_find('B029',-136,120);K2=_find('B029',-115.9,155.);STA=_find('B021',-139,140.7);STB=_find('B021',-115.5,157.8);STE=_find('B021',-127.8,130.);RAMP=_find('B025',-155,135.5)
STA=Polygon([(-146.83,136.24),(-147.23,137.01),(-131.17,145.2),(-130.9,144.35)])
PLFULL=_find('B029',-170,155)
PLS=Polygon(PLFULL.exterior).intersection(box(-164.2,130.9,-108,Y0)).buffer(0);PLS=max(polys(PLS),key=lambda q:q.area)
PLS=unary_union([PLS,Polygon([(-164.2,Y0),(-152,Y0),(-152,Y0-.05),(-164.2,Y0-.05)]).intersection(box(X0,0,0,Y0))]).buffer(0);PLS=max(polys(PLS),key=lambda q:q.area)
# 개찰구 안쪽(실내지도에 구역이 없어 벽선과 사진으로 정함)과 승강장으로 내려가는 두 구멍
KN=95.9;ku=lambda u,t:KO2+KE*u-KS*t                           # u 동쪽, t 북쪽(개찰구 안 사진 기준)
TN,TS_=-4.3,-20.5                                              # 구멍의 북쪽·남쪽 끝(사진 네 곳의 방위로 계산)
kr=lambda a,b,t0,t1:Polygon([ku(a,t0),ku(b,t0),ku(b,t1),ku(a,t1)])
WELLS=[kr(-17.9,-5.9,TN,TS_).difference(kr(-16.05,-13.6,TN+.1,-12.4)),kr(-3.3,3.95,TN,TS_),kr(7.2,14.0,TN,TS_)]                # 3번선, 내리는 승강장, 1·2번선
PAIDK=Polygon([(-156.2,99.6),(-153.1,99.9),(-153.3,101.93),(-150.46,102.19),(-150.68,104.12),(-144.17,104.77),(-144.39,106.7),(-138.1,107.9),(-135.9,108.1),(-128.6,108.35),(-128.4,106.8),(-125.04,106.4),(-122.9,106.6),(-118.15,107.0),(-114.70,73.0),(-114.05,66.35),(-113.7,63.2),(-118.2,62.6),(-117.0,52.2),(-120.0,51.9),(-121.0,61.0),(-122.0,60.9),(-122.4,60.4),(-122.1,58.0),(-121.3,51.2),(-122.7,49.4),(-123.4,49.3),(-128.3,48.8),(-127.8,44.5),(-137.5,43.4),(-149.2,42.0),(-149.6,47.7),(-139.3,49.0),(-139.4,50.2),(-140.2,50.1),(-140.4,52.0),(-143.2,51.7),(-144.7,66.1),(-145.0,69.6),(-145.6,74.9),(-146.3,75.5),(-153.7,74.7),(-155.2,87.2)])
SREG=PAIDK.intersection(box(-160,40,-110,104))                                     # 7차에서 넓힌 곳
# JR 쪽으로 내려가는 계단과 지하 통로(2016-12 사진 한 곳). 바닥 -2.40m는 계단 단 수와 올려본 각도로 계산
PZ=-2.40;PE=np.array([.995,.0994]);PN=np.array([-.0994,.995]);PO=np.array([-114.35,69.6]);pq=lambda a,b,c,d:Polygon([PO+PE*a+PN*c,PO+PE*b+PN*c,PO+PE*b+PN*d,PO+PE*a+PN*d])
PST=pq(-.05,5.45,-3.3,3.3);PASS=pq(5.40,39.75,-3.3,3.3);PSE=pq(39.70,44.20,-3.3,3.3);QREG=unary_union([PST,PASS,PSE])     # PSE: 통로 동쪽 끝에서 JR 중앙 서쪽 홀로 오르는 계단
# 낮은 천장(3.10m): 구멍 위, 서쪽 끝, 동쪽 통로
ZL=3.10;EW=[np.array(p) for p in((-122.95,106.6),(-121.40,91.0),(-119.60,74.1),(-118.65,65.2))]
LOWZ=unary_union([kr(-9.8,14.2,-5.9,-19.7),kr(-22,-9.8,-13.5,-19.7),kr(-22,-10.5,-19.6,-28),Polygon(EW+[np.array((-118.2,62.7)),np.array((-112,62.)),np.array((-117,107.5))]),box(-122.6,51,-112,65.2).intersection(PAIDK.buffer(.1)),box(-150,40,-122,47.2)]).buffer(.02).buffer(-.02).intersection(PAIDK)
KFLOOR=unary_union([K1,K2,PAIDK]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
KREG=unary_union([KFLOOR,STA,STB,RAMP]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
PLS=PLS.difference(KREG.buffer(.01));PLS=max(polys(PLS),key=lambda q:q.area)
_n=np.array([-.4543,.8909]);S1,S2=np.array([-147.23,137.01]),np.array([-131.17,145.2]);CANW=.95      # 계단 앞 0.95m까지는 게이오 쪽 높은 천장(사진)
CANOPY=Polygon([S1,S2,S2+_n*CANW,S1+_n*CANW]).buffer(.02)
PLB=(-164.6,130.5,-116.,Y0+.05)
KSKIP=[(q.centroid.x,q.centroid.y) for q in(STB,STE,RAMP,_find('B021',-139,140.7),_find('B021',-158.2,106.4),_find('B021',-124.2,135.5))]
