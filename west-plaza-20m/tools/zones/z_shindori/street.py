# ---------- 땅: 차도, 보도, 선
_x=lambda u,v:float(xy(u,v)[0]);_l=lambda v:(110.4-O0[0]-DV[0]*v)/DU[0];EASTX=Polygon([(_l(-60),-60),(_l(60),60),(400,60),(400,-60)])   # 세계 좌표 x>110.4 (서쪽은 동쪽 출구 광장 구역)
GA=box(*GB).intersection(EASTX);INS=unary_union([l.buffer(3.,single_sided=True,join_style=2) for l in OWN]);BLK=unary_union([INS,*[FOOT[b['id']].buffer(-.35,join_style=2) for b in BG]])
R6=F0N6.poly(EN_[0]-F0N6.a[0],EN_[1]-F0N6.a[0],-5.2,.0);BLK=BLK.difference(R6)
road=ROAD.intersection(GA).difference(BLK);PAVE=GA.difference(unary_union([ROAD,BLK]));kerb=ROAD.buffer(.24,join_style=1).intersection(PAVE);PAVE_=PAVE.difference(unary_union([kerb,R6]))
XPOL=[bx(u0,u1,v0,v1) for u0,u1,v0,v1,_ in XW]
TC=[]                                                                        # 점자블록: 보도 가운데 두 줄과 건널목 앞
def tacl(P,w=.3):TC.append(path(P,w))
for a,b in((-137.5,-131.),(-122.5,-79.6),(-70.,10.),(15.2,44.4),(54.6,146.5),(188.,202.5)):tacl([(a,9.6 if a<50 else 10.3),(b,9.6 if a<50 else 10.3)])
for a,b in((-138.5,-64.),(-53.5,33.),(43.5,148.),(187.,202.5)):tacl([(a,-8.05),(b,-8.05)])
for u,v0,v1 in((-142,7.3,9.),(-78,-8,-4.9),(-52.7,7.1,9.6),(-52.7,-8,-5.),(28.2,-8,-5.),(28.2,7.1,9.6),(61.6,7.1,10.3),(61.6,-8,-5.1),(149.2,8.3,10.3),(149.2,-8,-6.2)):tacl([(u,v0),(u,v1)]);tacl([(u-2,v0 if v0>0 else v1),(u+2,v0 if v0>0 else v1)],.6)
for e in EX_:tacl([(e.uc+(e.w2+e.w3)/2,e.vf),(e.uc+(e.w2+e.w3)/2,(9.6 if e.uc<50 else 10.3) if e.d>0 else -8.05)])
tac=unary_union(TC).intersection(PAVE_)
ground('zg_tac',tac,.3,.014);PV=PAVE_
N1=bx(-60.7,-43.9,6,13.4);ground('zdo_mos',PV.intersection(N1),2.4);ground('zdo_pave',PV.difference(N1),2.4);ground('zg_kerb',kerb,1.);ground('zdo_ltan',R6,2.4)
RED=unary_union([bx(111,144,5.4,7.4),bx(122,144,-4.95,-3.)]).intersection(road);BRK=bx(-66,-52,-46,-10.4).intersection(road);ground('zdo_btile',BRK,2.4);ground('zg_asph',road.difference(RED).difference(BRK),6.);ground('zdo_redl',RED,3.)
mk=lambda p,m='zg_line':ground(m,p.intersection(road),1.,.012,False)
def zebra(P,ax):
    a,b,c,d=P.bounds
    for t in np.arange((b if ax=='u' else a)+.25,(d if ax=='u' else c)-.2,.9):mk(P.intersection(bx(a-1,c+1,t,t+.45) if ax=='u' else bx(t,t+.45,b-1,d+1)))
