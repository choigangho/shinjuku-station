"""JR 서쪽 개찰구 앞(plaza_W5)을 새로 짓는다. 건물선(bl) 동쪽의 역 콘코스 전체를 이 구역이 갖고, W3와 W4에는 광장 쪽만 남긴다.
남쪽 끝(y<168), 백화점 통로 안, 북쪽 계단, 개찰구 안쪽(x>-66)은 옛 모형을 그대로 가져와 빛만 다시 굽는다.
쓰는 법: WORK=<임시 폴더> python3 w5.py <국교성 실내지도 폴더> <옛 plaza_W3, W4, W5가 있는 폴더>
[확인] 벽 덩어리와 점자 띠(실내지도), [계산] 기둥 격자, 천장 높이, 간판 자리(비공개 참고 사진의 각도), [추정] 글귀, 상품, 가려진 곳
자리는 건물 축으로 적는다: e 동쪽(개찰구 쪽), n 북쪽. P(e,n)이 지도 좌표를 돌려준다"""
import sys,os,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../plazaW3')
from pzkit import *
import pzkit
from shapely.ops import unary_union
from shapely.prepared import prep
from scipy.sparse import csr_matrix;from scipy.sparse.csgraph import connected_components
import shapefile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../..')
from split import clip
from pyproj import Transformer
SHP,OLD=sys.argv[1:3];HERE=os.path.dirname(os.path.abspath(__file__));A5=json.load(open(HERE+'/atlas5.json'));R=np.random.default_rng(55)
E=np.array([.9839,-.1787]);U=np.array([.1787,.9839]);P=lambda e,n:e*E+n*U;en=lambda x,y:(np.array([x,y])@E,np.array([x,y])@U)
ZV,ZL,ZN,ZM,ZG,YS=5.50,2.80,2.42,2.68,2.50,168.                                                # 높은 홀, 개찰구 쪽 조개 천장, 북쪽·가운데 조개 천장, 발매기 앞, 개찰구, 옛 모형과 만나는 남쪽 선
def Pg(*q):return Polygon([P(*a) for a in q])
def FR(e,n,f,z=0.):return Fr(B,P(e,n),f,z)
def uvs(k,a=0.,b=1.,c=0.,d_=1.):u=A5[k];return (u[0]+(u[2]-u[0])*a,u[1]+(u[3]-u[1])*c,u[0]+(u[2]-u[0])*b,u[1]+(u[3]-u[1])*d_)
def pic(F,x,w,z,h,k,mat='p5_at',y=-.004,sub=None,uv=None):F.quad(mat,(x-w/2,y,z),(w,0,0),(0,0,h),uv=uv or uvs(k),sub=sub or (max(2,int(w/.4)),max(2,int(h/.4))))
def framed(F,x,w,z,h,k,mat='p5_ad',t=.045,d=.07,fm='steel'):F.box(fm,x-w/2-t,x+w/2+t,-d,0,z-t,z+h+t,'xXyzZ');pic(F,x,w,z,h,k,mat,-d-.002)
def between(a,b):a,b=np.asarray(a,float),np.asarray(b,float);L=np.hypot(*(b-a));u=(b-a)/L;return Fr(B,(a+b)/2,(u[1],-u[0])),L     # a에서 b로 갈 때 오른쪽을 보는 면
def put(n,p,f,z=0.,c=True):
    f=np.array(f,float);f/=np.hypot(*f);p=np.array(p,float);I=PP.INFO[n]
    if I['kind']=='floor':p=p+f*I['min'][1]                                                   # 뒤판이 아니라 앞면을 자리에 맞춘다
    PP.place(B,n,*p,PP.facing(*f),z,c)
def pl(n,p,f,z=0.,c=True):PP.place(B,n,*p,PP.facing(*f),z,c)
def joints(F,L,z0,z1,step,off=0.,m='dark',w=.008):
    for x in np.arange(-L/2+step+off,L/2-.1,step):F.quad(m,(x-w/2,-.0025,z0),(w,0,0),(0,0,z1-z0))
def rows(F,L,zs,m='dark',w=.007):
    for z in zs:F.quad(m,(-L/2,-.0025,z-w/2),(L,0,0),(0,0,w),sub=(max(1,int(L)),1))
def solid(q,z0=0,z1=2.6):
    q=np.array(q,float)
    for a,b in zip(q,np.roll(q,-1,0)):B.col.append(np.array([[[*a,z0],[*b,z0],[*b,z1]],[[*a,z0],[*b,z1],[*a,z1]]]))
