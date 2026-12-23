# JR 북쪽 통로(지하 1층): 서쪽 개찰구 안쪽에서 동쪽 개찰구와 그 바깥 홀까지. 동서 자유통로가 열리기 전의 모습(2016-12)
# 북쪽 벽은 실내지도, 나머지는 사진 일곱 곳의 방위와 내려본 각도로 계산(오차 약 0.7m, 먼 곳 1.5m). 계단 위와 남쪽 끝은 추정
from tex9 import A9
from shapely.ops import substring
J=PR.Fr(B,(-66.,202.5),(.12099,-.99265),0.)                                         # J 좌표: a 동쪽(통로 방향), n 북쪽 벽에서 북으로(남쪽이 음수)
jp=lambda *P:Polygon([J.p((a,n,0))[:2] for a,n in P]).buffer(0)
jb=lambda a0,a1,n0,n1:jp((a0,n0),(a1,n0),(a1,n1),(a0,n1))
EASTX=Polygon([(X1,0),(200,0),(200,400),(X1,400)])
def uz(L):return unary_union(L).buffer(.01,join_style=2).buffer(-.01,join_style=2)
CE={43.6:-26.4,30.2:-20.2}                                                          # 복도의 남쪽 끝(추정)
FEET={43.6:(-17.16,181.08,1.75,(.08,-.9968)),30.2:(-31.45,185.7,1.50,(0.,-1.))}     # 9·10번선, 11·12번선 계단의 발치: 승강장 구역 z_jrp15의 N4, N3에 맞춤(가운데, 반폭, 오르는 방향)
def foot(k,a0,a1,m=0.):
    """발치에서 오르는 쪽으로 a0~a1인 네모"""
    x,y,w,d=FEET[k];d=np.array(d);e=np.array([-d[1],d[0]]);o=np.array([x,y]);return Polygon([o+d*a+e*b for a,b in((a0,-w+m),(a1,-w+m),(a1,w-m),(a0,w-m))])
C10,C12=(43.6,48.2),(30.2,34.8)                                                     # 9·10번선, 11·12번선 계단으로 가는 복도
S13=jp((7.4,-15.4),(11.9,-17.8),(11.9,-18.6),(15.6,-18.6),(15.6,-18.2),(19.1,-15.4))
REG=uz([jb(0,93,-15.5,-.3),S13]+[jb(*c,CE[c[0]],-15.4) for c in(C10,C12)]+[foot(k,-1.2,0) for k in FEET]+[jb(65.6,92.6,-30.1,-15.4),jb(64.8,90.2,-46,-30),jb(90.1,103,-28,-23.6),jb(92.5,103,-23,-.4),jb(102.9,107,-12.5,-.4),jb(106.9,116,-9,-.4),jb(97.7,102.3,-.5,4),jb(105.4,113.1,-.5,4.8),jb(115.9,126.4,-7.4,-1.9),jb(90.1,92.3,-.4,6)]).intersection(EASTX)
MASS=dict(booth=jp((2.8,-4.2),(9.7,-4.9),(12.05,-4.9),(12.05,.4),(2.8,.4)),clad13=jb(16.55,18.6,-1.7,0),kiosk=jb(18.6,26,-1.2,0),shops=jb(26,34,-.75,0),store=jb(72.3,82,-4.7,0),mach=jb(82,85.1,-1.9,0),pan=jb(85.1,90.1,-3.05,0),
 count=jb(92.4,94.6,-3.4,0),rack=jb(94.6,97.7,-2.3,0),pa=jb(60.2,62.3,-12.9,-11.2),pb=jb(70.9,72.8,-12.9,-10.8),pc=jb(77.8,80.3,-13.2,-11.15),pd=jb(85.8,88.2,-13.3,-11.1),lit=jb(92.9,94.1,-12.9,-11.7),
 l1=jb(70.9,76.2,-21.6,-17),p4=jb(83.4,86,-21.6,-17.4),l2=jb(73.4,78.2,-33.5,-29.9),l3=jb(64.7,67.4,-33,-29.8),p5=jb(79.9,82.3,-31.7,-28.4),p6=jb(80,84.3,-41.6,-38.3),ne=jb(102.35,105.35,-2.4,.2),ne2=jb(113.05,115,-1.9,1.2),wblk=jb(90.2,92.6,-23.65,-19.4))
MU=unary_union(list(MASS.values()));FREE=REG.difference(MU).buffer(-.004,join_style=2).buffer(.004,join_style=2);FREE=max(polys(FREE),key=lambda q:q.area)
# ---------- 천장 높이 구역
ZN=[];_rest=REG
def zn(g,h,mat,uvm,out=None):
    global _rest
    q=unary_union(polys(g.intersection(_rest)));_rest=_rest.difference(g)
    if not q.is_empty:ZN.append((q,h,mat,uvm))
for c in(C10,C12):zn(jb(*c,-28,-15.5),4.25,'jdeck',1.6)
zn(jb(0,30,-19,-15.5),3.85,'jsheet',3.)
zn(jb(0,46,-15.5,-13.3),3.85,'jsheet',3.);zn(jb(0,46,-2.6,0),3.85,'jsheet',3.);zn(jb(0,46,-13.3,-2.6),3.86,'jpanel',2.4)
zn(jb(90.1,92.3,-.4,7),2.5,'jpanel',2.4);zn(jb(90.3,95,-19.4,0),2.75,'jrceil',3.)
zn(jb(46,90.3,-11.1,0),3.5,'jpanel',2.4);zn(jb(46,90.4,-21.5,-11.1),2.8,'jpanel',2.4)
zn(jb(65,90.4,-30,-21.5),3.35,'jslat',1.8);zn(jb(64,79,-47,-30),2.8,'jpanel',2.4);zn(jb(79,90.4,-47,-30),3.35,'jslat',1.8);zn(jb(90,103.1,-29,-23.5),2.8,'jpanel',2.4)
zn(jb(97,114,-.4,6),2.72,'plaster',3.);zn(jb(80,130,-30,1),3.2,'jpanel',2.4)
def hz(p):
    P=Point(p)
    for g,h,_,_ in ZN:
        if g.distance(P)<.03:return h
    return 3.2
def jv(v):q=v-J.o[:2];return np.c_[q@J.ex[:2],-(q@J.ey[:2])]
def flat(g,z,up,mat,uvm,res,col=False):
    for q in polys(g):
        a=jv(np.array(q.exterior.coords));a0,a1,n0,n1=a[:,0].min()-.02,a[:,0].max()+.02,-a[:,1].max()-.02,-a[:,1].min()+.02
        na,nn_=max(1,int(np.ceil((a1-a0)/26))),max(1,int(np.ceil((n1-n0)/26)))
        for i in range(na):
            for j in range(nn_):
                b=(a0+(a1-a0)*i/na,a0+(a1-a0)*(i+1)/na,n0+(n1-n0)*j/nn_,n0+(n1-n0)*(j+1)/nn_);s=q.intersection(jb(*b))
                if s.area<.01:continue
                ch=B.plane_chart(J.p((b[0],b[2] if up else b[3],z)),J.d((b[1]-b[0],0,0)),J.d((0,(b[3]-b[2])*(1 if up else -1),0)),res)
                for t in polys(s):
                    v,f=tri(t);k=jv(v);u=(k[:,0]-b[0])/(b[1]-b[0]);w=(-k[:,1]-b[2])/(b[3]-b[2]);w=w if up else 1-w
                    B.addfix(mat,np.c_[v,np.full(len(v),z)],np.tile([0,0,1. if up else -1.],(len(v),1)),k/uvm,f,B.cuv(ch,np.clip(u,0,1),np.clip(w,0,1)),col)
