"""승강장 축 좌표(s 서쪽으로 m, n 북쪽으로 m, z 높이)로 모형을 만드는 도구. 승강장이 중간에서 휘므로 모든 면을 이 좌표에서 만들고 실제 좌표로 옮긴다."""
import sys,os,numpy as np
D_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(D_,'../..'),D_]
from mesh import Builder
import zone_polish as ZP,kit as PR,mapbox_earcut as earcut,importlib.util as _iu
from shapely.geometry import Polygon,Point,LineString,box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
_sp=_iu.spec_from_file_location('placed',os.path.join(D_,'../../../props/props.py'));PP=_iu.module_from_spec(_sp);_sp.loader.exec_module(PP)
from tex import FONT
import importlib;_t=_iu.spec_from_file_location('zntex',D_+'/tex.py');ZT=_iu.module_from_spec(_t);_t.loader.exec_module(ZT);AZ=ZT.AZ
B=Builder();LAMPS=[]
# ---------- 축: s=50까지 곧고, 115까지 반지름 약 400m로 휘고, 다시 곧다(공개 지도의 승강장 외곽으로 계산)
O=np.array([-85.1,-96.15]);A0=np.radians(16.35);SA,SB=50.,115.;K=np.radians(25.7-16.35)/(SB-SA)
_s=np.arange(-60,330,.05);_a=A0+K*np.clip(_s-SA,0,SB-SA);_w=np.stack([-np.cos(_a),-np.sin(_a)],1)*.05;_p=np.cumsum(_w,0)-_w/2;_p=O+_p-np.array([np.interp(0,_s,_p[:,i]) for i in(0,1)])
def C(s,n):
    """축 좌표 -> 실제 x,y"""
    s,n=np.broadcast_arrays(np.asarray(s,float),np.asarray(n,float));a=A0+K*np.clip(s-SA,0,SB-SA);return np.stack([np.interp(s,_s,_p[:,0])-np.sin(a)*n,np.interp(s,_s,_p[:,1])+np.cos(a)*n],-1)
def Ci(x,y):
    q=np.array([x,y],float);v=np.array([np.interp(80,_s,_p[:,0]),0]);s=np.dot(q-O,[-np.cos(A0),-np.sin(A0)]);n=0.
    for _ in range(30):
        e=q-C(s,n);a=A0+K*np.clip(s-SA,0,SB-SA);s+=e@np.array([-np.cos(a),-np.sin(a)]);n+=e@np.array([-np.sin(a),np.cos(a)])
    return float(s),float(n)
def M(p):p=np.asarray(p,float);return np.concatenate([C(p[...,0],p[...,1]),p[...,2:3]],-1)
def dirv(s,d):
    """d: (s방향, n방향, z) -> 실제 방향"""
    a=A0+K*np.clip(s-SA,0,SB-SA);return np.array([-np.cos(a)*d[0]-np.sin(a)*d[1],-np.sin(a)*d[0]+np.cos(a)*d[1],d[2] if len(d)>2 else 0.])
DS={'W':(1,0),'E':(-1,0),'N':(0,1),'S':(0,-1)}
def FR(s,n,d,z=0.):
    """(s,n)에 놓는 소품 틀. 앞면이 d(동서남북)를 본다"""
    return PR.Fr(B,C(s,n),dirv(s,DS[d])[:2],z)