for (u0,u1,v0,v1,a),P in zip(XW,XPOL):zebra(P,a)
SQ=unary_union([p.buffer(.25) for p in XPOL])
for p,q,w in XD:zebra(path([p,q],w).difference(SQ),'u')
for a,b in CENTER:us=np.arange(a,b,4.);mk(path([(u,float(cy(u))) for u in [*us,b]],.18))
for u,a,b in STOP:mk(bx(u-.22,u+.22,a,b))
for u0,u1 in BAYN:mk(unary_union([path([(u0,6.4),(u0,4.5),(u1,4.5),(u1,6.4)],.12)]))
for u0,u1 in BAYS:mk(path([(u0,-4.3),(u0,-2.4),(u1,-2.4),(u1,-4.3)],.12))
def cargo(u,v,s):
    """짐차 자리 글자. s는 글자 위쪽이 향하는 u 방향"""
    P4('zdo_at',[(u-s*1.3,v+s*.43,float(Fz(u,v))+.018),(u-s*1.3,v-s*.43,float(Fz(u,v))+.018),(u+s*1.3,v-s*.43,float(Fz(u,v))+.018),(u+s*1.3,v+s*.43,float(Fz(u,v))+.018)],None,uv=AO['cargo'],sub=(1,3))
for i,(a,b) in enumerate(BAYN):cargo((a+b)/2,5.45,-1)
for i,(a,b) in enumerate(BAYS):cargo((a+b)/2,-3.35,1)
for u,v in((-20,12.),(-90,-9.),(24,9.),(108,-3.9),(100,6.)):
    if road.contains(Point(u,v)):P_=Point(u,v).buffer(.33);mk(P_,'zg_steel');mk(P_.buffer(-.05),'zg_dark')
for s in(1,-1):                                                              # 네거리 가운데 모서리 표시
    mk(path([(166.8+s*2,.6),(166.8,.6),(166.8,.6+s*2)],.15))
for u in np.arange(-120,200,18.):                                            # 길가 빗물 쇠판
    for v in(np.interp(u,(68,80),(6.35,7.55)),np.interp(u,(66,80),(-4.3,-5.35))):
        p=bx(u,u+.6,v-.2,v+.2)
        if road.contains(p):mk(p,'zg_dark')
FARP=Polygon([(-420,-420),(480,-420),(480,420),(-420,420)]).difference(box(*GB));FARC=xy(0,0)
def farclip():
    """먼 배경 땅: 세계 좌표 x>110.4, y<380에서 만듦 범위 바깥만. 만든 범위의 가장자리 높이로 평평하게"""
    q=lambda x,y:tuple(np.array([(np.array([x,y])-O0)@DU,(np.array([x,y])-O0)@DV]));return Polygon([q(110.4,-20),q(640,-20),q(640,380),q(110.4,380)]).difference(Polygon([q(110,-30),q(132.1,-30),q(132.1,245),q(110,245)]))
FC=farclip().difference(box(*GB))
for i in range(-7,10):
    for j in range(-9,8):sheet('zg_asphb',FC.intersection(box(i*50,j*50,i*50+50,j*50+50)),lambda x,y:Fz(x,y)-.02,6.)
# ---------- 지하철 출구 계단
def Q3(mat,P,n,res=.14,uvm=1.8,col=False):
    P=np.array(P,float);k=np.cross(P[2]-P[0],P[3]-P[1]);P=P if k@np.array(n)>0 else P[[1,0,3,2]];P4(mat,P,res,(uvm,uvm),col=col)
