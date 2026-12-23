"""서쪽 지하광장 구간 모형. 평면은 국교성 실내지도(확인), 높이·모듈은 README의 치수표 참고."""
import numpy as np,shapefile,sys,json,pickle,os
from pyproj import Transformer
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
import mapbox_earcut as earcut
from mesh import Builder
from tex import SIGN
from tex2 import A2
from tex3 import A3
from tex4 import A4
from tex5 import A5
from tex6 import A6
from tex7 import A7
import kit as PR
import importlib.util as _iu
_sp=_iu.spec_from_file_location('placed',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../props/props.py'));PP=_iu.module_from_spec(_sp);_sp.loader.exec_module(PP)
from shapely.geometry.polygon import orient
SHP=sys.argv[1]
T=Transformer.from_crs(4326,6677,always_xy=True);ox,oy=T.transform(139.7006,35.6896)
def load(k,lv='B1',T=T):
    out=[]
    for q in shapefile.Reader(f'{SHP}/ShinjukuTerminal_{lv}_{k}',encoding='utf-8').iterShapeRecords():
        g=q.shape
        if not g.points:continue
        p=np.array([(a-ox,b-oy) for a,b in(T.transform(*p[:2]) for p in g.points)])
        parts=list(getattr(g,'parts',[0]))+[len(p)]
        out.append((q.record.as_dict().get('category'),[p[a:b] for a,b in zip(parts,parts[1:])]))
    return out
H=2.90                                   # 천장 높이(확인: 사인계획 치수도 2,880~2,900)
X0,X1,Y0,Y1=-152.,-56.,168.,236.         # 배경까지 포함한 범위
CORE=box(-133,188,-109,213)              # 공들여 만드는 20m 구간
bl=lambda y:-113.9+(y-190)*.1816         # 오다큐 건물선(확인: 실내지도)
CAM=(-119.0,199.56)                       # 비교 사진의 촬영 위치(천장·바닥 격자의 기준점)
B=Builder();R=np.random.default_rng(3);LAMPS=[]
def tri(poly):
    rings=[np.array(poly.exterior.coords)[:-1]]+[np.array(r.coords)[:-1] for r in poly.interiors]
    v=np.concatenate(rings);e=np.cumsum([len(r) for r in rings]).astype('u4')
    return v,earcut.triangulate_float64(v,e).reshape(-1,3).astype(int)
def polys(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1e-3]
class Flat:
    """넓은 수평면. 안쪽은 촘촘하고 바깥은 성긴 라이트맵 두 장을 쓴다."""
    def __init__(s,z,up,b,res):
        x0,y0,x1,y1=b;s.b=b;s.z=z;s.up=up
        s.ch=B.plane_chart((x0,y0,z),(x1-x0,0,0),(0,y1-y0,0),res) if up else B.plane_chart((x0,y1,z),(x1-x0,0,0),(0,y0-y1,0),res)
    def put(s,mat,poly,uvm,collide=False):
        for p in polys(poly):
            v,f=tri(p);x0,y0,x1,y1=s.b;a=(v[:,0]-x0)/(x1-x0);b=(v[:,1]-y0)/(y1-y0)
            assert -1e-3<a.min() and a.max()<1.001 and -1e-3<b.min() and b.max()<1.001,('라이트맵 밖',mat,p.bounds,s.b)
            if not s.up:b=1-b
            V=np.c_[v,np.full(len(v),s.z)]
            B.addfix(mat,V,np.broadcast_to([0,0,1. if s.up else -1.],V.shape),np.c_[(v[:,1]-CAM[1]-.39)/(5*.665),(v[:,0]-CAM[0]-.05)/(6*.52)] if mat=='floor' else mv(v,mat)/uvm if mat in MM else hallv(v)/uvm if mat in HM else kv(v)/uvm if mat in KM else (np.c_[v[:,1]/uvm,v[:,0]/uvm] if s.up else np.c_[v[:,0]/uvm,-v[:,1]/uvm])@np.array([[.9987,-.0506],[.0506,.9987]]),f,B.cuv(s.ch,a,b),collide)
sp=load('Space');fx=[p[0] for _,p in load('Fixture')];tw=[p[0] for _,p in load('TWSILine')]
YS=84.                                    # 남쪽 끝(오다큐 서쪽 지하 개찰구 안쪽)
SOUTH=Polygon([(bl(Y0+.02),Y0+.02),(bl(160.),160.),(-119.45,159.1),(-111.35,157.42),(-111.4,159.),(-107.1,157.8),(-104.9,137.8),(-108.4,137.4),(-108.2,134.1),(-107.,134.2),(-102.0,YS),(-79.0,YS),(-81.1,107.5),(-86.2,150.),(-87.,152.8),(-86.,158.),(-84.5,157.6),(-84.6,161.2),(-85.3,161.5),(-84.,Y0+.02)])   # 확인: 실내지도 외곽, 남쪽 끝만 자름
WORLD0=unary_union([box(X0,Y0,X1,Y1),SOUTH]);cb=CORE.bounds
SLW=[]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kzones.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mzones.py')).read())
WORLD=unary_union([WORLD0.difference(MCUT),PLS,KREG,MREG,QREG]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
solid=[];stairs=[]
for c,ps in sp:
    P=Polygon(ps[0]).buffer(0)
    if not P.intersects(WORLD) or c in('B029','B005'):continue
    if any(P.centroid.distance(Point(k))<1.5 for k in KSKIP):continue
    P=P.intersection(WORLD).difference(unary_union([SREG,QREG]).buffer(.05))
    if P.is_empty:continue
    if c!='B021' and P.area<.4:continue
    if c=='B021':stairs.append((P,ps[0]))
    else:solid+=[(q,c) for q in polys(P)]
walk=unary_union([Polygon(p[0],p[1:]).buffer(0) for c,p in sp if c in('B029','B005','B001','B003')]+[q for q,_ in solid]+[p for p,_ in stairs])
# ---------- 바닥
plaza0=Polygon([(X0,Y0),(bl(Y0),Y0),(bl(Y1),Y1),(X0,Y1)]);hall=WORLD0.difference(plaza0).difference(MCUT);plaza=unary_union([plaza0,PLS]).buffer(.01,join_style=2).buffer(-.01,join_style=2)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zones.py')).read())
void=hall.difference(walk.buffer(.06)).buffer(-.15,join_style=2).buffer(.15,join_style=2);solid+=[(q_,'void') for q in polys(void) for q_ in polys(q.difference(ESB).difference(PAID))]
if os.environ.get('DBG'):print([(c,[round(v,1) for v in q.bounds],round(q.area,1)) for q,c in solid if q.bounds[1]<125])
cross=Polygon([(-152,186.6),(-129,190.6),(-116.5,190.35),(bl(190.2),190.2),(bl(195.1),195.1),(-115.74,196.0),(-118.14,196.34),(-119.48,195.85),(-120.69,195.6),(-122.4,195.29),(-131,194.2),(-152,191.9)]) # 차가 건너는 아스팔트(경계는 사진으로 추정)
fc=Flat(0,True,cb,.06);fo=Flat(0,True,(X0,Y0,X1,Y1),.14);fs=Flat(0,True,(-120.5,YS-.1,-78,Y0),.14);fp=Flat(0,True,PLB,.14)
for F,reg in((fc,CORE),(fo,box(X0,Y0,X1,Y1).difference(CORE)),(fs,SOUTH.intersection(box(-200,0,0,Y0))),(fp,PLS)):
    F.put('floor',plaza.difference(cross).intersection(reg),2.4,True)
    F.put('asphalt',cross.intersection(reg),2.,True)
    for mt,g_,um in HALLF:F.put(mt,g_.intersection(reg),um,True)
B.quad('asphalt',(-178,Y0,-.02),(26,0,0),(0,68,0),.4,2.,collide=True)
def strip(mat,a,b,w,z,pad=0):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.hypot(*d);d/=L;n=np.array([-d[1],d[0]])*w/2
    B.quad(mat,(*(a-n*-1*-1),z),(*(d*L),0),(*(2*n),0),None,1.,sub=(max(1,int(L/.5)),1))
strip('paint',(-151,191.3),(-124.57,194.0),.12,.004);strip('paint',(-124.57,194.0),(-113.4,194.6),.12,.004)
# 점자블록: 위치는 실내지도(확인), 30cm 판과 선형 돌기는 실제 형상으로
twu=[]
for p in tw:
    for a,b in zip(p,p[1:]):
        L=LineString([a,b]).intersection(WORLD)
        if L.is_empty or L.length<.3:continue
        a,b=np.array(L.coords[0]),np.array(L.coords[-1]);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]]);k=int(np.hypot(*(b-a))/.3)
        for i in range(k):
            c=a+d*(.15+i*.3)
            if any(q.contains(Point(c)) for q,_ in stairs) or any(q.contains(Point(c)) for q,_ in solid):continue
            tm='tactile' if c[0]<bl(c[1]) else 'tactile2'
            B.box(tm,(*c,0),d*.148,n*.148,.004,uvm=.6)
            if CORE.buffer(4).contains(Point(c)) or c[0]>-98:
                for j in range(4):
                    o=c+n*(-.1125+.075*j);w=.0085
                    B.quad(tm,(*(o-d*.135-n*(w+.006)),.004),(*(d*.27),0),(*(n*.006),.005),uvm=.6)
                    B.quad(tm,(*(o-d*.135-n*w),.009),(*(d*.27),0),(*(n*2*w),0),uvm=.6)
                    B.quad(tm,(*(o-d*.135+n*w),.009),(*(d*.27),0),(*(n*.006),-.005),uvm=.6)