# ---------- 바닥: 흰 돌판, 서쪽의 회색 판, 동쪽 개찰구의 검은 띠
GRAY=uz([jp((8.6,-15.6),(8.7,-4.8),(11,-1.),(14.3,-.2),(17.4,-1.5),(17.7,-3.6),(17.2,-6.8),(17.9,-10),(19.4,-15.6)),jb(0,30,-28,-15.5)]).intersection(FREE)
def band(P,w):return LineString([J.p((*p,0))[:2] for p in P]).buffer(w/2,cap_style=2,join_style=2)
# 개찰구 안쪽: 1.7m 간격의 나란한 띠(통로에서 9도 기움), 바깥쪽: 굽은 띠 셋
IN_=[band([(88.1+e-.16*(n0+7.4),n0),(88.1+e-.16*(-20.6+7.4),-20.6)],.70) for e,n0 in((-7.45,-14.),(-5.75,-12.),(-4.05,-9.3),(-2.35,-5.8),(-1.,-3.2),(.72,-3.2),(2.5,-3.6))]
OUT_=[band([(a-o,n) for a,n in((95.6,-3.8-o),(97.2,-6.2),(98.1,-8.6),(98.5,-11),(98.8,-15),(98.4,-19),(97.2,-22.6))],.85) for o in(0,1.55,3.1)]
DK=uz([g.intersection(jb(80,92.0,-20.6,-3)) for g in IN_]+[g.intersection(jb(93.6,103,-22.6,-5.2)) for g in OUT_]+[band([(66,-21.5),(90,-21.5)],.5),band([(66,-30.0),(90,-30.0)],.5)]+[jb(*c,-27.3,-15.5) for c in(C10,C12)]).intersection(FREE).difference(GRAY)
flat(FREE.difference(GRAY).difference(DK),0,True,'jrfloor',4.8,.12,True);flat(GRAY,0,True,'j9gray',4.8,.12,True);flat(DK,0,True,'jrdark',4.8,.14,True)
for g,h,mt,um in ZN:flat(g.intersection(FREE),h,False,mt,um,.15)
# ---------- 벽: 걷는 곳의 둘레를 따라 세운다
edge_mat='panelw';WM=dict(booth='jclad',clad13='jclad',kiosk='shutterw',shops='panelw',store='wooddk',lit='white',room='panelw')
MOUTH=unary_union([jb(64,90.3,-46.1,-45.9),jb(12.1,16.5,-.5,.2),jb(11.95,15.55,-18.8,-18.4),jb(102.9,103.1,-23,-12.4),jb(103,107,-12.6,-12.4),jb(106.9,107.1,-12.5,-9),jb(107,115.98,-9.1,-8.9),jb(115.9,116.1,-9,-7.5)]+[foot(k,-.1,.1,.03) for k in FEET])
JOIN=[(LineString([(38.04,220.02),(43.95,220.74)]),2.60),(LineString([(30.50,218.29),(35.06,218.85)]),2.60),(LineString([(43.95,220.76),(45.69,220.97)]),2.50)]      # 마루노우치선 쪽 복도로 트인 곳과 그쪽 천장 높이
def edge(a,b,ins):
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a))
    if L<.02:return
    m=(a+b)/2;t=(b-a)/L
    if a[0]<X1+.05 and b[0]<X1+.05:return                                          # 서쪽 개찰구 쪽으로 트인 곳
    for g_,h_ in JOIN:
        if g_.distance(Point(m))<.12:
            h=hz(m+ins*.05)
            if h>h_+.02:B.quad(edge_mat,(*b,h_),(*(a-b),0),(0,0,h-h_),.12,2.)
            return
    if MOUTH.contains(Point(m)):return                                             # 계단 입구(막는 벽은 up에서)
    k=[n for n,g in MASS.items() if g.distance(Point(m))<.03];k=k[0] if k else '';mat=WM.get(k,edge_mat);n=max(1,int(np.ceil(L/11)))
    if k in('count','store','mach'):solidq(a,b,0,2.6);return
    for i in range(n):
        p,q=a+(b-a)*i/n,a+(b-a)*(i+1)/n;h=hz((p+q)/2+ins*.05);B.quad(mat,(*q,0),(*(p-q),0),(0,0,h),.12,2. if mat!='shutterw' else 1.92,collide=True);z=.12
        B.quad('mbase',(*(q+ins*.006),0),(*(p-q),0),(0,0,z),None,sub=(max(1,int(L/n/1.)),1)) if mat!='jclad' else None
FO=orient(FREE)
for ring in[FO.exterior]+list(FO.interiors):
    co=np.array(ring.coords)
    for p,q in zip(co,co[1:]):
        # 천장 높이가 바뀌는 곳에서 나눈다
        L=LineString([p,q]);cut=[0.,L.length]+[L.project(Point(w)) for g_,_ in JOIN for w in g_.coords if L.distance(Point(w))<.12]
        for g,_,_,_ in ZN:
            x=L.intersection(g.boundary)
            for c in getattr(x,'geoms',[x]):
                if not c.is_empty:cut+=[L.project(Point(w)) for w in c.coords]
        cut=sorted(set(round(c,3) for c in cut));d=(q-p)/max(L.length,1e-9);ins=np.array([-d[1],d[0]])
        for u,v in zip(cut,cut[1:]):edge(p+d*u,p+d*v,ins)
# 천장 단차의 옆면
def drop(g1,h1,g2,h2,mat='panelw'):
    if h1-h2<.05:return
    x=g1.buffer(.02).intersection(g2.boundary).intersection(FREE.buffer(.05))
    for l in getattr(x,'geoms',[x]):
        if l.geom_type!='LineString':continue
        for p,q in zip(l.coords,list(l.coords)[1:]):
            p,q=np.array(p),np.array(q);e=q-p;L=np.hypot(*e)
            if L<.15 or g1.boundary.distance(Point((p+q)/2))>.025:continue
            n=np.array([e[1],-e[0]])/L
            if not g1.contains(Point((p+q)/2+n*.06)):p,q=q,p;e=-e;n=-n
            for i in range(m:=max(1,int(np.ceil(L/11)))):B.quad(mat,(*(p+e*i/m),h2),(*(e/m),0),(0,0,h1-h2),.12,2.)
for g1,h1,_,_ in ZN:
    for g2,h2,_,_ in ZN:
        if g1 is not g2:drop(g1,h1,g2,h2)
B.quad('jsheet',(X1,205.,ZJ),(0,-17.,0),(0,0,3.87-ZJ),.12,3.) if 0 else B.quad('jsheet',(X1+.01,188.3,ZJ),(0,16.4,0),(0,0,3.87-ZJ),.12,3.)
# ---------- 도구
JD={'x':-J.ex[:2],'X':J.ex[:2],'y':-J.ey[:2],'Y':J.ey[:2]}
def jw(a,n,f,x,h0,w,h,uv,at='at9',fr='steel',th=.02,sub=(3,3)):
    F=PR.Fr(B,J.p((a,n,0))[:2],JD[f],0.);F.box(fr,x-w/2-.025,x+w/2+.025,-th,0,h0-.025,h0+h+.025,'xXyzZ') if fr else None;F.quad(at,(x-w/2,-th-.004,h0),(w,0,0),(0,0,h),uv=A9[uv],sub=sub);return F
def hang(a,n,L,z,h,west=None,east=None,axis='n',top=None,at='at9lit',fr='white',d=.09):
    A,N_=(d,L/2) if axis=='n' else (L/2,d);J.box(fr,a-A,a+A,n-N_,n+N_,z,z+h,'xXyYzZ')
    for f,u,s in((('x',west,-1),('X',east,1)) if axis=='n' else(('y',west,-1),('Y',east,1))):
        if u is None:continue
        c=(a+s*(d+.004),n) if axis=='n' else (a,n+s*(d+.004));F=PR.Fr(B,J.p((*c,0))[:2],JD[f],0.);us=u if isinstance(u,(list,tuple)) else [(u,1.)];t=-L/2+.04;W_=L-.08
        for k,fr_ in us:F.quad(at if not k.startswith('dep') else 'at9lit',(t,0,z+.03),(W_*fr_,0,0),(0,0,h-.06),uv=A9[k],sub=(max(2,int(W_*fr_/.7)),2));t+=W_*fr_
    if top:
        for q in(-.4,.4):c=(a,n+L*q) if axis=='n' else (a+L*q,n);J.box('steel',c[0]-.02,c[0]+.02,c[1]-.02,c[1]+.02,z+h,top,'xXyY')
    m=max(1,int(L/2.4))
    if at=='at9lit':
        for i in range(m):
            t=(i+.5)/m*L-L/2
            for s in(-1,1):LAMPS.append((*J.p((a+s*(d+.12),n+t,z+.1) if axis=='n' else (a+t,n+s*(d+.12),z+.1)),2))
