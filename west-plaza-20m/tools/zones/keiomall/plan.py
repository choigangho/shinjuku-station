# ---------- 평면(확인: 실내지도 외곽선. 잘라 낸 선은 '추정'이나 '이음'으로 적음)
MALL0=space(-161.5,-20)                                                   # 상가 복도
NOOK=space(-170,-48.5);EXW=space(-181.5,-5.9)                             # 남서쪽 곁방, 서쪽 출구 통로
HALL0=space(-155,-95);CROSS0=space(-170,41.5);PASS0=space(-171,55)
LS=[(-163.6,-87.6),(-157.6,-84.9),(-152.0,-80.7),(-146.0,-78.1),(-139.2,-75.0)]     # 상가 바닥과 홀 바닥의 경계(계산: 공개 사진의 기둥과 바닥 선)
SH=Polygon([(-144.42,-75.35),(-140.79,-73.19),(-139.53,-73.04),(-139.37,-74.35),(-139.52,-74.37),(-139.41,-75.33),(-138.4,-75.21),(-138.14,-74.51),(-129.25,-79.2),(-126.28,-84.93),(-126.53,-85.01),(-129.63,-95.6),(-142.25,-99.79),(-141.8,-101.7),(-152.8,-105.2),(-153.2,-106.5),(-155.8,-113.3),(-162.41,-115.72),(-159.71,-122.71),(-160.29,-122.98),(-157.47,-130.18),(-166.44,-133.14),(-166.79,-132.36),(-169.89,-126.15),(-171.4,-123.13),(-172.9,-123.82),(-176.5,-115.95),(-168.17,-112.41),(-168.81,-110.8),(-170.47,-111.05),(-171.0,-111.3),(-173.5,-105.6),(-169.17,-103.84),(-168.67,-102.87),(-167.46,-102.78),(-167.74,-99.89),(-168.42,-93.69),(-165.45,-93.35),(-165.39,-93.8),(-165.09,-93.76),(-165.21,-92.71),(-163.8,-92.54),(-163.92,-91.53),(-165.33,-91.7),(-165.49,-90.34),(-165.76,-88.02),(-165.84,-87.86),(-164.34,-87.0),(-164.23,-87.18),(-163.18,-86.54),(-163.21,-86.49),(-157.88,-83.37),(-153.23,-72.45)]).buffer(0)
PS=SH.intersection(Polygon(LS+[(-139.2,-70),(-165,-70)]));PS=max(polys(PS),key=lambda g:g.area);HS=max(polys(SH.difference(PS).buffer(-.02,join_style=2).buffer(.02,join_style=2)),key=lambda g:g.area)
jn=lambda *g:unary_union([q.buffer(.015,join_style=2) for q in g]).buffer(-.015,join_style=2)
MALL=jn(MALL0,NOOK,EXW,PS)
CRX=-149.35                                                               # 이음: 7차 모형의 백화점 쪽 홀이 시작되는 선
CROSS=max(polys(CROSS0.intersection(box(-195,30,CRX,60))),key=lambda g:g.area)
PASS=max(polys(PASS0.intersection(Polygon([(-164,40),(-164,93),(-178.4,93),(-178.4,40)]))),key=lambda g:g.area)     # 서쪽 가지는 x -178.4에서 막음(추정)
PLZ=Polygon([(-164.2,150.),(-175.,150.),(-175.,134.4),(-172.7,130.67),(-171.9,112.14),(-178.78,98.59),(-178.5,91.33),(-176.06,91.23),(-170.06,91.49),(-163.94,91.74),(-163.92,91.53),(-161.15,91.81),(-161.18,92.16),(-160.45,92.2),(-161.18,93.24),(-162.01,100.95),(-161.0,103.22),(-158.22,103.51),(-158.83,109.16),(-161.56,108.87),(-163.01,110.9),(-163.76,118.06),(-162.75,120.33),(-160.68,120.52),(-160.82,122.24),(-162.89,122.),(-163.81,130.83),(-164.2,130.8)]).buffer(0)
HCOL=[(-163.0,-100.1),(-145.2,-85.5),(-158.7,-107.0),(-130.9,-88.6),(-164.8,-124.6),(-132.,-80.5),(-149.8,-95.3),(-156.2,-97.7),(-151.0,-87.5),(-138.,-83.0),(-136.7,-90.6),(-144.,-93.2),(-157.6,-89.7)]     # 홀 기둥 가운데(확인: 실내지도), 지름 1.87m(확인: 도면 숫자)
REG=dict(mall=MALL,hall=HS,cross=CROSS,pas=PASS,plz=PLZ)
# 벽을 세우지 않는 곳: 가게 앞면(가게 쪽에서 세움), 계단 입구, 이음
FR=dict(w1d=((-163.21,-86.49),(-157.88,-83.37)),w1=((-157.88,-83.37),(-158.44,-78.58)),w2=((-158.44,-78.58),(-159.67,-68.1)),w3=((-159.67,-68.1),(-160.65,-59.74)),w4=((-160.65,-59.74),(-161.77,-50.21)),w5=((-162.47,-44.17),(-163.47,-35.7)),w6=((-163.47,-35.7),(-164.48,-27.09)),w7=((-164.48,-27.09),(-165.49,-18.42)),w8=((-165.49,-18.42),(-166.97,-5.77)),
 w9=((-168.32,5.26),(-168.99,11.)),w10=((-168.99,11.),(-169.72,17.25)),w11=((-169.72,17.25),(-170.18,21.13)),w12=((-170.18,21.13),(-171.06,28.64)),w13=((-171.06,28.64),(-171.93,36.09)),
 e1=((-154.8,-59.1),(-153.23,-72.45)),e1d=((-153.23,-72.45),(-144.42,-75.35)),e2=((-155.7,-51.39),(-154.8,-59.1)),e3=((-156.74,-42.57),(-155.7,-51.39)),e5=((-162.83,9.48),(-161.97,2.07)),e6=((-163.36,13.96),(-162.83,9.48)),e7=((-163.83,17.94),(-163.36,13.96)),e8=((-164.28,21.82),(-163.83,17.94)),e9=((-164.44,29.31),(-163.65,22.51)),e10=((-165.45,37.88),(-164.44,29.31)))
