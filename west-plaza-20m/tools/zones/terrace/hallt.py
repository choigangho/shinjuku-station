# ==================== 1. 신남쪽 개찰구 앞 홀(지붕 아래)
ZC=4.65                                                                                   # 천장(사진 각도로 계산: 바닥에서 약 4.4m)
EAV=PG([(-57.,-138.2),(-57.,-156.2),(-47.4,-156.2),(-47.4,-160.6),(-31.,-160.6),(-27.,-166.),(40.,-166.6),(40.,-158.6),(53.,-157.),(66.4,-157.),(67.7,-146.),(67.7,-139.6),(53.4,-139.6),(3.5,-139.6),(3.5,-137.9),(-.8,-137.9),(-.8,-131.35),(-8.6,-131.35),(-8.6,-136.1),(-18.5,-136.1),(-18.5,-138.2)])
BLK=[box(25.6,-166.8,39.2,-151.6),box(17.,-156.2,19.8,-152.6),box(47.5,-156.6,51.,-151.6),box(-34.3,-157.2,-31.2,-151.8)]
BUS=os.environ.get('BUS','0')=='1'   # 1이면 위층 고속버스터미널(z_busterm3)과 이어지게 에스컬레이터·계단 자리를 비운다
ESC=[box(5.6,-149.75,18.4,-145.32),box(-24.3,-155.95,-9.95,-152.78)] if BUS else [box(5.6,-149.6,16.6,-145.3),box(-18.4,-155.8,-8.9,-152.8)]
PIL=[(-40.6,-143.8),(-26.2,-143.9),(-8.9,-144.),(2.7,-144.),(12.,-144.),(17.3,-144.),(32.,-144.3),(48.7,-144.3),(-40.6,-152.6),(-24.9,-151.9),(-8.9,-151.4),(2.7,-152.1),(12.,-152.3),(-25.,-161.),(-9.,-161.2),(2.7,-161.3),(12.,-161.3)]
INN=HL.intersection(EAV.union(box(-10,-140,0,-131)).union(box(52,-140,69,-109)))
STN=INN.buffer(0)
pave('zt_hall',STN,zH,3.6,.2);pave('zu_beige',HL.difference(STN),zH,3.6,.28)
flat('zt_ceil',EAV.difference(unary_union(ESC)),ZC,False,.3,2.4)
CORR=PG([(53.4,-109.25),(67.7,-109.25),(67.7,-129.),(68.5,-129.),(68.5,-133.),(67.7,-133.),(67.7,-139.7),(53.4,-139.7)]);flat('zu_wood',CORR,4.,False,.3,2.4);wall('zu_panel',(53.4,-139.7),(67.7,-139.7),4.,ZC,(0,-1),.3,(1.8,1.6),False)
# 바깥 처마 띠와 3층 바닥판
FE=[(-57.,-156.2),(-47.4,-156.2),(-47.4,-160.6),(-31.,-160.6),(-27.,-166.),(40.,-166.6),(40.,-158.6),(53.,-157.),(66.4,-157.)]
for a,b in zip(FE,FE[1:]):h=(lambda d:(d[1],-d[0]))((np.array(b)-a)/np.hypot(*(np.array(b)-a)));wall('zu_wpanel',a,b,ZC,6.1,h,.3,(4.8,1.45),False,ZC,6.)
Zr=cst(6.1)
if not BUS:flat('zu_ceilg',EAV,6.1,True,.5,2.4);grail([(-46.8,-160.),(-31.4,-160.),(-27.3,-165.5),(39.6,-166.1),(39.6,-158.2),(52.8,-156.6),(66.,-156.6)],Zr,1.2,solid_=False,step=2.4)
# 천장의 어두운 홈: 기둥에서 부챗살로 퍼지는 줄과 가로 줄
def slot(a,b,w=.16):
    g=LineString([a,b]).buffer(w/2,cap_style=2).intersection(EAV.buffer(-.1)).difference(unary_union(ESC+BLK))
    if not g.is_empty:flat('zt_beam',g,ZC-.012,False,None if 0 else .5,2.)
for u in(2.7,12.,-8.9):
    for t in np.radians([18,36,54,72,90,108,126,144,162]):slot((u,-144.),(u+13*np.cos(t),-144.-13*np.sin(t)))