def tubes(a,n,z,L,axis,kind=3,w=.07):
    """천장에 붙은 두 줄 형광등"""
    A,N_=(L/2,.14) if axis=='a' else (.14,L/2);J.box('white',a-A,a+A,n-N_,n+N_,z-.045,z,'xXyYz')
    for o in(-w,w):
        if axis=='a':J.box('tube',a-A+.03,a+A-.03,n+o-.02,n+o+.02,z-.085,z-.045,'xXyYz')
        else:J.box('tube',a+o-.02,a+o+.02,n-N_+.03,n+N_-.03,z-.085,z-.045,'xXyYz')
    m=max(1,int(round(L/1.24)))
    for i in range(m):t=(i+.5)/m*L-L/2;LAMPS.append((*J.p((a+t,n,z-.10) if axis=='a' else (a,n+t,z-.10)),kind))
def sq(a,n,z,s=.46,t=.46):
    J.box('white',a-s-.05,a+s+.05,n-t-.05,n+t+.05,z-.02,z,'xXyYz')
    for o in(-.27,0,.27):J.quad('tube',(a-s,n+o*t/.46+.06,z-.023),(2*s,0,0),(0,-.12,0),sub=(2,1))
    LAMPS.append((*J.p((a,n,z-.06)),4))
inside=lambda a,n,r:FREE.contains(Point(J.p((a,n,0))[:2]).buffer(r))
def pl9(name,a,n,f,z=0.):I=PP.INFO[name];pl(name,J.p((a,n,0))[:2]+JD[f]*(I['max'][1]-I['min'][1]+.02),JD[f],z)
# ---------- 등
for a in np.arange(1.4,125,2.8):
    for n in np.arange(-45,5,2.8 if a>46 else 5.6):
        if FREE.contains(Point(J.p((a,n,0))[:2])):LAMPS.append((*J.p((a,n,1.2)),9))
for a0,a1,n0,n1,z in((10.0,10.95,-15.5,-4.9,3.1),(16.05,17.0,-15.5,-1.7,3.1),(79,90.2,-40.6,-39.3,2.35)):J.box('panelw',a0,a1,n0,n1,z,hz(J.p(((a0+a1)/2,(n0+n1)/2,0))[:2])-.002,'xXyYz',res=.12)
def drape(a0,a1,n0,n1,z,sag,seed,film=False):
    """공사 중 천장을 덮은 비닐. 매단 줄 사이로 처진다"""
    R=np.random.default_rng(seed);na,nn=max(4,int((a1-a0)/.11)),max(4,int((n1-n0)/.16));A_,N_=np.meshgrid(np.linspace(a0,a1,na),np.linspace(n0,n1,nn));u=(A_-a0)/(a1-a0);v=(N_-n0)/(n1-n0)
    Z=np.zeros_like(A_)
    for _ in range(9):k=R.uniform(1.2,5.5,2)*R.choice([-1,1],2);Z+=np.sin(k[0]*A_+k[1]*N_+R.uniform(0,6.3))/9
    c=(a0+(a1-a0)*R.uniform(.1,.3),n1+.4);th=np.arctan2(N_-c[1],A_-c[0]);Z=Z*.55+(.5*np.sin(th*26+R.uniform(0,6))+.3*np.sin(th*57+1.3*Z*5)+.2*np.sin(th*91))*.45
    env=np.clip(np.minimum(np.minimum(u,1-u)*(a1-a0),np.minimum(v,1-v)*(n1-n0))/.5,0,1);Z=z-.02-env*sag*(.55+.9*Z+.25*np.abs(np.sin(A_*2.1)))
    V=np.array([J.p((a,n,q)) for a,n,q in zip(A_.ravel(),N_.ravel(),Z.ravel())]);dz=np.gradient(Z,A_[0],axis=1),np.gradient(Z,N_[:,0],axis=0);nr=np.array([J.d((x,y,-1.)) for x,y in zip(dz[0].ravel(),dz[1].ravel())]);nr/=np.linalg.norm(nr,axis=1)[:,None]
    f=[t for j in range(nn-1) for i in range(na-1) for q in[j*na+i] for t in([q,q+na,q+1],[q+1,q+na,q+na+1])];B.addfix('jfilm' if film else 'jsheet',V,nr,np.c_[A_.ravel(),N_.ravel()]/3,f)
drape(84.6,90.2,-10.9,-3.2,3.44,.08,3,True);drape(72.4,77.,-9.6,-5.2,3.44,.07,5,True);drape(11.0,16.,-15.4,-13.2,3.85,.4,7);drape(12.1,16.,-5.4,-3.1,3.85,.5,8);drape(17.05,20.5,-15.2,-3.,3.85,.35,9);drape(5.5,9.9,-15.3,-5.2,3.85,.35,10)
for a in(16.2,23.4,30.6,37.8):
    for n in(-12.4,-10.1,-7.9,-5.6,-3.5):tubes(a,n,3.85,3.72,'a',8)
for a in np.arange(48.6,90,4.8):
    for n in(-9.2,-5.6,-2.0):
        if inside(a,n,.6):sq(a,n,3.5)
for a in np.arange(48.6,90,4.8):
    for n in(-14.3,-19.4):
        if inside(a,n,.7):tubes(a,n,2.8,2.48,'a',8)
for a in np.arange(67.2,90,2.6):
    for n in(-23.6,-27.6):
        if inside(a,n,.2):tubes(a,n,3.35,2.48,'n',8)
for a in(81.2,83.8,86.4,89.0):
    for n in(-34.6,-44.):
        if inside(a,n,.2):tubes(a,n,3.35,2.48,'n',8)
for a,n in((70.4,-34),(70.4,-38.5),(76.,-37.),(66.5,-37.),(66.5,-43),(76.,-43.)):tubes(a,n,2.8,2.48,'a',8)
for a in(93.2,97.4,101.):tubes(a,-25.8,2.8,2.48,'a',8)
for a in np.arange(97.8,126,4.4):
    for n in(-5.,-9.4,-13.8,-18.6,-21.5):
        if inside(a,n,.7) and not(n<-12 and a>115):sq(a,n,3.2,.6,.4)
for a,n in((100,1.5),(107.5,2.),(111,2.)):tubes(a,n,2.72,1.24,'a',1)
for n in np.arange(-18.2,-2,2.6):                                                    # 개찰구 위 빛나는 판
    for a in(91.4,93.7):
        if inside(a,n,.2):J.box('white',a-.95,a+.95,n-1.15,n+1.15,2.70,2.75,'xXyY');J.quad('mrefl',(a-.93,n+1.13,2.705),(1.86,0,0),(0,-2.26,0),sub=(3,3));LAMPS.append((*J.p((a,n,2.66)),7))
for c0,c1 in(C10,C12):
    for n in(-18.2,-22.4,-26.) if c0==43.6 else(-18.2,):tubes((c0+c1)/2,n,4.2 if n<-20 else 4.2,2.48,'a',3)
    for n in np.arange(-26.6 if c0==43.6 else -19.4,-15.6,1.9):J.box('white',c0,c1,n-.10,n+.10,3.98,4.22,'yYz',res=.10)