STR=dict(s33=((-155.33,6.1),(-154.03,3.28)),s161=((-178.54,-3.86),(-175.31,-3.48)),s96=((-174.24,-45.34),(-171.26,-44.99)),s3=((-170.5,-51.54),(-173.47,-51.89)),s189=((-168.42,-93.69),(-165.45,-93.35)),s164=((-159.32,46.64),(-156.6,46.97)),s127=((-155.79,39.62),(-158.77,39.27)),s173=((-179.81,36.65),(-183.24,36.25)),s209=((-184.7,44.35),(-181.77,44.7)),s128=((-161.15,91.81),(-163.92,91.53)))
STR['s189']=((-165.45,-93.35),(-165.49,-90.34))
S168=[(-138.14,-74.51),(-129.25,-79.2),(-126.28,-84.93)];S168T=[(-137.09,-71.63),(-126.82,-76.87),(-123.15,-83.91)]
GATE=dict(oedo=((-171.0,-111.3),(-173.5,-105.6)),shin1=((-141.8,-101.7),(-152.8,-105.2)),shin2=((-153.2,-106.5),(-155.8,-113.3)),shinc=((-152.8,-105.2),(-153.2,-106.5)),annex=((-172.9,-123.82),(-176.5,-115.95)),lum=((-157.47,-130.18),(-166.44,-133.14)),keio=((CRX,41.0),(CRX,49.0)),plaza=((-164.2,130.8),(-164.2,150.)),plzn=((-164.2,150.),(-175.,150.)),plzw=((-175.,150.),(-175.,134.4)),pw=((-178.4,60.),(-178.4,73.)))
OPEN=[LineString(l) for d in(FR,STR,GATE) for l in d.values()]+[LineString(S168),LineString([(-175.,134.4),(-172.7,130.67),(-171.9,112.14),(-178.78,98.59)])]
WMAT=dict(mall=('zk_tile',3.0,1.6),hall=('panelw',2.97,2.),cross=('zk_tile',3.0,1.6),pas=('zk_tile',3.0,1.6),plz=('walltile',2.9,2.))
WSEG=[]
for nm,G_ in REG.items():
    r=np.array(orient(G_).exterior.coords);oth=[g.buffer(.06) for k,g in REG.items() if k!=nm]
    for a,b in zip(r,r[1:]):
        if np.hypot(*(b-a))<.02:continue
        L=LineString([b,a]).difference(unary_union([o.buffer(.07,cap_style=2) for o in OPEN]+oth))
        for l in getattr(L,'geoms',[L]):
            if l.is_empty or l.length<.012:continue
            p,q=np.array(l.coords[0]),np.array(l.coords[-1]);d=(q-p)/l.length
            p=p-d*(.08 if np.hypot(*(p-b))>.01 else 0);q=q+d*(.08 if np.hypot(*(q-a))>.01 else 0)
            m,h,um=WMAT[nm];WSEG.append((nm,p,q));wq(m,p,q,-.02,h+.02,uvm=um)
            if nm in('hall','plz') and l.length>.4:
                F,L_=seg(p,q);F.box('steel' if nm=='hall' else 'granite',-L_/2,L_/2,-.012,0,0,.10,'yZ',res=.12)
            if nm in('mall','cross','pas') and l.length>3.2:                # 타일 벽의 세로 줄눈 쇠
                n=int(l.length/2.8)
                for i in range(1,n):
                    c=p+(q-p)*i/n;F,_=seg(c-d*.1,c+d*.1);F.box('zk_white',-.035,.035,-.012,0,0,3.0,'xXy')