def bil(P,a,b):P=np.asarray(P,float);a=np.asarray(a)[...,None];b=np.asarray(b)[...,None];return P[0]*(1-a)*(1-b)+P[1]*a*(1-b)+P[2]*a*b+P[3]*(1-a)*b
def q4(mat,P,hint,res=None,uv=None,um=1.,collide=False,zr=0.,sub=(1,1)):
    """축 좌표 네 점(둘레 순서)의 면. hint: 앞면이 보는 방향(s,n,z). um: 무늬 한 장의 크기(가로, 세로)"""
    P=np.asarray(P,float);h=np.asarray(hint,float);c=P.mean(0);W=M(P);H=dirv(c[0],h);uu,vv=um if isinstance(um,tuple) else (um,um)
    if uv is None:
        ds,dn=np.ptp(P[:,0]),np.ptp(P[:,1]);uv=np.stack([(P[:,0] if ds>=dn else P[:,1])/uu,-(P[:,2]-zr)/vv],1) if abs(h[2])<.4*np.linalg.norm(h) else np.stack([P[:,0]/uu,P[:,1]/vv],1)
    uv=np.asarray(uv,float);N=np.cross(W[1]-W[0],W[3]-W[0])
    if N@H<0:P=P[[0,3,2,1]];W=W[[0,3,2,1]];uv=uv[[0,3,2,1]];N=-N
    N=N/np.linalg.norm(N);nu,nv=sub;a,b=[k.ravel() for k in np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1))];V=bil(W,a,b);UV=bil(uv,a,b);LM=None
    if res:
        lu=max(np.linalg.norm(W[1]-W[0]),np.linalg.norm(W[2]-W[3]));lv=max(np.linalg.norm(W[3]-W[0]),np.linalg.norm(W[2]-W[1]));w,h_=max(2,int(lu/res)+2),max(2,int(lv/res)+2)
        x,y=np.meshgrid(np.linspace(.004,.996,w),np.linspace(.004,.996,h_));Q=bil(W,x,y)+N*.004;LM=B.cuv(B.chart(Q,np.broadcast_to(N,Q.shape)),a,b)
    F=[]
    for j in range(nv):
        for i in range(nu):k=j*(nu+1)+i;F+=[[k,k+1,k+nu+2],[k,k+nu+2,k+nu+1]]
    B.add(mat,V,N,UV,LM,F,collide)
def split(a,b,step):n=max(1,int(np.ceil(np.linalg.norm(np.asarray(b,float)[:2]-np.asarray(a,float)[:2])/step-1e-6)));t=np.linspace(0,1,n+1);return [(np.asarray(a,float)*(1-t[i])+np.asarray(b,float)*t[i],np.asarray(a,float)*(1-t[i+1])+np.asarray(b,float)*t[i+1]) for i in range(n)]
def wall(mat,a,b,z0,z1,hint,res=.12,um=1.,collide=True,zr=None,step=4.):
    """(s,n) 두 점을 잇는 세운 벽"""
    for p,q in split(a,b,step):q4(mat,[(*p,z0),(*q,z0),(*q,z1),(*p,z1)],(*hint,0),res,None,um,collide,z0 if zr is None else zr)
    if mat=='zn_white' and z1-z0>2.:wseam(a,b,z0,z1,hint)
def wseam(a,b,z0,z1,hint,step=1.2):
    """흰 벽의 판 이음매와 걸레받이(간격은 추정)"""
    a,b=np.asarray(a,float)[:2],np.asarray(b,float)[:2];L=np.hypot(*(b-a));e=(b-a)/L;n=np.array([-e[1],e[0]]);n=n if n@np.asarray(hint[:2],float)>0 else -n;o=a+n*.004;k=max(1,int(round(L/step)));h=(*n,0)
    f=lambda x0,x1,y0,y1,m='mbase',d=0.,sub=(1,1):q4(m,[(*(o+n*d+e*x0),y0),(*(o+n*d+e*x1),y0),(*(o+n*d+e*x1),y1),(*(o+n*d+e*x0),y1)],h,sub=sub)
    for i in range(1,k):f(L*i/k-.0025,L*i/k+.0025,z0+.1,z1,sub=(1,4))
    for i in range(max(1,int(L/2))):t=L/max(1,int(L/2));f(i*t,i*t+t,z0,z0+.10,d=.005,sub=(2,1));f(i*t,i*t+t,z0+.10,z0+.106,'steel',.005)
