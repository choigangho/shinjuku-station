# 오에도선 남쪽 개찰구 홀(지하 3층으로 봄)과 지하 4층 통로로 내려가는 계단·에스컬레이터
# 근거: 개찰구와 홀의 생김새와 폭은 공개 사진(2016, 2022)과 2017년 사진의 각도로 계산. 높이 차와 정확한 자리는 추정. 구분은 NOTES.md
ODIR=os.path.join(os.path.dirname(ZDIR),'oedo');exec(compile(open(ODIR+'/common.py').read(),'common','exec'))
DN=Z4-ZJ['floor'];CH=2.65;UE,UW,UO,UI=8.1,1.7,.6,3.6;TS,TG,TC,TT=-135.,-90.,-78.,-48.5;TB=-39.8;TL,TN_=-33.4,-28.;U4=3.9     # 동쪽 벽, 바깥 통로 서쪽 벽, 사무실 앞, 안쪽 통로 서쪽 벽. 남쪽 끝, 개찰구, 좁아지는 곳, 계단 위. 계단 아래, 통로로 열리는 곳
FL='zo_floor3'
# ---------- 바닥과 천장
for a,b,c,d in((UW,UE,TS,-95.),(UO,UE,-95.,TC),(UI,UE,TC,TT)):floor(FL,a,b,c,d);floor('zo_slatv',a,b,c,d,CH,.12,2.,up=False)
floor('zo_floor4',U4,UE,TB,TL,DN);floor('zo_floor4',2.5,UE,TL,TN_,DN);floor('zo_slat',U4,UE,TB,TL,DN+2.6,.12,2.,up=False);floor('zo_slat',2.5,UE,TL,TN_,DN+2.6,.12,2.,up=False)
# ---------- 벽: 동쪽은 흰 타일판, 서쪽은 파란 판
n=8
for i in range(n):wallt('zo_tilew',(UE,TS+(TT-TS)*i/n),(UE,TS+(TT-TS)*(i+1)/n),0,CH)
wallt('zo_blue',(UW,-95.),(UW,-113.),0,CH,(1.83,2.65));wallt('zo_blue',(UW,-113.),(UW,TS),0,CH,(1.83,2.65));wallt('zo_blue',(UO,-95.),(UW,-95.),0,CH,(1.83,2.65))
patch('zo_tilew',[(UE,TS,0),(UW,TS,0),(UW,TS,CH),(UE,TS,CH)],.12,(2.4,2.6));wallc(UW,TS,UE,TS)
for a,b in((TC,TC+9),(TC+9,TC+19),(TC+19,TT)):wallt('zo_blue',(UI,b),(UI,a),0,CH,(1.83,2.65))
patch('zo_blue',[(UO,TC,0),(UI,TC,0),(UI,TC,CH),(UO,TC,CH)],.12,(1.5,2.65));wallc(UO,TC,UI,TC)
for t in np.arange(TC+3,TT-1,2.2):W.box('zo_steel',UI,UI+.05,t-.03,t+.03,0,CH,'XyY')                       # 유리벽 틀
for h in(.85,1.72):
    seg('zo_steel',UI,UI+.006,TC,TT,h-.006,h+.006,'X')
    for a,b in((TS,-95.),):seg('zo_steel',UW,UW+.006,a,b,h-.006,h+.006,'X')
