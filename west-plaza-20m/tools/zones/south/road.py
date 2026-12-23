"""고슈카이도 길(지상): 양쪽 보도, 차도, 횡단보도, 앞뒤 건물 겉모습, 육교, 배경 건물, 하늘. u 동쪽, v 북쪽"""
# ==================== 땅 높이(도쿄도 점군에서 계산한 해발에서 44.55를 뺌)
ip=lambda x,k:np.interp(x,[a for a,_ in k],[b for _,b in k])
KP=[(-260,42.),(-160,43.),(-100,43.6),(-76,43.75),(-70,43.8),(-40,44.05),(-10,44.25),(5,44.3),(35,44.15),(65,43.85),(80,43.55),(110,42.4),(160,40.),(260,38.)]
PR_=lambda u:ip(u,KP)-44.55
NN=lambda u:np.where((u<-84)|(u>80),PR_(u)+.1,ip(u,[(-84,-.65),(-70,-.55),(0,-.55),(15,-.36),(45,-.36),(54,-.55),(76,-.55),(80,-.8)]))
SS=lambda u:np.where((u<-66)|(u>80),PR_(u)+.3,ip(u,[(-66,-.40),(-61.5,0),(68,0),(80,-.7)]))
def gz(u,v):
    u,v=np.asarray(u,float),np.asarray(v,float);p=PR_(u);n,s=NN(u),SS(u);k=[(-70.2,s),(-57.5,p+.27),(-44.,p+.20),(-31.5,p+.15),(-20.2,n)]
    r=np.where(v<=-70.2,s,n)
    if TERR:r=np.where((v<=-70.2)&(u<-57),s+(ip(u,[(-78.4,.05),(-66.6,.05),(-61.5,0.),(-57.5,0.)])-s)*np.clip((-70.2-v)/8.,0,1),r)
    for (a,za),(b,zb) in zip(k,k[1:]):m=(v>=a)&(v<=b);r=np.where(m,za+(zb-za)*(v-a)/(b-a),r)
    return r
cN=lambda u:ip(u,[(-260,-44.),(-100,-34.8),(-76,-33.5),(64.6,-30.3),(90,-27.6),(130,-24.),(260,-21.)])
cS=lambda u:ip(u,[(-260,-69.5),(-160,-66.),(-76,-60.7),(-59.4,-57.4),(-43,-54.5),(-20,-54.),(38,-54.),(65.5,-51.2),(90,-47.5),(130,-44.),(260,-41.)])
cM=lambda u:ip(u,[(-260,-56.),(-76,-46.),(-50,-44.6),(40,-44.1),(65,-40.8),(90,-37.4),(130,-34.),(260,-31.)])
UX=np.unique(np.r_[np.arange(-260,-90,20),np.arange(-90,90.1,5.),np.arange(90,261,20),-76,-59.4,-43,38,64.6,65.5])
CW0,CW1=-43.7,-31.4                                                                       # 횡단보도(항공사진으로 계산)
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
rr=lambda u,v:ss(1-np.maximum(np.maximum(CW0-u,u-CW1)-.2,0)/1.6)*ss(1-np.maximum(np.minimum(np.abs(v-cN(u)),np.abs(v-cS(u))),0)/3.)
gd=lambda u,v:gz(u,v)-.15+.145*rr(u,v)                                                    # 차도 면: 보도보다 15cm 낮고 횡단보도 어귀에서만 같은 높이
def band(f0,f1,u0,u1):
    u=np.r_[u0,UX[(UX>u0)&(UX<u1)],u1];return PG([(a,float(f0(a))) for a in u]+[(a,float(f1(a))) for a in u[::-1]])
K_=lambda c:(lambda u:np.full(np.shape(u),float(c)))
off=lambda f,d:(lambda u:f(u)+d)
UW,UE=-78.4,75.6;vN,vS=-20.2,-70.2
for u0,u1,rs,cl in((UW,UE,.22,2.5),(-260,UW,1.2,10.),(UE,260,1.2,10.)):
    near=u0==UW;kw=dict(res=rs,cell=cl)
    gflat('zu_asph',band(cN,K_(vN),u0,u1),gz,collide=near,**kw)
    gflat('zu_asph',band(K_(vS),cS,u0,u1),gz,collide=near,**kw)
    mid=band(cS,cN,u0,u1);rn=band(off(cN,-3.4),off(cN,-.35),u0,u1);rs_=band(off(cS,.35),off(cS,3.5),u0,u1);rs_=rs_.difference(box(CW0,-70,CW1,-20)) if near else rs_;rn=rn.difference(box(CW0,-70,CW1,-20)) if near else rn
    gflat('zu_red',rn,gd,**kw);gflat('zu_red',rs_,gd,**kw);gflat('zu_road',mid.difference(rn).difference(rs_),gd,collide=near,**kw)
    if near:
        for q in(rn,rs_):
            for p in polys(q):v,f=tri(p);B.col.append(np.c_[C(v[:,0],v[:,1]),gd(v[:,0],v[:,1])][f])
    # 연석과 가운데 분리대
    us=np.r_[u0,UX[(UX>u0)&(UX<u1)],u1]
    if near:us=np.unique(np.r_[us,np.arange(CW0-2.,CW1+2.1,.5)])
    for a,b in zip(us,us[1:]):
        for f,h,o in((cN,-1,.22),(cS,1,-.22)):
            A,E=(a,float(f(a))),(b,float(f(b)));q4('zu_curb',[(*A,float(gd(*A))-.02),(*E,float(gd(*E))-.02),(*E,float(gz(*E))+.004),(*A,float(gz(*A))+.004)],(0,h,0),None,None,1.)
            q4('zu_curb',[(*A,float(gz(*A))+.004),(*E,float(gz(*E))+.004),(E[0],E[1]+o,float(gz(*E))+.004),(A[0],A[1]+o,float(gz(*A))+.004)],(0,0,1),None,None,1.)
        if a>=CW0-1.4 and b<=CW1+1.4:continue
        A,E=(a,float(cM(a))),(b,float(cM(b)))
        for o0,o1 in((-.5,.5),):
            zt=lambda q:float(gd(*q))+.22
            q4('zu_asph',[(A[0],A[1]+o0,zt(A)),(E[0],E[1]+o0,zt(E)),(E[0],E[1]+o1,zt(E)),(A[0],A[1]+o1,zt(A))],(0,0,1),.3 if near else None,None,3.)
            for o,h in((o0,-1),(o1,1)):q4('zu_curb',[(A[0],A[1]+o,zt(A)-.26),(E[0],E[1]+o,zt(E)-.26),(E[0],E[1]+o,zt(E)),(A[0],A[1]+o,zt(A))],(0,h,0),.2 if near else None,None,1.)
