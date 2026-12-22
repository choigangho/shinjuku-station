# 동쪽 콘코스(지하 1층): 중앙 동쪽 개찰구 바깥에서 매표소와 안내소를 지나 동쪽 개찰구 바깥 홀까지, 그리고 백화점 쪽 돌바닥 홀. 2016-12 모습
# 벽, 매표소, 계단 자리, 둥근 진열창은 실내지도. 기둥과 천장 높이는 사진 다섯 곳(72fyb, B7xvq, nbnZA, _vvQa, cqRP8)의 방위와 내려본 각도로 계산(오차 약 1m). 계단 위, 매표소 안쪽, 문 너머는 추정
from tex12 import A12
A9.update({'e_'+k:v for k,v in A12.items()})
UO11,RG11=UO,[np.array(r.coords) for r in FO.interiors]
J=PR.Fr(B,(-66.,202.5),(.12099,-.99265),0.);JD=JDK();X1=-999.
CONC=jp((103,-12.5),(103,-65.6),(101.9,-65.6),(101.9,-73.2),(96,-73.6),(95.6,-77.1),(104.2,-77.1),(104.2,-91.85),(106.9,-91.6),(108.5,-81.6),(109.9,-80.1),(119.9,-80.1),(119.9,-78.3),(126.3,-78.3),(126.3,-73.8),(124.5,-73.8),(124.5,-65.1),(126.35,-65.1),(126.4,-53.5),(119.4,-53.5),(119.4,-48.9),(115.2,-48.9),(115.2,-28.8),(115.9,-28.8),(115.9,-27.4),(116.3,-27.4),(116.3,-20),(119.4,-20),(119.4,-19.6),(126.4,-19.6),(126.4,-14.7),(115.7,-14.6),(115.7,-9.),(107,-9.),(107,-12.5))
REG=uz([CONC,jb(115.6,117.2,-9.05,-7.4).intersection(jp((115.6,-9.05),(115.6,-7.4),(117.2,-7.4),(115.75,-9.05)))])
WIN=[(112.4,-75.3),(109.0,-74.9),(109.3,-72),(109.6,-70.9),(110,-69.8),(111,-68.3),(112.1,-67.2),(113.5,-66.3)]
MASS=dict(pa2=jb(104.2,106.5,-17.2,-15.6),pb2=jb(104.3,106.,-26,-24.2),desk=jb(102.9,105.4,-43.2,-39.8),atm=jb(102.9,105.9,-54.4,-48.2),isl=jp((114.1,-77.0),(113.4,-77.0),(110.6,-75.15),*WIN[1:],(113.5,-64.0),(120.2,-64.0),(120.2,-75.8)),
 bp=jb(109.4,110.9,-65.7,-64.1),op=jb(102.7,104.5,-75.4,-73.8),mp=jb(98.4,100.1,-76.9,-75.3),dw=jb(121.4,123.6,-17.9,-16.4),sp=jb(117.6,119.5,-56.4,-53.3))
MU=unary_union(list(MASS.values()));FREE=REG.difference(MU).buffer(-.004,join_style=2).buffer(.004,join_style=2);FREE=max(polys(FREE),key=lambda q:q.area)
# ---------- 천장: 가운데는 동서로 둥글게 솟은 흰 천장, 남쪽은 네모 판, 돌바닥 쪽은 낮은 살구색
HV,RV,HM12=3.60,.42,2.62;VA=(103.,115.9,-58.6,-12.5)
ZN=[];_rest=REG;ZR=[]
zn(jb(*VA),HV,'epanel',2.4)
zn(jb(107,115.75,-12.6,-8.9),3.2,'jpanel',2.4);zn(jb(121.4,127,-21,-14.),2.55,'ebeige',2.4);zn(jb(115.,121.5,-21,-7.),3.05,'jtile',2.4)
zn(jb(94,105.6,-93,-58.6),2.95,'jtile',2.4)
zn(jp((108.9,-63.9),(127,-63.9),(127,-82),(108.4,-82),(108.4,-66.)),HM12,'ebeige',2.4);zn(jb(105,130,-95,-50),2.95,'ebeige',2.4);zn(jb(90,130,-100,0),2.95,'ebeige',2.4)
hv=lambda a:HV+RV*max(0.,1-((a-109.4)/6.4)**2)
# ---------- 바닥
PAR=unary_union([jp((107.7,-63.6),(116.6,-63.6),(120.4,-60.7),(121.5,-60.4),(121.6,-53.),(127,-53.),(127,-82),(107.4,-82)),jp((108.7,-79.8),(106.8,-92),(105.8,-92),(107.6,-79.8))]).intersection(FREE)
BLK=jb(103,106.6,-48.2,-43.2).intersection(FREE)
DK=unary_union([jb(103,115.2,n-.21,n+.21) for n in(-28.6,-35.6,-44.9,-51.9,-57.6)]+[jb(a-.21,a+.21,-28.6,-16.4) for a in(107.2,111.)]).intersection(FREE).difference(BLK)
flat(FREE.difference(PAR).difference(BLK).difference(DK),0,True,'jrfloor',4.8,.14,True);flat(PAR,0,True,'j12par',3.6,.14,True);flat(DK,0,True,'jrdark',4.8,.16,True);flat(BLK,0,True,'jrdark',1.2,.14,True)
for g,h,mt,um in ZN:
    if h!=HV:flat(g.intersection(FREE),h,False,mt,um,.17)
va=np.linspace(VA[0],VA[1],25)                                                         # 둥근 천장: 좁은 띠 24장
for a,b in zip(va,va[1:]):
    for i in range(4):n0,n1=VA[2]+(VA[3]-VA[2])*i/4,VA[2]+(VA[3]-VA[2])*(i+1)/4;P=J.p((a,n1,hv(a)));B.quad('epanel',P,J.p((b,n1,hv(b)))-P,J.d((0,n0-n1,0)),.17,2.4,(a/2.4,n1/2.4,b/2.4,n0/2.4))