seg('zo_steel',UE-.02,UE,TS,TT,2.32,2.35,'xZz');seg('kstrip',UE-.35,UE-.31,TS,TT,CH-.004,CH,'z')
# ---------- 사무실 앞면: 유리 창구와 파란 판
W.box('zo_blue',UO-.02,UO+.02,-95.,-94.2,0,CH,'X',res=.12);W.box('zo_blue',UO-.02,UO+.02,-94.2,-80.4,0,1.02,'X',res=.12);W.box('zo_white',UO-.02,UO+.02,-94.2,-80.4,2.15,CH,'X',res=.12);W.box('zo_blue',UO-.02,UO+.02,-80.4,TC,0,CH,'X',res=.12);W.box('zo_steel',UO,UO+.66,-94.2,-84.,.98,1.04,'xXyYzZ',res=.1);W.box('zo_steel',UO,UO+.60,-94.2,-84.,.10,.98,'XyY',res=.1);[W.box('zo_blue',UO+.60,UO+.61,t+.08,t+1.12,.16,.80,'XyYzZ',res=.1) for t in np.arange(-94.2,-84.6,1.25)]
patch('zo_white',[(UO-1.6,-80.4,1.0),(UO-1.6,-94.2,1.0),(UO-1.6,-94.2,2.3),(UO-1.6,-80.4,2.3)][::-1],.2);floor('trim',UO-1.6,UO,-94.2,-80.4,1.0,.3);floor('trim',UO-1.6,UO,-94.2,-80.4,2.3,.3,up=False)
for t in(-94.2,-80.4):s=1 if t<-85 else -1;patch('zo_white',[(UO-1.6,t,1.0),(UO,t,1.0),(UO,t,2.3),(UO-1.6,t,2.3)][::-s],.2)
W.box('kglasst',UO-.005,UO+.005,-94.2,-80.4,1.04,2.15,'Xx')
for t in(-94.2,-91.6,-89.,-86.4,-84.,-82.2,-80.4):W.box('zo_steel',UO-.04,UO+.04,t-.03,t+.03,1.02,2.15,'xXyY')
for t in(-92.6,-89.5,-86.,-82.4):W.box('tube',UO-1.1,UO-.9,t-.6,t+.6,2.22,2.27,'xXyYz');lamp(UO-1.,t,2.2,8);lamp(UO-.9,t,1.3,9)
for t,k in((-90.2,'plastic'),(-87.6,'plastic'),(-85.2,'plastic')):W.box('mbase',UO-.75,UO-.70,t-.25,t+.25,1.1,1.45,'xXyYzZ');W.box('zo_steel',UO-1.55,UO-1.2,t+.6,t+1.3,1.0,1.9,'XyYZ',res=.2)
panel(UW,-96.2,1.25,1.12,.70,'lost','E');panel(UO+.02,-87.6,2.2,1.5,.40,'wind','E',True);panel(UO+.02,-79.3,.7,.62,1.45,'ev','E',True)
wallc(UO,-95.,UO,TC);wallc(UO+.66,-94.2,UO+.66,-84.);wallc(UO,-94.2,UO+.66,-94.2);wallc(UO+.66,-84.,UO,-84.);SOLIDZ.append(np.array(R2(UO-.05,UO+.66,-94.2,-84.).exterior.coords))
pdoor(UO+.02,-82.8,'E',sg=False)
# ---------- 기둥
def wrap(c,r,ang,w,h,h0,key):
    f=np.array([np.sin(np.radians(ang)),np.cos(np.radians(ang))]);f=EA*f[0]+NA*f[1];a0=np.arctan2(f[1],f[0]);z=c[2]+h0;t=np.linspace(-w/2/r,w/2/r,15);u=(AO2 if key in AO2 else AO)[key];V=[];N=[];U=[]
    for j in range(5):
        for q in t:d=np.array([np.cos(a0+q),np.sin(a0+q)]);V.append([*(c[:2]+d*r),z+h*j/4]);N.append([*d,0]);U.append([u[0]+(q/(w/r)+.5)*(u[2]-u[0]),u[3]+(u[1]-u[3])*j/4])
    B.addfix('zo_at2' if key in AO2 else 'zo_at',V,N,U,[g for j in range(4) for i in range(14) for g in([j*15+i,j*15+i+1,j*15+i+16],[j*15+i,j*15+i+16,j*15+i+15])])
def col(u,t,mat,r=.40,top=CH):
    c=W.p((u,t,0));z=c[2];B.lathe('zo_steel',c[0],c[1],[(r+.008,z),(r+.008,z+.13)],40,res=.12);B.lathe(mat,c[0],c[1],[(r,z+.13),(r,z+top-.12)],48,res=.09);B.lathe('zo_steel',c[0],c[1],[(r+.01,z+top-.12),(r+.01,z+top)],40,res=.12)
    P=[c[:2]+np.array([np.cos(a),np.sin(a)])*r for a in np.linspace(0,2*np.pi,17)]
    for p,q in zip(P,P[1:]):B.col.append(np.array([[[*p,z],[*q,z],[*q,z+2.4]],[[*p,z],[*q,z+2.4],[*p,z+2.4]]]))
    KCOLS.append((c[0],c[1],r,z));return c
