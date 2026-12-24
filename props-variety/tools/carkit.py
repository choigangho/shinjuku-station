"""차 몸통 도구. 옆모습 윤곽(x,z) 하나로 옆면 둘과, 앞·지붕·뒤·바닥을 잇는 띠를 만든다.
창, 등, 문틈은 옆면(x,z)과 띠(윤곽을 따라 잰 길이 s, 폭 비율 t) 위에 평면 그림처럼 나눠 재질만 바꾼다. 앞이 -x, 옆면이 -y, 바퀴 닿는 바닥이 z=0.
유리는 비치는 재질을 쓸 수 없어(이 모형의 소품 재질은 모두 불투명) 창 안에 좌석과 핸들 그림자를 다른 어두운 재질로 나눠 넣었다."""
from pv import *
import mapbox_earcut as ec
from shapely.geometry import Polygon as Pg,LineString as Ls,LinearRing as Lr,Point,box as bx,MultiPolygon
from shapely.ops import unary_union
import shapely
GLS,SEAT,LAMP='prop_carglass','b_blk:g','prop_headlamp'
def rnd(pts,r=.04):q=Pg(pts);r=min(r,np.sqrt(q.area)*.24);return q.buffer(-r,8).buffer(2*r,8).buffer(-r,8) if r>0 else q
def polys(g):return [q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>1e-7]
class Body:
    def __init__(s,p,pts,W,paint,r=.07,rc=.10,belt=.95,tum=.16,ends=.10,xc=.62,wheels=(),R=.30,crown=(.07,.025),gap=.045,floor=.22,bowz=None):
        """pts: 옆모습 윤곽(반시계나 시계), W: 반폭, r: 옆면이 둥글게 넘어가는 폭, rc: 윤곽 모서리 둥글기"""
        s.p,s.W0,s.paint,s.r,s.belt,s.tum,s.ends,s.wh,s.R,s.crown,s.gap=p,W,paint,r,belt,tum,ends,wheels,R,crown,gap
        q=rnd(pts,rc).simplify(.0025);c=np.array(q.exterior.coords)[:-1]
        if Pg(c).exterior.is_ccw:c=c[::-1]          # 앞 아래 -> 위 -> 뒤 아래 -> 바닥
        i=np.argmin(c[:,0]*.3+c[:,1]);c=np.roll(c,-i,0);s.ring=Lr(c);s.S=Pg(c);s.L=s.ring.length;s.x0,s.z0,s.x1,s.z1=s.S.bounds;s.xm=(s.x0+s.x1)/2;s.hl=(s.x1-s.x0)/2;s.xc=xc*s.hl
        s.sv=np.r_[[s.ring.project(Point(a)) for a in c],s.L]
        s.regs=[];s.tops=[]
    def width(s,x,z):
        e=np.clip((np.abs(x-s.xm)-s.xc)/(s.hl-s.xc),0,1);u=np.maximum(z-s.belt,0);return s.W0-s.ends*e**2.4-s.tum*u*(u/(u+.10))-.05*np.clip((.62-z)/.45,0,1)**2
    def at(s,S):
        S=np.asarray(S,float)%s.L;P=np.array([q.coords[0] for q in shapely.line_interpolate_point(s.ring,S)]);e=.012
        a=np.array([q.coords[0] for q in shapely.line_interpolate_point(s.ring,(S+e)%s.L)])-np.array([q.coords[0] for q in shapely.line_interpolate_point(s.ring,(S-e)%s.L)]);n=np.c_[-a[:,1],a[:,0]];return P,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    def side(s,XZ,off=0.):
        XZ=np.asarray(XZ,float);x,z=XZ.T;pt=shapely.points(XZ);d=shapely.distance(s.ring,pt);sv=shapely.line_locate_point(s.ring,pt);_,n=s.at(sv);k=np.clip((s.r-d)/s.r,0,1);h=np.sqrt(1-k*k);y=s.width(x,z)-s.r*(1-h);e=1e-3
        wx=(s.width(x+e,z)-s.width(x-e,z))/(2*e);wz=(s.width(x,z+e)-s.width(x,z-e))/(2*e);N=np.stack([-wx*h+n[:,0]*k,h,-wz*h+n[:,1]*k],1);N/=np.linalg.norm(N,axis=1,keepdims=True);return np.stack([x,y,z],1)+N*off,N
    def top(s,ST,off=0.):
        S,t=np.asarray(ST,float).T;P,n=s.at(S);w=s.width(P[:,0],P[:,1])-s.r;c=np.where(np.abs(n[:,0])>np.abs(n[:,1]),s.crown[0],s.crown[1])*0+s.crown[1]+(s.crown[0]-s.crown[1])*n[:,0]**2;b=c*(1-t*t);X=np.stack([P[:,0]+n[:,0]*b,w*t,P[:,1]+n[:,1]*b],1);N=np.stack([n[:,0],2*c*t/np.maximum(w,.1),n[:,1]],1);N/=np.linalg.norm(N,axis=1,keepdims=True);return X+N*off,N
    def sof(s,x,z):return s.ring.project(Point(x,z))
    # --- 나누기
    def mesh(s,mat,g,cu,cv,fn,off=0.,rings=()):
        b=g.bounds
        if g.is_empty:return
        us=[b[0]-1]+[u for u in cu if b[0]+1e-4<u<b[2]-1e-4]+[b[2]+1];vs=[b[1]-1]+[v for v in cv if b[1]+1e-4<v<b[3]-1e-4]+[b[3]+1];V=[];F=[];n=0
        for g0 in(rings and [g.intersection(q) for q in rings] or [g]):
            if g0.is_empty:continue
            for i in range(len(us)-1):
                c=shapely.clip_by_rect(g0,us[i],-9,us[i+1],99)
                if c.is_empty:continue
                for j in range(len(vs)-1):
                    for q in polys(shapely.make_valid(shapely.clip_by_rect(c,-9,vs[j],99,vs[j+1]))):
                        R=[np.array(a.coords)[:-1] for a in(q.exterior,*q.interiors)];X=np.concatenate(R);f=ec.triangulate_float64(X,np.cumsum([len(a) for a in R]).astype('u4')).reshape(-1,3);V.append(X);F.append(f.astype(int)+n);n+=len(X)
        if not V:return
        V=np.concatenate(V);F=np.concatenate(F);_,a,inv=np.unique(np.round(V,4),axis=0,return_index=True,return_inverse=True);V=V[a];F=inv.ravel()[F];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
        X,N=fn(V,off);return X,N,V,F
    def put(s,mat,m,both=True):
        if m is None:return
        X,N,V,F=m
        for sg in((-1,1) if both else(1,)):s.p.tri(mat,X*[1,sg,1],N*[1,sg,1],np.c_[V[:,0],-V[:,1]],F)
    def sd(s,mat,g,over=0):s.regs.append((mat,g,over))
    def tp(s,mat,g,over=0):s.tops.append((mat,g,over))
    def band(s,mat,a,b,t=.9,r=.05,t0=None):
        """띠 위의 네모: 윤곽의 점 a에서 b까지, 폭 비율 -t~t"""
        S0,S1=sorted((s.sof(*a),s.sof(*b)));T0=-t if t0 is None else t0;k=s.W0-s.r;g=shapely.affinity.scale(rnd([(S0,T0*k),(S1,T0*k),(S1,t*k),(S0,t*k)],r),1,1/k,origin=(0,0));s.tp(mat,g);return g
    def line(s,pts,w=.007,m='x_blk',off=.0016,close=False):
        """옆면 위의 가는 줄(문틈)"""
        q=np.array(Ls(pts).segmentize(.16).coords);s.rib(q,w,m,off,s.side,True)
    def tline(s,pts,w=.007,m='x_blk',off=.0016):s.rib(np.array(Ls(pts).segmentize(.2).coords),w,m,off,s.top,False)
    def rib(s,q,w,m,off,fn,both):
        X,N=fn(q,off);T=np.gradient(X,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9);B=np.cross(N,T);A=np.stack([X-B*w/2,X+B*w/2]);U=np.stack([np.stack([np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))],np.full(len(X),k*w)],1) for k in(0,1)])
        for sg in((-1,1) if both else(1,)):s.p.grid(m,A*[1,sg,1],np.stack([N,N])*[1,sg,1],U)
    def outline(s,g,w=.02,m='x_blk',off=.002):
        for q in polys(g):
            c=np.array(q.exterior.simplify(.004).segmentize(.2).coords);s.rib(c,w,m,off,s.side,True)
    def on(s,x,z,off=0):X,N=s.side([(x,z)],off);return X[0],N[0]
    def done(s,wheelfn,cell=.24):
        p=s.p;arch=[Point(x,s.R).buffer(s.R+s.gap,14).union(bx(x-s.R-s.gap,-1,x+s.R+s.gap,s.R)) for x in s.wh];A=unary_union(arch) if arch else Pg();cx=np.arange(s.x0-.01,s.x1,cell);cz=np.arange(s.z0+.12,s.z1,cell)
        b=[s.S]+[s.S.buffer(-s.r*k,join_style=2) for k in(.10,.42,1.)];rg=[b[i].difference(b[i+1]) for i in range(3)]+[b[3]];left=s.S.difference(A);todo=[]
        for m,g,_ in s.regs[::-1]:todo.append((m,g.intersection(left)));left=left.difference(g.buffer(1e-6))
        for m,g in todo+[(s.paint,left)]:s.put(m,s.mesh(m,g,cx,cz,s.side,0,rg))
        w=np.r_[-1,-.8,-.4,0,.4,.8,1];full=bx(0,-1,s.L,1);cu=[];
        for a,c in zip(s.sv,s.sv[1:]):cu+=list(np.linspace(a,c,max(1,int(np.ceil((c-a)/.28)))+1)[:-1])
        a,c=s.sof(s.x1-.02,s.z0),s.L;hole=[]
        for x in s.wh:
            q=sorted((s.sof(x-s.R-s.gap,s.z0),s.sof(x+s.R+s.gap,s.z0)))
            for sg in(-1,1):hole.append(bx(q[0],min(sg*.62,sg*1.01),q[1],max(sg*.62,sg*1.01)))
        left=full.difference(unary_union(hole)) if hole else full;todo=[];s.tops.insert(0,('b_blk',bx(s.sof(s.x1-.12,s.z0),-1,s.L,1),0))
        for m,g,_ in s.tops[::-1]:todo.append((m,g.intersection(left)));left=left.difference(g.buffer(1e-6))
        for m,g in todo+[(s.paint,left)]:s.put(m,s.mesh(m,g,cu,w,s.top),False)
        # 바퀴집과 바퀴
        for i,x in enumerate(s.wh):
            Ra=s.R+s.gap;a0=np.arcsin(np.clip((s.z0-s.R)/Ra,-1,1));an=np.linspace(a0,np.pi-a0,17);C=np.c_[x+Ra*np.cos(an),s.R+Ra*np.sin(an)];X,_=s.side(C);yi=s.W0*.60;In=X.copy();In[:,1]=yi;N=np.c_[-np.cos(an),0*an,-np.sin(an)]
            for sg in(-1,1):
                p.grid('b_blk',np.stack([X,In])*[1,sg,1],np.stack([N,N]),np.stack([np.stack([an*Ra,0*an],1),np.stack([an*Ra,0*an+.3],1)]))
                V=np.r_[In,[[x,yi,s.R]]]*[1,sg,1];n=len(In);p.tri('b_blk',V,(0,sg,0),V[:,[0,2]],[[k,k+1,n] for k in range(n-1)])
                yo=s.on(x,s.R+Ra+.02)[0][1]-.022
                with p.push((x,sg*yo,s.R),rx=90 if sg<0 else -90):wheelfn(p,s.R)      # +z가 바깥
