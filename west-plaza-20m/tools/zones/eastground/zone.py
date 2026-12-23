# 신주쿠역 동쪽 출구 지상 광장 (2024년 겨울 무렵의 모습, 흐린 낮으로 바꿈)
# 근거: 땅 높이와 윤곽은 도쿄도 점군, 건물 크기는 PLATEAU, 지하 계단 자리는 국교성 실내지도, 앞면 모양은 공개 사진과 2024년 스트리트뷰를 보고 계산하거나 추정. 자세한 구분은 NOTES.md
from zg_plan import *
exec(compile(open(ZDIR+'/zeg_kit.py').read(),'zeg_kit','exec'))
rg=np.random.default_rng(12);cos,sin,rad=np.cos,np.sin,np.radians
FE,FN,FW,FS=Face(LU[3],LU[0]),Face(LU[0],LU[1]),Face(LU[1],LU[2]),Face(LU[2],LU[3])          # 동·북·서·남쪽 앞면
SOF,B1,G2,B2,LV1,TOP=10.3,12.0,14.8,16.8,36.6,37.8                          # 처마 밑, 첫 흰 띠 위, 2층 창 위, 둘째 흰 띠 위, 살 끝, 옥상
# ---------- 계단: 이미 만든 지하 쪽에 이어 땅까지
SO,FL=[],{}
def flight(k,O,d,w0,w1,s0,z0,n,r,t=.3,wall='zg_white',ceil=None,land=0.,back=None):
    """O에서 d 쪽으로 올라가는 계단. w는 올라가는 쪽을 볼 때 오른쪽. ceil(s)는 천장 높이(없으면 만들지 않음), land는 앞쪽 평평한 곳의 길이"""
    O,d=np.array(O,float),np.array(d,float);d/=np.hypot(*d);e=np.array([d[1],-d[0]]);P=lambda s,w,z:np.r_[O+d*s+e*w,z];sa,se,ze=s0-land,s0+n*t,z0+n*r;zt=lambda s:z0+max(0.,(s-s0)/t*r)
    if land:P4('zg_hall',[P(sa,w0,z0),P(sa,w1,z0),P(s0,w1,z0),P(s0,w0,z0)],.12,(2.4,2.4),col=True)
    for i in range(n):
        s=s0+t*i;z=z0+i*r;P4('zg_step',[P(s,w0,z),P(s,w1,z),P(s,w1,z+r),P(s,w0,z+r)],.12,(1.2,1.2));P4('zg_step',[P(s,w0,z+r),P(s,w1,z+r),P(s+t,w1,z+r),P(s+t,w0,z+r)],.12,(1.2,1.2));P4('zg_nose',[P(s-.003,w0+.04,z+r+.003),P(s-.003,w1-.04,z+r+.003),P(s+.045,w1-.04,z+r+.003),P(s+.045,w0+.04,z+r+.003)],None,sub=(3,1))
    v0,v1=w0-.2,w1+.2;e_=lambda w:float(Fz(*P(se,w,0)[:2]))+.006 if k!='E' else ze+.004;q=[P(s0-.02,v0,z0),P(s0-.02,v1,z0),P(se,v1,e_(v1)),P(se,v0,e_(v0))];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))      # 충돌면은 비탈 하나로, 땅과 턱이 없게 맞춤
    if land:q=[P(sa-.1,v0,z0),P(sa-.1,v1,z0),P(s0,v1,z0),P(s0,v0,z0)];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
    if ceil:
        K=sorted({sa,s0,*np.linspace(s0,se,6)});K=[s for s in K if s<=(back or se)+1e-6]
        for x,y in zip(K,K[1:]):
            P4('zg_white',[P(x,w1,ceil(x)),P(x,w0,ceil(x)),P(y,w0,ceil(y)),P(y,w1,ceil(y))],.15,(1.8,1.8))
            for w,sg in((w0,0),(w1,1)):Q=[P(x,w,zt(x)-.2),P(y,w,zt(y)-.2),P(y,w,ceil(y)),P(x,w,ceil(x))];P4(wall,Q if not sg else [Q[1],Q[0],Q[3],Q[2]],.13,(1.8,1.8))
    for w in(w0+.07,w1-.07):
        for h in(.85,.62):tube('steel',[P(s,w,zt(s)+h) for s in(s0-.3,s0,se)]+[P(se+.3,w,ze+h)],.02,10)
    if w1-w0>5:[tube('steel',[P(s,(w0+w1)/2,zt(s)+h) for s in(s0,se)],.02,10) for h in(.85,.62)];[tube('steel',[P(s,(w0+w1)/2,zt(s)),P(s,(w0+w1)/2,zt(s)+.85)],.022,8) for s in np.linspace(s0+.02,se-.02,5)]
    FL[k]=dict(P=P,d=d,e=e,w0=w0,w1=w1,s0=s0,sa=sa,se=se,z0=z0,ze=ze,zt=zt);return FL[k]
pl=lambda q,s0,s1,w0,w1:Polygon([q['P'](s,w,0)[:2] for s,w in((s0,w0),(s0,w1),(s1,w1),(s1,w0))])
EN0,EN1,DO,DH=12.,24.,1.5,12.9                                              # 북쪽 입구 자리와 문이 들어간 깊이, 홀 깊이
ZH=float(Fz(*FN.p(18,-.3,0)[:2]));ZHC=ZH+3.3
AX=(-.119,.9929)
E_=flight('E',(43.95,220.76),AX,.03,4.33,1.3,0.,32,ZH/32,.29,ceil=lambda s:2.5 if s<1.3 else 2.5+(s-1.3)*ZH/9.28,land=1.3)
zm=float(Fz(41.2,267.4));M_=flight('M',(39.0,257.99),AX,.03,5.97,.3,0.,28,zm/28,.3,ceil=lambda s:min(2.5+max(0,s-.3)*.62,4.35),land=.3,back=4.35)
OC=np.array([66.41,139.76]);zc=float(Fz(66.4,126.2));C_=flight('C',OC,(.121,-.9927),.02,3.18,8.53,3.84,15,(zc-3.84)/15,.31,wall='zg_tilef',ceil=lambda s:6.44+(s-8.53)*.5)
# ---------- 땅
RECESS=FN.poly(EN0,EN1,-DO-.02,.02);HALL=unary_union([FN.poly(5,26,-DH,-DO),pl(E_,E_['se'],E_['se']+1.8,.03,4.33)]).difference(pl(E_,0,E_['se'],-.1,4.5))
TRC=np.array([71.2,268.4]);TRR=11.;arcp=lambda c,r,a0,a1,n=40:[(c[0]+r*cos(a),c[1]+r*sin(a)) for a in np.linspace(a0,a1,n)]
WEDGE=Polygon([tuple(RC),*arcp(RC,17,rad(193),rad(276),20)]);HOLE=Point(*TRC).buffer(TRR,quad_segs=20).union(Point(*RC).buffer(R1+.25,quad_segs=20)).difference(WEDGE.difference(Point(*RC).buffer(R1+.25,quad_segs=20)))
CSH=FL['C'];SHAFT=pl(CSH,8.1,CSH['se']+.0,-.22,3.42)
SO=[pl(E_,-.02,E_['se'],.03,4.33),pl(M_,4.35,M_['se'],-.1,6.1),pl(CSH,8.5,CSH['se'],.02,3.18)]
base=box(*GB).difference(unary_union([HOLE,LUG.difference(RECESS),*SO,ISL_N]))
PV_={k:v.intersection(base) for k,v in PAVE.items()};PV_['W']=unary_union([PV_['W'],LUP.difference(LUG).intersection(base),box(42,122.6,66,127).intersection(base),RECESS]).difference(PV_['NP']);allp=unary_union(list(PV_.values()))
kerb=unary_union([p.difference(p.buffer(-.28,join_style=2)) for k,p in PV_.items()]).difference(unary_union([LUP.buffer(1.),PV_['NP'].buffer(.4).intersection(PV_['W'].buffer(.4)),HOLE.buffer(.6)]))
art=Polygon(smooth([(74.6,172.4),(76.,152.6),(79.5,152.4),(84.5,153.8),(87.8,157.),(88.4,162),(87.6,172.4)],1,True)).intersection(PV_['S'])
bandp=[]                                                                     # 광장 바닥의 어두운 띠: 북쪽 광장의 격자(점군 색에서 읽은 방향), 역 앞 보도의 마름모
for i in range(-9,10):
    for a in(rad(6.),rad(96.)):c=np.array([42.,262.])+np.array([-sin(a),cos(a)])*i*5.6;v=np.array([cos(a),sin(a)])*60;bandp.append(path([c-v,c+v],.42))
bandN=unary_union(bandp).intersection(PV_['NP'].intersection(box(20,240,57,290))).difference(kerb)
bandW=unary_union([path([FE.p(u,-1.2,0)[:2],FE.p(u+4.6,3.4,0)[:2]],.36) for u in np.arange(4,118,9.2)]+[path([FE.p(u+9.2,-1.2,0)[:2],FE.p(u+4.6,3.4,0)[:2]],.36) for u in np.arange(4,118,9.2)]).intersection(PV_['W']).difference(kerb)
ground('zg_kerb',kerb,1.);ground('zeg_plz',PV_['NP'].difference(unary_union([kerb,bandN])),4.8,rot=rad(6));ground('zeg_band',unary_union([bandN,bandW]),2.4)
ground('zeg_pave',unary_union([PV_[k] for k in('W','E1','E2','E3','E4','SW')]).difference(unary_union([kerb,bandW])),2.4,rot=.12);ground('zeg_art',art,16.);ground('zeg_plz',PV_['S'].difference(unary_union([kerb,art])),4.8,rot=.1)
ground('zg_asph',base.difference(allp),6.)
FAR=Point(85,215).buffer(300,quad_segs=16).difference(unary_union([box(*GB),box(-900,-900,60,322),box(-900,320,0,900),box(-900,-900,900,30)]))
for i in range(0,10):
    for j in range(0,14):sheet('zg_asphb',FAR.intersection(box(i*40,j*40,i*40+40,j*40+40)),Fz,6.)
road=base.difference(allp)
def L_(P,w=.15,m='zg_line',dash=None):
    P=[np.array(q,float) for q in P];g=path(P,w) if dash is None else unary_union([path([a+(b-a)*u,a+(b-a)*min(1,u+dash[0]/np.hypot(*(b-a)))],w) for a,b in zip(P,P[1:]) for u in np.arange(0,1,dash[1]/np.hypot(*(b-a)))]);ground(m,g.intersection(road),1.,.006,False)