# ---------- 계단
holes=[]
def stair(P,ring,lit):
    c=ring[:4];e=[np.hypot(*(c[(i+1)%4]-c[i])) for i in range(4)]
    k=0 if e[0]<e[1] else 1
    s1=(c[k],c[(k+1)%4]);s2=(c[(k+2)%4],c[(k+3)%4])
    ctr=np.array([-124.5,199.]) if P.centroid.x>-140 else np.array([-170.,130.]);m1,m2=np.mean(s1,0),np.mean(s2,0)
    if np.hypot(*(m2-ctr))<np.hypot(*(m1-ctr)):s1,s2,m1,m2=s2,s1,m2,m1
    d=(m2-m1);L=np.hypot(*d);d/=L;w=np.array([-d[1],d[0]]);W=np.hypot(*(s1[1]-s1[0]))/2-.12;n=int(L/.3);r=.158
    for i in range(n):
        o=m1+d*.3*i
        B.quad('step',(*(o+w*W),i*r),(*(-w*2*W),0),(0,0,r),.08,1.2,collide=False)
        B.quad('step',(*(o+w*W),(i+1)*r),(*(-w*2*W),0),(*(d*.3),0),.08,1.2)
        B.quad('rubber',(*(o+w*W-d*.004),(i+1)*r+.003),(*(-w*2*W),0),(*(d*.045),0),None,1.,sub=(6,1))
    a=m1+w*W;b=m1-w*W;q=np.array([*(d*.3*n),n*r])
    B.col.append(np.array([[[*a,0],[*b,0],np.r_[b,0]+q],[[*a,0],np.r_[b,0]+q,np.r_[a,0]+q]]))   # 걷기용 경사면
    top=n*r
    for sgn in(1,-1):
        for off,flip in((W,1),(W+.12,-1)):                # 옆벽 안쪽/바깥쪽
            A=m1+w*sgn*off-d*.05;Z0=.92;Lh=.3*n+.05;Zt=top+.92
            V=np.array([[*A,0],[*(A+d*Lh),0],[*(A+d*Lh),Zt],[*A,Z0]]);N=np.array([*(-w*sgn*flip),0.])
            ch=B.plane_chart((*A,0),(*(d*Lh),0),(0,0,Zt),.08) if sgn*flip>0 else B.plane_chart((*(A+d*Lh),0),(*(-d*Lh),0),(0,0,Zt),.08)
            u=np.array([0,1,1,0.]);u=u if sgn*flip>0 else 1-u
            B.addfix('walltile',V,np.broadcast_to(N,(4,3)),np.c_[[0,Lh/1.2,Lh/1.2,0],-V[:,2]/1.2],[[0,1,2],[0,2,3]],B.cuv(ch,u,V[:,2]/Zt),True)
            if flip<0:SLW.append((A,d,Lh,Z0,Zt,N))                                    # 바깥 옆면: polish.py가 거푸집 자국을 넣는다
        A=m1+w*sgn*W-d*.05;e2=w*sgn*.12
        B.quad('walltile',(*A,0),(*e2,0),(0,0,.92),.08,1.2,collide=True) if sgn<0 else B.quad('walltile',(*(A+e2),0),(*(-e2),0),(0,0,.92),.08,1.2,collide=True)
        cap=np.r_[A,.92]
        slope=np.r_[d*Lh,top]
        if sgn>0:B.quad('stone',cap+np.r_[e2,0],np.r_[-e2,0],slope,.08,1.2)
        else:B.quad('stone',cap,np.r_[e2,0],slope,.08,1.2)
        h=A-w*sgn*.07                                       # 나무 손잡이 두 줄
        for z,rr in((.86,.021),(.64,.017)):
            B.tube('wood',[[*(h-d*.25),z],[*h,z],[*(h+d*Lh*.5),z+top*.5],[*(h+d*Lh),z+top]],rr,14,.5)
        for t in np.arange(.25,Lh,1.2):
            B.tube('steel',[[*(h+d*t),.8+top*t/Lh],[*(h+d*t+w*sgn*.05),.78+top*t/Lh]],.008,8)
    e0=m1+d*(.3*n)+w*(W+.12);e1=m1+d*(.3*n)-w*(W+.12);e=e1-e0;sg_=1 if e[0]*0+(e[1]*d[0]-e[0]*d[1])>0 else -1
    if sg_<0:e0,e=e1,-e
    gap=max(0.,(H-top)/.527);se=.3*n+gap+.02                                 # 계단은 지상 광장 구역(z_westground)이 이어받아 땅까지 오른다. 천장 구멍은 계단이 천장보다 높아지는 데까지
    B.quad('walltile',(*e0,0),(*e,0),(0,0,min(H+.3,top)-.03),.08,1.2,collide=True)      # 계단 아래 뒷막음(추정)
    if gap:                                                 # 뒷막음과 천장 사이: 이어지는 계단의 밑면과 옆면(추정)
        o_=np.r_[e0,top-.03];v_=np.r_[d*(gap+.02),H+.02-top+.03];B.quad('white',o_,(*e,0),v_,.10)
        for q_,s_ in((e0,-1),(e0+e,1)):
            V=np.array([[*q_,top-.03],[*(q_+d*(gap+.02)),H+.02],[*q_,H+.02]]);N_=np.r_[e/np.hypot(*e)*s_,0];B.addfix('white',V,np.tile(N_,(3,1)),np.zeros((3,2)),[[0,1,2],[2,1,0]])
    s=1.35;hp=Polygon([m1+w*(W+.12)+d*s,m1-w*(W+.12)+d*s,m1-w*(W+.12)+d*se,m1+w*(W+.12)+d*se]);holes.append(hp)
    Zt=top+2.5;r4=np.array(hp.exterior.coords)[:4]
    if Polygon(r4).exterior.is_ccw is False:r4=r4[::-1]
    for i in range(4):                                      # 천장 위 계단실
        a,b=r4[(i+1)%4],r4[i]
        if ((a+b)/2-m1)@d>se-.05:continue                    # 위쪽 끝은 트임
        B.quad('shaft',(*a,H),(*(b-a),0),(0,0,Zt-H),.12,1.2)
    a,b=m1+w*(W+.12)+d*s,m1-w*(W+.12)+d*s;B.quad('white',(*b,Zt),(*(a-b),0),(*(d*(.3*n-s)),0),.12);LAMPS.extend([(*(m1+d*(.3*n-.4)+w*k),Zt-.15,3) for k in(-.7,.7)])      # 계단실 천장과 위에서 드는 빛
    return m1,d,w,W