def colq(P):P=[np.array(p,float) for p in P];B.col.append(np.array([[P[0],P[1],P[2]],[P[0],P[2],P[3]],[P[2],P[1],P[0]],[P[3],P[2],P[0]]]))
def exitstair(s):
    P=s.P;d=s.d;ND=(0,d,0);NB=(0,-d,0);UPN=(0,0,1);DN=(0,0,-1);RU=(1,0,0);LU_=(-1,0,0);w0,w1,w2,w3=s.w0,s.w1,s.w2,s.w3;um=lambda w:s.uc+w
    zc0=UL+2.5;clo=lambda q:zc0+max(0.,q-(s.sb-.4))/s.T*s.r;ztop=s.zm+2.65;cup=lambda q:max(ztop,min(s.zl+2.85,ztop+(s.sm-q)/s.T*s.r));clo_=lambda q:min(ztop,clo(q));W='zg_tilef';C='zg_white'
    Q3('zg_hall',[P(0,w0,UL),P(0,w1,UL),P(s.sb,w1,UL),P(s.sb,w0,UL)],UPN,.12,2.4)
    for i in range(s.n1):q=s.sb+i*s.T;z=UL+i*s.r;Q3('zg_step',[P(q,w0,z),P(q,w1,z),P(q,w1,z+s.r),P(q,w0,z+s.r)],NB,.12,1.2);Q3('zg_step',[P(q,w0,z+s.r),P(q,w1,z+s.r),P(q+s.T,w1,z+s.r),P(q+s.T,w0,z+s.r)],UPN,.12,1.2);Q3('zg_nose',[P(q-.003,w0,z+s.r+.003),P(q-.003,w1,z+s.r+.003),P(q+.045,w1,z+s.r+.003),P(q+.045,w0,z+s.r+.003)],UPN,None)
    Q3('zg_hall',[P(s.sm,w0,s.zm),P(s.sm,w3,s.zm),P(s.se,w3,s.zm),P(s.se,w0,s.zm)],UPN,.12,2.4)
    for i in range(s.n2):q=s.sm-i*s.T;z=s.zm+i*s.r;Q3('zg_step',[P(q,w2,z),P(q,w3,z),P(q,w3,z+s.r),P(q,w2,z+s.r)],ND,.12,1.2);Q3('zg_step',[P(q,w2,z+s.r),P(q,w3,z+s.r),P(q-s.T,w3,z+s.r),P(q-s.T,w2,z+s.r)],UPN,.12,1.2);Q3('zg_nose',[P(q+.003,w2,z+s.r+.003),P(q+.003,w3,z+s.r+.003),P(q-.045,w3,z+s.r+.003),P(q-.045,w2,z+s.r+.003)],UPN,None)
    gf=lambda w:float(Fz(um(w),s.vf));LF=[P(s.sf,w2,gf(w2)),P(s.sf,w3,gf(w3)),P(s.st,w3,s.zl),P(s.st,w2,s.zl)];Q3('zg_hall',LF,UPN,.12,2.4)
    # 벽과 천장
    def wall(w,qs,lo,hi,n):
        for a,b in zip(qs,qs[1:]):Q3(W,[P(a,w,lo(a)),P(b,w,lo(b)),P(b,w,hi(b)),P(a,w,hi(a))],n,.13)
    K1=sorted({0.,s.sb-.4,s.sb,*np.linspace(s.sb,s.sm,5)});K2=sorted({s.sf,s.st,*np.linspace(s.st,s.sm,5)});zlo=lambda q:s.z(q,0)-.2;zup=lambda q:(s.z(q,w3-.1) if q<s.sm else s.zm)-.2
    if s.sf>.01:pass
    wall(w0,K1,zlo,clo_,RU);wall(w1,K1,zlo,clo_,LU_);wall(w0,[s.sm,s.se],lambda q:s.zm-.1,lambda q:ztop,RU);wall(w2,K2,zup,cup,RU);wall(w3,K2,zup,cup,LU_);wall(w3,[s.sm,s.se],lambda q:s.zm-.1,lambda q:ztop,LU_)
    Q3(W,[P(s.se,w0,s.zm-.1),P(s.se,w3,s.zm-.1),P(s.se,w3,ztop),P(s.se,w0,ztop)],NB,.13);Q3('zdo_grey',[P(s.sm,w1,s.zm-.1),P(s.sm,w2,s.zm-.1),P(s.sm,w2,ztop),P(s.sm,w1,ztop)],ND,.1)
    for K,f,a,b in((K1,clo_,w0,w1),(K2,cup,w2,w3)):
        for p,q in zip(K,K[1:]):Q3(C,[P(p,a,f(p)),P(p,b,f(p)),P(q,b,f(q)),P(q,a,f(q))],DN,.15)
    Q3(C,[P(s.sm,w0,ztop),P(s.sm,w3,ztop),P(s.se,w3,ztop),P(s.se,w0,ztop)],DN,.15)
    # 손잡이, 등, 표지
    for w in(w0+.07,w1-.07):
        for h in(.85,.62):tube('steel',[P(s.sb-.35,w,UL+h),P(s.sb,w,UL+h),P(s.sm,w,s.zm+h),P(s.sm+.25,w,s.zm+h)],.02,8)
    for w in(w2+.07,w3-.07):
        for h in(.85,.62):tube('steel',[P(s.sm+.25,w,s.zm+h),P(s.sm,w,s.zm+h),P(s.st,w,s.zl+h),P(s.st-.3,w,s.zl+h)],.02,8)
    m0,m1=0.,(w2+w3)/2
    for q,w,f in([(q,m0,clo_) for q in(.45,s.sb+1.3,s.sb+3.6)]+([(s.sf+.7,m1,cup)] if s.sf<-1 else [])+[(s.sm-1.2,m1,cup),(s.sm-3.6,m1,cup),(max(s.st-.3,s.sf+.6),m1,cup)]+[(s.sm+.9,w,lambda q:ztop) for w in(m0,m1)]):z=f(q);tube('tube',[P(q,w-.62,f(q)-.05),P(q,w+.62,f(q)-.05)],.03,8);LAMPS.append((*P(q,w)[:2],z-.14,3))
    F=Face(P(s.se-.0,w3-.05 if d>0 else w0+.05)[:2],P(s.se,w0+.05 if d>0 else w3-.05)[:2]);F=F if F.n@np.array([0,-d])>0 else Face(F.b,F.a);[F.pan('p%d'%((int(abs(s.uc))+j)%12),F.L*t,.95,1.33,s.zm+.95,lit=False) for j,t in enumerate((.2,.8))];q=AO['x'+s.k];F.box('zg_steel',F.L/2-.53,F.L/2+.53,0,.03,s.zm+2.07,s.zm+2.48);F.q('zdo_lit',F.L/2-.5,F.L/2+.5,s.zm+2.1,s.zm+2.45,.036,uv=(q[0],q[1],q[0]+(q[2]-q[0])*.66,q[3]))
    # 충돌면
    e=.08;colq([P(-.1,w0-e,UL),P(-.1,w1+e,UL),P(s.sb,w1+e,UL),P(s.sb,w0-e,UL)]);colq([P(s.sb,w0-e,UL),P(s.sb,w1+e,UL),P(s.sm,w1+e,s.zm),P(s.sm,w0-e,s.zm)]);colq([P(s.sm,w0-e,s.zm),P(s.sm,w3+e,s.zm),P(s.se+e,w3+e,s.zm),P(s.se+e,w0-e,s.zm)]);colq([P(s.sm,w2-e,s.zm),P(s.sm,w3+e,s.zm),P(s.st,w3+e,s.zl),P(s.st,w2-e,s.zl)]);colq([P(s.st,w2-e,s.zl),P(s.st,w3+e,s.zl),P(s.sf-.12,w3+e,gf(w3)),P(s.sf-.12,w2-e,gf(w2))])
    V=lambda a,b,z0,z1:cw(a[:2],b[:2],z0,z1)
    B7=s.k=='B7';lt=min(ztop+.5,s.g-.12) if B7 else ztop+.5;V(P(0,w0),P(s.se,w0),UL-.3,lt);q0=max(0.,s.sf);V(P(0,w1),P(s.sm,w1),UL-.3,2.4);V(P(q0,w1),P(s.sm,w1),UL-.3,lt if B7 else 8.6);V(P(s.sf+5.2 if B7 else q0,w1),P(s.sm,w1),UL-.3,8.6);V(P(s.sm,w1),P(s.sm,w2),s.zm-.3,ztop+.5);V(P(s.sf,w2),P(s.sm,w2),UL-1.,8.6);V(P(s.sf,w3),P(s.se,w3),UL-1.,8.6);V(P(s.se,w0),P(s.se,w3),s.zm-.3,ztop+.5)
