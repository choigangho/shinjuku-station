# 오에도선 신주쿠니시구치역 개찰구 층(지하 3층): 남쪽 홀과 개찰구, 안쪽 홀, 북쪽 개찰구와 홀
# 근거: 두 개찰구 바깥의 평면·기둥·개찰구 줄은 국교성 실내지도 B3(확인). 천장 높이와 개찰기 배치는 공개 사진의 각도로 계산. 개찰구 안쪽의 벽은 실내지도에 없어 추정
NDIR=os.path.join(os.path.dirname(ZDIR),'nishi_p');exec(compile(open(NDIR+'/common.py').read(),'nishi_common','exec'));from plan import *
CW,CD=3.10,2.90;LO=ZL-ZG;Z=ZJ['floor'];UU=lambda g:unary_union(g).buffer(.02,join_style=2).buffer(-.02,join_style=2)
SH=Polygon([(3.8,40.4),(3.3,35.6),(3.1,35.1),(2.1,24.8),(2.3,24.2),(2.0,21.7),(-.9,22.2),(-1.3,18.7),(-.7,18.6),(-1.2,13.0),(-7.7,12.4),(-7.7,11.7),(-10.3,11.9),(-11.0,11.4),(-11.2,11.4),(-11.2,10.9),(-17.5,11.4),(-16.9,20.0),(-14.5,19.8),(-14.5,20.9),(-12.8,20.8),(-12.6,23.3),(-16.5,23.7),(-16.2,27.1),(-15.8,28.9),(-13.4,28.7),(-13.1,31.6),(-10.0,31.4),(-10.2,28.8),(-10.2,27.9),(-9.6,27.0),(-8.3,26.4),(-7.7,31.4),(-6.8,39.7),(-9.2,40.0),(-12.2,40.2),(-11.5,48.1),(-9.2,47.9),(-9.2,48.3),(1.3,47.5),(4.5,47.3)])     # 확인: 실내지도 B029
INN=Polygon([(-9.2,48.25),(1.3,47.45),(4.5,47.25),(5.6,60),(7.0,75),(8.0,88),(7.9,104),(7.0,118),(6.0,129.5),(-1.3,129.15),(-1.1,126.0),(-2.8,125.9),(-3.0,121.5),(-3.9,121.2),(-4.2,113),(-4.3,106),(-4.6,94.2),(-6.6,93.8),(-8.3,74.),(-9.0,60),(-9.1,50.7)])                     # 추정: 두 개찰구 사이
NHL=Polygon([(2.9,136.9),(5.7,137.1),(6.0,129.4),(-1.3,129.05),(-1.3,130.1),(-5.4,129.8),(-5.5,122.3),(-4.6,122.3),(-4.6,121.6),(-4.9,113.2),(-10.4,113.2),(-10.3,116.3),(-10.5,116.8),(-10.2,130.6),(-10.0,131.2),(-9.9,136.9),(-.1,137.1),(-.05,136.9)])                         # 확인
LOW=Polygon([(-10.5,111.7),(-5.0,111.7),(-5.1,106.4),(-7.1,106.5),(-7.2,104.5),(-10.5,104.7)]);STP=Polygon([(-10.5,111.7),(-5.0,111.7),(-4.9,113.25),(-10.4,113.25)])
HOLE=[]
for k in BANK:a,d,hw=bank(k);e=np.array([d[1],-d[0]]);xi=hw-.15;HOLE.append(Polygon([a+e*x+d*y for x,y in((-xi,1.),(xi,1.),(xi,TOPY),(-xi,TOPY))]))
EB=Polygon([(mid(ELV[0])-1.7,ELV[0]),(mid(ELV[0])+1.7,ELV[0]),(mid(ELV[1])+1.7,ELV[1]),(mid(ELV[1])-1.7,ELV[1])])
TOP=UU([SH,INN,NHL]);TOP=max(polys(TOP),key=lambda q:q.area)
OPENS=[LineString([(-17.55,11.4),(-11.1,10.9)]),LineString([(-15.9,28.9),(-13.4,28.7)]),LineString([(-13.05,31.6),(-10.05,31.4)])]
# ---------- 바닥
poly('zi_floorg',TOP.difference(unary_union(HOLE+[EB])),0.,True,.11,3.6,6.)
poly('zi_floorl',LOW,LO,True,.12,3.6,6.)      # C 에스컬레이터 발치는 홀보다 높다(PLATEAU: -15.94와 -16.88)
frame((-7.75,113.2),(.0,-1.));K=stairs(-2.8,2.75,[(0.,6)],0.,LO/6);floor('zi_step',-2.8,2.75,1.499,1.52,LO-.001,.12);frame()
for x in(-10.3,-5.2):rail([(x,111.3,LO),(x,111.7,LO),(x,112.9,0),(x,113.3,0)],.02,.82,step=.8)
# ---------- 천장: 안쪽은 높고 밝은 판, 바깥과 동쪽 통로는 낮고 어두운 판. 경계는 굽은 선
CV=[(-9.2,42.2),(-6.5,42.0),(-3.5,43.2),(-1.0,45.2),(.8,48.),(1.9,52.),(2.5,58.),(3.3,66.),(4.2,76.),(4.9,88.),(4.9,103.),(4.4,115.),(3.8,124.),(3.2,130.)]
_x=np.array(CV)[4:];_t=np.linspace(48,130,42);from scipy.interpolate import PchipInterpolator as PCI
CV=CV[:4]+[(float(PCI(_x[:,1],_x[:,0])(t)),float(t)) for t in _t];LT=Polygon(CV+[(-14,130.),(-14,42.4)]).intersection(TOP).difference(NHL.buffer(.01));LT=max(polys(LT),key=lambda q:q.area)
DK=UU([TOP.difference(LT)]);poly('zi_ceild',UU([STP,LOW]),LO+CD,False,.13,2.4,6.,col=False);wallt('zi_ceild',(-4.9,113.24),(-10.4,113.24),CD,LO+CD,res=.12,base=False,col=False);poly('zi_ceilw',LT.difference(EB),CW,False,.13,2.4,6.,col=False);poly('zi_ceild',DK,CD,False,.13,2.4,6.,col=False)
for a,b in zip(CV,CV[1:]):
    if TOP.contains(Point((np.array(a)+b)/2)):wallt('zi_ceilw',a,b,CD,CW,res=.12,base=False,col=False);W.tube('mbase',[(*a,CD+.01),(*b,CD+.01)],.012,6)
