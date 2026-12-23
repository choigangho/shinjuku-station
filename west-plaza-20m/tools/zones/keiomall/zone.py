# 게이오몰 지하상가. 평면은 국교성 실내지도(확인). 높이와 무늬의 근거는 NOTES.md
from zk_atlas import A as AK,SHOPS,KEYS
from shapely.affinity import affine_transform
from shapely.geometry import MultiPoint
JOIN=os.environ.get('JOIN','')                                          # 1이면 옆 구역과 만나는 곳의 임시 벽을 뺀다
UE,UN,O0=np.array([.9932,.1164]),np.array([-.1164,.9932]),np.array([-164.,0.])
W2=lambda u,t:O0+u*UE+t*UN
ut=lambda p:np.array([(np.asarray(p,float)-O0)@UE,(np.asarray(p,float)-O0)@UN])
TW=lambda g:affine_transform(g,[UE[0],UN[0],UE[1],UN[1],*O0])            # (u,t) 도형을 지도 좌표로
ZN,ZS_=.60,-1.15;TS=[(-400,ZS_),(-43,ZS_),(-9,ZN),(52,ZN),(88,0.),(400,0.)]   # 바닥 높이: t(남북 거리)만의 함수
zt=lambda t:float(np.interp(t,[a for a,_ in TS],[b for _,b in TS]));zf=lambda p:zt(ut(p)[1])
CH,CHH=3.00,2.97
_quad=B.quad
def _safe(mat,o,du,dv,*a,**k):                                            # 넓이가 없는 면은 건너뛴다
    if np.linalg.norm(np.cross(np.asarray(du,float),np.asarray(dv,float)))>1e-7:_quad(mat,o,du,dv,*a,**k)
B.quad=_safe
rgk=np.random.default_rng(76)
class Pl:
    """(u,t) 축에 맞춘 평면 한 장. 남북으로 기울 수 있다"""
    def __init__(s,u0,u1,t0,t1,up,res,dz=0.):
        s.r=(u0,u1,t0,t1);s.up=up;s.z=(zt(t0)+dz,zt(t1)+dz);a=W2(u0,t0);b=W2(u1,t0);d=W2(u0,t1)-a;dz_=s.z[1]-s.z[0]
        s.ch=B.plane_chart((*a,s.z[0]),(*(b-a),0),(*d,dz_),res) if up else B.plane_chart((*W2(u0,t1),s.z[1]),(*(b-a),0),(*-d,-dz_),res)
        n=np.array([*(-UN*dz_/(t1-t0)),1.]);s.n=n/np.linalg.norm(n)*(1 if up else -1)
    def put(s,mat,poly,uvm,uv0=(0,0),collide=False,dz=0.,uvf=None):
        u0,u1,t0,t1=s.r
        for p in polys(poly):
            v,f=tri(p);q=np.stack([(v-O0)@UE,(v-O0)@UN],1);a=(q[:,0]-u0)/(u1-u0);b=(q[:,1]-t0)/(t1-t0)
            assert -.002<a.min() and a.max()<1.002 and -.002<b.min() and b.max()<1.002,(mat,a.min(),a.max(),b.min(),b.max())
            V=np.c_[v,s.z[0]+b*(s.z[1]-s.z[0])+dz];UV=uvf(v) if uvf else (q-np.array(uv0))/uvm
            B.addfix(mat,V,np.tile(s.n,(len(v),1)),UV,f if s.up else f[:,::-1],B.cuv(s.ch,np.clip(a,0,1),np.clip(b if s.up else 1-b,0,1)),False)
            if collide:SLOPEC.append(p)
SLOPEC=[]
def slope_col(c=3.):
    """비탈 바닥의 충돌면. 보이는 무늬 조각은 길고 가늘어 걷다가 걸리므로, 3m 칸으로 나눈 면을 따로 쓴다"""
    G=unary_union([p.buffer(.002,join_style=2) for p in SLOPEC]);T=[]
    for a,b in zip(TS[:-1],TS[1:]):
        lo,hi=max(a[0],-150.),min(b[0],200.);n=max(1,round((hi-lo)/c))
        for i in range(n):
            t0,t1=lo+(hi-lo)*i/n,lo+(hi-lo)*(i+1)/n
            for u0 in np.arange(-60,60,c):
                for p in polys(G.intersection(TW(box(u0,t0,u0+c,t1)))):
                    if p.area>.002:v,f=tri(p);T.append(np.c_[v,[zf(q) for q in v]][f])
    B.col.append(np.concatenate(T))