c=col(2.65,-92.0,'zo_boardg');wrap(c,.406,180-12,.74,2.2,.16,'pilS');wrap(c,.406,-18,.74,2.2,.16,'pilS')
for t in(-88.3,-84.1,-79.9):c=col(2.65,t,'zo_bluec');wrap(c,.406,180-15,.36,.5,1.3,'note');wrap(c,.406,60,.30,.4,1.2,'ad3')
# ---------- 개찰구
for k in('odq_gate','odq_gate_end'):PP._C['z'+k]={m.replace('prop_salmon','zo_steel').replace('prop_blue','zo_gated'):v for m,v in PP.load(k).items()}
G=[6.8,5.7,4.75,3.85,3.0]
floor('zo_gated',2.55,UE-.02,TG-1.15,TG+1.15,.004,.12,3.6,col=False)
for i,u in enumerate(G):
    put('zodq_gate_end' if i==0 else 'zodq_gate',u,TG,'S');p=('go','go','ic','go','stop')[i]
    if i in(1,2,3):[patch('zo_gpink',[(u-.075*q,TG+q*.642,.12),(u+.075*q,TG+q*.642,.12),(u+.075*q,TG+q*.642,.42),(u-.075*q,TG+q*.642,.42)][::q],.1) for q in(-1,1)]
    for f,sg in(('S',-1),('N',1)):panel(u,TG+sg*.885,.62,.17,.17 if p!='ic' else .25,p,f,True,fr=None,th=.002)
for t in(TG-.8,TG+.8):
    for h in(.12,.86,1.0):W.tube('zo_steel',[(7.15,t,h),(UE,t,h)],.022,8)
    for u in(7.15,8.05):W.tube('zo_steel',[(u,t,0),(u,t,1.0)],.022,8)
    for u in np.arange(7.29,8.,.14):W.tube('zo_steel',[(u,t,.12),(u,t,1.0)],.011,6)
    wallc(7.15,t,UE,t)
wallc(7.15,TG-.8,7.15,TG+.8);SOLIDZ.append(np.array(R2(7.15,UE+.02,TG-.8,TG+.8).exterior.coords))
def hang(u,t,k,w,h,z,faces='S',c=CH,back=None):
    if back:panel(u,t+.07,z,1.68,h,back,'N',True,fr=None,th=.004)
    W.box('mbase' if back else 'zo_steel',u-w/2-.03,u+w/2+.03,t-.07,t+.07,z-.03,z+h+.03,'xXyYzZ')
    for f in faces:panel(u,t+(.07 if f=='N' else -.07),z,w,h,k,f,True,fr=None,th=.004)
    if z+h<c-.06:[W.tube('mbase',[(u+o,t,z+h),(u+o,t,c)],.014,6) for o in(-w/3,w/3)]
hang(5.1,TG-.35,'gateS',3.9,.27,2.27);hang(5.2,TG+.35,'exits',2.2,.34,2.24,'N');hang(6.2,-80.,'dirp',2.6,.26,2.27,back='exits');hang(6.0,-68.,'dirt',2.6,.26,2.27,back='exits');hang(6.0,-55.,'dirt',2.6,.26,2.27,back='exits');hang(5.6,-62.,'exits',2.2,.34,2.2,'N')
W.box('mbase',6.62,7.48,TG-1.3,TG-1.24,1.80,2.36,'xXyYzZ');panel(7.05,TG-1.3,1.83,.80,.50,'screen','S',True,fr=None,th=.004);W.tube('mbase',[(7.05,TG-1.27,2.36),(7.05,TG-1.27,CH)],.03,8)
W.box('zo_steel',2.27,2.73,TG-.05,TG,.45,1.68,'xXyYzZ');panel(2.5,TG-.05,.5,.40,1.13,'slip','S',fr=None,th=.003);[W.tube('zo_steel',[(u,TG-.02,0),(u,TG-.02,.45)],.015,6) for u in(2.31,2.69)]
# 책자 꽂이(초록)와 매대
W.box('zo_boardg',UE-.42,UE,-86.8,-85.6,0,1.95,'xXyYZ',res=.12)
for h in(.55,.95,1.35):
    for i in range(4):panel(UE-.42,-86.6+i*.28+.0,h,.22,.30,('ad1','ad2','ad3','ad4')[(i+int(h*10))%4],'W',fr=None,th=.004)