for a,b in(((3.2,129.3),(-1.3,129.1)),):wallt('zi_ceilw',a,b,CD,CW,res=.12,base=False,col=False)
# ---------- 벽
def wm(x,t):
    if x>1.9 and t<137 and t<136.5:return 'zi_beige'
    if t<14:return 'zi_grey'
    if t>129.2:return 'zi_orange' if t>136 else 'zi_grey' if x<-6 else 'zi_white'
    if t>113.5 and x<-9:return 'zi_grey'
    return 'zi_white'
ring(TOP,wm,0.,CW,skip=[*OPENS,LineString([(-10.35,113.2),(-4.95,113.2)])])
_g=lambda x,t:'zi_grey';_m=LineString([(-10.6,111.7),(-4.9,111.7)]);ring(STP,_g,0.,LO+CD,skip=[_m,LineString([(-10.4,113.25),(-4.9,113.25)])]);ring(LOW,_g,LO,LO+CD,skip=[_m,LineString([(-10.6,104.7),(-7.2,104.5)]),LineString([(-7.1,106.5),(-5.1,106.4)])])
c=np.array(orient(EB).exterior.coords)[::-1]
for p,q in zip(c,c[1:]):wallt('zi_white',p,q,0,CW)
SOLIDZ.append(np.array([W.p((*p,0))[:2] for p in c]));m=mid(ELV[1]);b=ELV[1];W.box('zo_steel',m-.85,m+.85,b,b+.05,0,2.35,'xXYZ',res=.1);W.box('msteel',m-.55,m+.55,b+.05,b+.06,0,2.1,'Y',res=.1);W.box('mbase',m-.004,m+.004,b+.06,b+.066,0,2.1,'Y');panel(m-1.25,b,1.35,.30,.36,'ev','N',True)
# 동쪽 돌벽 위의 띠등
E_W=[(3.3,35.6),(3.8,40.4),(4.5,47.3),(5.6,60),(7.0,75),(8.0,88),(7.9,104),(7.0,118),(6.0,129.4)]
for a,b in zip(E_W,E_W[1:]):
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));frame(tuple(a),(b-a)/L);W.box('zo_steel',-.16,-.02,0,L,CD-.05,CD,'xz');W.box('trim',-.006,0,0,L,.0,.16,'x')
frame()
# ---------- 기둥: 남쪽 홀과 북쪽 홀은 실내지도의 자리(확인), 안쪽은 추정
RC=[(-9.5,16.45),(-8.9,21.5),(-8.3,26.4),(-7.8,31.5),(-7.2,36.4),(-3.4,15.35),(-2.5,20.4),(-1.65,25.45),(-.8,30.4),(.1,35.3),(-8.1,41.6),(-5.4,41.3),(-4.7,46.2),(-7.8,46.6),(-4.2,131.4),(.4,131.7)]
for i,(u,t) in enumerate(RC):
    s=t>130;C_=column(u,t,.31 if not s else .33,CD if not(t>41 and t<48) else CW if LT.contains(Point(u,t)) else CD,'zi_colw')
    if (u,t)==(-4.7,46.2):wrap(C_,.31,185,.62,1.98,.35,'pil');wrap(C_,.31,75,.62,1.98,.35,'pilx')
    elif i==15:wrap(C_,.33,-5,.62,1.98,.35,'pil');wrap(C_,.33,-115,.62,1.98,.35,'pilx')
    elif i%2:wrap(C_,.31,170,.40,.55,1.3,'head')