def L5(x,y,z,k):LAMPS.append((x,y,z,k))
# ================= 외곽 덩어리 [확인: 실내지도]
SP=[]
T=Transformer.from_crs(4326,6677,always_xy=True);ox,oy=T.transform(139.7006,35.6896)
def shp(n):
    for q in shapefile.Reader(f'{SHP}/ShinjukuTerminal_B1_{n}',encoding='utf-8').iterShapeRecords():
        if q.shape.points:yield q.record.as_dict().get('category'),np.array([T.transform(*p[:2]) for p in q.shape.points])-(ox,oy)
K1,K2=np.array([-99.64,203.65]),np.array([-91.75,202.09]);KN2,KN1=np.array([-89.55,213.45]),np.array([-97.4,215.1])      # 매표소와 계단
W1_,W2_,W3_,W4_=np.array([-106.47,207.28]),np.array([-102.62,206.5]),np.array([-99.64,221.67]),np.array([-107.66,223.3])       # 서쪽 가게 덩어리
NB=Polygon([(-80.1,201.85),(-78.43,223.54),(-60,226),(-60,203.4),(-71.6,201.1),(-72.05,200.15)])       # 발매기 뒤
SB=Polygon([(-81.1,179.4),(-84.45,166.),(-85.4,161.5),(-60,161.5),(-60,176.9),(-66.5,176.5)])
EV=Polygon([(-113.2,183.5),(-110.0,182.85),(-112.94,168.3),(-115.8,168.9)]);DB=Polygon([(-104.93,183.1),(-100.2,182.1),(-103.5,166.8),(-108.2,167.8)])      # 승강기, 백화점
SBK=Polygon([(-95.9,181.8),(-91.35,180.95),(-91.35,165.5),(-98.7,166.8)]);KS=Polygon([(-90.76,183.25),(-87.65,182.6),(-91.15,165.4),(-94.2,166.0)])      # 계단, 매점
XB=np.array([(bl(y),y) for y in(YS,231.)])
HALL=Polygon([(bl(YS),YS),(-60,YS),(-60,231),(bl(231),231)])
# 옛 모형을 남길 자리
NW=Pg((-150,206.95),(-105.2,206.95),(-105,240),(-150,240))                                     # 북쪽 계단과 그 벽
SF=[(-116.6,184.13),(-113.2,183.5),(-110.0,182.85),(-104.93,183.1),(-100.2,182.1),(-95.9,181.8),(-91.35,180.95)]      # 남쪽 앞면의 줄
PASS=Polygon(SF+[(-94.3,YS-.1),(-118.5,YS-.1)])
PAID=box(-66,YS,-50,231)
POCK=Polygon([(-112.2,203.2),(-108.,205.6),(-106.75,207.1),(-106.3,209.1),(-104.75,217.1),(-107.7,217.9),(-107.4,223.35),(-107.0,228.2),(-109.,231)])      # 에스컬레이터가 있는 서북쪽 구석
SOUTH=box(-125,150,-50,YS)
keepz=unary_union([SOUTH,PAID,PASS.buffer(-.22),NW]);KP=prep(keepz);PK=prep(POCK)
# ================= 옛 모형 읽기: 남길 것만
FLO={'cobble','terr','pinkfloor','jrfloor','jrdark','odfloor','floor'};kept=0;ZMAX=2.97
def cut(g):
    """옛 세모를 남길 자리의 경계선(x=-66, y=168, n=206.95, z=2.97)에서 나눈다. 세모 한가운데만 보고 고르면 걸친 세모가 삐죽하게 남는다"""
    A=np.concatenate([g[k] for k in('v','n','uv','lm')],1).astype(float);f=g['f']
    for a,b,c in((1,0,-66.),(0,1,YS),(.1787,.9839,206.95)):
        Q=np.c_[A[:,0]+120,A[:,2],200-A[:,1],A[:,3:]];Q,f,_=clip(Q,f,(a,b,c,-1e4,1e4,-1e4,1e4));A=np.c_[Q[:,0]-120,200-Q[:,2],Q[:,1],Q[:,3:]]
    Q=np.c_[A[:,2]+120,A[:,1],np.full(len(A),200.),A[:,0],A[:,3:]];Q,f,_=clip(Q,f,(1,0,ZMAX,-1e4,1e4,-1e4,1e4));A=np.c_[Q[:,3],Q[:,1],Q[:,0]-120,Q[:,4:]]
    lm=A[:,8:10];lm[(lm<0).any(1)]=-1;return dict(v=A[:,:3],n=A[:,3:6],uv=A[:,6:8],lm=lm,f=f)