def cross(c,L,w,ang,gap=.9):
    """건널목: 줄이 늘어선 방향 ang"""
    d=np.array([cos(ang),sin(ang)]);n=np.array([-d[1],d[0]]);c=np.array(c)
    for u in np.arange(-L/2+.25,L/2-.2,gap):ground('zg_line',Polygon([c+d*a+n*b for a,b in((u,-w/2),(u+.45,-w/2),(u+.45,w/2),(u,w/2))]).intersection(road),1.,.006,False)
XW2=[*XW,((101.2,280.5),9.,5.,-.05),((104.8,291.),6.,5.,1.2),((113.,291.5),11.,4.5,-.4)]
for c,L,w,a in XW2:cross(c,L,w,a)
L_([(66.6,236),(68.6,214),(70.6,194),(72.,176)]);L_([(62.,236),(64.4,214),(66.8,194)],.12,dash=(3,8));L_([(74.5,170),(76.6,142)],.12);L_([(84.4,247),(87.,226),(88.8,204),(91.6,186)]);L_([(88.6,246),(91.2,262),(97.4,276.5)]);L_([(94.6,170),(96.,148)],.12,dash=(3,8));L_([(92.4,168),(94.,148)])
for y0 in(300.,304.5,309.):L_([(20,y0+9),(96,y0-6.)],.15,dash=(5,10) if y0!=304.5 else None)
def tacl(P,w=.3):
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),4.):
            d=(q-p)/np.hypot(*(q-p));n=np.array([-d[1],d[0]])*w/2;L=np.hypot(*(q-p));P4('zg_tac',[(*c,float(Fz(*c))+.022) for c in(p-n,p+n,q+n,q-n)][::-1],None,uv=[(0,0),(L/.3,0),(L/.3,1),(0,1)])
up_=lambda u,o:tuple(FE.p(u,o,0)[:2]);nq=lambda u,o:tuple(FN.p(u,o,0)[:2])
tacl([up_(6,1.6),up_(114,1.6),(57.0,249.6),nq(18,4.)]);tacl([nq(18,4.),nq(18,-.9)]);tacl([nq(18,4.),(46.2,262),(47.5,280),(52,294)]);tacl([up_(51.5,1.6),(67.9,177.4)],.6);tacl([(72.9,177.4),(80,177.4),(89.6,177.6)]);tacl([(41.,268.4),(46.2,268.8)])
tacl([(97.0,178.6),(100.3,178.4),(100.6,188.9)]);tacl([(98.9,197.),(98.4,201),(98.8,226),(95.4,240.6)]);tacl([(96.6,248.),(100.8,258),(105.6,268),(106.6,280)]);tacl([(100.2,141),(103.6,141.5),(105.4,150),(103.2,165),(100.3,178.4)])
# ---------- 나선 차도, 둥근 환기탑, 깊은 도랑
hc_=np.array(orient(HOLE.simplify(.01)).exterior.coords);TF=1.3
for a,b in zip(hc_,hc_[1:]):side('zeg_wb',b,a,TF-.1,up(.0),.3,1.6);cw(a,b,up(-.6),up(2.4))
wl=path(hc_,.34).difference(WEDGE.buffer(.2).intersection(Point(*RC).buffer(R1+1.2).difference(Point(*RC).buffer(R1-.4))) if 0 else Polygon([RC+np.array(q) for q in((-9.,-3.2),(-9.,2.4),(-6.6,2.4),(-6.6,-3.2))]));prism('zeg_wb',wl,up(-.05),up(.72),'zg_kerb',.25,1.6);obs(HOLE.buffer(.2))
sheet('zg_asph',HOLE,TF,6.,False,.3)
A0=rad(193);nn=56
for i in range(nn):
    t0,t1=A0-rad(250)*i/nn,A0-rad(250)*(i+1)/nn;zz=lambda k:max(TF+.02,float(Fz(*(RC+np.array([-6.5,-1.5]))))-(k/nn)**1.1*4.6);z0,z1=zz(i),zz(i+1);pt=lambda r,t,z:(RC[0]+r*cos(t),RC[1]+r*sin(t),z)
    P4('zg_red',[pt(R0,t0,z0),pt(R0,t1,z1),pt(R1,t1,z1),pt(R1,t0,z0)],.25,(4.,4.));P4('zg_white',[pt(R1,t0,TF),pt(R1,t1,TF),pt(R1,t1,z1+.8),pt(R1,t0,z0+.8)][::-1],.3,(2.,2.));P4('zg_white',[pt(R1-.18,t0,z0),pt(R1-.18,t1,z1),pt(R1-.18,t1,z1+.8),pt(R1-.18,t0,z0+.8)],.3,(2.,2.));P4('zg_kerb',[pt(R1-.18,t0,z0+.8),pt(R1-.18,t1,z1+.8),pt(R1,t1,z1+.8),pt(R1,t0,z0+.8)],None)
prism('zeg_paint',Point(*RC).buffer(R0,quad_segs=14),TF,9.2,'zg_roofd',.3,2.);cyl=Point(*RC).buffer(R0+.55,quad_segs=14).difference(Point(*RC).buffer(R0-.1,quad_segs=14))
for z in np.arange(5.,8.7,.42):tube('zeg_lvb',[(RC[0]+(R0+.02)*cos(a),RC[1]+(R0+.02)*sin(a),z) for a in np.linspace(0,2*np.pi,41)],.05,6)
for z in(6.6,8.9,11.6):prism('zeg_paint',cyl,z,z+.32,None,.3)
for i in range(28):
    a=i/28*2*np.pi;c,s=cos(a),sin(a);tube('zg_white',[(RC[0]+(R0+.3)*c,RC[1]+(R0+.3)*s,z) for z in(8.9,11.8)],.07,6);f=[(RC[0]+(R0+.1)*cos(p)*c,RC[1]+(R0+.1)*cos(p)*s,11.8+3.4*sin(p)) for p in np.linspace(0,1.45,8)];tube('zg_white',f,.05,6)
for p in np.linspace(.2,1.3,6):tube('zg_white',[(RC[0]+(R0+.1)*cos(p)*cos(a),RC[1]+(R0+.1)*cos(p)*sin(a),11.8+3.4*sin(p)) for a in np.linspace(0,2*np.pi,37)],.035,6)
sheet('zg_dark',Point(*RC).buffer(R0),9.25)
# ---------- 화단, 나무
def scatter(P,n,seed):
    g=np.random.default_rng(seed);x0,y0,x1,y1=P.bounds;o=[]
    while len(o)<n:
        q=g.uniform((x0,y0),(x1,y1))
        if P.contains(Point(q)):o.append((*q,g.uniform(.75,1.25)))
    return o
def bed(P,h,t='zg_soil',m='zg_rail'):
    for p in polys(P):prism(m,p,up(-.05),up(h),'zg_kerb',.25,1.6);sheet(t,p.buffer(-.28),up(h+.05),2.6,False,.3)
    obs(P)
mound=lambda P,n,h,r,s0:[blob(('zg_leaf','zg_leaf2')[i%2],(x,y,float(Fz(x,y))+h*.7),r*g_,.55,s0+i) for i,(x,y,g_) in enumerate(scatter(P,n,s0))]
HB=HOLE.buffer(.36,join_style=2)
for P,h,n,s0 in((BEDW,.75,15,100),(BEDE,.75,20,200),(BEDS,.6,14,300)):P=max(polys(P.difference(HB).difference(ISL_N.buffer(.4))),key=lambda p:p.area);bed(P,h,'zg_soil','zeg_wb');mound(P.buffer(-.9),n,h,1.05,s0)
for c,r in(((40,287),2.6),((56.2,288.6),1.7)):p=Point(*c).buffer(r,quad_segs=10);bed(p,.5,'zg_soil','zg_kerb')
bed(Polygon([(50.6,286.2),(52.6,284.2),(53.8,285.4),(52.,288.)]),.5);tree(40,287,float(Fz(40,287)),16.5,6.8,3);tree(56.2,288.6,float(Fz(56,288)),7.5,2.9,5);tree(59.4,272.5,float(Fz(59,272)),11.5,4.2,7);tree(89,279.4,float(Fz(89,279)),12,4.4,9,('zeg_leafa','zeg_leafa'));tree(88,272.4,float(Fz(88,272)),7,2.6,11,('zeg_leafa','zg_leaf2'))
for k,(P,n) in enumerate((([(74.3,152.6),(75.5,152.6),(74.4,172.6),(73.2,172.6)],16),([(89.6,148.6),(90.9,148.6),(90.3,157.5),(89.2,164.6),(88.6,164.6)],12))):P=Polygon(P).intersection(ISL_S);bed(P,.62,'zg_soil','zg_conc');[blob('zg_leaf2' if i%2 else 'zg_leaf',(x,y,float(Fz(x,y))+.95),.62*g_,.8,500+k*40+i,.2) for i,(x,y,g_) in enumerate(scatter(P.buffer(-.35),n,40+k))]
# 둥근 화분과 지어낸 조형물
c=(82.5,159.);z=float(Fz(*c));p=Point(*c).buffer(4.5,quad_segs=12);prism('zeg_paint',p,up(-.05),7.2,'zg_kerb',.2,1.8);sheet('zg_soil',p.buffer(-.5),7.24,2.6,False,.3);obs(p);[blob('zg_flower' if i%3 else 'zg_leaf2',(x,y,7.35),.5*g_,.6,600+i) for i,(x,y,g_) in enumerate(scatter(p.buffer(-.9).difference(Point(*c).buffer(1.6)),26,8))]
prism('zeg_paint',Point(*c).buffer(1.25,quad_segs=8),7.2,7.7,None,.12)
for k,(r,h,t0) in enumerate(((1.05,8.75,.2),(.78,9.35,1.3),(.5,9.8,2.4))):               # 서로 기울어 겹친 고리 셋(지어낸 모양)
    u=np.array([cos(t0),sin(t0),0]);v=np.array([-sin(t0)*.35,cos(t0)*.35,.94]);tube('zeg_chrome',[np.array([*c,h])+u*r*cos(a)+v*r*sin(a) for a in np.linspace(0,2*np.pi,33)],.13-.02*k,10)