IC=[(-4.9,53.5,0),(-4.9,58.5,0),(-4.5,63.5,0),(-3.3,69.5,1),(2.2,69.5,1),(-3.0,74.,1),(3.6,74.5,1),(-3.,80.,0),(4.3,80.5,0),(-2.4,86.,0),(4.6,86.5,0),(-1.9,92.5,1),(4.1,92.5,1),(4.9,107.5,1),(-2.,107.5,1),(4.9,113.,0),(-2.,112.5,0)]
for u,t,g in IC:C_=column(u,t,.36,CW if LT.contains(Point(u,t).buffer(.36)) else CD,'zi_green' if g else 'zi_colw');wrap(C_,.36,180 if t<75 else 0,.60,1.98,.35,'pilx') if g else None
def pillar(u,t,a=.95,b=1.05,d=(0,1)):
    """모난 흰 기둥. 위로 갈수록 조금 넓어진다"""
    frame((u,t),d);A,B_=a/2,b/2;top=CW if LT.contains(Point(u,t).buffer(.55)) else CD;k=.10
    P0=[(-A,-B_),(A,-B_),(A,B_),(-A,B_)];P1=[(-A-k,-B_-k),(A+k,-B_-k),(A+k,B_+k),(-A-k,B_+k)]
    for i in range(4):j=(i+1)%4;patch('zi_white',[(*P0[i],0),(*P0[j],0),(*P1[j],top),(*P1[i],top)],.10,(2.4,1.8));wallc(*P0[i],*P0[j])
    W.box('mbase',-A-.004,A+.004,-B_-.004,B_+.004,0,.08,'xXyY');wallc(*P0[0],*P0[2]);SOLIDZ.append(np.array(R2(-A,A,-B_,B_).exterior.coords))
    for z in(1.05,1.75):W.box('mbase',-A-.05-.0,-A-.02,-.16,.16,z,z+.025,'xyYzZ')
    panel(0,-B_-.055,1.25,.62,.98*.62*.9,'wdir','S',fr=None,th=.03) if i and t<56 else None;frame()
