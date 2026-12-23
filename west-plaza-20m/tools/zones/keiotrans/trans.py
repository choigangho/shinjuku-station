"""게이오 3번선 승강장 남쪽 끝 ~ 게이오신선 지하 1층 개찰층의 환승 통로. 근거와 확인·계산·추정 구분은 NOTES.md. 좌표는 지도 좌표(동, 북, 높이)"""
import pickle,json,os,sys
from lib import *
LL,ML,HL=-3.88,-2.274,-1.15                                                               # 승강장(확인: 이웃 구역), 중간 층(추정: 계단 10단과 7단으로 나눔), 개찰층(확인: 이웃 구역)
CN,CL,CM,CH=LL+2.87,LL+2.45,ML+2.25,HL+2.62                                               # 천장: 승강장과 같음, 통로(추정), 중간(추정), 개찰층과 같음
A_=np.array;V=lambda h:A_([np.sin(np.radians(h)),np.cos(np.radians(h))]);N=lambda *k:[tuple(map(float,p)) for p in k]
SOL=[];CYL=[];RSD=[];OUT=[]
def out(g):OUT.append(g.buffer(.003,join_style=2))
def rsd(z,sl,g):RSD.append((z,sl,A_(orient(g).exterior.coords)))
# ---------- 평면
PW,PE=A_((-121.70,-51.02)),A_((-116.83,-50.54))                                           # 이어지는 선(18차 모형의 승강장 끝 벽)
W1,W2,W2b=A_((-118.51,-66.9)),A_((-117.75,-71.0)),A_((-118.10,-71.08))                    # 서쪽 벽(계산: 사진)
C26=(-116.96,-115.93,-64.15,-62.95);C25=(-118.2,-117.2,-55.6,-54.4);RX=-116.30            # 번호 기둥 둘과 난간 줄(계산: 사진)
F0,F1=A_((-117.075,-50.98)),A_((-115.67,-60.07))                                          # 승강장 끝선 안쪽의 난간 줄(이웃 구역의 충돌면과 같은 줄)
PS,E1=A_((-116.53,-68.70)),A_((-116.55,-69.75))                                           # 안내판 기둥
D1,R1=V(188.),V(278.);H1=2.0;S1E=A_((-117.57,-82.70));S1W=S1E+R1*H1;T1=2.7;T1E,T1W=S1E+D1*T1,S1W+D1*T1      # 첫 계단: 시작 줄은 계산(사진), 폭과 방향은 추정
an=np.radians(16.35);HC=lambda s,n:A_((-85.1,-96.15))+s*A_((-np.cos(an),-np.sin(an)))+n*A_((-np.sin(an),np.cos(an)))      # 게이오신선 개찰층의 축(shinsen/lib.py, 곧은 부분)
D2,R2=V(202.),V(292.);H2=2.4;J1,J2,J3=HC(40.,6.45),HC(40.,2.6),HC(40.,7.5);T2W=J1-D2*.25;T2E=T2W-R2*H2;S2W,S2E=T2W-D2*1.8,T2E-D2*1.8      # 둘째 계단: 입구 폭은 계산(사진), 방향은 추정
def meet(p,d,q,e):t=np.linalg.solve(np.stack([d,-e],1),q-p);return p+d*t[0]
BW,BE=meet(T1W,D1,S2W,D2),meet(T1E,D1,S2E,D2);hs=(J2-HC(0.,2.6))/40.;XE=meet(T2E,D2,J2,hs);print('꺾이는 곳',BW,BE,'입구',J1,J2,XE)
E15=A_((-116.72,-72.4));bd=(S1E-E1)/np.hypot(*(S1E-E1));e_=lambda t:E1+bd*t;nk=A_((-bd[1],bd[0]));nk=nk if nk[0]>0 else -nk                  # 벽돌 벽의 움푹한 자리(계산: 사진)
NI=[e_(2.35),e_(2.35)+nk*.35,e_(3.2)+nk*.35,e_(3.2)]
LOWP=Polygon(N(PW,W1,W2,W2b,S1W,S1E,*NI[::-1],E1,PS,(RX,-68.7),(RX,C26[2]),(C26[1],C26[2]),(C26[1],C26[3]),F1,F0,PE));MIDP=Polygon(N(T1E,BE,S2E,S2W,BW,T1W));TOPP=Polygon(N(T2W,J1,J2,XE,T2E));assert LOWP.is_valid and MIDP.is_valid and TOPP.is_valid
YC=-67.2;NTH=LOWP.intersection(box(-130,YC,-110,-40));STH=LOWP.intersection(box(-130,-90,-110,YC))      # YC: 승강장 천장과 낮은 천장의 경계(계산: 사진)
YT=-67.12                                                                                 # 회색 승강장 바닥과 흰 타일의 경계(계산: 사진)
SLAB=unary_union([LOWP,Polygon(N(PE,(-116.74,-51.07),(-115.37,-60.),(-115.62,C26[3]),(-116.05,C26[2]),(-116.05,-68.7),(RX-.1,-68.7),(RX-.1,-62.9),F1,F0))]).buffer(.004,join_style=2)
flat('zx_plat',SLAB.intersection(box(-130,YT,-110,-40)),LL-.003,True,.10,3.6);flat('zx_tl',LOWP.intersection(box(-130,-90,-110,YT)),LL,True,.08,4.8)
flat('zx_tm',MIDP,ML,True,.08,4.8);flat('zx_th',TOPP,HL,True,.08,4.8)
for g,z in((LOWP,LL),(MIDP,ML),(TOPP,HL)):
    for p in polys(g.buffer(.02,join_style=2)):v,f=tri(p);B.col.append(np.c_[v,np.full(len(v),z)][f])