def tyre(p,R,ri,w=.18):p.lathe('rub',[(ri,-w),(R-.012,-w),(R,-w+.02),(R,-.018),(R-.016,0),(ri+.012,.004),(ri,-.006)],26)
def wh_steel(p,R,cap='q_gry'):
    """쇠바퀴와 둥근 덮개, 구멍"""
    ri=R*.66;tyre(p,R,ri);p.lathe(cap,[(ri,-.006),(ri-.012,-.004),(ri-.03,-.03),(R*.34,-.012),(R*.22,-.004),(R*.20,.012),(0,.014)],24)
    for i in range(8):
        with p.push(rz=i*45):p.quad('x_blk',(R*.44,-.018,-.0185),(.040,0,-.004),(0,.036,0),n=(0,0,1))
def wh_alloy(p,R,n=5,twin=1,m='alu'):
    ri=R*.70;tyre(p,R,ri);p.lathe('x_blk',[(ri-.02,-.075),(0,-.07)],20);p.lathe(m,[(ri-.022,-.075),(ri-.014,-.01),(ri,-.004)],26);p.lathe(m,[(R*.20,-.04),(R*.19,-.020),(R*.10,-.012),(0,-.011)],14)
    for i in range(n):
        for k in((-1,1) if twin else(0,)):
            with p.push(rz=i*360/n+k*9):p.ext(m,[(-.013-.004*(1-twin)*3,-.05),(.013+.012*(1-twin),-.05),(.009+.010*(1-twin),-.018),(-.009-.010*(1-twin),-.018)],R*.12,ri-.012,caps=False)