wallc(UE-.42,-86.8,UE-.42,-85.6);wallc(UE,-86.8,UE-.42,-86.8);wallc(UE-.42,-85.6,UE,-85.6);SOLIDZ.append(np.array(R2(UE-.42,UE+.02,-86.8,-85.6).exterior.coords))
# ---------- 벽의 게시물(지어낸 포스터)
for i,t in enumerate((-93.6,-92.4,-88.7,-87.6)):panel(UE,t,.95,.80,1.10,('ad3','ad1','info','ad2')[i],'W',fr='zo_steel')
for i,t in enumerate(np.arange(-83.,-51.,1.15)):
    if i%9 in(4,8):continue
    panel(UE,t,.95,.80,1.10,('ad1','ad4','note','ad2','poster','ad3')[i%6],'W',fr='zo_steel')
for i,t in enumerate((-111.6,-112.5,-113.4,-114.3,-115.2,-119.,-119.9,-120.8,-101.5,-100.4,-99.3,-98.2)):panel(UE,t,.95,.80,1.0,('ad2','ad1','poster','ad4','ad3')[i%5],'W',fr='zo_steel')
panel(UE,-107.3,.72,2.45,1.49,'mapy','W',True,fr='zo_yel',th=.08);panel(UE,-125.5,.85,1.5,1.45,'map','W',True,fr='zo_boardg',th=.06);panel(UE,-104.2,.8,1.0,1.4,'info','W',True,fr='zo_boardg',th=.05)
W.box('zo_steel',UE-.1,UE,-116.9,-116.1,.55,1.75,'xyYzZ',res=.1);F=PR.Fr(B,W.p((UE-.1,-116.5,0))[:2],DIR['W'],ZJ['floor'])      # 스테인리스 배전함: 문짝 둘레 틈, 경첩, 잠금 손잡이, 바람구멍
for x,z,a,b in((-.36,.59,.72,.004),(-.36,1.706,.72,.004),(-.36,.59,.004,1.12),(.356,.59,.004,1.12)):F.quad('blackm',(x,-.002,z),(a,0,0),(0,0,b))
F.box('msteel',.26,.31,-.02,0,1.08,1.24,'xXyzZ');ZP.pdisc(F,'blackm',.285,1.05,.010,-.003,10);[F.box('steel',-.375,-.355,-.012,0,z,z+.09,'xXyzZ') for z in(.70,1.50)];[F.quad('blackm',(-.14,-.002,.66+i*.03),(.28,0,0),(0,0,.010)) for i in range(5)];put('hydrant',UE-.1,-122.5,'W')
pdoor(UW,-114.35,'E',1.9,2.1,'zo_bluec',True,False)
put('vending_white',UW+.42,-108.9,'E');put('vending_red',UW+.42,-107.7,'E');put('vending_white',UW+.42,-106.5,'E');put('bins_3',UW+.35,-105.1,'E');panel(UW,-102.4,.9,1.1,1.07,'map','E',fr='zo_steel');panel(UW,-100.6,1.0,.8,.98,'ad4','E',fr='zo_steel');put('extinguisher',UW+.2,-98.,'E')
hang(5.0,-124.5,'exits',2.2,.34,2.2,'N');panel(4.9,TS,1.55,2.6,.40,'exits','N',True,fr='mbase',th=.06)
W.box('zo_steel',3.6,6.2,TS,TS+.04,0,1.95,'xXYZ',res=.1);[W.box('mbase',4.9+o-.003,4.9+o+.003,TS+.04,TS+.044,0,1.95,'Y') for o in(-.65,0,.65)]                                  # 모형의 끝: 닫힌 셔터
for h in(.62,.88):W.tube('zo_steel',[(4.7,-121.5,h-.1),(4.7,-121.7,h),(4.7,-134.,h),(4.7,-134.2,h-.1)],.022,8)
for t in np.arange(-121.7,-134.1,-1.75):W.tube('zo_steel',[(4.7,t,0),(4.7,t,.88)],.02,8)
boxc(4.67,4.73,-134.2,-121.5);SOLIDZ.append(np.array(R2(4.67,4.73,-134.2,-121.5).exterior.coords))
# ---------- 점자블록
guide([((7.1,TS+1),(7.1,-93.75)),((7.1,-93.75),(2.1,-93.75)),((2.1,-93.75),(2.1,-86.55)),((2.1,-86.55),(7.1,-86.55)),((7.1,-86.55),(7.1,TT-.55)),((UW+.3,-118.05),(7.1,-118.05))],pads=[((U4+.1,TT-.75),(7.9,TT-.75))])
# ---------- 천장의 등
def flat(u,t,h,L=1.25,w=.30,axis='t',k=3):
    '''천장에 묻힌 넓은 등'''
    a,b=(w/2,L/2) if axis=='t' else (L/2,w/2);W.box('trim',u-a-.03,u+a+.03,t-b-.03,t+b+.03,h-.012,h,'xXyYz');W.box('tube',u-a,u+a,t-b,t+b,h-.018,h-.012,'xXyYz');lamp(u,t,h-.08,k)