for x0,x1,y in((-118.75,-116.2,YT),):q4('zx_brown',[(-118.52,y-.03,LL+.004),(RX,y-.03,LL+.004),(RX,y+.03,LL+.004),(-118.52,y+.03,LL+.004)],(0,0,1),sub=(3,1))
# ---------- 천장
flat('zx_ceilp',unary_union([NTH,SLAB.intersection(box(-130,YC,-110,-40))]),CN,False,.12,2.4);flat('zx_cream',STH.union(SLAB.intersection(box(-130,-68.7,-110,YC))),CL,False,.12,1.2);flat('zx_cream',MIDP,CM,False,.12,1.2);flat('zx_ceils',unary_union([TOPP,Polygon(N(T2W,T2E,S2E,S2W))]).buffer(.004,join_style=2),CH,False,.12,1.2)
wall('zx_cream',(-118.7,YC),(-116.05,YC),CL,CN,(0,1),.12,1.2,False)
# ---------- 벽
on=lambda a,b,p,q,t=.03:max(abs(LineString(N(p,q)).distance(Point(a))),abs(LineString(N(p,q)).distance(Point(b))))<t
def wl(m0,m1,a,b):
    if on(a,b,PW,PE) or on(a,b,S1W,S1E) or on(a,b,F0,PE) or on(a,b,F0,F1) or on(a,b,F1,(C26[1],C26[3])) or on(a,b,(RX,C26[2]),(RX,-68.7)) or C26[0]-.01<=m0<=C26[1]+.01 and C26[2]-.01<=m1<=C26[3]+.01:return None
    if on(a,b,PW,W1):return None
    if on(a,b,W1,W2):return('zx_panel',2.,(LL,LL+1.72))
    if on(a,b,PS,E1) or on(a,b,(RX,-68.7),PS):return('zx_panel',2.,(LL,CL))
    return('zx_brick',(1.26,1.2),(LL,CL))