for n,f in((VA[2],'Y'),(VA[3],'y')):                                                   # 둥근 천장의 양 끝
    for a,b in zip(va,va[1:]):
        for z0 in(HV,):P=[J.p((a,n,z0)),J.p((b,n,z0)),J.p((b,n,hv(b)+.01)),J.p((a,n,hv(a)+.01))];B.addfix('panelw',np.array(P),np.tile([*JD[f],0.],(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3],[2,1,0],[3,2,0]])
for (a0,n0),(a1,n1),f in(((103,-23),(103,-12.5),'X'),((103,-12.5),(107,-12.5),'y')):F=FJ((a0+a1)/2,(n0+n1)/2,f);L=np.hypot(a1-a0,n1-n0);F.quad('panelw',(-L/2,-.004,3.2),(L,0,0),(0,0,HV-3.2),res=.14)
# ---------- 벽
WM=dict(isl='ebrick',bp='ebrick',desk='white',dw='j10wall',sp='j10wall');edge_mat='j10wall'
MOUTH=unary_union([jb(102.9,103.1,-23,-12.5),jb(103,107,-12.6,-12.4),jb(106.9,107.1,-12.5,-9),jb(107,115.98,-9.1,-8.9),jb(115.6,117.4,-7.5,-7.3),jb(115.6,115.76,-9.1,-7.4),jb(95.7,104.25,-77.2,-77.),jb(104.1,104.3,-91.8,-77.05),jb(119.65,122.55,-53.6,-53.4),jb(119.4,119.62,-53.6,-53.2),jb(122.9,126.3,-19.7,-19.5),jb(120.65,123.85,-78.4,-78.2)])
_edge=edge
def edge(a,b,ins):
    """돌바닥 홀의 벽은 살구색 벽돌, 둥근 진열창과 매표소 앞면은 따로"""
    global edge_mat
    m=(np.array(a)+np.array(b))/2;k,n=jv(m[None])[0];n=-n;edge_mat='ebrick' if(k>107.5 and n<-64.2) or(k>122.5 and n<-53) else 'j10wall'
    if(115.1<k<115.3 and -48.8<n<-28.9) or MASS['isl'].boundary.distance(Point(m))<.02 and LineString([J.p((*p,0))[:2] for p in WIN[1:-1]]).distance(Point(m))<.05:solidq(a,b,0,2.6);return
    _edge(a,b,ins)
FO=orient(FREE);walls();edge=_edge
for g1,h1,_,_ in ZN:
    for g2,h2,_,_ in ZN:
        if g1 is not g2:drop(g1,h1,g2,h2,'ebeige' if h1<3. else 'panelw')
for k in('pa2','pb2','desk','atm'):x0,n0,x1,n1=(*np.round(jv(np.array(MASS[k].exterior.coords)).min(0),3),*np.round(jv(np.array(MASS[k].exterior.coords)).max(0),3));J.box('panelw',x0,x1,-n1,-n0,HV-.01,4.02,'xXyY',res=.14)
J.box('panelw',103,105.4,-43.2,-39.8,3.4,3.9,'XyY',res=.14) if 0 else None
# ---------- 도구
ew=lambda a,n,f,x,h0,w,h,uv,lit=True,**k:jw(a,n,f,x,h0,w,h,'e_'+uv,'at12lit' if lit else 'at12',**k)
def tx(F,x,z,w,h,k,d=.02,lit=True,mat=None):F.quad(mat or('at12lit' if lit else 'at12'),(x-w/2,-d,z),(w,0,0),(0,0,h),uv=A12[k],sub=(max(2,int(w)),max(2,int(h*1.5))))
def corner4(k,mat='msteel',top=None):
    for a,n in jv(np.array(orient(MASS[k]).exterior.coords)[:-1]):n=-n;J.box(mat,a-.025,a+.025,n-.025,n+.025,0,(top or hz(J.p((a,n,0))[:2]))-.002,'xXyY')
for k in('pa2','pb2','op','mp','dw'):corner4(k)
# ---------- 천장의 둥근 형광등 줄
for n in np.arange(-56.2,-13,3.05):
    q=np.linspace(104.3,114.9,11)
    if MASS['pb2'].distance(Point(J.p((105,n,0))[:2]))<1 or MASS['pa2'].distance(Point(J.p((105,n,0))[:2]))<1:q=q[2:]
    for i_,(a,b) in enumerate(zip(q,q[1:])):
        p0,p1=J.p((a,n,hv(a))),J.p((b,n,hv(b)));e=p1-p0;s=J.d((0,.10,0))
        for w,z,mt in((.16,.02,'white'),(.055,.07,'tube')):
            for o in((0,) if mt=='white' else(-.075,.075)):c=J.d((0,o+w,0))-[0,0,z];B.quad(mt,p0+c,e,J.d((0,-2*w,0)),sub=(1,1));[B.quad(mt,(p0 if s_>0 else p1)+J.d((0,o-s_*w,0))-[0,0,z],e*s_,[0,0,z],sub=(1,1)) for s_ in(-1,1)]
        LAMPS.append((*((p0+p1)/2-[0,0,.55]),1)) if i_%3==1 else None
for a in np.arange(104.4,126,2.8):
    for n in np.arange(-91,-9,2.8):
        if FREE.contains(Point(J.p((a,n,0))[:2])):LAMPS.append((*J.p((a,n,1.2)),9))
for a,n,z in((118.6,-16.9,3.05),(109.6,-10.8,3.2),(113.4,-10.8,3.2),(98.6,-71.,2.95),(101.6,-72.,2.95),(103.8,-62.,2.95),(103.8,-66.4,2.95),(103.6,-78.6,2.95),(106.,-84.,2.95),(105.3,-89.,2.95),(101.8,-75.9,2.95)):
    if inside(a,n,.4):sq(a,n,z,.6,.3)