# ---------- 흰 콘크리트 계단 지붕(아래 지하상가는 다른 구역이라 셔터로 막음)
def shelter(k,c,d,L,W,RZ,dn,open_=False):
    c,d=np.array(c),np.array(d,float);d/=np.hypot(*d);d*=dn;a,b=c-d*L/2,c+d*L/2;F=Face(a,b);h=W/2;g=float(Fz(*c));rp=F.poly(-.25,F.L+.25,-h-.25,h+.25);zb=lambda x,y:np.full(np.shape(x),RZ-.42)
    prism('zeg_paint',rp,RZ-.42,RZ,'zg_roof',.25,1.8,'zeg_paint')
    for s in(-1,1):
        q=F.poly(0,F.L,s*h-(.24 if s>0 else 0),s*h+(.24 if s<0 else 0))
        if not open_:prism('zeg_wb',q,up(-.05),up(1.),'zg_kerb',.2,1.6)
        for u in np.linspace(.2,F.L-.2,4):p=F.poly(u-.19,u+.19,s*h-(.36 if s>0 else 0),s*h+(.36 if s<0 else 0));prism('zeg_paint',p,up(-.05) if open_ else up(.98),RZ-.42,None,.2,1.8)
        if not open_:
            for i in((0,) if k in('S1','S3','S4') else (2,) if L>8 else (0,)):
                u0,u1=[(F.L-.4)*(i+j)/3+.4 for j in(0,1)];u1-=.4
                for z in np.arange(g+1.35,RZ-.5,.13):F.box('zeg_paint',u0,u1,s*h-.14*s-.02,s*h-.14*s+.02,z,z+.08,'fk')
    if open_:return F
    G=Face(F.p(0,h,0)[:2],F.p(0,-h,0)[:2]);G=G if G.n@d<0 else Face(G.b,G.a);G.box('zeg_wb',0,W,-.24,0,g-.3,g+1.,'fkt',.2,1.6);G.pan('map',W/2,1.3,1.0,g+1.3) if W<4 else G.pan('a%d'%(ord(k[1])%4),W/2,1.0,1.4,g+1.1)
    n=8;wi=h-.3                                                               # 여덟 단만 내려가고 셔터
    Pt=lambda u,o,z:F.p(F.L-.5-u,o,z)
    for i in range(n):
        z=g-i*.16;P4('zg_step',[Pt(i*.3,wi,z),Pt(i*.3,-wi,z),Pt(i*.3+.3,-wi,z),Pt(i*.3+.3,wi,z)][::-1] if 0 else [Pt(i*.3+.3,-wi,z),Pt(i*.3,-wi,z),Pt(i*.3,wi,z),Pt(i*.3+.3,wi,z)],.15,(1.2,1.2))
    zb=g-n*.16;E=Face(Pt(n*.3,-wi,0)[:2],Pt(n*.3,wi,0)[:2]);E=E if E.n@d>0 else Face(E.b,E.a);E.q('zg_shut',0,E.L,zb,zb+2.5,0.,res=.12,uvm=1.9);E.box('zeg_paint',0,E.L,-.1,.05,zb+2.5,RZ-.4,'f',.15,1.8);E.pan('closed',E.L/2,1.0,.68,zb+1.0)
    for s in(-1,1):Q=[F.p(F.L-.5-n*.3,s*wi,zb),F.p(F.L-.5,s*wi,zb),F.p(F.L-.5,s*wi,g+1.),F.p(F.L-.5-n*.3,s*wi,g+1.)];P4('zg_white',Q if s<0 else [Q[1],Q[0],Q[3],Q[2]],.15,(1.8,1.8))
    P4('zg_step',[F.p(F.L-.5,-wi-.3,g+.012),F.p(F.L+.02,-wi-.3,g+.012),F.p(F.L+.02,wi+.3,g+.012),F.p(F.L-.5,wi+.3,g+.012)],.15,(1.2,1.2));LAMPS.append((*F.p(F.L*.7,0,0)[:2],RZ-.5,3));F.box('tube',F.L*.7-.6,F.L*.7+.6,-.03,.03,RZ-.48,RZ-.42,'fklrb');obs(F.poly(-.02,F.L+.02,-h-.02,h+.02))
    H=Face(F.p(F.L+.25,-h,0)[:2],F.p(F.L+.25,h,0)[:2]);H=H if H.n@d>0 else Face(H.b,H.a);H.pan('stairs',W/2,1.4,.364,RZ-.40,o=.02,lit=True,frame=None)
S5=((97.4,257.6),(.44,.898),8.4,3.8,8.03,1)
for k,v in SHEL.items():shelter(k,*v)
# 마루노우치선 통로에서 올라오는 계단의 지붕(실제로 걸어 올라오는 곳)
q=M_;P=q['P'];RZ=7.5;g=zm;a,b=4.35,13.1;F=shelter('M',(P((a+b)/2,3.,0)[:2]),q['d'],b-a,6.5,RZ,1,True)
P4('zg_conc',[P(a,.03,4.3),P(a,5.97,4.3),P(a,5.97,float(Fz(*P(a,3,0)[:2]))+1.),P(a,.03,float(Fz(*P(a,3,0)[:2]))+1.)][::-1],.15,(2.,2.));P4('zg_conc',[P(a,.03,4.3),P(a,5.97,4.3),P(a,5.97,4.36),P(a,.03,4.36)],None)
w3=pl(q,a-.22,a,-.25,6.25);prism('zeg_wb',w3,up(-.05),up(1.),'zg_kerb',.2,1.6);obs(w3)
for w,sg in((q['w0'],-1),(q['w1'],1)):
    K=np.linspace(a,q['se'],5)
    for x,y in zip(K,K[1:]):
        g0,g1=[float(Fz(*P(s,w,0)[:2]))+1. for s in(x,y)];Q=[P(x,w,q['zt'](x)-.2),P(y,w,q['zt'](y)-.2),P(y,w,g1),P(x,w,g0)];P4('zg_white',Q if sg<0 else [Q[1],Q[0],Q[3],Q[2]],.13,(1.8,1.8))
    wb=pl(q,a-.2,b-.6,w-.25 if sg<0 else w,w if sg<0 else w+.25);prism('zeg_wb',wb,up(-.02),up(1.),'zg_kerb',.2,1.6);obs(wb.buffer(.04,join_style=2))
    for x,y in zip(K,K[1:]):cw(P(x,w,0)[:2],P(y,w,0)[:2],q['zt'](x)-.3,q['zt'](x)+3.)
for x,y in((-.0,.3),(.3,2.3),(2.3,a)):[cw(P(x,w,0)[:2],P(y,w,0)[:2],q['zt'](x)-.3,min(q['zt'](x)+2.4,4.2)) for w in(q['w0'],q['w1'])]
for s in(6.,8.4,11.):LAMPS.append((*P(s,3.,0)[:2],RZ-.5,3));tube('tube',[P(s,2.3,RZ-.46),P(s,3.7,RZ-.46)],.03,8)
for s in(.9,2.8):LAMPS.append((*P(s,3.,0)[:2],2.45+max(0,s-.3)*.62-.12,3));tube('tube',[P(s,2.3,2.42+max(0,s-.3)*.62),P(s,3.7,2.42+max(0,s-.3)*.62)],.03,8)
H=Face(P(b+.25,.2,0)[:2],P(b+.25,5.8,0)[:2]);H=H if H.n@q['d']>0 else Face(H.b,H.a);H.pan('stairs',H.L/2,1.9,.5 if 0 else .40,RZ-.41,o=.02,lit=True,frame=None);H.pan('sta',1.2,1.8,.36,RZ-.39,o=.02,frame=None)
# ---------- 환기 건물, 흰 건물, 유리 피라미드, 뒤집힌 쐐기 건물, 흰 철골
ISZ=ISLZ;prism('zg_conc',ISL_N,up(-.05),ISZ,'zg_asph',.3,2.5);obs(ISL_N)
def house(P,z0,z1,m='zeg_paint',door=True):prism(m,P,z0,z1-.3,None,.25,1.8);prism('zeg_paint',P.buffer(.3,join_style=2),z1-.3,z1,'zg_roof',.3,1.8,'zeg_paint');obs(P)
rot=lambda x0,x1,y0,y1,a=.125:Polygon([(x0,y0),(x1,y0+(x1-x0)*a),(x1,y1),(x0,y1-(x1-x0)*a)])
for P,ch in((rot(74.,87.,178.4,182.),(83.2,180.8)),(rot(72.,84.,201.6,205.2),(81.4,203.8))):
    house(P,up(-.05),9.2);r=np.array(orient(P).exterior.coords)
    for a,b in zip(r,r[1:]):
        F=Face(a,b);k=max(1,int(F.L/2.4))
        for i in range(k):u=F.L*i/k;F.box('zeg_paint',u-.12,u+.12,0,.12,6.2,8.9,'flr');[F.box('zg_metal',u+.3,u+F.L/k-.3,0,.03,z,z+.12,'ft') for z in np.arange(7.,8.6,.26)]
    zs=[(1.75,9.2),(1.55,10.1),(1.25,11.2),(.95,12.1),(.9,12.1),(.001,11.9)];B.lathe('zeg_paint',*ch,zs,28)
house(rot(67.9,80.1,239.9,244.8,.1),ISZ-.1,9.2);F=Face((67.9,239.9),(80.1,241.1));[F.box('zg_metal',u,u+1.6,0,.04,ISZ,ISZ+2.1,'flrt') for u in(1.,6.,9.)]
py=np.array([(69.9,210.1),(83.4,211.5),(82.3,220.8),(68.8,219.4)]);ap=np.array([78.,215.7,11.2]);prism('zg_kerb',Polygon(py).buffer(.3,join_style=2),ISZ,ISZ+.45,None,.3)
for a,b in zip(py,np.roll(py,-1,0)):
    A=np.array([[*a,ISZ+.45],[*b,ISZ+.45],[*ap]]);n=np.cross(A[1]-A[0],A[2]-A[0]);n/=np.linalg.norm(n);B.addfix('zeg_pyr',A,np.tile(n,(3,1)),np.zeros((3,2)),[[0,1,2]])
    for i in range(1,7):t=i/7;e=1-abs(2*t-1);s=A[0]+(A[1]-A[0])*t;k=A[0]*(1-t)+A[1]*t;tp=(A[0] if t<.5 else A[1]);tp=tp+(A[2]-tp)*e;bar('zeg_paint',s+n*.07,tp+n*.07,.035,6)
    for i in range(1,4):t=i/4;bar('zeg_paint',A[0]+(A[2]-A[0])*t+n*.07,A[1]+(A[2]-A[1])*t+n*.07,.035,6)
    bar('zeg_paint',A[0]+n*.05,A[2]+n*.05,.07,8);bar('zeg_paint',A[0]+n*.07,A[1]+n*.07,.06,8)
