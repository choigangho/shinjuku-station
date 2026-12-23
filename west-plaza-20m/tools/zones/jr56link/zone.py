# JR 5·6번선 연결 통로(지하 1층): 중앙 통로의 남쪽 끝에서 7·8번선 승강장 밑을 지나 5·6번선 북쪽 끝 계단까지. 그리고 7·8번선 북쪽 계단(N5)의 발치와 북쪽 통로 사이
# 외곽: 국교성 실내지도(확인). 폭 4.3m, 천장 3.25m, 흰 벽판 2.62m, 검은 띠 4m 간격, 안내판과 광고 자리: 사진 한 곳(2016-12)의 각도로 계산. 중앙 통로와 만나는 비스듬한 부분, 에스컬레이터 밑, N5 앞 방의 모양은 추정. 근거는 NOTES.md
sys.path.insert(0,os.path.join(ZDIR,'../jrp'))
from zl_atlas import AL
from zp_atlas import A as AP
CH,CW,CS,CN=3.25,2.62,2.85,2.80                                          # 천장, 흰 벽판 위 끝, 중앙 통로 끝의 천장, 북쪽 통로 서쪽 가장자리의 천장
J_=PR.Fr(B,(-66.,202.5),(.12099,-.99265),0.);jp_=lambda a,n:tuple(J_.p((a,n,0))[:2])      # JR 북쪽 통로의 좌표(jrn.py와 같음)
def W2(F,x,y):return tuple(F.p((x,y,0))[:2])
sq=lambda F,x0,x1,y0,y1:Polygon([W2(F,*q) for q in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
def ccl(pts,z0,z1):
    T_=[]
    for a,b in zip(pts,pts[1:]):p,q,r,s=(*a,z0),(*b,z0),(*b,z1),(*a,z1);T_+=[[p,q,r],[p,r,s]]
    B.col.append(np.array(T_,float))
# ---- 이웃과 만나는 자리
ST0,ST1=jp_(64.2,-141.),jp_(67.3,-141.)                                    # 중앙 통로 끝의 서쪽 3.1m. 동쪽은 화장실 문이 있는 벽(사진)
EF=PR.Fr(B,json.load(open(ZDIR+'/feet.json'))['esc_o'],-np.array(json.load(open(ZDIR+'/feet.json'))['esc_d']),0.);EW,EL,EB=1.95,10.8,2.10      # 7·8번선 에스컬레이터(jrv의 WF): 폭의 반, 길이, 옆벽 바깥
SO,SD,SW,SYF=np.array([36.02,-59.50]),np.array([-.0849,.9964]),1.50,10.08   # 5·6번선 계단(jrs의 stair56.py와 같은 값): 위 끝, 내려가는 방향, 폭의 반, 길이
SF=PR.Fr(B,SO,-SD,0.);S0_,S1_=W2(SF,-SW,SYF),W2(SF,SW,SYF)
NO,ND=np.array([2.90,143.3]),np.array([-.12,.9928]);NF=PR.Fr(B,NO,-ND/np.hypot(*ND),0.);N0,N1=W2(NF,-1.6,SYF),W2(NF,1.6,SYF)      # N5(jrp의 STR)
# ---- 외곽
WS_=[ST0,(14.55,68.6),(9.47,50.),(11.0,29.9),(10.0,28.4),(10.3,24.5),(11.5,23.1),(13.2,2.3),(12.3,-14.5),(8.7,-14.8),(9.7,-27.3),(9.5,-29.3),(10.2,-39.5),(20.2,-38.9),(20.4,-40.8),(32.1,-43.4),(33.1,-44.1),(33.5,-48.0)]
ES_=[(36.75,-47.7),(36.0,-38.5),(32.9,-38.7),(19.0,-32.9),(17.5,-13.6),(17.0,-11.6),(16.6,-6.2),(17.2,2.2),(15.9,23.5),(16.2,24.9),(15.9,28.9),(15.4,30.2),(13.78,50.),(17.1,66.5),ST1]
Lp,Rp=(S0_,S1_) if S0_[0]<S1_[0] else(S1_,S0_)
COR=Polygon(WS_+[Lp,Rp]+ES_);assert COR.is_valid
YK=4.5;BLK=unary_union([sq(EF,-EB,EB,YK,EL),sq(EF,-EB-3 if EF.ex[0]<0 else EB-.02,-EB+.02 if EF.ex[0]<0 else EB+3,YK,EL)]).intersection(COR.buffer(.5))      # 에스컬레이터 밑을 막은 덩어리. 동쪽 벽과의 틈(약 0.5m)도 막음(추정)
C1=COR.difference(BLK);C1=max(polys(C1),key=lambda q:q.area)
NW_=jp_(64.8,-45.6),jp_(64.8,-49.6);n_=np.array([W2(NF,1,0)])[0]-np.array(NO)
a_,b_=(N0,N1) if N0[0]<N1[0] else(N1,N0);nd=ND/np.hypot(*ND)
def hit(p,q,x):p,q=np.array(p),np.array(q);return tuple(p+(q-p)*x)
NP=Polygon([a_,b_,tuple(np.array(b_)+nd*7.6),NW_[1],NW_[0],tuple(np.array(a_)+nd*11.9)]);assert NP.is_valid,NP
# ---- 벽: 흰 판, 어두운 띠, 걸레받이, 이음매
def wallrun(poly,opens,ch,cw,step=1.45):
    r=np.array(orient(poly).exterior.coords);op=unary_union([LineString(o).buffer(.03,cap_style=2) for o in opens])
    for a,b in zip(r,r[1:]):
        if np.hypot(*(b-a))<.02:continue
        l=LineString([a,b])
        if l.difference(op).length<.05:continue
        d=(b-a)/np.hypot(*(b-a));L=float(np.hypot(*(b-a)));F=PR.Fr(B,(a+b)/2,(-d[1],d[0]),0.)
        F.quad('zjl_wall',(-L/2,0,0),(L,0,0),(0,0,cw),res=.10,collide=True)
        if ch>cw+.05:F.quad('zjl_band',(-L/2,0,cw),(L,0,0),(0,0,ch-cw),res=.12);F.box('zjl_dark',-L/2,L/2,-.006,0,cw-.012,cw+.012,'yzZ')
        F.box('zjl_dark',-L/2,L/2,-.012,0,0,.10,'yZ',res=.12);n=int(round(L/step))
        for i in range(1,n):x=-L/2+L*i/n;F.box('zjl_joint',x-.004,x+.004,-.003,0,.10,cw,'y');(F.box('zjl_dark',x-.004,x+.004,-.003,0,cw,ch,'y') if ch>cw+.05 else None)
ES0,ES1=W2(EF,-EW,EL),W2(EF,EW,EL)
wallrun(C1,[(ST0,ST1),(Lp,Rp),(ES0,ES1),(W2(EF,-4,EL),W2(EF,4,EL)),(W2(EF,-4,YK),W2(EF,4,YK))],CH,CW)
# 에스컬레이터 쪽 벽 두 장: 남쪽(내려온 곳, 가운데가 트임)과 북쪽(비스듬한 밑면이 내려와 닿는 낮은 벽)
def xr(y):                                                                    # 덩어리의 양 옆(EF의 x)
    g=C1.buffer(.02).intersection(LineString([W2(EF,-6,y),W2(EF,6,y)]));u=[float((np.array(p)-np.array(EF.o[:2]))@EF.ex[:2]) for q in getattr(g,'geoms',[g]) for p in q.coords];return u
xe=max(EB,EB+0.);X_=[-EB,EB];XO=[float((np.array(p)-EF.o[:2])@EF.ex[:2]) for p in np.array(C1.exterior.coords) if abs(float((np.array(p)-EF.o[:2])@EF.ey[:2])-EL)<.05];XN=[float((np.array(p)-EF.o[:2])@EF.ex[:2]) for p in np.array(C1.exterior.coords) if abs(float((np.array(p)-EF.o[:2])@EF.ey[:2])-YK)<.05]
G=PR.Fr(B,W2(EF,0,EL),EF.ey[:2],0.);sg=1 if G.ex[:2]@EF.ex[:2]>0 else -1
for a,b in((min(XO),-EW),(EW,max(XO))):
    a,b=sorted((sg*a,sg*b))
    if b-a>.02:G.quad('zjl_wall',(a,0,0),(b-a,0,0),(0,0,CW),res=.10,collide=True);G.quad('zjl_band',(a,0,CW),(b-a,0,0),(0,0,CH-CW),res=.12);G.box('zjl_dark',a,b,-.012,0,0,.10,'yZ')
ZK=2.50;YC=3.2;G=PR.Fr(B,W2(EF,0,YK),-EF.ey[:2],0.);sg=1 if G.ex[:2]@EF.ex[:2]>0 else -1;a,b=sorted((sg*min(XN),sg*max(XN)))
G.quad('zjl_wall',(a,0,0),(b-a,0,0),(0,0,ZK),res=.10,collide=True);G.box('zjl_dark',a,b,-.012,0,0,.10,'yZ')
SOF=sq(EF,-EB,EB+3 if EF.ex[0]>0 else EB,YC,YK) if EF.ex[0]>0 else sq(EF,-EB-3,EB,YC,YK);SOF=SOF.intersection(COR)
xa,xb=min(XN),max(XN);EF.quad('zjl_white',(xa,YK,ZK),(xb-xa,0,0),(0,YC-YK,CH-ZK),res=.10)             # 비스듬한 밑면(추정)
yw=float((np.array(W2(EF,xa,0))-EF.o[:2])@EF.ey[:2])
for x,s in((xa,1),(xb,-1)):                                                # 밑면 옆의 세모꼴 막음
    V=np.array([EF.p((x,YC,CH)),EF.p((x,YK,CH)),EF.p((x,YK,ZK))]);nn=EF.d((-s,0,0));f=[[0,1,2]] if np.cross(V[1]-V[0],V[2]-V[0])@nn>0 else [[0,2,1]];B.addfix('zjl_white',V,np.tile(nn,(3,1)),V[:,1:],f)
# ---- 바닥과 천장
FLO=unary_union([C1]);DKB=C1.difference(C1.buffer(-.24,join_style=2))
CL=[(16.4,70.4),(15.9,67.5),(11.62,50.),(13.2,29.9),(13.1,26.5),(13.7,22.8),(15.2,2.3),(14.7,-9.),(14.0,-15.2),(10.9,-19.),(11.3,-27.3),(13.6,-35.6),(20.,-36.7),(32.,-40.9),(34.9,-43.),(35.15,-48.6)];cl=LineString(CL)
def tan(s):p,q=np.array(cl.interpolate(max(0,s-.4)).coords[0]),np.array(cl.interpolate(min(cl.length,s+.4)).coords[0]);return (q-p)/np.hypot(*(q-p))
CB=[]
for s in np.arange(2.2,cl.length-1.,4.0):p=np.array(cl.interpolate(s).coords[0]);t=tan(s);n=np.array([-t[1],t[0]]);CB.append(LineString([p-n*7,p+n*7]).buffer(.17,cap_style=2).intersection(Point(p).buffer(6)))
DKB=unary_union([DKB]+[g.intersection(C1) for g in CB]);tl=[(16.75,70.5),(16.6,67.2),(12.4,50.),(13.95,29.9),(13.9,26.5),(14.5,22.8),(15.95,2.3),(15.45,-9.),(14.4,-15.9),(11.1,-19.4),(11.3,-27.3),(12.0,-34.4),(20.3,-37.2),(32.2,-41.5),(34.7,-43.4),(35.05,-47.6)]      # 노란 점자 블록: 가운데에서 동쪽으로 0.76m
TACL=LineString(tl).buffer(.15,cap_style=2,join_style=2).intersection(C1)
b0=C1.bounds;PF=Flat(0.,True,(b0[0]-.1,b0[1]-.1,b0[2]+.1,b0[3]+.1),.10);DKB=DKB.difference(TACL).difference(unary_union([LineString(q).buffer(.26,cap_style=2) for q in((ES0,ES1),(Lp,Rp),(ST0,ST1))]));PF.put('zjl_fl',C1.difference(DKB).difference(TACL),1.6);PF.put('zjl_dk',DKB,1.6);PF.put('zjl_tac',TACL,.3)
for q in polys(C1):v,f=tri(q);B.col.append(np.c_[v,np.zeros(len(v))][f])
PC=Flat(CH,False,(b0[0]-.1,b0[1]-.1,b0[2]+.1,b0[3]+.1),.12);PC.put('zjl_ceil',C1.difference(SOF),1.8)
G=PR.Fr(B,(np.array(ST0)+ST1)/2,(np.array(ST0)+ST1)/2-np.array(J_.p((66.8,-140.,0))[:2]),0.);w=np.hypot(*(np.array(ST1)-ST0));G.quad('zjl_wall',(-w/2,0,CS),(w,0,0),(0,0,CH-CS),res=.10)      # 중앙 통로 쪽 낮은 천장과의 턱(남쪽에서 보이는 면)
# ---- N5 발치 앞
wallrun(NP,[(a_,b_),NW_],CN,CN);b1=NP.bounds;QF=Flat(0.,True,(b1[0]-.1,b1[1]-.1,b1[2]+.1,b1[3]+.1),.08);nb=NP.difference(NP.buffer(-.24,join_style=2)).difference(unary_union([LineString([a_,b_]).buffer(.5,cap_style=2),LineString(NW_).buffer(.5,cap_style=2)]));QF.put('zjl_fl',NP.difference(nb),1.6);QF.put('zjl_dk',nb,1.6)
for q in polys(NP):v,f=tri(q);B.col.append(np.c_[v,np.zeros(len(v))][f])
QC=Flat(CN,False,(b1[0]-.1,b1[1]-.1,b1[2]+.1,b1[3]+.1),.10);QC.put('zjl_ceil',NP,1.8)
def head(a,b,z0,z1,inn):                                                     # 계단의 높은 천장과 만나는 턱
    a,b=np.array(a),np.array(b);m=(a+b)/2;d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]]);n=n if n@(np.array(inn)-m)>0 else -n;F=PR.Fr(B,m,n,0.);w=np.hypot(*(b-a));F.quad('zjl_white',(-w/2,0,z0),(w,0,0),(0,0,z1-z0),res=.10)