ringwalls(LOWP,LL,CL,wl,.10,3.)
wall('zx_panel',PW,W1,LL,CN,(1,0),.12,2.,True,None,3.);WC=W1+(W2-W1)*((W1[1]-YC)/(W1[1]-W2[1]));wall('zx_panel',W1,WC,LL+1.72,CN,(1,0),.12,2.,False);o=A_((.36,0.));P3=lambda p,z:(p[0],p[1],z)
q4('zx_panel',[P3(WC,LL+1.72),P3(W2,LL+1.72),P3(W2+o*.6,CL),P3(WC+o,CL)],(1,0,-.5),.12,None,2.);q4('zx_panel',[P3(WC,LL+1.72),P3(WC+o,CL),P3(WC+o,CL+.01),P3(WC,CL+.01)],(0,1,0),.12)
q4('zx_panel',[P3(W2,LL+1.72),P3(W2,CL),P3(W2+o*.6,CL),P3(W2+o*.6,CL-.01)],(0,-1,0),.12)
def seams(a,b,z0,z1,h,step=1.0,mid=None):
    a,b=A_(a),A_(b);L=np.hypot(*(b-a));e=(b-a)/L;n=A_((-e[1],e[0]));n=n if n@A_(h,float)>0 else -n;f=lambda x0,x1,y0,y1,m='mbase',d=.004:q4(m,[(*(a+n*d+e*x0),y0),(*(a+n*d+e*x1),y0),(*(a+n*d+e*x1),y1),(*(a+n*d+e*x0),y1)],(*n,0),sub=(max(1,int((x1-x0)/1.)),1) if x1-x0>y1-y0 else (1,3))
    for i in range(1,int(round(L/step))):f(L*i/round(L/step)-.003,L*i/round(L/step)+.003,z0+.10,z1)
    f(0,L,z0,z0+.10,d=.007);f(0,L,z0+.10,z0+.108,'steel',.007)
    if mid:f(0,L,z0+mid-.004,z0+mid+.004)
seams(PW,W1,LL,CN,(1,0));seams(W1,W2,LL,LL+1.72,(1,0),1.1,.62);seams(PS,E1,LL,CL,(-1,0),.7)
for a,b,h in((W2b,S1W,(1,0)),(E1,NI[0],(-1,0)),(NI[3],S1E,(-1,0))):
    e=(b-a)/np.hypot(*(b-a));n=A_((-e[1],e[0]));n=n if n@A_(h,float)>0 else -n;q4('mbase',[P3(a+n*.008,LL),P3(b+n*.008,LL),P3(b+n*.008,LL+.12),P3(a+n*.008,LL+.12)],(*n,0),sub=(6,1))