tubes(91.2,3.,2.5,1.24,'n',1)
# ---------- 승강장으로 오르는 계단(위쪽은 추정). 아래에서 보이지 않는 벽으로 막음
def up(c0,c1,n0,s,k1,k2,ld=1.5,yel=False,h1=4.6,mat='panelw',wn=None,opn=False,cap=None):
    """n0에서 s(+1 북, -1 남)로 오르는 계단: k1단, 참, k2단. cap을 주면 참까지만 만들고 그 높이에서 덮음(위에 선로가 있는 막힌 계단이 선로 위로 솟지 않게)"""
    if cap:k2=0
    f=np.array(J.ey[:2])*-s;F=PR.Fr(B,J.p(((c0+c1)/2,n0,0))[:2],f,0.);w=(c1-c0)/2;y=0.;z=0.;r,t=.16,.31
    for i in range(k1+k2):
        F.quad('step',(-w,y,z),(2*w,0,0),(0,0,r),res=.12,uvm=1.2);z+=r;dy=ld if i==k1-1 and k2 else t;F.quad('step',(-w,y,z),(2*w,0,0),(0,dy,0),res=.14,uvm=1.2)
        F.quad('yellowm' if yel else 'rubber',(-w+.02,y-.004,z+.003),(2*w-.04,0,0),(0,.05,0),sub=(5,1));F.quad('yellowm' if yel else 'rubber',(-w+.02,y-.005,z-.045),(2*w-.04,0,0),(0,0,.045),sub=(5,1)) if yel else None
        y+=dy
    if cap:F.quad('step',(-w,y,z),(2*w,0,0),(0,ld-t,0),res=.14,uvm=1.2);y+=ld-t
    Y_=y;zt=cap or z+2.6
    for sg in(-1,1):
        if yel:
            for i in range(int(Y_/1.24)):
                y0=i*1.24;zz=max(0,(y0-k1*t-ld)/t*r+k1*r) if y0>k1*t+ld else min(k1,y0/t)*r;F.box('jsheet',min(sg*w,sg*(w-.03)),max(sg*w,sg*(w-.03)),y0,y0+1.24,zz+2.42,zz+4.4,'xXy',res=.16,uvm=3.);F.box('mbase',min(sg*w,sg*(w-.006)),max(sg*w,sg*(w-.006)),y0-.005,y0+.005,zz,zz+2.42,'xX')
        a_=F.p((sg*w,0 if sg<0 else Y_,0));F.quad(mat,(sg*w,0 if sg<0 else Y_,0),(0,Y_ if sg<0 else -Y_,0),(0,0,zt),res=.18)
        y1=k1*t-t+ld if k2 else 0;P=[(sg*(w-.09),-.35,.86),(sg*(w-.09),0,.86+.0)]
        P+=[(sg*(w-.09),(k1-1)*t,.86+k1*r)] if k1 else [];P+=[(sg*(w-.09),y1,.86+k1*r),(sg*(w-.09),Y_,.86+z)] if k2 and k1 else [(sg*(w-.09),Y_,.86+z)]
        F.tube('steel',P,.021,8);F.tube('steel',[(x_,y_,z_-.22) for x_,y_,z_ in P],.017,8)
    if opn:                                                              # 지상 구역이 이어받는 계단: 위 끝을 트고 비탈과 옆벽을 충돌면으로
        y1_=k1*t+ld-t;P_=[(0,0),(k1*t-t,k1*r),(y1_,k1*r),(Y_,z)]
        for (ya,za),(yb,zb) in zip(P_,P_[1:]):q=[F.p((-w,ya,za)),F.p((w,ya,za)),F.p((w,yb,zb)),F.p((-w,yb,zb))];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
        for sg in(-1,1):solidq(F.p((sg*w,0,0))[:2],F.p((sg*w,Y_,0))[:2],0,zt)
        LAMPS.extend([(*F.p((x_,Y_+.8,z+2.2)),3) for x_ in(-.7,.7)])
        for sg in(-1,1):F.quad(mat,(sg*w,Y_ if sg<0 else Y_+.2,z-.3),(0,.2 if sg<0 else -.2,0),(0,0,3.0),res=.18)          # 옆 구역 벽과 만나는 실틈을 가림
    else:F.quad('shutterw' if cap else 'jcave',(-w,Y_,z),(2*w,0,0),(0,0,zt-z),sub=(4,3),**(dict(uvm=1.) if cap else {}))
    yc=np.array([0,Y_]);H0=hz(F.p((0,-.1,0))[:2])
    yc_=min(Y_,max(.3,(zt-H0)/r*t)) if cap else Y_;V0=[F.p((w,0,H0)),F.p((-w,0,H0)),F.p((-w,yc_,zt)),F.p((w,yc_,zt))];F.quad('jdeck',(-w,Y_,zt),(2*w,0,0),(0,yc_-Y_,0),res=.18) if cap and yc_<Y_ else None;face('jdeck',V0,4,8,np.array([0,0,-1.]));solidq(F.p((-w,.02,0))[:2],F.p((w,.02,0))[:2],0,2.4) if not opn else None
    for q in((.2,.45,.7,.93) if yel else (.25,.6,.92)):
        y_=Y_*q;zz=H0+(zt-H0)*min(1.,y_/yc_)-.10;F.box('tube',-.9,.9,y_-.03,y_+.03,zz-.05,zz,'xXyYz');[LAMPS.append((*F.p((x_,y_,zz-.08)),3)) for x_ in(-.5,.5)]
    return F
up(12.05,16.55,-.32,1,14,12,1.4,mat='jclad',cap=3.72);up(11.9,15.6,-18.55,-1,14,10,1.4,cap=3.72)
# 9~12번선 계단은 승강장 구역(z_jrp15)이 만든다: 입구 위의 벽과 노란 테두리, 계단에서 새어 드는 빛(추정)
for x_,y_,w,d_ in FEET.values():
    F=PR.Fr(B,(x_,y_),(-d_[0],-d_[1]));F.quad('panelw',(w,.03,2.65),(-2*w,0,0),(0,0,1.95),res=.14);F.quad('panelw',(-w,.004,2.65),(2*w,0,0),(0,0,1.60),res=.14)
    for x in(-w,w):F.box('yellowm',x-.05,x+.05,-.06,.0,0,2.6,'xXyY')
    F.box('yellowm',-w,w,-.06,.0,2.55,2.65,'yYzZ');LAMPS+=[(x_+d_[0]*y+x,y_+d_[1]*y,2.6+y*.25,3) for x in(-.8,.8) for y in(1.2,3.2)]
# ---------- 서쪽: 정산기 앞 기운 벽, 번호 기둥, 매점
F=PR.Fr(B,J.p((6.2,-4.56,0))[:2],J.d((-.1,-1,0))[:2],0.)
F.quad('panelw',(-3.4,-.03,0),(6.6,0,0),(0,-.0,.78),res=.12);F.quad('panelw',(-3.4,-.03,.78),(6.6,0,0),(0,.55,1.62),res=.12) if 0 else F.quad('panelw',(-3.4,-.03,.78),(6.6,0,0),(0,0,1.95),res=.12)
for i in range(4):
    x=-2.5+i*1.05;F.box('white',x-.36,x+.36,-.30,-.03,.62,.80,'xXyzZ');V=[(x-.33,-.26,.80),(.66,0,0),(0,.20,.86)];F.quad('at9lit',*V,uv=A9['mach'],sub=(3,3))
    for s in(-1,1):p=[F.p((x+s*.33,-.26,.80)),F.p((x+s*.33,-.03,.80)),F.p((x+s*.33,-.06,1.66))];B.addfix('white',np.array(p),np.tile(F.d((s,0,0)),(3,1)),np.zeros((3,2)),[[0,1,2]])
F.box('white',-3.3,3.1,-.05,-.03,2.05,2.35,'xXyzZ');F.quad('at9lit',(-2.9,-.056,2.07),(1.3,0,0),(0,0,.26),uv=A9['adj'],sub=(3,1))
def num(a,n,f,x,k,h=1.35,s=.95):F=PR.Fr(B,J.p((a,n,0))[:2],JD[f],0.);F.quad('at9n',(x-s*.39,-.008,h),(s*.78,0,0),(0,0,s),uv=A9['n'+k],sub=(2,2))
def nump(a,n,f,x,k,h=1.45,s=.95):
    F=PR.Fr(B,J.p((a,n,0))[:2],JD[f],0.);u=A9['w'+k];F.quad('at9',(x-s*.39,-.012,h),(s*.78,0,0),(0,0,s),uv=u,sub=(2,2))