for e in EX_:exitstair(e)
for e in EX_:                                                                # 길에서 보이는 출구 표지
    m=e.uc+(e.w2+e.w3)/2;a,b=(m-e.W/2,m+e.W/2);F=Face((a,e.vf),(b,e.vf)) if e.d>0 else Face((b,e.vf),(a,e.vf));g=float(Fz(m,e.vf));k=(.95 if e.k in('A2','A4') else .16);F.pan('x'+e.k,F.L*.5,2.1,.49,g+(3.35 if k>.5 else 3.0),o=k,lit=True,frame=None);F.box('zg_steel',0,F.L,-.02,.03,g+2.86,g+2.94,'fbt');[F.box('zg_steel',x,x+.06,-.08,.02,g-.05,g+2.9,'flr') for x in(0,F.L-.06)]
# ---------- 길가 물건
def lampq(u,v,s):
    """갈색 기둥 끝에 스포트 두 개"""
    z=float(Fz(u,v));B.lathe('zdo_bronze',u,v,[(.16,z-.1),(.16,z+.05),(.16,z+1.1)],12);B.lathe('zdo_bronze',u,v,[(.16,z+1.1),(.09,z+1.12),(.075,z+7.8),(.02,z+7.9)],12)
    for t in(-1,1):tube('zdo_bronze',[(u,v,z+7.2),(u+t*.35,v-s*.5,z+7.35)],.035,6);c=np.array([u+t*.4,v-s*.6,z+7.3]);tube('zdo_bronze',[c+(0,s*.18,.1),c-(0,s*.18,.1)],.15,10);tube('zg_white',[c-(0,s*.18,.1),c-(0,s*.186,.103)],.12,10)
    tube('zdo_bronze',[(u,v,z+5.1),(u,v+s*.9,z+5.15)],.03,6);obs(Point(u,v).buffer(.22,quad_segs=2))