aA,dA,hA=bank('A');eA=np.array([dA[1],-dA[0]])
for y in(2.2,6.4,10.6):pillar(*(aA+dA*y+eA*(hA+.62)),d=dA)
# ---------- 계단 구멍 둘레의 유리 난간
for k in BANK:
    a,d,hw=bank(k);xi=hw-.15;frame(a,d)
    for p,q in(((-xi-.07,TOPY),(-xi-.07,.93)),((-xi-.07,.93),(xi+.07,.93)),((xi+.07,.93),(xi+.07,TOPY))):glassrail(p,q,1.1)
    for x0,x1,y0,y1,f in((-xi-.13,-xi,.87,TOPY,'xXZY'),(xi,xi+.13,.87,TOPY,'xXZY'),(-xi,xi,.87,1.,'yYZ')):W.box('zo_steel',x0,x1,y0,y1,0,.10,f,res=.15)
    P=[]                                                                              # 막힌 자리(위층에서는 구멍). 계단 쪽 열린 변은 잘게 나눠 밀기 검사에서 뺀다
    for i in range(13):P.append(W.p((xi+.07-(2*xi+.14)*i/12,TOPY-.02,0))[:2])
    P=[W.p((-xi-.07,.93,0))[:2],W.p((xi+.07,.93,0))[:2]]+P;SOLIDZ.append(np.array(P+P[:1]))
    floor('tactile2',-xi+.1,xi-.1,TOPY+.35,TOPY+.65,.005,.5,.3,5,False);hang(0,TOPY+.35,'track',2.6,.277,2.44,'N',c=CW)
    for x in(-xi*.5,xi*.5):lamp(x,6.,CW-.1,3)
frame()
# ---------- 개찰구 둘
for k in('odq_gate','odq_gate_end'):PP._C['z'+k]={m.replace('prop_salmon','zo_steel').replace('prop_blue','zo_gated'):v for m,v in PP.load(k).items()}
def fence(x0,x1,ys=(0.,)):
    for y in ys:
        for h in(.12,.92,1.04):W.tube('zo_steel',[(x0,y,h),(x1,y,h)],.02,8)
        for x in(x0,x1):W.tube('zo_steel',[(x,y,0),(x,y,1.04)],.022,8)
        for x in np.arange(x0+.14,x1-.05,.14):W.tube('zo_steel',[(x,y,.12),(x,y,.92)],.010,6)
        wallc(x0,y,x1,y)
def gates(o,d,G,F,face,inv,screen):
    """개찰기 한 줄. G는 가로 자리, 사람이 드나드는 쪽 표시는 inv로 뒤집는다"""
    frame(o,d)
    for i,u in enumerate(G):
        put('zodq_gate_end' if i==0 else 'zodq_gate',u,0,face);p=('stop','stop','ic','go','go','go','go')[i%7]
        if i in(1,2,3,4):[patch('zo_gpink',[(u-.075*q,q*.642,.12),(u+.075*q,q*.642,.12),(u+.075*q,q*.642,.42),(u-.075*q,q*.642,.42)][::q],.1) for q in(-1,1)]
        for f,sg in(('S',-1),('N',1)):panel(u,sg*.885,.62,.17,.17 if p!='ic' else .25,p,f,True,fr=None,th=.002)
    for a,b in F:fence(a,b,(-.02,));SOLIDZ.append(np.array(R2(a-.03,b+.03,-.08,.04).exterior.coords))
