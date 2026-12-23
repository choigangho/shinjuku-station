# 건물선 동쪽의 구역 나누기(추정: 2016년 사진 6곳의 방위와 내려본 각도로 계산, 오차 약 0.7m. 외곽선은 실내지도)
ZV,ZI,ZJ,ZB=5.0,2.95,2.90,3.10           # 높은 홀, 조개 천장, 개찰구 천장, 전광판 띠 아래
_u=np.array([.1816,1])/np.hypot(.1816,1);_e=np.array([_u[1],-_u[0]])
P0=np.array([-108.8,193.4]);PG=8.0        # 유리 기둥 네 개: 첫 기둥은 비교 사진, 간격 8m는 사진에서 계산
hallv=lambda v:np.c_[(v-P0)@_e,-(v-P0)@_u]
HM=('odfloor','cobble','jrfloor','jrdark','pinkfloor','terr')
WX=lambda y:-99.64+(y-203.65)*.1816;EX=lambda y:-91.75+(y-202.09)*.1816   # 찻집 바닥판 서쪽·동쪽 끝(매표소 벽의 연장)
mezz=Polygon([(WX(177),177),(EX(177),177),(EX(203),203),(WX(204.5),204.5)])
BL=[(-82.6,236.),(-83.4,202.8),(-81.0,202.6),(-81.3,195.3),(-85.1,175.),(-86.4,Y0)]   # 전광판 띠: 높은 홀의 동쪽 끝
lowE=Polygon([(X1,Y1)]+BL+[(X1,Y0)]).intersection(hall)
lowN=Polygon([(-120,217+35*.1816),(-50,217-35*.1816),(-50,240),(-120,240)]).intersection(hall)
JW=[(-77.4,177.),(-76.6,190.),(-75.6,201.5)]                                # 조개 천장과 개찰구 평천장의 경계
jrc=Polygon([(X1,Y0)]+[(JW[0][0],Y0)]+JW+[(-75.4,206.8),(X1,206.8)]).intersection(hall)
low=unary_union([lowE,lowN,mezz.intersection(hall)]);ZS,ZP=3.20,2.75                          # 남쪽 홀, 백화점 통로 천장(추정)
passg=Polygon([(-114,183.33),(-113.2,183.45),(-109.95,184.01),(-104.95,183.05),(-100.2,182.06),(-95.9,181.71),(-87.7,180.24),(-91.2,Y0),(-91.2,Y0-2),(-112,Y0-2)]).intersection(hall).difference(Polygon([(-95.95,182.4),(-91.3,181.6),(-92.6,175.4),(-97.2,176.2)]));zoneS=SOUTH.intersection(box(-200,0,0,Y0))
hallN=hall.difference(zoneS).difference(passg);low=low.difference(zoneS).difference(passg);lowE,lowN,jrc=[g.intersection(hallN) for g in(lowE,lowN,jrc)];zoneV=hallN.difference(low);zoneI=low.difference(jrc)
# 발매기 뒤쪽과 남쪽 벽: 실내지도는 걷는 곳으로 되어 있으나 사진에서 벽과 발매기로 확인
MN0,MN1=np.array([-77.7,204.0]),np.array([-75.6,218.0])                       # 북쪽 발매기 줄의 앞면
blockN=Polygon([MN0,(-78.4,203.9),(-78.2,201.6),(-72.1,200.4),(-71.4,202.6),(X1+1,204.6),(X1+1,Y1),(-70.5,Y1),(-71.1,222),(-75.4,222.6),MN1])
MS0,MS1=np.array([-81.0,179.3]),np.array([-84.1,167.9])
blockS=Polygon([MS0,(-66.5,176.9),(X1+1,178.2),(X1+1,161.),(-84.6,161.),(-85.4,161.5),MS1])
stairE=Polygon([(-60.15,176.5),(-60.15,188.5),(X1+1,188.5),(X1+1,176.5)])      # 승강장 계단 옆의 안쪽 벽
SBO,SBD=np.array([-62.2,172.8]),np.array([.03,.9995]);SBE=np.array([-.9995,.03])      # 15·16번선 계단(승강장 구역 z_jrp15의 B): 위 끝, 내려가는 방향, 서쪽
sbp=lambda a,b:SBO+SBD*a+SBE*b
SBH=Polygon([sbp(4,-1.70),sbp(10.08,-1.70),sbp(10.08,1.68),sbp(4,1.68)]);SBW=Polygon([sbp(4,1.68),sbp(10.08,1.68),sbp(10.08,1.84),sbp(4,1.84)])      # 계단 자리(천장을 비움)와 서쪽 벽
CA=np.array([-83.3,203.2]);CC=np.array([-78.1,188.8]);CJ=np.array([-74.1,189.2])      # 콘크리트 기둥, 지도 기둥, 초록 표지 기둥
lowE,lowN,jrc,zoneI,low=[g.difference(blockN).difference(blockS).difference(SBH) for g in(lowE,lowN,jrc,zoneI,low)]
PAID=box(-110,80,-70,97.2)              # 개찰구 안쪽: 실내지도에 바닥이 없어 막히므로 열어 둠
ESO=np.array([-95.05,121.7]);ESD=np.array([.099,-.995]);ESX=np.array([-.995,-.099])      # 식품 매장으로 내려가는 에스컬레이터: 사진의 방위로 계산
esr=lambda y0,y1,w:Polygon([ESO+ESX*sx*w+ESD*y for sx,y in((-1,y0),(1,y0),(1,y1),(-1,y1))])
ESH=esr(.42,7.0,1.70);ESB=esr(-.4,8.2,2.2);solid[:]=[(q_,c_) for q,c_ in solid for q_ in polys(q.difference(ESB))]
for q in(blockN,blockS,stairE,SBW):solid.append((q.intersection(WORLD),'void'))
# 바닥: 동심원 타일, 개찰구의 흰 타일과 검은 띠, 남쪽 분홍 타일, 누런 테라초 길
jrf=Polygon([(-79.6,178.),(-78.3,190.),(-74.6,202.),(X1,206),(X1,Y0),(-79.6,Y0)]).intersection(hall)
pink=Polygon([(-110,184.2),(-79.4,178.6),(-79.4,Y0),(-110,Y0)]).intersection(hall).difference(jrf)
path=Polygon([(bl(190.6),190.6),(-79.0,184.4),(-79.3,181.6),(bl(187.7),187.7)]).intersection(hall).difference(jrf).difference(pink)
dk=[]
for k in range(3):a=-77.9+k*1.9;dk.append(Polygon([(a-.45,178.),(a+.45,178.),(a+3.1+.45,201),(a+3.1-.45,201)]))
dk=unary_union(dk).intersection(jrf).intersection(Polygon([(-80,177),(-73.6,177),(-73.6,202),(-80,202)]))
HALLF=[('cobble',hall.difference(unary_union([jrf,pink,path,zoneS])),PG),('odfloor',zoneS.difference(ESH),8.4),('jrfloor',jrf.difference(dk),4.8),('jrdark',dk,4.8),('pinkfloor',pink,4.8),('terr',path,2.4)]