nump(10.9,-4.9,'y',0,'14',1.5,1.35);nump(17.6,-1.7,'y',0,'13',1.5,1.2)
for a,n in((9.72,-4.93),(12.07,-4.93),(16.55,-1.73),(18.6,-1.73)):J.box('msteel',a-.05,a+.05,n-.03,n+.05,0,hz(J.p((a,n-.2,0))[:2]),'xXy')
jw(12.05,-2.6,'X',0,1.1,.9,1.15,'yel','at9lit')
F=PR.Fr(B,J.p((14.3,-.34,0))[:2],JD['y'],0.);F.box('jgreen',-2.2,2.2,-.12,0,2.55,2.95,'xXyzZ');F.quad('at9lit',(-2.15,-.125,2.58),(2.6,0,0),(0,0,.34),uv=A9['west'],sub=(4,1));F.quad('at9lit',(.5,-.125,2.58),(1.6,0,0),(0,0,.34),uv=A9['kabuki'],sub=(3,1));F.quad('panelw',(-2.25,-.01,2.95),(4.5,0,0),(0,0,.9),res=.14)
F=PR.Fr(B,J.p((22.3,-1.2,0))[:2],JD['y'],0.);F.box('redm',-3.0,3.0,-.42,0,2.28,2.62,'xXyzZ',res=.12);F.quad('at9lit',(-1.3,-.425,2.31),(2.6,0,0),(0,0,.28),uv=A9['kiosk'],sub=(4,1));F.box('panelw',-3.7,3.7,-.03,0,2.62,3.85,'y',res=.14)
for x in(-3.45,3.3):F.box('white',x-.22,x+.22,-.04,0,0,2.28,'xXy');F.quad('at9',(x-.18,-.045,1.0),(.36,0,0),(0,0,.5),uv=A9['note']);F.quad('at9',(x-.18,-.045,1.6),(.36,0,0),(0,0,.45),uv=A9['menu'])
J.box('shutter',27.0,30.2,-.80,-.76,0,2.5,'xXyZ',res=.12,uvm=1.92);jw(26.5,-.75,'y',0,1.2,.5,.7,'note');[door(PR.Fr(B,J.p((a_,-.76,0))[:2],JD['y'],0.),-.5,.5,0,2.1,hinge=h_) for a_,h_ in((31.5,1),(32.9,-1))]
for i,a in enumerate(np.arange(37.,71,4.55)):jw(a,-.3,'y',0,.72,4.1,1.62,f'a{(i*2+i//3)%6}' if i%4 else 'red','at9lit',th=.05,sub=(6,3))
J.box('mbase',34,72.3,-.42,-.3,0,.22,'xXyZ',res=None)
# 남쪽 흰 임시벽: 판 이음매, 공사 안내, 번호
def seams(a0,a1,n,f,st=.9,h=2.75):
    for a in np.arange(a0+.45,a1-.1,st):
        J.box('mbase',a-.005,a+.005,n-.004,n+.004,.05,h,f) if f in'yY' else J.box('mbase',n-.004,n+.004,a-.005,a+.005,.05,h,f)
seams(19.1,30.2,-15.5,'Y');seams(34.8,43.6,-15.5,'Y');seams(48.2,65.6,-15.5,'Y');seams(-31,-15.6,65.6,'X') if 0 else None
for c0,c1 in(C10,C12):nE=CE[c0]+.1;seams(nE,-15.6,c0,'X',1.2,2.4);seams(nE,-15.6,c1,'x',1.2,2.4);[J.box('jsheet',c0+.01,c0+.05,nE,-15.5,2.42,4.0,'X',res=.14,uvm=3.),J.box('jsheet',c1-.05,c1-.01,nE,-15.5,2.42,4.0,'x',res=.14,uvm=3.)];jw(c0,-23.8 if c0==43.6 else -19.2,'X',0,1.15,.42,.62,'plea');jw(c1,-23.8 if c0==43.6 else -19.2,'x',0,1.15,.42,.62,'plea')
for c,(k0,k1) in((C10,('10','9')),(C12,('12','11'))):
    num(c[0],-17.1,'X',0,k0);num(c[1],-17.1,'x',0,k1);J.box('white',c[0],c[1],-15.62,-15.5,2.62,4.1,'xXyYz',res=.14);F=PR.Fr(B,J.p(((c[0]+c[1])/2,-15.49,0))[:2],JD['Y'],0.);F.quad('at9lit',(-2.2,-.008,2.7),(4.4,0,0),(0,0,.36),uv=A9['e2'],sub=(6,1));F=PR.Fr(B,J.p(((c[0]+c[1])/2,-15.63,0))[:2],JD['y'],0.);F.quad('at9lit',(-2.2,-.008,2.7),(2.9,0,0),(0,0,.36),uv=A9['west'],sub=(5,1));F.quad('at9lit',(.75,-.008,2.7),(1.45,0,0),(0,0,.36),uv=A9['adj'],sub=(3,1))
for a,k in((29.4,'11'),(28.2,'12'),(42.7,'9'),(41.5,'10')):num(a,-15.5,'Y',0,k,1.3,.8)
for i,(a,k,w,h) in enumerate(((20.4,'noti',1.3,.85),(22.0,'a3',1.3,.75),(23.6,'note',.6,.8),(25.0,'a4',1.3,.75),(26.5,'note',.6,.8),(36.2,'noti',1.2,.8),(39.,'a5',1.6,.9),(50.,'noti',1.3,.85),(53.,'a0',2.6,1.0),(57.,'a3',1.6,.9))):jw(a,-15.5,'Y',0,1.15,w,h,k)
for (a0,n0),(a1,n1),k in(((7.4,-15.4),(11.9,-17.8),0),((15.6,-18.2),(19.1,-15.4),1)):
    p,q=J.p((a0,n0,0))[:2],J.p((a1,n1,0))[:2];d=(q-p)/np.hypot(*(q-p));F=PR.Fr(B,(p+q)/2,np.array([-d[1],d[0]]),0.);L=np.hypot(*(q-p))/2
    for x in np.arange(-L+.5,L,.9):F.box('mbase',x-.005,x+.005,-.006,-.002,.05,2.8,'y')
    F.box('steel',-.92,.32,-.02,0,1.0,1.9,'xXyzZ');F.quad('at9',(-.9,-.024,1.02),(1.2,0,0),(0,0,.86),uv=A9['noti'],sub=(3,3));F.quad('at9n',(.62,-.01,1.25),(.66,0,0),(0,0,.85),uv=A9['n14' if k==0 else 'n13'],sub=(2,2))
# ---------- 가로지르는 큰 등 간판과 전광판
hang(9.3,-9.8,8.6,2.46,.46,east=[('west',.5),('west',.5)],west=[('west',.38),('jf',.62)],top=3.85)

hang(19.4,-8.9,8.6,3.06,.64,west='e1',east=[('jf',.5),('west',.5)]);hang(28.2,-7.4,8.4,2.86,.50,west='e2',east=[('west',.5),('adj',.5)],top=3.85);hang(49.,-6.8,8.,2.78,.5,west='e1',east=[('jf',.5),('west',.5)],top=3.5);hang(66.,-6.8,8.,2.78,.5,west='e2',east=[('west',.5),('adj',.5)],top=3.5)
for a,n in((22.4,-13.),(30.6,-13.2),(43.0,-13.2)):
    for s in(-1,1):pass
    hang(a,n,2.3,2.72,.52,west='dep',east='dep',top=3.85,fr='mbase')
hang(81.7,-8.1,6.4,2.84,.60,west=[('east',.55),('kabuki',.25),('wc',.20)],east=[('west',.5),('jf',.5)])
# 천장이 낮아지는 턱에 붙은 간판
F=PR.Fr(B,J.p((69.5,-21.5,0))[:2],JD['y'],0.);F.box('white',-3.6,3.6,-.06,0,2.84,3.26,'xXyzZ');F.quad('at9lit',(-3.5,-.064,2.87),(4.,0,0),(0,0,.36),uv=A9['jf'],sub=(6,1));F.quad('at9lit',(.6,-.064,2.87),(2.9,0,0),(0,0,.36),uv=A9['adj'],sub=(4,1))
F=PR.Fr(B,J.p((71.,-30.0,0))[:2],JD['Y'],0.);F.box('white',-4.4,3.6,-.06,0,2.84,3.26,'xXyzZ');F.quad('at9lit',(-4.3,-.064,2.87),(5.,0,0),(0,0,.36),uv=A9['e1'],sub=(7,1));F.quad('at9lit',(.9,-.064,2.87),(1.5,0,0),(0,0,.36),uv=A9['wc'],sub=(3,1))
# ---------- 편의점: 초록 간판, 나뭇결 앞면, 유리문
A_,B__,N0=72.3,82.,-4.7
F=PR.Fr(B,J.p(((A_+B__)/2,N0,0))[:2],JD['y'],0.);L=(B__-A_)/2
F.box('jgreen',-L-.05,L+.05,-.32,0,2.42,2.86,'xXyzZ',res=.12);F.quad('at9lit',(-L,-.325,2.44),(4.85,0,0),(0,0,.40),uv=A9['shop'],sub=(7,1));F.quad('at9lit',(0,-.325,2.44),(4.85,0,0),(0,0,.40),uv=A9['shop'],sub=(7,1));F.quad('darkrib',(-L,0,2.86),(2*L,0,0),(0,0,.64),res=.14,uvm=.6)
xs=[(-L,-3.3,'w'),(-3.3,-2.1,'g'),(-2.1,-.7,'d'),(-.7,1.9,'w'),(1.9,2.9,'g'),(2.9,L,'w')]
for x0,x1,k in xs:
    if k=='w':F.quad('wooddk9',(x0,0,.0),(x1-x0,0,0),(0,0,2.42),res=.10,uvm=1.2)
    else:
        for z0,z1 in((0,.10),(2.3,2.42)):F.box('blackm',x0,x1,-.03,.05,z0,z1,'xXyzZ')
        for x in(x0,x1-.06,(x0+x1)/2-.03) if k=='d' else (x0,x1-.06):F.box('blackm',x,x+.06,-.03,.05,.1,2.3,'xXy')
        F.quad('kglasst',(x0+.06,.0,.1),(x1-x0-.12,0,0),(0,0,2.2));F.quad('jgreen',(x0+.06,-.004,.92),(x1-x0-.12,0,0),(0,0,.20),sub=(3,1))