for e,h in((CW0-1.4,1),(CW1+1.4,-1)):v=float(cM(e));q4('zu_curb',[(e,v-.5,float(gd(e,v))-.04),(e,v+.5,float(gd(e,v))-.04),(e,v+.5,float(gd(e,v))+.22),(e,v-.5,float(gd(e,v))+.22)],(h,0,0))
# 노면 표시: 횡단보도, 정지선, 차선, 화살표
MK=lambda g,dz=.006:gflat('zu_mark',g,gd,dz,res=.25)
for v in np.arange(-54.6,-32.,.90):MK(box(CW0,v,CW1,v+.45))
def lane(o,ref,u0,u1,dash=True,w=.14):
    a=u0
    while a<u1:
        b=min(u1,a+(5. if dash else 12.));m=(a+b)/2
        if b<CW0-3.5 or a>CW1+3.5:MK(PG([(a,float(ref(a))+o-w/2),(b,float(ref(b))+o-w/2),(b,float(ref(b))+o+w/2),(a,float(ref(a))+o+w/2)]))
        a=b+(5. if dash else 0.)
for o in(3.6,):lane(o,cS,-78,75);
lane(6.7,cS,-20,75);lane(-3.5,cN,-78,75);lane(-6.7,cN,-78,75);lane(.72,cM,-78,75,False);lane(-.72,cM,-78,75,False)
MK(PG([(CW0-3.,float(cS(CW0))+.5),(CW0-2.55,float(cS(CW0))+.5),(CW0-2.55,-45.4),(CW0-3.,-45.4)]));MK(PG([(CW1+2.55,-43.4),(CW1+3.,-43.4),(CW1+3.,float(cN(CW1))-.5),(CW1+2.55,float(cN(CW1))-.5)]))
def arrw(u,v,d,k=0):
    """직진 화살표. d: +1 동쪽"""
    P=[(-2.4,-.08),(.6,-.08),(.6,-.38),(2.4,0),(.6,.38),(.6,.08),(-2.4,.08)];MK(PG([(u+d*a,v+b) for a,b in P]).buffer(0))
for u in(-66,-10,22,54):arrw(u,float(cS(u))+5.2,1);arrw(u,float(cS(u))+8.2,1);arrw(u,float(cN(u))-5.1,-1);arrw(u,float(cN(u))-9.,-1)
# 배수로(사진의 격자 뚜껑)
for u in(-58.,8.,62.):gflat('zu_dgrey',box(u-.35,float(cS(u))+.1,u+.35,float(cN(u))-.1).difference(LineString([(a,float(cM(a))) for a in(-80,-50,40,65,80)]).buffer(.52)),gd,.004,res=.3)
# 노란 유도 블록
gt_=lambda pts,w=.30:[_gt(p,q,w) for a,b in zip(pts,pts[1:]) for p,q in split(a,b,3.)]
def _gt(p,q,w):e=(q-p)/np.hypot(*(q-p));f=np.array([-e[1],e[0]])*w/2;gflat('zu_tac',PG([tuple(p-f),tuple(q-f),tuple(q+f),tuple(p+f)]),gz,.007,res=.25,um=.6)
gt_([(-78.,-23.4),(-37.5,-23.4),(75.,-23.4)]);gt_([(-37.5,-23.6),(-37.5,float(cN(-37.5))+.5)]);gt_([(-37.5,float(cS(-37.5))-.5),(-37.5,-71.5)])
for f,s in((cN,.45),(cS,-.45)):gflat('bdots',box(CW0,float(f(-37.5))+s-.3,CW1,float(f(-37.5))+s+.3),gz,.007,res=.3,um=.3)
def tb(m_,a,b,r,n=8,k=8):
    a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);e=min(.45/L,.3);B.tube(m_,M([a*(1-t)+b*t for t in np.r_[0,np.linspace(e,1-e,k),1]]),r,n)
# ==================== 울타리, 가로등, 신호등, 화분, 차
def zt(q):return float(gz(*q))
def fence(f,o,u0,u1,mat='zu_brown',bars=(.35,.62,.90,1.10)):
    us=np.r_[np.arange(u0,u1,2.),u1];pt=[(u,float(f(u))+o) for u in us]
    for z in bars:B.tube(mat,M([(*q,zt(q)+z) for q in pt]),.03 if z>1 else .02,7)
    for q in pt:B.tube(mat,M([(*q,zt(q)),(*q,zt(q)+1.10)]),.034,7)
    for a,b in zip(pt,pt[1:]):solid(a,b,min(zt(a),zt(b))-.1,2.)
fence(cN,.50,UW,CW0-.4);fence(cN,.50,CW1+.4,UE);fence(cS,-.50,UW,CW0-.4);fence(cS,-.50,CW1+.4,UE)
def disc(h):
    p=C(*h);return p
def post(q,h=10.,d=1,arm=2.2):
    p=C(*q);z=zt(q);B.lathe('zu_pole',p[0],p[1],[(.13,z),(.13,z+.9),(.085,z+1.),(.055,z+h),(.001,z+h)],14,collide=True)
    for a in(d,):
        B.tube('zu_pole',M([(q[0],q[1],z+h-.9),(q[0],q[1]+a*arm*.6,z+h-.25),(q[0],q[1]+a*arm,z+h-.15)]),.035,8);bx('zu_pole',q[0]-.16,q[0]+.16,min(q[1]+a*arm,q[1]+a*(arm+.75)),max(q[1]+a*arm,q[1]+a*(arm+.75)),z+h-.22,z+h-.08,'NSEWT');bx('zu_white',q[0]-.12,q[0]+.12,min(q[1]+a*arm,q[1]+a*(arm+.7)),max(q[1]+a*arm,q[1]+a*(arm+.7)),z+h-.225,z+h-.22,'D')
    sol(box(q[0]-.2,q[1]-.2,q[0]+.2,q[1]+.2))