def bx(mat,s0,s1,n0,n1,z0,z1,f='WENST',res=None,um=1.,collide=False,mats={},zr=None,step=4.):
    """축 방향 상자. f: 만들 면(동서남북, T 위, D 아래)"""
    for d in f:
        m=mats.get(d,mat)
        if d in 'WE':s=s1 if d=='W' else s0;q4(m,[(s,n0,z0),(s,n1,z0),(s,n1,z1),(s,n0,z1)],(*DS[d],0),res,None,um,False,z0 if zr is None else zr)
        elif d in 'NS':
            n=n1 if d=='N' else n0
            for p,q in split((s0,n),(s1,n),step):q4(m,[(*p,z0),(*q,z0),(*q,z1),(*p,z1)],(*DS[d],0),res,None,um,False,z0 if zr is None else zr)
        else:
            z=z1 if d=='T' else z0
            for p,q in split((s0,n0),(s1,n0),step):q4(m,[(p[0],n0,z),(q[0],n0,z),(q[0],n1,z),(p[0],n1,z)],(0,0,1 if d=='T' else -1),res,None,um)
    if collide:
        c=[(s0,n0),(s1,n0),(s1,n1),(s0,n1)]
        for a,b in[(c[i],c[(i+1)%4]) for i in range(4)]+[(c[0],c[2]),(c[1],c[3])]:solid(a,b,z0,z1)
        T_=M([(*k,z1) for k in c]);B.col.append(np.array([T_[[0,1,2]],T_[[0,2,3]]]))
def solid(a,b,z0,z1):
    for p,q in split(a,b,6.):P=M([(*p,z0),(*q,z0),(*q,z1),(*p,z1)]);B.col.append(np.array([P[[0,1,2]],P[[0,2,3]]]))
def tri(poly):
    r=[np.array(poly.exterior.coords)[:-1]]+[np.array(k.coords)[:-1] for k in poly.interiors];v=np.concatenate(r);return v,earcut.triangulate_float64(v,np.cumsum([len(k) for k in r]).astype('u4')).reshape(-1,3).astype(int)
cr=lambda a,b:np.asarray(a)[...,0]*np.asarray(b)[...,1]-np.asarray(a)[...,1]*np.asarray(b)[...,0]
def polys(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1e-4]
def flat(mat,poly,z,up=True,res=.10,um=4.,collide=False,chunk=24.):
    """(s,n) 평면의 수평면. 휘는 곳은 3m 조각으로 나눈다"""
    s0,n0,s1,n1=poly.bounds;k=max(1,int(np.ceil((s1-s0)/chunk)))
    for i in range(k):
        a,b=s0+(s1-s0)*i/k,s0+(s1-s0)*(i+1)/k;g=poly.intersection(box(a,n0-1,b,n1+1))
        if g.is_empty:continue
        c0,m0,c1,m1=g.bounds;w,h=max(2,int((c1-c0)/res)+2),max(2,int((m1-m0)/res)+2);S,Nn=np.meshgrid(np.linspace(c0+.01,c1-.01,w),np.linspace(m0+.01,m1-.01,h));P=np.concatenate([C(S,Nn),np.full((h,w,1),z+(.004 if up else -.004))],-1);nz=np.array([0,0,1. if up else -1.]);ch=B.chart(P,np.broadcast_to(nz,P.shape))
        for j in range(max(1,int(np.ceil((c1-c0)/3.)))):
            for p in polys(g.intersection(box(c0+j*3.,m0-1,min(c0+(j+1)*3.,c1+.001),m1+1))):
                v,f=tri(p);B.addfix(mat,np.c_[C(v[:,0],v[:,1]),np.full(len(v),z)],np.tile(nz,(len(v),1)),v/um,f,B.cuv(ch,(v[:,0]-c0)/(c1-c0),(v[:,1]-m0)/(m1-m0)),collide)