ringwalls(MIDP,ML,CM,lambda m0,m1,a,b:None if on(a,b,T1E,T1W) or on(a,b,S2E,S2W) else('zx_brick',(1.26,1.2)),.10,3.)
ringwalls(TOPP,HL,CH,lambda m0,m1,a,b:None if on(a,b,T2E,T2W) or on(a,b,J1,J2) else('zx_brick',(1.26,1.2)),.10,3.)
for a,b,h in((T1W,BW,(1,0)),(BW,S2W,(1,-1)),(T1E,BE,(-1,0)),(BE,S2E,(-1,1))):e=(b-a)/np.hypot(*(b-a));n=A_((-e[1],e[0]));n=n if n@A_(h,float)>0 else -n;q4('mbase',[P3(a+n*.008,ML),P3(b+n*.008,ML),P3(b+n*.008,ML+.12),P3(a+n*.008,ML+.12)],(*n,0),sub=(6,1))
# 개찰층 쪽: 입구 옆에 남는 흰 벽과 문틀, 안내
wh=HC(1.,0.)-HC(0.,0.);wall('zx_white',J1,J3,HL,CH,wh,.11,1.);seams(J1,J3,HL,CH,wh,1.05)
F=PR.Fr(B,J1,wh,HL);F.box('zx_brown',-.06,.06,-.05,.10,0,CH-HL,'xXyY',res=.12) if 0 else None
c=(J1+J3)/2;F=PR.Fr(B,c,wh,HL);F.box('steel',-.36,.36,-.02,0,.70,1.70,'xXyzZ');sign(F,'nt',0,.72,.68,.96,-.024)
# ---------- 계단 둘
ang=lambda d:float(np.degrees(np.arctan2(d[1],d[0])))
with frame(S1E,ang(D1)):
    stairs(0,1,-H1,0.,LL,ML,.30);nr=10;fl=lambda s:LL+(ML-LL)*np.clip((s+.30)/3.,0,1);so=lambda s:float(np.interp(s,(.2,2.83),(CL,CM)))
    for n,h in((0.,-1),(-H1,1)):
        for a,b in((0.,.2),(.2,1.4),(1.4,2.7)):slope_wall('zx_brick',a,b,n,h,lambda s:float(fl(s))-.32,so,.10,(1.26,1.2),LL,3.,True)
        rail([(-.35,LL),(-.2,LL),(2.6,ML),(2.95,ML)],n,h)
    q4('zx_cream',[(-.02,0,CL),(.2,0,CL),(.2,-H1,CL),(-.02,-H1,CL)],(0,0,-1),.12);q4('zx_cream',[(.2,0,CL),(2.7,0,so(2.7)),(2.7,-H1,so(2.7)),(.2,-H1,CL)],(.5,0,-1),.12,None,1.2);q4('zx_cream',[(2.7,0,so(2.7)),(2.72,0,so(2.7)),(2.72,-H1,CM),(2.7,-H1,CM)],(-1,0,0))
    ST1=swz(box(0.,-H1,2.7,0.));RP1=swz(box(-.30,-H1,2.72,0.));q4('zx_tac',[(-.62,-H1+.1,LL+.005),(-.32,-H1+.1,LL+.005),(-.32,-.1,LL+.005),(-.62,-.1,LL+.005)],(0,0,1),um=.3,sub=(1,3)) if 0 else None
    dot=lambda s0,s1,n0,n1,z:q4('bdots',[(s0,n0,z+.006),(s1,n0,z+.006),(s1,n1,z+.006),(s0,n1,z+.006)],(0,0,1),um=.3,sub=(1,4))
    dot(-.62,-.32,-H1+.1,-.1,LL);dot(2.98,3.28,-H1+.1,-.1,ML)
with frame(S2E,ang(D2)):
    stairs(0,1,-H2,0.,ML,HL,.30);f2=lambda s:ML+(HL-ML)*np.clip((s+.30)/2.1,0,1)
    for n,h in((0.,-1),(-H2,1)):slope_wall('zx_brick',0.,1.8,n,h,lambda s:float(f2(s))-.32,lambda s:CH,.10,(1.26,1.2),HL,3.,True);rail([(-.35,ML),(-.2,ML),(1.7,HL),(2.05,HL)],n,h)
    q4('zx_brick',[(-.001,-H2,CM),(-.001,0,CM),(-.001,0,CH),(-.001,-H2,CH)],(1,0,0),.10,None,(1.26,1.2));bx('zx_brown',-.04,.012,-H2,0,CM-.03,CM+.05,'ED',.12)
    ST2=swz(box(0.,-H2,1.8,0.));RP2=swz(box(-.30,-H2,1.82,0.));dot(-.62,-.32,-H2+.1,-.1,ML);dot(2.1,2.4,-H2+.1,-.1,HL)
# ---------- 기둥 둘
def col(b,z1,k,f):
    x0,x1,y0,y1=b;bx('zx_panel',x0,x1,y0,y1,LL+.10,z1,'WENS',.09,2.,True);bx('blackm',x0+.01,x1-.01,y0+.01,y1-.01,LL,LL+.10,'WENS')
    for x in(x0,x1):
        for y in(y0,y1):bx('steel',x-.02,x+.02,y-.02,y+.02,LL+.10,z1,'WENS')
    for d in f:F=FR((x0+x1)/2,y0 if d=='S' else y1,d,LL);sign(F,k,0,1.98,.22,.11,-.006);F.box('mbase',-.0025,.0025,-.003,0,.1,1.9,'y');F.box('mbase',-.5,.5,-.003,0,1.88,1.885,'y')
    SOL.append(A_(orient(box(x0,y0,x1,y1)).exterior.coords))