for u in(-66,-48.5,-8,18,44,70):post((u,float(cN(u))+1.05),10.,-1)
for u in(-68,-26,-2,24,50):post((u,float(cS(u))-1.05),10.,1)
def signal(q,d,walk):
    """신호등: d를 보는 앞면. walk: 보행 신호"""
    p=C(*q);z=zt(q);h=3.3 if walk else 6.2;B.lathe('zu_grey',p[0],p[1],[(.10,z),(.08,z+h),(.001,z+h)],12,collide=True);sol(box(q[0]-.2,q[1]-.2,q[0]+.2,q[1]+.2));F=FR(q[0],q[1],d,z)
    if walk:F.box('zu_pole',-.20,.20,-.34,-.1,2.35,3.15,'xXyYzZ');F.quad('zu_led',(-.13,-.345,2.80),(.26,0,0),(0,0,.27));F.quad('zu_black',(-.13,-.345,2.43),(.26,0,0),(0,0,.27))
    else:
        F.tube('zu_grey',[(0,0,5.9),(2.6,0,6.1)],.05,8);F.box('zu_pole',1.6,2.85,-.24,-.05,5.75,6.2,'xXyYzZ')
        for i,m_ in enumerate(('zu_ledg','zu_black','zu_black')):F.quad(m_,(1.68+i*.38,-.245,5.82),(.30,0,0),(0,0,.30))
for u in(CW0-.9,CW1+.9):signal((u,float(cN(u))+.95),'S',True);signal((u,float(cS(u))-.95),'N',True)
signal((CW1+2.6,float(cN(CW1))+1.0),'E',False);signal((CW0-2.6,float(cS(CW0))-1.0),'W',False)
rg_=np.random.default_rng(5)
def cone_tree(u,v,h=1.9):
    p=C(u,v);z=zt((u,v));B.lathe('zu_pot',p[0],p[1],[(.40,z),(.52,z+.5),(.52,z+.56),(.44,z+.56)],20,collide=True);B.lathe('zu_leaf',p[0],p[1],[(.30,z+.56),(.48,z+.75),(.40,z+1.1),(.26,z+1.6),(.10,z+.56+h),(.001,z+.70+h)],14);sol(Point(u,v).buffer(.62,quad_segs=3))
for u in np.arange(-23,62,5.6):cone_tree(u,float(cS(u))-1.35,1.5+.6*rg_.random())
def car(name,u,v,d):
    q=C(u,v);D=DS[d] if d in DS else d;PP.place(B,name,q[0],q[1],PP.facing(*dirv(u,D)[:2]),float(gd(u,v)))
for nm,u,o,s in(('taxi_black',-50.,5.2,0),('van_white',-51.,8.4,0),('taxi_yellow',-58.5,5.2,0),('taxi_green',-66.,8.4,0),('van_white',40.,5.2,0),('taxi_black',52.,8.4,0),('taxi_yellow',9.,8.4,0)):car(nm,u,float(cS(u))+o,'S')
for nm,u,o in(('taxi_black',-24.6,-5.1),('van_white',-25.,-8.6),('taxi_green',-31.6+14,-5.1),('taxi_yellow',-16.6,-8.6),('van_white',28.,-5.1),('taxi_black',60.,-8.4)):car(nm,u,float(cN(u))+o,'N')
# 가운데 분리대의 파란 표지
for u in(-50.,14.):
    v=float(cM(u));z=float(gd(u,v))
    for o in(-.18,.18):B.tube('zu_pole',M([(u,v+o,z),(u,v+o,z+3.6)]),.05,8)
    for d in 'EW':F=FR(u,v,d,z);F.box('zu_grey',-.4,.4,-.05,0,2.0,3.6,'xXyzZ');F.quad('zu_atday',(-.36,-.055,2.05),(.72,0,0),(0,0,.18),uv=AZ['road']);F.quad('bluem',(-.36,-.055,2.3),(.72,0,0),(0,0,1.24))
# 걷는 곳의 끝: 접이식 울타리(임시)
def barrier(p,q):
    a,b=np.array(p,float),np.array(q,float);L=np.hypot(*(b-a));n=int(np.ceil(L/1.9));d=(b-a)/L
    for i in range(n):
        s0=a+d*(L*i/n+.06);s1=a+d*(L*(i+1)/n-.06);z0,z1=zt(s0),zt(s1)
        for h in(.12,.98):B.tube('steel',M([(*s0,z0+h),(*s1,z1+h)]),.022,8)
        for s,z in((s0,z0),(s1,z1)):B.tube('steel',M([(*s,z),(*s,z+.98)]),.022,8)
        for t in np.linspace(.1,.9,9):s=s0*(1-t)+s1*t;z=z0*(1-t)+z1*t;B.tube('steel',M([(*s,z+.12),(*s,z+.98)]),.008,5)
    solid(tuple(a),tuple(b),-1.2,2.2)