head(a_,b_,CN,4.70,NO);head(Lp,Rp,CH,4.70,SO)
# ---- 등: 통로를 가로지르는 네모난 등(1.7 x 0.45m, 4m 간격)
def light(p,t,z,w=.85,n_=2):
    F=PR.Fr(B,p,t,z);F.box('zjl_white',-w-.05,w+.05,-.27,.27,-.05,0,'xXyYz');[F.box('zjl_glow',-w,w,y-.05,y+.05,-.062,-.05,'xXyYz') for y in(-.16,0,.16)];c=F.p((0,0,-.14));u=F.ex[:2]
    for o in((-.45,.45) if n_==2 else (0,)):LAMPS.append((c[0]+u[0]*o,c[1]+u[1]*o,c[2],3))
for s in np.arange(1.2,cl.length-.8,4.0):
    p=np.array(cl.interpolate(s).coords[0]);t=tan(s)
    if C1.buffer(-1.0).contains(Point(p)) and not SOF.buffer(.6).contains(Point(p)):light(p,t,CH)
light((13.9,-29.5),(0,1),CH);light((16.,-33.5),(0,1),CH) if C1.buffer(-1).contains(Point(16.,-33.5)) else None
for a in(2.2,5.8):light(np.array(NO)+nd*(SYF+a),nd,CN,n_=1)
light(((NW_[0][0]+NW_[1][0])/2-1.2,(NW_[0][1]+NW_[1][1])/2),(1,0),CN,n_=1)
for o,z in((-1.,2.4),(1.,2.4)):p=G.p((o,-1.5,0));LAMPS.append((p[0],p[1],z,3))          # 이웃에서 넘어오는 빛(보이지 않는 등. 추정)
for p in(W2(SF,-.7,SYF-1.2),W2(SF,.7,SYF-1.2),W2(EF,-.9,EL-.7),W2(EF,.9,EL-.7),W2(NF,-.7,SYF-1.),W2(NF,.7,SYF-1.)):LAMPS.append((*p,2.6,3))
for F_ in(SF,NF):
    for x in(-.8,.8):LAMPS.append((*W2(F_,x,SYF-1.3),5.0,3))                  # 계단 쪽에서 보이는 턱의 윗면