gates((-0.,47.6),(.073,.9973),[1.75,.83,-.09,-1.01,-1.93,-2.85],[(1.95,4.42),(-4.15,-3.05)],'S',False,0)
put('zodq_gate',-5.8,0,'S')
hang(-.9,-.55,'gate',4.4,.33,2.45,'S',c=CW);hang(-.9,.45,'exitup',2.2,.312,2.5,'N',c=CW);W.box('zo_gated',-2.6,2.2,.72,.86,2.72,2.86,'xXyYzZ');[W.tube('mbase',[(x,.79,2.86),(x,.79,CW)],.012,6) for x in(-2.2,1.8)]
frame();W.box('zo_steel',-9.2,-6.0,47.95,48.45,0,1.02,'xXyYZ',res=.12);W.box('kglasst',-9.2,-6.0,48.19,48.2,1.02,2.3,'yY');wallc(-9.2,48.2,-6.,48.2);wallc(-6.,47.95,-6.,48.45);SOLIDZ.append(np.array(R2(-9.25,-6.,47.95,48.45).exterior.coords));hang(-7.6,48.2,'wind',1.9,.40,2.45,'S',c=CW)
sc=(-4.7,45.85);W.box('mbase',-5.15,-4.25,45.70,45.78,1.95,2.5,'xXyYzZ');panel(-4.7,45.70,1.98,.82,.48,'screen','S',True,fr=None,th=.003);W.tube('mbase',[(-4.7,45.78,2.5),(-4.7,45.78,CW)],.03,8)
gates((0.,129.35),(.05,.9987),[4.75,3.75,2.75,1.75,.72],[(4.95,5.95)],'N',True,0);frame()
hang(2.3,130.0,'gaten',4.2,.315,2.42,'N',c=CD);hang(2.3,128.6,'exitup',2.2,.312,2.45,'S',c=CD)
W.box('zi_white',-1.3,-.35,129.0,129.55,0,1.02,'xXyYZ',res=.12);W.box('kglasst',-1.3,-.35,129.26,129.27,1.02,2.3,'yY');boxc(-1.3,-.35,129.,129.55);SOLIDZ.append(np.array(R2(-1.35,-.35,129.,129.55).exterior.coords))
# ---------- 발매기 두 곳
def tickets(o,d,L,n,face='E',ch=2.9):
    """벽 아래쪽의 발매기 줄. 지금 좌표계의 +x가 앞, 벽은 +t로 L만큼"""
    frame(o,d);W.box('zi_teal',0,.05,.1,L-.1,.95,2.05,'XyYzZ',res=.12);W.box('zi_ceild',0,.38,.1,L-.1,.0,.86,'XyY',res=.12);W.box('zo_steel',0,.42,.05,L-.05,.86,.93,'XyYzZ',res=.1)
    for i in range(n):y=.75+(L-1.5)*i/(n-1);panel(.05,y,1.02,1.05,.75,'tkt','E',True,fr='trim',th=.05);W.box('zo_steel',.38,.385,y-.5,y+.5,.12,.72,'XyYzZ',res=.12)
    x=.10;quad3('zi_lit',[(x,.3,2.12),(x,L-.3,2.12),(x+.32,L-.3,2.72),(x+.32,.3,2.72)],(.88,0,-.47),np.array([(AI['fare'][0],AI['fare'][3]),(AI['fare'][2],AI['fare'][3]),(AI['fare'][2],AI['fare'][1]),(AI['fare'][0],AI['fare'][1])]));W.box('zo_steel',0,.1,.25,L-.25,2.08,2.12,'XyYZ')
    boxc(0,.42,.05,L-.05);SOLIDZ.append(np.array(R2(-.1,.42,.05,L-.05).exterior.coords));[lamp(.9,y,ch-.1,8) for y in(L*.3,L*.7)]
    W.box('trim',.95,1.17,.2,L-.2,ch-.012,ch,'xXyYz');W.box('tube',.98,1.14,.22,L-.22,ch-.018,ch-.012,'xXyYz');frame()
v=np.array([.7,7.9]);v/=np.hypot(*v);tickets((-12.2,40.2),v,7.7,6)
v=np.array([-4.1,-.3]);v/=np.hypot(*v);tickets((-1.35,130.1),v,4.0,3)
# ---------- 안내판과 게시물
for (a,b),ks in((((3.8,40.4),(4.5,47.3)),('ad1','info','ad3','ad2')),(((2.1,24.8),(3.1,35.1)),('ad2','ad4','poster','map','ad1','ad3')),(((4.5,47.3),(5.6,60)),('map','ad4','ad2','note','ad1')),(((5.6,60),(7.,75)),('ad3','ad1','ad4','ad2')),(((7.,75),(8.,88)),('ad2','poster','ad3')),(((7.9,104),(7.,118)),('ad1','ad4','ad3','ad2')),(((7.,118),(6.,129.4)),('map','ad2','ad1'))):
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));frame(tuple(a),(b-a)/L)
    for i,k in enumerate(ks):panel(0,1.6+i*1.15,.80,.92,1.2,k,'W',k in('map','info'),fr='zo_red' if i%3==0 else 'zo_steel',th=.04)