for v in(-141.5,-147.2,-149.9,-155.2,-158.5,-163.5):slot((-50.,v),(66.,v))
for u in(-46.,-33.5,-17.,22.,27.,37.,44.,52.,58.,63.):slot((u,-138.),(u,-166.))
for i in range(26):                                                                       # 동쪽 천장의 나무 띠 들보
    v=-141.2-i*.42;bx('zt_beam',20.6,31.,v-.05,v+.05,ZC-.42,ZC,'NSD',None)
for u in np.arange(-54,66,2.9):
    for v in np.arange(-140.4,-166,-3.1):
        p=Point(u,v)
        if EAV.buffer(-.5).contains(p) and not any(g.buffer(.3).contains(p) for g in ESC+BLK):dl2(u,v,ZC,8)
for u in(56.6,60.5,64.4):
    for v in np.arange(-111,-139,-3.1):dl2(u,v,4.,8)
for v in(-133.,-135.6):
    for u in(-7.,-4.7,-2.4):dl2(u,v,ZC,8)
flat('zu_wood',box(-8.6,-131.4,-.8,-131.35),3.9,False,None,2.4) if 0 else None;wall('zu_panel',(-8.6,-131.36),(-.8,-131.36),3.75,ZC,(0,-1),.2,(1.8,1.6),False)
for u,v in PIL:pillar(u,v,1.2 if v<-160 else 1.35,1.2,ZC,.25,'p%d'%(int(abs(u))%4) if (u,v) in((-26.2,-143.9),(17.3,-144.),(48.7,-144.3)) else None)
# 북쪽 벽과 가게
def nshop(u0,u1,v,key,mat='zu_show',top=3.5,z=.25):
    wall('zu_panel',(u0,v),(u1,v),top,ZC,(0,-1),.2,(1.8,1.6),False);n=max(1,int(round((u1-u0)/2.4)));w=(u1-u0)/n
    q4(mat,[(u0,v+.25,z+.1),(u1,v+.25,z+.1),(u1,v+.25,top-.6),(u0,v+.25,top-.6)],(0,-1,0),None,[(0,1),((u1-u0)/5.6,1),((u1-u0)/5.6,0),(0,0)],sub=(max(2,int(u1-u0)),3))
    bx('zu_black',u0,u1,v-.02,v+.25,top-.6,top,'SD');F=FR((u0+u1)/2,v-.03,'S',top-.58);W_=min(u1-u0-.3,3.);k=AT[key];h=W_*(k[3]-k[1])/(k[2]-k[0]);h=min(h,.56);W_=h*(k[2]-k[0])/(k[3]-k[1]);at(F,key,0,0,W_,h,0,True)
    for i in range(n+1):x=u0+i*w;bx('zu_dgrey',max(u0,x-.05),min(u1,x+.05),v-.02,v+.25,z,top-.6,'SEW')
    bx('zu_dgrey',u0,u1,v-.01,v+.25,z-.1,z+.12,'ST');solid((u0,v),(u1,v),z-.2,3.)