# ---- 광고와 안내판
def onw(k,y,side,w,h,z,mat='zjl_ad',uv=None):
    """통로의 곧은 벽에 붙임. side: 1 동쪽, -1 서쪽"""
    P_=ES_[::-1] if side>0 else WS_
    for a,b in zip(P_,P_[1:]):
        if b[1]<y<=a[1]:break
    a,b=np.array(a),np.array(b);t=(a[1]-y)/(a[1]-b[1]);p=a+(b-a)*t;d=(b-a)/np.hypot(*(b-a));n=np.array([d[1],-d[0]]);n=n if n[0]*side<0 else -n;F=PR.Fr(B,p,n,0.)
    F.box('zjl_steel',-w/2-.05,w/2+.05,-.05,0,z-.05,z+h+.05,'xXyzZ');F.quad(mat,(-w/2,-.053,z),(w,0,0),(0,0,h),uv=uv,sub=(max(2,int(w/.5)),3))
for y,s,k in((41.2,1,'ad3'),(44.6,1,'ad1'),(40.3,-1,'ad6'),(43.4,-1,'ad2'),(47.2,-1,'ad4'),(47.6,1,'ad5'),(33.0,1,'ad2'),(18.6,-1,'ad1'),(14.4,-1,'ad3'),(9.4,-1,'ad5'),(17.6,1,'ad4'),(12.4,1,'ad6'),(4.6,1,'ad1'),(-2.6,-1,'ad2')):onw(k,y,s,1.95,1.21,1.12,uv=AP[k])
F=PR.Fr(B,jp_(68.35,-141.),J_.d((0,-1,0))[:2]*-1 if 0 else np.array(jp_(68.35,-100.))-np.array(jp_(68.35,-141.)),0.);s_=1 if F.ex[:2]@J_.ex[:2]>0 else -1;c=s_*.55;F.box('zjl_red',c-.4,c+.4,-.05,0,0,2.4,'xXyZ',res=.12);F.quad('zjl_at',(-.6,-.02,2.45),(1.2,0,0),(0,0,.30),uv=AL['wc']);LAMPS.append((*jp_(68.35,-139.6),2.7,3))      # 옮긴 붉은 문과 화장실 표지
onw('ge',36.0,1,3.1,1.37,1.06,'zjl_at',AL['ge']);onw('gw',35.6,-1,3.1,1.37,1.06,'zjl_at',AL['gw'])
F=PR.Fr(B,(np.array(Lp)+Rp)/2,SD,0.);F.quad('zjl_at',(-.8,-.02,CH+.25),(1.6,0,0),(0,0,.64),uv=AL['n56'],sub=(3,1));F=PR.Fr(B,W2(EF,0,EL),EF.ey[:2],0.)
G2=PR.Fr(B,(np.array(a_)+b_)/2,nd,0.);G2.box('zjl_dark',-.95,.95,-.12,-.04,CN-.42,CN-.02,'xXyYz');G2.quad('zjl_at',(-.9,-.125,CN-.40),(1.8,0,0),(0,0,.354),uv=AL['n78'],sub=(3,1))
# ---- 검사용 외곽
OUTZ=unary_union([C1,NP.buffer(0),Polygon([(1.2,157.),(1.2,157.003),(-14.,157.003),(-14.,60.),(14.,60.),(14.,60.003),(-13.997,60.003),(-13.997,157.)])]);OUTZ=max(polys(OUTZ),key=lambda q:q.area) if OUTZ.geom_type!='Polygon' else OUTZ
OUTZ=Polygon(OUTZ.exterior)                                                 # 두 곳은 다른 구역을 거쳐야 오갈 수 있다. 외곽이 하나여야 해서 폭 3mm 띠로 잇는다
RAISEDZ=[(0.,False,C1),(0.,False,NP)]