col(C26,CN,'n26','S');col(C25,CN,'n25','SN')
F=FR(-117.7,C25[2],'S',LL);F.box('yellowm',-.49,.49,-.02,0,1.32,1.62,'xXyzZ');sign(F,'st',0,1.36,.94,.12,-.024)
# ---------- 흰 난간: 두 줄 손잡이와 세로 살(확인: 사진. 치수는 추정)
def fence(a,b,col=True):
    a,b=A_(a,float),A_(b,float);L=np.hypot(*(b-a))
    with frame(a,ang(b-a)):
        for z0,z1,w in((.98,1.05,.05),(.84,.89,.03),(.10,.14,.025)):bx('zx_white',0,L,-w,w,LL+z0,LL+z1,'WENSTD',None if w<.05 else .14)
        n=max(1,int(round(L/1.15)))
        for i in range(n+1):x=min(max(L*i/n,.035),L-.035);bx('zx_white',x-.035,x+.035,-.035,.035,LL,LL+1.,'WENS')
        for x in np.arange(.115,L,.115):bx('zx_white',x-.011,x+.011,-.011,.011,LL+.142,LL+.838,'WENS')
        if col:solid((0,0),(L,0),LL,LL+2.2)
fence(F0,F1,False);fence(F0,F1,True) if 0 else None;solid(F0,F1,LL,LL+2.2);fence(F1,(C26[1]-.05,C26[3]));fence((RX,C26[2]),(RX,-68.7))
bx('zx_curb',RX-.24,RX-.02,-68.7,YT-.05,LL,LL+.13,'WNT',.10)                              # 흰 타일이 시작되는 곳부터 난간 아래의 낮은 턱(확인: 사진)
# ---------- 안내판 기둥과 선로 쪽 바깥벽
wall('zx_panel',(PS[0],-68.7),(-115.35,-68.7),LL-.3,CL,(0,1),.10,2.);wall('zx_conc',(-116.05,-68.69),(-115.35,-68.69),-5.03,LL-.3,(0,1),.16,3.,False)
for a,b in(((-115.35,-68.7),(-116.06,-76.95)),):wall('zx_conc',a,b,-5.03,.05,(1,0),.18,3.,False)
wall('zx_conc',(-115.99,-60.),(-116.05,C26[3]),-5.03,-4.12,(1,0),.18,3.,False);wall('zx_conc',(-116.05,C26[3]),(-116.05,-68.7),-5.03,LL,(1,0),.18,3.,False);wall('zx_conc',(-115.37,-60.0),(-115.62,C26[3]),-4.12,LL,(1,0),.18,3.,False);wall('zx_conc',(-115.62,C26[3]),(-116.05,C26[2]),-4.12,LL,(1,0),.18,3.,False)
q4('zx_conc',[(-115.37,-60.,-4.12),(-115.62,C26[3],-4.12),(-116.05,C26[3],-4.12),(-115.99,-60.,-4.12)],(0,0,-1),sub=(1,3))
for a,b,z in(((-115.37,-60.),(-115.62,C26[3]),CN),((-115.62,C26[3]),(-116.05,C26[2]),CN),((-116.05,C26[2]),(-116.05,YC),CN),((-116.05,YC),(-116.05,-68.7),CL)):wall('zx_panel',a,b,z,.05,(1,0),.16,2.,False)
wall('zx_panel',(-116.05,-68.69),(-115.35,-68.69),CL,.05,(0,1),.16,2.,False)
F=FR(-116.06,-68.7,'N',LL);F.box('steel',-.41,.41,-.02,0,.72,1.98,'xXyzZ');sign(F,'sl',0,.74,.78,1.22,-.024)
F=FR(-115.48,-68.7,'N',LL);F.tube('steel',[(0,-.05,-.6),(0,-.05,2.4)],.035,8)
q4('zx_panel',[(-115.62,-59.97,CN),(-115.37,-59.97,CN),(-114.94,-59.97,-.17),(-115.62,-59.97,-.17)],(0,-1,0),.12);q4('zx_panel',[(-115.62,-59.97,-.17),(-114.94,-59.97,-.17),(-114.94,-59.97,.05),(-115.62,-59.97,.05)],(0,-1,0),.12)
# ---------- 벽에 붙은 것
def on_(a,b,t,k,z,w,h,z0,hint,lit=False,fr='steel',th=.02):
    a,b=A_(a),A_(b);p=a+(b-a)*t;e=(b-a)/np.hypot(*(b-a));n=A_((-e[1],e[0]));n=n if n@A_(hint,float)>0 else -n;F=PR.Fr(B,p,n,z0)
    if fr:F.box(fr,-w/2-.025,w/2+.025,-th,0,z-.025,z+h+.025,'xXyzZ')
    if k:sign(F,k,0,z,w,h,-th-.004,lit)
    return F