def nwall(u0,u1,v,mat='zu_panel'):wall(mat,(u0,v),(u1,v),.0,ZC,(0,-1),.2,(1.8,1.6))
nwall(-51.,-49.,-138.25,'zt_rwall');nshop(-49.,-44.,-138.25,'s0','zt_in');nwall(-44.,-43.,-138.25,'zt_rwall');nshop(-43.,-37.,-138.25,'s1','zt_in');nwall(-37.,-30.3,-138.25,'zt_rwall');nshop(-30.3,-18.5,-138.25,'travel','zu_shelf1');wall('zu_panel',(-18.5,-138.25),(-18.5,-136.1),0,ZC,(1,0),.2,(1.8,1.6))
wall('zu_panel',(-18.5,-136.1),(-8.6,-136.1),0,ZC,(0,-1),.2,(1.8,1.6));fsign(-14.6,-136.1,'S','screen',1.1,2.6,1.5,True);wall('zu_panel',(-8.6,-136.1),(-8.6,-131.35),0,ZC,(1,0),.2,(1.8,1.6));wall('zu_panel',(-.8,-131.35),(-.8,-137.9),0,ZC,(-1,0),.2,(1.8,1.6));wall('zu_panel',(-.8,-137.9),(3.5,-137.9),0,ZC,(0,-1),.2,(1.8,1.6));wall('zu_panel',(3.5,-137.9),(3.5,-139.65),0,ZC,(-1,0),.2,(1.8,1.6))
F=FR(1.3,-137.9,'S',.25);[F.box('zu_green',-1.75+i*1.2,-1.75+i*1.2+1.05,-.06,0,0,2.1,'xXyZ') for i in range(3)];[F.quad('zu_atlit',(-1.68+i*1.2,-.066,.9),(.92,0,0),(0,0,1.06),uv=AZ['mach']) for i in range(3)];F.quad('zu_atlit',(-1.8,-.01,2.3),(3.6,0,0),(0,0,1.08),uv=AZ['fare'],sub=(4,1))
nwall(3.5,5.,-139.65);nshop(5.,12.9,-139.65,'s5','zu_shelf1');nwall(12.9,15.8,-139.65);nshop(15.8,24.7,-139.65,'s6','zu_shelf0');nshop(24.7,32.5,-139.65,'s3','zu_shelf2');nwall(32.5,37.4,-139.65);nshop(37.4,49.5,-139.65,'s4','zu_shelf0');nwall(49.5,53.4,-139.65)
fsign(14.4,-139.65,'S','map',1.,1.6,1.18,True);fsign(35.,-139.65,'S','map',1.,1.6,1.18,True);fsign(51.5,-139.65,'S','wc',1.7,.6,.6);fsign(14.4,-139.65,'S','ev',2.5,.6,.35)
# 타워 쪽 통로의 벽
def cw_(s,n,a,b):
    if abs(n+109.25)<.05 or n<-139.7 or s<50 or abs(n+139.65)<.02:return None
    if s>67.:return ('zu_glassd',(4.,4.4),(-.45,4.))
    return ('zu_panel',(1.8,1.6),(-.45,4.))
ringwalls(HL,0,4.,cw_,.2);wall('zu_glassd',(67.7,-139.65),(67.7,-146.2),-.45,ZC,(-1,0),.25,(4.,4.4));wall('zu_panel',(67.7,-146.2),(67.,-146.2),-.45,ZC,(0,1),.25,(1.8,1.6));wall('zu_glassd',(67.,-146.2),(66.6,-158.),-.45,ZC,(-1,0),.25,(4.,4.4))
for v in(-114.,-122.,-130.):fsign(53.4,v,'E','p%d'%(int(-v)%4),.9,1.1,1.55,True)
# 승강기, 건물 덩어리
def solid_block(g,mats,z1,z0=-.1,um=(1.8,1.6)):
    a,b,c,d=g.bounds
    for f in 'NSEW':bx(mats.get(f,'zu_panel') if isinstance(mats,dict) else mats,a,c,b,d,z0,z1,f,.2,um)
    for p,q in(((a,b),(c,b)),((c,b),(c,d)),((c,d),(a,d)),((a,d),(a,b))):solid(p,q,z0-.4,z1)
    sol(g)
solid_block(BLK[0],dict(N='zu_panel',S='zt_curt',E='zu_panel',W='zt_curt'),ZC,um=(4.,4.));fsign(32.4,-166.8,'S','s7',3.2,4.2,.6);fsign(32.,-151.6,'N','infoc',2.9,5.4,.8,True)
for g in BLK[1:]:
    solid_block(g,'zu_grey',ZC,um=(1.,1.));a,b,c,d=g.bounds;m=(a+c)/2;F=FR(m,d,'N',.25);F.box('steel',-.95,.95,-.05,0,0,2.3,'xXyZ',res=.2);F.box('blackm',-.008,.008,-.055,-.05,0,2.2,'xXy');at(F,'ev',0,2.45,.6,.35,-.06,True)
    for z in np.arange(.6,4.4,.22):bx('zu_white',a-.03,a,b,d,z,z+.05,'WTD');bx('zu_white',c,c+.03,b,d,z,z+.05,'ETD')
