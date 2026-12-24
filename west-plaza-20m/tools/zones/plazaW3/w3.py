"""서쪽 지하광장 북쪽(plaza_W3) 한 구역만 따로 짓는다. 이웃 파일은 건드리지 않는다.
쓰는 법: WORK=<임시 폴더> python3 w3.py <국교성 실내지도 폴더> <옛 plaza_W3가 있는 data 폴더> <이웃이 있는 data 폴더>
옛 모형에서 건물선 동쪽(가게, 메트로 쪽 돌바닥)과 북쪽 계단만 그대로 가져오고 나머지는 새로 짓는다. 빛은 모두 새로 굽는다(bake_w3.py).
좌표 x 동, y 북, z 위(m), 지은 높이. [확인] 실내지도, [계산] 사진의 방위로 계산, [추정]"""
import numpy as np,os,sys,json,pickle
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,HERE+'/../..']
import shapefile,mapbox_earcut as earcut
from pyproj import Transformer
from shapely.geometry import Polygon,Point,LineString,box,MultiPoint
from shapely.ops import unary_union
from shapely.affinity import translate
from shapely.prepared import prep
import mesh;from mesh import Builder
from kit import Fr
import importlib.util as _iu
_sp=_iu.spec_from_file_location('placed',HERE+'/../../../props/props.py');PP=_iu.module_from_spec(_sp);_sp.loader.exec_module(PP)
SHP,OLD,NB=sys.argv[1:4];A=json.load(open(HERE+'/atlas.json'))
T=Transformer.from_crs(4326,6677,always_xy=True);ox,oy=T.transform(139.7006,35.6896)
def load(k):
    o=[]
    for q in shapefile.Reader(f'{SHP}/ShinjukuTerminal_B1_{k}',encoding='utf-8').iterShapeRecords():
        g=q.shape
        if g.points:
            p=np.array([T.transform(*p[:2]) for p in g.points])-(ox,oy);r=list(getattr(g,'parts',[0]))+[len(p)];o.append((q.record.as_dict().get('category'),[p[a:b] for a,b in zip(r,r[1:])]))
    return o
H=2.90;CAM=(-119.0,199.56);YB=196.;bl=lambda y:-113.9+(y-190)*.1816
B=Builder();LAMPS=[];R=np.random.default_rng(33);RES=.05
x2=lambda a,b:a[0]*b[1]-a[1]*b[0]
def polys(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1e-4]
def tri(p):
    rg=[np.array(p.exterior.coords)[:-1]]+[np.array(r.coords)[:-1] for r in p.interiors];v=np.concatenate(rg);return v,earcut.triangulate_float64(v,np.cumsum([len(r) for r in rg]).astype('u4')).reshape(-1,3).astype(int)