barrier((UW+.3,vN-.1),(UW+.3,float(cN(UW))+.5));barrier((UW+.3,float(cS(UW))-.5),(UW+.3,-78.4));barrier((UE-.3,vN-.1),(UE-.3,float(cN(UE))+.5));barrier((UE-.3,float(cS(UE))-.5),(UE-.3,vS+.1));None if TERR else barrier((UW+.3,-78.4),(-57.6,-78.4))
for u in(CW0-.15,CW1+.15):solid((u,float(cN(u))+.6),(u,float(cS(u))-.6),-1.2,2.4)            # 횡단보도 옆으로는 나가지 못한다(보이지 않음)
WALKN=PG([(UW+.32,vN),(UW+.32,float(cN(UW))+.52)]+[(u,float(cN(u))+.52) for u in UX[(UX>UW+1)&(UX<UE-1)]]+[(UE-.32,float(cN(UE))+.52),(UE-.32,vN)])
WALKS=PG([(UW+.32,float(cS(UW))-.52)]+[(u,float(cS(u))-.52) for u in UX[(UX>UW+1)&(UX<UE-1)]]+[(UE-.32,float(cS(UE))-.52),(UE-.32,vS),(UW+.32,vS)])
CROSS=PG([(CW0-.13,float(cN(CW0))+.6),(CW1+.13,float(cN(CW1))+.6),(CW1+.13,float(cS(CW1))-.6),(CW0-.13,float(cS(CW0))-.6)])
# ==================== 북쪽 건물 앞면
def bnd(mat,u0,u1,v,z0,z1,h,um,res=.5):wall(mat,(u0,v),(u1,v),z0,z1,(0,h),res,um,False,z0,8.)
def ledge(mat,u0,u1,v,h,d,z0,z1):bx(mat,u0,u1,*sorted((v,v+h*d)),z0,z1,('S' if h<0 else 'N')+'EWTD',.4,2.,False,step=8.)
HO=Z(4.48)                                                                               # JR 남쪽 출구 홀의 트인 앞면 위쪽
bnd('zu_wpanel',-55.,14.,vN,HO,Z(8.6),-1,(4.,2.2));ledge('zu_white',-55.,14.,vN,-1,1.0,Z(8.55),Z(9.2));bnd('zu_wpanel',-55.,14.,vN,Z(9.2),Z(11.),-1,(4.,2.2));ledge('zu_ceilg',-50.,14.,vN,-1,1.25,Z(4.55),Z(4.85));ledge('zu_green',-50.,14.,vN,-1,1.27,Z(4.85),Z(4.98))
for u in np.arange(-49.,14.,3.):bx('zu_lampbox',u-.5,u+.5,vN-.75,vN-.65,Z(4.53),Z(4.55),'DNSEW')
for u0,u1,k in((-46,-37,'wide0'),(-33,-24,'wide1'),(-12,-5,'wide0')):F=FR((u0+u1)/2,vN,'S',Z(5.4));w=u1-u0;F.box('zu_dgrey',-w/2-.1,w/2+.1,-.12,0,-.1,w*.32+.1,'xXyzZ');F.quad('zu_atday',(-w/2,-.125,0),(w,0,0),(0,0,w*.32),uv=AZ[k],sub=(6,2))
F=FR(-34.,-18.6,'S',Z(11.4));F.box('zu_grey',-8.,8.,.05,.25,-.1,2.55,'xXyYzZ');F.quad('zu_atday',(-7.9,.04,0),(15.8,0,0),(0,0,2.45),uv=AZ['stn'],sub=(10,2))
for u in np.arange(-41,-26,3.):B.tube('zu_grey',M([(u,-18.3,Z(9.2)),(u,-18.3,Z(13.8))]),.06,6);B.tube('zu_grey',M([(u,-18.3,Z(13.5)),(u,-16.4,Z(10.8))]),.05,6)
def shops(u0,u1,v,h,n,zt_=3.55,seed=0,mats=('zu_glassd',),awn=True,hh=(0,-1)):
    """1층 가게 앞: 돌 기단, 유리 진열창, 파란 차양, 불 켜진 선반"""
    w=(u1-u0)/n
    for i in range(n):
        a,b=u0+i*w,u0+(i+1)*w;z0=min(zt((a,v+h*.1)),zt((b,v+h*.1)));bnd('zu_pinks',a,a+.35,v,z0-.1,Z(zt_),h,(1.6,2.4),.2);bnd('zu_pinks',b-.35,b,v,z0-.1,Z(zt_),h,(1.6,2.4),.2);bnd('zu_pinks',a+.35,b-.35,v,z0-.1,z0+.45,h,(1.6,2.4),.2)
        k=(i*7+seed)%5;m_='zu_show' if k in(0,2,3) else 'zu_glassd';q4(m_,[(a+.35,v,z0+.45),(b-.35,v,z0+.45),(b-.35,v,Z(zt_)),(a+.35,v,Z(zt_))],(0,h,0),None,[(0,1),((w-.7)/5.5,1),((w-.7)/5.5,0),(0,0)],sub=(4,2))
        for x in np.linspace(a+.35,b-.35,max(2,int(w/1.6)+1)):bx('steel',x-.03,x+.03,*sorted((v,v+h*.05)),z0+.45,Z(zt_),('S' if h<0 else 'N')+'EW')
        if awn:q4('zu_awn',[(a+.1,v,Z(zt_)-.02),(b-.1,v,Z(zt_)-.02),(b-.1,v+h*.9,Z(zt_)-.5),(a+.1,v+h*.9,Z(zt_)-.5)],(0,h*.5,1),None,None,1.,sub=(4,1));q4('zu_awn',[(a+.1,v+h*.9,Z(zt_)-.5),(b-.1,v+h*.9,Z(zt_)-.5),(b-.1,v+h*.9,Z(zt_)-.72),(a+.1,v+h*.9,Z(zt_)-.72)],(0,h,0),None,None,1.,sub=(4,1));q4('zu_awn',[(a+.1,v,Z(zt_)-.03),(b-.1,v,Z(zt_)-.03),(b-.1,v+h*.9,Z(zt_)-.51),(a+.1,v+h*.9,Z(zt_)-.51)],(0,-h*.5,-1),None,None,1.,sub=(4,1))
        sk=('shop0','shop3','shop1','shop5','shop4','shop2')[(i+seed)%6];ww=min(3.6,w-1.);F=FR((a+b)/2,v,'S' if h<0 else 'N',Z(zt_)+.12);F.box('zu_grey',-ww/2,ww/2,-.08,0,0,ww*.133,'xXyzZ');F.quad('zu_atday',(-ww/2,-.085,0),(ww,0,0),(0,0,ww*.133),uv=AZ[sk],sub=(3,1))