# ---------- 바닥
M0=TW(box(-60,-9,40,37.4));MSL=TW(box(-60,-43,40,-9));MS=TW(box(-60,-120,40,-43))
inner=jn(MALL,TW(box(-3.6,34,2.0,46))).buffer(-.55,join_style=2)
stripe=lambda u0,u1,t0=-95,t1=60:TW(box(u0,t0,u1,t1))
cor=stripe(-3.75,2.6);C5=.395;UC=-.9-2.5*C5
PINK=inner.intersection(unary_union([stripe(-2.30,.52,-78,60),stripe(-40,-3.70).difference(NOOK.buffer(.8))]))
sq=[]
for i in range(-200,95):
    t=i*C5
    if t<-76.5 or t>36.8:continue
    pan=(i%21)<14 if t<-9 else True                                       # 남쪽은 사진의 끊긴 무늬(계산), 북쪽은 이어진 무늬(계산)
    if pan:sq+=[box(UC+j*C5,t,UC+(j+1)*C5,t+C5) for j in range(5) if (i+j)%2==0]
DARK=TW(unary_union(sq)).intersection(PINK)
WBAND=TW(unary_union([box(UC-1,i*C5,.52,(i+1.2)*C5) for i in range(-190,-23) if i%21==17])).intersection(PINK).difference(DARK) # 무늬 사이 흰 줄
MOUTH=MALL.intersection(LineString(LS).buffer(1.0));DIAG=Polygon([(-152.6,-73.9),(-150.2,-76.6),(-144.9,-76.3),(-146.6,-75.0)])      # 경계의 흰 띠, 동쪽 가게 앞 흰 마름모(계산: 공개 사진)
WHT=unary_union([inner.difference(PINK),WBAND,MOUTH,DIAG]).difference(DARK.difference(unary_union([MOUTH,DIAG])))
SOUTHB=MALL.intersection(TW(box(-60,-120,40,-76))).difference(unary_union([MOUTH,DIAG]))
PINK=unary_union([PINK.difference(WHT).difference(DARK),SOUTHB.buffer(-.5,join_style=2)]).difference(unary_union([MOUTH,DIAG]));DARK=DARK.difference(unary_union([MOUTH,DIAG]));WHT=WHT.difference(PINK)
BRN=MALL.difference(unary_union([PINK,WHT,DARK]))
for piece,sfx,(t0,t1) in((M0,'n',(-9,41)),(MSL,'s',(-43,-9)),(MS,'',(-92,-43))):
    g=MALL.intersection(piece);b=affine_transform(g,[UE[0],UE[1],UN[0],UN[1],-O0@UE,-O0@UN]).bounds;f=Pl(b[0]-.05,b[2]+.05,min(t0,b[1]) if sfx!='s' else t0,max(t1,b[3]) if sfx=='n' else t1,True,.05)
    for m,P in(('pink',PINK),('dark',DARK),('wht',WHT),('brown',BRN)):f.put('zk_'+m+sfx,P.intersection(piece),4*C5,(UC,0),True)