F.box('blackm',-1*0-.45,1.55,-.05,0,.85,2.0,'xXyzZ');F.quad('at9',(-.38,-.054,.92),(.9,0,0),(0,0,1.0),uv=A9['note'],sub=(2,2));F.quad('at9lit',(.60,-.054,.92),(.88,0,0),(0,0,1.0),uv=A9['menu'],sub=(2,2));F.quad('gloss2',(-4.75,-.006,.75),(1.35,0,0),(0,0,1.3),sub=(3,3))
F.quad('jrfloor',(-L,.02,.01),(2*L,0,0),(0,3.4,0),res=.16,uvm=4.8);F.quad('panelw',(-L,3.4,0),(2*L,0,0),(0,0,2.5),res=.18);F.quad('plaster',(-L,3.4,2.5),(2*L,0,0),(0,-3.4,0),res=.18);[F.quad('panelw',(s*L*.995,0 if s<0 else 3.4,0),(0,3.4 if s<0 else -3.4,0),(0,0,2.5),res=.18) for s in(-1,1)]
for i,x in enumerate(np.arange(-3.9,4.5,1.25)):
    if abs(x+1.4)>.5:pl(('cooler','shelf_drink','shelf_snack','shelf_mix')[i%4],F.p((x,3.0,0))[:2],JD['y']);pl(('shelf_mix','gondola','rack_mag')[i%3],F.p((x,1.0,0))[:2],JD['y']) if i%2 else None
for x in(-3.3,0.,3.3):LAMPS.append((*F.p((x,1.6,2.42)),1));F.box('tube',x-.6,x+.6,1.55,1.65,2.42,2.46,'xXyYz')
for f,a in(('X',B__),('x',A_)):G9=PR.Fr(B,J.p((a,-2.4,0))[:2],JD[f],0.);G9.quad('wooddk9',(-2.3,0,0),(4.6,0,0),(0,0,2.86),res=.12,uvm=1.2);G9.quad('darkrib',(-2.3,0,2.86),(4.6,0,0),(0,0,.64),res=.14,uvm=.6);G9.box('blackm',-1.2,1.0,-.04,0,.85,2.1,'xXyzZ') if f=='X' else None;G9.quad('at9',(-1.1,-.045,.95),(2.0,0,0),(0,0,1.05),uv=A9['a4'],sub=(3,2)) if f=='X' else None
# ---------- 동쪽 정산기 벽과 간판, 흰 판벽
F=PR.Fr(B,J.p((83.55,-1.9,0))[:2],JD['y'],0.);F.quad('panelw',(-1.55,0,0),(3.1,0,0),(0,0,.86),res=.12);F.box('dback',-1.55,1.55,-.12,0,.78,.90,'yzZ',res=.12);F.quad('panelw',(-1.55,.0,.86),(3.1,0,0),(0,0,1.5),res=.12);F.box('white',-1.55,1.55,-.40,0,2.36,2.86,'xXyzZ',res=.12);F.quad('at9lit',(-1.45,-.405,2.42),(2.4,0,0),(0,0,.40),uv=A9['adj'],sub=(4,1));F.quad('panelw',(-1.55,0,2.86),(3.1,0,0),(0,0,.64),res=.14)
for i in range(3):x=-1.0+i*.95;F.box('white',x-.36,x+.36,-.28,0,.62,.92,'xXyzZ');F.quad('at9lit',(x-.33,-.25,.92),(.66,0,0),(0,.22,.84),uv=A9['mach'],sub=(3,3));[B.addfix('white',np.array([F.p((x+s*.33,-.25,.92)),F.p((x+s*.33,0,.92)),F.p((x+s*.33,0,1.76))]),np.tile(F.d((s,0,0)),(3,1)),np.zeros((3,2)),[[0,1,2]]) for s in(-1,1)]
seams(85.2,90.,-3.05,'y',.95,2.7);jw(87.3,-3.05,'y',0,1.15,.95,1.1,'noti');jw(89.6,-3.05,'y',0,1.5,.22,.22,'lit')
# ---------- 유인 창구(파란 카운터)
a0,a1,n0,n1=92.4,94.6,-3.4,-.4
J.box('jcounter',a0,a1,n0,n1,0,1.02,'xXy',res=.10);J.box('white',a0-.05,a1+.05,n0-.05,n1,1.02,1.08,'xXyzZ',res=.12)
for a,n in((a0,n0),(a1,n0),((a0+a1)/2,n0),(a0,n1-1.4),(a1,n1-1.4)):J.box('blackm',a-.03,a+.03,n-.03,n+.03,1.08,2.4,'xXyY')
J.box('blackm',a0-.03,a1+.03,n0-.03,n1,2.4,2.75,'xXyz',res=.12)
for f,(o,d) in(('y',((a0,n0,1.08),(a1-a0,0,0))),('X',((a1,n0,1.08),(0,n1-n0,0))),('x',((a0,n1,1.08),(0,n0-n1,0)))):J.quad('kglasst',o,d,(0,0,1.32))
J.quad('panelw',(a0,n1-.02,1.08),(a1-a0,0,0),(0,0,1.4),res=.14);jw(a0+.55,n0,'y',0,.35,.42,.5,'a6','at9');jw(a1,n0+.6,'X',0,.35,.5,.6,'note');J.box('white',93.2,93.7,-2.6,-2.2,1.08,1.5,'xXyYZ');LAMPS.append((*J.p((93.5,-1.8,2.36)),1))
for i,(a,w) in enumerate(((95.4,1.2),(96.8,1.3))):jw(a,-2.3,'y',0,.55,w,1.45,'br','at9',th=.12)
jw(97.7,-1.4,'X',0,.55,1.4,1.45,'br','at9',th=.10)
# ---------- 개찰기 두 줄(번호와 수는 사진에서 계산)
for k in range(7):q=J.p((92.95,-5.2-.93*k,0));PP.place(B,'gate_mid' if k==3 else 'gate',q[0],q[1],PP.facing(*(-J.ex[:2])))
for k in range(7):q=J.p((91.3,-13.4-.93*k,0));PP.place(B,'gate_mid' if k==2 else 'gate',q[0],q[1],PP.facing(*(-J.ex[:2])))
for (a,n),(b,m) in(((92.9,-12.9),(91.4,-12.9)),((91.4,-12.9),(89.7,-11.9)),((91.6,-19.35),(90.3,-19.35))):
    P=[J.p((a,n,0)),J.p((b,m,0))];L=np.hypot(*(P[1]-P[0])[:2])
    for z in(.95,.12):B.tube('steel',[P[0]+[0,0,z],P[1]+[0,0,z]],.022,8)
    for t in np.linspace(0,1,max(2,int(L/.14))):p=P[0]+(P[1]-P[0])*t;B.tube('steel',[p+[0,0,.0 if t in(0,1) else .12],p+[0,0,.95]],.010 if 0<t<1 else .022,6)
    solidq(P[0][:2],P[1][:2],0,1.6)