shops(0,14,vN,-1,3,3.7,1,awn=False);shops(14,37,vN,-1,5,3.55,2);shops(52,55.4,vN,-1,1,3.55,4)
bnd('zu_wpanel',0,14,vN,Z(3.7),HO,-1,(4.,2.2))
# 큰 아치 유리 상자(점군: 14~16.8m)
def arch(u0,u1,v,zb,zw,zp,seed=0):
    c=(u0+u1)/2;w=u1-u0;vpoly('zu_glassd',[(c-w*.34,zb),(c+w*.34,zb),(c+w*.34,zw-3.),(c+w*.17,zw-.9),(c,zw-.3),(c-w*.17,zw-.9),(c-w*.34,zw-3.)],v-.06,-1,4.)
    for x in np.linspace(c-w*.34,c+w*.34,7):B.tube('zu_gtile',M([(x,v-.1,zb),(x,v-.1,zw-3.+ (2.6*(1-abs(x-c)/(w*.34))))]),.07,6)
    for z in np.arange(zb,zw-3.,2.2):B.tube('zu_gtile',M([(c-w*.34,v-.1,z),(c+w*.34,v-.1,z)]),.05,6)
vpoly('zu_gtile',[(-64.,-.7),(-55.,-.7),(-55.,Z(13.6)),(-59.5,Z(16.4)),(-64.,Z(13.6))],vN,-1,4.);arch(-64,-55,vN,Z(3.6),Z(13.),0);vpoly('zu_gtile',[(vN,Z(4)),(0,Z(4)),(0,Z(13.6)),(vN,Z(13.6))],-55.,1,4.,'v')
F=FR(-59.5,vN,'S',Z(3.4));F.box('zu_awn',-4.2,4.2,-1.2,0,0,.35,'xXyzZ');F.quad('zu_show',(-3.4,-.03,-3.6),(6.8,0,0),(0,0,3.6),uv=(0,0,1.2,1),sub=(4,2));wall('zu_gtile',(-64,vN),(-55,vN),-.8,0,(0,-1),.5,4.,False) if 0 else None
# 연한 녹색 타일 건물과 박공이 있는 높은 건물(점군: 14.8m, 32~35.5m)
vpoly('zu_gtile',[(14,Z(3.55)),(28,Z(3.55)),(28,Z(14.2)),(24.4,Z(14.2)),(21.,Z(15.6)),(17.6,Z(14.2)),(14,Z(14.2))],vN,-1,4.);arch(15,27,vN,Z(5.6),Z(14.2),1);ledge('zu_green',14,37,vN,-1,.25,Z(5.),Z(5.35));bnd('zu_gtile',14,14.02,vN,Z(3.55),Z(14.),-1,4.)
wall('zu_gtile',(14,vN),(14,0),Z(11),Z(14.2),(-1,0),.6,4.,False)
vpoly('zu_gtile',[(28,Z(3.55)),(37,Z(3.55)),(37,Z(16.6)),(52,Z(16.6)),(52,Z(3.55)),(55.4,Z(3.55)),(55.4,Z(5.4)),(60,Z(5.4)),(60,Z(31.6)),(53,Z(31.6)),(44.5,Z(35.6)),(36,Z(31.6)),(28,Z(31.6))],vN,-1,4.)
vpoly('zu_gtile',[(vN,Z(14)),(14,Z(14)),(14,Z(31.6)),(vN,Z(31.6))],28.,-1,4.,'v');vpoly('zu_gtile',[(vN,Z(5.4)),(14,Z(5.4)),(14,Z(31.6)),(vN,Z(31.6))],60.,1,4.,'v')
for z in(20.,25.5):
    for u in(30.6,34.,54.8,58.2):bx('zu_glassd',u-1.,u+1.,vN-.06,vN,Z(z),Z(z+3.4),'SEWTD',None,4.)