b=HS.bounds;fh=Flat(ZS_,True,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.06);fh.put('zk_hall',HS,1.6,True)
b=CROSS.bounds;fc_=Flat(ZN,True,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.06);c1=CROSS.buffer(-.5,join_style=2);fc_.put('zk_brownn',CROSS.difference(c1),1.6,True);c2=CROSS.buffer(-1.7,join_style=2);fc_.put('zk_whtn',c1.difference(c2),1.6,True);fc_.put('zk_pinkn',c2,1.6,True)
MN=MALL.intersection(TW(box(-60,37.4,40,45)))                             # 상가와 횡단 통로가 만나는 문턱
if not MN.is_empty and MN.area>.02:fm=Flat(ZN,True,tuple(np.array(MN.bounds)+[-.1,-.1,.1,.1]),.08);fm.put('zk_brownn',MN,1.6,True)
for t0,t1,sf in((40,52,'n'),(52,88,'s'),(88,94,'z')):
    g=PASS.intersection(TW(box(-60,t0,40,t1)));b=affine_transform(g,[UE[0],UE[1],UN[0],UN[1],-O0@UE,-O0@UN]).bounds;f=Pl(b[0]-.05,b[2]+.05,t0,t1,True,.06);g1=g.intersection(PASS.buffer(-.55,join_style=2).union(TW(box(-60,38,40,46)).union(TW(box(-60,86,40,95))).intersection(PASS.buffer(-.01))))
    if sf=='z':sf='s'
    f.put('zk_brown'+sf,g.difference(g1),1.58,(0,0),True);f.put('zk_wht'+sf,g1,1.58,(0,0),True)
b=PLZ.bounds;fp_=Flat(0.,True,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.09)
_v0=Flat.put
def plzput(poly):
    for p in polys(poly):
        v,f=tri(p);x0,y0,x1,y1=fp_.b;B.addfix('zk_plz',np.c_[v,np.zeros(len(v))],np.tile([0,0,1.],(len(v),1)),np.c_[(v[:,1]-CAM[1]-.39)/(5*.665),(v[:,0]-CAM[0]-.05)/(6*.52)],f,B.cuv(fp_.ch,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0)),True)
plzput(PLZ)
slope_col()
# ---------- 천장
holesC=[];BAY=8.3                                                         # 천장 틀 한 칸 8.3m(계산: 사진)
def ring(P,zs,mats,dz0):
    """천장 구멍 둘레: zs는 (안쪽으로 들어간 거리, 천장에서 올라간 높이)"""
    r0=P;z0=dz0
    for (ins,h),m in zip(zs,mats):
        r1=r0.buffer(-ins,join_style=2) if ins else r0
        a=np.array(orient(r0).exterior.coords);
        for p,q in zip(a,a[1:]):                                          # 옆면(안쪽을 본다)
            o=np.array([*q,zf(q)+CH+z0]);d=np.array([*(p-q),zf(p)-zf(q)]);B.quad(m,o,d,(0,0,h-z0),.12,1.)
        if ins:PLC[1].put(m,TW_(r0).difference(TW_(r1)),1.6,dz=h)
        r0,z0=r1,h
    return r0,z0