def plate(p,x,z,i,s,y=0,yel=0):
    """번호판. 숫자는 지어낸 것"""
    with p.push((x,y,z),rz=-90 if s<0 else 90):p.box('b_yel' if yel else 'q_wht',-.165,.165,-.006,.004,-.082,.082,.002);p.pic('lk_n',.02,-.0072,-.018,.21,.105,'v',(i%8/8+.012,.10,(i%8+1)/8-.012,.90) if 0 else(i%8/8+.02,.06,(i%8+1)/8-.02,.44));[p.box('x_grn' if not yel else 'x_blk',a,b,-.0074,-.006,.048,.066,0) for a,b in((-.075,-.03),(-.02,.02),(.03,.075))];p.box('x_grn' if not yel else 'x_blk',-.140,-.110,-.0074,-.006,-.04,-.005,0)
def mirror(b,x,z,m,w=.10,h=.15,out=.10):
    X,_=b.on(x,z)
    for sg in(-1,1):
        with b.p.push((X[0],sg*(X[1]+out),z)):b.p.rbox(m,.10,.17,-.01,h,.035,.085,.16,e=.012);b.p.quad('chrome',(.0505,sg*.0-.065,.012),(-.006,0,h-.03),(0,.13,0),n=(1,0,0));b.p.rod('b_blk',(.0,-sg*(out+.02),-.01),(0,-sg*.05,.02),.018,6)
