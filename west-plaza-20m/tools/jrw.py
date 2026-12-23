# JR 서쪽 통로(지하 1층): 중앙 통로에서 9~16번선 계단을 지나 중앙 서쪽 홀, 게이오 쪽 지하 통로로 내려가는 계단까지. 2016-12 모습
# 남쪽 벽, 계단 자리, 서쪽 홀의 둘레는 실내지도. 가운데 벽 덩어리와 천장 높이는 사진 세 곳(ifNEJ, VCWqO, -NzUY)의 자리와 내려본 각도로 계산(오차 약 0.7m). 계단 위, 에스컬레이터 안쪽, 북쪽 갈래의 서쪽 끝은 추정
from tex11 import A11
A9.update({'d_'+k:v for k,v in A11.items()});MATS11=('at11','at11lit')
UO10,RG10,X1S=UO,[np.array(r.coords) for r in FO.interiors],X1;X1=-999.                # X1은 서쪽 개찰구 쪽 벽을 비우는 선이라 여기서는 끈다
CW=[J.p((*p,0))[:2] for P in CAPW for p in P]                                          # 10차와 만나는 두 선의 네 끝점(북쪽 갈래 북·남, 남쪽 갈래 북·남)
J=PR.Fr(B,(-55.3,68.1),(.3714,-.9285),0.);JK=J                                         # K 좌표: a 통로를 따라 동쪽, n 남쪽 벽에서 북으로
JDK=lambda:{'x':-J.ex[:2],'X':J.ex[:2],'y':-J.ey[:2],'Y':J.ey[:2]}
JD=JDK();W2=lambda *P:Polygon(P).buffer(0);kn=lambda x,y:np.array([(x+55.3)*.9285+(y-68.1)*.3714,-(x+55.3)*.3714+(y-68.1)*.9285])
# 승강장 계단 넷: 발치 가운데(x,y), 반너비, 발치에서 통로까지, 1차 단 수, 표지, 번호(동, 서)
ST11=dict(D=(-57.85,65.0,2.28,2.6,14,12,'h1516','15','16'),C=(-41.0,71.2,2.40,3.6,14,12,'h1314','13','14'),B=(-24.5,78.9,1.70,2.6,14,12,'h1112','11','12'),A=(-8.93,81.23,1.72,6.4,14,12,'h910','9','10'))
SF11={k:PR.Fr(B,(x,y),(.0905,-.9959),0.) for k,(x,y,*_) in ST11.items()}
sbx=lambda k,a0,a1,n0,n1:W2(*[SF11[k].p((a,n,0))[:2] for a,n in((a0,n0),(a1,n0),(a1,n1),(a0,n1))])
NK={k:sbx(k,-v[2],v[2],0,v[3]) for k,v in ST11.items()}
PSW=[PO+PE*44.2+PN*c for c in(-3.3,3.3)]                                               # 게이오 쪽 계단의 위 끝
MAIN=W2((-68.7,62.1),(-61.4,62.7),(-61.6,65.1),(-60.2,65.3),(-60.2,66.6),(-55.5,66.6),(-55.3,68.1),(-44.1,72.7),(-38.3,75),(-26.6,79.7),(-23,81.2),(-12.3,85.4),(-6.8,87.3),CW[3],CW[2],CW[1],CW[0],(-24,106.1),(-47.1,96.9),(-55.7,92.3),(-62.3,89.7),(-64.1,89.5),(-63.6,82),(-70.2,81.2),(-69.95,77.4),PSW[1],PSW[0],(-69.7,70.3))
REG=uz([MAIN]+list(NK.values()))
MASS=dict(wood=uz([jb(15.5,15.92,8.4,13.6),jb(21.38,21.8,8.2,13.6)]),glow=jb(31.2,45.6,9.5,10.1),rib=W2((-61.3,62.5),(-61.5,65.0),(-64.2,64.9),(-65.6,63.2),(-65.6,62.2)),
 blk=uz([jp((4.2,8.85),(15.9,8.28),(15.9,13.7),(4.5,13.7),(2.9,12.3),(2.9,10.3)),jp((21.4,8.02),(31.1,7.7),(45.7,7.35),(45.7,10.1),(31.1,10.1),(31.1,13.7),(21.4,13.7)),jb(15.8,21.5,9.5,13.7)]))