# 초록 표지 기둥과 은색 둥근 기둥
for f,(a,n) in dict(x=(92.9,-12.3),X=(94.1,-12.3),y=(93.5,-12.9),Y=(93.5,-11.7)).items():F=PR.Fr(B,J.p((a,n,0))[:2],JD[f],0.);F.box('white',-.59,.59,-.05,0,.12,2.7,'xXyzZ');F.quad('at9lit',(-.54,-.054,.5),(1.08,0,0),(0,0,1.86),uv=A9['lit'],sub=(3,5));LAMPS.append((*F.p((0,-.3,2.2)),2))
c=J.p((92.35,-12.0,0));B.lathe('jbrass',c[0],c[1],[(.34,0),(.34,2.75)],28,res=.1);KCOLS.append((c[0],c[1],.34,0.));R_=[c[:2]+.33*np.array([np.cos(t),np.sin(t)]) for t in np.linspace(0,2*np.pi,9)];[solidq(R_[i],R_[i+1],0,2.6) for i in range(8)]
# 개찰구 위의 둥근 초록 차양
CV=[(96.2,-1.2),(96.7,-3.5),(96.8,-6.),(96.7,-8.5),(96.3,-10.6),(95.4,-12.7),(94.3,-14.6),(93.4,-17.),(92.95,-19.4)]
CVW=LineString([J.p((*p,0))[:2] for p in CV]);tl=CVW.length;ns=36;pts=[np.array(CVW.interpolate(tl*i/ns).coords[0]) for i in range(ns+1)]
for i in range(ns):
    p,q=pts[i],pts[i+1];e=q-p;n_=np.array([-e[1],e[0]])/np.hypot(*e);n_=n_ if n_@J.ex[:2]>0 else -n_;f_=e[1]*n_[0]-e[0]*n_[1]>0;P,Q_=(p,q) if f_ else (q,p);t0=(i if f_ else ns-1-i)/ns*2%1;u=A9['jrs'];du_=u[2]-u[0]
    B.quad('at9lit',(*P,2.50),(*(Q_-P),0),(0,0,.52),uv=(u[0]+du_*t0,u[1],u[0]+du_*(t0+2/ns),u[3]),sub=(1,2));B.quad('white',(*P,3.02),(*(Q_-P),0),(0,0,.18),sub=(1,1));B.quad('msteel',(*P,2.44),(*(Q_-P),0),(0,0,.06),sub=(1,1))
    LAMPS.append((*((p+q)/2+n_*.2),2.4,2)) if i%3==1 else None
CP=Polygon([tuple(p) for p in pts]+[tuple(J.p((94.8,-19.4,0))[:2]),tuple(J.p((94.8,-1.2,0))[:2])]).buffer(0);
for q in polys(CP):v,f=tri(q);B.addfix('jrceil',np.c_[v,np.full(len(v),2.5)],np.tile([0,0,-1.],(len(v),1)),v/3,f)
# ---------- 기둥 앞뒤의 광고와 안내
for k,(a0,a1,n0,n1) in dict(pa=(60.2,62.3,-12.9,-11.2),pb=(70.9,72.8,-12.9,-10.8),pc=(77.8,80.3,-13.2,-11.15),pd=(85.8,88.2,-13.3,-11.1)).items():
    am,nm=(a0+a1)/2,(n0+n1)/2;w=a1-a0-.5;s={'pa':'a3','pb':'a4','pc':'a6','pd':'yel'}[k];jw(am,n1,'Y',0,.95 if s!='yel' else .7,w if s!='yel' else 1.25,1.25 if s!='yel' else 1.7,s,'at9lit' if s!='a6' else 'at9');jw(am,n0,'y',0,.95,w,1.1,{'pa':'a5','pb':'a0','pc':'a1','pd':'map'}[k]);jw(a0,nm,'x',0,1.0,1.1,1.0,'note' if k!='pb' else 'noti');jw(a1,nm,'X',0,1.0,1.2,1.1,'map' if k!='pb' else 'a3')
for a in(70.88,72.82):
    for i in range(9):
        for s in(-1,1):J.box('jgreen',a-.012,a+.012,-11.0-.0+s*.10-.06,-11.0+s*.10+.06,.15+i*.28,.15+i*.28+.15,'xXyYzZ')
# ---------- 남쪽 공간: 로커, 자판기, 광고
for i in range(1):
    pl9('locker_8',70.9,-18.3,'x');pl9('locker_6',70.9,-20.2,'x')
    for k,n in enumerate((-18.2,-19.8)):pl9(('locker_8','locker_6')[k],76.2,n,'X')
    [jw(a,n,f,0,.95,w,1.2,'a0' if f=='Y' else 'a5','at9lit') for a,n,f,w in((73.5,-17,'Y',2.6),)]
    jw(73.5,-21.6,'y',0,.0+.12,3.9,2.4,'note','at9',fr='white') if 0 else None
def glock(a0,a1,n,f):
    """옥색 코인로커: 앞면 문과 자물쇠"""
    ax=f in'yY';F=PR.Fr(B,J.p(((a0+a1)/2,n,0) if ax else (n,(a0+a1)/2,0))[:2],JD[f],0.);W_=a1-a0;c=int(W_/.40);w=W_/c;F.box('jlock',-W_/2,W_/2,-.55,0,0,1.92,'xXyZ',res=.12);F.box('white',-W_/2,W_/2,-.55,0,1.92,2.25,'xXyZ',res=.12);F.box('mbase',-W_/2+.01,W_/2-.01,-.552,-.5,0,.1,'y')
    for i in range(c):
        z=.12
        for h in((.86,.90) if i%4==0 else (.42,.42,.42,.50)):
            x=-W_/2+i*w;F.box('jlock',x+.012,x+w-.012,-.566,-.55,z+.01,z+h-.01,'xXyzZ');F.box('white',x+w-.13,x+w-.04,-.572,-.566,z+h/2-.08,z+h/2+.05,'y');F.box('blackm',x+w-.10,x+w-.07,-.578,-.572,z+h/2-.03,z+h/2,'y');z+=h
    P=[F.p((-W_/2,-.57,0))[:2],F.p((W_/2,-.57,0))[:2],F.p((W_/2,0,0))[:2],F.p((-W_/2,0,0))[:2]];[solidq(P[i],P[(i+1)%4],0,2.2) for i in range(4)];solidq(P[0],P[2],0,2.2);SOLID3.append(np.array(P));F.quad('at9lit',(-W_/2+.1,-.556,1.97),(.9,0,0),(0,0,.24),uv=A9['menu']) if 0 else None