for i,t in enumerate(np.arange(TS+2,TT-1,3.6)):
    for u in((3.5,6.5) if t<TC-1 else (4.8,7.1)):
        if abs(t-TG)<.8:t=TG-1.1
        flat(u,t,CH,1.3,.42);lamp(u,t,.3,9)
for i,t in enumerate(np.arange(-93.,-79.,3.6)):flat(1.6,t,CH,1.25,.3)
for t in np.arange(-128,TT,9.):
    for n_,u,o in(('smoke',5.4,0),('speaker',5.8,2.),('diffuser',5.3,4.5)):p=W.p((u,t+o,CH));PP.place(B,n_,p[0],p[1],0,p[2])
for u in(3.9,5.9,7.2):flat(u,TG+.75,CH,1.45,.14,'u',8)
for t in(TG-1.5,-99.):[(W.box('zo_steel',u-.13,u+.13,t-.55,t+.55,CH-.012,CH,'xXyYz'),W.box('mbase',u-.035,u+.035,t-.5,t+.5,CH-.014,CH-.012,'z')) for u in(5.0,6.7)]
p=W.p((3.4,-96.,CH));PP.place(B,'cctv',p[0],p[1],0,p[2])
# ---------- 계단(서쪽)과 에스컬레이터(동쪽): 북쪽으로 내려간다
NR=30;tr=(TB-TT)/NR;rs=-DN/NR;US=6.05
for i in range(NR):
    t=TT+i*tr;h=-(i+1)*rs;W.box('zo_floor4s',U4,US,t,t+tr,h-.02,h,'Z',res=.12);patch('zo_floor4s',[(US,t,h),(U4,t,h),(U4,t,h+rs),(US,t,h+rs)],.1,(3.6,3.6));W.quad('yellowm',(U4+.02,t-.045,h+rs+.003),(US-U4-.04,0,0),(0,.045,0))
a,b=[W.p((U4,TT,0)),W.p((US,TT,0))],[W.p((U4,TB,DN)),W.p((US,TB,DN))];B.col.append(np.array([[a[0],a[1],b[1]],[a[0],b[1],b[0]]]))
quad3('mbase',[(U4,TT,-.36),(UE,TT,-.36),(UE,TB,DN-.36),(U4,TB,DN-.36)],(0,-DN,TB-TT));sl=DN/(TB-TT);hf=lambda t:float(np.interp(t,(TT,TB),(0,DN)));tb1,cb1=-43.6,-.35;hc=lambda t:float(np.interp(t,(tb1,TB),(cb1,DN+2.6)))
KT=[TT,tb1,-41.7,TB]
for p,q in zip(KT,KT[1:]):
    top=(lambda t:CH) if q<=tb1 else hc
    for x,s in((U4,-1),(UE,1)):
        P_=[(x,p,hf(p)-.1),(x,q,hf(q)-.1),(x,q,top(q)),(x,p,top(p))];patch('zo_tilew',P_[::-1] if s>0 else P_,.12,(2.4,2.6));k=[W.p(z) for z in((x,p,hf(p)-.1),(x,q,hf(q)-.1),(x,q,hf(q)+2.6),(x,p,hf(p)+2.6))];B.col.append(np.array([[k[0],k[1],k[2]],[k[0],k[2],k[3]]]))
    if q>tb1:patch('zo_slat',[(U4,q,hc(q)),(UE,q,hc(q)),(UE,p,hc(p)),(U4,p,hc(p))],.14,(2.,2.))