wd=Polygon([(78.2,140.7),(90.6,142.),(89.9,147.8),(77.7,146.3)]);wt=lambda x,y:8.2+np.clip((np.asarray(y)-140.7)/7,0,1)*1.4;prism('zeg_paint',wd,up(-.05),wt,None,.25,1.8);obs(wd)
r=np.array(orient(wd).exterior.coords)
for a,b in zip(r,r[1:]):
    F=Face(a,b)
    if F.L>9 and F.n[1]>0:F.box('zg_glass',1.2,F.L-1.2,0,.03,6.6,8.4,'f');[F.box('zg_metal',u-.03,u+.03,0,.06,6.6,8.4,'flr') for u in np.linspace(1.2,F.L-1.2,7)]
    if F.L>9 and F.n[1]<0:F.box('zeg_lvb',2.,5.,0,.03,6.5,7.9,'f');F.box('zg_metal',7,8.,0,.04,6.3,8.1,'flrt')
fr=[(89.2,173),(89.8,166),(89.8,160),(88.5,155.5),(84,152.5),(79.5,150.8),(77.8,148.4)];fr=smooth(fr,2);W_=np.r_[0,np.cumsum(np.hypot(*np.diff(fr,axis=0).T))]
for z in(10.1,8.9):tube('zeg_paint',[(*p,z) for p in fr],.09,8)
for s in np.arange(.2,W_[-1],3.3):p=[np.interp(s,W_,fr[:,i]) for i in(0,1)];z=float(Fz(*p));bar('zeg_paint',(*p,z-.1),(*p,10.1),.075,8);obs(Point(p).buffer(.13,quad_segs=2));bar('zeg_paint',(*p,10.1),(*(np.array(p)+(np.array([92.4,p[1]])-p)*(1 if p[1]>156 else .4)),9.6),.05,6)
tube('zeg_paint',[(92.4,y,9.6) for y in(173,156.5)],.08,8)
for y in(172.8,167.5,162.,156.8):bar('zeg_paint',(92.4,y,float(Fz(92.4,y))-.1),(92.4,y,9.6),.075,8);obs(Point(92.4,y).buffer(.14,quad_segs=2))
# ---------- 서쪽 공사 가림벽, 난간, 가로등, 신호등, 표지, 차
HR=np.array([(28.0,243.6),(28.4,246.2),(33.2,251.6),(34.1,257.5),(32.6,269),(30.9,276),(28.,284),(26.2,295),(25.8,307.4)])
for a,b in zip(HR,HR[1:]):
    F=Face(b,a);F=F if F.n[0]>0 else Face(a,b);n=max(1,int(round(F.L/2.)))
    for i in range(n):g=float(Fz(*F.p(F.L*(i+.5)/n,0,0)[:2]));F.box('zg_white',F.L*i/n+.01,F.L*(i+1)/n-.01,-.05,0,g-.15,g+3.,'fkt',.25,1.8)
    obs(path([a,b],.2))
F=Face(HR[3],HR[2]) if Face(HR[3],HR[2]).n[0]>0 else Face(HR[2],HR[3]);F.pan('long',F.L/2,4.4,.73,float(Fz(34,254))+1.6)
def arch(P,h=.8):
    """둥근 무늬가 있는 초록 난간"""
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),2.):
            f=lambda t,e:(*(p+(q-p)*t),float(Fz(*(p+(q-p)*t)))+e)
            for t in(0.03,.97):tube('zeg_gr',[f(t,-.05),f(t,h)],.035,6)
            for e in(h,.18):tube('zeg_gr',[f(0.03,e),f(.97,e)],.026,6)
            tube('zeg_gr',[f(t,.18+(h-.24)*sin(np.pi*(t-.03)/.94)**.7) for t in np.linspace(.03,.97,11)],.018,6);tube('zeg_gr',[f(t,h-.02-(h-.34)*sin(np.pi*(t-.03)/.94)) for t in np.linspace(.03,.97,11)],.014,5)
    obs(path(P,.12))
def edge(P,k0,k1,o=.45,n=None):
    """보도 가장자리에서 o만큼 안쪽 선의 k0~k1(비율)"""
    r=P.buffer(-o,join_style=1).exterior;L=r.length;return [r.interpolate(L*t).coords[0] for t in np.linspace(k0,k1,n or max(2,int((k1-k0)*L/3)))]
def along(P,pts,o=.45):
    """점들 사이를 보도 가장자리 안쪽 선을 따라 이음"""
    r=max(polys(P.buffer(-o)),key=lambda p:p.area).exterior;t=[r.project(Point(p)) for p in pts];L=r.length;d=t[1]-t[0];d=(d+L/2)%L-L/2;return [r.interpolate((t[0]+d*u)%L).coords[0] for u in np.linspace(0,1,max(2,int(abs(d)/2.5)+1))]
for k,p,q in(('E3',(97.0,187.6),(96.2,181.4)),('E3',(96.4,174.6),(97.8,166)),('E3',(99.6,146),(98.7,143.4)),('E3',(100.6,137),(106,133)),('E2',(104.6,195.2),(114,193)),('E2',(94.4,200),(93.9,204)),('E2',(94.9,214),(94.9,226)),('E2',(89.6,237.6),(89.6,231.5)),('E2',(100.6,241.),(112,236.6)),('E1',(92.8,253.6),(95.6,265.2)),('E1',(97.2,268.4),(100.,274.)),('E1',(107,285.2),(118,284.4)),('E4',(98.,125.2),(110,124.4))):arch(along(PAVE[k],(p,q)))
for p,q in(((66.0,190),(63.4,212)),((62.8,217),(59.8,241)),((70.8,136.6),(68.6,166)),((67.9,172),(67.8,174.4)),((67.2,180.5),(66.2,188))):P_=along(PAVE['W'],(p,q),.35);railing(P_,.95,2.2,3,'zg_dark');obs(path(P_,.1))
P_=along(PAVE['NP'],((93.4,291.2),(30,305.6)),.4);n=len(P_)
for i in range(0,n-2,5):railing(P_[i:i+4],.85,2.4,2,'zg_steel');obs(path(P_[i:i+4],.1))
P_=along(ISL_N,((69.6,240),(71.,200.6)),.3);P2=along(ISL_N,((84.6,204),(81.8,243)),.3)
for Q in(P_,P2):
    for a,b in zip(Q,Q[1:]):tube('zg_metal',[(*a,ISZ),(*a,ISZ+.85)],.03,6);tube('zg_steel',[(*(np.array(a)+(np.array(b)-a)*t),ISZ+.78-.18*sin(np.pi*t)) for t in np.linspace(0,1,6)],.014,5)
for x,y,a in((63.0,226.,3.0),(65.6,200.,3.),(69.8,168.,3.),(88.4,188.,.3),(94.6,218.,.1),(90.4,236.,.6),(95.,262.,.5),(60.4,256.,1.),(48.,298.,1.4),(76.,292.2,1.4),(98.4,158.,.1),(98.9,144.,.1),(80.,122.5,1.5),(70.6,212.,.1),(71.8,232.,.1)):
    if ISL_N.contains(Point(x,y)):x+=0
    lamp_post(x,y,a,9.5)
def signal(x,y,ang,L=5.):
    z=float(Fz(x,y));tube('zg_dark',[(x,y,z-.1),(x,y,z+7.4)],.11,10);d=np.array([cos(ang),sin(ang)]);n=np.array([-d[1],d[0]]);tube('zg_dark',[(x,y,z+5.4),(*(np.array([x,y])+d*L),z+5.7)],.06,8);obs(Point(x,y).buffer(.22,quad_segs=2))
    for s in(1,-1):
        F=Face(np.array([x,y])+d*(L-1.4 if s>0 else L)+n*.1*-s,np.array([x,y])+d*(L if s>0 else L-1.4)+n*.1*-s);F.box('zg_dark',0,1.3,-.1,.05,z+5.45,z+5.87,'flrtb')
        for i,m in enumerate(('zg_dark','zg_dark','lampr')):q=F.p(.24+i*.41,.055,z+5.66);t=np.linspace(0,2*np.pi,17);V=np.array([q+np.r_[F.d*cos(v)*.15,0]+np.array([0,0,.15*sin(v)]) for v in t]);B.addfix(m,np.r_[V,[q]],np.tile(np.r_[F.n,0],(18,1)),np.zeros((18,2)),[[k,k+1,17] for k in range(16)])