MU=unary_union(list(MASS.values()));FREE=REG.difference(MU).buffer(-.004,join_style=2).buffer(.004,join_style=2);FREE=max(polys(FREE),key=lambda q:q.area)
# ---------- 천장 높이 구역
HB,HL,HN,HI=3.80,2.46,2.95,3.90                                                         # 13·14번 앞 높은 칸, 낮은 통로, 북쪽 갈래, 서쪽 홀 가운데
ZN=[];_rest=REG;ZR=[]
zn(unary_union([NK['D'],W2((-60.4,64.9),(-56.0,64.9),(-56.0,92.8),(-60.4,92.8))]),HI,'jpanel',2.4)
zn(unary_union([NK['C'],jb(12.3,20.6,-.4,8.3)]),HB,'jpanel',2.4);zn(jb(15.7,21.6,7.9,9.7),HB,'j11side',2.4)
zn(W2((-72,60),(-60.4,60),(-60.4,93),(-72,93)),2.55,'jpanel',2.4)
zn(jb(-1.2,70,10.1,30),HN,'jpanel',2.4);zn(jb(45.6,70,8.7,30),HN,'jpanel',2.4);zn(jb(-20,90,-30,30),HL,'plaster',3.)
# ---------- 바닥: 크림색 돌판, 계단 앞의 짙은 돌판, 에스컬레이터 앞의 자주색
DK=unary_union([NK[k] for k in'DCB']+[sbx('A',-2,2,-.1,6.6)]).intersection(FREE);PUR=jb(15.9,21.4,7.75,9.6).intersection(FREE)
flat(FREE.difference(DK).difference(PUR),0,True,'j11floor',4.8,.14,True);flat(DK,0,True,'jrdark',4.8,.14,True);flat(PUR,0,True,'jrdark',2.4,.14,True)
for g,h,mt,um in ZN:flat(g.intersection(FREE),h,False,mt,um,.17)
# ---------- 벽
WM=dict(wood='j11wood',rib='slats',glow='j10wall');edge_mat='j10wall'
MOUTH=unary_union([LineString([p,q]).buffer(.08,cap_style=2) for p,q in((CW[0],CW[1]),(CW[2],CW[3]),PSW)]+[sbx(k,-v[2]+.03,v[2]-.03,-.12,.12) for k,v in ST11.items()]+[jb(15.95,21.35,9.4,9.6)])
def walls():
    for ring in[FO.exterior]+list(FO.interiors):
        co=np.array(ring.coords)
        for p,q in zip(co,co[1:]):
            L=LineString([p,q]);cut=[0.,L.length]
            for g in ZR+[MOUTH]:
                x=L.intersection(g.boundary)
                for c in getattr(x,'geoms',[x]):
                    if not c.is_empty:cut+=[L.project(Point(w)) for w in c.coords]
            cut=sorted(set(round(c,3) for c in cut));d=(q-p)/max(L.length,1e-9);ins=np.array([-d[1],d[0]])
            for u,v in zip(cut,cut[1:]):edge(p+d*u,p+d*v,ins)
FO=orient(FREE);walls()
for g1,h1,_,_ in ZN:
    for g2,h2,_,_ in ZN:
        if g1 is not g2:drop(g1,h1,g2,h2)
# ---------- 도구
def seg(p,q,world=False):
    """두 점을 잇는 벽면의 좌표: 걷는 쪽을 앞으로 본다"""
    p,q=(np.array(p),np.array(q)) if world else(J.p((*p,0))[:2],J.p((*q,0))[:2]);e=(q-p)/np.hypot(*(q-p));n=np.array([-e[1],e[0]]);m=(p+q)/2;n=n if FREE.contains(Point(m+n*.15)) else -n
    return PR.Fr(B,m,n,0.),np.hypot(*(q-p))
def lw(a,n,f,x,h0,w,h,uv,lit=True,**k):return jw(a,n,f,x,h0,w,h,'d_'+uv,'at11lit' if lit else 'at11',**k)
def banner(p,q,k,u0=0.,z0=.16,h=1.74,light=True,world=False):
    """길게 이어진 붙임 광고와 그 위의 등 갓"""
    F,L=seg(p,q,world);u=A11[k];s=(u[2]-u[0]);per=h*4096/460;m=max(1,int(np.ceil(L/3.)));x=-L/2;t=u0
    for i in range(m):
        w=L/m;r=t%1;r=0. if r+w/per>1 else r;F.quad('at11',(x,-.012,z0),(w,0,0),(0,0,h),uv=(u[0]+s*r,u[1],u[0]+s*(r+w/per),u[3]),sub=(3,3));x+=w;t=r+w/per
    F.quad('mbase',(-L/2,-.014,.0),(L,0,0),(0,0,.14),sub=(max(1,int(L)),1))
    if light:
        F.box('white',-L/2+.1,L/2-.1,-.30,-.27,2.04,2.13,'xXyYzZ');F.quad('mrefl',(-L/2+.1,-.02,1.98),(L-.2,0,0),(0,-.0,.40),sub=(int(L)+1,2));F.box('tube',-L/2+.15,L/2-.15,-.20,-.16,2.10,2.13,'y')
        for x in np.arange(-L/2+1.,L/2,2.):LAMPS.append((*F.p((x,-.34,2.2)),1))
        for x in np.arange(-L/2+.5,L/2,1.8):F.box('steel',x-.012,x+.012,-.30,0,2.12,2.14,'xXyzZ')
    return F,L