floor('zo_slatv',U4,UE,TT,tb1,CH,.12,2.,up=False);patch('zo_tilew',[(U4,tb1,cb1),(UE,tb1,cb1),(UE,tb1,CH),(U4,tb1,CH)],.12,(2.4,2.6));W.box('zo_steel',U4,UE,tb1-.02,tb1,cb1-.05,cb1,'yz')
patch('zo_blue',[(UI,TT,0),(U4,TT,0),(U4,TT,CH),(UI,TT,CH)],.12,(1.83,2.65));wallc(UI,TT,U4,TT)
panel(5.5,tb1,-.22,2.9,.74,'bulk','S',True,fr='mbase',th=.05)
for x in(U4+.07,US-.07):W.tube('zo_steel',[(x,TT-.35,.82),(x,TT,.82),(x,TB,DN+.82),(x,TB+.35,DN+.82)],.02,8);[W.tube('zo_steel',[(x,t,hf(t)-.02),(x,t,hf(t)+.82)],.014,6) for t in np.linspace(TT,TB,7)]
UX=7.18;
floor('zo_floor4',US,UE,TB-.4,TB,DN)
frame((0,0),(0,-1));esc(-UX,-TB+.35,-TT-.05,DN,0.,{1:(-.115,UX-US-.62),-1:(-(UE-UX-.62),.115)});frame()
for t in(-46.5,-44.6):flat(6.,t,CH,1.3,.42)
for t in(-42.6,-41.):
    for u in(5.,7.2):quad3('trim',[(u-.16,t-.6,hc(t-.6)-.02),(u-.16,t+.6,hc(t+.6)-.02),(u+.16,t+.6,hc(t+.6)-.02),(u+.16,t-.6,hc(t-.6)-.02)],(0,sl,-1.));quad3('tube',[(u-.07,t-.6,hc(t-.6)-.05),(u-.07,t+.6,hc(t+.6)-.05),(u+.07,t+.6,hc(t+.6)-.05),(u+.07,t-.6,hc(t-.6)-.05)],(0,sl,-1.));lamp(u,t,hc(t)-.1,8);lamp(u,t,hc(t)-.1,2)
# ---------- 지하 4층 참: 서쪽의 환승 통로로 열린다
C4=DN+2.6;wallt('zo_tilew',(UE,TB),(UE,TN_),DN,C4);patch('zo_tilew',[(UE,TN_,DN),(2.5,TN_,DN),(2.5,TN_,C4),(UE,TN_,C4)][::-1],.12,(2.4,2.6));wallc(2.5,TN_,UE,TN_,DN,DN+2.4)
patch('zo_white',[(U4,TB,DN),(U4,TL,DN),(U4,TL,C4),(U4,TB,C4)],.12,(2.4,2.6));wallc(U4,TB,U4,TL,DN,DN+2.4);patch('zo_white',[(U4,TL,DN),(2.5,TL,DN),(2.5,TL,C4),(U4,TL,C4)],.12,(2.4,2.6));wallc(2.5,TL,U4,TL,DN,DN+2.4)
panel(5.2,TN_,DN+1.55,2.6,.38,'left','S',True,fr='mbase',th=.05);panel(7.0,TN_,DN+.95,.8,.95,'map','S',True,fr='zo_steel');panel(3.3,TN_,DN+.95,.7,.86,'ad1','S',fr='zo_steel');panel(UE,-31.,DN+.95,.86,1.02,'ad3','W',fr='zo_steel');panel(UE,-32.2,DN+.95,.86,1.02,'ad2','W',fr='zo_steel')
for t in(-37.4,-34.2,-30.6):
    for u in((5.,7.2) if t<-34 else (4.4,7.)):flat(u,t,C4,1.3,.3);lamp(u,t,DN+.3,9)
for t in(-32.4,-29.8):lamp(0,t,C4-.1,3)                                                       # 옆 구역(통로) 등의 빛
guide([((5.15,TB+.75),(5.15,-31.05)),((5.15,-31.05),(2.5,-31.05))],DN,pads=[((U4+.15,TB+.75),(6.0,TB+.75)),((6.7,TB+1.1),(7.7,TB+1.1))])
# ---------- 걷는 구역
OUTZ=unary_union([R2(UW,UE,TS,-95.),R2(UO,UE,-95.01,TC),R2(UI,UE,TC-.01,TT),R2(U4,UE,TT-.01,TL),R2(2.5,UE,TL-.01,TN_)]).buffer(.004,join_style=2)
D3=(TB-TT)/6;Z3=ZJ['floor'];RAISEDZ=[(Z3,False,R2(-3,UE+1,TS-1,TT))]+[(Z3+DN*(i+1)/6,True,R2(U4-.1,UE+.1,TT+D3*i,TT+D3*(i+1))) for i in range(6)]+[(Z4,False,R2(2.4,UE+.1,TB,TN_+.1))]
soft(US,UX-.56,TT-.6,TB+.95);soft(UX+.56,UE+.02,TT-.6,TB+.95)