for t,k in((.10,'w0'),(.30,'w1'),(.52,'w0')):on_(PW,W1,t,k,.72,2.9,.87,LL,(1,0),True)
for t,k in((.72,'p0'),(.79,'p1'),(.86,'p2')):on_(PW,W1,t,k,.62,.70,.99,LL,(1,0))
for t in(.41,):F=on_(PW,W1,t,'dr',.02,.9,1.80,LL,(1,0),fr='zx_grey',th=.012)
for t,k in((.30,'p1'),(.62,'nt')):on_(W2b,S1W,t,k,.72,.62 if k=='p1' else .5,.88 if k=='p1' else .70,LL,(1,0))
on_(NI[3],S1E,.42,'kn',1.62,1.75,.31,LL,(-1,0));on_(NI[3],S1E,.75,'p2',.72,.62,.88,LL,(-1,0))
F=on_(E1,NI[0],.75,None,1.75,.16,.22,LL,(-1,0),fr=None);F.box('zx_white',-.08,.08,-.09,0,1.62,1.86,'xXyzZ');F.tube('steel',[(0,-.03,1.86),(0,-.03,2.44)],.010,6)      # 벽돌 벽의 흰 상자와 전선관(확인: 사진)
F=on_(NI[1],NI[2],.5,None,0,1,1,LL,(-1,0),fr=None);F.box('zx_white',-.14,.14,-.10,0,1.05,1.45,'xXyzZ');F.tube('steel',[(.02,-.03,0),(.02,-.03,1.05)],.014,6)
for a,b,t,k,h in((T1W,BW,.5,'p0',(1,0)),(BW,S2W,.35,'kp',(1,-1)),(BW,S2W,.75,'p1',(1,-1)),(T1E,BE,.35,'p2',(-1,0)),(BE,S2E,.45,'kn',(-1,1)),(BE,S2E,.12,'nt',(-1,1))):
    if k in('kp','kn'):on_(a,b,t,k,1.5,1.9,.337,ML,h)
    elif k=='nt':on_(a,b,t,k,.8,.5,.70,ML,h)
    else:on_(a,b,t,k,.66,.66,.935,ML,h)
prop('hydrant',*(NI[3]+(S1E-NI[3])*.10),'W',LL) if 'hydrant' in PP.INFO and 0 else None
with frame(S2E,ang(D2)):F=FR(0.,-H2/2,'E',CM);sign(F,'kp',0,.36,1.75,.31,-.03,True);F.box('steel',-.90,.90,-.026,0,.34,.69,'xXyzZ')
# ---------- 등: 넓은 우윳빛 덮개등(확인: 사진 한 개. 간격은 추정)
def dif(p,deg,z,L=1.25,w=.30,kind=8):
    with frame(p,deg):
        bx('zx_white',-L/2-.03,L/2+.03,-w/2-.03,w/2+.03,z-.05,z,'WENS');bx('zx_lampbox',-L/2,L/2,-w/2,w/2,z-.052,z-.045,'D')
        for t in(-.25,.25):p_=C(L*t*1.2,0.);LAMPS.append((float(p_[0]),float(p_[1]),z-.12,kind))