signal(97.8,280.4,.5);signal(103.6,279.8,2.9);signal(104.6,130.6,3.0,5.5)
for x,y,k,w,h,z,a in((90.3,168.6,'one',.6,.6,2.2,1.5),(72.2,189.4,'one',.6,.6,2.2,-1.6),(74.6,187.6,'park',.6,.6,2.3,3.1),(94.8,245.9 if 0 else 248.6,'park',.5,.5,2.3,-2.),(57.6,262.,'smok',.9,.45,2.1,3.),(97.9,196.6,'smok',.9,.45,2.1,-2.3),(54.,283.6,'plaza',.8,.8,1.7,2.6),(77.4,176.4,'plaza',.7,.7,1.8,2.8)):pole_sign(x,y,k,w,h,z,a)
for x,y,a in((49.5,283.,(.4,-1)),(100.6,172.4 if 0 else 180.6,(-1,.2))):PP.place(B,'map_board',x,y,PP.facing(*a),float(Fz(x,y)),True);obs(Point(x,y).buffer(.75))
def truck(x,y,ang,L=4.6,W=1.95,H=2.9,m='zeg_truck',z=None):
    """작은 짐차: 네모난 짐칸과 운전칸(상표 없음)"""
    d=np.array([cos(ang),sin(ang)]);c=np.array([x,y]);z=float(Fz(x,y)) if z is None else z;F=Face(c-d*L/2-np.array([d[1],-d[0]])*-W/2,c+d*L/2-np.array([d[1],-d[0]])*-W/2);bx=lambda *a,**k:F.box(*a,**k);bx(m,0,L*.70,-W if 0 else 0,W,z+.75,z+H,'flrtbk',.3)
    bx('zeg_truck',L*.72,L,.06,W-.06,z+.45,z+1.25,'flrtk');P4('zg_glass',[F.p(L,.1,z+1.25),F.p(L,W-.1,z+1.25),F.p(L-.35,W-.15,z+2.05),F.p(L-.35,.15,z+2.05)][::-1],None);bx('zeg_truck',L*.72,L-.35,.1,W-.1,z+2.05,z+2.12,'flrtk')
    for o,f in((W-.07,'f'),(.07,'k')):bx('zg_glass',L*.76,L-.36,min(o,.07) if f=='k' else W-.12,o if f=='f' else .12,z+1.25,z+2.05,f);bx('zeg_truck',L*.72,L*.76,.08,W-.08,z+1.25,z+2.05,'flk')
    for f,o0,o1 in(('f',W,W+.015),('k',-.015,0)):
        for u in np.arange(.02,L*.70,L*.70/5):bx('zg_metal',u,u+.05,o0,o1,z+.8,z+H-.05,f)
        for zz in(z+.75,z+H-.07):bx('zg_steel',0,L*.7,o0,o1+(.01 if f=='f' else 0),zz,zz+.07,f)
    [bx('zg_metal',-.02,0,o-.02,o+.02,z+.8,z+H-.05,'l') for o in(.04,W/2,W-.04)];[bx('zg_red',-.02,0,o-.12,o+.12,z+.55,z+.68,'l') for o in(.3,W-.3)]
    bx('zg_dark',.1,L-.1,.1,W-.1,z+.4,z+.75,'flrbk')
    for u in(L*.18,L*.86):
        for o,s in((.02,-1),(W-.02,1)):
            q=F.p(u,o,z+.36);t=np.linspace(0,2*np.pi,17);n=F.n*s
            for r,e,mm in((.36,.0,'zg_dark'),(.2,.01,'zg_metal')):
                V=np.array([q+np.r_[F.d*cos(v)*r*s*-1 if 0 else F.d*cos(v)*r*(1 if s>0 else -1),0]+np.array([0,0,sin(v)*r])+np.r_[n*e,0] for v in t]);B.addfix(mm,np.r_[V,[q+np.r_[n*e,0]]],np.tile(np.r_[n,0],(18,1)),np.zeros((18,2)),[[k,k+1,17] for k in range(16)])
    if z<6.15 or not ISL_N.contains(Point(x,y)):obs(F.poly(-.05,L+.05,-.05,W+.05))
for x,y,a,L,H in((91.2,166.4,96.,5.6,3.1),(97.0,159.6,-84.,4.6,2.7),(97.2,165.2,-82.,4.8,2.9),(92.3,218.6,-85.,5.8,3.2),(74.4,207.4,5.,4.6,2.8),(81.6,189.,185.,4.6,2.8)):
    if ISL_N.contains(Point(x,y)):truck(x,y,rad(a),L,1.95,H,z=ISZ)
    else:truck(x,y,rad(a),L,1.95,H)
for x,y,a,k in((93.2,151.,96,'van_white'),(98.0,152.,-84,'taxi_black'),(90.4,227.5,-84,'van_white'),(79.6,226.6,5,'van_white'),(79.2,229.6,5,'van_white'),(78.9,232.6,5,'taxi_black'),(72.2,226.,5,'van_white'),(71.6,232.,5,'van_white'),(81.,207.6,5,'van_white'),(92.6,263.,65,'taxi_black'),(65.4,219.,96,'taxi_yellow'),(100.,302.,-14,'taxi_green'),(60.,306.,-13,'taxi_black'),(76.,308.,167,'van_white'),(74.6,150.,-84,'taxi_black')):
    il=ISL_N.contains(Point(x,y));PP.place(B,k,x,y,a,ISZ if il else float(Fz(x,y)),False)
    if not il:t=rad(a);obs(path([(x-2.3*cos(t),y-2.3*sin(t)),(x+2.3*cos(t),y+2.3*sin(t))],1.9))
for x,y in((94.,194.),(95.,192.6),(92.8,246.6),(90.,196.5)):PP.place(B,'cone',x,y,0,float(Fz(x,y)),True);obs(Point(x,y).buffer(.25,quad_segs=2))
# ---------- 역 건물 위층: 가로 살, 흰 띠, 긴 유리
def slats(F,u0,u1,z0,z1,p=.42):
    F.q('zeg_lvb',u0,u1,z0,z1,-.28)
    for i in range(int(round((z1-z0)/p))):
        z=z0+i*p;F.q('zeg_lv',u0,u1,z+.05,z+.29,.0,-.06);F.h('zeg_lv',u0,u1,-.28,-.06,z+.29);F.h('zeg_lvu',u0,u1,-.28,.0,z+.05,True)
    for u in np.arange(u0+2.4,u1,4.8):F.box('zeg_lvb',u-.05,u+.05,-.28,-.10,z0,z1,'flr')
def upper(F,skip=()):
    F.box('zg_white',0,F.L,-1.,.0,SOF,B1,'fbt',.25,1.8);F.q('zg_glass',0,F.L,B1,G2,-1.);F.h('zg_white',0,F.L,-1.,0,G2,True);F.box('zg_white',0,F.L,-.3,.0,G2,B2,'ft',.25,1.8)
    for u in np.arange(.0,F.L+.1,2.4):F.box('zg_metal',min(u,F.L-.08),min(u,F.L-.08)+.08,-1.,-.92,B1,G2,'flr')
    e=[0]+[v for s in skip for v in s]+[F.L]
    for a,b in zip(e[::2],e[1::2]):slats(F,a,b,B2,LV1)
    for a,b in skip:slats(F,a,b,31.1,LV1)
    F.box('zg_white',0,F.L,-.4,.06,LV1,TOP,'ftb',.4,1.8)
upper(FE);upper(FN,[(EN0-.4,EN1+.4)]);upper(FS);FW.q('zg_white',0,FW.L,3.5,TOP,0.,res=.5,uvm=1.8);sheet('zg_roofd',LUP,TOP-.6);pent=Polygon([(33,150),(50,152),(44,206),(27,204)]);prism('zg_white',pent,TOP-.6,44.,'zg_roofd',.6,1.8)
for u in(6.,112.):                                                           # 창이 여섯 층으로 나란한 곳
    for i in range(6):z=18.6+i*2.95;FE.box('zg_finl',u-2.5,u+2.5,-.1,.10,z-.12,z,'ftb');FE.q('zg_winb',u-2.4,u+2.4,z,z+1.0,.04);FE.box('zg_finl',u-2.5,u+2.5,-.1,.10,z+1.,z+1.12,'ftb')
for i in range(3):z=27.+i*3.2;FN.q('zg_glassl',26.5,35.,z,z+1.6,.03);[FN.box('zg_metal',u-.04,u+.04,0,.06,z,z+1.6,'f') for u in np.arange(26.5,35.1,1.7)]
FE.pan('sta',71.,6.4,1.28,G2+.3,o=.05,frame=None);FE.pan('sta',20.,5.,1.,G2+.45,o=.05,frame=None);FE.pan('estore',86.,15.,1.5,29.,o=.06,frame=None);FN.pan('estore',6.,10.4,1.04,33.,o=.06,frame=None);FE.pan('bb2',100.,9.,4.5,21.,o=.25);FN.pan('v3',34.6,2.2,10.3,17.6,o=.2)
FN.box('zg_white',EN0-.4,EN1+.4,-.4,.9,G2,31.2,'flrtb',.3,1.8);FN.pan('bb0',18.,10.4,10.4,19.8,o=1.05);FN.q('zg_white',0,0.01,0,0.01,0.) if 0 else None
F=Face(FN.p(0,.9,0)[:2],FN.p(FN.L,.9,0)[:2]);F.pan('sta',18.,6.6,1.32,17.3,o=.05,frame=None)
FN.box('zg_white',EN0-.6,EN1+.6,-.2,.55,SOF-.6,B1,'flrtb',.25,1.8);F=Face(FN.p(0,.55,0)[:2],FN.p(FN.L,.55,0)[:2]);F.pan('east',18.,5.8,.58,SOF+.35,o=.05,frame=None)
for u,k,w in((7.,'s2',5.2),(14.6,'long',5.6),(21.,'soap',5.8),(29.,'s5',5.2)):FN.pan(k,u,w,{'s2':.73,'long':.93,'soap':.58,'s5':.74}[k],B1+.7,o=-.88,lit=True,frame=None)
FS.pan('ceast',15.,6.,.6,SOF+.4,o=.05,frame=None);FS.pan('estore',7.,10.,1.,33.,o=.06,frame=None)
# ---------- 1층: 처마 길의 기둥과 가게
def bay(F,a,b,o,g,zt,t,i):
    """가게 한 칸. o는 앞면 자리, t: s 가게, w 진열창, d 셔터, e 유리문, p 흰 벽과 포스터"""
    m=(a+b)/2;zs=min(g+3.05,zt-.5);sg='s%d'%(i%8);u=.0
    if t in 'swe':
        dp=1.1 if t!='e' else .9;HP_=FN.poly(5,26,-DH,-DO).buffer(.06);dp=max(.34,min([dp]+[d_-.02 for d_ in np.arange(.3,dp+.05,.04) for v_ in(a,m,b) if HP_.contains(Point(*F.p(v_,o-d_,0)[:2]))]));F.q('zg_cream',a,b,g,zs,o-dp,res=.25);F.h('zg_hall' if t!='w' else 'zg_cream',a,b,o-dp,o,g+(.35 if t=='w' else .015),res=.2,uvm=2.4);F.h('zg_cream',a,b,o-dp,o,zs,True,res=.25)
        for s,v in((1,a),(-1,b)):Q=[F.p(v,o,g),F.p(v,o-dp,g),F.p(v,o-dp,zs),F.p(v,o,zs)];P4('zg_cream',Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],.25)
        F.box('zg_glow',a+.3,b-.3,o-dp*.55,o-dp*.45,zs-.05,zs-.01,'b');LAMPS.append((*F.p(m,o-dp*.5,0)[:2],zs-.12,8))
        if t=='w':F.q('zg_granite',a,b,g-.2,g+.35,o,res=.2,uvm=2.4)
        F.q('kglasst',a,b,g+(.35 if t=='w' else 0),zs,o);n=max(2,int((b-a)/1.5));[F.box('zg_metal',v-.03,v+.03,o-.05,o+.03,g+(.35 if t=='w' else 0),zs,'flr') for v in np.linspace(a+.03,b-.03,n+1)];F.box('zg_metal',a,b,o-.05,o+.03,zs-.06,zs,'fb')
        c=np.random.default_rng(i*7+3)
        zb_=g+(.35 if t=='w' else .015);dq=min(.42,dp-.06);col_=lambda:('zg_white','zg_navy','zg_orgp','zg_red','zg_metal','zg_leaf2','zg_cream','zg_granite')[c.integers(8)]          # 진열(지어낸 것): 안쪽 벽의 선반과 앞쪽 받침 위의 작은 상자들
        for lv in((.9,1.35,1.8) if t=='s' else (1.25,)):
            if t=='e':break
            F.box('zg_white',a+.25,b-.25,o-dp+.01,o-dp+.01+dq*.6,zb_+lv-.03,zb_+lv,'flrtb');v=a+.32
            while v<b-.5:w_=c.uniform(.10,.30);h=c.uniform(.12,.34);F.box(col_(),v,v+w_,o-dp+.02,o-dp+dq*.5,zb_+lv,zb_+lv+h,'flrt') if c.random()<.86 else None;v+=w_+c.uniform(.02,.09)
        if t!='e':
            for v in np.arange(a+.75,b-.6,1.25):
                h=c.uniform(.45,.75) if t=='s' else c.uniform(.12,.3);F.box('zg_white',v-.42,v+.42,o-dp+.05,o-dp+.05+dq,zb_,zb_+h,'flrt')
                for k_ in range(3):w_=c.uniform(.14,.22);x_=v-.27+k_*.27;F.box(col_(),x_-w_/2,x_+w_/2,o-dp+.05+dq*.35,o-dp+.05+dq*.85,zb_+h,zb_+h+c.uniform(.1,.32),'flrt')
    elif t=='d':F.q('zg_shut',a,b,g-.05,zs,o-.03,res=.2,uvm=1.9)
    else:F.q('zg_white',a,b,g-.2,zs,o,res=.2,uvm=1.8);F.pan('a%d'%(i%4),m,1.35,1.89,g+.75,o=o+.05,lit=True)
    F.box('zg_white' if i%2 else 'zg_cream',a,b,o-.02,o+.10,zs,zt,'fb',.2,1.8);w=min(b-a-.3,(zt-zs-.12)*7.1,4.6)
    if t!='p' and w>1.2:F.pan(sg,m,w,w*.14,zs+(zt-zs-w*.14)/2,o=o+.12,lit=True,frame=None)