LP=[(-136.1,7.2),(-113.7,7.3),(-87.3,7.4),(-67.6,7.4),(-135.3,-5.1),(-113.6,-5.1),(-93.8,-5.1),(-129.7,20.6),(-122.6,22.),(-70.,17.5)]+[(u,7.3) for u in(-38.,-13.,8.8,31.,56.)]+[(u,8.5) for u in(82.,107.,132.)]+[(u,-5.3) for u in(-70,-42.,-20.,8.,30.,56.)]+[(u,-6.4) for u in(82.,108.,133.,196.)]+[(196.,8.5)]
for u,v in LP:lampq(u,v,1 if v>0 else -1)
TREES=[(-132.6,7.8),(-111.3,7.9),(-108.1,7.8),(-85.9,7.8),(-91.6,-5.6),(-95.3,-5.6),(-119.3,-5.6),(-123.1,-5.6),(-42.,7.9),(-18.5,7.9),(3.5,7.9),(20.5,7.9),(122.,9.),(94.,9.),(72.5,9.),(113.,-6.9),(74.,-6.6),(-33.,-5.7),(18.,-5.8)]
for i,(u,v) in enumerate(TREES):
    z=float(Fz(u,v));tree(u,v,z,6.2+1.3*(i%3),1.55+.25*(i%2),300+i,('zg_leaf2','zg_leaf'));ground('zg_soil',bx(u-.55,u+.55,v-.55,v+.55).intersection(PAVE_.difference(tac)),1.,.008,False);F=Face((u-.6,v-.6),(u+.6,v-.6));[Face(a,b).box('zdo_bronze',0,1.2,-.06,0,z-.05,z+.10,'fkt') for a,b in(((u-.6,v-.6),(u+.6,v-.6)),((u+.6,v-.6),(u+.6,v+.6)),((u+.6,v+.6),(u-.6,v+.6)),((u-.6,v+.6),(u-.6,v-.6)))];obs(bx(u-.62,u+.62,v-.62,v+.62))
# 쇠말뚝과 사슬
CL=unary_union([p.buffer(.5) for p in XPOL]+[path([p,q],w+.6) for p,q,w in XD]+[Point(u,v).buffer(.9) for u,v in TREES+LP]+[bx(e.uc+e.w2-.3,e.uc+e.w3+.3,-9,9) for e in []])
def bollards(u0,u1,vf,step=2.7,s=1):
    pts=[(u,float(vf(u))) for u in np.arange(u0,u1,step)];pv=None
    for u,v in pts:
        if CL.contains(Point(u,v)) or not PAVE.contains(Point(u,v)):pv=None;continue
        z=float(Fz(u,v));B.lathe('steel',u,v,[(.057,z-.05),(.057,z+.04),(.057,z+.80),(.045,z+.85),(.001,z+.86)],10);B.lathe('zdo_dkm',u,v,[(.0585,z+.62),(.0585,z+.70)],10);obs(Point(u,v).buffer(.1,quad_segs=2))
        if pv and pv[3]%4!=3:a=np.array(pv[:3]);b=np.array([u,v,z]);tube('zg_steel',[a+(b-a)*t+(0,0,.70-.16*sin(np.pi*t)) for t in np.linspace(0,1,7)],.012,5);obs(path([a,b],.06))
        pv=(u,v,z,(pv[3]+1 if pv else 0))