def ringwalls(poly,z0,z1,fn,res=.12,step=4.):
    """걷는 곳 외곽을 따라 안쪽을 보는 벽. fn(중점 s,n, a,b)이 재질(무늬 크기 포함) 또는 None(트인 곳)"""
    for p in polys(poly):
        p=orient(p)
        for r in[p.exterior]+list(p.interiors):
            c=np.array(r.coords)
            for a,b in zip(c,c[1:]):
                L=np.hypot(*(b-a))
                if L<.02:continue
                m=(a+b)/2;d=(b-a)/L;h=(-d[1],d[0])                # 외곽은 반시계, 구멍은 시계라 안쪽은 늘 왼쪽
                k=fn(m[0],m[1],a,b)
                if k is None:continue
                mt,um=k[:2];zz=k[2] if len(k)>2 else (z0,z1);wall(mt,a,b,zz[0],zz[1],h,res,um,True,z0,step)
def swz(poly):
    """축 좌표 다각형 -> 실제 좌표 다각형(긴 변은 나눔)"""
    def r(c):
        c=np.array(c.coords);o=[]
        for a,b in zip(c,c[1:]):o+=[p for p,_ in split(a,b,3.)]
        return C(np.array(o)[:,0],np.array(o)[:,1])
    return Polygon(r(poly.exterior),[r(i) for i in poly.interiors])
# ---------- 계단과 에스컬레이터
def sign(F,k,x,z,w,h,y=-.004,lit=False,sub=None):F.quad('zn_atlit' if lit else 'zn_at',(x-w/2,y,z),(w,0,0),(0,0,h),uv=AZ[k],sub=sub or (max(1,int(w/.5)),max(1,int(h/.5))))
def stairs(sb,D,n0,n1,zb,zt,tr,lab=None,cols=()):
    """sb: 맨 아랫단 앞, D: 올라가는 방향(+1 서, -1 동), tr: 단 너비. cols: 충돌을 함께 넣을 목록"""
    nr=int(round((zt-zb)/.161));rr=(zt-zb)/nr;s=lambda y:sb+D*y;f='E' if D>0 else 'W'
    for i in range(nr):
        y=i*tr;z=zb+i*rr;q4('zn_step',[(s(y),n0,z),(s(y),n1,z),(s(y),n1,z+rr),(s(y),n0,z+rr)],(-D,0,0),.10,None,1.2)
        if i<nr-1:q4('zn_step',[(s(y),n0,z+rr),(s(y+tr),n0,z+rr),(s(y+tr),n1,z+rr),(s(y),n1,z+rr)],(0,0,1),.10,None,1.2)
        q4('zn_nose',[(s(y-.004),n0+.02,z+rr+.003),(s(y+.045),n0+.02,z+rr+.003),(s(y+.045),n1-.02,z+rr+.003),(s(y-.004),n1-.02,z+rr+.003)],(0,0,1),sub=(1,5))
        if lab and i%2==0:
            for c in lab:F=FR(s(y-.004),c,f,z);sign(F,'up',0,.025,.42,.105,0,False,(1,1))
    R=M([(s(-tr),n0,zb),(s(-tr),n1,zb),(s((nr-1)*tr),n1,zt),(s((nr-1)*tr),n0,zt)])
    for c in(B.col,)+tuple(cols):c.append(np.array([R[[0,1,2]],R[[0,2,3]]]))
    return (nr-1)*tr
def rail(pts,n,side,brk=1.):
    """벽 손잡이 두 줄(스테인리스). pts: (s,z) 바닥선"""
    for h,r in((.86,.021),(.64,.017)):B.tube('steel',M([(s,n+side*.07,z+h) for s,z in pts]),r,8)
    for (a,za),(b,zb) in zip(pts,pts[1:]):
        for t in np.arange(.5,abs(b-a),1.5)/max(abs(b-a),1e-6):s=a+(b-a)*t;z=za+(zb-za)*t;B.tube('steel',M([(s,n,z+.80),(s,n+side*.07,z+.84)]),.008,5)
def slope_wall(mat,s0,s1,n,hint,zlo,zhi,res=.14,um=1.,zr=0.,step=3.,collide=False):
    """위아래 선이 기운 벽. zlo, zhi: s -> 높이"""
    for p,q in split((s0,n),(s1,n),step):q4(mat,[(p[0],n,zlo(p[0])),(q[0],n,zlo(q[0])),(q[0],n,zhi(q[0])),(p[0],n,zhi(p[0]))],(0,hint,0),res,None,um,collide,zr)