bx('zu_pinks',36.6,52.4,vN-.5,vN,Z(16.2),Z(17.6),'SEWTD',.5,2.);vpoly('zu_pinks',[(41,Z(17.6)),(48,Z(17.6)),(47,Z(19.2)),(44.5,Z(19.7)),(42,Z(19.2))],vN-.5,-1,2.)
for u in(37.,41.6,46.4,51.):bx('zu_pinks',u-.0,u+1.2,vN-.7,vN+.4,-.75,Z(16.2),'SEW',.4,2.,True);sol(box(u-.02,vN-.72,u+1.22,vN+.3))
for a,b in((38.2,41.6),(42.8,46.4),(47.6,51.)):q4('zu_glassd',[(a,vN+.3,Z(4.2)),(b,vN+.3,Z(4.2)),(b,vN+.3,Z(16.2)),(a,vN+.3,Z(16.2))],(0,-1,0),.5,None,3.);bx('zu_awn',a,b,vN-.5,vN+.3,Z(3.8),Z(4.2),'SD');q4('zu_show',[(a,vN+.3,-.7),(b,vN+.3,-.7),(b,vN+.3,Z(3.8)),(a,vN+.3,Z(3.8))],(0,-1,0),None,[(0,1),(.6,1),(.6,0),(0,0)],sub=(3,3));[bx('steel',x-.04,x+.04,vN+.2,vN+.3,-.7,Z(16.2),'SEW') for x in np.linspace(a,b,4)]
p_=C(44.5,vN-.1);vpoly('zu_glassd',[(41.5,Z(23)),(47.5,Z(23)),(47.5,Z(29)),(44.5,Z(31.)),(41.5,Z(29))],vN-.1,-1,3.)
F=FR(44.5,vN,'S',Z(27.6));F.prism('zu_white',[(-.3,-.0),(-.3,.0),(0,.0),(0,0)],-.01,.01) if 0 else None
an=np.linspace(0,2*np.pi,25)[:-1];vpoly('zu_white',[(44.5+1.3*np.cos(a),Z(27.4)+1.3*np.sin(a)) for a in an],vN-.16,-1,1.);B.tube('blackm',M([(44.5,vN-.2,Z(27.4)),(44.1,vN-.2,Z(28.0))]),.05,6);B.tube('blackm',M([(44.5,vN-.2,Z(27.4)),(45.1,vN-.2,Z(28.2))]),.04,6)
# 동남쪽 데크 위 지붕 띠
ledge('zu_white',55.4,75.6,vN,-1,1.2,Z(4.55),Z(5.4));bnd('zu_white',55.4,75.6,vN,Z(4.55),Z(5.4),-1,2.)
# 서쪽의 비스듬한 높은 건물(점군: u -64에서 27m, -74에서 54m)
vW=-18.6;vpoly('zu_cream',[(-100,Z(5.)),(-64,Z(5.)),(-64,Z(27.4)),(-74.2,Z(54.2)),(-100,Z(54.2))],vW,-1,8.);q4('zu_slope',[(-64,vW,Z(27.4)),(-64,30,Z(27.4)),(-74.2,30,Z(54.2)),(-74.2,vW,Z(54.2))],(1,0,.4),1.5,None,(8.,8.));vpoly('zu_cream',[(vW,Z(13.)),(30,Z(13.)),(30,Z(27.4)),(vW,Z(27.4))],-64.,1,8.,'v')
for z in range(8,52,5):bx('zu_glassb',-98,min(-66.,-64.8-(max(0,z+2.6-27.4))*.38-1.6),vW-.08,vW,Z(z),Z(z+2.4),'SETD',.5,(5.,2.4))
bnd('zu_dgrey',-84,-64,vW,-.9,Z(4.),-1,1.);ledge('zu_white',-86,-64,vW,-1,3.4,Z(4.0),Z(5.0));F=FR(-74.,vW-3.45,'S',Z(4.12));F.quad('zu_atday',(-2.4,0,0),(4.8,0,0),(0,0,.76),uv=AZ['stn'],sub=(5,1))
for u in np.arange(-83,-65,3.):F=FR(u,vW,'S',-.85);F.box('shutterw',-1.35,1.35,-.05,0,.02,3.4,'xXyZ',res=.3,uvm=1.92)
for u in np.arange(-82,-65,4.):bx('zu_lampbox',u-.6,u+.6,vW-1.9,vW-1.7,Z(3.98),Z(4.),'D')
solid((-78.4,vW),(-64,vW),-1.2,2.4);solid((-64,vW),(-64,vN),-1.2,2.4);wall('zu_gtile',(-64,vW),(-64,vN),-.9,Z(13.),(-1,0),.3,4.,False)
WALKN=WALKN.union(box(UW+.32,vN-.01,-64,vW-.06)).buffer(0)
gflat('zu_asph',box(UW,vN,-64,vW),gz,collide=True,res=.3);gflat('zu_asph',box(-100,vN,UW,vW),gz,res=1.)
# JR 남쪽 출구와 만나는 곳: 홀 앞면(u -49.8..0)과 동남쪽 데크(u 55.4..75.5). 새 판을 함께 불러오면 트인다
bnd('zu_wpanel',-55.,-49.8,vN,-.65,HO,-1,(4.,2.2),.2);solid((-64,vN),(-49.8,vN),-1.2,2.6)
solid((0,vN),(36.9,vN),-1.2,2.6);solid((37,vN+.28),(52,vN+.28),-1.2,2.6);solid((52,vN),(55.4,vN),-1.2,2.6)
def tN():
    for a,b in((-49.8,0),(55.4,75.6)):
        wall('zu_tmp',(a,vN+.02),(b,vN+.02),-.62,HO+.1,(0,-1),.25,(3.2,2.4),True,None,8.)
tmp(tN)
# ==================== 남쪽 건물(버스 터미널) 앞면: 판 띠, 유리, 트인 층, 유리(점군: 띠 10.4, 16.2, 지붕 18.5 / 20.5)
FV=-70.4;Uw,Um,Ue=-57.6,13.,58.4
def busterm(a,b,ax,h,top,um=8.):
    """a..b 구간의 층층 띠. ax=u면 v=FV, v면 u=Uw"""
    W_=lambda m_,z0,z1,o,uu:wall(m_,(a,FV+h*o) if ax=='u' else (Uw+h*o,a),(b,FV+h*o) if ax=='u' else (Uw+h*o,b),Z(z0),Z(z1),(0,h) if ax=='u' else (h,0),.5,uu,False,Z(z0),8.)
    def L_(m_,z0,z1,o):
        if ax=='u':bx(m_,a,b,*sorted((FV,FV+h*o)),Z(z0),Z(z1),'NEWTD',.5,2.,False,step=8.)
        else:bx(m_,*sorted((Uw,Uw+h*o)),a,b,Z(z0),Z(z1),'WNSTD',.5,2.,False,step=8.)
    def R_(m_,z,up,o0,o1):
        for p,q in split((a,0),(b,0),8.):q4(m_,[(p[0],FV+h*o0,Z(z)),(q[0],FV+h*o0,Z(z)),(q[0],FV+h*o1,Z(z)),(p[0],FV+h*o1,Z(z))] if ax=='u' else [(Uw+h*o0,p[0],Z(z)),(Uw+h*o0,q[0],Z(z)),(Uw+h*o1,q[0],Z(z)),(Uw+h*o1,p[0],Z(z))],(0,0,up),.4)
    W_('zu_wpanel',5.0,6.6,0,(4.8,1.6));W_('zu_glassa',6.6,10.2,.12,(5.2,3.6));L_('zu_white',10.2,10.5,.45);W_('zu_slit',10.5,12.0,-.9,(9.,1.5));R_('zu_dgrey',10.51,1,-.92,.1);R_('zu_dgrey',11.99,-1,-.92,.1);L_('zu_white',12.0,12.15,.2);W_('zu_glassa',12.15,15.6,.12,(5.2,3.45));L_('zu_white',15.6,16.3,.5);W_('zu_glassd',16.3,17.8,-.6,(6.,4.5));R_('zu_dgrey',16.31,1,-.62,.1);R_('zu_dgrey',17.79,-1,-.62,.1);L_('zu_white',17.8,18.2,.9);W_('zu_white',18.2,top,.1,3.)