for a,n in((123.5,-16.),(120.1,-19.) if 0 else(125.2,-18.),(122.7,-18.8)):tubes(a,n,2.55,1.24,'a',1)
# 빛나는 천장 판(돌바닥 홀)과 매입등
def glow(a0,a1,n0,n1,z,m=2,ax='n'):
    J.box('panelw',a0-.06,a1+.06,n0-.06,n1+.06,z-.035,z+.0,'xXyYz',res=.12)
    for i in range(m):
        b=(a0+(a1-a0)*i/m+.02,a0+(a1-a0)*(i+1)/m-.02,n0+.02,n1-.02) if ax=='a' else(a0+.02,a1-.02,n0+(n1-n0)*i/m+.02,n0+(n1-n0)*(i+1)/m-.02);J.quad('eglow',(b[0],b[3],z-.038),(b[1]-b[0],0,0),(0,b[2]-b[3],0),sub=(4,4))
    for a in np.arange(a0+.7,a1,1.7):
        for n in np.arange(n0+.7,n1,1.7):LAMPS.append((*J.p((a,n,z-.45)),1))
glow(106.6,108.8,-70.8,-66.9,2.95,2);glow(122.7,124.9,-63.,-60.3,2.95,2);glow(106.6,108.2,-77.8,-74.2,2.95,2)
def down(a,n,z,k=1):p=J.p((a,n,0));B.lathe('white',p[0],p[1],[(.095,z),(.095,z-.012),(.07,z-.012)],16);B.lathe('lamp',p[0],p[1],[(.07,z-.006),(0,z-.007)],16);LAMPS.append((*J.p((a,n,z-.30)),k))
for a,n in((111.6,-64.8),(112.6,-65.6),(109.9,-66.6),(110.3,-67.8),(121.3,-65.4),(123.3,-65.4),(122.3,-67.6),(121.3,-69.8),(123.3,-69.8),(122.3,-72.),(121.3,-74.2),(123.3,-74.2),(110.4,-77.2),(113.,-77.2),(115.6,-77.2),(118.2,-77.2),(120.9,-76.8),(124.,-76.3),(109.9,-79.),(114.2,-79.),(118.2,-79.),(116.,-64.2) if 0 else(125.5,-76.)):
    if FREE.contains(Point(J.p((a,n,0))[:2])):down(a,n,HM12,2 if int(a+abs(n))%5<3 else 1)
for a,n in((121.,-57.),(124.6,-56.6),(107.6,-81.),(107.,-86.6),(117.6,-58.8)):
    if FREE.contains(Point(J.p((a,n,0))[:2])):down(a,n,2.95)
# ---------- 매표소: 초록 띠, 유리 앞면, 안쪽(추정)
NB,NA=-48.9,-28.8;L=(NA-NB)/2;F=FJ(115.2,(NA+NB)/2,'x');fx=lambda n:n-(NA+NB)/2;sg=1 if F.p((1,0,0))@np.array([*J.ey[:2],0])>F.p((0,0,0))@np.array([*J.ey[:2],0]) else -1;X=lambda n:sg*fx(n)
F.box('jgreen',-L,L,-.55,.1,2.72,3.72,'xXyz',res=.14);
for n,k,w in((-31.4,'tic',2.9),(-37.2,'hours',0),(-43.4,'tic',2.9)):
    if w:F.box('white',X(n)-w/2-.05,X(n)+w/2+.05,-.66,-.55,2.86,3.36,'xXyzZ');tx(F,X(n),2.90,w,.42,k,.665);[LAMPS.append((*F.p((X(n)+q,-.95,3.0)),2)) for q in(-.8,.8)]
F.quad('jrfloor',(-L,0,.005),(2*L,0,0),(0,3.9,0),res=.16,uvm=4.8);F.quad('panelw',(-L,3.9,0),(2*L,0,0),(0,0,2.72),res=.16);F.quad('plaster',(-L,3.9,2.715),(2*L,0,0),(0,-3.9,0),res=.18);F.quad('panelw',(-L+.01,0,0),(0,3.9,0),(0,0,2.72),res=.18);F.quad('panelw',(L-.01,3.9,0),(0,-3.9,0),(0,0,2.72),res=.18)
F.box('white',-L+.6,L-.6,2.6,3.0,0,1.02,'xXyZ',res=.12);F.box('jgreen',-L+.6,L-.6,2.585,2.6,.78,.96,'yzZ',sub=None) if 0 else F.quad('jgreen',(-L+.6,2.59,.74),(2*L-1.2,0,0),(0,0,.16),sub=(12,1));F.quad('jgreen',(-L,3.88,2.2),(2*L,0,0),(0,0,.34),sub=(12,1))
for i,x in enumerate(np.arange(-L+1.5,L-1,1.7)):F.box('mbase',x-.22,x+.22,2.75,2.8,1.1,1.45,'xXyYzZ');F.box('white',x+.68,x+.72,2.55,3.,1.02,1.6,'xXyYZ');F.quad('at9lit',(x-.35,3.87,2.24),(.7,0,0),(0,0,.26),uv=A9['n'+str(7+i%9)]) if 0 else None
for x in np.arange(-L+1.2,L,2.4):F.box('tube',x-.6,x+.6,1.45,1.55,2.66,2.71,'xXyz');LAMPS+=[(*F.p((x-.3,1.5,2.6)),3),(*F.p((x+.3,1.5,2.6)),3)]
F.box('msteel',-L,L,-.04,.05,2.60,2.72,'yz');F.box('msteel',-L,L,-.04,.05,0,.09,'yZ')
DO=((-30.6,-32.4),(-42.6,-44.4))
def glz(x0,x1):
    m=max(1,int(round((x1-x0)/1.55)))
    for i in range(m+1):x=x0+(x1-x0)*i/m;F.box('msteel',x-.03,x+.03,-.04,.05,.09,2.6,'xXy')
    F.quad('kglasst',(x0,0,.09),(x1-x0,0,0),(0,0,2.51));F.quad('jgreen',(x0,-.006,.98),(x1-x0,0,0),(0,0,.10),sub=(max(1,int(x1-x0)),1))
