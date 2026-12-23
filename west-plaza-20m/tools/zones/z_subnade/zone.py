# 신주쿠 지하상가(마루노우치선 동서 통로의 동쪽 끝, 계단 광장, 남북 통로, 동서로 긴 상가)
# 평면(통로, 가게 칸, 계단, 기둥, 승강기)은 국토교통성 실내지도 B2(확인). 높이와 재질은 스트리트뷰 2020-12의 각도 계산과 눈대중. 가게의 업종은 지어낸 배치
exec(open(os.path.join(ZDIR,'zsn_util.py')).read())
ZA=_tx('zm_tex2',os.path.join(ZDIR,'../z_marunouchi/tex.py')).ZA
ZU,ZUC=-2.10,.63;NF=(12,14);NS=sum(NF);ZS=-6.42;HC=3.05;ZSC=ZS+HC;OP=2.50                 # 통로 바닥·천장(앞 구역과 같음), 계단 12단+14단 x .166(추정), 계단 아래 바닥(계산, PLATEAU), 천장 높이와 가게 앞 높이(계산)
# 상가 바닥은 한 높이로 지은 뒤 depth.py가 PLATEAU 지하 모형의 높이대로 내린다: 계단 아래 -6.42, 큰 상가 -7.34, 서쪽 -8.33
rs_=np.random.default_rng(2020);SP=[(c,[Polygon(r).buffer(0) for r in ps],ps) for c,ps in load('Space','B2') if len(ps[0])>3]
_b=max((s for s in SP if s[0]=='B019' and s[1][0].contains(Point(154,325))),key=lambda s:s[1][0].area);ISL=[p for p in _b[1][1:]]
opn=lambda g,d:g.buffer(-d,join_style=2).buffer(d,join_style=2)
FIX=[Polygon(ps[0]).buffer(0) for _,ps in load('Fixture','B2') if len(ps[0])>3]
WALKS=_b[1][0].difference(unary_union(ISL))
WALKS=max(polys(opn(WALKS,.6)),key=lambda q:q.area)
COLS_=[f for f in FIX if WALKS.buffer(-.05).contains(f)];WALKS=WALKS.difference(unary_union(COLS_))
# ---------- 계단 광장과 동서 통로의 동쪽 끝(바닥 -2.10)
_pl=next(s for s in SP if s[0]=='B019' and s[1][0].contains(Point(138,290)) and s[1][0].area>200)[1][0];_pr=next(s for s in SP if s[0]=='B019' and s[1][0].contains(Point(100,288)) and s[1][0].area>1000)
EA,EB=np.array([94.68,287.09]),np.array([96.26,300.37]);_d=EB-EA
_east=Polygon([EA-_d*2,EB+_d*3,(200,340),(200,240)]);_b12=next(s for s in SP if s[0]=='B019' and s[1][0].contains(Point(112,328)))[1][0]
PL=unary_union([g.buffer(.02,join_style=2) for g in(_pr[1][0].difference(unary_union(_pr[1][1:])).intersection(_east),_pl,_b12)]).buffer(-.02,join_style=2)
PL=max(polys(opn(PL,.6)),key=lambda q:q.area);COLP=[f for f in FIX if PL.buffer(-.02).contains(f)];COLR=[f for f in COLP if len(f.exterior.coords)>9 and f.minimum_rotated_rectangle.area/f.area>1.2]
COLQ=[f for f in COLP if f not in COLR];PL=PL.difference(unary_union(COLQ))
# ---------- 두 바닥을 잇는 넓은 계단. SF: x 서→동, y 내려가는 쪽
T0,T1,B1_,B0_=np.array([134.4,297.1]),np.array([141.8,293.6]),np.array([144.2,298.4]),np.array([136.8,302.0])
_s=next(s for s in SP if s[0]=='B021' and s[1][0].contains(Point(139,298)))[2][0];_s=_s[:4];T0,B0_,B1_,T1=_s
TD,LD=.30,1.25;_u=(B0_+B1_-T0-T1)/2;_l=np.hypot(*_u);_u/=_l;_k=(TD*(NS-2)+LD-_l)/2;T0,T1,B0_,B1_=T0-_u*_k,T1-_u*_k,B0_+_u*_k,B1_+_u*_k      # 디딤판 .30, 계단참 1.25(PLATEAU). 실내지도의 5.41m로는 이 깊이를 내려갈 수 없어 위아래로 같은 만큼 늘임
dn=(B0_+B1_-T0-T1)/2;SL=np.hypot(*dn);SF=PR.Fr(B,(T0+T1)/2,-dn/SL,ZU);SW=np.hypot(*(T1-T0))/2;PS=lambda x,y,z:SF.p((x,y,z))
sfc=lambda p:np.array([(np.array(p)-SF.o[:2])@SF.ex[:2],(np.array(p)-SF.o[:2])@SF.ey[:2]])
ESC=[np.array([sfc(p) for p in s[2][0][:4]]) for s in SP if s[0]=='B023' and 130<s[2][0][:,0].mean()<148 and s[2][0][:,1].mean()<305];ESC=sorted(((e[:,0].min(),e[:,0].max(),e[:,1].min(),e[:,1].max()) for e in ESC))
XL,XR=ESC[0][0]-.02,ESC[1][1]+.02;SE=max(e[3] for e in ESC);DZ=ZS-ZU;RS_=-DZ/NS;YR=[TD*i for i in range(NF[0])]+[TD*(NF[0]-1)+LD+TD*i for i in range(NF[1])]      # YR: 단마다 앞 모서리의 자리
KY=[0,TD*(NF[0]-1),TD*(NF[0]-1)+LD,SL];KZ=[0,-NF[0]*RS_,-NF[0]*RS_,DZ];zz=lambda y:np.interp(y,KY,KZ)      # 계단의 기울기(계단참은 평평)
spoly=lambda x0,x1,y0,y1:Polygon([PS(x,y,0)[:2] for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
STP=spoly(-SW,SW,-.01,SL+.01);DIV=spoly(-.95,.95,.55,SL+.95);STRIP=spoly(XL,XR,-.02,SE)
WALKS=WALKS.difference(DIV).difference(STP)
WALKS=max(polys(WALKS.difference(spoly(XL-.3,-SW,-1,SE)).difference(spoly(SW,XR+.3,-1,SE))),key=lambda q:q.area)
PL=max(polys(PL.difference(STRIP)),key=lambda q:q.area);STW=STP.difference(DIV)
print('계단 폭',round(SW*2,2),'길이',round(SL,2),'에스컬레이터',np.round(ESC,2).tolist(),'상가 통로',round(WALKS.area),'통로',round(PL.area),'기둥',len(COLS_),len(COLR),len(COLQ))
# ---------- 바닥과 천장
E1=np.array([.9622,-.2723]);E2=np.array([.9484,-.3170]);E3=np.array([.4310,.9023])
PASSR=Polygon([(100,280),(152,280),(196,372),(183,388),(170,383),(140,320)]);EASTR=Polygon([(219.5,440),(300,440),(300,350),(204.,350),(212.,386)])
REG=[(WALKS.difference(PASSR).difference(EASTR),(8.,455.),E1),(WALKS.intersection(EASTR),(219.,405.),E2),(WALKS.intersection(PASSR),(143.,303.),E3)]
ACC=[]                                                                                    # 짙은 판과 회색 띠
for r_,o,e in REG:
    n=np.array([-e[1],e[0]]);ed=r_.difference(WALKS.buffer(-.24,join_style=2));rflat('zsn_dark',ed,ZS,True,o,e,.16,2.,True);rflat('zsn_floor',r_.difference(ed),ZS,True,o,e,.12,5.,True)
    c=r_.difference(STRIP);ri=c.intersection(WALKS.buffer(-1.55,join_style=2));rflat('zsn_ceil',ri,ZSC,False,o,e,.15,3.);rflat('zsn_ceilr',c.difference(ri),ZSC,False,o,e,.15,2.4)
PLA=PL.intersection(Polygon([(118,293.6),(128,302),(152,302),(151.5,277.6)]));e_=np.array([.9035,-.4286]);PRO=PL.difference(PLA)
rflat('zsn_plaza',PLA.difference(PLA.buffer(-1.3)),ZU,True,(134,297),e_,.12,5.,True);k_=PLA.buffer(-1.3)
STR=unary_union([spoly(-12+i*2.5,-10.75+i*2.5,-20,2) for i in range(12)]);rflat('zsn_plaza',k_.intersection(STR),ZU,True,(134,297),e_,.12,5.,True);rflat('zsn_plazac',k_.difference(STR),ZU,True,(134,297),e_,.12,5.,True)
rflat('zmu_floor',PRO,ZU,True,(96.,293.),e_,.12,5.02,True);rflat('zmu_ceil',PRO,ZUC,False,(96.,293.),e_,.15,2.8);rflat('zsn_ceilp',PLA,ZUC,False,(134,297),e_,.15,3.)
exec(open(os.path.join(ZDIR,'shops.py')).read())
exec(open(os.path.join(ZDIR,'dress.py')).read())
exec(open(os.path.join(ZDIR,'depth.py')).read())