busterm(-24.,Um,'u',1,18.6);busterm(Um,Ue,'u',1,18.6);bnd('zu_wpanel',Um,Ue,FV+.3,Z(16.3),Z(20.6),1,(4.8,1.6));bx('zu_white',Um-.4,Um+.4,FV+.2 if os.environ.get('BUS')=='1' else FV-.9,FV+.5,Z(5.),Z(20.8),'NEW',.5);bx('zu_wpanel',Um,Um+.02,FV-6,FV+.3,Z(16.3),Z(20.6),'W',.5,(4.8,1.6))
# 서쪽 끝은 전체가 유리 상자
wall('zu_glassa',(Uw,FV+.3),(-24.,FV+.3),Z(5.6),Z(18.2),(0,1),.5,(8.,4.2),False,Z(5.6),8.);wall('zu_glassa',(Uw,FV+.3),(Uw,FV-15),Z(5.6),Z(18.2),(-1,0),.5,(8.,4.2),False,Z(5.6),8.);bx('zu_white',Uw-.5,-23.6,FV-1,FV+.9,Z(18.2),Z(18.7),'NEWTD',.5,3.,step=8.);bx('zu_white',Uw-.1,-24.,FV-.2,FV+.36,Z(5.),Z(5.6),'NEWD',.5,3.,step=8.);wall('zu_glassa',(-24,FV+.3),(-24,FV-1),Z(5.6),Z(18.2),(1,0),.5,(8.,4.2),False) if os.environ.get('BUS')!='1' else None
busterm(-150.,FV-15.,'v',-1,18.6)
for u in np.arange(Uw+2.,-24,2.):bx('zu_white',u-.04,u+.04,FV+.3,FV+.42,Z(5.6),Z(18.2),'NEW')
F=FR(-40.6,FV+.45,'N',Z(12.6));F.quad('zu_atday',(-4.6,0,0),(9.2,0,0),(0,0,2.58),uv=AZ['bus'],sub=(8,2));F=FR(-3.,FV+.03,'N',Z(5.15));F.quad('zu_atday',(-5.,0,0),(10.,0,0),(0,0,1.3),uv=AZ['stn'],sub=(8,1));F=FR(-50.2,FV+.45,'N',Z(12.8));F.quad('zu_atday',(-1.7,0,0),(3.4,0,0),(0,0,.82),uv=AZ['taxi'],sub=(3,1))
for u0,k in((-20.5,'wide1'),(50.,'wide0')):F=FR(u0,FV+.02,'N',Z(5.5));F.box('zu_dgrey',-3.,3.,-.2,0,-.1,2.05,'xXyzZ');F.quad('zu_atlit',(-2.9,-.205,0),(5.8,0,0),(0,0,1.95),uv=AZ[k],sub=(6,2))
# 높은 탑과 그 아래(점군: 6.7m 차양, 꼭대기 160m)
bx('zu_wpanel',59.6,112.,-118.,-70.6,Z(6.7),Z(30),'NWE',1.2,(4.8,1.6),step=10.)
for u in np.arange(62,111,8.2):
    for z in(8.,14.6,21.2):bx('zu_tower',u,u+6.6,-70.7,-70.6,Z(z),Z(z+5.4),'N',None,(6.6,5.4))
for v in np.arange(-116,-74,8.2):
    for z in(21.2,):bx('zu_tower',59.5,59.6,v,v+6.6,Z(z),Z(z+5.4),'W',None,(6.6,5.4))
for u in np.arange(62,104,8.2):tb('zu_white',(u,-70.9,Z(30)),(u+8.2,-70.9,Z(34.5)),.45)
bx('zu_glassd',60.6,111.,-117.,-71.6,Z(30),Z(34.5),'NWE',None,4.,step=20.);bx('zu_tower',59.6,112.,-118.,-70.2,Z(34.5),Z(157),'NWE',4.,(16.,14.),step=26.)
bx('zu_glassd',67.8,111.,-117.,-72.6,-1.2,Z(6.7),'NE',.5,(4.5,4.5),step=9.);q4('zu_ceilg',[(68.,-72.6,Z(6.4)),(112.,-72.6,Z(6.4)),(112.,-70.5,Z(6.4)),(68.,-70.5,Z(6.4))],(0,0,-1),.4,None,2.4)
[bx('zu_wpanel',u-.6,u+.6,-72.7,-71.6,-1.6,Z(6.7),'NEW',.3,(2.4,1.6)) for u in(76.,84.,92.,100.,108.)]
bx('zu_white',59.,112.,-70.6,-66.2,Z(5.9),Z(6.8),'NEWD',.6,3.,step=8.)
for u in(62.,72.,84.,96.):bx('zu_wpanel',u-.5,u+.5,-67.6,-66.6,-.75,Z(5.9),'NSEW',.3,(2.4,1.6),True);sol(box(u-.52,-67.62,u+.52,-66.58))
# ==================== 육교(점군: 바닥 5.4, 위 10.0)
def truss(u):
    n=12;vs=np.linspace(-71,-18,n+1);zb,zt_=Z(5.),Z(10.)
    for z,r in((zb,.22),(zt_,.24)):B.tube('zu_truss',M([(u,v,z) for v in vs]),r,8)
    for i,(a,b) in enumerate(zip(vs,vs[1:])):tb('zu_truss',(u,a,zb if i%2 else zt_),(u,b,zt_ if i%2 else zb),.14);tb('zu_truss',(u,a,zb),(u,a,zt_),.09,6)
truss(-84.5);truss(-79.3);bx('zu_dgrey',-84.6,-79.2,-71,-18,Z(4.6),Z(5.3),'EWD',.5,3.,step=8.)
for u in(-84.3,-79.5):wall('zu_glassa',(u,-71),(u,-18),Z(5.3),Z(6.7),(1,0),None,(6.,2.),False);wall('zu_glassa',(u,-71),(u,-18),Z(5.3),Z(6.7),(-1,0),None,(6.,2.),False)
for v in np.linspace(-71,-18,13):tb('zu_truss',(-84.5,v,Z(10.)),(-79.3,v,Z(10.)),.09,6)
for v in(-68.5,-22.):
    for u in(-83.4,-80.2):p=C(u,v);B.lathe('zu_white',p[0],p[1],[(.42,-1.),(.42,Z(4.6))],20,res=.4)