KFL=[];NBK=Polygon([(-107.3,228.6),(-107.0,227.4),(-101.6,226.2),(-98.6,227.6),(-98.75,228.55),(-101.9,229.2),(-102.4,229.3),(-102.75,227.75),(-106.6,228.5)])
for u in('plaza_W5','plaza_W3','plaza_W4'):
    OJ,OM,OC=unit(OLD,u)
    for m,g in OM.items():
        g=cut(g);t=g['v'][g['f']];c=t.mean(1);k=c[:,0]>bl(c[:,1]) if u!='plaza_W5' else np.ones(len(c),bool)
        k&=(c[:,1]<231.02)
        S_=np.array([SOUTH.covers(Point(q)) for q in c[:,:2]]);Z=c[:,2];K_=np.array([KP.contains(Point(q)) for q in c[:,:2]]);O_=np.array([PK.contains(Point(q)) for q in c[:,:2]]);nb=(np.abs(c[:,0]-bl(c[:,1]))<.62)&(c[:,1]>YS)
        gate=(np.abs(c[:,0]+72.25)<1.15)&(c[:,1]>178)&(c[:,1]<200.4)&m.startswith('prop_') &(Z<1.1)
        fl=(np.abs(Z)<.02)&(m in FLO);tac=m in('tactile2','ktac','tactile')
        hi=(Z>ZMAX)&~S_&(c[:,0]<-66)
        nw=np.array([NW.contains(Point(q)) for q in c[:,:2]])
        hi&=~nw;ok=S_|(K_&~hi)|(O_&~hi&~fl&(m not in('plaster',)))|(nb&(Z<2.92)&~fl)|gate|tac
        if m in('prop_black','prop_dark','darkpil','prop_screen','prop_lit','prop_print3','at6lit','redm','steel','prop_steel'):ok&=~(nw&(Z<2.95)&(Z>.03)&np.array([min(np.hypot(q[0]-a,q[1]-b) for a,b in((-94.86,226.66),(-87.52,225.16),(-80.42,223.76)))<1.45 for q in c]))
        ok&=~((Z<2.88)&(Z>.02)&np.array([NBK.contains(Point(q)) for q in c[:,:2]]))
        k&=ok;F_=g['f'][k]
        if not len(F_):continue
        if fl.any():KFL+=[Polygon(q).buffer(.004) for q in g['v'][g['f'][k&fl]][...,:2] if Polygon(q).area>1e-5]
        kept+=len(F_);q_,iv=np.unique(F_,return_inverse=True);F_=iv.reshape(-1,3);v,n,uv,lm=(g[q][q_] for q in('v','n','uv','lm'));LM=np.full((len(v),2),-1.)
        if (lm[:,0]>=0).any():
            L=connected_components(csr_matrix((np.ones(2*len(F_)),(np.r_[F_[:,0],F_[:,0]],np.r_[F_[:,1],F_[:,2]])),shape=(len(v),)*2),False)[1]
            for q in np.unique(L[lm[:,0]>=0]):
                w=np.flatnonzero(L==q);N=n[w[0]]
                if np.abs(n[w]-N).max()>.02:continue
                a=np.array([-N[1],N[0],0.]) if abs(N[2])<.9 else np.array([1.,0,0]);a/=np.linalg.norm(a);b=np.cross(N,a);Q=np.c_[v[w]@a,v[w]@b];lo,hi_=Q.min(0),Q.max(0);dd=np.maximum(hi_-lo,1e-3)
                if min(dd)<.10 or max(dd)>150:continue
                o=v[w[0]]+a*(lo[0]-Q[0,0])+b*(lo[1]-Q[0,1]);ch=B.plane_chart(o,a*dd[0],b*dd[1],.07 if max(dd)<60 else .12);LM[w]=B.cuv(ch,(Q[:,0]-lo[0])/dd[0],(Q[:,1]-lo[1])/dd[1])
        B.add(m,v,n,uv,LM,F_)
    c=OC.mean(1);zt=OC[...,2].max(1);zb=OC[...,2].min(1);q=c[:,:2];K_=np.array([KP.contains(Point(a)) or PK.contains(Point(a)) for a in q]);east=c[:,0]>bl(c[:,1]) if u!='plaza_W5' else np.ones(len(c),bool)
    dark=nw_=np.array([min(np.hypot(a[0]-x_,a[1]-y_) for x_,y_ in((-94.86,226.66),(-87.52,225.16),(-80.42,223.76)))<1.3 for a in q])
    ok=(zt<.05)|(K_&~(dark&(zb>-.05)))|(np.abs(c[:,0]-bl(c[:,1]))<.62)|((np.abs(c[:,0]+72.25)<1.15)&(zt<1.3));k=east&ok&(zt>-9)
    if u!='plaza_W5':k&=(zt>=.05)|(np.abs(zt)<.05)
    B.col.append(OC[k])
    for l in OJ['lamps']:
        x,y,z=l[0]-120,200-l[2],l[1]
        if (u=='plaza_W5' or x>bl(y)) and (y<YS or x>-66 or ((PASS.contains(Point(x,y)) or NW.contains(Point(x,y)) or PK.contains(Point(x,y))) and z<ZMAX)):L5(x,y,z,2 if z<2.6 else 3)