N=None
for P,ring in stairs:
    ct=P.centroid
    if ct.x<-116 and ct.y<228 and ct.x>-130:
        q=stair(P,ring,True)
        if ct.y>205:N=q
        else:S=q
    elif ct.x<-148:stair(P,ring,True)
    else:solid.append((P,'B021'))
# 북쪽 계단 양옆 로커 안내판, 로커
def board(c,ax,h,z,face,uv,th=.06,mat='sign',back='white'):
    """ax: 반쪽 너비 벡터(2D). face는 ax 오른쪽(시계방향 90도)"""
    c=np.array(c,float);ax=np.array(ax,float);n=np.array([ax[1],-ax[0]])/np.hypot(*ax)*th/2
    B.quad(mat,(*(c-ax+n),z),(*(2*ax),0),(0,0,h),None,1.,SIGN[uv],sub=(4,4))
    bk=face==2
    if bk:B.quad(mat,(*(c+ax-n),z),(*(-2*ax),0),(0,0,h),None,1.,SIGN[uv],sub=(4,4))
    else:B.quad(back,(*(c+ax-n),z),(*(-2*ax),0),(0,0,h),None,1.,sub=(3,3))
    for s in(1,-1):
        e=c+s*ax;B.quad(back,(*(e-s*n),z),(*(2*s*n),0),(0,0,h),None)
    B.quad(back,(*(c-ax+n),z+h),(*(2*ax),0),(*(-2*n),0),None);B.quad(back,(*(c-ax-n),z),(*(2*ax),0),(*(2*n),0),None)