SOLID3=[]
glock(73.5,78.1,-29.9,'Y');glock(-33.4,-30.0,73.4,'x')
for k,(nm,a) in enumerate((('locker_8',66.1),)):pl9(nm,a,-29.8,'Y')
jw(67.4,-31.4,'X',0,.9,2.4,1.5,'a3','at9lit');jw(65.6,-17.6,'X',0,.8,2.6,1.5,'a1','at9lit')
seams(-29.6,-21.8,65.6,'X',1.2,2.7);num(65.6,-24.9,'X',0,'8',1.35,1.);num(65.6,-25.75,'X',0,'7',1.35,1.);door(PR.Fr(B,J.p((65.6,-27.85,0))[:2],JD['X'],0.),-.55,.55,0,2.1);jw(65.6,-23.4,'X',0,1.35,.5,.5,'note')
pl9('hydrant',65.62,-29.0,'X') if 0 else None
for k,(nm,n) in enumerate((('vending_white',-20.4),('vending_red',-21.7))):pl9(nm,65.6,n+1.2 if 0 else n,'X')
for k,nm in enumerate(('vending_white','vending_red')):pl9(nm,84.1+k*1.15,-21.6,'y')
jw(84.7,-17.4,'Y',0,.8,2.1,1.5,'a2','at9lit');jw(83.4,-19.5,'x',0,.85,2.4,1.4,'red','at9lit')
[J.box('white',a-.03,a+.03,-21.66,-21.6,.1,2.75,'xXy') for a in(71.1,73.4,75.6)]
for a,k in((72.3,'a1'),(76.4,'a4'),(67.6,'a5')):jw(a,-50,'Y',0,.75,3.6,1.55,k,'at9lit',sub=(5,3))
J.box('jlock',79.9,82.3,-28.41,-28.38,.12,2.1,'Y',res=.12);jw(81.1,-28.4,'Y',0,1.45,.75,.5,'adj','at9',th=.06);jw(79.9,-30,'x',0,.95,2.2,1.2,'map');jw(82.3,-30,'X',0,.95,2.2,1.3,'frostp' if 0 else 'a2')
J.box('steel',84.3,84.34,-41.4,-38.9,.95,2.25,'XyYzZ');J.box('white',84.34,84.345,-41.33,-38.97,1.02,2.18,'X',res=.1);pins(PR.Fr(B,J.p((84.345,-40.15,0))[:2],JD['X'],0.),2.36,1.02,1.16);J.box('jlock',84.0,84.31,-38.75,-38.29,.12,2.0,'XY',res=.1);jw(82.2,-38.3,'Y',0,.95,2.4,1.2,'a5')
# 남쪽 통로 동쪽의 가게들: 붉은 가게, 덧문
F=PR.Fr(B,J.p((90.2,-31.4,0))[:2],JD['x'],0.)                                        # 앞면은 서쪽, x는 남에서 북
F.box('redm',-1.35,1.35,-.05,0,0,.32,'xXyZ',res=.12);F.box('white',-1.35,1.35,-.03,0,.32,3.0,'xXyZ',res=.12);F.box('steel',-1.2,1.2,-.05,-.03,1.0,2.15,'xXyzZ');F.quad('at9lit',(-1.15,-.055,1.04),(2.3,0,0),(0,0,1.07),uv=A9['menu'],sub=(4,3))
F=PR.Fr(B,J.p((90.2,-33.6,0))[:2],JD['x'],0.);F.box('steel',-.78,.78,-.05,0,0,2.3,'xXyZ',res=.12);F.box('msteel',-.72,-.02,-.06,-.05,.05,2.2,'y',res=.12);F.box('msteel',.02,.72,-.06,-.05,.05,2.2,'y',res=.12)
F=PR.Fr(B,J.p((90.2,-36.65,0))[:2],JD['x'],0.);F.box('jivory',-1.9,1.9,-.12,0,0,2.55,'xXyZ',res=.12);F.quad('jivory',(-1.55,-.125,0),(3.1,0,0),(0,0,2.45),res=.10);[F.box('mbase',-1.55,1.55,-.128,-.125,z,z+.006,'y') for z in np.arange(.08,2.44,.08)]
F.box('redm',-2.0,2.0,-.3,-.1,2.45,2.79,'xXyzZ',res=.12);F.quad('at9lit',(-1.2,-.305,2.48),(2.4,0,0),(0,0,.28),uv=A9['kiosk'],sub=(4,1));solidq(F.p((-2.,-.13,0))[:2],F.p((2.,-.13,0))[:2],0,2.4)
F=PR.Fr(B,J.p((90.2,-39.6,0))[:2],JD['x'],0.);F.box('white',-.45,.45,-.03,0,.55,1.75,'xXyzZ',res=.1);F.box('redm',-.12,.12,-.07,-.03,1.42,1.62,'xXyzZ')
F=PR.Fr(B,J.p((90.2,-41.55,0))[:2],JD['x'],0.);door(F,-.95,.95,0,2.15,'jivory',True);[F.box('steel',x-.3,x+.3,-.05,-.034,.30,.75,'xXyzZ') for x in(-.45,.45)]
glock(-45.9,-43.7,90.2,'x')
jw(103,-25.8,'x',0,.8,3.2,1.6,'red','at9lit',sub=(5,3))
for a,k in((94.6,'menu'),(98.4,'red')):jw(a,-28,'Y',0,.7,3.0,1.7,k,'at9lit',sub=(5,3))
for a,k in((95.,'a4'),(99.5,'a3')):jw(a,-23.6,'y',0,.8,3.,1.5,k,'at9')
# ---------- 개찰구 바깥 홀
for a,k,w in((95.2,'map',1.4),(98.2,'yel',1.0),(101.,'a0',3.2)):jw(a,-23,'Y',0,.7,w,1.6,k,'at9lit',sub=(5,3))
jw(92.6,-21.4,'X',0,.8,2.6,1.5,'noti');jw(91.4,-19.4,'Y',0,.8,1.6,1.4,'map')
for f,(a,n,w) in dict(x=(102.35,-1.2,1.9)).items():jw(a,n,f,0,.25,w,2.3,'a4' if f=='y' else 'a3','at9lit',th=.05)
jw(114.,-1.9,'y',0,1.1,1.3,1.2,'red');jw(113.05,-.6,'x',0,.9,1.4,1.3,'map')
hang(108.6,-6.6,9.,2.62,.42,west='out',east=[('west',.5),('jf',.5)],top=3.2)
F=PR.Fr(B,J.p((121.8,-7.4,0))[:2],JD['Y'],0.);F.box('jgreen',-4.3,4.3,-.3,0,2.3,2.62,'xXyzZ',res=.12);[F.quad('shutterw',(-4.2+i*2.85,-.02,0),(2.7,0,0),(0,0,2.3),res=.12,uvm=1.92) for i in range(3)]
F=PR.Fr(B,J.p((126.4,-4.65,0))[:2],JD['x'],0.);F.quad('shutterw',(-2.6,-.02,0),(5.2,0,0),(0,0,2.5),res=.12,uvm=1.92);F.box('panelw',-2.7,2.7,-.12,0,2.5,3.2,'yz',res=.14);F.quad('at9lit',(-2.4,-.126,2.6),(4.8,0,0),(0,0,.36),uv=A9['kabuki'],sub=(6,1))
F=PR.Fr(B,J.p((120.5,-1.9,0))[:2],JD['y'],0.);[F.quad('shutterw',(-4.3+i*2.95,-.02,0),(2.8,0,0),(0,0,2.4),res=.12,uvm=1.92) for i in range(3)]
# 마루노우치선 쪽 복도로 트인 두 곳: 갈색 바닥과 옆벽 광고
for (a0,a1,n1) in((97.7,102.3,4.),(105.4,113.1,4.8)):
    J.quad('jtan',(a0,-.3,.006),(a1-a0,0,0),(0,n1+.3,0),res=.14)
    for f,a in(('X',a0),('x',a1)):jw(a,1.8,f,0,.6,2.2,1.7,'a5' if f=='X' else 'a4','at9lit',sub=(4,3))
F=PR.Fr(B,J.p((91.2,6,0))[:2],JD['y'],0.);door(F,-.6,.6,0,2.1)
# ---------- 점자블록
JTS=[]                                                                       # 선만 모으고, 놓는 일은 마지막에 polish.py의 lay가 한다
def jtac(P):
    for p,q in zip(P,P[1:]):JTS.append((J.p((*p,0))[:2],J.p((*q,0))[:2],1,FREE))
def jlay():
    G=unary_union(list({id(s[3]):s[3] for s in JTS}.values())).buffer(.05).buffer(-.23)
    def st(c,d,e,h):
        B.box('tactile2',(*c,0),d*h,e*.148,.004,uvm=.6);w=.0085;l=h-.013
        for j in range(4):o=c+e*(-.1125+.075*j);B.quad('tactile2',(*(o-d*l-e*w),.009),(*(d*2*l),0),(*(e*2*w),0),uvm=.6);B.quad('tactile2',(*(o-d*l-e*(w+.006)),.004),(*(d*2*l),0),(*(e*.006),.005),uvm=.6);B.quad('tactile2',(*(o-d*l+e*w),.009),(*(d*2*l),0),(*(e*.006),-.005),uvm=.6)
    print('JR 점자블록이 만나는 곳',lay([s[:3] for s in JTS],st,lambda c,d,e,h:B.box('bdots',(*c,0),d*(h-.002),e*(h-.002),.008,uvm=.3),lambda c:G.contains(Point(c))))
jtac([(9.,-13.4),(82.,-10.35)]) if 0 else jtac([(9.,-13.6),(46.,-13.6),(56.,-10.4),(69.6,-10.4),(82.,-10.4),(82.,-5.6),(90.6,-4.35),(97.6,-4.4),(106.4,-4.5),(113.2,-4.6)]);jtac([(12.9,-.6),(13.5,-13.6),(13.7,-18.3)]);jtac([(69.6,-10.4),(69.8,-45.)]);jtac([(40.7,-13.6),(40.7,-27)]);jtac([(31.1,-13.6),(31.1,-27)]);jtac([(106.4,-4.5),(106.6,4.2)])
OUT3=np.array(FO.exterior.coords);SOLID3+=[np.array(r.coords) for r in FO.interiors]
EXTRA.append(np.array(MASS['booth'].exterior.coords))
print('JR 북쪽 통로 넓이',round(FREE.area),'구역',len(ZN),'걷는 곳 조각',len(polys(REG.difference(MU))))