print('가져온 옛 세모',kept,'등',len(LAMPS))
# ================= 기둥 격자 [계산]
CO=lambda k:-142.6+7.78*k
GP=[(CO(k),172.7) for k in range(4)];BP=[(CO(3)-.0,199.7),(CO(2),199.7),(CO(2),207.3),(CO(3),207.3)]
BP=[en(-89.09,219.05),en(-97.02,220.69),en(-95.68,228.07),en(-87.91,226.66)]
CA,CC,CJ,CY,CH,CW=(np.array(q) for q in((-84.28,203.54),(-78.83,189.94),(-74.88,188.72),(-82.3,217.75),P(CO(2),185.2),P(-133.62,185.2)))
# ================= 천장 구역
EB,EM,ME,MW,MW2,NS=-116.3,-119.6,-127.35,-135.5,-134.6,161.7                                    # 전광판 면, 발매기 위 광고 면, 가운데 바닥판의 동·서 면
JE=-108.2                                                                                    # 개찰구 평천장이 시작하는 곳
blk=unary_union([Polygon([W1_,W2_,W3_,W4_]),NB,Polygon([K1,K2,KN2,KN1])])
LOWN=Pg((-160,197.),(EM,197.),(EM,190.),(-100,190.),(-100,215),(-160,215)).intersection(HALL).difference(NB);NM=Polygon([(-120,190),(-79.0,190),(-77.2,216.5),(-120,216.5)])
MACH=Pg((EM,183.9),(-100,183.9),(-100,199.),(EM,199.)).intersection(HALL).difference(NB)
GIN=MACH.intersection(box(-71.95,190,-60,215));MACH=MACH.difference(GIN)                              # 개찰구 안쪽(발매기 벽의 동쪽)은 개찰구 천장에 든다
LOWN=LOWN.difference(MACH).difference(GIN).difference(Polygon([W1_,W2_,W3_,W4_])).difference(NW);GATE=Pg((JE,140),(-60,140),(-60,183.9),(JE,183.9)).intersection(HALL).difference(SB).union(GIN.buffer(.004)).difference(PAID)
LOWE=Pg((EB,140),(JE,140),(JE,183.9),(EB,183.9)).intersection(HALL).difference(SB).difference(PAID);MZ=Pg((MW,NS),(ME,NS),(ME,184.4),(MW2,184.4),(MW2,176.5),(MW,176.5))
STR=Polygon([K1,K2,KN2,KN1]);HIGH=HALL.difference(unary_union([LOWN,MACH,GIN,LOWE,GATE,PAID,NB,SB,NW,Polygon(SF+[(-91.35,176.),(-93.,YS-1),(-130,YS-1)]).difference(Polygon([(-95.9,182),(-91.3,181),(-92.4,176.),(-97.1,177.)]))])).buffer(-.001)
HIGH=max(polys(HIGH.buffer(.002)),key=lambda p:p.area)
# ================= 바닥
for u in('jr_north_J1','plaza_W1','plaza_W6','plaza_W7'):                                         # 이웃 구역의 바닥은 다시 깔지 않는다
    for m,g in unit(HERE+'/../../../game/data',u)[1].items():
        t=g['v'][g['f']];t=t[(np.abs(t[...,2]).max(1)<.03)&(t[...,0].max(1)>-150)&(t[...,1].max(1)>YS)&(t[...,1].min(1)<231)]
        if m in FLO:KFL+=[Polygon(q).buffer(.004) for q in t[...,:2] if Polygon(q).area>1e-5]