frame();v=np.array([.3,13.8]);v/=np.hypot(*v);frame((-10.5,116.8),v);panel(0,2.6,1.0,1.55,1.19,'wdir','E',fr=None,th=.03);panel(0,5.2,.55,1.7,1.5,'map','E',True,fr='zo_steel',th=.05);panel(0,8.2,.7,1.6,1.4,'map','E',True,fr='zo_steel',th=.05);panel(0,10.4,.7,1.3,1.2,'net','E',fr='zo_steel',th=.05);W.box('zi_blue',0,.02,.3,13.4,2.35,2.9,'Xz')
frame();W.box('zo_steel',.75,2.75,136.85,136.95,0,2.4,'xXyz',res=.1);W.box('zi_grey',3.0,5.6,136.9,137.0,0,2.5,'y',res=.1);W.box('zo_steel',.6,5.75,136.7,136.95,2.5,CD,'xyz',res=.1);panel(3.2,136.70,2.52,2.05,.38*.98,'d5','S',True,fr=None,th=.004)     # 모형의 끝: 닫힌 셔터
panel(-7.4,136.95,1.0,1.1,1.0,'locker','S',fr=None,th=.25);panel(-6.1,136.95,1.0,1.1,1.0,'locker','S',fr=None,th=.25);panel(-2.4,136.95,.9,1.2,1.15,'map','S',True,fr='zo_yel',th=.06)
W.box('mbase',-12.68,-12.64,21.3,22.9,0,2.1,'X');v=np.array([.2,2.5]);v/=np.hypot(*v);frame((-12.8,20.8),v);W.box('zo_steel',0,.05,.5,2.0,0,2.3,'XyYZ',res=.1);W.box('msteel',.05,.06,.72,1.78,0,2.1,'X',res=.1);panel(0,2.25,1.4,.28,.34,'ev','E',True);frame()
hang(-3.2,29.,'dirg',3.6,.36,2.3,'S',c=CD);None;hang(-5.6,33.5,'dirj',3.6,.36,2.3,'N',c=CD);hang(-13.,25.6,'d2',2.0,.37,2.3,'S',c=CD);hang(-14.3,13.5,'metro',2.2,.327,2.3,'N',c=CD);hang(-7.8,113.9,'metro',2.2,.327,2.35,'N',c=CD);hang(-7.6,110.,'dirg',3.2,.32,LO+2.45,'S',c=LO+CD)
for t in(66.,85.,109.5):hang(5.4,t,'exitup',1.9,.27,2.42,'NS',c=CD)
for t,k,f in((52.,'metro','N'),):hang(-6.6,t,k,2.2,.327,2.45,f,c=CW)
for u,t,f in((-8.55,66.,'E'),(-8.35,72.,'E')):put('vending_white',u+.45,t,f);put('vending_red',u+.47,t+1.15,f)
put('hydrant',7.75,95.,'W')
for i,(u,t) in enumerate(((-3.88,108.),(-3.9,109.2),(-3.92,110.4),(-3.95,111.6))):panel(u-.35,t,.9,.9,1.05,('ad1','ad2','ad3','ad4')[i],'E',fr='zo_steel',th=.03)
for h0,h1,m in((0,.12,'zi_floorg2'),):                                             # 바닥에 붙인 초록 판
    for u,t in((-6.2,36.),(-4.6,37.4),(-3.,38.8),(-1.6,40.2),(-.6,41.7),(.2,43.4),(.7,45.2),(-6.6,33.9)):quad3('zi_floorg2',[(u-.28,t-.09,.004),(u+.28,t-.09,.004),(u+.28,t+.09,.004),(u-.28,t+.09,.004)],(0,0,1))
quad3('zi_at',[(-3.9,27.2,.006),(-2.7,27.2,.006),(-2.7,28.0,.006),(-3.9,28.0,.006)],(0,0,1),np.array([(AI['floorev'][0],AI['floorev'][3]),(AI['floorev'][2],AI['floorev'][3]),(AI['floorev'][2],AI['floorev'][1]),(AI['floorev'][0],AI['floorev'][1])]))
# ---------- 점자블록: 바깥은 실내지도의 선(확인), 안쪽은 추정
def tact(P,h=.005):
    for a,b in zip(P,P[1:]):a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));frame(tuple(a),(b-a)/L);floor('tactile2',-.15,.15,-.15,L+.15,h,.5,.3,5,False)
    frame()