G=Face(FE.p(0,-ARC,0)[:2],FE.p(FE.L,-ARC,0)[:2]);nb=16;bw=FE.L/nb;kinds='pswwsewpswsewswp'
sheet('zg_white',FE.poly(0,FE.L,-ARC,-.0),SOF,1.8,True,.25);FN.h('zg_white',EN0-.4,EN1+.4,-DO,0,SOF-.62,True,.2,1.8)
for i in range(nb):
    a,b=i*bw,(i+1)*bw;g=float(Fz(*G.p((a+b)/2,.4,0)[:2]));t=kinds[i]
    if i in(0,):G.q('zg_tilef',a,b,g-.4,SOF,0.,res=.25,uvm=1.2)
    else:G.box('zg_white',a-.35,a+.35,-.02,.12,g-.3,SOF,'flr',.2,1.8);bay(G,a+.35,b-.35,0.,g,g+3.7,t,i);G.q('zg_white',a+.35,b-.35,g+3.7,SOF,.0,res=.25,uvm=1.8)
    if i>0:
        u=a;c=FE.poly(u-.45,u+.45,-1.,-.1);prism('zg_white',c,up(-.05),SOF,None,.2,1.8);prism('zg_granite',c.buffer(.015,join_style=2),up(-.05),up(.22),None,None);obs(c)
        q=Face(FE.p(u-.45,-.1,0)[:2],FE.p(u+.45,-.1,0)[:2])
        if i%3==1:q.pan('a%d'%(i%4),.45,.7,.98,g+.95,lit=True)
    if i>0 or 1:
        for v in(.28,.72):LAMPS.append((*FE.p(a+bw*v,-2.4,0)[:2],SOF-.06,3));FE.box('tube',a+bw*v-.6,a+bw*v+.6,-2.46,-2.34,SOF-.05,SOF-.005,'flrkb')
G.pan('gate',70.5,4.6,.46,float(Fz(*G.p(70.5,0,0)[:2]))+3.95,o=.12,lit=True,frame=None)
# 북쪽 앞면 1층
NE=Face(FN.p(ARC,0,0)[:2],FN.p(ARC,-.01,0)[:2]) if 0 else None
for a,b,t in((ARC,EN0-.4,'w'),(EN1+.4,30.2,'p'),(30.2,FN.L,'d')):
    g=float(Fz(*FN.p((a+b)/2,.6,0)[:2]));bay(FN,a+.3,b,-.02,g,g+3.8,t,int(a));FN.box('zg_white',a,a+.3,-.4,.06,g-.3,SOF,'flr',.2,1.8);FN.q('zg_white',a+.3,b,g+3.8,SOF,-.02,res=.25,uvm=1.8)
FN.box('zg_white',ARC-.02,ARC+.3,-3.,.0,4.6,SOF,'lf',.2,1.8);c=FN.poly(.1,1.,-1.,-.1);prism('zg_white',c,up(-.05),SOF,None,.2,1.8);obs(c)
for a,b in((EN0-.4,EN0),(EN1,EN1+.4)):FN.box('zg_white',a,b,-DO,.55,ZH-.4,SOF-.6,'flr',.2,1.8);obs(FN.poly(a,b,-DO,.55))
zd=ZH+2.7;FN.box('zg_steel',EN0,EN1,-DO-.08,-DO+.08,zd,zd+.22,'fkbt');FN.box('zg_glass',EN0,EN1,-DO-.02,-DO+.02,zd+.22,SOF-.6,'f');FN.box('zg_fin',EN0,EN1,-.5,-.2,SOF-1.45,SOF-.75,'fkb');FN.pan('gate',18.,6.6,.66,SOF-1.43,o=-.17,lit=True,frame=None)
dv=[EN0+.05,EN0+2.,EN0+4.,EN0+8.,EN0+10.,EN1-.05]
for v in dv:FN.box('zg_steel',v-.05,v+.05,-DO-.07,-DO+.07,ZH-.02,zd,'fklr')
for a,b in((dv[0],dv[1]),(dv[4],dv[5])):FN.box('kglasst',a,b,-DO-.01,-DO+.01,ZH+.05,zd,'fk');obs(FN.poly(a,b,-DO-.1,-DO+.1))
for v in(dv[1],dv[2],dv[3],dv[4]):obs(FN.poly(v-.06,v+.06,-DO-.08,-DO+.08))
for v in np.linspace(EN0+1.2,EN1-1.2,5):LAMPS.append((*FN.p(v,-.7,0)[:2],SOF-.7,3));FN.box('tube',v-.6,v+.6,-.76,-.64,SOF-.67,SOF-.62,'flrkb')
# 남쪽 앞면 1층과 중앙 동쪽 출구 계단의 흰 상자
q=CSH;P=q['P'];sx0,sx1=8.1,q['se'];um=FS.L-(LU[3][0]-P(sx1,3.42,0)[0])-.2
for i,(a,b,t) in enumerate(((.3,5.6,'d'),(5.6,11.2,'w'),(11.2,16.6,'s'),(16.6,um-.1,'p'))):g=float(Fz(*FS.p((a+b)/2,.6,0)[:2]));bay(FS,a+.3,b,-.02,g,g+3.7,t,i+3);FS.box('zg_white',a,a+.3,-.3,.06,g-.3,SOF,'flr',.2,1.8);FS.q('zg_white',a+.3,b,g+3.7,SOF,-.02,res=.25,uvm=1.8)
gs=float(Fz(*FS.p(20,.5,0)[:2]));FS.q('zg_white',um-.1,FS.L,SOF-.9,SOF,-.01,res=.2,uvm=1.8)
for w0,w1 in((-.22,.0),(3.2,3.42)):
    p=pl(q,sx0,sx1,w0,w1);prism('zg_white',p,up(-.05),SOF-.0,None,.2,1.8);obs(p.buffer(.01));K=np.linspace(8.53,sx1,4);w=q['w0'] if w0<0 else q['w1'];[cw(P(x,w,0)[:2],P(y,w,0)[:2],q['zt'](x)-.3,q['zt'](x)+2.6) for x,y in zip(K,K[1:])]
p=pl(q,sx0,sx0+.2,-.22,3.42);prism('zg_white',p,up(-.05),SOF,None,.2,1.8);obs(pl(q,sx0,8.5,-.22,3.42))
F=Face(P(sx1,3.42,0)[:2],P(sx1,-.22,0)[:2]);F=F if F.n[1]<0 else Face(F.b,F.a);zq=6.44+(sx1-8.53)*.5;F.box('zg_white',0,F.L,-.2,.15,zq,SOF-.2,'fb',.2,1.8);F.pan('ceast',F.L/2,3.3,.33,zq+.14,o=.17,lit=True,frame=None)
for s in(9.6,11.8):LAMPS.append((*P(s,1.6,0)[:2],6.44+(s-8.53)*.5-.14,3));tube('tube',[P(s,.9,6.44+(s-8.53)*.5-.05),P(s,2.3,6.44+(s-8.53)*.5-.05)],.03,8)
# ---------- 북쪽 입구 홀
sheet('zg_hall',HALL.union(pl(E_,E_['se'],E_['se']+.05,.03,4.33)),ZH,2.4,False,.10,True);SMO=pl(E_,E_['se']-1.4,E_['se']+.02,.03,4.33);sheet('zg_hallc',HALL,ZHC,1.2,True,.16)
hr=np.array(orient(HALL).exterior.coords);HWALL=[]
for a,b in zip(hr,hr[1:]):
    m=(a+b)/2;u,o=(m-FN.a)@FN.d,(m-FN.a)@FN.n
    if o>-DO-.05:
        side('zg_hallw',b,a,ZH-.05,ZHC+.02,.15,1.8) if not EN0<u<EN1 else None
        if not EN0<u<EN1:HWALL.append((a,b))
        continue
    if pl(E_,E_['se']-.05,E_['se']+.05,-.1,4.5).contains(Point(m)) and np.hypot(*(b-a))>3.5:P4('zg_hallw',[(*b,ZH+2.5),(*a,ZH+2.5),(*a,ZHC),(*b,ZHC)],.2,(1.8,1.8));continue
    side('zg_hallw',b,a,ZH-.05,ZHC+.02,.15,1.8);HWALL.append((a,b))