TW_=lambda g:g
cof=[]                                                                    # (구멍, 종류)
def octo(u0,u1,t0,t1,c):return TW(Polygon([(u0+c,t0),(u1-c,t0),(u1,t0+c),(u1,t1-c),(u1-c,t1),(u0+c,t1),(u0,t1-c),(u0,t0+c)]))
lou=[]                                                                    # 천장등 자리 (u,t)
for t0 in np.arange(-75.,-9.,BAY):cof.append((octo(-2.72,1.38,t0+1.7,t0+6.6,.45),'m'))
for t0 in(-4.6,1.0,6.6,12.2):cof.append((octo(-2.55,1.15,t0,t0+3.7,.35),'l'))        # 북쪽의 빛나는 우물천장(모양 확인, 자리 추정)
cof.append((octo(3.6,6.6,-1.6,1.4,.35),'l'))
for t0 in(17.6,25.9):cof.append((octo(-2.72,1.38,t0+1.7,t0+6.6,.45),'m'))
cove=MALL.intersection(LineString(LS).parallel_offset(1.35,'left').buffer(.28,cap_style=2)).intersection(Polygon([(-162.0,-84.6),(-140.5,-73.9),(-140.5,-70),(-170,-70)])).buffer(0);cove=max(polys(cove),key=lambda g:g.area)
for piece,t0,t1 in((M0,-9,41),(MSL,-43,-9),(MS,-92,-43)):
    g=MALL.intersection(piece) if piece is not M0 else MALL.intersection(TW(box(-60,-9,40,45)));b=affine_transform(g,[UE[0],UE[1],UN[0],UN[1],-O0@UE,-O0@UN]).bounds
    PLC=(None,Pl(b[0]-.05,b[2]+.05,min(t0,b[1]) if t0!=-43 else t0,max(t1,b[3]) if t0==-9 else t1,False,.10,CH))
    hs=[(P,k) for P,k in cof if t0<=ut(P.centroid.coords[0])[1]<t1]
    PLC[1].put('zk_ceil',g.difference(unary_union([P for P,_ in hs]+[cove])),1.6)
    for P,k in hs:
        if k=='m':
            r,z=ring(P,[(.0,.07),(.16,.07),(.0,.14),(.10,.14),(.0,.17)],['zk_mold','zk_mold','zk_mold','zk_mold','zk_ceil'],0.);PLC[1].put('zk_ceil',r,1.6,dz=z)
        else:
            r,z=ring(P,[(.0,.10),(-.22,.10),(.0,.42)],['zk_ceil','zk_ceil','zk_cove'],0.) if 0 else ring(P,[(.0,.12),(.10,.12),(.0,.40)],['zk_mold','zk_ceil','zk_cove'],0.);PLC[1].put('zk_ceil',r,1.6,dz=z)
            c=P.centroid.coords[0];zc_=zf(c)+CH
            for du in(-1.1,1.1):
                for dt in(-1.1,1.1):lamp(np.array(c)+du*UE+dt*UN,zc_-.03,8)
    if t0==-92:
        a=np.array(orient(cove).exterior.coords)
        for p,q in zip(a,a[1:]):
            if np.hypot(*(p-q))>.02:B.quad('zk_cove',(*q,ZS_+CH),(*(p-q),0),(0,0,.3),.12)
        PLC[1].put('zk_ceil',cove,1.6,dz=.3)
        for c in[cove.exterior.interpolate(s) for s in np.arange(.8,cove.exterior.length/2,1.6)]:lamp((c.x,c.y),ZS_+CH-.04,8)
b=HS.bounds;gh=Flat(ZS_+CHH,False,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.09);gh.put('zk_hceil',HS,4.8)
b=CROSS.bounds;gc=Flat(ZN+CH,False,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.10);gc.put('zk_ceil',CROSS,1.6)
for t0,t1 in((40,52),(52,88),(88,94)):
    g=PASS.intersection(TW(box(-60,t0,40,t1)));b=affine_transform(g,[UE[0],UE[1],UN[0],UN[1],-O0@UE,-O0@UN]).bounds;f=Pl(b[0]-.05,b[2]+.05,t0,t1,False,.10,CH);f.put('zk_ceil',g,1.6)
b=PLZ.bounds;gp=Flat(H,False,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.12);gp.put('ceil',PLZ,4.6)
_l=PLZ.intersection(PASS.buffer(.3));F,L=seg((-176.06,91.23),(-170.06,91.49));F.box('zk_white',-L/2,L/2,-.02,.02,2.88,3.1,'yz',res=.12)
# 천장등
def disc(m,p,z,r,n=20):
    a=np.linspace(0,2*np.pi,n+1)[:-1];B.addfix(m,[(*p,z)]+[(p[0]+r*np.cos(q),p[1]+r*np.sin(q),z) for q in a],np.tile([0,0,-1.],(n+1,1)),np.zeros((n+1,2)),[[0,i+1,(i+1)%n+1] for i in range(n)])