def escal(st,D,nc,zt,zb,w=.5,out=.265,cols=(),steps=True):
    """st: 위쪽 경사가 시작하는 s, D: 내려가는 방향. 멈춘 에스컬레이터라 걸을 수 있다. 옆은 스테인리스"""
    L=(zt-zb)/np.tan(np.radians(30));s=lambda y:st+D*y;tn=np.tan(np.radians(30));Z=lambda y:zt-np.clip(y,0,L)*tn;f0=(D,0,0)
    n=int(round(L/.4));dy=L/n;dz=(zt-zb)/n
    for i in range(n):
        y=i*dy;z=zt-(i+1)*dz;q4('blackm',[(s(y),nc-w,z),(s(y+dy),nc-w,z),(s(y+dy),nc+w,z),(s(y),nc+w,z)],(0,0,1));q4('msteel',[(s(y),nc-w,z),(s(y),nc+w,z),(s(y),nc+w,z+dz),(s(y),nc-w,z+dz)],f0)
        q4('yellowm',[(s(y+dy-.03),nc-w,z+.004),(s(y+dy),nc-w,z+.004),(s(y+dy),nc+w,z+.004),(s(y+dy-.03),nc+w,z+.004)],(0,0,1))
        for t in(-1,1):q4('yellowm',[(s(y),nc+t*w,z+.004),(s(y+dy),nc+t*w,z+.004),(s(y+dy),nc+t*(w-.03),z+.004),(s(y),nc+t*(w-.03),z+.004)],(0,0,1))
    for a,b,z in((-1.3,0.,zt),(L,L+1.3,zb)):q4('zn_plate',[(s(a),nc-w,z+.005),(s(b),nc-w,z+.005),(s(b),nc+w,z+.005),(s(a),nc+w,z+.005)],(0,0,1),.12,None,.5)
    ya=[-1.05,0.]+list(np.linspace(0,L,8)[1:])+[L+1.05]
    for t in(-1,1):
        i_,o_=nc+t*w,nc+t*(w+out)
        for a,b in zip(ya,ya[1:]):
            P=lambda n_,h0,h1:[(s(a),n_,Z(a)+h0),(s(b),n_,Z(b)+h0),(s(b),n_,Z(b)+h1),(s(a),n_,Z(a)+h1)]
            q4('steel',P(i_,-.34,.90),(0,-t,0),.14);q4('steel',P(o_,-.4,.90),(0,t,0),.14);q4('zn_grey',[(s(a),i_,Z(a)+.90),(s(b),i_,Z(b)+.90),(s(b),o_,Z(b)+.90),(s(a),o_,Z(a)+.90)],(0,0,1),.14)
            for n_ in(i_,o_):
                W_=M(P(n_,-.3,1.25))
                for c in(B.col,)+tuple(cols):c.append(np.array([W_[[0,1,2]],W_[[0,2,3]]]))
        c_=nc+t*(w+out/2);e0,e1=-1.05,L+1.05
        B.tube('blackm',M([(s(e0-.45*np.sin(v)),c_,zt+.48-.45*np.cos(v)) for v in np.linspace(.1,np.pi,12)]+[(s(0),c_,zt+.94),(s(L),c_,zb+.94),]+[(s(e1+.45*np.sin(v)),c_,zb+.48+.45*np.cos(v)) for v in np.linspace(0,np.pi-.1,12)]),.04,10)
        for e,z_,g in((e0,zt,-1),(e1,zb,1)):
            q4('steel',[(s(e),i_,z_),(s(e),o_,z_),(s(e),o_,z_+.9),(s(e),i_,z_+.9)],(g*D,0,0));W_=M([(s(e),i_,z_),(s(e),o_,z_),(s(e),o_,z_+1.2),(s(e),i_,z_+1.2)]);B.col.append(np.array([W_[[0,1,2]],W_[[0,2,3]]]))
            v=np.linspace(0,np.pi,13);rm=[(e+g*.42*np.sin(k),z_+.48+.42*np.cos(k)) for k in v]      # 둥근 끝
            for (y0,h0),(y1,h1),k in zip(rm,rm[1:],(v[1:]+v[:-1])/2):q4('steel',[(s(y0),i_,h0),(s(y1),i_,h1),(s(y1),o_,h1),(s(y0),o_,h0)],(g*D*np.sin(k),0,np.cos(k)))
            for n_,hh in((i_,-t),(o_,t)):V=M([(s(y0),n_,h0) for y0,h0 in rm]);B.addfix('steel',V,np.tile(dirv(s(e),(0,hh,0)),(13,1)),np.array([[y0,h0] for y0,h0 in rm]),[[0,i,i+1] for i in range(1,12)])
    R=M([(s(-1.3),nc-w,zt),(s(0),nc-w,zt),(s(L),nc-w,zb),(s(L+1.3),nc-w,zb),(s(-1.3),nc+w,zt),(s(0),nc+w,zt),(s(L),nc+w,zb),(s(L+1.3),nc+w,zb)])
    for c in(B.col,)+tuple(cols):c.append(np.array([R[[i,i+1,i+5]] for i in range(3)]+[R[[i,i+5,i+4]] for i in range(3)]))
    return L