def handle(b,x,z,m='chrome',L=.17):
    X,N=b.on(x,z)
    for sg in(-1,1):b.p.box('x_blk',x-L*.36,x+L*.30,*sorted((sg*(X[1]-.004),sg*(X[1]+.002))),z-.022,z+.020,0);b.p.box(m,x-L/2,x+L/2,*sorted((sg*(X[1]+.012),sg*(X[1]+.028))),z-.012,z+.012,.005)
def seats(xs,z,h=.62,w=.13):
    """창 안에 비치는 좌석 등받이와 머리받침(옆모습)"""
    o=[]
    for x in xs:o+=[rnd([(x-.05,z-.5),(x+w-.02,z-.5),(x+w+.09,z+h*.42),(x+.05,z+h*.42)],.03),rnd([(x+.07,z+h*.46),(x+.17,z+h*.46),(x+.20,z+h*.74),(x+.10,z+h*.74)],.025)]
    return unary_union(o)
def ftseats(b,a,c,wheel=-.42):
    """앞뒤 유리에 비치는 좌석 머리, 핸들, 계기판. a 아래, c 위 (윤곽 위의 s)"""
    d=c-a;k=b.W0-b.r;E=lambda s,t,rs,rt:shapely.affinity.scale(Point(0,0).buffer(1,8),rs,rt/k) and shapely.affinity.translate(shapely.affinity.scale(Point(0,0).buffer(1,8),rs,rt/k),s,t)
    o=[]
    for t in(-.45,.45):o+=[bx(a+d*.22,t-.22/k,a+d*.52,t+.22/k),bx(a+d*.56,t-.11/k,a+d*.70,t+.11/k)]
    g=[bx(*sorted((a,a+d*.13))[:1],-1,sorted((a,a+d*.13))[1],1)]
    if wheel is not None:q=E(a+d*.26,-wheel,abs(d)*.24,.19);g.append(q.difference(E(a+d*.26,-wheel,abs(d)*.20,.155)))
    return unary_union([shapely.box(min(q.bounds[0],q.bounds[2]),q.bounds[1],max(q.bounds[0],q.bounds[2]),q.bounds[3]) if q.geom_type=='Polygon' and len(q.exterior.coords)==5 else q for q in o+g])