kn=lambda u:np.interp(u,(68,80,230),(7.05,8.25,8.05));ks=lambda u:np.interp(u,(66,80),(-4.95,-6.05))
for a,b in((-122,-82.5),(-68,8.),(17.5,42.),(57.,150.),(187,203)):bollards(a,b,kn)
for a,b in((-139,-66),(-51,30.),(45,150.),(187,203)):bollards(a,b,ks)
def signal(x,y,ang,L=5.,key=None):
    z=float(Fz(x,y));tube('zdo_bronze',[(x,y,z-.1),(x,y,z+7.)],.11,10);d=np.array([cos(ang),sin(ang)]);n=np.array([-d[1],d[0]]);tube('zdo_bronze',[(x,y,z+5.4),(*(np.array([x,y])+d*L),z+5.7)],.06,8);obs(Point(x,y).buffer(.25,quad_segs=2))
    for s in(1,-1):
        F=Face(np.array([x,y])+d*(L-1.4 if s>0 else L)+n*.1*-s,np.array([x,y])+d*(L if s>0 else L-1.4)+n*.1*-s);F.box('zdo_bronze',0,1.3,-.1,.05,z+5.45,z+5.87,'flrtb')
        for i,m in enumerate(('zg_dark','zg_dark','lampr')):q=F.p(.24+i*.41,.055,z+5.66);t=np.linspace(0,2*np.pi,17);V=np.array([q+np.r_[F.d*cos(v)*.15,0]+np.array([0,0,.15*sin(v)]) for v in t]);B.addfix(m,np.r_[V,[q]],np.tile(np.r_[F.n,0],(18,1)),np.zeros((18,2)),[[k,k+1,17] for k in range(16)])
        if key:c=L-3.;G=Face(np.array([x,y])+d*(c-.9 if s>0 else c+.9)+n*.09*-s,np.array([x,y])+d*(c+.9 if s>0 else c-.9)+n*.09*-s);G.box('zg_steel',0,1.8,-.05,0,z+5.35,z+5.83,'flrtb');G.pan(key,.9,1.76,.46,z+5.36,o=.004,frame=None)
    F=Face((x-.16,y-.14),(x+.16,y-.14))                                       # 걷는 사람용 신호
    for F in(Face((x-.18,y-.15),(x+.18,y-.15)),Face((x+.18,y+.15),(x-.18,y+.15))):F.box('zg_dark',0,.36,-.1,.1,z+2.5,z+3.3,'flrtb');F.q('lampr',.08,.28,z+2.95,z+3.2,.105,sub=(1,1))
for u,v,a,L,k in((-137.6,7.4,-1.57,5.,None),(-122.4,-5.2,1.57,5.,None),(-82.4,7.3,-1.57,5.,'street0'),(-65.8,-5.2,1.57,5.,'street0'),(-48.8,7.4,-1.57,5.,'street0'),(21.6,7.3,-1.57,5.,None),(33.4,-5.2,1.57,5.,None),(56.4,7.2,-1.57,5.,None),(144.,8.6,-1.57,6.,'street1'),(191.2,-6.4,1.57,6.,'street1'),(156.,17.2,0.,6.,'street0'),(178.8,-13.8,3.14,6.,'street0')):signal(u,v,a,L,k)
for u,v,k,w,h,z,a in((-121.4,8.2,'noent',.6,.6,2.2,1.57),(-70.4,8.6,'noent',.6,.6,2.2,-1.57),(15.6,8.,'noent',.5,.5,2.2,-1.57),(-102.5,7.4,'park',.5,.5,2.2,3.1),(-29.,7.5,'park',.5,.5,2.2,3.1),(-28.,-5.4,'park',.5,.5,2.2,0.),(99.,-6.6,'park',.5,.5,2.2,0.),(88.5,-6.7,'bus',.7,.7,1.9,0.),(95.6,8.9,'bus',.7,.7,1.9,3.14)):pole_sign(u,v,k,w,h,z,a)
for u,v in((88.5,-7.6),(95.1,10.9)):                                          # 버스 정류장 시각표
    z=float(Fz(u,v));F=Face((u-.5,v),(u+.5,v)) if v>0 else Face((u+.5,v),(u-.5,v));F.box('zg_steel',0,1.,-.1,.0,z-.05,z+2.1,'flrtk');F.pan('map',.5,.86,1.1,z+.8,o=.01,frame=None);obs(F.poly(-.05,1.05,-.15,.05))