tact([(-5.5,13.3),(-5.7,22.2),(-5.5,25.5),(-3.6,39.3),(-3.2,41.8)]);tact([(-15.4,28.2),(-15.5,24.8),(-10.6,24.5),(-10.7,22.4),(-5.7,22.2)],.006);tact([(-11.0,47.3),(-8.7,47.4),(-8.9,43.),(-3.2,41.8),(3.2,40.4)],.006)
tact([(-1.2,134.4),(-.75,130.6)]);tact([(4.7,136.6),(4.8,134.9),(-1.2,134.4),(-9.1,133.7),(-9.7,121.4),(-5.3,121.2),(-5.4,113.9)],.006);tact([(-5.8,106.9),(-5.6,111.2)],LO+.005);tact([(-5.2,49.),(-5.4,51.2),(4.,51.),(4.9,60.),(6.0,75.),(6.8,88.),(6.8,104.),(5.9,118.),(4.6,126.5),(-.3,127.2),(-.4,128.6)],.007)
# ---------- 천장의 등
def far(u,t,r=.75):return not any(q.distance(Point(u,t))<r for q in GX)
GX=[Point(u,t).buffer(.4) for u,t in RC]+[Point(u,t).buffer(.4) for u,t,_ in IC]+[EB];I_=LT.buffer(-.7);n_=0
for t in np.arange(43.5,129,3.2):
    for u in np.arange(-9.,8.,3.1):
        u_=u+(.8 if int(round(t/3.2))%2 else 0)
        if I_.contains(Point(u_,t)) and far(u_,t,.4):down(u_,t,CW,.13,(3,));lamp(u_,t,.35,9);n_+=1
D_=DK.buffer(-.75)
for t in np.arange(50.,129,2.9):                                                     # 동쪽 통로를 가로지르는 줄등
    a=float(PCI(_x[:,1],_x[:,0])(t))+.35;b=float(np.interp(t,[q[1] for q in E_W],[q[0] for q in E_W]))-.35
    if b-a>1.:flat((a+b)/2,t,CD,min(b-a,2.4),.12,'u',3);lamp((a+b)/2,t,.35,9)
for P_,L in((((-1.6,17.),(2.0,40.)),2.4),(((-6.6,15.),(-5.0,38.)),2.4),(((-14.2,13.5),(-14.4,27.5)),2.0),(((-11.2,14.5),(-10.7,30.)),2.0),(((-9.6,43.8),(-9.4,47.)),1.6),(((2.6,38.5),(3.4,46.5)),1.6)):
    a,b=np.array(P_[0]),np.array(P_[1]);n=max(2,int(np.hypot(*(b-a))/3.1));v=(b-a)/np.hypot(*(b-a))
    for i in range(n):
        c=a+(b-a)*i/(n-1)
        if DK.buffer(-.4).contains(Point(c)) and far(*c,.2):frame(tuple(c),v);flat(0,0,CD,L,.16);lamp(0,0,.35,9);frame()
for u,t in((-8.,106.5),(-8.,109.5),(-7.8,112.3),(-7.8,116.5),(-7.8,120.),(-7.8,123.5),(-7.8,127.),(-7.,131.),(-7.,134.6),(-2.,132.8),(-2.,135.5),(2.4,133.),(2.4,135.6)):flat(u,t,CD if t>113.21 else LO+CD,1.5,.26,'t' if t<130 else 'u');lamp(u,t,.35 if t>113.21 else LO+.35,9)
for t in(18.,33.,56.,72.,90.,110.,123.,133.):
    for k,(n__,o) in enumerate((('smoke',.7),('speaker',-1.),('diffuser',1.6))):
        u=(-5.2 if t<40 else 4.4 if t<130 else 3.2)-k*.9;h=CW if LT.contains(Point(u,t+o)) else CD
        if TOP.contains(Point(u,t+o)) and far(u,t+o,.2):p=W.p((u,t+o,h));PP.place(B,n__,p[0],p[1],0,p[2])
for u,t in((-1.2,40.),(-6.,52.),(3.6,127.),(-8.,128.)):p=W.p((u,t,CW if LT.contains(Point(u,t)) else CD));PP.place(B,'cctv',p[0],p[1],0,p[2])
# ---------- 걷는 구역
AL=UU([TOP,LOW,STP]);AL=max(polys(AL),key=lambda q:q.area);TX=lambda P:Polygon([W.p((*p,0))[:2] for p in orient(P).exterior.coords]);OUTZ=TX(AL)
RAISEDZ=[(Z,False,OUTZ),(Z+LO,False,TX(LOW.buffer(.1,join_style=2).intersection(box(-20,100,0,111.7)))),(Z+LO,True,TX(box(-10.6,111.7,-4.8,113.2)))]