# 3층으로 오르는 에스컬레이터(닫힘)
def escup(g,D,k,z0=.25,z1=6.1):
    """D: 올라가는 방향(+1 동). k: 줄 수"""
    a,b,c,d=g.bounds;w=(d-b)/k;s0,s1=(a,c) if D>0 else (c,a);zl=lambda s:z0+(z1-z0)*np.clip((s-s0-D*1.4)*D/(abs(s1-s0)-1.4),0,1)
    ss_=[s0,s0+D*1.4,s1]
    for i in range(k+1):
        v=b+i*w
        for p,q in zip(ss_,ss_[1:]):
            for h in(1,-1):q4('steel' if i not in(0,k) else 'zu_white',[(p,v+.09*h,min(zl(p)-.05,5.9)-(.9 if i in(0,k) and p!=s0 else 0)),(q,v+.09*h,min(zl(q)-.05,5.9)-(.9 if i in(0,k) and p!=s0 else 0)),(q,v+.09*h,zl(q)+.95),(p,v+.09*h,zl(p)+.95)],(0,h,0),.3)
            q4('zu_grey',[(p,v-.09,zl(p)+.95),(q,v-.09,zl(q)+.95),(q,v+.09,zl(q)+.95),(p,v+.09,zl(p)+.95)],(0,0,1),.3)
        B.tube('blackm',M([(p,v,zl(p)+1.0) for p in ss_]),.045,8)
    for i in range(k):
        v0,v1=b+i*w+.09,b+(i+1)*w-.09;n=30;L=(s1-ss_[1])/n;dz=(z1-z0)/n
        q4('zu_plate',[(s0,v0,z0+.01),(ss_[1],v0,z0+.01),(ss_[1],v1,z0+.01),(s0,v1,z0+.01)],(0,0,1),.2,None,.5)
        for j in range(n):p=ss_[1]+j*L;z=z0+j*dz;q4('msteel',[(p,v0,z),(p,v1,z),(p,v1,z+dz),(p,v0,z+dz)],(-D,0,0));q4('blackm',[(p,v0,z+dz),(p+L,v0,z+dz),(p+L,v1,z+dz),(p,v1,z+dz)],(0,0,1))
        F=FR(s0-D*.05,(v0+v1)/2,'W' if D>0 else 'E',z0);F.box('yellowm',-w/2+.12,w/2-.12,-.02,.02,.1,.95,'xXyYzZ');at(F,'no',0,.35,.4,.4,-.025)
    q4('zu_white',[(ss_[1],b-.09,zl(ss_[1])-.95),(s1,b-.09,zl(s1)-.95),(s1,d+.09,zl(s1)-.95),(ss_[1],d+.09,zl(ss_[1])-.95)],(0,0,-1),.3,None,1.)
    for p,q in(((a,b),(c,b)),((c,b),(c,d)),((c,d),(a,d)),((a,d),(a,b))):solid(p,q,-.2,4.5)
    sol(g);e=s1+D*.15
    for p,q,h in(((a,b),(c,b),(0,1)),((a,d),(c,d),(0,-1))):wall('zu_white',p,q,ZC,6.1,h,.3,1.,False)
    flat('zu_ceilg',g.buffer(.3),9.,False,.4,2.4)
def under(v0,v1,ua,ub,z1=4.):
    """위층 구역이 만드는 계단·에스컬레이터의 옆과 뒤만 막는다(발치는 열어 둠). ua: 발치, ub: 뒤쪽"""
    for v in(v0,v1):solid((ua,v),(ub,v),-.3,z1)
    solid((ub,v0),(ub,v1),-.3,z1);a,b=sorted((ua,ub));t=np.linspace(0,1,int(max(b-a,v1-v0)/.27)+2);sol(Polygon([(a+(b-a)*k,v0) for k in t]+[(b,v0+(v1-v0)*k) for k in t[1:]]+[(b-(b-a)*k,v1) for k in t[1:]]+[(a,v1-(v1-v0)*k) for k in t[1:-1]]))
if BUS:sol(box(11.2,-145.3,12.8,-144.4));under(-149.75,-145.32,7.3,17.);under(-155.95,-152.78,-11.9,-18.6,3.6);under(-161.1,-158.0,51.0,42.6)
else:escup(ESC[0],1,3);escup(ESC[1],-1,2)
# 매단 표지
hang2(-4.7,-134.2,'S','yel',2.95,3.6,.48,ZC,'navy');hang2(-22.,-147.5,'E','navy',2.95,4.,.8,ZC,'navy2');hang2(-47.,-146.,'E','yel2',2.95,3.6,.48,ZC,'yel');hang2(22.,-147.5,'W','navy2',2.95,4.,.8,ZC,'navy');hang2(43.,-147.5,'E','yel',2.95,3.6,.48,ZC,'navy2');hang2(60.5,-137.,'S','yel2',2.75,3.6,.48,4.,'navy');hang2(-5.,-141.2,'W','tick',3.,2.8,.56,ZC)
# 노란 유도 블록
def tacz(pts,z):
    for a,b in zip(pts,pts[1:]):
        for p,q in split(a,b,1.2):strip('zu_tac',p,q,.30,z,.6,dz=.006,res=.6)