# ==================== 배경: 아래쪽 땅, 건물 상자(PLATEAU), 하늘
_cut=PG([Ci(*q) for q in((-600,-25),(40,-25),(40,600),(-600,600))]).union(PG([Ci(*q) for q in((14,104.5),(131.5,104.5),(131.5,321.5),(14,321.5))]));_zf=-8.7 if TERR else -7.6      # 역 안과 서쪽 광장의 아래에는 깔지 않는다(그쪽 구역이 바닥을 만든다)
for i in range(-12,12):
    for j in range(-12,12):
        for g in polys(box(i*35,j*35,i*35+35,j*35+35).difference(_cut)):
            v,f=tri(g);p=np.array([C(*q)[:2] for q in v]);B.addfix('zu_far',np.c_[p,np.full(len(p),_zf)],np.tile([0,0,1.],(len(p),1)),v/20.,f)
for a,b in((UE,260.),):q4('zu_conc',[(76.,-20.2,-9.),(260.,-5.,-9.),(260.,-5.,-6.4),(76.,-20.2,-.6)],(0,1,0),None,None,4.,sub=(8,2))
gflat('zu_asph',PG([(-260,vS),(UW,vS),(UW,-78.4 if TERR else -150),(-260,-78.4 if TERR else -150)]),gz,res=2.5,cell=15.);gflat('zu_asph',box(UW,-78.4 if TERR else -150,-57.5,vS),gz,res=.35,collide=TERR)
if not TERR:v,f=tri(box(UW,-79,-57.5,vS));B.col.append(np.c_[C(v[:,0],v[:,1]),gz(v[:,0],v[:,1])][f])
_eb=[]                                                                    # 동쪽 지상 광장 구역(z_eastground)이 더 자세히 만든 건물은 여기서 뺀다
if os.path.exists(D_+'/../eastground/bldg.json'):
    for q in json.load(open(D_+'/../eastground/bldg.json')):
        for t,rs in q['P']:
            if t=='R':g=PG([v[:2] for v in rs[0]]).buffer(0);_eb.append(g) if g.area>5 else None
_eb=unary_union(_eb) if _eb else PG()
sys.path.insert(0,D_+'/..');import inside as INS                                       # 역 안으로 들어오는 배경 벽을 자름
for i,bk in enumerate(json.load(open(D_+'/blocks.json'))):
    p=np.array(bk['p']+bk['p'][:1],float);c=p.mean(0)
    gk_=PG([tuple(C(*q)[:2]) for q in p]).buffer(0)
    if gk_.area and gk_.intersection(_eb).area>.25*gk_.area:continue
    if TERR and i==66:continue
    if os.environ.get('NOBACKW')=='1' and C(*c)[0]<-104:continue
    k=(i*7+int(abs(c[0])))%6;h=bk['z'];
    if h>60:k=3
    for a,b in zip(p,p[1:]):
        L=np.hypot(*(b-a))
        if L<1.:continue
        d=(b-a)/L;n_=(d[1],-d[0]);m_=(a+b)/2
        if n_[0]*(0-m_[0])+n_[1]*(-50-m_[1])<0 and np.hypot(m_[0],m_[1]+50)>90:continue                              # 뒤로 돌아선 면은 뺀다
        for t0,t1,zl in INS.split(C(*a),C(*b),-7.6+12.15,np.array(C(*n_))[:2]-np.array(C(0,0))[:2]):wall('zu_b%d'%k,tuple(a+d*L*t0),tuple(a+d*L*t1),zl-12.15,h,n_,None,(max(2,round(L/13))and L/max(1,round(L/13)),14.),False,h,1000.) if zl-12.15<h else None
for (u,v),(du,dv),k,w,z in(((137.4,-60.),(-1,.25),'poster1',9.,14.),((150.,-52.),(0,1),'wide0',12.,24.),((172.,-51.6),(0,1),'wide1',10.,9.),((119.,2.),(-.4,-1),'wide1',13.,15.),((116.6,30.),(-1,-.1),'wide0',16.,14.),((186.,-7.6),(0,-1),'wide0',12.,14.),((136.,-11.6),(-.2,-1),'poster2',7.,8.),((-101.,-76.),(1,.1),'wide1',11.,30.),((-114.,-73.),(0,1),'wide0',12.,28.),((-193.,-32.),(1,.1),'poster0',9.,14.),((150.,-14.),(0,-1),'shop3',9.,5.),((160.,-51.),(0,1),'shop1',9.,5.)):
    F=PR.Fr(B,C(u,v),dirv(0,(du,dv))[:2],z);h=w*(.3625 if k[0]=='w' else 1.41 if k[0]=='p' else .133);F.box('zu_dgrey',-w/2-.3,w/2+.3,-.5,.6,-.3,h+.3,'xXyzZ');F.quad('zu_atday',(-w/2,-.55,0),(w,0,0),(0,0,h),uv=AZ[k],sub=(3,2))
nU,nV_=72,20;th=np.linspace(0,2*np.pi,nU+1);el=np.radians(np.r_[-4,np.linspace(0,90,nV_)]);c0=np.array([-150.,200.,0.]);R_=500.
V=np.array([c0+R_*np.array([np.cos(e)*np.cos(t),np.cos(e)*np.sin(t),np.sin(e)]) for e in el for t in th]);NN_=np.array([-np.array([np.cos(e)*np.cos(t),np.cos(e)*np.sin(t),np.sin(e)]) for e in el for t in th]);UVs=np.array([[t/(2*np.pi)*2,1-max(0,e)/(np.pi/2)] for e in el for t in th])
B.addfix('zu_sky',V,NN_,UVs*[1,.998]+[0,.001],[t for j in range(len(el)-1) for i in range(nU) for k in(j*(nU+1)+i,) for t in((k,k+1,k+nU+2),(k,k+nU+2,k+nU+1))])