# ---------- 등과 자잘한 것
def lamp(s,n,z,L=2.4,ax='s',w=.32,kind=8):
    """천장에 묻은 두 줄 형광등: 흰 갓, 관 둘, 실제 빛 둘"""
    a,b=L/2,w/2;c=(a,b) if ax=='s' else (b,a);bx('zn_trough',s-c[0],s+c[0],n-c[1],n+c[1],z-.012,z,'D');bx('zn_white',s-c[0]-.02,s+c[0]+.02,n-c[1]-.02,n+c[1]+.02,z-.010,z,'WENSD')
    for o in(-.07,.07):
        d=(a-.05,.017) if ax=='s' else (.017,a-.05);q=(s,n+o) if ax=='s' else (s+o,n);bx('tube',q[0]-d[0],q[0]+d[0],q[1]-d[1],q[1]+d[1],z-.05,z-.014,'WENSD')
    for t in(-.25,.25):p=C(s+(L*t if ax=='s' else 0),n+(L*t if ax=='n' else 0));[LAMPS.append((p[0],p[1],z-.09,k)) for k in(kind if isinstance(kind,tuple) else (kind,))]
def grille(s,n,z,L=1.2,w=.22,ax='s'):
    a,b=(L/2,w/2) if ax=='s' else (w/2,L/2);bx('zn_grey',s-a,s+a,n-b,n+b,z-.008,z,'WENSD')
    for k in range(4):o=-.075+.05*k;bx('blackm',*( (s-a+.03,s+a-.03,n+o-.014,n+o+.014) if ax=='s' else (s+o-.014,s+o+.014,n-b+.03,n+b-.03)),z-.010,z-.008,'D')
def hang(s,n,d,k,w,h,zb,zc,k2=None,lit=True,mat='zn_grey',back=True):
    """천장에 매단 표지판. d를 보는 앞면과 뒷면"""
    op={'W':'E','E':'W','N':'S','S':'N'}
    for e,kk in((d,k),(op[d],k2 or k))[:2 if back else 1]:F=FR(s,n,e);sign(F,kk,0,zb,w,h,-.064,lit,(max(1,int(w/.4)),2))
    F=FR(s,n,d);F.box(mat,-w/2-.03,w/2+.03,-.06,.06,zb-.03,zb+h+.03,'xXyYzZ')
    for x in(-w*.36,w*.36):F.box('blackm',x-.025,x+.025,-.025,.025,zb+h+.03,zc,'xXyY')