def wq(mat,p,q,z0,z1,res=.08,uvm=1.6,collide=True,u0=0.):
    """벽 한 칸. p에서 q로: 보는 사람의 왼쪽에서 오른쪽. 아래는 바닥 높이 + z0, 위는 바닥 높이 + z1"""
    p,q=np.array(p,float),np.array(q,float);a,b=zf(p),zf(q);L=np.hypot(*(q-p));n=max(1,int(L/8))
    for i in range(n):
        s0,s1=p+(q-p)*i/n,p+(q-p)*(i+1)/n;h0,h1=zf(s0),zf(s1);d=(*(s1-s0),h1-h0);o=np.array([*s0,h0+z0])
        ch=B.plane_chart(o,d,(0,0,z1-z0),res);V=np.array([o,o+d,o+d+[0,0,z1-z0],o+[0,0,z1-z0]]);l=[u0+L*i/n,u0+L*(i+1)/n];nn=np.cross(d,(0,0,1));nn=nn/np.linalg.norm(nn)
        B.addfix(mat,V,np.tile(nn,(4,1)),np.array([[l[0],-V[0,2]],[l[1],-V[1,2]],[l[1],-V[2,2]],[l[0],-V[3,2]]])/uvm,np.array([[0,1,2],[0,2,3]]),B.cuv(ch,np.array([0,1,1,0.]),np.array([0,0,1,1.])),collide)
def seg(p,q):
    """왼쪽 p, 오른쪽 q인 벽 앞면의 좌표계와 길이"""
    p,q=np.array(p,float),np.array(q,float);d=(q-p)/np.hypot(*(q-p));return PR.Fr(B,(p+q)/2,(d[1],-d[0]),zf((p+q)/2)),float(np.hypot(*(q-p)))
def wpoly(F,mat,P,y,uvm,res=.07):
    """앞면의 (x,z) 도형 하나에 벽을 붙인다(구멍 가능)"""
    x0,z0,x1,z1=P.bounds;ch=B.plane_chart(F.p((x0,y,z0)),F.d((x1-x0,0,0)),(0,0,z1-z0),res)
    for q in polys(P):
        v,f=tri(q);V=np.array([F.p((a,y,b)) for a,b in v]);B.addfix(mat,V,np.tile(F.d((0,-1,0)),(len(v),1)),np.c_[v[:,0]/uvm,-V[:,2]/uvm],f,B.cuv(ch,(v[:,0]-x0)/(x1-x0),(v[:,1]-z0)/(z1-z0)))
def ccol(F,x0,x1,y,z0,z1):
    P=[F.p((x0,y,z0)),F.p((x1,y,z0)),F.p((x1,y,z1)),F.p((x0,y,z1))];B.col.append(np.array([[P[0],P[1],P[2]],[P[0],P[2],P[3]]]))
def pic(F,k,x,y,z,w,h,mat='zk_at',sub=True):F.quad(mat,(x-w/2,y,z),(w,0,0),(0,0,h),uv=AK[k],sub=(max(1,int(w/.5)),max(1,int(h/.5))) if sub else None)
def lamp(p,z,k):LAMPS.append((float(p[0]),float(p[1]),float(z),k))
sp1={}                                                                    # 실내지도의 칸: 가게 위치를 점으로 찾는다
SPB=[(c,Polygon(p[0]).buffer(0)) for c,p in sp]
def space(x,y):return next(P for c,P in SPB if P.contains(Point(x,y)))
fixt=[]                                                                   # 놓은 가구(다각형)
exec(compile(open(ZDIR+'/plan.py').read(),ZDIR+'/plan.py','exec'))        # 평면과 바닥·천장·벽
exec(compile(open(ZDIR+'/shops.py').read(),ZDIR+'/shops.py','exec'))      # 가게
exec(compile(open(ZDIR+'/dress.py').read(),ZDIR+'/dress.py','exec'))      # 기둥, 계단, 간판, 소품
exec(compile(open(ZDIR+'/seal.py').read(),ZDIR+'/seal.py','exec'))        # 이은 자리와 모서리의 틈 메우기