FLR=HALL.difference(unary_union([*KFL,NB,KS.buffer(-.05),Polygon([W1_,W2_,W3_,W4_]).buffer(-.05),STR.buffer(-.75)])).difference(Polygon([(-104.4,231),(-98.62,228.52),(-84.4,225.8),(-82.5,229),(-82.5,231)]))
JRF=Pg((-108.4,140),(-60,140),(-60,190),(-108.4,190)).union(PAID.buffer(.01)).intersection(FLR);PNK=Pg((-128.,140),(-108.4,140),(-108.4,163.4),(-117.,164.4),(-122.,163.6),(-128,161.2)).intersection(FLR);PTH=Pg((-160,165.2),(-122,165.2),(-108.4,166.2),(-108.4,169.6),(-122,168.6),(-160,168.4)).intersection(FLR)
COB=FLR.difference(unary_union([JRF,PNK,PTH]));CN=Pg((-160,193.6),(-100,193.6),(-100,220),(-160,220))
def cuv(n0,PN):return lambda v:np.c_[(v@E-CO(0))/7.78,-(v@U-n0)/PN]
flat('p5_cob',COB.difference(CN),0,uv=cuv(172.7,12.5));flat('p5_cobn',COB.intersection(CN),0,uv=cuv(199.7,7.6))
BD=.42;dk=JRF.intersection(unary_union([Pg((-108.4,140),(-108.4+BD,140),(-108.4+BD,190),(-108.4,190)),Pg((-105.7,140),(-105.7+BD,140),(-105.7+BD,190),(-105.7,190))]))
rot=lambda k:(lambda v:np.c_[(v@E)/k,-(v@U)/k])
flat('jrfloor',JRF.difference(dk),0,uv=rot(4.8));flat('jrdark',dk,0,uv=rot(4.8));flat('pinkfloor',PNK,0,uv=rot(4.8));flat('terr',PTH,0,uv=rot(2.4))
FP=prep(COB)
for i in range(34):                                                                           # 때운 자리: 어두운 판 [계산: 사진에 보이는 수, 추정: 자리]
    e,n=-146+R.random()*38,160+R.random()*46;p=P(e,n)
    if not FP.contains(Point(p).buffer(.5)):continue
    w,h=.07+.10*R.random(),.05+.06*R.random();a=R.integers(2);d_=(E,U)[a];k=(U,-E)[a];B.quad('p5_char' if R.random()<.2 else 'mbase',(*(p-d_*w-k*h),.0016),(*(d_*2*w),0),(*(k*2*h),0));[B.quad('dark',(*(p-d_*w-k*h),.0013),(*(d_*(2*w+.02)),0),(*(k*(2*h+.02)),0))]
# ================= 조개 천장 [계산: 되풀이 3.9m, 밑변 3.2, 높이 2.9]
BXR=[(-81.75,219.9),(-79.0,219.4),(-78.4,223.4),(-81.1,225.0),(-82.0,224.9)]
def tri3(w,h,r,m=9):
    q=Polygon([(-h/2,-w/2),(-h/2,w/2),(h/2,0)]).buffer(-r*.62).buffer(r,16);q=np.array(q.exterior.coords)[:-1]
    if Polygon(q).exterior.is_ccw is False:q=q[::-1]
    l=LineString(np.r_[q,q[:1]]);n=96;return np.array([l.interpolate(i/n,normalized=True).coords[0] for i in range(n)])
TR=tri3(3.62,3.22,.72);TR-=[(TR[:,0].max()+TR[:,0].min())/2,0];CV=[];SM=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def cuvw(V,z,m,n):
    """비탈에서도 결이 늘어나지 않게, 가운데에서 잰 길이로 편 좌표"""
    R=V[:-1].reshape(m,n,2);h=z[:-1].reshape(m,n);d=np.hypot(R[...,0],R[...,1]);D=R/d[...,None];s=np.zeros((m,n));r0=np.zeros(n);h0=np.full(n,z[-1]);t=np.zeros(n)
    for i in range(m-1,-1,-1):t=t+np.hypot(d[i]-r0,h[i]-h0);s[i]=t;r0,h0=d[i],h[i]
    return np.concatenate([(D*s[...,None]).reshape(-1,2),[[0,0]]])