def onwall(s,n,d,k,z,w,h,lit=False,fr='steel',th=.02):F=FR(s,n,d);F.box(fr,-w/2-.02,w/2+.02,-th,0,z-.02,z+h+.02,'xXyzZ');sign(F,k,0,z,w,h,-th-.004,lit)
def sconce(s,n,d,z):F=FR(s,n,d);F.box('steel',-.09,.09,-.03,0,z-.09,z+.09,'xXyzZ');F.box('zn_lampbox',-.075,.075,-.09,-.03,z-.075,z+.075,'xXyzZ');p=F.p((0,-.16,z));LAMPS.append((*p,1))
def prop(name,s,n,d,z,back=True):
    I=PP.INFO[name];v=dirv(s,DS[d])[:2];p=C(s,n)+v*(I['max'][1]+.02 if back else 0);PP.place(B,name,p[0],p[1],PP.facing(*v),z)
def onfloor(k,s,n,d,z,w,h):
    """바닥에 붙인 안내. d: 글자의 위쪽이 향하는 방향"""
    F=FR(s,n,{'W':'E','E':'W','N':'S','S':'N'}[d],z);F.quad('zn_at',(-w/2,-h/2,.004),(w,0,0),(0,h,0),uv=AZ[k],sub=(max(1,int(w/.4)),max(1,int(h/.4))))
def tac(pts,z,dots=(),w=.30):
    """노란 유도 블록"""
    for a,b in zip(pts,pts[1:]):
        for p,q in split(a,b,.30):
            c=(p+q)/2;e=np.array(b,float)-a;e=e/np.hypot(*e)*.148;f=np.array([-e[1],e[0]])*(w/.30);q4('zn_tac' if 0 else 'ktac',[(*(c-e-f),z+.005),(*(c+e-f),z+.005),(*(c+e+f),z+.005),(*(c-e+f),z+.005)],(0,0,1),um=.6)
            for o in(-.105,-.035,.035,.105):g=np.array([-e[1],e[0]])/.148*o;h=np.array([-e[1],e[0]])/.148*.009;q4('yellowm',[(*(c-e*.9+g-h),z+.009),(*(c+e*.9+g-h),z+.009),(*(c+e*.9+g+h),z+.009),(*(c-e*.9+g+h),z+.009)],(0,0,1))
def dotpad(s0,s1,n0,n1,z):q4('bdots',[(s0,n0,z+.006),(s1,n0,z+.006),(s1,n1,z+.006),(s0,n1,z+.006)],(0,0,1),um=.3,sub=(2,2))
def column(s,n,z0,z1,r=.45,clad=None,bands=False):
    p=C(s,n);u=2*np.pi*r/8
    prof=[(r,z0+.12),(r,z1)];B.lathe('zn_rib',p[0],p[1],prof,48,res=.09,uvm=u,collide=True);B.lathe('steel',p[0],p[1],[(r+.02,z0),(r+.02,z0+.12),(r,z0+.12)],48)
    for z in((z0+2.02,z0+2.42) if bands else ()):B.lathe('zn_red',p[0],p[1],[(r+.004,z),(r+.012,z+.006),(r+.012,z+.028),(r+.004,z+.034)],48)
    if clad:
        B.lathe('zn_pink',p[0],p[1],[(r+.012,z0+1.32),(r+.012,z1-.32)],48,res=.10);B.lathe('zn_white',p[0],p[1],[(r+.012,z0+.12),(r+.012,z0+1.32)],48,res=.10);B.lathe('zn_white',p[0],p[1],[(r+.012,z1-.32),(r+.012,z1)],48,res=.10)
def oncol(s,n,k,z,w,h,ang,r=.45,off=.016):
    """둥근 기둥에 감아 붙인 안내판. ang: 가운데가 보는 방향(도, 서쪽 0, 북쪽 90)"""
    v=np.radians(ang);d=dirv(s,(np.cos(v),np.sin(v)))[:2];p=C(s,n);a=np.arctan2(d[1],d[0]);t=w/2/r;u=AZ[k];B.lathe('zn_at',p[0],p[1],[(r+off,z),(r+off,z+h)],14,a0=a-t,a1=a+t,uv=u)