u=(W1-PW)/np.hypot(*(W1-PW))
w_=A_((-u[1],u[0]));w_=w_ if w_[0]>0 else -w_                                               # 짙은 띠와 둥근 등(확인: 사진. 간격은 추정)
def strip(a,b,w=.16):
    a,b=A_(a,float),A_(b,float);g=LineString(N(a,b)).intersection(NTH.buffer(-.02))
    for l in getattr(g,'geoms',[g]):
        if l.length<.2:continue
        a,b=A_(l.coords[0]),A_(l.coords[-1]);e=(b-a)/l.length;f=A_((-e[1],e[0]))*w/2;q4('kstrip',[(*(a-f),CN-.004),(*(b-f),CN-.004),(*(b+f),CN-.004),(*(a+f),CN-.004)],(0,0,-1),sub=(6,1))
for x in(.95,2.55):strip(PW+w_*x-u*1.,PW+w_*x+u*17.,.24 if x<1 else .16)
for t in np.arange(1.6,16.,2.45):strip(PW+u*t-w_*1.,PW+u*t+w_*6.)
for t in np.arange(.8,15.6,2.45):
    p=PW+w_*.95+u*t;B.lathe('zx_white',p[0],p[1],[(.135,CN-.022),(.17,CN-.022),(.17,CN-.004)],24);B.lathe('zx_lampbox',p[0],p[1],[(.001,CN-.021),(.135,CN-.020)],24);LAMPS+=[(float(p[0]),float(p[1]),CN-.1,8)]*2
for p in((-117.2,-69.3),):dif(p,ang(V(186)),CL)
for t in(.12,.40,.68,.94):p=(W2b+(S1W-W2b)*t+E1+(S1E-E1)*t)/2;dif(p,ang(D1),CL)
for a,b,c_,d in((T1W,BW,T1E,BE),(BW,S2W,BE,S2E)):
    for t in((.35,) if a is T1W else (.05,.42,.80)):p=(a+(b-a)*t+c_+(d-c_)*t)/2;dif(p,ang(b-a),CM)
dif((T2W+T2E)/2-D2*.5,ang(R2),CH,1.8,.24);dif((J1+J2)/2-D2*.9,ang(R2),CH,1.8,.24)
for p,z in(((-118.3,-68.3),CL),((-119.0,-61.4),CN),((-118.3,-77.),CL),((-119.4,-88.),CM),((-121.4,-95.),CM)):PR.smoke(B,*p,z)
for p,z in(((-117.2,-67.4),CL),((-119.9,-91.6),CM)):PR.speaker(B,*p,z)
# 이웃 구역에서 들어오는 빛(화면에는 없음)
LAMPS+=[(-119.4+x,-50.2+y,CN-.1,8) for x in(-1.4,.2,1.7) for y in(.3,2.7)]+[(*map(float,HC(42.4,n)),CH-.1,8) for n in(3.2,5.4)]+[(-113.6-.0*i,-56.-3.*i,-.5,8) for i in range(4)]
# ---------- 점자 유도 블록
L1=[A_((-119.75,-51.1)),A_((-117.72,-66.75))];tac(N(*L1),LL)
dotpad(-118.42,-116.62,-67.52,-67.22,LL);dotpad(-118.28,-116.62,-68.42,-68.12,LL)
mb=(S1W+S1E)/2;tac(N((-117.42,-68.45),(-117.12,-70.8),mb-D1*.65),LL)
m2=(T1W+T1E)/2;bm=(BW+BE)/2;m3=(S2W+S2E)/2;tac(N(m2+D1*.6,bm),ML);tac(N(bm,m3-D2*.65),ML);tac(N((T2W+T2E)/2+D2*.62,(J1+J2)/2+D2*.2),HL)
for k,p,h,z in(('fl',(-118.35,-65.4),186,LL),('fr',(-118.0,-61.6),6,LL),('fl',(-117.9,-73.6),188,LL),('fr',(-119.5,-88.6),8,ML)):
    F=PR.Fr(B,p,V(h+180),z);F.quad('zx_at',(-.45,-.195,.004),(.9,0,0),(0,.39,0),uv=AZ[k],sub=(2,1))