def cove(c,ax,z0,reg,tube=1):
    """c 가운데, ax: 밑변에서 꼭짓점을 향하는 쪽. 밑변 가까이에 형광등이 한 줄"""
    ax=np.array(ax,float);ay=np.array([-ax[1],ax[0]]);Q=TR[:,:1]*ax+TR[:,1:]*ay+c;pg_=Polygon(Q)
    if not reg.buffer(-.10).contains(pg_) or any(pg_.buffer(.05).intersects(q) for q in CV):return
    CV.append(pg_);n=len(TR);th=np.arctan2(TR[:,1],TR[:,0]);rr=np.hypot(*TR.T);o=np.argsort(th);TH=np.r_[th[o]-2*np.pi,th[o],th[o]+2*np.pi];RR=np.tile(rr[o],3)
    def H(u,v):                                                                             # 높이: 13cm 턱, 둥근 어깨, 밑변 쪽으로 부푼 지붕
        s=np.hypot(u,v)/np.interp(np.arctan2(v,u),TH,RR);s=np.clip(s,0,1);sh=SM((1-s)/.20);t=np.clip(.5-u/3.0,0,1);return .13+.11*sh+.21*(1-s**2)**.9*(.55+.75*t)
    def Nn(u,v):
        h=.01;gx=(H(u+h,v)-H(u-h,v))/(2*h);gy=(H(u,v+h)-H(u,v-h))/(2*h);N=np.stack([gx,gy,-np.ones_like(gx)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);return np.concatenate([N[...,:1]*ax+N[...,1:2]*ay,N[...,2:]],-1)
    u0,v0=TR.min(0);u1,v1=TR.max(0);r_=.055;w,h=int((u1-u0)/r_)+2,int((v1-v0)/r_)+2;uu,vv=np.meshgrid(np.linspace(u0,u1,w),np.linspace(v0,v1,h));s=np.hypot(uu,vv)/np.interp(np.arctan2(vv,uu),TH,RR);f=np.minimum(1,.985/np.maximum(s,1e-6));U_,V_=uu*f,vv*f;Pp=np.concatenate([U_[...,None]*ax+V_[...,None]*ay+c,(z0+H(U_,V_))[...,None]],-1);NN=Nn(U_,V_);ch=B.chart(Pp+NN*.004,NN)
    ring=[1.,.95,.90,.84,.74,.60,.42,.2];V=np.concatenate([TR*s for s in ring]+[[[0,0]]]);z=H(V[:,0],V[:,1]);W3=np.c_[V[:,:1]*ax+V[:,1:]*ay+c,z0+z];F_=[]
    for i in range(len(ring)-1):
        for k in range(n):a,b=i*n+k,i*n+(k+1)%n;F_+=[[a,b,b+n],[a,b+n,a+n]]
    F_+=[[(len(ring)-1)*n+k,(len(ring)-1)*n+(k+1)%n,len(ring)*n] for k in range(n)];B.addfix('p5_cove',W3,Nn(V[:,0],V[:,1]),cuvw(V,z,len(ring),n)/2.,F_,B.cuv(ch,(V[:,0]-u0)/(u1-u0),(V[:,1]-v0)/(v1-v0)))
    a=np.r_[Q,Q];d_=np.roll(TR,-1,0)-np.roll(TR,1,0);nn=np.c_[-d_[:,1],d_[:,0]];nn/=np.hypot(*nn.T)[:,None];nn=nn[:,:1]*ax+nn[:,1:]*ay;nn=np.where(((Q-c)*nn).sum(1)[:,None]>0,-nn,nn);l=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]
    ss=np.linspace(0,1,n)[None];per=np.r_[Q,Q[:1]];LW=int(9.4/.06);t_=np.linspace(0,n,LW);i0=np.minimum(t_.astype(int),n-1);ft=(t_-i0)[:,None];pq=per[i0]*(1-ft)+per[i0+1]*ft;nq=np.r_[nn,nn[:1]];nq=nq[i0]*(1-ft)+nq[i0+1]*ft;hz=np.linspace(.006,.126,4);Pc=np.concatenate([np.broadcast_to(pq[None],(4,LW,2))+nq[None]*.006,np.broadcast_to((z0+hz)[:,None,None],(4,LW,1))],-1);Nc=np.concatenate([np.broadcast_to(nq[None],(4,LW,2)),np.zeros((4,LW,1))],-1);c2=B.chart(Pc,Nc)
    Vv=np.r_[np.c_[per,np.full(n+1,z0)],np.c_[per,np.full(n+1,z0+.13)]];nv=np.r_[nn,nn[:1]];tt=np.arange(n+1)/n;B.addfix('p5_cove',Vv,np.c_[np.r_[nv,nv],np.zeros(2*n+2)],np.c_[np.tile(tt*4.7,2),np.r_[np.zeros(n+1),np.full(n+1,.065)]],[f for k in range(n) for f in([k,k+1,k+n+2],[k,k+n+2,k+n+1])],B.cuv(c2,np.tile(tt,2),np.r_[np.zeros(n+1),np.ones(n+1)]))
    if tube:
        p=c-ax*(TR[:,0].max()-.44);zt=z0+.205;ln=(1.17,.59)[R.random()<.10]
        F=Fr(B,p-ax*.0,ax);F.box('white',-ln-.03,ln+.03,-.03,.03,zt+.02,zt+.10,'xXyYz');F.tube('tube',[(-ln,0,zt),(ln,0,zt)],.016,8);[F.box('white',s*ln-.02,s*ln+.02,-.022,.022,zt-.03,zt+.02,'xXyYz') for s in(-1,1)]
        for i in(-1,0,1):q=p+ay*i*ln*.66;L5(q[0],q[1],zt-.03,1)