FUV=lambda v:np.c_[(v[:,1]-CAM[1]-.39)/(5*.665),(v[:,0]-CAM[0]-.05)/(6*.52)]             # 이웃 구역과 이어지는 바닥 줄눈
def flat(mat,g,z,up=True,uv=None,uvm=1.,res=RES,collide=False,cell=14.):
    """수평면. 칸마다 라이트맵 한 장(칸 가장자리는 같은 자리를 재서 이음매가 없다)"""
    uv=uv or (lambda v:v/uvm)
    if g.is_empty:return
    X0,Y0,X1,Y1=g.bounds
    for i in range(int(X0//cell),int(X1//cell)+1):
        for j in range(int(Y0//cell),int(Y1//cell)+1):
            for p in polys(g.intersection(box(i*cell,j*cell,(i+1)*cell,(j+1)*cell))):
                v,f=tri(p);x0,y0,x1,y1=p.bounds;V=np.c_[v,np.full(len(v),z)];n=np.tile([0,0,1. if up else -1.],(len(v),1));LM=None
                if res and min(x1-x0,y1-y0)>.12:
                    c=B.plane_chart((x0,y0,z),(x1-x0,0,0),(0,y1-y0,0),res) if up else B.plane_chart((x0,y1,z),(x1-x0,0,0),(0,y0-y1,0),res);a,b=(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0);LM=B.cuv(c,a,b if up else 1-b)
                B.addfix(mat,V,n,uv(v),f,LM,collide)
def wall(mat,p,q,z0,z1,res=RES,uvm=1.,collide=True,uv=None):
    """p에서 q로 갈 때 오른쪽을 보는 벽"""
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p))
    if L<.01:return
    n=max(1,int(np.ceil(L/14)))
    for i in range(n):B.quad(mat,(*(p+(q-p)*i/n),z0),(*((q-p)/n),0),(0,0,z1-z0),res,uvm,uv,collide)
# ================= 옛 모형에서 가져올 것
def unit(d,n):
    j=json.load(open(f'{d}/{n}.json'));b=open(f'{d}/{n}.bin','rb').read();o={}
    g=lambda s,k,t='<f4',w=3:np.frombuffer(b,t,s[k][1]//np.dtype(t).itemsize,s[k][0]).reshape(-1,w)
    for s in j['surfaces']:
        v,nn=g(s,'v'),g(s,'nm');o[s['name']]=dict(v=np.c_[v[:,0]-120,200-v[:,2],v[:,1]].astype(float),n=np.c_[nn[:,0],-nn[:,2],nn[:,1]].astype(float),uv=g(s,'uv',w=2).astype(float),lm=g(s,'uv2',w=2).astype(float),f=g(s,'i','<i4')[:,::-1].astype(int))
    c=np.frombuffer(b,'<f4',j['collision'][1]//4,j['collision'][0]).reshape(-1,3,3).astype(float);return j,o,np.stack([c[...,0]-120,200-c[...,2],c[...,1]],-1)
OJ,OM,OC=unit(OLD,'plaza_W3')
STN=np.array([(-121.22,210.43),(-117.89,209.77),(-116.47,216.96),(-119.8,217.61)])            # 출구 1 계단
SBOX=prep(Polygon(STN).buffer(2.4,join_style=2));SCR=np.array([-116.99,202.09])
east=lambda c:c[:,0]>bl(c[:,1])-.34
def stbox(c):return np.array([SBOX.contains(Point(p)) for p in c[:,:2]],bool) if len(c) else np.zeros(0,bool)
CEILM={'ceil','seam','groove','cone','coneoff','trim','lamp','dark'}
kept=0
for m,g in OM.items():
    if m=='tactile':continue
    c=g['v'][g['f']].mean(1);k=east(c)
    if m in CEILM:k&=c[:,0]>bl(c[:,1])+.02
    else:
        k|=stbox(c)&~((c[:,2]>2.75)&(m[:5]=='prop_')&(c[:,2]<3.2)&(np.hypot(c[:,0]+119.8,c[:,1]-210.)>1.6))&(m not in('floor','green','panel','ad','gloss','granite'))&~((np.hypot(c[:,0]+120.8,c[:,1]-216.7)<1.1)&(m[:5]!='prop_'))
        k|=np.hypot(c[:,0]-SCR[0],c[:,1]-SCR[1])<1.
    if m not in('floor','tactile','white')and m not in CEILM:                                     # 이웃 W4의 기둥 둘과 안내대가 경계에 걸쳐 있다: 이쪽 반을 그대로 둔다
        k|=(c[:,1]<197)&(c[:,2]>.001)&(c[:,2]<2.88)&((np.hypot(c[:,0]+124.7,c[:,1]-195.53)<1.02)|(np.hypot(c[:,0]+130.41,c[:,1]-195.12)<1.02)|((abs(c[:,0]+123.55)<.45)&(m[:5]=='prop_')))
    if m[:5]=='prop_':k|=(c[:,0]>bl(c[:,1])-1.75)&(c[:,1]>204)&(c[:,1]<222.7)&(c[:,2]<2.4)      # 가게 앞에 내놓은 매대는 통째로
    F=g['f'][k]
    if not len(F):continue
    kept+=len(F);u,iv=np.unique(F,return_inverse=True);F=iv.reshape(-1,3);v,n,uv,lm=(g[q][u] for q in('v','n','uv','lm'));LM=np.full((len(v),2),-1.)
    if (lm[:,0]>=0).any():                                                                    # 옛 라이트맵 면: 이어진 덩어리마다 새 차트
        from scipy.sparse import csr_matrix;from scipy.sparse.csgraph import connected_components
        L=connected_components(csr_matrix((np.ones(2*len(F)),(np.r_[F[:,0],F[:,0]],np.r_[F[:,1],F[:,2]])),shape=(len(v),)*2),False)[1]
        for q in np.unique(L[lm[:,0]>=0]):
            w=np.flatnonzero(L==q);N=n[w[0]]
            if np.abs(n[w]-N).max()>.02:continue
            a=np.array([-N[1],N[0],0.]) if abs(N[2])<.9 else np.array([1.,0,0]);a/=np.linalg.norm(a);b=np.cross(N,a);P=np.c_[v[w]@a,v[w]@b];lo,hi=P.min(0),P.max(0);d=np.maximum(hi-lo,1e-3)
            if min(d)<.10 or max(d)>150:continue
            o=v[w[0]]+a*(lo[0]-P[0,0])+b*(lo[1]-P[0,1]);ch=B.plane_chart(o,a*d[0],b*d[1],RES if max(d)<60 else .12);LM[w]=B.cuv(ch,(P[:,0]-lo[0])/d[0],(P[:,1]-lo[1])/d[1])
    B.add(m,v,n,uv,LM,F)
c=OC.mean(1);k=east(c)|stbox(c)|(np.hypot(c[:,0]-SCR[0],c[:,1]-SCR[1])<1.)|((c[:,0]>bl(c[:,1])-1.75)&(c[:,1]>208)&(c[:,1]<222.7)&(OC[...,2].max(1)>.1)&(OC[...,2].max(1)<2.));k|=(OC[...,2].max(1)>.1)&(c[:,1]<197)&((np.hypot(c[:,0]+124.7,c[:,1]-195.53)<1.1)|(np.hypot(c[:,0]+130.41,c[:,1]-195.12)<1.1)|(abs(c[:,0]+123.55)<.5));k&=~((OC[...,2].max(1)<.01)&(c[:,0]<bl(c[:,1])));B.col.append(OC[k])
for l in OJ['lamps']:
    x,y,z=l[0]-120,200-l[2],l[1]
    if z>2.95 or z<2.5:LAMPS.append((x,y,z,2 if z<2.5 else 3))
print('가져온 세모',kept)
# ================= 평면
CURB=np.array([(-151.5,178),(-153.7,201.5),(-154.5,206),(-156.8,211),(-160,214.4),(-162.3,215.9),(-165,216.9),(-168.7,217.2),(-172,217.05),(-198,215.2)])      # [확인]
def smooth(P,n=3):
    for _ in range(n):P=np.r_[P[:1],np.stack([P[:-1]*.75+P[1:]*.25,P[:-1]*.25+P[1:]*.75],1).reshape(-1,2),P[-1:]]
    return P
def dense(P,s):
    l=LineString(P);n=max(2,int(l.length/s)+1);return np.array([l.interpolate(i/(n-1),normalized=True).coords[0] for i in range(n)])
CS=dense(smooth(CURB,2),.5);CL=LineString(CS)
XW=-178.;XE=-198.                                                                             # 서쪽 회랑의 셔터 자리[추정], 그 뒤로 보이는 끝
nw=lambda x:237.12+(x+124.85)*(237.12-234.05)/(168.-124.85)                                    # 북쪽 벽선 [확인]
NP=np.array([(-124.85,237.12),(-123.62,243.9),(-123.0,247.),(-121.7,254.4),(-120.6,262.)])        # 북쪽 통로의 서쪽 벽
YG,YE=237.6,258.                                                                              # 북쪽 통로의 셔터와 보이는 끝 [추정]
WALK=Polygon([*CS[CS[:,1]>=YB-3],(XE,nw(XE)),(-124.85,237.12),*NP[1:4],(np.interp(YE,NP[:,1],NP[:,0]),YE),(bl(YE),YE),(bl(YB-3),YB-3)]).buffer(0)
WALK=WALK.intersection(box(XE,YB,0,YE))
SP=load('Space');FX=[p[0] for c,p in load('Fixture')];TW=[p[0] for c,p in load('TWSILine')]
def sp(c,pt):return next(Polygon(p[0]) for k,p in SP if k==c and Polygon(p[0]).buffer(.05).contains(Point(pt)))
# 화장실 덩어리 [확인: 외곽]. 앞면을 파서 들어간 자리를 만든다
TOI=Polygon([(-150.95,218.60),(-132.43,219.93),(-132.55,222.03),(-131.75,222.10),(-131.95,225.45),(-132.05,225.5),(-132.15,226.92),(-148.13,225.80),(-147.80,221.20),(-151.10,220.95)])
S11=np.array([(-131.82,222.33),(-131.98,225.24),(-140.2,224.65),(-140.0,221.75)]);S12=np.array([(-130.52,232.64),(-130.73,236.10),(-136.38,235.74),(-136.15,232.26)])      # 아래쪽 두 점이 먼저
BLK=[TOI,Polygon(S12)]
COLS=[]                                                                                      # x, y, r, 종류
for p in FX:
    P=Polygon(p);x,y=P.centroid.coords[0];w=P.bounds[2]-P.bounds[0]
    if not(XE<x<bl(y)+.2 and 195.5<y<YE and w<3) or P.area<.3:continue
    if np.hypot(x+117.06,y-195.42)<.3:x,y=-117.4,196.4                                         # [계산] 옛 모형과 같은 자리
    if y<YB or any(q.buffer(.2).contains(Point(x,y)) for q in BLK):continue
    rr=w/2;COLS.append((x,y,.90,'g') if (len(p)>10 and rr<.8) or np.hypot(x+140.35,y-204.9)<.5 else (x,y,.99,'w') if rr>.9 else (x,y,.75,'w'))
print('기둥',[(round(a,1),round(b,1),r,k) for a,b,r,k in COLS])
BW=[((-167.3,219.05),(-172.6,218.62)),((-172.95,218.585),(-179.6,218.05))]                         # 북쪽 연석의 광고 벽 [확인: 자리]
BC=[(-166.72,218.78),(-172.62,218.42),(-180.4,217.82)]
for x,y in BC:COLS.append((x,y,.62,'w'))
# ================= 바닥
flat('floor',WALK.difference(unary_union(BLK)),0,uv=FUV,collide=True)
ROAD=box(XE,YB,-150,217.4).difference(WALK).difference(box(XE,YB,XW,213.45))
flat('zg_asph',ROAD,-.02,uvm=6.,res=.08,collide=True)
def off(P,d):
    P=np.asarray(P,float);t=np.gradient(P,axis=0);t/=np.hypot(*t.T)[:,None];return P+np.c_[-t[:,1],t[:,0]]*d
CR=CS[(CS[:,1]>=YB-.01)];CR=np.r_[[CL.interpolate(CL.project(Point(-153.2,YB))).coords[0]],CR];CR[0,1]=YB;CD=dense(CR,.5)                      # 진행 방향(남->서)에서 왼쪽이 차도
def ribbon(mat,P,d0,d1,z0,z1,res=None,uvm=1.,nz=1):
    """길을 따라가는 띠. d는 왼쪽(차도)으로 잰 거리"""
    a,b=off(P,d0),off(P,d1);n=len(P);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];V=np.r_[np.c_[a,np.full(n,z0)],np.c_[b,np.full(n,z1)]];w=np.hypot(d1-d0,z1-z0)
    t=np.gradient(P,axis=0);t/=np.hypot(*t.T)[:,None];l=np.c_[-t[:,1],t[:,0]];nn=np.array([-(z1-z0),d1-d0])/w;N=np.c_[l*nn[0],np.full(n,nn[1])]*nz*(1 if d1>=d0 or nz<0 else 1)
    UV=np.r_[np.c_[L/uvm,np.zeros(n)],np.c_[L/uvm,np.full(n,w/uvm)]];F=[f for i in range(n-1) for f in([i,i+1,i+n+1],[i,i+n+1,i+n])];B.addfix(mat,V,np.r_[N,N],UV,F)
ribbon('granite',CD,-.30,-.012,.003,.003,uvm=1.);ribbon('granite',CD,-.012,.0,.003,-.004);ribbon('granite',CD,.0,.004,-.004,-.03)
for k in np.arange(0,LineString(CD).length,1.0):                                               # 연석 토막의 틈
    p=np.array(LineString(CD).interpolate(k).coords[0]);q=np.array(LineString(CD).interpolate(k+.05).coords[0]);t=(q-p)/max(1e-6,np.hypot(*(q-p)));n=np.array([t[1],-t[0]])
    B.quad('dark',(*(p+n*.30),.0035),(*(-n*.30),0),(*(t*.004),0)) if (x2(-n,t)>0) else B.quad('dark',(*p,.0035),(*(n*.30),0),(*(t*.004),0))
def paint(P,w,z=-.017,mat='paint'):
    P=np.asarray(P,float);ribbon(mat,dense(P,.6),-w/2,w/2,z,z)
def pquad(o,u,l,w,z=-.017,mat='paint'):
    u=np.array(u,float);u/=np.hypot(*u);n=np.array([-u[1],u[0]]);o=np.array(o,float);B.quad(mat,(*(o-n*w/2),z),(*(u*l),0),(*(n*w),0),sub=(max(1,int(l/.5)),1))
ln=LineString(off(CD,2.55));paint(np.array(ln.coords)[2:],.12)                                    # 차로의 흰 선(택시 줄) [추정]
for k in np.arange(3,ln.length-2,5.2):
    p=np.array(ln.interpolate(k).coords[0]);q=np.array(CL.interpolate(CL.project(Point(p))).coords[0]);pquad(p,q-p,2.1,.10)
o2=dense(off(CD,6.2),.5)
for i in range(3,len(o2)-6,9):paint(o2[i:i+5],.12)                                             # 가운데 점선
# 바닥의 금속 이음 덮개 [계산]: 초록 기둥에서 서쪽 흰 기둥까지
a_,b_=np.array([-141.25,204.86]),np.array([-151.2,204.13]);u_=(b_-a_)/np.hypot(*(b_-a_));n_=np.array([-u_[1],u_[0]]);L_=np.hypot(*(b_-a_))
for s0,s1,m,z in((-.055,-.012,'steel',.004),(-.012,.012,'blackm',.0015),(.012,.055,'steel',.004)):B.quad(m,(*(a_+n_*s0),z),(*(u_*L_),0),(*(n_*(s1-s0)),0),sub=(20,1))
for t in np.arange(.15,L_,.45):
    for s in(-.034,.034):c=a_+u_*t+n_*s;B.lathe('dark',*c,[(.005,.0045),(0,.0045)],6)
# 배수 구멍과 점검 뚜껑 [추정]
def lid(x,y,ang,w,mat='steel',z=.003):
    F=Fr(B,(x,y),(np.cos(ang),np.sin(ang)));
    for a in((-w/2,w/2,-w/2,-w/2+.006),(-w/2,w/2,w/2-.006,w/2),(-w/2,-w/2+.006,-w/2,w/2),(w/2-.006,w/2,-w/2,w/2)):F.quad('steel',(a[0],a[2],z+.0006),(a[1]-a[0],0,0),(0,a[3]-a[2],0))
    for sx in(-1,1):F.box('dark',sx*w*.36-.02,sx*w*.36+.02,-.006,.006,z+.0004,z+.0008,'Z')
FL_A=np.arctan2(.665,0)
for x,y in((-133.41,201.),(-143.57,209.6),(-126.8,221.4),(-148.0,229.4),(-115.7,232.0)):lid(x,y,0,.62)
for x,y in((-156.2,199.2),(-158.8,209.5),(-166.5,214.6)):                                          # 차도 맨홀과 격자 배수구
    B.lathe('zg_kerb',x,y,[(.36,-.016),(.30,-.015)],36);B.lathe('mbase',x,y,[(.30,-.015),(0,-.015)],36)
    for k in range(-3,4):h=np.sqrt(max(0,.27**2-(k*.075)**2));B.box('dark',(x,y+k*.075,-.0148),(h,0),(0,.012),.0006)
for k in np.arange(4,LineString(CD).length-3,9.):
    p=np.array(ln.interpolate(min(k,ln.length-1)).coords[0]);q=np.array(CL.interpolate(CL.project(Point(p))).coords[0]);f=(p-q)/np.hypot(*(p-q));F=Fr(B,q+f*.04,-f,-.018);F.quad('mbase',(-.45,-.0,.0006),(.9,0,0),(0,-.32,0)) if 0 else None
    G=Fr(B,q+f*.05,f,-.018);G.box('mbase',-.45,.45,-.32,0,0,.002,'Z');[G.box('dark',x,x+.022,-.29,-.03,.002,.0024,'Z') for x in np.arange(-.42,.42,.045)]
# ================= 점자 블록 [확인: 선], 돌기 모양은 규격
SOL=unary_union([b.buffer(.12) for b in BLK]+[Point(x,y).buffer(r+.1) for x,y,r,_ in COLS]+[Polygon(STN).buffer(.12)]);TACS=[];SEG=[]
for p in TW:
    for a,b in zip(p,p[1:]):
        l=LineString([a,b]).intersection(WALK.intersection(box(-300,YB,0,300)).buffer(.02))
        for l in getattr(l,'geoms',[l]):
            if l.geom_type=='LineString' and l.length>.3:SEG.append((np.array(l.coords[0]),np.array(l.coords[-1])))
ENDS=[e for s in SEG for e in s]
def tacblock(c,d,dots):
    n=np.array([-d[1],d[0]])
    if SOL.contains(Point(c)) or c[0]>bl(c[1])-.1 or any(np.hypot(*(c-t))<.27 for t in TACS[-400:]) and not dots:return
    TACS.append(c);B.box('tactile',(*c,0),d*.1485,n*.1485,.004,uvm=.6)
    if dots:
        for i in range(5):
            for j in range(5):o=c+d*(i-2)*.055+n*(j-2)*.055;B.lathe('tactile',*o,[(.0135,.004),(.0075,.0088),(0,.0092)],8)
    else:
        for j in range(4):
            o=c+n*(-.1125+.075*j);r=[(-.0135,.004),(-.009,.0085),(.009,.0085),(.0135,.004)]
            for (s0,z0),(s1,z1) in zip(r,r[1:]):B.quad('tactile',(*(o-d*.135+n*s0),z0),(*(d*.27),0),(*(n*(s1-s0)),z1-z0),uvm=.6)
            for e in(1,-1):B.quad('tactile',(*(o+d*.135*e-n*.0135*e),.004),(*(n*.027*e),0),(*(d*.006*e),.0045),uvm=.6) if 0 else None
for a,b in SEG:                                                                                 # 갈림과 끝은 점형, 나머지는 선형
    L=np.hypot(*(b-a));d=(b-a)/L;n=int(L/.30);s0=(L-n*.3)/2+.15
    for i in range(n):
        c=a+d*(s0+i*.3);cr=any(np.hypot(*(c-e))<.36 for e in ENDS) or any(abs(x2(q-p,c-p))/max(1e-6,np.hypot(*(q-p)))<.16 and LineString([p,q]).distance(Point(c))<.16 and abs(np.dot((q-p)/np.hypot(*(q-p)),d))<.8 for p,q in SEG)
        tacblock(c,d,cr)
print('점자',len(TACS))
# ================= 기둥
def arcbox(mat,x,y,r,a0,a1,z0,z1,d,seg,res=None,uv=None,side=True):
    """기둥 표면에 붙은 휜 판: 앞면과 네 옆면"""
    B.lathe(mat,x,y,[(r+d,z0),(r+d,z1)],seg,a0=a0,a1=a1,res=res,uv=uv)
    if side:
        for A_,Z in(((r,z0),(r+d,z0)),((r+d,z1),(r,z1))):B.lathe(mat,x,y,[A_,Z],seg,a0=a0,a1=a1)
        for a,s in((a0,-1),(a1,1)):
            c,q=np.cos(a),np.sin(a);V=[[x+(r)*c,y+(r)*q,z0],[x+(r+d)*c,y+(r+d)*q,z0],[x+(r+d)*c,y+(r+d)*q,z1],[x+r*c,y+r*q,z1]];B.addfix(mat,V,np.tile([-q*s,c*s,0],(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
ADK=['ad0','ad1','ad3','ad5','ad2','ad4']
def adcol(x,y,r,q0,i,first=False):
    """초록 광고 기둥. 높이 나눔 [확인: 사인계획 치수도], 네 장 판과 세로 홈, 가로 홈 세 줄, 문 모양 틀은 [계산: 사진]"""
    S=22;e=.013/r;D=.016
    B.lathe('dark',x,y,[(r-.05,0),(r-.05,.10)],48);B.lathe('steel',x,y,[(r-.045,.0),(r-.045,.085)],48,res=.06);B.lathe('dark',x,y,[(r-.05,.10),(r,.10)],48)
    B.lathe('pz_gd',x,y,[(r-D,.10),(r-D,H)],64)                                                  # 홈 바닥
    for k in range(4):
        a0,a1=q0+k*np.pi/2+e,q0+(k+1)*np.pi/2-e;am=(a0+a1)/2
        def P(m,z0,z1,rr=r,res=.03,uv=None):B.lathe(m,x,y,[(rr,z0),(rr,z1)],S,a0=a0,a1=a1,res=res,uv=uv)
        def lip(za,zb,ra,rb,m='green'):B.lathe(m,x,y,[(ra,za),(rb,zb)],S,a0=a0,a1=a1)
        lip(.10,.104,r-.004,r);P('green',.104,.497);lip(.497,.505,r,r-.010);P('panel',.505,1.015,r-.010,None,None);lip(1.015,1.023,r-.010,r)
        for z in(1.055,2.335,2.415,2.495):lip(z,z,r,r-.012,'pz_gd');lip(z+.012,z+.012,r-.012,r,'pz_gd')     # 가로 홈
        zz=[1.023,1.055,1.067,2.335,2.347,2.415,2.427,2.495,2.507,2.592]
        for z0,z1 in((zz[0],zz[1]),(zz[4],zz[5]),(zz[6],zz[7]),(zz[8],zz[9])):P('green',z0,z1)
        h=.62;ha=.545;z0,z1=1.115,2.285;g=.004/r                                                 # 문 틀(4mm 틈)과 광고 창
        for b0,b1 in((a0,am-h),(am-h+g,am-ha),(am+ha,am+h-g),(am+h,a1)):B.lathe('green',x,y,[(r,zz[2]),(r,zz[3])],max(3,int(S*(b1-b0)/(a1-a0))),a0=b0,a1=b1,res=.03)
        for za,zb in((zz[2],z0),(z0+.004,1.185),(2.215,z1-.004),(z1,zz[3])):B.lathe('green',x,y,[(r,za),(r,zb)],16,a0=am-ha,a1=am+ha,res=.03)
        arcbox('steel',x,y,r-.002,am-ha,am+ha,1.185,1.194,.008,14);arcbox('steel',x,y,r-.002,am-ha,am+ha,2.206,2.215,.008,14)
        for s in(-1,1):arcbox('steel',x,y,r-.002,am+s*ha-(.010/r if s>0 else 0),am+s*ha+(.010/r if s<0 else 0),1.185,2.215,.008,1)
        B.lathe('pz_ad',x,y,[(r+.001,1.194),(r+.001,2.206)],16,a0=am-ha+.010/r,a1=am+ha-.010/r,uv=A[ADK[0 if first and k==0 else (i*3+k)%6]])
        t=am+ha+.045;c,q=np.cos(t),np.sin(t)                                                     # 열쇠 구멍
        for zk in(1.52,1.88):F=Fr(B,(x+r*c,y+r*q),(c,q),zk);f=np.linspace(0,2*np.pi,13);V=[F.p((.011*np.cos(w),-.002,.011*np.sin(w))) for w in f[:-1]]+[F.p((0,-.003,0))];B.addfix('steel',V,np.tile([c,q,0],(13,1)),np.zeros((13,2)),[[j,(j+1)%12,12] for j in range(12)]);F.box('dark',-.0015,.0015,-.0035,-.003,-.006,.006,'y')
        lip(2.592,2.600,r,r-.010);u=A['head'];P('pz_hdg' if first else 'panel',2.600,2.790,r-.010,None,(u[0]+(u[2]-u[0])*(k+.02)/4,u[1],u[0]+(u[2]-u[0])*(k+.98)/4,u[3]) if first else None);lip(2.790,2.798,r-.010,r);P('green',2.798,2.868);lip(2.868,2.868,r,r-D,'pz_gd')
        for a,s in((a0,1),(a1,-1)):                                                              # 세로 홈의 옆면
            c,q=np.cos(a),np.sin(a);V=[[x+(r-D)*c,y+(r-D)*q,.10],[x+r*c,y+r*q,.10],[x+r*c,y+r*q,2.868],[x+(r-D)*c,y+(r-D)*q,2.868]];B.addfix('pz_gd',V,np.tile([q*s,-c*s,0],(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
def whitecol(x,y,r,q0=.45):
    """흰 기둥: 반들거리는 큰 판 네 장 x 세 단, 6mm 틈 [계산: 사진, 도면]"""
    S=20;g=.006;B.lathe('granite',x,y,[(r+.006,0),(r+.006,.095),(r-.01,.10)],64,res=.05);B.lathe('pz_gd',x,y,[(r-.012,.1),(r-.012,H)],48)
    zs=[.10,1.29,2.49,H]
    for z0,z1 in zip(zs,zs[1:]):
        for k in range(4):
            a0,a1=q0+k*np.pi/2+g/r/2,q0+(k+1)*np.pi/2-g/r/2;za,zb=z0+g/2,z1-(g/2 if z1<H else .02)
            B.lathe('gloss',x,y,[(r,za+.003),(r,zb-.003)],S,a0=a0+.003/r,a1=a1-.003/r,res=RES)
            for p,q in(((r-.012,za),(r-.003,za)),((r-.003,za),(r,za+.003)),((r,zb-.003),(r-.003,zb)),((r-.003,zb),(r-.012,zb))):B.lathe('gloss',x,y,[p,q],S,a0=a0,a1=a1)
            for a,s in((a0,-1),(a1,1)):
                c,w=np.cos(a),np.sin(a);b=a-s*.003/r;c2,w2=np.cos(b),np.sin(b);V=[[x+(r-.012)*c,y+(r-.012)*w],[x+(r-.003)*c,y+(r-.003)*w],[x+r*c2,y+r*w2]]
                for p,q,n in((V[0],V[1],(-w*s,c*s,0)),(V[1],V[2],((c-w*s)*.707,(w+c*s)*.707,0))):B.addfix('gloss',[[*p,za],[*q,za],[*q,zb],[*p,zb]],np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
FACE=.35
for i,(x,y,r,k) in enumerate(COLS):
    if k=='g':adcol(x,y,r,np.arctan2(203.37-y,-137.85-x)+.35 if np.hypot(x+140.35,y-204.9)<.5 else np.radians(17+R.integers(-3,4)),i,np.hypot(x+140.35,y-204.9)<.5)
    else:whitecol(x,y,r)
    t=np.linspace(0,2*np.pi,17);p=np.c_[x+(r+.02)*np.cos(t),y+(r+.02)*np.sin(t)]
    for a,c in zip(p,p[1:]):B.col.append(np.array([[[*a,0],[*c,0],[*c,2.9]],[[*a,0],[*c,2.9],[*a,2.9]]]))
def oncol(x,y,r,az,mat,key,w,z0,h,frame=True):
    """둥근 기둥에 붙인 휜 안내판. az: 바라보는 방위(동쪽 0, 반시계, 라디안)"""
    a=w/r/2
    if frame:arcbox('steel',x,y,r,az-a-.012/r,az+a+.012/r,z0-.012,z0+h+.012,.012,10)
    B.lathe(mat,x,y,[(r+.0145,z0),(r+.0145,z0+h)],12,a0=az-a,a1=az+a,uv=A[key])
def col(x,y):return min(COLS,key=lambda c:np.hypot(c[0]-x,c[1]-y))
at=lambda c,px,py:np.arctan2(py-c[1],px-c[0])
c=col(-152,204.1);oncol(*c[:3],at(c,-139,204.6),'pz_at','orange',.33,1.02,.86);oncol(*c[:3],at(c,-139,204.6)+1.35,'pz_at','smoke',.36,1.45,.36)
c=col(-152.7,214.6);oncol(*c[:3],at(c,-141.6,204),'pz_at','blue',.60,.95,.92);oncol(*c[:3],at(c,-141.6,204)+1.15,'pz_at','note0',.42,1.05,.60)
c=col(-142.2,231.4);oncol(*c[:3],-1.2,'pz_at','note2',.42,1.05,.60)
c=col(-114.9,207.2);oncol(*c[:3],2.9,'pz_at','smoke',.36,1.5,.36)
c=col(-112.3,220.9);oncol(*c[:3],-2.6,'pz_at','blue',.60,.95,.92)
c=col(-158.9,219.5);oncol(*c[:3],-.4,'pz_at','note1',.42,1.05,.60);oncol(*c[:3],-.4+.62,'pz_at','note0',.42,1.05,.60)
# ================= 벽 덩어리: 화장실, 승강기, 안내소
E1=(np.array([-132.43,219.93])-np.array([-150.95,218.60]));LS=np.hypot(*E1);E1/=LS;NS=np.array([E1[1],-E1[0]]);SW=np.array([-150.95,218.60])     # 앞면: s 동쪽으로, NS 남쪽
FS=Fr(B,SW,NS);fs=lambda s,d=0:SW+E1*s-NS*d                                                  # Fr: x=s, y=안쪽 깊이
def recess(s0,s1,d,zt,mat='pz_wall',floor='floor',ceil_='white',back=True,left=True,right=True):
    """앞면을 d만큼 파고 안벽, 옆벽, 천장, 바닥을 만든다"""
    if left:wall(mat,fs(s0,0),fs(s0,d),0,zt,uvm=3.6)
    if right:wall(mat,fs(s1,d),fs(s1,0),0,zt,uvm=3.6)
    if back:wall(mat,fs(s0,d),fs(s1,d),0,zt,uvm=3.6)
    P=Polygon([fs(s0),fs(s1),fs(s1,d),fs(s0,d)]);flat(floor,P,0,uv=FUV if floor=='floor' else None,collide=True);flat(ceil_,P,zt,False);wall(mat,fs(s0),fs(s1),zt,H,uvm=3.6)
def face(s0,s1,z0=0,z1=H,mat='pz_wall'):wall(mat,fs(s0),fs(s1),z0,z1,uvm=3.6)
def frame2(F,x0,x1,z0,z1,t=.05,d=.05,mat='steel',y=0.):
    for a in((x0-t,x0,z0,z1+t),(x1,x1+t,z0,z1+t),(x0,x1,z1,z1+t)):F.box(mat,a[0],a[1],y-d,y,a[2],a[3],'xXyzZ')
def tubeat(x,y,z,L,d,k=2):
    """천장이나 처마의 형광등: 갓과 관"""
    F=Fr(B,(x,y),d,z);F.box('white',-L/2,L/2,-.06,.06,-.03,0,'xXyYz');F.box('tube',-L/2+.03,L/2-.03,-.018,.018,-.055,-.03,'xXyYz')
    for t in np.linspace(-L/3,L/3,3):p=F.p((t,0,-.07));LAMPS.append((*p,k))
# s 0~3.3 승강기: 유리문과 틀 [확인: 자리, 추정: 모양]
face(0,.55);face(2.75,3.35);face(.55,2.75,2.25);recess_d=.30
wall('steel',fs(.55),fs(.55,.3),0,2.25);wall('steel',fs(2.75,.3),fs(2.75),0,2.25);flat('white',Polygon([fs(.55),fs(2.75),fs(2.75,.3),fs(.55,.3)]),2.25,False);flat('steel',Polygon([fs(.55),fs(2.75),fs(2.75,.3),fs(.55,.3)]),.002)
FS.box('mbase',.55,2.75,.30,.34,0,2.25,'y',res=.06,collide=True)
for x0,x1 in((.95,1.64),(1.66,2.35)):FS.box('steel',x0,x1,.27,.30,.02,2.12,'xXyZ',res=.05);FS.quad('glass',(x0+.12,.268,.75),(x1-x0-.24,0,0),(0,0,1.15),sub=(3,5));FS.box('dark',x0+.10,x1-.10,.2675,.27,.73,1.92,'y')
frame2(FS,.95,2.35,0,2.12,.07,.03,'steel',.27);FS.box('steel',2.45,2.62,-.0+.255,.27,.95,1.35,'xXyzZ')
for z in(1.05,1.22):F=Fr(B,fs(2.535,.254),NS,z);B.addfix('at2lit' if 0 else 'panel',[F.p((.022*np.cos(t),0,.022*np.sin(t))) for t in np.linspace(0,2*np.pi,13)[:-1]]+[F.p((0,0,0))],np.tile([*NS,0],(13,1)),np.zeros((13,2)),[[j,(j+1)%12,12] for j in range(12)])
FS.box('steel',.62,2.68,-.05,0,2.30,2.72,'xXyzZ');FS.quad('pz_atlit',(1.44,-.052,2.31),(.40,0,0),(0,0,.40),uv=A['ev'],sub=(2,2))
# s 3.35~5.9 관리실: 유리 칸막이 안에 책상과 불빛 [계산: 자리와 폭]
g0,g1=3.95,6.25;face(3.35,g0);face(g0,g1,2.40);d=2.0
recess(g0,g1,d,2.40,'panelw','floor')
tubeat(*fs((g0+g1)/2,.9),2.40,1.5,NS);frame2(FS,g0+.05,g1-.05,.0,2.32,.05,.06,'steel',.05)
for x in(g0+.05,g0+.80,g1-.85,g1-.09):FS.box('steel',x,x+.04,-.0,.05,.0,2.32,'xXyY')
FS.box('steel',g0+.05,g1-.05,0,.05,.88,.93,'yYzZ');FS.box('panelw',g0+.05,g1-.05,.01,.04,.02,.88,'yY',res=.06)
FS.box('prop_grey',g0+.25,g1-.35,.45,1.05,.70,.73,'xXyYzZ');[FS.box('prop_grey',x,x+.04,.5,1.0,0,.70,'xXyY') for x in(g0+.3,g1-.45)];FS.box('prop_glassblack',g0+.8,g0+1.25,.70,.74,.83,1.10,'xXyYZz');FS.box('prop_black',g0+.98,g0+1.07,.66,.80,.73,.83,'xXyYZ');FS.quad('pz_atlit',(g0+1.22,.745,.845),(-.40,0,0),(0,0,.24),uv=A['monitor']);FS.box('prop_white',g0+.35,g0+.60,.55,.85,.73,.76,'xXyYZ')
FS.box('steel',g0+.3,g1-1.2,d-.35,d,0,1.75,'xXyZ',res=.06);[FS.box('dark',x,x+.004,d-.352,d-.35,.06,1.70,'y') for x in np.arange(g0+.3,g1-1.2,.38)]
FS.box('mbase',g0+.05,g1-.05,-.05,.02,2.40,2.86,'xXyzZ');FS.quad('pz_atlit',(g0+.45,-.053,2.42),(1.40,0,0),(0,0,.425),uv=A['police'],sub=(4,2))
B.col.append(np.array([[[*fs(g0,.03),0],[*fs(g1,.03),0],[*fs(g1,.03),2.4]],[[*fs(g0,.03),0],[*fs(g1,.03),2.4],[*fs(g0,.03),2.4]]]))
# 화장실 입구 둘: 꺾인 가림벽, 안쪽 불빛, 색 표지판
def toilet(s0,s1,key,tint):
    face(s0,s1,2.45) if 0 else None;recess(s0,s1,1.7,2.45,'pz_tile','floor')
    tubeat(*fs((s0+s1)/2,1.0),2.45,1.2,NS);FS.box(tint,s0-.0,s1,-.035,.0,2.45,2.86,'xXyzZ');FS.quad('pz_atlit',((s0+s1)/2-.16,.0,0),(0,0,0),(0,0,0)) if 0 else None
    w=s1-s0;FS.box('pz_tile',s0+w*.55,s1,1.05,1.15,0,2.45,'xXyY',res=RES,uvm=3.6,collide=True);FS.quad('pz_atlit',(s0+w*.57,1.046,1.12),(.34,0,0),(0,0,.86),uv=A[key],sub=(2,3));FS.box('steel',s0+w*.57-.012,s0+w*.57+.352,1.047,1.05,1.108,1.992,'xXyzZ')
    x=s1+.12;FS.box('steel',x,x+.40,-.06,0,1.05,2.05,'xXyzZ');FS.quad('pz_atlit',(x+.02,-.062,1.09),(.36,0,0),(0,0,.91),uv=A[key],sub=(2,4))
face(g1,6.75);toilet(6.75,8.55,'wc_f','prop_red' if 0 else 'pz_pink');face(8.55,9.55)
# s 9.55~10.5 진한 안내대와 게시판 [계산], 남자 화장실
face(9.55,10.1);toilet(10.1,11.7,'wc_m','bluem');face(11.7,14.55)
for i,x in enumerate((12.35,13.0,13.65)):
    FS.box('steel',x,x+.60,-.045,0,.95,1.95,'xXyzZ');FS.quad('pz_at',(x+.02,-.047,.97),(.56,0,0),(0,0,.96),uv=A[f'note{i}'],sub=(2,3))
FS.box('mbase',12.25,14.35,-.10,0,2.32,2.62,'xXyzZ');tubeat(*fs(13.3,-.05),2.32,1.7,NS)
FS.box('prop_charcoal' if 1 else 'mbase',8.72,9.42,-.42,-.02,0,1.02,'xXyZ',res=.05,collide=True);FS.quad('pz_at',(8.80,-.425,.25),(.54,0,0),(0,0,.60),uv=A['blue'],sub=(2,3));FS.box('steel',8.70,9.44,-.44,0,1.02,1.05,'xXyzZ')
# s 14.55~18.57 크림색 셔터와 처마 글자 [계산]
face(14.55,14.75);face(18.35,LS)
FS.quad('pz_shut',(14.75,.10,0),(3.60,0,0),(0,0,2.38),res=RES,uvm=1.92);wall('steel',fs(14.75),fs(14.75,.1),0,2.38);wall('steel',fs(18.35,.1),fs(18.35),0,2.38);FS.box('steel',14.75,18.35,.06,.10,0,.07,'yZ');B.col.append(np.array([[[*fs(14.75,.1),0],[*fs(18.35,.1),0],[*fs(18.35,.1),2.4]],[[*fs(14.75,.1),0],[*fs(18.35,.1),2.4],[*fs(14.75,.1),2.4]]]))
flat('floor',Polygon([fs(14.75),fs(18.35),fs(18.35,.1),fs(14.75,.1)]),0,uv=FUV,collide=True)
FS.box('prop_cream',14.60,18.50,-.16,.0,2.38,2.80,'xXyzZ',res=.05);FS.box('pz_tile',14.60,18.50,-.12,0,2.80,H,'xXy');FS.quad('pz_at',(14.9,-.162,2.43),(3.3,0,0),(0,0,.29),uv=A['shuthead'],sub=(6,1))
for i in range(5):                                                                             # 셔터 앞의 흰 가림판 [계산]
    x=14.9+i*.70;FS.box('prop_white',x,x+.66,-.42,-.39,.08,.86,'xXyYzZ',res=.04);[FS.box('prop_grey',x+q,x+q+.04,-.55,-.26,0,.08,'xXyYZ') for q in(.06,.56)]
B.col.append(np.array([[[*fs(14.9,-.42),0],[*fs(18.36,-.42),0],[*fs(18.36,-.42),1.2]],[[*fs(14.9,-.42),0],[*fs(18.36,-.42),1.2],[*fs(14.9,-.42),1.2]]]))
# 분홍 등기둥 [계산: 자리]
c=fs(LS+.55,.25);F=Fr(B,c,(-.55,-.83));F.box('steel',-.21,.21,-.13,.13,0,.06,'xXyYZ');F.box('pz_pink',-.18,.18,-.10,.10,.06,2.62,'xXZ');u=A['pink']
for s in(1,-1):G=Fr(B,F.p((0,-.101*s,0))[:2],F.ey[:2]*-s);G.quad('pz_atlit',(-.18,0,.06),(.36,0,0),(0,0,2.56),uv=u,sub=(2,8))
F.box('steel',-.19,.19,-.12,.12,0,2.6,'',collide=True)
# 덩어리의 나머지 옆면
RG=np.array(TOI.exterior.coords)[:-1]
WS=[(RG[1],RG[2]),(RG[2],RG[3]),(RG[4],RG[5]),(RG[5],RG[6]),(RG[6],RG[7]),(RG[7],RG[8]),(RG[8],RG[9]),(RG[9],RG[0])]
WS+=[(RG[3],S11[0]),(S11[1],RG[4])]
for a,b in WS:wall('pz_wall',a,b,0,H,uvm=3.6)
# ================= 계단
def stair(S,name):
    """아래쪽 두 점 S[0], S[1]에서 S[3], S[2]쪽으로 오른다. 화강석 디딤판, 놋쇠색 미끄럼막이, 두 줄 손잡이. 위는 셔터로 닫음 [확인: 자리, 추정: 단 수]"""
    m1,m2=(S[0]+S[1])/2,(S[2]+S[3])/2;d=m2-m1;L=np.hypot(*d);d/=L;w=np.array([-d[1],d[0]]);W=np.hypot(*(S[1]-S[0]))/2-.14;st=.60;n=int((L-st-.9)/.30);r=.162;top=n*r;zc=top+2.5
    P=lambda s,t,z:np.array([*(m1+d*s+w*t),z])
    def q(mat,a,b,c_,res=.05,uvm=1.,col=False):B.quad(mat,a,np.array(b)-a,np.array(c_)-a,res,uvm,collide=col)
    fl=Polygon([(m1+w*W),(m1-w*W),(m1-w*W+d*st),(m1+w*W+d*st)]);flat('floor',fl,0,uv=FUV,collide=True)
    for i in range(n):
        s=st+.3*i;q('step',P(s,W,i*r),P(s,-W,i*r),P(s,W,(i+1)*r),.05,1.2);q('step',P(s-.012,W,(i+1)*r),P(s-.012,-W,(i+1)*r),P(s+.3,W,(i+1)*r),.05,1.2);q('step',P(s-.012,-W,(i+1)*r-.02),P(s-.012,-W,(i+1)*r),P(s-.012,W,(i+1)*r-.02),None)if 0 else None
        for k in range(3):q('rubber',P(s+.018+k*.014,W,(i+1)*r+.002),P(s+.018+k*.014,-W,(i+1)*r+.002),P(s+.027+k*.014,W,(i+1)*r+.002),None)
    e=st+.3*n;q('floor2' if 0 else 'step',P(e,W,top),P(e,-W,top),P(L,W,top),.05,1.2,True)
    B.col.append(np.array([[P(st-.02,W,0),P(st-.02,-W,0),P(e,-W,top)],[P(st-.02,W,0),P(e,-W,top),P(e,W,top)]]))
    for sg in(1,-1):                                                                            # 옆벽: 천장 위까지
        a,b=(P(0,sg*W,0),P(L,sg*W,0))
        if sg>0:a,b=a,b
        wall('pz_wall',a[:2],b[:2],0,zc,uvm=3.6) if sg>0 else wall('pz_wall',b[:2],a[:2],0,zc,uvm=3.6)
        for z,rr in((.86,.019),(.65,.016)):
            t=sg*(W-.075);B.tube('steel',[P(.10,t+sg*.05,z-.02),P(.12,t,z),P(st-.1,t,z),P(e,t,z+top),P(L-.35,t,z+top)],rr,12)
            for s in np.arange(.4,L-.4,1.1):z_=z+np.interp(s,[st-.1,e],[0,top]);B.tube('steel',[P(s,t,z_-rr),P(s,t,z_-.06),P(s,t+sg*.07,z_-.07)],.007,8)
        c0,c1=P(0,sg*(W+.0),0),P(0,sg*(W+.14),0);a,b=(c1,c0) if sg<0 else (c0,c1);wall('pz_wall',*((c1[:2],c0[:2]) if sg>0 else (c0[:2],c1[:2])),0,H,uvm=3.6)
    G=Fr(B,m2[:2]-d*.02,-d,top);G.quad('pz_shut',(-W,0,0),(2*W,0,0),(0,0,2.1),res=.05,uvm=1.92);G.box('steel',-W,W,-.03,0,0,.07,'yZ');G.box('white',-W,W,-.12,0,2.1,2.5,'yz',res=.06);G.quad('pz_at',(-.45,-.012,1.0),(.9,0,0),(0,0,.56),uv=A['gate'],sub=(3,2))
    B.col.append(np.array([[P(L-.03,W,top),P(L-.03,-W,top),P(L-.03,-W,top+2.2)],[P(L-.03,W,top),P(L-.03,-W,top+2.2),P(L-.03,W,top+2.2)]]))
    s0=1.6;hp=Polygon([P(s0,W,0)[:2],P(s0,-W,0)[:2],P(L,-W,0)[:2],P(L,W,0)[:2]]);q('white',P(s0,W,H),P(s0,W,zc) if 0 else P(s0,-W,H),P(s0,W,zc),.06) if 0 else B.quad('white',P(s0,-W,H),P(s0,W,H)-P(s0,-W,H),(0,0,zc-H),.06)
    flat('white',hp,zc,False)
    for s in(L-2.4,L-1.0):F=Fr(B,P(s,0,0)[:2],-d,zc);F.box('white',-.65,.65,-.08,.08,-.035,0,'xXyYz');F.box('tube',-.60,.60,-.02,.02,-.06,-.035,'xXyYz');[LAMPS.append((*F.p((t,0,-.08)),3)) for t in(-.4,.4)]
    F=Fr(B,m1-d*.10,-d);F.box('steel',-W-.02,W+.02,-.06,.06,2.42,2.86,'xXyYzZ');F.quad('pz_atlit',(-.86,-.062,2.44),(1.72,0,0),(0,0,.397),uv=A['exit'+name],sub=(5,2));F.quad('pz_atlit',(-W,-.0615,2.44),(W-.87,0,0),(0,0,.397),uv=A['white'],sub=(2,2));F.quad('pz_atlit',(.87,-.0615,2.44),(W-.87,0,0),(0,0,.397),uv=A['white'],sub=(2,2))
    return hp,(m1,d,w,W)
h11,_=stair(S11,'11');h12,q12=stair(S12,'12')
S=S12;wall('pz_wall',S[3],S[0]+(S[3]-S[0])*0,0,H,uvm=3.6);wall('pz_wall',S[1],S[2],0,H,uvm=3.6);wall('pz_wall',S[2],S[3],0,H,uvm=3.6)
def oldhole():                                                                                  # 옛 계단(출구 1)의 천장 구멍: build.py의 stair()와 같은 셈
    c=[p[0] for k,p in SP if k=='B021' and np.hypot(*(np.mean(p[0][:4],0)-STN.mean(0)))<.5][0][:4];e=[np.hypot(*(c[(i+1)%4]-c[i])) for i in range(4)];k=0 if e[0]<e[1] else 1;s1,s2=(c[k],c[(k+1)%4]),(c[(k+2)%4],c[(k+3)%4]);m1,m2=np.mean(s1,0),np.mean(s2,0);q=np.array([-124.5,199.])
    if np.hypot(*(m2-q))<np.hypot(*(m1-q)):s1,m1,m2=s2,m2,m1
    d=m2-m1;L=np.hypot(*d);d/=L;w=np.array([-d[1],d[0]]);W=np.hypot(*(s1[1]-s1[0]))/2;n=int(L/.3);top=n*.158;se=.3*n+max(0,(H-top)/.527)+.02;return Polygon([m1+w*W+d*1.35,m1-w*W+d*1.35,m1-w*W+d*se,m1+w*W+d*se])
h1=oldhole()
# ================= 북쪽 벽, 서쪽 회랑, 북쪽 통로
def nwall(x0,x1,z0=0,z1=H,mat='pz_wall'):wall(mat,(x0,nw(x0)),(x1,nw(x1)),z0,z1,uvm=3.6)
NU=np.array([1,(237.12-234.05)/(168.-124.85)]);NU/=np.hypot(*NU);NN=np.array([NU[1],-NU[0]]);NF=lambda x:Fr(B,(x,nw(x)),NN)
openg=[(-173.2,-168.2),(-160.2,-158.4)];xs=[XE]+[v for o in openg for v in o]+[-124.85]
for a,b in zip(xs[::2],xs[1::2]):nwall(a,b)
nwall(*openg[0],2.45);nwall(*openg[1],2.12)
for (a,b),d in((openg[0],.25),(openg[1],.12)):
    p,q=np.array([a,nw(a)]),np.array([b,nw(b)]);wall('pz_wall',p,p-NN*d,0,2.45,uvm=3.6);wall('pz_wall',q-NN*d,q,0,2.45,uvm=3.6);flat('floor',Polygon([p,q,q-NN*d,p-NN*d]),0,uv=FUV,collide=True);flat('white',Polygon([p,q,q-NN*d,p-NN*d]),2.45 if d>.2 else 2.12,False)
F=NF(-173.2);F.quad('pz_shut',(0,.25,0),(5.01,0,0),(0,0,2.45),res=RES,uvm=1.92);F.box('steel',0,5.01,.21,.25,0,.07,'yZ');F.quad('pz_at',(2.0,.235,1.0),(1.,0,0),(0,0,.62),uv=A['gate'],sub=(3,2));F.box('steel',0,5.01,.24,.25,0,2.4,'',collide=True)
F=NF(-160.2)
for x in(.02,.91):F.box('doorg',x,x+.87,.08,.12,.01,2.10,'xXyZ',res=.05);F.tube('steel',[(x+(.76 if x<.5 else .11),.08,.92),(x+(.76 if x<.5 else .11),.02,.92),(x+(.76 if x<.5 else .11),.02,1.22),(x+(.76 if x<.5 else .11),.08,1.22)],.011,10)
F.box('steel',0,1.8,.10,.12,0,2.1,'',collide=True);frame2(F,.0,1.8,0,2.12,.06,.02,'steel',.02)
P0,P1=np.array([-124.85,237.12]),NP[1]
for a,b in zip(NP[:3],NP[1:4]):wall('pz_wall',a,b,0,H,uvm=3.6)
wall('pz_wall',NP[3],(np.interp(YE,NP[:,1],NP[:,0]),YE),0,H,uvm=3.6);wall('white',(np.interp(YE,NP[:,1],NP[:,0]),YE),(bl(YE),YE),0,H);wall('pz_wall',(bl(YE),YE),(bl(236.),236.),0,H,uvm=3.6);wall('white',(XE,217.),(XE,nw(XE)),0,H);wall('pz_wall',(bl(236.),236.),(-105.02,236.),0,H,uvm=3.6)
def grille(p,q,name):
    """파이프 셔터: 가로 관 사이로 뒤가 보인다. 위는 셔터 상자, 가운데 안내판 [추정]"""
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));u=(q-p)/L;n=np.array([u[1],-u[0]]);F=Fr(B,(p+q)/2,n);h=2.52;m=int(np.ceil(L/3.3))
    F.box('steel',-L/2,L/2,-.16,.16,h,H,'yYz',res=.06)
    for i in range(m+1):x=-L/2+i*L/m;F.box('steel',max(-L/2,x-.045),min(L/2,x+.045),-.05,.05,0,h,'xXyY',res=.06)
    for z in np.arange(.06,h,.085):
        c=F.p((0,0,z));V=[];N=[]
        for x in(-L/2,L/2):
            for t in np.arange(5)*2*np.pi/5+.3:d=np.array([0,np.cos(t),np.sin(t)]);V.append(F.p((x,d[1]*.0075,z+d[2]*.0075)));N.append(F.d(d))
        K=max(1,int(L/3));VV=[];NN_=[]
        for i in range(K+1):f=i/K;VV+=[V[j]*(1-f)+V[j+5]*f for j in range(5)];NN_+=N[:5]
        B.addfix('steel',VV,NN_,np.zeros((len(VV),2)),[t for i in range(K) for j in range(5) for t in([i*5+j,i*5+(j+1)%5,i*5+5+(j+1)%5],[i*5+j,i*5+5+(j+1)%5,i*5+5+j])])
    for x in np.arange(-L/2+.3,L/2,.62):F.box('steel',x-.006,x+.006,-.011,.011,.05,h,'xXyY')
    F.box('steel',-L/2,L/2,-.025,.025,0,.055,'yYZ')
    for i in range(m):
        if i%2==0:x=-L/2+(i+.5)*L/m;F.box('steel',x-.47,x+.47,-.022,-.012,.98,1.57,'xXyYzZ');F.quad('pz_at',(x-.45,-.0235,1.0),(.9,0,0),(0,0,.55),uv=A['gate'],sub=(3,2))
    F.box('steel',-L/2,L/2,-.02,.02,0,2.8,'',collide=True)
cw=CL.intersection(LineString([(XW,200),(XW,230)]));cw=np.array(cw.coords[0]);grille((XW,cw[1]+.35),(XW,nw(XW)),'서');B.col.append(np.array([[[XW,YB,-.1],[XW,cw[1]+.4,-.1],[XW,cw[1]+.4,3]],[[XW,YB,-.1],[XW,cw[1]+.4,3],[XW,YB,3]]]))
gy=lambda y:np.interp(y,NP[:,1],NP[:,0]);grille((bl(YG),YG),(gy(YG),YG),'북')
# 북쪽 연석의 광고 벽 [확인: 자리, 추정: 그림]
for i,(a,b) in enumerate(BW):
    a,b=np.array(a),np.array(b);u=(b-a)/np.hypot(*(b-a));L=np.hypot(*(b-a));n=np.array([-u[1],u[0]])
    for s in(1,-1):
        f=n*s;c=(a+b)/2+f*.18;F=Fr(B,c,f);F.quad('pz_wall',(-L/2,0,0),(L,0,0),(0,0,H),res=RES,uvm=3.6,collide=True);w=min(L-.7,4.6);h=w*760/1900;F.box('blackm',-w/2-.07,w/2+.07,-.09,0,.62,.62+h+.14,'xXyzZ');F.quad('pz_adw',(-w/2,-.092,.69),(w,0,0),(0,0,h),uv=A['wide'],sub=(10,5));F.box('granite',-L/2,L/2,-.02,0,0,.10,'yZ',res=.05)
# 걸레받이: 벽 밑 검은 돌띠
def base(p,q,h=.10):
    p,q=np.array(p,float),np.array(q,float);u=(q-p)/np.hypot(*(q-p));n=np.array([u[1],-u[0]])*.012;B.quad('granite',(*(p+n),0),(*(q-p),0),(0,0,h),.06,1.);B.quad('granite',(*(p+n),h),(*(q-p),0),(*(-n),0))
for a,b in zip(xs[::2],xs[1::2]):base((max(a,XW),nw(max(a,XW))),(b,nw(b)))
for a,b in WS:base(a,b)
for s0,s1 in((0,.55),(2.75,g0),(g1,6.75),(8.55,10.1),(11.7,14.75),(18.35,LS)):base(fs(s0),fs(s1))
for a,b in zip(NP[:3],NP[1:4]):base(a,b)
for a,b in((S12[3],S12[0]),(S12[1],S12[2]),(S12[2],S12[3])):base(a,b)
# 벽에 거는 것 [추정]
def poster(F,x,w,z,h,key,lit=False,mat=None):
    t=.035;F.box('steel',x-w/2-t,x+w/2+t,-.05,0,z-t,z+h+t,'xXyzZ');F.quad(mat or ('pz_atlit' if lit else 'pz_at'),(x-w/2,-.052,z),(w,0,0),(0,0,h),uv=A[key],sub=(4,4))
for x,k in((-166.6,'ad1'),(-165.1,'ad3'),(-163.6,'ad5'),(-155.6,'ad0'),(-154.1,'ad4'),(-152.6,'ad2')):poster(NF(x),0,1.10,.95,1.123,k,True,'pz_ad')
for x,k in((-147.2,'note0'),(-146.6,'note1'),(-146.0,'note2')):poster(NF(x),0,.46,1.05,.65,k)
poster(NF(-128.4),0,.92,.95,1.41,'blue')
F=NF(-139.2);[PP.place(B,nm,*F.p((x,-d_,0))[:2],PP.facing(*NN)) for nm,x,d_ in(('vending_red',-1.0,.42),('vending_white',.15,.42),('bins_2',1.35,.28))]
NW_=(RG[7]-RG[6])/np.hypot(*(RG[7]-RG[6]));nn=np.array([NW_[1],-NW_[0]]);m=(RG[6]+RG[7])/2                 # 화장실 덩어리의 북쪽 면: 로커와 그림
F=Fr(B,m,nn);PP.place(B,'locker_11',*F.p((-3.0,-.33,0))[:2],PP.facing(*nn));PP.place(B,'locker_8',*F.p((.95,-.33,0))[:2],PP.facing(*nn))
for x,k in((4.1,'ad2'),(5.7,'ad3')):poster(F,x,1.10,.95,1.123,k,True,'pz_ad')
F=Fr(B,(RG[7]+RG[8])/2,(RG[7]-RG[8])[::-1]*np.array([-1,1]) if 0 else np.array([-.9975,-.0716]));poster(F,-1.05,1.10,.95,1.123,'ad5',True,'pz_ad');poster(F,.9,.92,.9,1.41,'blue')
F=Fr(B,(RG[9]+RG[0])/2,np.array([-.9979,-.0637]));poster(F,0,1.35,.85,1.378,'ad3',True,'pz_ad')                    # 승강기 서쪽의 노란 연두 판 [계산]
F=Fr(B,S12[3]*.5+S12[0]*.5,(S12[0]-S12[3])[::-1]*np.array([1,-1]));poster(F,-1.4,1.10,.95,1.123,'ad4',True,'pz_ad');poster(F,.2,1.10,.95,1.123,'ad0',True,'pz_ad');PP.place(B,'hydrant',*F.p((1.9,-.01,0))[:2],PP.facing(*F.ey[:2]*-1))
PP.place(B,'extinguisher',*NF(-157.2).p((0,-.02,0))[:2],PP.facing(*NN));PP.place(B,'aed_box',*NF(-145.0).p((0,-.01,0))[:2],PP.facing(*NN))
# ================= 천장: 0.75m 금속판 [계산: 옛 모형의 칸과 같음]
PX=.75;LX,LY=.134-1.125,.172+1.125
FA=off(CR,.55);ROOF=unary_union([WALK,Polygon(np.r_[CR,FA[::-1]]).buffer(0)]).intersection(box(XE,YB,0,YE));CB=unary_union([b for b in BLK]).buffer(-.001)
CEIL=ROOF.difference(unary_union([CB,h1])).difference(box(-104,235.5,0,300))
colU=unary_union([Point(x,y).buffer(r-.04) for x,y,r,_ in COLS]);nog=prep(unary_union([colU.buffer(.36)]));CP=prep(CEIL);HOLES=[]
SGN=[((-127.6,214.9),(-123.2,209.98),'signA'),((-126.15,196.55),(-125.75,204.95),'signB')];sgu=prep(unary_union([LineString(s[:2]).buffer(.42) for s in SGN]+[Point(SCR).buffer(.75)]))
def cone(x,y,k,on):
    """매입등: 나팔 모양 초록 갓, 안쪽 고리 세 줄, 볼록한 유리 [계산: 지름, 추정: 깊이]"""
    S=32 if k>1 else 20;m='cone' if on else 'coneoff';e=.218*k
    B.lathe(m,x,y,[(e+.007,H-.0),(e+.006,H-.004),(e-.002,H-.004)],S)
    pr=[(.216*k,H-.004),(.212*k,H+.012),(.203*k,H+.040),(.190*k,H+.074),(.174*k,H+.108),(.165*k,H+.122)];B.lathe(m,x,y,pr,S,inward=True)
    r0=.165*k;zz=H+.122
    if on:
        B.lathe('lamp',x,y,[(r0,zz),(r0*.75,zz-.012),(0,zz-.020)],S,inward=True)
    else:
        for q in(.95,.55):B.lathe('coneoff',x,y,[(r0*q-.024,zz),(r0*q-.012,zz-.018),(r0*q,zz)],S)
        B.lathe('dark',x,y,[(r0,zz+.002),(0,zz+.002)],S)
i0,i1=int((-198-CAM[0])/PX)-3,int((-100-CAM[0])/PX)+3;j0,j1=int((YB-CAM[1])/PX)-4,int((YE-CAM[1])/PX)+4;FIX=[];np_=0
for i in range(i0,i1):
    for j in range(j0,j1):
        x,y=CAM[0]+LX+i*PX,CAM[1]+LY+j*PX
        if not (i%4==0 and j%3==0 or i%4==2 and j%12==(6 if (i-2)%8==0 else 0)):continue
        lamp=i%4==0 and j%3==0;k=1.22 if lamp else .76
        if y<YB-.4 or not CEIL.buffer(.3).contains(Point(x,y)) or nog.contains(Point(x,y)) or sgu.contains(Point(x,y)):continue
        if CEIL.boundary.distance(Point(x,y))<.36 and abs(y-YB)>.5:continue
        FIX.append((i,j));HOLES.append((x,y,k))
        if y>=YB:
            on=lamp and R.random()>.03;cone(x,y,k,on)
            if on:LAMPS.append((x,y,H-.01,0))
ti=lambda P,p:[t for t in P.query(p)] if 0 else None
from shapely.strtree import STRtree
HP=[Polygon([(x+(.218*k+.004)*np.cos(t),y+(.218*k+.004)*np.sin(t)) for t in np.arange(32 if k>1 else 20)*2*np.pi/(32 if k>1 else 20)]) for x,y,k in HOLES];HT=STRtree(HP)
# 판 하나하나를 라이트맵 칸(큰 네모)에 얹는다
class Sheet:
    def __init__(s,cell=15.):s.c=cell;s.d={}
    def lm(s,v,i,j):
        k=(int((CAM[0]+LX+i*PX)//s.c),int((CAM[1]+LY+j*PX)//s.c));b=(k[0]*s.c-.4,k[1]*s.c-.4,(k[0]+1)*s.c+.4,(k[1]+1)*s.c+.4)
        if k not in s.d:
            e=CEIL.intersection(box(*b)).bounds;s.d[k]=(e,B.plane_chart((e[0],e[3],H),(e[2]-e[0],0,0),(0,e[1]-e[3],0),RES))
        e,ch=s.d[k];return B.cuv(ch,(v[:,0]-e[0])/(e[2]-e[0]),1-(v[:,1]-e[1])/(e[3]-e[1]))
SH=Sheet();g=.0036
for i in range(i0,i1):
    for j in range(j0,j1):
        x,y=CAM[0]+LX+i*PX,CAM[1]+LY+j*PX;h=PX/2-g;c=np.array([(x-h,y-h),(x+h,y-h),(x+h,y+h),(x-h,y+h)]);P=Polygon(c)
        if not CP.intersects(P):continue
        full=CP.contains(P);Q=P if full else P.intersection(CEIL);hs=[HP[t] for t in HT.query(P) if HP[t].intersects(P)]
        if hs:Q=Q.difference(unary_union(hs))
        np_+=1;fl=R.integers(4)
        for q in polys(Q):v,f=tri(q);uv=(v-[x,y])@np.array([[1,0],[0,1.]])/3.+np.array([i%7,j%5])*.137;B.addfix('ceil',np.c_[v,np.full(len(v),H)],np.tile([0,0,-1.],(len(v),1)),uv,f,SH.lm(v,i,j))
        if not full:                                                                       # 가장자리 판의 틈: 천장 모양대로 자른 가는 띠
            for p in polys(unary_union([box(x+h,y-h,x+h+2*g,y+h+2*g),box(x-h,y+h,x+h,y+h+2*g)]).intersection(CEIL)):v,f=tri(p);B.addfix('seam',np.c_[v,np.full(len(v),H)],np.tile([0,0,-1.],(len(v),1)),np.zeros((len(v),2)),f)
        if full:
            for o,e1,e2 in((c[1],(2*g,0,0),(0,2*h,0)),(c[3],(2*h+2*g,0,0),(0,2*g,0))):B.quad('seam',(*o,H),*(e2,e1))      # 오른쪽과 위쪽 틈의 바닥. 판과 같은 높이라 빛이 들고 어두운 색으로 홈처럼 보인다 #                  # 판 옆면
print('천장판',np_,'등',len([l for l in LAMPS if l[3]==0]))
for i in range(int(XE//12),0):
    for j in range(int(YB//12),int(YE//12)+1):
        for p in polys(CEIL.intersection(box(i*12,j*12,i*12+12,j*12+12))):v,f=tri(p);B.addfix('dark',np.c_[v,np.full(len(v),H+.20)],np.tile([0,0,1.],(len(v),1)),v,f)
# 천장 설비 [추정]: 스프링클러, 연기 감지기, 스피커, 감시 카메라, 점검구
FS_=set(FIX);busy=lambda x,y:nog.contains(Point(x,y)) or sgu.contains(Point(x,y)) or not CP.contains(Point(x,y).buffer(.4))
def putc(nm,a,b,di,dj,lim=None):
    for i in range(i0,i1):
        for j in range(j0,j1):
            if (i-a)%di or (j-b)%dj or (i,j) in FS_:continue
            x,y=CAM[0]+LX+i*PX,CAM[1]+LY+j*PX
            if not busy(x,y) and x>XW and y<YG:PP.place(B,nm,x,y,0,H)
putc('sprinkler',1,2,4,4);putc('smoke',3,7,8,9);putc('speaker',6,4,8,9);putc('ceil_hatch',5,1,16,15) if 0 else None
for x,y in((-134.4,207.6),(-147.7,211.1),(-126.0,223.4),(-143.2,229.),(-161.4,221.3),(-113.1,212.9)):PP.place(B,'cctv',x,y,R.integers(360),H)
for x,y,f in((-129.0,219.9,(.1,-1)),(-126.4,234.4,(-1,-.1)),(-151.3,227.4,(1,0))):
    if not busy(x,y):PP.place(B,'exit_sign',x,y,PP.facing(*f),H)
# ================= 매단 안내판 [계산: 자리와 높이]
def hang(a,b,k0,k1,z0,z1):
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));u=(b-a)/L;F=Fr(B,(a+b)/2,(u[1],-u[0]));t=.075;F.box('pz_frame',-L/2-.02,L/2+.02,-t,t,z0-.02,z0,'xXyYzZ',res=None);F.box('pz_frame',-L/2-.02,L/2+.02,-t,t,z1,z1+.02,'xXyYzZ')
    for s in(-1,1):F.box('pz_frame',s*(L/2+.01)-.01,s*(L/2+.01)+.01,-t,t,z0,z1,'xXyY')
    F.quad('pz_atlit',(-L/2,-t+.004,z0),(L,0,0),(0,0,z1-z0),uv=A[k0],sub=(int(L/.45),2));F.quad('pz_atlit',(L/2,t-.004,z0),(-L,0,0),(0,0,z1-z0),uv=A[k1],sub=(int(L/.45),2))
    for x in np.linspace(-L/2+.5,L/2-.5,4):F.box('steel',x-.02,x+.02,-.03,.03,z1+.02,H,'xXyY');F.box('steel',x-.06,x+.06,-.06,.06,H-.006,H,'xXyYz')
hang((-123.2,209.98),(-127.6,214.9),'signB' if 0 else 'signBb','signA',2.265,2.845) if 0 else hang((-127.6,214.9),(-123.2,209.98),'signA','signBb',2.265,2.845)
hang((-125.75,204.95),(-126.15,196.55),'signBb','signB',2.265,2.845)
# ================= 차도 쪽: 처마, 바깥 천장, 난간말뚝, 택시 승강장
FD=dense(FA,.5);FD[0,1]=YB;NL=smooth(np.array([(-207.6,203),(-206.5,207),(-204,209.5),(-200,211.3),(-190,212.6),(-180,213.4),(-170,213.7),(-165,213.2),(-161,211.2),(-158.3,208),(-157,204),(-157.2,200),(-158.8,197),(-161,193)]),2)[::-1]      # 지상 광장 구멍의 가장자리(z_westground)
i_=np.argmax(NL[:,1]>=YB);l=LineString(NL[i_:]);ND=np.array([l.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,l.project(Point(-196,212))/l.length,len(FD))]);ND[0,1]=YB
def loft(mat,cur,n,flip,res=None,uvm=3.):
    """길 두 개를 잇는 휜 면. cur(t)->점들"""
    G=np.stack([cur(t) for t in np.linspace(0,1,n)]);m=G.shape[1];du=np.gradient(G,axis=1);dv=np.gradient(G,axis=0);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    if (N[n//2,m//2]*flip).sum()<0:N=-N
    U=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G[0],axis=0),axis=1))];V_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G[:,m//2],axis=0),axis=1))];uv=np.stack(np.broadcast_arrays(U[None],V_[:,None]),-1)/uvm
    B.addfix(mat,G.reshape(-1,3),N.reshape(-1,3),uv.reshape(-1,2),[f for a in range(n-1) for b in range(m-1) for f in([a*m+b,a*m+b+1,a*m+m+b+1],[a*m+b,a*m+m+b+1,a*m+m+b])])
ON=np.array([-.7,-.7,0.]);Zp=6.42
z3=lambda P,z:np.c_[P,np.full(len(P),z)]
ribbon('pz_frame',FD,-.03,.03,H-.012,H-.012,nz=-1)
loft('pz_soff',lambda t:z3(off(FD,.03),H-.012+.50*t),3,ON)                                          # 처마 앞면
def soff(t):
    a=t*np.pi/2;s=np.sin(a);c=1-np.cos(a);P=off(FD,.03)*(1-c)+ND*c;return z3(P,3.388+(Zp-3.388)*s)
loft('pz_soff',soff,14,np.array([-.5,-.5,-.6]))
ribbon('pz_gd',off(FD,.03),0,.012,3.36,3.36,nz=-1)
P=[*[(q[0],q[2]) for q in soff(1)[:1]]];V=np.array([soff(t)[0] for t in np.linspace(0,1,14)]);V=np.r_[[[V[0,0],YB,H]],V,[[V[0,0]+0,YB,Zp]]]                                     # 남쪽 끝 마감면
v2,f2=tri(Polygon(V[:,[0,2]]).buffer(0));B.addfix('pz_soff',np.c_[v2[:,0],np.full(len(v2),YB+.002),v2[:,1]],np.tile([0,1.,0],(len(v2),1)),v2/3,f2);B.addfix('pz_soff',np.c_[v2[:,0],np.full(len(v2),YB+.001),v2[:,1]],np.tile([0,-1.,0],(len(v2),1)),v2/3,f2)
CC=LineString(off(CD,-.42));GAPS=[(CC.project(Point(-152.9,199.6))-1.35,CC.project(Point(-152.9,199.6))+1.35)]
def boll(x,y):
    r=.105;B.lathe('steel',x,y,[(r+.035,0),(r+.035,.012),(r+.012,.018),(r,.03),(r,.62),(r+.004,.622),(r+.004,.640),(r,.642),(r,.76),(r*.97,.785),(r*.86,.812),(r*.62,.836),(r*.32,.848),(0,.852)],28);B.lathe('prop_yellow',x,y,[(r+.0006,.655),(r+.0006,.70)],28)
    t=np.linspace(0,2*np.pi,9);p=np.c_[x+r*np.cos(t),y+r*np.sin(t)]
    for a,c in zip(p,p[1:]):B.col.append(np.array([[[*a,0],[*c,0],[*c,.85]],[[*a,0],[*c,.85],[*a,.85]]]))
for k in np.arange(.75,CC.length-.3,1.5):
    p=np.array(CC.interpolate(k).coords[0])
    if any(a<k<b for a,b in GAPS) or p[0]<XW+.3:continue
    boll(*p)
for a,b in zip(CD[:-1],CD[1:]):
    a,b=a.copy(),b.copy();B.col.append(np.array([[[*a,-.1],[*b,-.1],[*b,1.6]],[[*a,-.1],[*b,1.6],[*a,1.6]]]))               # 보이지 않는 막이: 말뚝 사이로 차도에 내려서지 못하게
# 택시 승강장 [계산: 자리]: 검은 표지 기둥, 줄 서는 난간
F=Fr(B,(-152.05,198.15),(.92,.39));F.box('prop_charcoal',-.24,.24,-.05,.05,.28,1.95,'xXyYzZ',res=.04);F.box('steel',-.30,.30,-.16,.16,0,.03,'xXyYZ');[F.box('steel',x-.02,x+.02,-.02,.02,.03,.28,'xXyY') for x in(-.18,.18)]
for s in(1,-1):G=Fr(B,F.p((0,-.0515*s,0))[:2],F.ey[:2]*-s);G.quad('pz_atlit',(-.22,0,.30),(.44,0,0),(0,0,1.62*.44/.55*1.0),uv=A['taxi'],sub=(2,5))
F.box('steel',-.25,.25,-.08,.08,0,1.9,'',collide=True)
def ubar(a,b,h=.82):
    a,b=np.array(a,float),np.array(b,float);u=(b-a)/np.hypot(*(b-a));L=np.hypot(*(b-a));k=np.linspace(0,np.pi/2,6);r=.12;p=[(*a,0)]+[(*(a+u*(r-r*np.cos(t))),h-r+r*np.sin(t)) for t in k]+[(*(b-u*(r-r*np.cos(t))),h-r+r*np.sin(t)) for t in k[::-1]]+[(*b,0)];B.tube('steel',p,.024,14)
    B.tube('steel',[(*(a+u*.024),.42),(*(b-u*.024),.42)],.016,10)
    for q in(a,b):B.lathe('steel',*q,[(.055,0),(.055,.008),(.026,.014)],16)
    B.col.append(np.array([[[*a,0],[*b,0],[*b,.9]],[[*a,0],[*b,.9],[*a,.9]]]))
for a,b in(((-151.2,197.4),(-151.35,199.0)),((-150.2,197.3),(-150.35,199.0)),((-151.4,199.9),(-151.55,201.5))):ubar(a,b)
PP.place(B,'cone_bar',-149.6,196.6,PP.facing(1,0));PP.place(B,'bins_3',-128.0,213.9,PP.facing(.15,-1.));PP.place(B,'info_stand',-134.6,216.9,PP.facing(-.1,-1)) if 0 else None
# 택시와 밴 [계산: 줄, 추정: 대수]
def car(nm,s,d,flip=0):
    l=LineString(off(CD,d));p=np.array(l.interpolate(s).coords[0]);q=np.array(l.interpolate(s+.3).coords[0]);t=q-p;PP.place(B,nm,*p,np.degrees(np.arctan2(t[1],t[0]))+180*flip,-.02)
CARS=[('pz_taxi_k',2.6,1.45),('pz_taxi_k',8.4,1.45),('pz_taxi_k',14.2,1.45),('pz_taxi_b',20.3,1.5),('van_white',27.5,1.6),('pz_taxi_k',34.,1.45),('pz_taxi_b',6.4,4.35),('van_white',18.2,4.5)]
for nm,s,d in CARS:
    if not os.path.exists(f'{PP.D}/npz/{nm}.npz'):nm='taxi_black'
    car(nm,s,d)
# ================= 저장
M=B.done()
SAME=dict(yellowm='prop_yellow',orange='prop_orange',plastic='prop_white',pz_frame='steel',doorg='prop_grey',blackm='pz_gd',ledblue='prop_blue',pz_adw='pz_ad',pz_tile='pz_wall',rubber='prop_rubber',bluem='prop_blue')      # 거의 같은 재질은 하나로(그리기 호출 줄이기)
for a,b in SAME.items():
    if a not in M:continue
    g=M.pop(a);h=M.get(b)
    if h is None:M[b]=g;continue
    k=len(h['v']);M[b]={q:np.concatenate([h[q],g[q]+(k if q=='f' else 0)]) for q in h}
for l in LAMPS:assert len(l)==4
COL=np.concatenate(B.col);nt={m:len(g['f']) for m,g in M.items()};print('삼각형',sum(nt.values()),'재질',len(M),'차트',len(B.charts),'라이트맵 높이',B.sys[0],'등',len(LAMPS));print(sorted(nt.items(),key=lambda t:-t[1])[:22])
OUT=unary_union([WALK.intersection(box(XW,YB,0,YG)).difference(box(-104.5,236,0,300)),box(-150,YB,-112,235)]).buffer(0)
pickle.dump(dict(mesh=M,charts=B.charts,lamps=LAMPS,col=COL,cols=[c[:3] for c in COLS if c[0]>XW and c[1]<YG],solids=[np.array(b.exterior.coords) for b in BLK]+[STN],outline=np.array(max(polys(OUT),key=lambda p:p.area).exterior.coords)),open(os.environ.get('WORK','/tmp/w3')+'/scene.pkl','wb'))