wq=[FN.p(u,-DO,0)[:2] for u in(5,EN0,EN1,26)];[(side('zg_hallw',wq[i],wq[i+1],ZH-.05,ZHC+.02,.15,1.8),HWALL.append((wq[i],wq[i+1]))) for i in(0,2)] if 0 else None
Fi=Face(FN.p(EN1,-DO-.09,0)[:2],FN.p(EN0,-DO-.09,0)[:2]);Fi.q('zg_hallw',0,Fi.L,zd+.2,ZHC,.0,res=.2,uvm=1.8)
for a,b in HWALL:cw(a,b,ZH-.3,ZH+2.4)
q=E_;P=q['P'];K=[q['sa'],*np.linspace(q['s0'],q['se'],5)]
for w in(q['w0'],q['w1']):[cw(P(x,w,0)[:2],P(y,w,0)[:2],q['zt'](x)-.3,q['zt'](x)+2.5) for x,y in zip(K,K[1:])]
cw(P(0,1.76,0)[:2],P(0,4.33,0)[:2],-.3,2.5);P4('zg_white',[P(.0,4.33,0),P(.0,1.76,0),P(.0,1.76,2.5),P(.0,4.33,2.5)],.13,(1.8,1.8))
for s in(.7,3.6,6.4,9.):z=(2.5 if s<1.3 else 2.5+(s-1.3)*ZH/9.28);LAMPS.append((*P(s,2.2,0)[:2],z-.14,3));tube('tube',[P(s,1.5,z-.05),P(s,2.9,z-.05)],.03,8)
for u in(7.5,11.,14.5,18.,21.5,24.5):
    for o in(-3.4,-6.4,-9.4,-12.):p=FN.p(u,o,0)[:2];FN.box('tube',u-.85,u+.85,o-.07,o+.07,ZHC-.05,ZHC,'fklrb');LAMPS.append((*p,ZHC-.08,3))
HS=Face(FN.p(5,-DH,0)[:2],FN.p(26,-DH,0)[:2]);us=float((P(q['se'],2.2,0)[:2]-HS.a)@HS.d);HS.pan('stairs',us,2.3,.6,ZH+2.55,o=.06,lit=True);[HS.pan(k,u,w,w/r,ZH+.85,lit=True) for k,u,w,r in(('map',10.4,1.9,1.32),('a1',12.8,1.1,.714),('a2',14.6,1.1,.714),('a0',16.4,1.1,.714),('a3',18.2,1.1,.714))]
HL=Face(FN.p(26,-DH,0)[:2],FN.p(26,-DO,0)[:2]);HL=HL if HL.n@FN.d<0 else Face(HL.b,HL.a);HR_=Face(FN.p(5,-DO,0)[:2],FN.p(5,-DH,0)[:2]);HR_=HR_ if HR_.n@FN.d>0 else Face(HR_.b,HR_.a)
for F,k0 in((HL,1),(HR_,4)):
    for i in range(2):u=2.9+i*5.6;F.box('zg_shut',u-2.2,u+2.2,0,.05,ZH,ZH+2.45,'flrt',.15,1.9);F.box('zg_white',u-2.2,u+2.2,0,.12,ZH+2.45,ZH+3.05,'flrtb');F.pan('s%d'%(k0+i),u,3.6,.51,ZH+2.5,o=.13,lit=True,frame=None)
for u,o in((15.5,-5.2),(20.5,-5.2),(15.5,-9.8),(20.5,-9.8)):
    c=FN.poly(u-.42,u+.42,o-.42,o+.42);prism('zg_white',c,ZH,ZHC,None,.12,1.8);prism('zg_granite',c.buffer(.012,join_style=2),ZH,ZH+.16);obs(c);r=np.array(orient(c).exterior.coords);[Face(r[i],r[i+1]).pan('a%d'%((i+int(u))%4),.42,.62,.87,ZH+.95,lit=True) for i in(0,2)]
for o,s in((-4.2,1),(-4.2,-1)):F=Face(FN.p(18-s*2.4,o+s*.05,0)[:2],FN.p(18+s*2.4,o+s*.05,0)[:2]);F.box('zg_dark',0,4.8,-.05,0,ZHC-.62,ZHC-.12,'flrtb');F.pan('gate' if s>0 else 'east',2.4,4.6,.46,ZHC-.6,o=.005,lit=True,frame=None)
# ---------- 둘레 건물
BG=json.load(open(ZDIR+'/bldg.json'));TX={'813':(30.,43.),'3135':(27.,37.),'751':(24.,36.),'1228':(28.,32.),'2450':(12.,34.),'1292':(22.,39.),'1587':(24.,33.),'944':(20.,52.),'1863':(16.,33.),'1550':(21.,54.),'455':(20.,53.),'379':(20.,57.)}
sys.path.insert(0,ZDIR+'/..');import inside as INS                               # 역 안으로 들어오는 배경 벽을 자름
def wallpoly(mat,R,zmin,um,vm,z00,flat_=.35):
    """세로 다각형(고리들)을 zmin 위만 남겨 놓음"""
    r=np.array(R[0]);n=np.zeros(3)
    for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
    l=np.linalg.norm(n)
    if l<.4:return
    n/=l
    if abs(n[2])>flat_:return roofpoly('zg_roofd',R,zmin)
    d=np.array([-n[1],n[0]])/np.hypot(n[0],n[1]);o=r[0,:2];K=[np.c_[(np.array(q)[:,:2]-o)@d,np.array(q)[:,2]] for q in R]
    for p in polys(INS.cutwall(Polygon(K[0],K[1:]).buffer(0).intersection(box(-999,zmin,999,999)),o,d,n)):
        v,f=tri(orient(p));V=np.c_[o+v[:,:1]*d,v[:,1]];nn=np.r_[n[:2]/np.hypot(*n[:2]),0]
        if abs(n[2])>.02:nn=n;V[:,:2]=o+v[:,:1]*d-(v[:,1:2]-r[0,2])*n[2]/np.hypot(*n[:2])*n[:2]/np.hypot(*n[:2])
        B.addfix(mat,V,np.tile(nn,(len(V),1)),np.c_[v[:,0]/um,-(v[:,1]-z00)/vm],f)
def roofpoly(mat,R,zmin=-99):
    r=np.array(R[0])
    if r[:,2].max()<zmin:return
    for p in polys(INS.cutroof(Polygon(r[:,:2],[np.array(q)[:,:2] for q in R[1:]]).buffer(0),r[:,2].max())):
        A_=np.c_[r[:,:2]-r[0,:2],np.ones(len(r))];k=np.linalg.lstsq(A_,r[:,2],rcond=None)[0];v,f=tri(orient(p));B.addfix(mat,np.c_[v,(v-r[0,:2])@k[:2]+k[2]],np.tile([0,0,1.],(len(v),1)),v/8.,f)
VIEW=box(50,95,131,326);FACES={}
for b in BG:
    k=b['id'];i=int(k) if k.isdigit() else 0
    if k=='260':continue                                                     # 광장의 흰 건물은 위에서 자세히 만듦
    A_=np.concatenate([np.array(R[0]) for t,R in b['P']]);foot=unary_union([Polygon(np.array(R[0])[:,:2]).buffer(.01) for t,R in b['P'] if t=='R']).buffer(.05).buffer(-.05);g0=A_[:,2].min();near=foot.intersects(VIEW) and A_[:,2].max()>14
    m,um,vm=f'zg_b{i%5}',(24.,22.,28.,18.,24.)[i%5],(22.,21.,24.,22.,22.)[i%5];zmin=z00=g0-.5
    if near:zmin=g0+4.6;obs(foot.buffer(.18,join_style=2))
    if k in TX:m='zeg_f'+('751' if k=='1228' else k);um,vm=TX[k];z00=g0+4.6 if near else g0
    for t,R in b['P']:
        if t=='W':
            wallpoly(m,R,zmin,um,vm,z00);r=np.array(R[0]);n=np.zeros(3)
            for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
            if near and np.linalg.norm(n)>2 and abs(n[2])<.2*np.linalg.norm(n) and r[:,2].min()<g0+3.:
                n/=np.linalg.norm(n);d=np.array([-n[1],n[0]]);s=r[:,:2]@d;p,q=r[s.argmin(),:2],r[s.argmax(),:2]
                if VIEW.contains(Point((p+q)/2)):FACES.setdefault(k,[]).append((p,q,zmin))
        else:roofpoly('zg_roofd' if i%3 else 'zg_conc',R,zmin)