for u,v,s in((-104.,8.,1),(-88.6,-6.2,-1),(-15.5,8.4,1),(64.5,8.4,1),(100.5,-7.4,-1)):     # 배전함
    z=float(Fz(u,v));F=Face((u-.55,v-.22),(u+.55,v-.22));F.box('zg_metal',0,1.1,-.45,0,z-.05,z+1.35,'flrtk',.2);obs(F.poly(-.03,1.13,-.48,.03))
u,v=64.3,-7.4;z=float(Fz(u,v));F=Face((u+.25,v+.2),(u-.25,v+.2));F.box('zg_red',0,.5,-.45,0,z+.35,z+1.35,'flrtk',.1);F.box('zg_dark',.22,.28,-.26,-.2,z-.05,z+.35,'flrk');F.box('zg_dark',.08,.42,0,.012,z+1.08,z+1.14,'f');obs(F.poly(-.03,.53,-.48,.03))      # 우체통
u,v=92.5,-7.6;z=float(Fz(u,v));F=Face((u+.45,v+.45),(u-.45,v+.45));obs(F.poly(0,.9,-.9,0));K_=[F.p(a,o,0)[:2] for a,o in((0,0),(.9,0),(.9,-.9),(0,-.9))]                                                                 # 전화 부스
for i in range(4):G=Face(K_[i],K_[(i+1)%4]);G=G if G.n@(F.p(.45,-.45,0)[:2]-G.a)<0 else Face(G.b,G.a);G.q('kglasst',.04,.86,z+.15,z+2.15,0);[G.box('zg_steel',a,a+.05,-.05,.005,z-.05,z+2.2,'flrk') for a in(0,.85)];G.box('zg_steel',0,.9,-.05,.02,z+2.15,z+2.35,'fbk')
sheet('zg_steel',F.poly(0,.9,-.9,0),z+2.35);F.box('zdo_grn',.3,.6,-.75,-.6,z+.9,z+1.5,'flrtbk')
exec(open(ZDIR+'/truck.py').read())
CARS=[(-111,5.4,180,'taxi_black'),(-102,5.4,180,'van_white'),(-122.5,-3.3,0,'van_white'),(-114.2,-3.3,0,'taxi_black'),(-42.6,5.4,180,'van_white'),(-13.6,5.4,180,'taxi_green'),(-36.8,-3.3,0,'taxi_black'),(-19.8,-3.3,0,'van_white'),(1.8,-3.3,0,'taxi_yellow'),(81.5,-4.1,0,'van_white'),(74.4,3.6,180,'taxi_black'),(-88.5,3.2,180,'taxi_yellow'),(104.,-1.6,0,'taxi_green'),(128.,3.6,180,'van_white'),(140.,3.9,180,'taxi_black'),(66.,-1.6,0,'taxi_black'),(197,-2.4,0,'taxi_black'),(201.,4.4,180,'van_white')]
for u,v,a,k in CARS:PP.place(B,k,u,v,a,float(Fz(u,v)),False);t=rad(a);obs(path([(u-2.4*cos(t),v-2.4*sin(t)),(u+2.4*cos(t),v+2.4*sin(t))],2.))
for u,v,a,L,H in((-28.2,-3.35,0,5.4,3.),(-5.2,5.4,180,5.2,2.9),(116.,3.7,180,6.2,3.2)):truck(u,v,rad(a),L,1.95,H)
bus(100.,5.2,np.pi,'zg_bus2')
for u,v in((-104.4,10.8),(-30.,-9.4),(131.,-9.8)):PP.place(B,'cone',u,v,0,float(Fz(u,v)),True);obs(Point(u,v).buffer(.25,quad_segs=2))