tacz([(-4.7,-131.4),(-4.7,-141.2)],zH);tacz([(-49.9,-141.2),(53.8,-141.2)],zH);tacz([(60.5,-109.4),(60.5,-141.2),(53.8,-141.2)],zH);tacz([(-49.9,-138.8),(-49.9,-148.)],zH)
# 서쪽 계단과 경사로
for u in(-54.6,):pass
stairs(-51.,-1,-148.5,-138.3,.25,1.88,3.7/9.);sol(box(-54.75,-138.3,-50.9,-138.2))
wall('zt_rwall',(-54.7,-138.22),(-51.,-138.22),0.,ZC,(0,-1),.2,(1.6,1.2))
pave('zt_hall',RPW,zRW,3.6,.2);RL=[(-31.6,.25),(-53.7,1.88)]
for v,h in((-148.6,1),(-151.8,-1)):
    edge('zu_beige',(-54.7,v-.12*h),(-31.3,v-.12*h),lambda u,v_:zRW(u,v_)-.02,lambda u,v_:zRW(u,v_)+.22,(0,-h),3.6);edge('zu_beige',(-54.7 if h>0 else -47.2,v),(-31.3,v),0.,lambda u,v_:zRW(u,v_)+.22,(0,h),3.6)
    for p,q in split((-54.7,0),(-31.3,0),3.):q4('zu_white',[(p[0],v-.12*h,float(zRW(p[0],0))+.22),(q[0],v-.12*h,float(zRW(q[0],0))+.22),(q[0],v,float(zRW(q[0],0))+.22),(p[0],v,float(zRW(p[0],0))+.22)],(0,0,1),.3)
    for k in(.62,.86):B.tube('steel',M([(-31.5,v-.06*h,.25+k),(-53.7,v-.06*h,1.88+k),(-54.6,v-.06*h,1.88+k)]),.021,8)
    for u in np.arange(-54.5,-31.3,1.55):B.tube('steel',M([(u,v-.06*h,float(zRW(u,0))+.2),(u,v-.06*h,float(zRW(u,0))+.86)]),.018,6)
    solid((-54.7,v-.06*h),(-31.3,v-.06*h),-.2,4.)
    solline(-54.7,-31.3,v-.08,v+.08)
for v in(-138.6,-143.4):B.tube('steel',M([(-50.7,v,.25+.86),(-51.,v,.25+.86),(-54.7,v,1.88+.86),(-55.3,v,1.88+.86)]),.022,8);[B.tube('steel',M([(u,v,z),(u,v,z+.86)]),.02,6) for u,z in((-50.8,.25),(-52.6,1.),(-54.9,1.88))]
solid((-54.9,-143.4),(-50.8,-143.4),0,3.2);solline(-55.,-50.8,-143.45,-143.35)
# 서쪽 아래 벽(위쪽 길과의 높이 차이)과 난간
wall('zu_beige',(-47.2,-151.92),(-47.2,-160.6),0.,1.9,(1,0),.25,3.6);bed(PG([(-54.8,-152.),(-47.3,-152.),(-47.3,-158.9),(-54.8,-158.9)]),2.55,'zu_beige',3.6,'zt_ivy',zg=lambda u,v:1.95,cov=14.)
for i,(u,v) in enumerate(((-53.,-157.4),(-50.8,-157.),(-49.,-157.6),(-52.,-154.))):thin(u,v,3.6 if v<-156.5 else 1.9,1.,300+i,'zt_leaf2',2.5,150,3)
fsign(-54.95,-155.2,'W','infoc',3.7,5.,.72,True,th=.1)
bx('zt_rwall',-51.2,-50.7,-138.34,-138.08,0.,ZC,'NSWE',.2,(1.6,1.2))