STREETS=allp.buffer(3.).union(road);cnt=0
for k,L in FACES.items():
    for j,(a,b,zt) in enumerate(L):
        F=Face(a,b);c=F.p(F.L/2,1.,0)[:2];g=float(Fz(*c)) if GB[0]<c[0]<GB[2] and GB[1]<c[1]<GB[3] else zt-4.6;see=STREETS.contains(Point(c)) and np.hypot(c[0]-90,c[1]-205)<115
        if F.L<2.6 or not see:F.q('zg_tilef' if see else 'zg_roofd',0,F.L,g-.6,zt+.02,0.,res=.3 if see else None,uvm=1.2);continue
        n=max(1,int(round(F.L/5.4)));w=F.L/n
        for i in range(n):
            u0,u1=i*w,(i+1)*w;gi=float(Fz(*F.p((u0+u1)/2,.6,0)[:2]));F.box('zg_tilef',u0,u0+.22,-.05,.10,gi-.4,zt,'flr',.25,1.2);F.box('zg_tilef',u1-.22,u1,-.05,.10,gi-.4,zt,'flr',.25,1.2);bay(F,u0+.22,u1-.22,.0,gi,zt+.02,'swsesdsp'[(cnt*5+cnt//3)%8],cnt);cnt+=1
FA=lambda k,p:min((Face(a,b) for a,b,_ in FACES[k]),key=lambda F:np.hypot(*(F.p(F.L/2,0,0)[:2]-np.array(p)))-F.L*.3)
def big(k,p,u,key,w,z,o=.3,lit=False,h=None):F=FA(k,p);r=(AO[key][2]-AO[key][0])/(AO[key][3]-AO[key][1]);w=min(w,F.L-.2);F.pan(key,F.L*u,w,h or w/r,z,o=o,lit=lit)
big('1228',(105,260),.36,'den',15.,10.5,lit=True);big('1228',(105,260),.08,'v2',2.4,16.)
F=FA('1228',(105,260));F.box('zg_red',F.L*.67,F.L+.02,0,.14,8.7,34.,'flrt');F.pan('v0',F.L*.73,2.9,13.5,12.,o=.3,lit=True);G=Face((99.6,246.1),(104.6,243.9));G.box('zg_red',-.02,G.L,0,.14,8.7,34.,'flrt');G2_=Face((99.3,248.1),(99.6,246.1));G2_.box('zg_red',0,G2_.L,0,.14,8.7,34.,'ft')      # 남서쪽 모서리: 층마다 띠 간판이 돌아가는 부분
for j in range(9):
    z=9.4+j*2.35
    for H,a,b,q in((F,F.L*.80,F.L-.1,0),(G,.15,G.L-.15,4)):k=('s3','s4','s1','cam','s2','s6','s5','s7','s0','meg','cam2')[(j*3+q)%11];rr=(AO[k][2]-AO[k][0])/(AO[k][3]-AO[k][1]);H.pan(k,(a+b)/2,b-a,min(1.5,(b-a)/rr*1.6),z,o=.22,lit=True)
big('3135',(114,222),.42,'cam',18.,9.9,lit=True);big('3135',(104,232),.5,'cam',11.,9.9,lit=True);big('3135',(114,222),.10,'ten',3.6,14.,lit=True);big('3135',(104,232),.78,'v0',2.8,14.);big('3135',(114,222),.62,'cam2',12.,14.2);big('3135',(114,222),.8,'v1',2.6,18.)
for k,p,u0,u1,nc in(('3135',(114,222),.17,.50,4),('3135',(104,232),.06,.66,3),('751',(118,240),.60,.96,3)):          # 층마다 걸린 작은 간판(모두 지어낸 이름)
    F=FA(k,p);cw_=F.L*(u1-u0)/nc
    for i in range(nc):
        for j in range(7):
            key=('s0','s1','s2','s3','s4','s5','s6','s7','cam2','meg','soap')[(i*4+j*3+nc)%11];w=cw_-.35;r=(AO[key][2]-AO[key][0])/(AO[key][3]-AO[key][1]);F.pan(key,F.L*u0+cw_*(i+.5),w,min(w/r,1.5),(17.2 if k=='3135' else 13.)+j*2.5,o=.18,lit=True)
big('813',(101.5,211),.5,'soap',14.,10.2,lit=True);big('813',(101.5,211),.5,'noir',7.,19.);big('2450',(104,176),.5,'meg',9.,10.5,lit=True);big('2450',(109,187.6),.5,'s3',10.,10.7,lit=True);big('2450',(103.8,185),.5,'bb3',7.,13.)
big('1292',(114,176),.5,'noir',9.,15.,lit=True);big('1587',(107.6,150),.5,'nova',7.,24.);big('1587',(107.6,150),.5,'a0',4.4,11.4,lit=True);big('944',(107,122),.35,'s5',9.,11.,lit=True);big('1863',(71,118),.5,'s1',4.4,11.,lit=True);big('751',(118,240),.5,'v3',2.4,12.);big('751',(113,259),.5,'v1',2.4,14.)
for k,F,u,key,w,z in(('1550',Face((41.,327.3),(61.4,322.)),.5,'bb1',11.,17.),('1550',Face((41.,327.3),(61.4,322.)),.5,'nova',15.,46.),('1550',Face((61.4,322.),(73.3,347.3)),.2,'nova',10.,47.),('455',Face((75.3,318.5),(95.4,313.8)),.5,'bb2',10.,9.),('379',Face((101.7,311.2),(120.1,302.4)),.4,'v4',2.6,12.),('379',Face((101.7,311.2),(120.1,302.4)),.7,'s4',9.,9.)):r=(AO[key][2]-AO[key][0])/(AO[key][3]-AO[key][1]);F.pan(key,F.L*u,w,w/r,z,o=.35,lit=key in('bb1','s4','nova'))
# ---------- 하늘: 서쪽 광장 구역과 같은 돔(최종판에서는 뺌)
nu,nv=64,16;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-.10,np.pi/2,nv+1);T_h,P_h=np.meshgrid(th,ph);D_=np.stack([cos(P_h)*cos(T_h),cos(P_h)*sin(T_h),sin(P_h)],-1).reshape(-1,3)
B.addfix('zg_sky',np.array([-150.,200.,0.])+D_*500,-D_,np.c_[T_h.ravel()/(2*np.pi)*2,np.clip(1-P_h.ravel()/(np.pi/2),.002,.998)],[f for j in range(nv) for i in range(nu) for q in[j*(nu+1)+i] for f in([q,q+1,q+nu+2],[q,q+nu+2,q+nu+1])])
# ---------- 걷는 구역
REG=Polygon([(26.4,306.4),(36,303.6),(47,300.4),(60,297.1),(72,294.6),(84,292.9),(92.6,291.2),(98,288),(104.4,283.9),(107.5,285.),(110.5,284.6),(110.5,121.),(72,121.4),(57.,122.),(57.,126.),(60,140),(40,240),(20,240)])
AREA=REG.intersection(unary_union([base,HOLE])).difference(HOLE);AREA=unary_union([AREA,RECESS.buffer(.05),HALL.buffer(.02),*[s.buffer(.02) for s in SO],pl(M_,0,4.5,.03,5.97),pl(E_,E_['se']-.1,E_['se']+.1,.03,4.33)])
for P in([(72.,121.5),(110.4,121.1)],[(110.4,121.1),(110.4,133.)],[(110.4,182.),(110.4,195.)],[(110.4,232.),(110.4,243.)]):
    P=[np.array(p) for p in P];ok=path(P,.1).intersection(REG.buffer(.3)).difference(unary_union(OBS));railing(P,1.05,2.4,3,'zg_metal')
    for a,b in seg(P[0],P[1],2.4)[::3]:g=float(Fz(*(a+b)/2));[H_.box('zg_orgp',.3,2.0,.03,.06,g+.52,g+.86,'flrtb') for H_ in(Face(a,b),Face(b,a))]
OBX=unary_union([o.buffer(.02,join_style=2) for o in OBS]);AREA=AREA.difference(OBX).difference(path([(101.6,226.6),(112,222.)],2.2)).buffer(-.40,join_style=2).buffer(.40,join_style=2)
gs_=sorted(polys(AREA),key=lambda p:-p.area);print('나뉜 구역',[(round(p.area),[round(v) for v in p.representative_point().coords[0]]) for p in gs_[:8]]);AREA=gs_[0]
OUTZ=Polygon(AREA.exterior,[r for r in AREA.interiors if Polygon(r).area>.03]).simplify(.02)
def soft(r):
    """계단이 땅 밑으로 들어가는 끝의 가로 변은 잘게 나눔: 그 아래로 걸어 내려갈 수 있어 밀기 검사 대상이 아님"""
    c=np.array(r.coords);o=[c[0]];q=M_
    for a,b in zip(c,c[1:]):
        k=int(np.hypot(*(b-a))/.4)+1 if abs((b-a)@q['d'])<.1*np.hypot(*(b-a)) and pl(q,3.9,4.8,-.4,6.4).union(pl(CSH,8.2,8.8,-.4,3.6)).contains(Point((a+b)/2)) else 1;o+=[a+(b-a)*i/k for i in range(1,k+1)]
    return o
OUTZ=Polygon(soft(OUTZ.exterior),[soft(r) for r in OUTZ.interiors]);print('걷는 구역',round(OUTZ.area),'m2, 구멍',len(OUTZ.interiors),'덩어리',cnt)
UND=unary_union([pl(E_,-.3,E_['se']-.02,-.4,4.8),pl(M_,-.3,M_['se'],-.02,6.02),pl(CSH,8.2,CSH['se'],-.1,3.3)]);EH=HALL.buffer(.1)
for k,r in enumerate([OUTZ.exterior,*OUTZ.interiors]):
    c=np.array(r.coords)
    for a,b in zip(c,c[1:]):
        for p,q in seg(a,b,4.):
            m=(p+q)/2
            if UND.contains(Point(m)):continue
            z,z1=(ZH-.3,ZH+2.4) if EH.contains(Point(m)) else (float(Fz(*m))-.5,8.6);A,C=(*p,z),(*q,z);D,E__=(*q,z1),(*p,z1);B.col.append(np.array([[A,C,D],[A,D,E__],[D,C,A],[E__,D,A]]))
RAISEDZ=[(6.7,True,OUTZ)]
if os.environ.get('WG_OUT'):json.dump([np.array(OUTZ.exterior.coords).tolist(),[np.array(r.coords).tolist() for r in OUTZ.interiors]],open(os.environ['WG_OUT'],'w'))    # mkjson.py가 걷기 경로를 찾을 때 씀
# ---------- 빛 계산용: 계단 셋의 발치에 이어지는 지하 통로 대신 놓는 상자(strip.py가 저장 전에 뺌)와 그쪽에서 넘어오는 빛(추정)
for q,s1,h in((E_,-.02,2.5),(M_,-.02,2.5),(CSH,8.5,2.55)):
    P,z,s0,wa,wb=q['P'],q['z0'],s1-5.,q['w0'],q['w1'];c=[P(s0,wa,z),P(s0,wb,z),P(s1,wb,z),P(s1,wa,z)];u=np.array([0,0,h])
    for f in(c,[p+u for p in c],[c[0],c[1],c[1]+u,c[0]+u],[c[0],c[3],c[3]+u,c[0]+u],[c[1],c[2],c[2]+u,c[1]+u]):f=f if np.cross(f[1]-f[0],f[2]-f[0])@(P(s0+2.5,(wa+wb)/2,z+h/2)-sum(f)/4)>0 else f[::-1];P4('zeg_pv',f,.3)          # 안쪽만 보이는 면(뒷면이 보이면 벽 속으로 여겨 검게 됨)
    for s in(s1-.9,s1-3.):
        for w in((wa*.7+wb*.3),(wa*.3+wb*.7)):LAMPS.append((*P(s,w,0)[:2],z+h-.15,3))