# ---------- 검사용 자리
out(LOWP);out(MIDP);out(TOPP);out(ST1);out(ST2)
rsd(LL,False,LOWP.difference(RP1));rsd(ML,True,RP1);rsd(ML,False,MIDP.difference(RP2));rsd(HL,True,RP2);rsd(HL,False,TOPP)
U=unary_union(OUT).buffer(.01,join_style=2).buffer(-.01,join_style=2);print('조각',[round(p.area,2) for p in polys(U)]);o=orient(max(polys(U),key=lambda p:p.area));Oo=A_(o.exterior.coords);S=SOL+[A_(r.coords) for r in o.interiors]
ME=B.done();nt=sum(len(g['f']) for g in ME.values());print('삼각형',nt,'조명',len(LAMPS),'라이트맵',[round(k/4096,2) for k in B.sys],'넓이',round(o.area,1),'길이',round(sum(np.hypot(*(b-a)) for a,b in zip((L1[0],L1[1],mb,bm,m3),(L1[1],mb,bm,m3,(J1+J2)/2))),1))
r=lambda p,z:[float(p[0]),float(p[1]),z];g_=lambda a,b,za,zb,rr,D:[r(a-D*.6,za),r(a+D*(rr/2-.15),(za+zb)/2),r(b+D*.5,zb)]
s1=[r(mb-D1*.8,LL),r(mb-D1*.30,LL),r(mb+D1*1.2,(LL+ML)/2),r(mb+D1*2.7,ML),r(m2+D1*.6,ML)];tm=(T2W+T2E)/2;s2=[r(m3-D2*.8,ML),r(m3-D2*.30,ML),r(m3+D2*.75,(ML+HL)/2),r(m3+D2*1.8,HL),r(tm+D2*.5,HL)]
GO=[r((-119.2,-53.),LL),r((-117.6,-52.2),LL),r((-117.6,-53.4),LL),r((-119.4,-55.),LL),r((-117.2,-57.2),LL),r((-116.7,-61.6),LL),r((-118.5,-63.4),LL),r((-117.6,-66.),LL),r((-117.25,-69.),LL),r((-117.2,-71.2),LL),r((-117.75,-76.),LL)]+s1+[r(bm,ML)]+s2+[r((T2W+T2E+J1+J2)/4,HL),r(J2*.75+J1*.25-D2*.45,HL),r((T2W+T2E+J1+J2)/4,HL)]
ZJ=json.load(open(D_+'/zone.json'));ZJ['route']=GO+GO[::-1][1:];ZJ['env']=[-117.6,-72.,LL+1.6];ZJ['seeds']=[]
json.dump(dict(join=[r((-119.4,-47.),LL),r((-119.4,-50.4),LL),r((-119.3,-53.),LL),r((-117.6,-66.),LL),r((-117.2,-71.2),LL)]+s1+[r(bm,ML)]+s2+[r((J1+J2)/2,HL),r(HC(41.6,4.9),HL),r(HC(45.,1.),HL)]),open(os.environ.get('WORK','/tmp/w')+'/join.json','w'))
pickle.dump(dict(mesh=ME,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=CYL,raised=RSD,solids=S,outline=Oo,zones=[],zone=ZJ,tri=(nt,0)),open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','wb'))