m,d,w,W=N
for s in(1,-1):
    PP.place(B,'locker_sign',*(m+w*s*(W+.40)-d*.02),PP.facing(*-d))
    q=m+w*s*(W+.50)+d*1.75+w*s*(.32+.31-.31);PP.place(B,'locker_8',*(q),PP.facing(*(w*s)))
for mm,dd,ww in((m,d,w),(S[0],S[1],S[2])):PP.place(B,'stair_sign',*(mm-dd*.15+ww*.5),PP.facing(*-dd),H)
m,d,w,W=S
# ---------- 기둥
def adcol(x,y,r,hi):
    """초록 광고 기둥. 높이 구분은 사인계획 치수도에서 읽음(확인), 지름 1.80m는 협의회 도면(확인)"""
    sg=96 if hi else 40;rs=.05 if hi else .12
    P=lambda mat,a,b,rr=r:B.lathe(mat,x,y,[(rr,a),(rr,b)],sg,res=rs,uvm=1.)
    P('steel',0,.12,r-.03);B.lathe('green',x,y,[(r-.03,.12),(r,.12)],sg)
    P('green',.12,.50)
    B.lathe('panel',x,y,[(r-.012,.51),(r-.012,1.01)],sg);P('green',1.02,1.17)
    P('green',1.17,2.27);P('green',2.27,2.45)
    for z in(2.47,2.52,2.57):B.lathe('green',x,y,[(r,z-.02),(r+.012,z-.012),(r+.012,z+.012),(r,z+.02)],sg)
    B.lathe('panel',x,y,[(r-.012,2.60),(r-.012,2.79)],sg);P('green',2.80,H)
    for z in(.525,1.015,2.595,2.795):B.lathe('steel',x,y,[(r-.014,z-.008),(r+.004,z-.008),(r+.004,z+.008),(r-.014,z+.008)],sg)
    q0=np.radians(17)
    for k in range(4):
        a=q0+k*np.pi/2;h=.545
        B.lathe('ad',x,y,[(r+.012,1.19),(r+.012,2.22)],sg//4,a0=a-h*1.02,a1=a+h*1.02,uv=(SIGN[f'ad{(k+int(x))%2}'][2],SIGN[f'ad{(k+int(x))%2}'][1],SIGN[f'ad{(k+int(x))%2}'][0],SIGN[f'ad{(k+int(x))%2}'][3])[0:0] or tuple(SIGN[f'ad{[0,1,0,1,0,1,2,3][(k+int(abs(x)*3))%8]}']))
        for z0,z1 in((1.145,1.19),(2.22,2.265)):B.lathe('steel',x,y,[(r,z0),(r+.022,z0),(r+.022,z1),(r,z1)],sg//4,a0=a-h*1.12,a1=a+h*1.12)
        for s in(1,-1):
            t=a+s*h*1.07;B.box('steel',(x+(r+.008)*np.cos(t),y+(r+.008)*np.sin(t),1.145),np.array([np.cos(t),np.sin(t)])*.014,np.array([-np.sin(t),np.cos(t)])*.022,1.12)
        t=a+np.pi/4;B.lathe('green',x,y,[(r+.002,.5),(r+.002,1.02)],8,a0=t-.05,a1=t+.05);B.lathe('green',x,y,[(r+.002,2.59),(r+.002,2.80)],8,a0=t-.05,a1=t+.05);B.box('steel',(x+r*np.cos(t),y+r*np.sin(t),.12),np.array([np.cos(t),np.sin(t)])*.02,np.array([-np.sin(t),np.cos(t)])*.022,H-.14)
def whitecol(x,y,r,hi):
    """흰 원형 마감 기둥. 0.93m 각주를 감싸는 지름 1.50m(계산: 도면 축척), 이음매 높이는 도면에서 계산"""
    sg=96 if hi else 40;rs=.05 if hi else .12;g=.006
    B.lathe('granite',x,y,[(r+.004,0),(r+.004,.10)],sg,res=rs)
    zs=[.10,1.29,2.49,H];B.lathe('dark',x,y,[(r-.012,.1),(r-.012,H)],sg//2)
    for z0,z1 in zip(zs,zs[1:]):
        for k in range(4):
            a=np.radians(28)+k*np.pi/2;e=g/r/2
            B.lathe('gloss',x,y,[(r-.012,z0+g/2),(r-.003,z0+g/2),(r,z0+g/2+.003),(r,z1-g/2-.003),(r-.003,z1-g/2)],sg//4,a0=a+e,a1=a+np.pi/2-e,res=None) if 0 else None
            B.lathe('gloss',x,y,[(r,z0+g/2+.003),(r,z1-g/2-.003)],sg//4,a0=a+e,a1=a+np.pi/2-e,res=rs)
            for A,Z in(((r,z1-g/2-.003),(r-.012,z1-g/2)),((r-.012,z0+g/2),(r,z0+g/2+.003))):B.lathe('gloss',x,y,[A,Z],sg//4,a0=a+e,a1=a+np.pi/2-e)
cols=[]
for p in fx:
    P=Polygon(p)
    if not P.intersects(WORLD) or P.centroid.x>-90 or KREG.buffer(.6).contains(P.centroid) or P.bounds[2]-P.bounds[0]>3.:continue
    x,y=P.centroid.coords[0];b=P.bounds;rr=(b[2]-b[0])/2;hi=CORE.buffer(3).contains(Point(x,y))
    if np.hypot(x+117.06,y-195.42)<.3:x,y=-117.4,196.4      # 사진의 바닥점과 이음매 높이로 계산. 실내지도와 약 1m 다름
    if any(q.contains(Point(x,y)) for q,_ in solid):continue
    if (len(p)>10 and rr<.8) or np.hypot(x+142.,y-151.18)<.4:adcol(x,y,.90,hi);r=.92
    else:r=max(.75,rr) if len(p)<10 else rr;whitecol(x,y,r,hi)
    cols.append((x,y,r));t=np.linspace(0,2*np.pi,17)
    for a,c in zip(t,t[1:]):
        p0,p1=[x+r*np.cos(a),y+r*np.sin(a)],[x+r*np.cos(c),y+r*np.sin(c)]
        B.col.append(np.array([[[*p0,0],[*p1,0],[*p1,2.9]],[[*p0,0],[*p1,2.9],[*p0,2.9]]]))
# ---------- 벽체: 실내지도에서 못 걷는 공간을 천장까지 세움
WALLM={'void':'white','B019':'walltile','B022':'white','B023':'white','B001':'walltile','B003':'walltile','B021':'walltile'}
sol=unary_union([q.buffer(.02,join_style=2) for q,_ in solid]).buffer(-.02,join_style=2)
rooms=[]
def carve(o,front,w,d):
    """벽 덩어리에 앞이 열린 방을 판다. 표면에서 살짝 바깥까지 파서 앞벽을 없앤다"""
    global sol
    f=np.array(front,float);f/=np.hypot(*f);e=np.array([-f[1],f[0]]);o=np.array(o,float)
    P=Polygon([o+f*.6-e*w/2,o+f*.6+e*w/2,o-f*d+e*w/2,o-f*d-e*w/2]);sol=sol.difference(P);rooms.append((o,f,w,d))
UB=np.array([.1816,1])/np.hypot(.1816,1);WF=np.array([-UB[1],UB[0]])      # 건물선 방향, 서쪽을 보는 방향
NS=np.array([.1816,-1])*-1;SF=np.array([-.193,-.981])                       # 남쪽을 보는 방향(블록 앞면)
def on(y,off=0.):return np.array([bl(y),y])-WF*-off
STORE=on(213.6,-.32);carve(STORE,WF,6.4,1.5)
_a,_b=np.array([-99.64,203.65]),np.array([-91.75,202.09]);TF=np.array([_b[1]-_a[1],-(_b[0]-_a[0])]);TF/=np.hypot(*TF);TK=(_a+_b)/2;carve(TK,TF,6.6,1.6)
SA,SB_=np.array([-95.9,181.75]),np.array([-91.45,180.95]);SF2=np.array([.18,.984]);SM=(SA+SB_)/2;carve(SM,SF2,3.7,5.2)       # 1층으로 오르는 계단(남쪽 블록)
CURRY=np.array([-113.6,180.4]);CUR=None
NOWALL=unary_union([SBH.buffer(.06)]+[LineString([r[2],r[3]]).buffer(.12) for P_s,r in stairs if P_s.centroid.x<-116])      # 이어지는 계단이 지나가는 자리: 벽 덩어리의 면을 세우지 않음
def wallring(co,mat,z0=0,z1=H,rs=None):
    co=np.array(co)
    for a,b in zip(co,co[1:]):
        L=np.hypot(*(b-a))
        if L<.03 or NOWALL.contains(Point((a+b)/2)):continue
        near=CORE.buffer(6).distance(Point((a+b)/2))<.1
        n=max(1,int(L/12))
        for i in range(n):
            p=a+(b-a)*i/n;q=a+(b-a)*(i+1)/n
            B.quad(mat,(*p,z0),(*(q-p),0),(0,0,z1-z0),.07 if near else .16,2.,collide=True)
for q in polys(sol):
    from shapely.geometry.polygon import orient
    q=orient(q);low=q.bounds[0]>-152.5 and q.bounds[2]<-148.5
    cen=q.representative_point();mat='concrete'
    for s,c in solid:
        if s.contains(cen):mat=WALLM.get(c,'panelw')
    if 164<cen.y<184 and -111<cen.x<-87.4:mat='odstone'
    if cen.y<166 and cen.x<-120:mat='concrete'
    isl=q.bounds[0]>-123 and q.bounds[2]<-118 and q.bounds[3]<185
    if isl:mat='locker'
    if isl:continue
    top=.9 if low else (H if plaza.contains(cen) else ZV)
    wallring(q.exterior.coords,mat,0,top)
    for r in q.interiors:wallring(r.coords,mat,0,top)
    if top<2:v,f=tri(q);B.addfix('stone',np.c_[v,np.full(len(v),top)],np.tile([0,0,1.],(len(v),1)),v,f)
wallring([(X1,Y0),(-84.1,Y0)],'white',0,ZV)
for a_,b_ in zip(list(SOUTH.exterior.coords),list(SOUTH.exterior.coords)[1:]):    # 남쪽 구역의 바깥벽
    a_,b_=np.array(a_),np.array(b_)
    if max(a_[1],b_[1])>Y0-.5 and abs(a_[1]-b_[1])<1:continue
    if max(a_[0],b_[0])<-111.2 and min(a_[1],b_[1])>157.3:continue                # 광장과 게이오 쪽으로 트인 곳
    if max(abs(a_[1]-YS),abs(b_[1]-YS))<.02:continue                              # 남쪽 끝: 오다큐 구역(천장 2.50)으로 이어짐
    wallring([b_,a_] if SOUTH.exterior.is_ccw else [a_,b_],'panelw',0,ZS+.1)
wallring([(X0,Y1),(bl(Y1),Y1)],'white');
wallring([(X1,Y1),(X1,204.6)],'white',0,ZV);wallring([(X1,188.5),(X1,Y0)],'white',0,ZV)      # 그 사이는 JR 북쪽 통로(jrn.py)로 이어진다
# 건물선의 기둥과 인방(사진: 콘크리트 각주)
ud=np.array([.1816,1])/np.hypot(.1816,1);un=np.array([ud[1],-ud[0]])
for y in(160.4,167.6,172,183.2,195.0,205.3,216,226):                     # 195.0은 사진으로 옮김(실내지도 194.0)
    c=np.array([bl(y)+(.35 if y!=195. else .10),y])
    if y==195.:PIER=c
    if y!=216:B.box('concrete',(*c,0),un*.42,ud*.42,ZV,.05,2.,True)
a=np.array([bl(158.9),158.9]);b=np.array([bl(Y1),Y1]);n=7
for i in range(n):
    p=a+(b-a)*(n-i)/n;q=a+(b-a)*(n-i-1)/n                  # 광장 쪽을 보는 면
    B.quad('concrete',(*(q+un*.0),2.72),(*(p-q),0),(0,0,H-2.72),.12,2.) if 0 else None
    B.quad('concrete',(*p,2.72),(*(q-p),0),(0,0,H-2.72),.12,2.) if 0 else None
def facing(mat,p,q,z0,z1,nv,rs=None,uv=None,uvm=2.):
    p,q=np.array(p,float),np.array(q,float);e=q-p
    if np.dot([e[1],-e[0]],nv)<0:p,q=q,p
    B.quad(mat,(*p,z0),(*(q-p),0),(0,0,z1-z0),rs,uvm,uv,sub=None if rs else(6,2))
for i in range(n):
    p=a+(b-a)*i/n;q=a+(b-a)*(i+1)/n
    facing('steel',p,q,2.70,H,-un,.12);facing('panelw',p+un*.3,q+un*.3,2.70,ZV,un,.12)
    B.quad('steel',(*q,2.70),(*(p-q),0),(*(un*.3),0),.12) 
# ---------- 천장: 0.75m 정사각 금속판, 동서 3.0m x 남북 2.25m마다 다운라이트
# (계산: 사진의 판 교점 23개와 기둥의 도면 높이를 함께 맞춤. 판 크기 오차 약 0.015m)
CX,CY=CAM;PX,PY=.75,.75;LX,LY=.134-1.125,.172+1.125;GA=0.
rot=lambda p:np.c_[CX+np.asarray(p)[:,0]*np.cos(GA)-np.asarray(p)[:,1]*np.sin(GA),CY+np.asarray(p)[:,0]*np.sin(GA)+np.asarray(p)[:,1]*np.cos(GA)]
hole=unary_union(holes);ceil_reg=plaza.difference(hole).difference(CANOPY)
cc=Flat(H,False,cb,.06);cw=Flat(H,False,(X0,Y0,X1,Y1),.14);cp=Flat(H,False,PLB,.14);OLDB=box(X0,Y0,X1,Y1)
def cput(Q,hi):
    if hi:cc.put('ceil',Q,4.6);return
    cw.put('ceil',Q.intersection(OLDB),4.6);cp.put('ceil',Q.difference(OLDB),4.6)
def cone(x,y,on,hi,k=1.22):
    sg=48 if hi else 16
    B.lathe('trim',x,y,[(.218*k+.014,H-.0),(.218*k+.018,H-.008),(.218*k+.004,H-.012),(.214*k,H+.002)],sg)
    rr=.165*k;zz=H+.13
    pr=[(.214*k,H+.002),(.208*k,H+.034),(.198*k,H+.072),(.183*k,H+.106),(rr,zz)] if hi else [(.214*k,H),(rr,zz)]
    B.lathe('cone' if on else 'coneoff',x,y,pr,sg,inward=True)
    t=np.linspace(0,2*np.pi,sg+1)[:-1];V=np.c_[x+rr*np.cos(t),y+rr*np.sin(t),np.full(sg,zz)];V=np.r_[V,[[x,y,zz]]]
    B.addfix('lamp' if on else 'coneoff',V,np.tile([0,0,-1.],(sg+1,1)),np.zeros((sg+1,2)),[[i,(i+1)%sg,sg] for i in range(sg)])
circ=lambda x,y,sg,k:Polygon([(x+.218*k*np.cos(t),y+.218*k*np.sin(t)) for t in np.linspace(0,2*np.pi,sg+1)[:-1]])
ni0,ni1=int((PLB[0]-CX)/PX)-4,int((X1-CX)/PX)+4;nj0,nj1=int((PLB[1]-CY)/PY)-4,int((Y1-CY)/PY)+4
colU=unary_union([Point(x,y).buffer(r-.05,8) for x,y,r in cols]+[sol.buffer(-.02)])
dk=0
for i in range(ni0,ni1):
    for j in range(nj0,nj1):
        lx,ly=LX+i*PX,LY+j*PY;g=.0065
        c=rot([(lx-PX/2+g,ly-PY/2+g),(lx+PX/2-g,ly-PY/2+g),(lx+PX/2-g,ly+PY/2-g),(lx-PX/2+g,ly+PY/2-g)]);x,y=rot([(lx,ly)])[0];P=Polygon(c)
        if not P.intersects(ceil_reg):continue
        full=ceil_reg.contains(P);Q=P if full else P.intersection(ceil_reg)
        hi=CORE.buffer(2).contains(Point(x,y));lamp=(i%4==0 and j%3==0);small=(i%4==2 and (j%12==(6 if (i-2)%8==0 else 0) if i!=-2 else j%12==3))
        if full and (lamp or small) and not colU.intersects(Point(x,y).buffer(.3)):
            lit_=lamp and (i,j)!=(-4,0) and R.random()>.03;big=1.22
            Q=Q.difference(circ(x,y,48 if hi else 16,1.22 if lamp else .76))
            if lamp:cone(x,y,lit_,hi)
            else:cone(x,y,False,hi,.76)
            if lit_:LAMPS.append((x,y,H-.01,0))
        cput(Q,hi and CORE.contains(P))
        if full and hi:                                       # 판 사이 홈을 실제로 파기
            for k in range(4):B.quad('groove',(*c[k],H),(*(c[(k+1)%4]-c[k]),0),(0,0,.005))
for q_ in polys(ceil_reg):v,f=tri(q_);B.addfix('dark',np.c_[v,np.full(len(v),H+.2)],np.tile([0,0,-1.],(len(v),1)),v,f)
v2=[];
# 홈 바닥(어두운 판)은 조명 구멍 사이에만 얇게
for ax in(0,1):
    for i in(range(ni0,ni1) if ax==0 else range(nj0,nj1)):
        e=rot([(LX+(i+.5)*PX,-90),(LX+(i+.5)*PX,90)] if ax==0 else [(-90,LY+(i+.5)*PY),(90,LY+(i+.5)*PY)])
        L=LineString(e).intersection(ceil_reg)
        for l in getattr(L,'geoms',[L]):
            if l.length<.1:continue
            p,q=np.array(l.coords[0]),np.array(l.coords[-1]);u=(q-p)/np.hypot(*(q-p));k=np.array([-u[1],u[0]])*.013;zz=H+.0045+ax*.0003
            B.quad('seam',(*(p+k),zz),(*(q-p),0),(*(-2*k),0),sub=(max(1,int(l.length/.5)),1))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'polish.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hall.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'south.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'keio.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'metro.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kpaid.py')).read())
klay();LAMPS0=len(LAMPS);COL0=B.col;KC0=KCOLS;B.part=1;B.col=[];KCOLS=[]          # 여기부터 둘째 파일(keio_b2)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kplat.py')).read())
COL1=B.col;KC1_=KCOLS;B.part=2;B.col=[];KCOLS=[]                             # 셋째 파일(jr_north)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'jrn.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'jrc.py')).read())       # 같은 파일에 중앙 통로를 잇는다
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'jrw.py')).read())       # 같은 파일에 서쪽 통로를 잇는다
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'jre.py')).read())       # 같은 파일에 동쪽 콘코스를 잇는다
jlay();COL2=B.col;KC2_=KCOLS;B.part=0;B.col=COL0;KCOLS=KC0
# ---------- 매달린 큰 안내판(사진: 서쪽), 모니터 상자, 상점 띠
p0,p1=np.array([-126.15,196.55]),np.array([-125.75,204.95]);mid=(p0+p1)/2;half=(p1-p0)/2
board(mid,half,.47,2.385,2,'big',.14,'signlit')
for t in(-.8,0,.8):B.box('steel',(*(mid+half*t),2.85),(.015,0),(0,.015),.05)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'dress.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gapfix.py')).read())
# ---------- 서쪽 차도 가장자리: 난간말뚝과 바깥 하늘
for y in np.arange(170,235,1.7):PP.place(B,'bollard',-152.4,y)
B.quad('skyb',(-178,150,-.5),(0,90,0),(0,0,14))
B.quad('skyb',(-178,150,9),(0,86,0),(27.5,0,0))
facing('concrete',(-178,Y1),(-152,Y1),0,3.4,(0,-1),.3)
facing('concrete',(X0,Y0),(X0,Y1),H,4.4,(-1,0),.3)
B.col.append(np.array([[[-153.2,Y0,0],[-153.2,Y1,0],[-153.2,Y1,3]],[[-153.2,Y0,0],[-153.2,Y1,3],[-153.2,Y0,3]]]))
def room(o,f,w,a,b):
    """손님이 못 들어가는 방(보행 검사에서 제외): 앞면 가운데 o, 앞방향 f, 깊이 a~b"""
    f=np.array(f,float)/np.hypot(*f);e=np.array([-f[1],f[0]])*w/2;return np.array([o-f*a+e,o-f*b+e,o-f*b-e,o-f*a-e])