RL=-142.6
for k in range(2,4):                                                                         # 가운데 바닥판 아래: 가운데 줄에서 서로 거울처럼
    ec=RL+3.89*(k+.5);s=1 if k==3 else -1
    for j in range(8):cove(P(-129.18 if k==3 else -132.62,161.3+3.9*j),E*s,ZN,MZ,1);cove(P(-129.18 if k==3 else -132.62,163.25+3.9*j),-E*s,ZN,MZ,1)
LOWX=unary_union([LOWE,SB.intersection(Pg((-116,140),(-110.2,140),(-110.2,183.9),(-116,183.9)))]).buffer(.03)
for k in(7,8):
    ec=RL+3.89*(k+.5);s=1 if k==7 else -1
    for j in range(-6,7):cove(P(ec,161.9+3.9*j),E*s,ZL,LOWX,1);cove(P(ec,159.95+3.9*j),-E*s,ZL,LOWX,1)
NOTY=unary_union([LOWN,Polygon(BXR)]).buffer(.03)
for nc,s in((201.05,1),(204.95,-1),(197.15,-1)):
    for i in range(-6,9):cove(P(-121.0+3.9*i,nc),U*s,ZN,NOTY,1);cove(P(-122.95+3.9*i,nc),-U*s,ZN,NOTY,1)
for i in range(6):cove(P(-140.2-1.95*i,203.7),U*(1,-1)[i%2],ZN,NOTY,1)                         # 북쪽 골목
print('조개 천장',len(CV))
cu=unary_union(CV);suv=lambda v:v/2.
flat('p5_stuc',LOWE.difference(cu),ZL,False,uv=suv);flat('p5_stuc',LOWN.difference(cu),ZN,False,uv=suv);flat('p5_char',LOWN.difference(cu.buffer(.03)),ZN+.035,False,uvm=2.,res=.4);flat('p5_stuc',MZ.difference(cu).difference(STR),ZN,False,uv=suv)
flat('p5_plas',MACH,ZM,False,uv=suv);flat('p5_plas',HIGH,ZV,False,uv=suv);flat('p5_plas',HIGH.buffer(-.02),ZV+.04,False,uv=suv,res=.4)
flat('jrceil',GATE,ZG,False,uvm=3.)
def drop(a,b,z0,z1,mat='p5_plas',res=RES,uvm=2.):
    F,L=between(a,b);B.quad(mat,F.p((-L/2,0,z0)),F.d((L,0,0)),F.d((0,0,z1-z0)),res,uvm);return F,L
drop(P(JE,183.9),P(JE,157.),ZG,ZL)                                          # 조개 천장에서 개찰구 천장으로 내려오는 턱
drop((-66,176.),(-66,203.),ZG,ZG+.4,'jrceil');drop((-66,203.),(-66,176.),2.88,2.9,'jrceil')
drop((-94.,YS+.002),(-81.,YS+.002),ZL,3.22);drop((-81.,YS-.002),(-96.,YS-.002),ZL,3.22)               # 남쪽 옛 천장(3.2m)과 만나는 턱
# 개찰구 천장: 판 줄눈, 네모난 매립등 [계산: 판 3.0 x 3.6m]
JO=np.array([-73.9,183.6]);gp=prep(GATE.buffer(-.02));O3=[]
for i in range(-3,8):
    for j in range(-6,8):
        c=JO+E*(i*3.)+U*(j*3.6);q=Polygon([c+E*a+U*b for a,b in((-.66,-.66),(.66,-.66),(.66,.66),(-.66,.66))])
        if not gp.contains(q) or q.buffer(.1).contains(Point(CJ)):continue
        F=Fr(B,c,-U,ZG)
        for a in((-.60,.60,-.53,-.505),(-.60,.60,.505,.53),(-.60,-.575,-.505,.505),(.575,.60,-.505,.505)):F.box('p5_char',*a,-.022,0,'xXyYz')
        F.box('white',-.50,.50,-.40,.40,-.012,0,'xXyYz')
        for s in(-.17,.17):F.quad('tube',(-.45,s+.10,-.016),(.90,0,0),(0,-.20,0),sub=(2,1))
        for a,b in((-.2,-.15),(.2,.15)):q=F.p((a,b,0));L5(q[0],q[1],ZG-.05,5)
for i in range(-4,9):
    for ax in(0,1):
        a=JO+(E*(i*3.+1.5) if ax==0 else U*((i-1)*3.6+1.8));v=U if ax==0 else E;l=LineString([a-v*40,a+v*40]).intersection(GATE)
        for g_ in getattr(l,'geoms',[l]):
            if g_.length>.3:p,q=np.array(g_.coords[0]),np.array(g_.coords[-1]);k=np.array([-(q-p)[1],(q-p)[0]])/g_.length*.011;B.quad('blackm',(*(p+k),ZG-.002),(*(q-p),0),(*(-2*k),0),sub=(max(1,int(g_.length)),1))