def downl(p,z,r=.13,k=8,m='tube'):
    B.lathe('steel',*p,[(r,z),(r,z-.012),(r-.025,z-.014),(r-.027,z-.004)],24);disc(m,p,z-.006,r-.026);lamp(p,z-.03,k)
def louver(p,z,k=8,w=.325,ang=None):
    F=PR.Fr(B,p,-UN,z);F.box('zk_white',-w-.025,w+.025,-w-.025,w+.025,-.012,.0,'xXyYz')
    for s in(-1,1):
        x0,x1=(.012,w) if s>0 else(-w,-.012);F.quad('zk_louv',(x0,w,-.014),(x1-x0,0,0),(0,-2*w,0))
    for q in np.linspace(-w,w,5)[1:-1]:F.box('steel',-w,w,q-.004,q+.004,-.022,-.012,'yYz')
    lamp(p,z-.03,k)
for t0 in np.arange(-75.,-9.,BAY):
    for dt in(-1.4,1.4):p=W2(-.67,t0+4.15+dt);louver(p,zf(p)+CH+.17,3)
for t0 in(17.6,25.9):
    for dt in(-1.4,1.4):p=W2(-.67,t0+4.15+dt);louver(p,ZN+CH+.17,3)
for t in np.arange(-80,37,BAY/3):
    for u in(-3.2,1.84):
        p=W2(u,t)
        if not MALL.buffer(-.36).contains(Point(p)) or -5<t<16.3 or cove.buffer(.4).contains(Point(p)):continue
        louver(p,zf(p)+CH)
for t in np.arange(-4,16.5,2.8):                                          # 우물천장 옆의 둥근 등
    for u in(-3.15,1.8):
        p=W2(u,t)
        if MALL.buffer(-.3).contains(Point(p)):downl(p,ZN+CH)
def tubel(p,z,d,k=3,L=1.2):
    d=np.array(d,float);d/=np.hypot(*d);n=np.array([-d[1],d[0]]);B.box('zk_white',(*p,z-.03),d*(L/2+.05),n*.15,.03,bottom=True)
    for s in(-1,1):B.box('tube',(*(np.array(p)+n*s*.07),z-.055),d*L/2,n*.016,.025,bottom=True)
    lamp(p,z-.07,k)
for c in((-171.5,-48.6),(-168.8,-47.9)):tubel(c,ZS_+CH,UE,3)
for c in((-170.8,-3.6),(-174.3,-4.9),(-178.,-5.6),(-181.4,-5.9)):tubel(c,ZN+CH,UE,8)
for c in((-159.3,.9),(-156.8,3.2)):tubel(c,ZN+CH,(1,.6),8)
for x in np.arange(-188.5,-150,3.2):
    for dy in(-1.7,1.7):
        p=(x,41.9+(x+170)*.117+dy-.1)
        if CROSS.buffer(-.4).contains(Point(p)):tubel(p,ZN+CH,(1,.117),8)
for t in np.arange(48,90,3.):
    c=PASS.intersection(LineString([W2(-3.5,t),W2(6,t)])).centroid;p=np.array([c.x,c.y])
    for s_ in(-1.2,1.2):tubel(p+UE*s_,zf(p)+CH,UN,8)
for p in((-176,64.5),(-176,68.5)):tubel(p,zf(p)+CH,UE,8)

for i in range(-14,14):                                                   # 남쪽 홀의 둥근 등: 4.8m 간격(추정: 공개 사진의 등 배치)
    for j in range(-22,10):
        p=np.array([-150.6,-88.2])+UE*4.8*.5*(i*2+(j%2))/1.+UN*2.4*j
        if HS.buffer(-.5).contains(Point(p)) and all(np.hypot(p[0]-a,p[1]-b)>1.25 for a,b in HCOL):downl(p,ZS_+CHH,.19,3)
for i in range(-3,8):
    for j in range(0,30):
        p=(-179+i*3.0,91.9+j*2.25)
        if PLZ.buffer(-.4).contains(Point(p)):downl(p,H,.16,0,'lamp')