STAFF=[room(TK,TF,6.7,-.2,1.7),room(K,SF,1.7,-.05,1.85),np.array([sbp(4,1.75),*[sbp(10.0,b) for b in np.arange(1.75,-1.71,-.3)],sbp(10.0,-1.74),sbp(4,-1.74),sbp(4,1.75)])]+[np.array(r)[:4] for P_s,r in stairs if P_s.centroid.x<-116]       # 매표소 안, 과자 매점 안, 계단 밑
if os.environ.get('ZONE'):exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zone_tail.py')).read())      # 따로 만드는 구역 한 곳만 저장
wallseams()
M=B.done();ntri=0;core=0
for m,g in M.items():
    c=g['v'][g['f']].mean(1);k=((c[:,0]>cb[0])&(c[:,0]<cb[2])&(c[:,1]>cb[1])&(c[:,1]<cb[3])).sum();ntri+=len(g['f']);core+=k
print('삼각형',ntri,'핵심 구간',core,'정점',sum(len(g['v']) for g in M.values()),'차트',len(B.charts),'아틀라스 사용',B.sys[0]/4096,B.sys[1]/4096,'조명',len(LAMPS),'텍셀',sum(c[2]*c[3] for c in B.charts))
# 옆 구역에서 넘어오는 빛: 트인 곳 바깥에 보이지 않는 등을 둔다(옆 구역은 따로 굽기 때문. 밝기는 추정)
LAMPS+=[(x,y,.55,3) for x in(-48.6,-45.6,-42.6) for y in(280.,283.5,287.,290.5)]+[(x,y,3.5,3) for x in(-151.,-154.,-157.) for y in(43.2,45.,46.8)]
LAMPS+=[(x,y,2.8,3) for x in(-165.6,-168.6,-171.6) for y in(133.,137.,141.,145.,149.)]+[(x,y,2.4,3) for x in(-99.,-95.,-91.,-87.,-83.) for y in(82.5,79.5,76.5)]+[(x,y,2.95,3) for x in(-102.6,-100.9) for y in(-35.5,-38.5,-41.5)]+[(-57.85+x+y*.09,65.-y,2.6+y*.25,3) for x in(-1.2,1.2) for y in(1.2,3.2)]+[(-41.+x+y*.09,71.2-y,2.6+y*.25,3) for x in(-1.4,0,1.4) for y in(1.2,3.2)]+[(-24.5+x+y*.09,78.9-y,2.6+y*.25,3) for x in(-.8,.8) for y in(1.2,3.2)]+[(-61.9+x,182.6-y,2.6+y*.25,3) for x in(-.8,.8) for y in(1.2,3.2)]+[(44.8+x-y*.119,220.9+y,2.3+max(0,y-1.3)*.4,3) for x in(-.4,.4) for y in(.6,2.6)]+[(-8.93+x+y*.09,81.23-y,2.6+y*.25,3) for x in(-.8,.8) for y in(1.2,3.2)]
LAMPS+=[(-116.6+1.28*i,y,.58,7) for y in(292.4,296.6,299.4) for i in range(8)]                 # 메트로 서쪽 통로의 북쪽 끝(신주쿠니시구치역과 이어지는 곳). 등의 자리는 추정
for m_,g_ in M.items():                                                              # 게이오 터널의 어두운 천장이 위층 통로(z_keiolink, 바닥 +0.21m) 위로 솟지 않게 낮춘다
    if m_.split('|')[0] in('bcave','bcave2'):
        v_=g_['v'];k_=(v_[:,2]>.05)&(v_[:,1]<-40)&(v_[:,1]>-100);v_[k_,2]=.05
pickle.dump(dict(mesh=M,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=cols+KCOLS,raised=RAISED,solids=[np.array(q.exterior.coords) for q in polys(sol) if not(q.bounds[0]>-123 and q.bounds[2]<-118 and q.bounds[3]<185)]+STAFF+EXTRA+[np.array(r.coords) for r in WORLD.interiors]+[np.array(esr(.2,7.4,1.75).exterior.coords),np.array(Polygon([SM-SF2*a+np.array([SF2[1],-SF2[0]])*b for a,b in((2.6,-1.9),(2.6,1.9),(5.4,1.9),(5.4,-1.9))]).exterior.coords)],outline=np.array(WORLD.exterior.coords),tri=(ntri,int(core)),zones=[dict(col=np.concatenate(COL1),cols=KC1_,raised=RAISED2,solids=SOLID2,outline=OUT2,extra=EXTRA2),dict(col=np.concatenate(COL2),cols=KC2_,raised=[],solids=SOLID3,outline=OUT3)]),open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','wb'))