ct=sorted([-L,L]+[X(n) for d in DO for n in d])
for i,(x0,x1) in enumerate(zip(ct,ct[1:])):
    if i%2:                                                                            # 여닫이 유리문
        for q in np.linspace(x0,x1,3):F.box('msteel',q-.05,q+.05,-.05,.06,0,2.6,'xXy')
        F.quad('kglasst',(x0,.0,.1),(x1-x0,0,0),(0,0,2.5));[F.box('steel',(x0+x1)/2+s*.12-.015,(x0+x1)/2+s*.12+.015,-.10,-.06,.85,1.45,'xXyYzZ') for s in(-1,1)];F.box('msteel',x0,x1,-.05,.06,2.1,2.2,'yz');[F.quad('jgreen',(x0+.1+s*(x1-x0)/2,-.008,1.2),((x1-x0)/2-.2,0,0),(0,0,.10)) for s in(0,1)]
    else:glz(x0,x1)
for n in(-34.1,-41.4,-46.6):J.box('white',115.0,115.5,n-.24,n+.24,0,2.72,'xyY',res=.12)
tx(F,X(-37.75),1.98,1.7,.53,'hours',.012,False);[F.quad('at9',(X(n)-.32,-.012,1.0),(.64,0,0),(0,0,.95),uv=A9[k]) for n,k in((-33.3,'note'),(-41.9,'noti'),(-45.6,'note'))];[F.quad('at9lit',(X(n)-w/2,-.014,.75),(w,0,0),(0,0,1.35),uv=A9[k],sub=(3,3)) for n,k,w in((-47.7,'a3',1.5),(-29.6,'a4',1.2))]
for i,(a,n,t) in enumerate(((114.25,-35.0,30),(113.95,-36.3,12),(113.9,-37.7,0),(113.9,-39.05,0),(114.0,-40.4,-10))):   # 책자 꽂이 다섯: 기운 앞면
    f=J.d((-np.cos(np.radians(t)),np.sin(np.radians(t)),0))[:2];Q=PR.Fr(B,J.p((a,n,0))[:2],f,0.);w=.62;y0,y1=-.06,.24;H12=1.42
    Q.box('white',-w,w,y0-.03,y1+.12,0,.28,'xXyYZ',res=.1);Q.quad('at12',(-w+.02,y0,.28),(2*w-.04,0,0),(0,y1-y0,H12-.28),uv=A12['rack'],sub=(4,4));Q.quad('mbase',(w,y1+.12,.0),(-2*w,0,0),(0,0,H12),sub=(3,3));Q.quad('white',(-w,y1,H12),(2*w,0,0),(0,.12,0))
    for s in(-1,1):V=[Q.p((s*w,y0-.03,.28)),Q.p((s*w,y1+.12,.28)),Q.p((s*w,y1+.12,H12)),Q.p((s*w,y1,H12))];B.addfix('blackm',np.array(V),np.tile(Q.d((s,0,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3],[2,1,0],[3,2,0]])
    c=[Q.p((x,y,0))[:2] for x,y in((-w,y0-.03),(w,y0-.03),(w,y1+.12),(-w,y1+.12))];[solidq(c[i],c[(i+1)%4],0,1.5) for i in range(4)];SOLID3.append(np.array(c))
for n in(-34.55,-40.95):solidq(J.p((113.7,n,0))[:2],J.p((115.2,n,0))[:2],0,1.5);solidq(J.p((115.2,n,0))[:2],J.p((113.7,n,0))[:2],0,1.5)   # 꽂이와 유리 사이의 좁은 틈은 막는다
SOLID3.append(np.array([J.p((a,n,0))[:2] for a,n in((114.3,-34.55),(115.2,-34.55),(115.2,-40.95),(114.1,-40.95))]))
F=FJ(90.7,-45.95,'y');F.quad('j10wall',(-.52,0,0),(1.04,0,0),(0,0,3.35),res=.12,uvm=2.);solidq(F.p((-.52,0,0))[:2],F.p((.52,0,0))[:2],0,2.4);solidq(F.p((.52,0,0))[:2],F.p((-.52,0,0))[:2],0,2.4)   # 9차와 10차가 만나는 턱의 빈 곳
# 매표소 북쪽: 안내판 벽
for n,k,w in((-21.6,'map',1.5),(-23.5,'noti',1.4),(-25.3,'yel',1.0)):jw(116.3,n,'x',0,.75,w,1.45,k,'at9lit' if k=='yel' else 'at9',sub=(3,3))
vseam(-27.3,-20.1,116.3,'x',.9) if 0 else None;ew(116.3,-26.7,'x',0,1.5,.62,.15,'men')
# ---------- 서쪽 벽: 승차권 판매기, 노선도
def machines(n0,n1,a=103.,fl=True):
    F=FJ(a,(n0+n1)/2,'X');L=(n1-n0)/2;F.box('white',-L,L,-.36,0,.72,.80,'xXyzZ',res=.12);F.quad('panelw',(-L,-.10,.12),(2*L,0,0),(0,0,.60),res=.12);F.quad('white',(-L,-.02,.80),(2*L,0,0),(0,0,1.02),res=.12)
    F.box('white',-L,L,-.34,0,2.52,2.98,'xXyzZ',res=.12);F.quad('mrefl',(-L+.05,-.02,2.50),(2*L-.1,0,0),(0,.0,.01));m=max(1,int(round(2*L/3.2)))
    for i in range(m):
        w=2*L/m;x=-L+w*i;tx(F,x+w/2,1.86,w-.06,.60,'route',.026);tx(F,x+w/2,2.56,min(2.6,w-.3),.30 if 0 else .27,('marus','jrce')[i%2] if 0 else 'marus',.345) if i%2==0 else F.quad('at9lit',(x+.2,-.345,2.57),(1.8,0,0),(0,0,.30),uv=A9['west'],sub=(3,1))
        F.quad('at12lit',(x+.10,-.16,.84),(w-.2,0,0),(0,.12,.94),uv=A12['mach2'],sub=(5,3));LAMPS.extend([(*F.p((x+w*q,-.42,2.46)),2) for q in(.25,.75)])
    F.box('tube',-L+.1,L-.1,-.30,-.26,2.49,2.52,'xXyYz')
machines(-38.9,-27.2);machines(-64.2,-57.6);machines(-72.2,-66.6,101.9)
for n,k,w in((-24.2,'noti',1.4),):jw(103,n,'X',0,.75,w,1.5,k,'at9lit',sub=(4,3))
J.box('white',102.9,103.45,-39.75,-39.0,0,3.6,'Xy',res=.12) if 0 else None
# ---------- 안내소: 짙은 간판 띠, 닫힌 창구, 검은 바닥의 지도와 현금 인출기
F=FJ(105.4,-44.,'X');s2=1 if F.p((1,0,0))@np.array([*J.ey[:2],0])>F.p((0,0,0))@np.array([*J.ey[:2],0]) else -1;Y_=lambda n:s2*(n+44.)
lo,hi=sorted((Y_(-39.8),Y_(-48.9)));F.box('eslate',lo,hi,-.25,.05,2.72,3.32,'xXyYzZ',res=.12);tx(F,(lo+hi)/2-.6,2.77,3.9,.50,'info',.255);[LAMPS.append((*F.p((x,-.6,2.8)),2)) for x in(-2.,0,2.)]
F.box('white',min(Y_(-39.8),Y_(-40.7)),max(Y_(-39.8),Y_(-40.7)),-.05,.05,0,3.6,'xXy',res=.12);F.quad('at9',(Y_(-40.25)-.3,-.055,1.2),(.6,0,0),(0,0,.8),uv=A9['note'])
x0,x1=sorted((Y_(-40.7),Y_(-43.2)));F.quad('eshutc',(x0,-.004,1.02),(x1-x0,0,0),(0,0,1.7),res=.10,uvm=1.92);F.box('ebeige',x0-.05,x1+.05,-.38,0,.0,1.0,'xXyz',res=.1);F.box('white',x0-.08,x1+.08,-.44,0,1.,1.05,'xXyzZ',res=.1);F.quad('at9',((x0+x1)/2-.5,-.012,1.6),(.42,0,0),(0,0,.55),uv=A9['noti']);F.quad('at9',((x0+x1)/2+.15,-.012,1.6),(.42,0,0),(0,0,.55),uv=A9['note'])
p=[F.p((x,y,0))[:2] for x,y in((x0-.05,0),(x0-.05,-.40),(x1+.05,-.40),(x1+.05,0))];[solidq(p[i],p[i+1],0,2.) for i in range(3)];SOLID3.append(np.array(p))
F=FJ(103.,-45.7,'X');F.quad('panelw',(-2.5,-.015,.12),(5.,0,0),(0,0,3.4),res=.12);F.box('jgreen',-2.45,2.45,-.08,-.015,2.28,2.6,'xXyzZ',res=.12);F.quad('at9lit',(-1.0,-.085,2.31),(2.,0,0),(0,0,.26),uv=A9['menu']) if 0 else None
F.quad('at9lit',(-2.2,-.03,.7),(1.05,0,0),(0,0,1.5),uv=A9['yel'],sub=(2,3));tx(F,-.05,.7,2.4,1.5,'plan',.03);F.quad('at9lit',(1.35,-.03,.7),(.95,0,0),(0,0,1.5),uv=A9['noti'],sub=(2,3))
f_=J.d((.62,.78,0))[:2]
for i,k in enumerate(('atm_blue','atm_blue','atm_red')):pl(k,J.p((103.75+i*.76,-46.75-i*.60,0))[:2],f_)
jw(105.9,-51.3,'X',0,.75,3.4,1.5,'a0','at9lit',sub=(5,3));jw(104.4,-54.4,'y',0,.8,2.0,1.4,'map')
jw(118.55,-56.4,'y',.2,.75,1.0,1.35,'yel','at9lit');J.box('eslate',119.2,119.54,-56.44,-56.0,0,2.95,'Xy',res=.12)
# ---------- 기둥: 화면이 달린 북쪽 기둥 둘
def screen(a,n,f,w=1.1):F=FJ(a,n,f);F.box('blackm',-w/2-.08,w/2+.08,-.06,0,.18,2.3,'xXyzZ',res=.12);F.quad('at10lit',(-w/2,-.065,.45),(w,0,0),(0,0,1.72),uv=A10['night'],sub=(3,4));LAMPS.append((*F.p((0,-.3,1.4)),2))
screen(105.35,-17.2,'y',1.5);screen(105.35,-15.6,'Y',1.5);screen(106.5,-16.4,'X',1.1);screen(104.2,-16.4,'x',1.1);screen(103.85,-2.4,'y',1.6);screen(105.35,-1.2,'X',1.3)
screen(105.15,-24.2,'Y',1.1);jw(106.,-25.1,'X',0,1.0,.8,1.1,'note');jw(104.3,-25.1,'x',0,.9,1.1,1.2,'map')
# ---------- 북쪽 가게와 문 너머의 계단
F=FJ(118.5,-14.66,'y');F.quad('ewood',(-2.75,-.015,.1),(5.5,0,0),(0,0,2.35),res=.10,uvm=1.6);F.box('jgreen',-2.75,2.75,-.24,0,2.45,2.80,'xXyzZ',res=.12);F.quad('at9lit',(-1.6,-.245,2.49),(3.1,0,0),(0,0,.27),uv=A9['shop'],sub=(4,1));F.box('blackm',-.8,.8,-.05,-.015,1.2,2.1,'xXyzZ');[F.quad('at9lit',(x,-.055,1.26),(.68,0,0),(0,0,.76),uv=A9[k],sub=(2,2)) for x,k in((-.74,'red'),(.06,'a2'))]
F=FJ(115.72,-11.8,'x');F.quad('ewood',(-2.75,-.015,.1),(5.5,0,0),(0,0,2.35),res=.10,uvm=1.6);F.box('jgreen',-2.8,2.8,-.24,0,2.45,2.80,'xXyzZ',res=.12);F.quad('at9lit',(-2.6,-.245,2.49),(5.2,0,0),(0,0,.27),uv=A9['shop'],sub=(6,1));F.quad('shutterw',(-1.9,-.02,.1),(3.8,0,0),(0,0,2.2),res=.12,uvm=1.92)
for n in(-17.98,-19.5):J.box('msteel',121.36,121.62,n-.09,n+.09,0,2.55,'xXyY',res=.12)
J.box('msteel',121.36,121.62,-19.6,-17.9,2.4,2.56,'xXz',res=.12);J.box('msteel',121.6,123.5,-17.93,-17.905,.05,2.3,'y',res=.12);PP.place(B,'exit_sign',*J.p((118.8,-18.85,0))[:2],PP.facing(*JD['x']),2.62) if 0 else None
F=FJ(121.36,-18.75,'x');F.box('white',-.17,.17,-.10,-.02,2.60,2.90,'xXyzZ');F.quad('at12lit',(-.155,-.104,2.615),(.31,0,0),(0,0,.27),uv=A12['exit']);LAMPS.append((*F.p((0,-.4,2.8)),2))
jw(121.4,-17.15,'x',0,.7,1.0,1.4,'a6','at9');ew(120.7,-19.6,'Y',0,1.3,.62,.15,'men');jw(120.7,-19.6,'Y',0,.7,.5,.5,'note');jk(118.1,-20.,'Y',0,.6,1.9,1.6,'mint');ew(126.4,-17.,'x',0,1.7,.7,.17,'men')
up(122.9,126.3,-19.6,-1,14,12,1.5);up(119.65,122.55,-53.5,1,14,12,1.5);up(120.65,123.85,-78.3,-1,12,12,1.4,mat='ebrick')
F=FJ(121.1,-53.52,'y');F.box('yellowm',-1.45,1.45,-1.0,-.4,0,.006,'Z')
# ---------- 돌바닥 홀: 둥근 진열창
wp=[J.p((*p,0))[:2] for p in WIN];ln=LineString(wp[1:-1]);m=24;pts=[np.array(ln.interpolate(ln.length*i/m).coords[0]) for i in range(m+1)];ic=J.p((114,-72,0))[:2]
kk=('win0','win1')
for i in range(m):
    p,q=pts[i],pts[i+1];e=q-p;n_=np.array([e[1],-e[0]])/np.hypot(*e);out=n_ if n_@(ic-p)<0 else -n_;P,Q_=(p,q) if (e[1]*out[0]-e[0]*out[1])>0 else (q,p);u=A12[kk[0 if i<m//2 else 1]];j=i%(m//2);t0=j/(m/2);t1=t0+2/m
    if P is q:pass
    fl=P is p;U=(u[0]+(u[2]-u[0])*(t0 if fl else 1-t1),u[1],u[0]+(u[2]-u[0])*(t1 if fl else 1-t0),u[3])
    B.quad('at12win',(*P,.22),(*(Q_-P),0),(0,0,2.18),uv=U,sub=(1,5));B.quad('mbase',(*(P+out*.03),0),(*(Q_-P),0),(0,0,.22),.12);B.quad('ebeige',(*P,2.40),(*(Q_-P),0),(0,0,HM12-2.40),.12)
    if i%4==0:B.tube('msteel',[(*(p+out*.01),.2),(*(p+out*.01),2.42)],.012,6);LAMPS.append((*(p+out*.35),2.3,2))
F,_=seg((110.6,-75.15),(109.0,-74.9));F.quad('at9',(-.45,-.02,.75),(.8,0,0),(0,0,1.25),uv=A9['a6'],sub=(2,3))
F,Lw=seg(WIN[-2],WIN[-1]) if 0 else(None,0)
# 벽돌 기둥, 포스터 벽, 나무 매대
for f,a,n in(('x',109.4,-64.9),('y',110.15,-65.7)):F=FJ(a,n,f);F.quad('mbase',(-.42,-.012,1.72),(.84,0,0),(0,0,.10))
F=FJ(113.5,-65.15,'x');[F.quad('at9lit',(x,-.02,.95),(.72,0,0),(0,0,1.05),uv=A9[k],sub=(2,2)) for x,k in((-.85,'red'),(.12,'a6'))]
F=FJ(115.,-64.,'Y');F.box('ewood',-1.45,1.45,-.75,0,0,2.42,'xXyZ',res=.10,uvm=1.6);F.quad('at12lit',(-.75,-.756,.95),(1.95,0,0),(0,0,1.2),uv=A12['kio'],sub=(3,3));F.box('white',-.8,1.25,-.95,-.75,.86,.93,'xXyzZ',res=.1);F.quad('at9lit',(-.75,-.757,.2),(1.95,0,0),(0,0,.6),uv=A9['menu'],sub=(3,2));F.quad('blackm',(-1.33,-.756,.08),(.45,0,0),(0,0,2.),sub=(2,3)) if 0 else F.box('mbase',-1.32,-.86,-.757,-.75,.05,2.1,'y',res=.12)
p=[F.p((x,y,0))[:2] for x,y in((-1.45,0),(-1.45,-.95),(1.45,-.95),(1.45,0))];[solidq(p[i],p[i+1],0,2.4) for i in range(3)];SOLID3.append(np.array(p))
J.box('j10wall',116.6,117.5,-64.0,-63.3,0,HM12 if 0 else 2.95,'xXyY',res=.12);p=[J.p((a,n,0))[:2] for a,n in((116.6,-64.),(116.6,-63.3),(117.5,-63.3),(117.5,-64.))];[solidq(p[i],p[i+1],0,2.4) for i in range(3)];SOLID3.append(np.array(p));ew(117.05,-63.3,'Y',0,.75,.22,1.3,'wel') if 0 else jk(117.05,-63.3,'Y',0,.6,.22,1.7,'stripe',fr=None)
jk(118.9,-64.,'Y',0,.85,1.3,1.5,'food',True,sub=(3,3))
# 동쪽 긴 덧문과 장식 줄
F=FJ(126.38,-60.95,'x');L=4.05
for i in range(3):F.quad('eshutc',(-L+i*2*L/3+.02,-.03,.10),(2*L/3-.04,0,0),(0,0,2.18),res=.10,uvm=1.92)
F.box('mbase',-L,L,-.06,0,0,.10,'xXyZ');F.box('ebeige',-L,L,-.30,0,2.30,2.95,'xXyz',res=.12)
R12=np.random.default_rng(3)
for i in range(1100):                                                                   # 은빛 술 장식과 작은 전구
    x=R12.uniform(-L,L);z=2.32+.10*np.sin(x*2.1)+R12.normal(0,.07);y=-.34-R12.uniform(0,.12);a_=R12.uniform(0,6.28);l=R12.uniform(.05,.15);d=np.array([np.cos(a_)*l,R12.uniform(-.05,.05),np.sin(a_)*l]);B.tube(('leaf','msteel','mbase')[i%3],[F.p((x,y,z)),F.p(np.array([x,y,z])+d)],.007,4)
    if i%5==0:F.box('lamp',x-.010,x+.010,y-.03,y-.01,z-.01,z+.01,'xXyzZ')
LAMPS+=[(*F.p((x,-.6,2.25)),2) for x in(-3,-1,1,3)]
F=FJ(125.5,-53.5,'y');F.box('blackm',-.36,.36,-.07,0,.95,2.0,'xXyzZ');tx(F,0,.98,.66,.98,'scr',.075)
F=FJ(123.7,-53.5,'y');[F.box('ewood',-.85,.85,-.05,-.02,z,z+.05,'yzZ') for z in np.arange(.2,2.4,.11)];F.box('msteel',-.9,.9,-.06,0,2.42,2.6,'xXyzZ');down(123.7,-54.3,2.95,2)
# 로커 복도와 남쪽 승강기
glock(-73.6,-66.4,120.2,'X');J.box('yellowm',120.2,120.62,-66.3,-65.6,0,2.05,'XyYZ',res=.12);jw(124.5,-67.4,'x',0,1.0,1.5,.8,'west' if 0 else 'fare');jw(124.5,-70.6,'x',0,.95,.8,1.1,'note');jw(124.5,-72.6,'x',0,.95,1.2,1.2,'a4','at9lit')
J.box('orange',120.6,123.9,-78.42,-78.28,2.2,HM12,'Yz',res=.12)
for a in(112.4,115.2,118.):F=FJ(a,-80.1,'Y');F.box('msteel',-1.02,1.02,-.05,0,0,2.24,'xXyZ',res=.12);tx(F,0,.02,1.76,2.14,'elev',.055,False);F.box('blackm',1.12,1.24,-.03,0,1.0,1.35,'xXyzZ');F.quad('at9lit',(-.95,-.02,2.28),(1.9,0,0),(0,0,.30),uv=A9['a5'],sub=(3,1));down(a,-79.3,HM12,2)
F,L=seg((110.6,-75.15),(113.4,-77.0));L=L/2-.06;F.quad('eshut',(-L,-.03,.36),(2*L,0,0),(0,0,2.1),res=.10,uvm=1.92);F.quad('blackm',(-L,-.032,.06),(2*L,0,0),(0,0,.36),sub=(6,1));e_=1 if F.ex[:2]@J.ex[:2]>0 else -1;F.box('epink',min(-e_*L,-e_*(L+.1)),max(-e_*L,-e_*(L+.1)),-.08,0,0,2.5,'xXyZ',res=.12);F=FJ(113.75,-77.,'y');F.box('white',-.36,.36,-.06,0,0,2.5,'xXyZ',res=.12);tx(F,0,.35,.68,2.1,'wel',.065);F=FJ(114.1,-76.45,'X');tx(F,0,.35,.68,2.1,'wel',.02) if 0 else None;F,_=seg((114.1,-77.),(120.2,-75.8));F.box('steel',-2.5,-1.1,-.04,0,.9,2.0,'xXyzZ');F.quad('at9',(-2.46,-.045,.94),(1.32,0,0),(0,0,1.02),uv=A9['noti'],sub=(2,2));F.quad('at9lit',(.6,-.02,.8),(1.7,0,0),(0,0,1.2),uv=A9['a4'],sub=(3,3))
jk(109.2,-79.,'x',0,.7,1.0,1.4,'food',True) if 0 else None;F,_=seg((108.5,-81.6),(109.9,-80.1));F.quad('at10lit',(-.55,-.02,.65),(1.1,0,0),(0,0,1.5),uv=A10['food'],sub=(3,3))
F=FJ(126.3,-76.05,'x');F.box('blackm',-.9,.9,-.06,0,1.0,2.0,'xXyzZ');tx(F,0,1.04,1.7,.92,'scr',.065);jw(125.4,-73.8,'y',0,.9,.9,1.3,'a6')
# 중앙 동쪽 개찰구 건너편의 벽
F,L_=seg((106.9,-91.6),(108.5,-81.6));L=L_/2
for x0,x1 in((-L+.4,-1.3),(-1.0,2.5)):F.quad('jcream',(x0,-.03,0),(x1-x0,0,0),(0,0,2.45),res=.12,uvm=1.92)
for x in(-L+.3,-1.15,2.6):F.box('steel',x-.1,x+.1,-.06,0,0,2.45,'xXy',res=.12);F.quad('at9',(x-.08,-.065,1.5),(.16,0,0),(0,0,.4),uv=A9['note'])
F.box('panelw',-L+.2,L-.2,-.22,0,2.45,2.95,'yz',res=.14);F.box('jdoor',3.3,4.3,-.03,0,0,2.1,'xXyZ',res=.12);jw(105.5,-91.72,'Y',0,.75,1.7,1.45,'a1','at9lit',sub=(4,3))
# 남쪽 네모 기둥과 벽
pl9('vending_white',100.4,-73.3,'y');pl9('vending_red',99.1,-73.35,'y')
J.box('dred',102.72,103.5,-75.46,-75.4,.1,1.5,'xXyZ',res=.12);jk(103.6,-73.8,'Y',0,.8,1.0,1.3,'night');jk(104.5,-74.6,'X',0,.9,.8,1.2,'guide');jw(99.25,-75.3,'Y',0,.8,1.4,1.3,'map');jw(100.1,-76.1,'X',0,.8,1.3,1.3,'fare');jw(98.4,-76.1,'x',0,.8,1.2,1.2,'noti')
pl9('vending_white',96.6,-72.7,'X') if 0 else None;jw(102.2,-69.,'y',0,.8,1.0,1.4,'a5','at9lit') if 0 else None
F,_=seg((95.8,-73.6),(95.6,-77.1));F.box('blackm',-.55,.55,-.3,0,.9,1.8,'xXyzZ');F.quad('at9lit',(-.45,-.305,1.0),(.9,0,0),(0,0,.7),uv=A9['menu']);F.box('white',-.65,.65,-.28,0,0,.9,'xXyZ',res=.12)
# ---------- 매달린 안내판
hang(112.5,-37.3,4.7,2.86,.48,west=[('e_kb',.55),('e_tk',.45)],east='e_marus',axis='a',top=3.95,at='at12lit');hang(107.6,-37.3,4.9,2.86,.48,west=[('e_kb',.5),('e_ml',.5)],east='e_jrce',axis='a',top=3.95,at='at12lit')
hang(109.4,-58.2,10.4,2.56,.46,west=[('e_jrce',.6),('e_marus',.4)],east='e_dirn',axis='a',top=3.2,at='at12lit')
hang(111.6,-17.6,8.2,2.66,.48,west=[('e1',.5),('kabuki',.25),('west',.25)],east=[('west',.5),('out',.5)],axis='a',top=3.95)
hang(106.4,-70.6,3.6,2.25,.36,west=[('e_jrce',1.)],east=[('e_dirn',1.)],axis='a',top=2.95,at='at12lit') if 0 else hk(104.6,-78.2,3.0,2.25,.40,west=[('nums',.6),('ce2',.4)],east=[('ce2',.4),('nums',.6)],axis='a',top=2.95)
for a,n in((110.,-31.),(112.6,-46.6),(107.2,-64.2)):p=J.p((a,n,0));h=hv(a) if n>-58 else 2.95;B.tube('white',[(p[0],p[1],h),(p[0],p[1],h-.30)],.018,8) if n>-58 else None;z=h-.30 if n>-58 else h;B.lathe('white',p[0],p[1],[(.07,z),(.075,z-.05),(.07,z-.10)],18);B.lathe('gloss2',p[0],p[1],[(.065,z-.10),(.05,z-.15),(.001,z-.165)],18)
# ---------- 점자블록
for P in([(113.2,-4.6),(113.2,-16.),(113.3,-60.),(106.3,-60.),(106.3,-80.4)],[(104.2,-88.3),(105.7,-88.3),(106.3,-80.4)],[(103.8,-33.5),(113.3,-33.5)],[(106.4,-41.5),(113.3,-41.5)],[(102.6,-70.2),(106.3,-70.2)],[(113.3,-60.),(121.2,-60.1),(121.2,-54.6)],[(113.2,-16.),(118.6,-16.),(119.6,-18.75),(124.4,-18.75)]):jtac(P)
for a,n in((113.2,-16),(113.3,-33.5),(113.3,-41.5),(113.3,-60),(106.3,-60),(106.3,-70.2),(106.3,-80.4),(121.2,-60.1)):J.box('bdots',a-.3,a+.3,n-.3,n+.3,.0,.011,'xXyYZ',uvm=.3)
# ---------- 마무리: 네 구역을 한 외곽으로
UO=max(polys(unary_union([UO11.buffer(.03,join_style=2),FREE.buffer(.03,join_style=2)]).buffer(-.03,join_style=2)),key=lambda q:q.area);FO12=FO;FO=orient(UO);X1=X1S
OUT3=np.array(FO.exterior.coords);SOLID3=[s for s in SOLID3 if not any(np.array_equal(s,r) for r in RG11)]+[np.array(r.coords) for r in FO.interiors]
print('동쪽 콘코스 넓이',round(FREE.area),'구역',len(ZN),'걷는 곳 조각',len(polys(REG.difference(MU))),'구멍',len(FO.interiors))