# 높은 홀의 두 줄 매립등 [계산: 길이 3.72m, 간격 2.6m]
hp=prep(HIGH.difference(unary_union([Pg((MW-.3,184.),(ME+.3,184.),(ME+.3,193.6),(MW-.3,193.6))])).buffer(-.35));nl=0
def trough(c,L=3.86):
    global nl
    if not hp.contains(LineString([c-E*L/2,c+E*L/2]).buffer(.16)):return False
    F=Fr(B,c,-U,ZV);F.box('white',-L/2-.05,L/2+.05,-.19,-.155,-.02,.0,'xXyYz');F.box('white',-L/2-.05,L/2+.05,.155,.19,-.02,.0,'xXyYz')
    for s in(-1,1):F.box('white',s*(L/2+.02)-.03,s*(L/2+.02)+.03,-.155,.155,-.02,0,'xXyYz')
    F.quad('white',(-L/2,.155,-.004),(L,0,0),(0,-.31,0),sub=(6,1))
    for s in(-.072,.072):F.box('tube',-L/2+.03,L/2-.03,s-.052,s+.052,-.030,-.010,'xXyYz')
    for a in(-1,0,1):q=F.p((a*1.235,0,0));L5(q[0],q[1],ZV-.07,4)
    nl+=1;return True
for j in range(-9,14):
    for i in range(-3,7):trough(P(-144.2+i*4.05,172.7+1.3+2.6*j))
print('매립등',nl)
def down(x,y,z,r=.075,k=2):B.lathe('white',x,y,[(r+.02,z),(r+.02,z-.008),(r,z-.008),(r-.012,z+.0)],18);V=np.r_[[[x+r*np.cos(t),y+r*np.sin(t),z-.004] for t in np.linspace(0,2*np.pi,17)[:-1]],[[x,y,z-.004]]];B.addfix('lamp',V,np.tile([0,0,-1.],(17,1)),np.zeros((17,2)),[[i,(i+1)%16,16] for i in range(16)]);L5(x,y,z-.02,k)
for e in np.arange(MW+.9,ME,1.75):
    for n in np.arange(171.,197.,2.3):p=P(e+(.4 if int(n)%2 else 0),n);down(*p,ZV,.07,3 if n>183 else 2)      # 계단과 찻집 위의 작은 등
for e in(-118.4,-116.3):
    for n in np.arange(185.6,198.,2.35):
        p=P(e,n);down(*p,ZM,.09,1) if MACH.buffer(-.2).contains(Point(p)) else None
def stuck(nm,e,n,z):p=P(e,n);PP.place(B,nm,*p,PP.facing(*(-E)),z,False)
hq=prep(HIGH.buffer(-.5))
def ring(x,y,z):                                                                             # 둥근 겹 환기구
    for r in(.30,.22,.14,.07):B.lathe('p5_plas',x,y,[(r,z-.002),(r-.012,z-.022),(r-.05,z-.004)],24)
    B.lathe('dark',x,y,[(.29,z-.0015),(0,z-.0015)],24)
for i in range(8):
    for j in range(9):
        e,n=-142.4+i*4.05+(j%2)*1.2,164.2+j*5.2-.1;p=P(e,n)
        if not hq.contains(Point(p)) or (MW<e<ME and n>184):continue
        if (i+j)%2:ring(*p,ZV)
        else:
            F=Fr(B,p,-U,ZV);[F.box('p5_pan',*a,-.006,0,'xXyYz') for a in((-.45,.45,-.45,-.43),(-.45,.45,.43,.45),(-.45,-.43,-.43,.43),(.43,.45,-.43,.43))]
        q=P(e+1.3,n+.6)
        if hq.contains(Point(q)):PP.place(B,('sprinkler','smoke','speaker')[(i+2*j)%3],*q,0,ZV,False)
for g_,z in((LOWN,ZN),(MZ,ZN),(LOWE,ZL)):
    b=g_.bounds;m=0
    for t in range(260):
        x,y=b[0]+R.random()*(b[2]-b[0]),b[1]+R.random()*(b[3]-b[1]);q=Point(x,y).buffer(.36)
        if g_.contains(q) and not q.intersects(cu):PP.place(B,('smoke','sprinkler','speaker','diffuser')[m%4],x,y,PP.facing(*(-E)),z,False);m+=1
        if m>14:break
exec(open(HERE+'/w5b.py').read())