def sign(F,x,z,w,h,k,d=.02):F.quad('at11lit',(x-w/2,-d,z),(w,0,0),(0,0,h),uv=A11[k],sub=(max(2,int(w)),2))
def bignum(F,x,k,z=.62,h=2.1,d=.02):F.quad('at11',(x-.55,-d,z),(1.1,0,0),(0,0,h),uv=A11['n'+k],sub=(6,8))
# ---------- 승강장 계단
for k,(cx,cy,w,Lm,k1,k2,hd,ne_,nw_) in ST11.items():
    J=SF11[k];JD=JDK();up(-w,w,0,-1,k1,k2,1.4,mat='j11side') if k not in 'DCBA' else None      # 네 계단은 모두 승강장 구역(z_jrp15)이 만든다
    r,t=.16,.31;H_=hz(J.p((0,.2,0))[:2]);x0,x1=(-w+.03,w*.33) if k=='D' else(-w*.33,w-.03)
    for i in range(k1+k2 if k not in 'DCBA' else 0):                                            # 절반 넘게 노란 디딤판
        y=-(i*t+(1.4-t if i>=k1 else 0));dy=1.4 if i==k1-1 else t;J.quad('yellowm',(x0,y-.05,(i+1)*r+.004),(x1-x0,0,0),(0,-(dy-.10),0)) if 0 else J.quad('yellowm',(x0,y-.06,(i+1)*r+.004),(x1-x0,0,0),(0,.05,0),sub=(2,1));J.quad('yellowm',(x0,y-min(dy,t)+.02,(i+1)*r+.004),(x1-x0,0,0),(0,min(dy,t)-.09,0),sub=(3,1));J.quad('yellowm',(x0,y+.004,i*r+.10),(x1-x0,0,0),(0,0,.055),sub=(3,1))
    P=[(0,0),(k1*t-t,k1*r),(k1*t-t+1.4,k1*r),((k1+k2-1)*t+1.4-t,(k1+k2)*r)]
    for s in(-1,1):                                                                    # 옆벽의 장미색 띠
        for z0,z1 in((.98,1.26),(1.86,2.10)):
            for (y0,b0),(y1,b1) in zip(P,P[1:]) if k not in 'DCBA' else ():
                x=s*(w-.012);V=np.array([J.p((x,-y0,b0+z0)),J.p((x,-y1,b1+z0)),J.p((x,-y1,b1+z1)),J.p((x,-y0,b0+z1))]);B.addfix('j11rose',V,np.tile(J.d((-s,0,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3],[2,1,0],[3,2,0]])
    xm=w*.33 if k=='D' else -w*.33                                                     # 가운데 난간
    if k not in 'DCBA':
        for z in(.86,.45):B.tube('steel',[J.p((xm,.55,z)),J.p((xm,-.1,z+.05)),J.p((xm,-(k1-1)*t,z+k1*r))],.02,8)
        for y in(.55,-.1):B.tube('steel',[J.p((xm,y,0)),J.p((xm,y,.88))],.02,8)
        solidq(J.p((xm,.58,0))[:2],J.p((xm,-.1,0))[:2],0,1.2);solidq(J.p((xm-.03,.58,0))[:2],J.p((xm+.03,.58,0))[:2],0,1.2)
    # 발치의 노란 점자판, 바닥 화살표, 짙은 초록 문틀과 표지
    for a in np.arange(-w+.3,w-.2,.3):
        for n in(.45,.75,1.05):
            if abs(a-xm)>.2:J.box('ktac',a-.147,a+.147,n-.147,n+.147,0,.005,'xXyYZ',uvm=.6)
    for a in(w*.45,-w*.2,-w*.6):
        c=J.p((a,min(Lm-.45,1.75),.006));q=np.linspace(0,2*np.pi,25)[:-1];V=np.array([c]+[c+J.d((.17*np.cos(u),.17*np.sin(u),0)) for u in q]);B.addfix('white',V,np.tile([0,0,1.],(25,1)),np.zeros((25,2)),[[0,i+1,(i+1)%24+1] for i in range(24)]);J.quad('yellowm',(a-.045,c0:=min(Lm-.45,1.75)-.10,.009),(.09,0,0),(0,.13,0))
    for s_ in(-1,1):                                                                   # 옆벽: 앞쪽은 짙은 문틀, 안쪽은 계단과 같은 크림색과 장미색 띠
        if k=='D' and s_<0:continue                                                    # 16번 쪽은 홀로 트여 있다
        y1=(1.72 if k=='D' else Lm-.02) if k!='A' else 6.3;yd=.42 if k=='D' else .85;hh=min(H_-.002,2.86);f_='x' if s_>0 else 'X';e_=-1 if s_>0 else 1
        Q=FJ(s_*w,y1-yd/2,f_);Q.box('j11pil',-yd/2,yd/2,-.05,0,0,H_-.002,'xXy',res=.12);Q=FJ(s_*w,(y1-yd)/2,f_);L=(y1-yd)/2;Q.quad('j11side',(-L,-.012,.12),(2*L,0,0),(0,0,H_-.125),res=.12);[Q.quad('j11rose',(-L,-.015,z0),(2*L,0,0),(0,0,z1-z0),res=.12) for z0,z1 in((.98,1.26),(1.86,2.10))]
        if k in'DC':Q=FJ(s_*w,.45,f_);Q.quad('at11',(-.42,-.02,1.05),(.84,0,0),(0,0,1.0),uv=A11['juice'],sub=(2,2))
    if k=='D':P0,P1=J.p((-w-.02,.35,0))[:2],J.p((w+.02,2.25,0))[:2];hl,ht=2.76,3.38                       # 문틀 보는 통로 방향으로 비스듬하다(사진)
    elif k=='C':P0,P1=J.p((-w,.55,0))[:2],J.p((w,1.1,0))[:2];hl,ht=2.98,HB-.002
    else:y=Lm-.8 if k=='B' else 4.1;P0,P1=J.p((-w,y,0))[:2],J.p((w,y,0))[:2];hl,ht=2.10,H_-.002
    e=P1-P0;L=np.hypot(*e);Q=PR.Fr(B,(P0+P1)/2,np.array([-e[1],e[0]])/L,0.);Q.box('j11pil',-L/2,L/2,-.30,.30,hl,ht,'xXyYzZ',res=.12);Q.quad('at11lit',(-L/2+.12,-.306,hl+.06),(L-.24,0,0),(0,0,min(.46,ht-hl-.07)),uv=A11[hd],sub=(6,2))
    if ht<H_-.05 and k!='D':Q.quad('panelw',(-L/2,-.02,ht),(L,0,0),(0,0,H_-ht),res=.14)
    Q2=PR.Fr(B,(P0+P1)/2,-np.array([-e[1],e[0]])/L,0.);Q2.quad('panelw',(-L/2,-.306,hl),(L,0,0),(0,0,ht-hl),res=.14)
    for x in(-L*.3,0,L*.3):p=Q.p((x,0,hl-.02));B.lathe('lamp',p[0],p[1],[(.07,hl-.004),(0,hl-.005)],14);LAMPS.append((*p,2))
    LAMPS+=[(*J.p((a,-1.6,H_-.1)),2) for a in(-w*.5,w*.5)]
J=JK;JD=JDK()
for p,q in(((-55.52,66.62),(-55.3,68.08)),):F,L=seg(p,q,True);F.box('j11pil',-L/2,L/2,-.05,0,0,2.86,'xXyZ',res=.12)
# ---------- 번호 기둥(남쪽 벽): 짙은 판, 흰 번호, 세로 등
def numwall(a,w,k,side):
    F,L=seg((a-w/2,.13),(a+w/2,.13));e=1 if F.ex[:2]@J.ex[:2]>0 else -1;F.box('j11pil',-w/2,w/2,-.10,0,0,2.42,'xXyZ',res=.12);bignum(F,-side*e*.06,k,.62,2.05,.106);x=side*e*(w/2-.10);F.box('white',x-.07,x+.07,-.13,-.10,.15,2.2,'xXyzZ');F.quad('mrefl',(x-.06,-.133,.17),(.12,0,0),(0,0,2.01),sub=(1,4));LAMPS.append((*F.p((x,-.4,1.3)),2))
    p,q=J.p((a-w/2,.25,0))[:2],J.p((a+w/2,.25,0))[:2];solidq(p,q,0,2.2)
NE={k:kn(*SF11[k].p((v[2],v[3],0))[:2])[0] for k,v in ST11.items()};NW={k:kn(*SF11[k].p((-v[2],v[3],0))[:2])[0] for k,v in ST11.items()}
numwall(.95,1.5,'15',-1);numwall(11.0,1.3,'14',1);numwall(19.35,1.6,'13',-1);numwall(28.0,1.3,'12',1);numwall(34.75,1.3,'11',-1);numwall(45.8,1.2,'10',1)
F,L=seg((-60.22,65.3),(-61.55,65.11),True);F.box('j11pil',-L/2,L/2,-.05,0,0,2.55,'xXyZ',res=.12);bignum(F,0,'16',d=.056)
# ---------- 긴 광고 벽
banner((1.9,.13),(10.3,.13),'ban0',.3);banner((20.3,.14),(27.3,.14),'ban1',.0);banner((35.5,.2),(45.1,.15),'ban0',.1)
banner((4.7,8.82),(14.2,8.36),'ban1',.1);banner((22.2,7.99),(31.0,7.70),'ban0',.0);banner((32.2,7.68),(44.6,7.38),'ban1',.4)
F,L=seg((14.3,8.35),(15.7,8.29));door(F,-.45,.45,0,2.1)
# ---------- 13·14번 앞의 높은 칸: 강철 보, 형광등, 표지 띠
for a in(21.2,22.15):J.box('msteel',a-.13,a+.13,-.3,8.1,HL-.10,HL,'xXz',res=.12)
V=[J.p((20.6,-.3,HL)),J.p((20.6,8.1,HL)),J.p((19.5,8.1,HL+.75)),J.p((19.5,-.3,HL+.75))];face('msteel',V,6,3,J.d((-.55,0,-.83)))
for n in(2.0,5.6):tubes(16.6,n,HB,3.72,'a',8)
tubes(13.6,3.8,HB,2.48,'n',8) if 0 else None
J.box('white',12.32,12.40,-.2,8.1,HL,3.0,'X',res=.12)
F=FJ(12.45,1.2,'X');F.box('mbase',-1.15,1.15,-.20,0,2.44,3.02,'xXyzZ');F.quad('at11lit',(-1.12,-.205,2.46),(2.24,0,0),(0,0,.54),uv=A11['dep'],sub=(3,2))
F=FJ(12.45,5.0,'X');F.box('white',-2.6,2.6,-.16,0,2.46,2.92,'xXyzZ');F.quad('mrefl',(-2.56,-.165,2.48),(5.12,0,0),(0,0,.42),sub=(6,2));sign(F,-.3,2.485,3.6,.41,'ce',.17);[LAMPS.append((*F.p((x,-.4,2.6)),2)) for x in(-1.4,1.4)]
F=FJ(18.65,8.12,'y');F.box('white',-2.7,2.7,-.14,0,2.46,2.98,'xXyzZ');F.quad('at11lit',(-2.6,-.145,2.5),(5.2,0,0),(0,0,.44),uv=A11['h1314'],sub=(5,2));[LAMPS.append((*F.p((x,-.4,2.7)),2)) for x in(-1.4,1.4)];F.quad('panelw',(-2.75,-.01,2.98),(5.5,0,0),(0,0,HB-2.98),res=.14)
# 에스컬레이터 두 대(멈춘 모습, 위쪽 추정)
def escup(a,n,f='y',L_=3.7,w=.50):
    F=FJ(a,n,f);tn=np.tan(np.radians(30));dz=L_*tn
    for i in range(int(L_/.4)):
        z=i*.2309;F.quad('mbase',(-w,.5+i*.4,z),(2*w,0,0),(0,0,.231));F.quad('blackm',(-w,.5+i*.4,z+.231),(2*w,0,0),(0,.4,0));F.quad('yellowm',(-w,.5+i*.4,z+.235),(2*w,0,0),(0,.03,0));F.quad('yellowm',(-w,.497+i*.4,z+.19),(2*w,0,0),(0,0,.04))
    F.quad('msteel',(-w,-.9,.006),(2*w,0,0),(0,1.4,0))
    for s in(-1,1):
        x=s*(w+.12)
        for m_,a0,b0 in(('mbase',-.02,.22),('mbase',.22,.86)):
            V=np.array([F.p((x-s*.03,-.55,max(a0,0))),F.p((x-s*.03,.5,max(a0,0))),F.p((x-s*.03,.5+L_,a0+dz)),F.p((x-s*.03,.5+L_,b0+dz)),F.p((x-s*.03,.5,b0)),F.p((x-s*.03,-.55,b0))]);B.addfix(m_,V,np.tile(F.d((-s,0,0)),(6,1)),np.zeros((6,2)),[[0,1,4],[0,4,5],[1,2,3],[1,3,4],[4,1,0],[5,4,0],[3,2,1],[4,3,1]])
        F.tube('hrgreen' if s<0 else 'hrblue',[(x,-.5,.22),(x,-.72,.50),(x,-.62,.80),(x,-.4,.92),(x,.45,.92),(x,.5+L_,.92+dz)],.045);F.box('panelw',x-.10,x+.10,-.5,.5,0,.2,'xXyZ')
    F.quad('at9',(-w+.05,-.3,.0),(0,0,0.01),(0,.01,0),uv=A9['note']) if 0 else None
for a in(17.35,19.95):escup(a,9.2)
J.quad('mbase',(15.9,9.3,-.004),(5.5,0,0),(0,4.3,0),sub=(4,4));J.quad('panelw',(15.9,13.55,0),(5.5,0,0),(0,0,6.2),res=.16)
for a,s in((15.93,1),(21.37,-1)):F=FJ(a,11.4,'X' if s>0 else 'x');F.quad('j11wood',(-2.1,0,0),(4.2,0,0),(0,0,6.2),res=.14,uvm=1.8)
V=[J.p((15.9,9.55,HB)),J.p((21.4,9.55,HB)),J.p((21.4,13.6,6.2)),J.p((15.9,13.6,6.2))];face('panelw',V,4,4,J.d((0,.5,-.86)))
for a in(17.3,20.):[LAMPS.append((*J.p((a,n,z)),1)) for n,z in((9.,3.6),(11.5,4.7))]
solidq(J.p((15.9,8.62,0))[:2],J.p((21.4,8.62,0))[:2],0,2.4);solidq(J.p((21.4,8.62,0))[:2],J.p((15.9,8.62,0))[:2],0,2.4)
EXTRA11=[np.array([J.p((a,n,0))[:2] for a,n in((15.9,8.62),(21.4,8.62),(21.4,9.52),(15.9,9.52))])]
jw(15.93,8.9,'X',0,.95,.62,1.0,'noti')
# ---------- 바닥의 색 돌: 2x2장(사진에서 자리를 잰 것은 앞의 여섯, 나머지는 같은 간격으로 추정)
def patch(a,n,cs,g=.6):
    a,n=round(a/g)*g,round(n/g)*g;m=len(cs)
    for i,c in enumerate(cs):J.quad(c,(a+(i%2)*g+.006,n+(i//2)*g+.006,.003),(g-.012,0,0),(0,g-.012,0),sub=(2,2))
R4=('j11red','j11blue','j11blue','j11red')
for x,y,c in((-37.3,77.25,R4),(-33.2,83.0,R4[::-1]),(-31.9,79.6,R4),(-31.8,81.3,('j11pil',)),(-28.6,84.5,('j11blue','j11blue')),(-38.8,80.6,R4),(-52.9,71.6,('j11blue','j11blue')),(-49.6,71.6,('j11red','j11red')),(-48.6,75.0,('j11blue','j11blue'))):patch(*kn(x,y),c)
for i,a in enumerate(np.arange(8.4,52,3.6)):
    if not 14<a<29:patch(a,(2.4,5.4,3.6)[i%3],(R4,('mbase',),('j11blue','j11blue'),('j11red','j11red'))[i%4])
for i,a in enumerate(np.arange(5.,52,5.2)):patch(a,(14.9,18.6,16.8)[i%3],(('mbase',)*2,('j11blue',)*2,('mbase',))[i%3])
a,n=kn(-41.,77.4);J.quad('steel',(a-.68,n-.5,.003),(1.36,0,0),(0,1.0,0),sub=(2,2));J.quad('j11plate',(a-.64,n-.46,.005),(1.28,0,0),(0,.92,0),sub=(2,2))
# ---------- 두 갈래 사이의 틈과 북쪽 갈래
F,L=seg(CW[1],CW[2],True);F.quad('at9',(-.9,-.014,.9),(1.7,0,0),(0,0,1.2),uv=A9['red'],sub=(2,2))
F,L=seg((45.7,7.45),(45.7,10.0));F.quad('j11pil',(-L/2,-.012,0),(L,0,0),(0,0,HN-.5),res=.12) if 0 else None;F.quad('at9',(-.8,-.014,.9),(1.5,0,0),(0,0,1.1),uv=A9['a4'],sub=(2,2))
F,L=seg((44.7,10.1),(45.7,10.1));F.box('j11pil',-.5,.5,-.03,0,0,2.7,'xXyZ',res=.12);F.quad('yellowm',(-.22,-.034,.7),(.44,0,0),(0,0,1.5),sub=(2,2))
F,L=seg((31.3,10.1),(44.6,10.1));m=9
for i in range(m):x=-L/2+i*L/m;F.quad('jmint',(x+.006,-.05,.16),(L/m-.012,0,0),(0,0,2.3),sub=(2,3));F.quad('jmintb',(x,-.052,.06),(L/m,0,0),(0,0,.10));LAMPS.append((*F.p((x+L/m/2,-.35,.5)),2))
F.box('white',-L/2,L/2,-.06,0,2.46,HN,'yz',res=.12);[F.quad('at9',(x,-.058,.8),(.85,0,0),(0,0,1.2),uv=A9[k]) for x,k in((-4.2,'a3'),(-1.,'note'),(2.6,'a6'))]
F,L=seg((31.1,10.2),(31.1,13.7));F.quad('shutter',(-L/2+.1,-.03,0),(L-.2,0,0),(0,0,2.3),res=.12,uvm=1.92);F.box('mbase',-L/2,L/2,-.05,0,2.3,2.42,'yzZ')
F,L=seg((5.,13.7),(30.8,13.7));[F.box('mbase',x-.005,x+.005,-.006,-.002,.05,2.8,'y') for x in np.arange(-L/2+.5,L/2,.9)]
for x,k,w in((-9.,'a0',2.2),(-5.4,'a5',1.6),(-1.5,'noti',1.3),(2.2,'a2',2.2),(6.2,'a4',1.6),(9.8,'a1',2.2)):F.box('steel',x-w/2-.03,x+w/2+.03,-.03,0,.85,2.05,'xXyzZ');F.quad('at9lit' if k!='noti' else 'at9',(x-w/2,-.034,.88),(w,0,0),(0,0,1.14),uv=A9[k],sub=(3,3))
for p,q,L0 in(((-24,106.1),tuple(CW[0]),(('noti',1.3),('red',1.),('note',.6),('a5',1.6))),((-47.1,96.9),(-24,106.1),(('a3',1.5),('noti',1.3),('a0',2.2),('a6',.8),('a2',2.2),('note',.6),('a4',1.6)))):
    F,L=seg(p,q,True);[F.box('mbase',x-.005,x+.005,-.006,-.002,.05,2.3,'y') for x in np.arange(-L/2+.5,L/2,.9)];F.quad('plaster',(-L/2,-.03,2.35),(L,0,0),(0,0,HN-2.35),res=.16,uvm=3.)
    for i,(k,w) in enumerate(L0):x=-L/2+(i+.7)*L/(len(L0)+.4);F.quad('at9',(x-w/2,-.014,.95),(w,0,0),(0,0,.95),uv=A9[k],sub=(3,3))
for a in np.arange(3.,56,4.8):
    for n in(12.0,15.6,19.4,22.2):
        if inside(a,n,.65) and abs(hz(J.p((a,n,0))[:2])-HN)<.02:sq(a,n,HN,.6,.3)
for a in(24.,38.):hang(a,17.2,2.6,2.28,.44,west='dep',east='dep',top=HN,fr='mbase')
hang(48.,16.6,4.6,2.30,.40,west=[('d_cw',1.)],east=[('d_ce',1.)],top=HN,at='at11lit')
# ---------- 서쪽 홀
wf11=lambda x,y,f:PR.Fr(B,(x,y),f,0.)
for y in np.arange(67.6,91,3.2):J_=J;c=(-58.2,y);B.box('white',(*c,HI-.05),np.array([1.86,.0]),np.array([0,.14]),.05,bottom=True);[B.box('tube',(c[0],y+o,HI-.09),np.array([1.83,0]),np.array([0,.02]),.04,bottom=True) for o in(-.07,.07)];LAMPS+=[(c[0]+x,y,HI-.12,8) for x in(-1.24,0,1.24)]
F=wf11(-60.38,76.,(1,0))                                                               # 노란 표지와 흰 등 상자 띠
F.box('white',-5.6,5.6,-.18,0,2.50,2.94,'xXyzZ');F.quad('mrefl',(-5.55,-.185,2.53),(11.1,0,0),(0,0,.38),sub=(9,2));[sign(F,x,2.535,2.55,.375,'cw',.19) for x in(-3.6,3.2)];[LAMPS.append((*F.p((x,-.5,2.7)),2)) for x in np.arange(-5,5.1,2.5)]
F=wf11(-56.02,76.2,(-1,0));F.box('mbase',-5.8,5.8,-.30,0,2.44,3.05,'xXyzZ',res=.14);[F.quad('at11lit',(x,-.305,2.48),(2.5,0,0),(0,0,.52),uv=A11['dep'],sub=(3,2)) for x in(-5.6,-2.9,-.2,2.5)]
F=wf11(-55.98,68.55,(-.3714,.9285)) if 0 else FJ(1.7,4.4,'x');F.box('white',-1.9,1.9,-.05,.05,2.5,2.96,'xXyYzZ') if 0 else None
F=wf11(-56.05,69.65,(-1,0));F.box('white',-1.0,1.0,-.16,0,2.48,2.90,'xXyzZ');sign(F,0,2.50,1.95,.38,'ce',.165)
F,L=seg((2.9,10.3),(2.9,12.3));F.box('blackm',-.75,-.05,-.10,0,1.25,1.95,'xXyzZ');F.quad('at9lit',(-.71,-.104,1.29),(.62,0,0),(0,0,.62),uv=A9['menu']);F.quad('at9',(.1,-.012,.7),(.75,0,0),(0,0,1.3),uv=A9['map']);F.box('mbase',-.9,1.,-.12,0,0,.12,'xXyZ')
F,L=seg((4.2,8.85),(2.9,10.3));sign(F,0,1.9,.3,.3,'juice') if 0 else F.quad('jrgreen',(-.12,-.012,1.9),(.24,0,0),(0,0,.16))
# 서쪽: 셔터, 골판 벽, 게이오 쪽 계단 입구, 임시벽
F,L=seg((-68.75,62.6),(-69.68,70.1),True);F.quad('shutterw',(-L/2+.1,-.03,0),(L-.2,0,0),(0,0,2.35),res=.12,uvm=1.92);F.box('white',-L/2,L/2,-.10,0,2.35,2.55,'xXyz')
for p,q in(((-61.5,65.0),(-64.2,64.9)),((-64.2,64.9),(-65.6,63.2))):F,L=seg(p,q,True);F.quad('slats',(-L/2,-.02,.12),(L,0,0),(0,0,2.05),res=.10,uvm=.6);F.box('jgreen',-L/2,L/2,-.05,0,2.14,2.5,'xXyzZ',res=.12);F.box('mbase',-L/2,L/2,-.015,0,0,.12,'yZ')
m_=(PSW[0]+PSW[1])/2;F=wf11(*(m_+PE*.10),PE);F.box('mbase',-3.2,3.2,-.10,.10,2.10,2.52,'xXyYzZ') if 0 else F.box('white',-3.3,3.3,-.06,.06,2.12,2.50,'xXyYzZ',res=.14);sign(F,0,2.14,2.45,.34,'keio',.065);F.quad('at10lit',(1.35,-.065,2.14),(1.5,0,0),(0,0,.34),uv=A10['odk'],sub=(2,1))
for s in(-1,1):F.box('steel',s*3.24-.05,s*3.24+.05,-.08,.08,0,2.12,'xXyY')
F,L=seg((-63.65,82.),(-70.15,81.22),True)
for x in(-1.9,.6,2.3):F.box('mbase',x-.005,x+.005,-.006,-.002,.05,2.4,'y')
for x in(-2.7,-1.2):F.quad('at10',(x,-.012,.05),(.28,0,0),(0,0,2.15),uv=A10['stripe'],sub=(1,3))
F.quad('at9',(1.2,-.012,1.0),(1.3,0,0),(0,0,.85),uv=A9['noti'],sub=(2,2));F.quad('at11lit',(-.6,-.012,1.95),(1.6,0,0),(0,0,.24),uv=A11['cw'],sub=(2,1))
F,L=seg((-63.62,82.2),(-64.08,89.3),True);[F.box('mbase',x-.005,x+.005,-.006,-.002,.05,2.4,'y') for x in np.arange(-3.2,3.3,.9)];F.quad('at9',(-2.8,-.012,.9),(1.2,0,0),(0,0,1.),uv=A9['a6'] if 0 else A9['noti'],sub=(2,2));F.box('j11pil',1.5,2.9,-.05,0,0,2.5,'xXyZ',res=.12);bignum(F,2.2,'16',.62,1.85,.056)
# 북쪽 끝: 짙은 셔터, 푸른 기둥, 초록 시계
F,L=seg((-62.2,89.75),(-55.8,92.27),True);F.quad('shutter',(-2.5,-.03,0),(5.,0,0),(0,0,2.1),res=.12,uvm=1.92);F.box('dgray' if 0 else 'mbase',-2.7,2.7,-.12,0,2.1,2.9,'xXyzZ',res=.12);[F.box('bluem',x-.09,x+.09,-.10,0,0,2.9,'xXy',res=.12) for x in(-2.7,2.7)]
F.box('jgreen',-.62,.62,-.5,-.36,2.62,3.12,'xXyYzZ');F.quad('at10lit',(-.27,-.505,2.67),(.54,0,0),(0,0,.40),uv=A10['clock'])
for y in np.arange(65.4,80,3.2):
    for x in(-62.4,-66.2):
        if FREE.contains(Point(x,y).buffer(.7)):a,n=kn(x,y);sq(a,n,2.55,.6,.3)
# ---------- 천장 쪽 채움 빛(바닥에서 되비친 빛)
for a in np.arange(-14,58,3.):
    for n in np.arange(-14,24,3.):
        if FREE.contains(Point(J.p((a,n,0))[:2])):LAMPS.append((*J.p((a,n,1.2)),9))
for a in np.arange(24.,54,3.6):
    if inside(a,4.,.4):p=J.p((a,4.,0));B.lathe('jivory',p[0],p[1],[(.075,HL),(.075,HL-.05),(0,HL-.052)],14) if int(a)%2 else None
# ---------- 점자블록
wk=lambda *P:[tuple(kn(*p)) for p in P]
jtac([(-1.0,1.35),(52.6,1.35)]);jtac(wk((-59.2,68.4),(-59.6,72.6),(-60.0,88.6)));jtac(wk((-59.6,73.4),(-69.2,73.9)));jtac(wk((-59.2,68.4),(-56.,69.)))
for k,v in ST11.items():p=kn(*SF11[k].p((0 if k!='D' else -.6,1.3,0))[:2]);jtac([tuple(p),(p[0]+(1.35-p[1])*-.3,1.35)]) if k!='D' else jtac(wk((-58.4,66.4),(-59.2,68.4)))
jtac([(15.9,7.1),(21.4,7.05)])
# ---------- 마무리: 세 구역을 한 외곽으로
UO=max(polys(unary_union([UO10.buffer(.03,join_style=2),FREE.buffer(.03,join_style=2)]).buffer(-.03,join_style=2)),key=lambda q:q.area);FO11=FO;FO=orient(UO);X1=X1S
OUT3=np.array(FO.exterior.coords);SOLID3=[s for s in SOLID3 if not any(np.array_equal(s,r) for r in RG10)]+[np.array(r.coords) for r in FO.interiors]+EXTRA11
print('JR 서쪽 통로 넓이',round(FREE.area),'구역',len(ZN),'걷는 곳 조각',len(polys(REG.difference(MU))))
