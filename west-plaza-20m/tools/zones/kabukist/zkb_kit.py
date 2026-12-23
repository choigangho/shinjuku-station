# 가부키초 입구 거리 구역의 만들기 도구. zone.py에서 exec로 읽는다(B, polys, tri, orient 등은 build.py의 것)
from zkb_atlas import AO
Fz=Ground(ZDIR+'/ground.npz',XG,YG);zf=lambda z,x,y:z(x,y) if callable(z) else np.full(np.shape(x),float(z))
up=lambda h:(lambda x,y:Fz(x,y)+h)
def P4(mat,P,res=.12,uvm=(1.,1.),uv=None,col=False,sub=None):
    """세계 좌표 네 점(반시계)의 면. uv는 네 꼭짓점의 그림 좌표나 (u0,v0,u1,v1)"""
    P=np.asarray(P,float);lu=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3]));lv=max(np.linalg.norm(P[3]-P[0]),np.linalg.norm(P[2]-P[1]))
    n=np.cross(P[2]-P[0],P[3]-P[1]);nl=np.linalg.norm(n)
    if nl<1e-6:return
    n/=nl;bl=lambda a,b:P[0]*((1-a)*(1-b))+P[1]*(a*(1-b))+P[2]*(a*b)+P[3]*((1-a)*b)
    nu,nv=sub or (1,1);a,b=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));a=a.ravel();b=b.ravel();LM=None
    if res:
        w,h=max(2,int(lu/res)+1),max(2,int(lv/res)+1);A=np.clip(np.linspace(0,1,w),.004,.996)[None,:,None];Q=np.clip(np.linspace(0,1,h),.01,.99)[:,None,None];LM=B.cuv(B.chart(bl(A,Q)+n*.004,np.broadcast_to(n,(h,w,3))),a,b)
    if uv is None:U=np.c_[a*lu/uvm[0],-b*lv/uvm[1]]
    elif np.ndim(uv)==1:U=np.c_[uv[0]+a*(uv[2]-uv[0]),uv[3]+b*(uv[1]-uv[3])]
    else:q=np.asarray(uv,float);A,Q=a[:,None],b[:,None];U=q[0]*((1-A)*(1-Q))+q[1]*(A*(1-Q))+q[2]*(A*Q)+q[3]*((1-A)*Q)
    F=[f for j in range(nv) for i in range(nu) for k in[j*(nu+1)+i] for f in([k,k+1,k+nu+2],[k,k+nu+2,k+nu+1])]
    B.addfix(mat,bl(a[:,None],b[:,None]),np.tile(n,(len(a),1)),U,F,LM,col)
def seg(a,b,st=6.):
    a,b=np.array(a,float),np.array(b,float);n=max(1,int(np.ceil(np.hypot(*(b-a)[:2])/st)));return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
def sheet(mat,poly,z,uvm=2.,down=False,res=None,col=False,uv=None):
    """평평하거나 땅을 따라가는 수평면. z는 숫자나 (x,y)의 함수"""
    for p in polys(poly):
        v,f=tri(orient(p));V=np.c_[v,zf(z,v[:,0],v[:,1])];s=-1. if down else 1.;LM=None
        if res:
            x0,y0,x1,y1=p.bounds;w,h=max(2,int((x1-x0)/res)+1),max(2,int((y1-y0)/res)+1);X,Y=np.meshgrid(np.linspace(x0,x1,w),np.linspace(y0,y1,h));LM=B.cuv(B.chart(np.stack([X,Y,zf(z,X,Y)+s*.006],-1),np.broadcast_to(np.array([0,0,s]),(h,w,3))),(v[:,0]-x0)/max(x1-x0,1e-6),(v[:,1]-y0)/max(y1-y0,1e-6))
        B.addfix(mat,V,np.tile([0,0,s],(len(V),1)),np.c_[v[:,0]/uvm,-v[:,1]/uvm] if uv is None else uv(v),f,LM,col)
GR=.25
def ground_chart():
    x0,y0,x1,y1=GB;w,h=int((x1-x0)/GR)+1,int((y1-y0)/GR)+1;X,Y=np.meshgrid(np.linspace(x0,x1,w),np.linspace(y0,y1,h));Z=Fz(X,Y);gy,gx=np.gradient(Z,GR);n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return B.chart(np.stack([X,Y,Z+.02],-1),n)
GCH=ground_chart()
def ground(mat,poly,uvm,dz=0.,col=False,rot=0.):
    """땅 높이를 따라가는 바닥. 4m 칸으로 나눠 같은 높이 격자를 씀"""
    c,s=np.cos(rot),np.sin(rot);x0,y0,x1,y1=GB
    for p in polys(poly.intersection(box(*GB))):
        a,b,e,d=p.bounds
        for i in range(int(np.floor((a+.17)/4)),int(np.ceil((e+.17)/4))):
            for j in range(int(np.floor((b+.17)/4)),int(np.ceil((d+.17)/4))):
                for q in polys(p.intersection(box(i*4-.17,j*4-.17,i*4+3.83,j*4+3.83))):
                    v,f=tri(orient(q));V=np.c_[v,Fz(v[:,0],v[:,1])+dz];B.addfix(mat,V,np.tile([0,0,1.],(len(V),1)),np.c_[(v[:,0]*c+v[:,1]*s)/uvm,-(v[:,1]*c-v[:,0]*s)/uvm],f,B.cuv(GCH,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0)),col)
def floor_col():
    """땅의 충돌면은 바닥 조각과 따로 2m 격자 하나로 만듦(조각 사이 틈이 없게)"""
    X=np.unique(np.r_[GB[0],np.arange(-.17,GB[2],2.),GB[2]].clip(GB[0],GB[2]));Y_=np.unique(np.r_[GB[1],np.arange(323.83,GB[3],2.),GB[3]]);x,y=np.meshgrid(X,Y_,indexing='ij');V=np.stack([x,y,Fz(x,y)],-1);a,b,c,d=V[:-1,:-1],V[1:,:-1],V[1:,1:],V[:-1,1:];B.col.append(np.concatenate([np.stack([a,b,c],-2).reshape(-1,3,3),np.stack([a,c,d],-2).reshape(-1,3,3)]))
def side(mat,a,b,z0,z1,res=None,uvm=1.,st=6.,uv=None):
    """세로 벽: a에서 b로 갈 때 오른쪽을 봄. z0, z1은 숫자나 함수"""
    L=0.
    for p,q in seg(a,b,st):
        l=np.hypot(*(q-p));z=[float(zf(z0,*p)),float(zf(z0,*q)),float(zf(z1,*q)),float(zf(z1,*p))]
        if l>1e-4 and max(z[2]-z[1],z[3]-z[0])>1e-4:P4(mat,[(*p,z[0]),(*q,z[1]),(*q,z[2]),(*p,z[3])],res,uv=[(L/uvm,-z[0]/uvm),((L+l)/uvm,-z[1]/uvm),((L+l)/uvm,-z[2]/uvm),(L/uvm,-z[3]/uvm)],sub=None if res else (1,2 if max(z[2]-z[1],z[3]-z[0])>3 else 1))
        L+=l
def ring(mat,poly,z0,z1,inward=False,res=None,uvm=1.,st=6.):
    for p in polys(poly):
        p=orient(p)
        for r in [p.exterior,*p.interiors]:
            c=np.array(r.coords);c=c[::-1] if inward else c
            for a,b in zip(c,c[1:]):side(mat,a,b,z0,z1,res,uvm,st)
def prism(mat,poly,z0,z1,top=None,res=None,uvm=1.,bottom=None):
    ring(mat,poly,z0,z1,False,res,uvm);sheet(top or mat,poly,z1,uvm,False,res)
    if bottom:sheet(bottom,poly,z0,uvm,True,res)
def path(P,w):return LineString(np.asarray(P)[:,:2]).buffer(w/2,cap_style=2,join_style=2,mitre_limit=2.)
crs=lambda p,q:p[0]*q[1]-p[1]*q[0]
OBS=[]
def obs(p):
    for q in polys(p):OBS.append(q)
def cw(a,b,z0,z1):
    for p,q in seg(a,b,6.):A,C=(*p,float(zf(z0,*p))),(*q,float(zf(z0,*q)));D,E=(*q,float(zf(z1,*q))),(*p,float(zf(z1,*p)));B.col.append(np.array([[A,C,D],[A,D,E],[D,C,A],[E,D,A]]))
class Face:
    """건물 앞면. a에서 b로 갈 때 오른쪽이 바깥. p(s 옆, o 바깥으로, z)"""
    def __init__(s,a,b):s.a,s.b=np.array(a,float),np.array(b,float);s.L=np.hypot(*(s.b-s.a));s.d=(s.b-s.a)/s.L;s.n=np.array([s.d[1],-s.d[0]])
    def p(s,u,o,z):q=s.a+s.d*u+s.n*o;return np.array([q[0],q[1],z])
    def q(s,mat,u0,u1,z0,z1,o0=0.,o1=None,res=None,uvm=1.,uv=None,sub=None):
        o1=o0 if o1 is None else o1;P4(mat,[s.p(u0,o0,z0),s.p(u1,o0,z0),s.p(u1,o1,z1),s.p(u0,o1,z1)],res,(uvm,uvm),uv,sub=sub or (max(1,int((u1-u0)/6)),1))
    def h(s,mat,u0,u1,o0,o1,z,down=False,res=None,uvm=1.):
        q=[s.p(u0,o1,z),s.p(u1,o1,z),s.p(u1,o0,z),s.p(u0,o0,z)];P4(mat,q[::-1] if down else q,res,(uvm,uvm),sub=(max(1,int((u1-u0)/6)),1))
    def box(s,mat,u0,u1,o0,o1,z0,z1,f='flrtb',res=None,uvm=1.):
        if 'f' in f:s.q(mat,u0,u1,z0,z1,o1,res=res,uvm=uvm)
        if 'k' in f:P4(mat,[s.p(u1,o0,z0),s.p(u0,o0,z0),s.p(u0,o0,z1),s.p(u1,o0,z1)],res,(uvm,uvm))
        if 'l' in f:P4(mat,[s.p(u0,o0,z0),s.p(u0,o1,z0),s.p(u0,o1,z1),s.p(u0,o0,z1)],res,(uvm,uvm))
        if 'r' in f:P4(mat,[s.p(u1,o1,z0),s.p(u1,o0,z0),s.p(u1,o0,z1),s.p(u1,o1,z1)],res,(uvm,uvm))
        if 't' in f:s.h(mat,u0,u1,o0,o1,z1,res=res,uvm=uvm)
        if 'b' in f:s.h(mat,u0,u1,o0,o1,z0,True,res,uvm)
    def pan(s,k,u,w,h,z,o=.03,lit=False,frame='zg_steel'):
        """가운데 u, 아래 높이 z에 그림 판"""
        if frame:s.box(frame,u-w/2-.03,u+w/2+.03,0,o,z-.03,z+h+.03)
        s.q('zkb_lit' if lit else 'zkb_at',u-w/2,u+w/2,z,z+h,o+.006,uv=AO[k],sub=(max(1,int(w)),max(1,int(h))))
    def poly(s,u0,u1,o0,o1):return Polygon([s.p(u,o,0)[:2] for u,o in((u0,o0),(u1,o0),(u1,o1),(u0,o1))])
def tube(mat,P,r=.03,n=8):B.tube(mat,P,r,n)
def railing(P,h=1.0,step=2.,bars=3,mat='zg_metal',z=None,r=.03):
    """둥근 쇠기둥과 가로대 난간"""
    z=z or up(0)
    for a,b in zip(P,P[1:]):
        for p,q in seg(a,b,step):
            zp,zq=float(zf(z,*p)),float(zf(z,*q));tube(mat,[(*p,zp-.05),(*p,zp+h)],r*1.25)
            for k in range(bars):e=h*(1-k/bars*.86);tube(mat,[(*p,zp+e),(*q,zq+e)],r if k==0 else r*.7,6)
    q=np.array(P[-1]);tube(mat,[(*q,float(zf(z,*q))-.05),(*q,float(zf(z,*q))+h)],r*1.25)
_ico=None
def blob(mat,c,r,sq=.8,seed=0,rough=.22):
    """잎 덩어리: 울퉁불퉁한 공에 작은 잎 조각을 덧붙임"""
    g=np.random.default_rng(seed);nu,nv=12,7;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-1.35,1.5,nv);T,P=np.meshgrid(th,ph);k=1+rough*(np.sin(T*3+seed)*np.cos(P*4+seed*1.7)*.6+np.sin(T*5+seed*2.3)*np.cos(P*2)*.5);D=np.stack([np.cos(P)*np.cos(T),np.cos(P)*np.sin(T),np.sin(P)*sq],-1);V=(np.array(c)+D*(r*k)[...,None]).reshape(-1,3);N=D.reshape(-1,3)/np.linalg.norm(D.reshape(-1,3),axis=1,keepdims=True);w=nu+1
    F=[f for j in range(nv-1) for i in range(nu) for q in[j*w+i] for f in([q,q+1,q+w+1],[q,q+w+1,q+w])];B.addfix(mat,V,N,np.c_[T.ravel()/6.283*3*max(1,round(r)),P.ravel()*r*.45],F)
    m=int(46*r);t=g.uniform(0,6.283,m);p=g.uniform(-1.1,1.5,m);d=np.stack([np.cos(p)*np.cos(t),np.cos(p)*np.sin(t),np.sin(p)*sq],-1);o=np.array(c)+d*r*g.uniform(.95,1.22,m)[:,None];a=g.normal(0,1,(m,3));a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(a,d);b/=np.linalg.norm(b,axis=1,keepdims=True);s=g.uniform(.16,.34,m)[:,None]*min(1.2,r**.5);V=np.stack([o-a*s,o+a*s,o+b*s*1.3],1);n=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    for sg in(1,-1):B.addfix(mat,V.reshape(-1,3),np.repeat(n*sg,3,0),g.random((m*3,2))*.4,np.arange(m*3).reshape(-1,3))
def bar(mat,a,b,r=.05,n=8):
    """곧은 막대. 끝이 다른 부재에 묻혀도 검게 번지지 않게 끝 가까이에 마디를 더 둠"""
    a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);e=(b-a)/max(L,1e-6)*min(.18,L*.3);tube(mat,[a,a+e,b-e,b],r,n)
def tree(x,y,z,h,r,seed,lf=('zg_leaf','zg_leaf2')):
    g=np.random.default_rng(seed);tube('zg_trunk',[(x,y,z-.2),(x+.05,y,z+h*.3),(x+.1,y+.1,z+h*.7)],.09+h*.012,8);n=5+int(r*1.4)
    for i in range(n):a=i*2.4+g.uniform(0,1);q=r*.62*np.sqrt((i+.3)/n);blob(lf[0] if (i+seed)%3 else lf[1],(x+q*np.cos(a),y+q*np.sin(a),z+h*(.50+.42*(1-q/r)*g.uniform(.75,1.1))),r*g.uniform(.42,.56),.82,seed*31+i)
def lamp_post(x,y,ang,h=11.):
    z=float(Fz(x,y));tube('zg_post',[(x,y,z-.1),(x,y,z+h*.72)],.085,10)
    for s in(1,-1):
        c,q=np.cos(ang)*s,np.sin(ang)*s;tube('zg_post',[(x,y,z+h*.70),(x+c*.5,y+q*.5,z+h*.85),(x+c*1.8,y+q*1.8,z+h*.98),(x+c*2.5,y+q*2.5,z+h)],.05,8);e=np.array([x+c*2.95,y+q*2.95]);B.lathe('zg_post',*e,[(.03,z+h+.16),(.26,z+h+.06),(.30,z+h-.02)],14);B.lathe('zg_white',*e,[(.30,z+h-.02),(.001,z+h-.07)],14)
    obs(Point(x,y).buffer(.2,quad_segs=2))
def pole_sign(x,y,k,w,h,z,ang,two=True):
    """기둥에 단 표지. ang은 바라보는 방향(라디안)"""
    g=float(Fz(x,y));tube('zg_metal',[(x,y,g-.1),(x,y,g+z+h)],.035,8);d=np.array([np.cos(ang),np.sin(ang)]);t=np.array([-d[1],d[0]])
    for s in((1,-1) if two else (1,)):c=np.array([x,y])+d*.05*s;F=Face(c-t*s*w/2,c+t*s*w/2);F.box('zg_metal',0,w,-.02,0,g+z,g+z+h);F.pan(k,w/2,w-.04,h-.04,g+z+.02,o=.004,frame=None)
    obs(Point(x,y).buffer(.15,quad_segs=2))
def cross(c,L,w,ang,gap=.9):
    """건널목: 줄이 늘어선 방향 ang"""
    d=np.array([cos(ang),sin(ang)]);n=np.array([-d[1],d[0]]);c=np.array(c)
    for u in np.arange(-L/2+.25,L/2-.2,gap):ground('zg_line',Polygon([c+d*a+n*b for a,b in((u,-w/2),(u+.45,-w/2),(u+.45,w/2),(u,w/2))]).intersection(road),1.,.006,False)
def signal(x,y,ang,L=5.):
    z=float(Fz(x,y));tube('zg_dark',[(x,y,z-.1),(x,y,z+7.4)],.11,10);d=np.array([cos(ang),sin(ang)]);n=np.array([-d[1],d[0]]);tube('zg_dark',[(x,y,z+5.4),(*(np.array([x,y])+d*L),z+5.7)],.06,8);obs(Point(x,y).buffer(.22,quad_segs=2))
    for s in(1,-1):
        F=Face(np.array([x,y])+d*(L-1.4 if s>0 else L)+n*.1*-s,np.array([x,y])+d*(L if s>0 else L-1.4)+n*.1*-s);F.box('zg_dark',0,1.3,-.1,.05,z+5.45,z+5.87,'flrtb')
        for i,m in enumerate(('zg_dark','zg_dark','lampr')):q=F.p(.24+i*.41,.055,z+5.66);t=np.linspace(0,2*np.pi,17);V=np.array([q+np.r_[F.d*cos(v)*.15,0]+np.array([0,0,.15*sin(v)]) for v in t]);B.addfix(m,np.r_[V,[q]],np.tile(np.r_[F.n,0],(18,1)),np.zeros((18,2)),[[k,k+1,17] for k in range(16)])
def truck(x,y,ang,L=4.6,W=1.95,H=2.9,m='zkb_truck',z=None):
    """작은 짐차: 네모난 짐칸과 운전칸(상표 없음)"""
    d=np.array([cos(ang),sin(ang)]);c=np.array([x,y]);z=float(Fz(x,y)) if z is None else z;F=Face(c-d*L/2-np.array([d[1],-d[0]])*-W/2,c+d*L/2-np.array([d[1],-d[0]])*-W/2);bx=lambda *a,**k:F.box(*a,**k);bx(m,0,L*.70,-W if 0 else 0,W,z+.75,z+H,'flrtbk',.3)
    bx('zkb_truck',L*.72,L,.06,W-.06,z+.45,z+1.25,'flrtk');P4('zg_glass',[F.p(L,.1,z+1.25),F.p(L,W-.1,z+1.25),F.p(L-.35,W-.15,z+2.05),F.p(L-.35,.15,z+2.05)][::-1],None);bx('zkb_truck',L*.72,L-.35,.1,W-.1,z+2.05,z+2.12,'flrtk')
    for o,f in((W-.07,'f'),(.07,'k')):bx('zg_glass',L*.76,L-.36,min(o,.07) if f=='k' else W-.12,o if f=='f' else .12,z+1.25,z+2.05,f);bx('zkb_truck',L*.72,L*.76,.08,W-.08,z+1.25,z+2.05,'flk')
    for f,o0,o1 in(('f',W,W+.015),('k',-.015,0)):
        for u in np.arange(.02,L*.70,L*.70/5):bx('zg_metal',u,u+.05,o0,o1,z+.8,z+H-.05,f)
        for zz in(z+.75,z+H-.07):bx('zg_steel',0,L*.7,o0,o1+(.01 if f=='f' else 0),zz,zz+.07,f)
    [bx('zg_metal',-.02,0,o-.02,o+.02,z+.8,z+H-.05,'l') for o in(.04,W/2,W-.04)];[bx('zg_red',-.02,0,o-.12,o+.12,z+.55,z+.68,'l') for o in(.3,W-.3)]
    bx('zg_dark',.1,L-.1,.1,W-.1,z+.4,z+.75,'flrbk')
    for u in(L*.18,L*.86):
        for o,s in((.02,-1),(W-.02,1)):
            q=F.p(u,o,z+.36);t=np.linspace(0,2*np.pi,17);n=F.n*s
            for r,e,mm in((.36,.0,'zg_dark'),(.2,.01,'zg_metal')):
                V=np.array([q+np.r_[F.d*cos(v)*r*s*-1 if 0 else F.d*cos(v)*r*(1 if s>0 else -1),0]+np.array([0,0,sin(v)*r])+np.r_[n*e,0] for v in t]);B.addfix(mm,np.r_[V,[q+np.r_[n*e,0]]],np.tile(np.r_[n,0],(18,1)),np.zeros((18,2)),[[k,k+1,17] for k in range(16)])
    if 1:obs(F.poly(-.05,L+.05,-.05,W+.05))
def cells(p,st):
    """큰 면을 st 간격의 칸으로 나눔: 꼭짓점마다 빛을 계산하므로 한 점이 가려져도 벽 전체가 검어지지 않게"""
    a,b,c,d=p.bounds;nx,ny=max(1,int(round((c-a)/st))),max(1,int(round((d-b)/st)))
    if nx*ny==1:return [p]
    X,Y=np.linspace(a,c,nx+1),np.linspace(b,d,ny+1);return [q for i in range(nx) for j in range(ny) for q in polys(p.intersection(box(X[i],Y[j],X[i+1],Y[j+1])))]
def wallpoly(mat,R,zmin,um,vm,z00,flat_=.35,st=5.):
    """세로 다각형(고리들)을 zmin 위만 남겨 놓음"""
    r=np.array(R[0]);n=np.zeros(3)
    for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
    l=np.linalg.norm(n)
    if l<.4:return
    n/=l
    if abs(n[2])>flat_:return roofpoly('zg_roofd',R,zmin)
    d=np.array([-n[1],n[0]])/np.hypot(n[0],n[1]);o=r[0,:2];K=[np.c_[(np.array(q)[:,:2]-o)@d,np.array(q)[:,2]] for q in R]
    for q in polys(Polygon(K[0],K[1:]).buffer(0).intersection(box(-999,zmin,999,999))):
        u0,z0,u1,z1=q.bounds;m=n[:2]/np.hypot(*n[:2]);nn=np.r_[m,0] if abs(n[2])<=.02 else n;W=lambda u,z:np.stack([*(o[i]+u*d[i]-(0 if abs(n[2])<=.02 else (z-r[0,2])*n[2]/np.hypot(*n[:2]))*m[i] for i in(0,1)),z],-1);ch=None
        if st<5:                                                             # 가까운 벽은 빛을 그림(0.45m 간격)으로 저장: 간판 뒤 그늘이 벽 전체로 번지지 않음
            w,h=max(2,int((u1-u0)/.45)+1),max(2,int((z1-z0)/.45)+1);X,Y=np.meshgrid(np.linspace(u0,u1,w),np.linspace(z1,z0,h)[::-1]);ch=B.chart(W(X,Y)+nn*.006,np.broadcast_to(nn,(h,w,3)))
        for p in ([q] if ch else cells(q,st)):
            v,f=tri(orient(p));V=W(v[:,0],v[:,1]);B.addfix(mat,V,np.tile(nn,(len(V),1)),np.c_[v[:,0]/um,-(v[:,1]-z00)/vm],f,B.cuv(ch,(v[:,0]-u0)/max(u1-u0,1e-6),(v[:,1]-z0)/max(z1-z0,1e-6)) if ch else None)
def roofpoly(mat,R,zmin=-99):
    r=np.array(R[0])
    if r[:,2].max()<zmin:return
    for p in [c for q in polys(Polygon(r[:,:2],[np.array(q)[:,:2] for q in R[1:]]).buffer(0)) for c in cells(q,8.)]:
        A_=np.c_[r[:,:2]-r[0,:2],np.ones(len(r))];k=np.linalg.lstsq(A_,r[:,2],rcond=None)[0];v,f=tri(orient(p));B.addfix(mat,np.c_[v,(v-r[0,:2])@k[:2]+k[2]],np.tile([0,0,1.],(len(v),1)),v/8.,f)
def lat(mat,x,y,prof,n=14):B.lathe(mat,x,y,prof if prof[0][1]<prof[-1][1] else prof[::-1],n)   # 바깥을 보게 아래에서 위로
def bare_tree(x,y,h,seed,grate=1.1):
    """잎이 진 가로수: 위로 뻗는 가지를 세 번 나눔"""
    g=np.random.default_rng(seed);z=float(Fz(x,y))
    def go(p,d,l,r,k):
        e=p+d*l+np.array([0,0,l*.12]);m=(p+e)/2+g.normal(0,l*.03,3);tube('zkb_bark',[p,m,e],r,6 if k<2 else 4)
        if k==3:return
        t=g.uniform(0,6.28)
        for i in range((5,3,3)[k]):
            a=t+i*6.283/(5,3,3)[k]+g.uniform(-.3,.3);s=(.42,.38,.42)[k]*g.uniform(.7,1.25);q=np.cross(d,[cos(a),sin(a),.1]);q/=np.linalg.norm(q);v=d*cos(s)+q*sin(s);v[2]=max(v[2],.35);v/=np.linalg.norm(v);go(e if i or k==0 else m,v,l*(1.05,.72,.62)[k]*g.uniform(.8,1.15),r*(.52,.55,.5)[k],k+1)
    go(np.array([x,y,z-.1]),np.array([.02,.02,1.]),h*.27,.115+h*.004,0)
    if grate:c=Point(x,y);ground('zkb_earth',c.buffer(.62,quad_segs=5),1.2,.012,False);prism('zg_metal',c.buffer(grate,quad_segs=7).difference(c.buffer(grate-.12,quad_segs=7)),up(-.02),up(.03));obs(c.buffer(.30,quad_segs=3))
def conifer(x,y,h,seed):
    z=float(Fz(x,y));tube('zkb_bark',[(x,y,z-.1),(x,y,z+h*.4)],.05,6)
    for i in range(8):t=i/7;blob('zkb_con',(x,y,z+.62+(h-.8)*t),(.46*(1-t)**.8+.09)*h/3.6,1.15,seed*17+i,.18)
    prism('zg_kerb',Point(x,y).buffer(.5,quad_segs=1),up(-.02),up(.10));obs(Point(x,y).buffer(.52,quad_segs=2))
def bollard(x,y,h=.36,r=.13):
    z=float(Fz(x,y));lat('zkb_blk',x,y,[(r*.92,z-.05),(r,z+.05),(r,z+h*.62),(r*.72,z+h*.88),(.001,z+h)],14);obs(Point(x,y).buffer(r+.05,quad_segs=2))
def post(x,y,w=.2,h=1.05,m='zg_granite'):
    q=Point(x,y).buffer(w/2*1.41,quad_segs=1);prism(m,q,up(-.05),up(h),None,.12);obs(q.buffer(.05))
def lamp_black(x,y,ang,h=5.6):
    """보행자 거리의 검은 네모 기둥 가로등"""
    z=float(Fz(x,y));d=np.array([cos(ang),sin(ang)])
    for w,a,b in((.36,-.05,.5),(.26,.5,2.4),(.36,2.4,2.55),(.22,2.55,h)):prism('zkb_blk',Point(x,y).buffer(w/2*1.41,quad_segs=1),z+a,z+b)
    for s in(1,-1):
        q=np.array([x,y])+d*s*.75;tube('zkb_blk',[(x,y,z+h-.25),(*(np.array([x,y])+d*s*.5),z+h+.02),(*q,z+h-.15)],.03,6);lat('zg_glassl',q[0],q[1],[(.05,z+h-.12),(.17,z+h-.2),(.15,z+h-.62),(.04,z+h-.66)],10);lat('zkb_blk',q[0],q[1],[(.20,z+h-.2),(.12,z+h-.08),(.001,z+h)],10)
    obs(Point(x,y).buffer(.26,quad_segs=2))
def lamp_road(x,y,ang,h=10.5):
    z=float(Fz(x,y));c,s=cos(ang),sin(ang);tube('zg_metal',[(x,y,z-.1),(x,y,z+h*.7)],.09,10);tube('zg_metal',[(x,y,z+h*.69),(x+c*.5,y+s*.5,z+h*.92),(x+c*2.2,y+s*2.2,z+h)],.05,8);lat('zg_steel',x+c*2.5,y+s*2.5,[(.03,z+h+.16),(.28,z+h+.05),(.24,z+h-.06),(.001,z+h-.08)],14);obs(Point(x,y).buffer(.22,quad_segs=2))
def bike(x,y,ang,m='zkb_blk'):
    z=float(Fz(x,y));d=np.array([cos(ang),sin(ang)]);P=lambda u,h,o=0.:(x+d[0]*u-d[1]*o,y+d[1]*u+d[0]*o,z+h);t=np.linspace(0,2*np.pi,15)
    for u in(-.52,.52):tube('zg_dark',[P(u+.32*cos(a),.33+.32*sin(a)) for a in t],.018,5)
    for q in([P(-.52,.33),P(-.12,.30),P(.38,.72),P(-.22,.70),P(-.52,.33)],[P(-.12,.30),P(-.25,.86)],[P(.52,.33),P(.36,.95)]):tube(m,q,.02,5)
    tube('zg_steel',[P(.28,1.0,.28),P(.38,1.0,.0),P(.28,1.0,-.28)],.014,5);F=Face(P(-.40,0,.07)[:2],P(-.12,0,.07)[:2]);F.box('zg_dark',0,F.L,0,.14,z+.86,z+.92,'flrtbk');G=Face(P(.42,0,.17)[:2],P(.72,0,.17)[:2]);G.box('zg_metal',0,G.L,0,.34,z+.66,z+.90,'flrbk')
def guard(P,h=.8):
    """보도 가장자리의 흰 쇠 난간"""
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),2.):
            f=lambda t,e:(*(p+(q-p)*t),float(Fz(*(p+(q-p)*t)))+e);tube('zkb_truck',[f(.04,-.05),f(.04,h-.06),f(.08,h),f(.92,h),f(.96,h-.06),f(.96,-.05)],.026,6);tube('zkb_truck',[f(.04,h*.5),f(.96,h*.5)],.018,5)
    obs(path(P,.12))
def aboard(x,y,ang,k,w=.6,h=.85):
    """가게 앞 세움 간판"""
    z=float(Fz(x,y));d=np.array([cos(ang),sin(ang)]);t=np.array([-d[1],d[0]]);c=np.array([x,y])
    for s in(1,-1):F=Face(c+d*.10*s-t*s*w/2,c+d*.10*s+t*s*w/2);F.box('zg_dark',0,w,-.04,0,z,z+h+.22,'flrt');F.pan(k,w/2,w-.05,h,z+.18,o=.006,frame=None)
    obs(Point(x,y).buffer(max(w/2,.2)+.03,quad_segs=2))
def blade(F,u,z,k,w=.9,h=1.35,o=.12,lit=True):
    """벽에서 튀어나온 간판 상자. 양쪽에 그림"""
    for s in(1,-1):p,q=F.p(u-.12*s,o,0)[:2],F.p(u-.12*s,o+w,0)[:2];G=Face(p,q) if s>0 else Face(q,p);G.box('zg_steel',0,w,-.12,0,z,z+h,'ftb');G.pan(k,w/2,w-.07,h-.07,z+.035,o=.004,lit=lit,frame=None)
    F.box('zg_steel',u-.12,u+.12,o+w-.02,o+w,z,z+h,'f');F.box('zg_dark',u-.04,u+.04,0,o,z+h*.2,z+h*.3,'flrtb');F.box('zg_dark',u-.04,u+.04,0,o,z+h*.7,z+h*.8,'flrtb')
def lantern(p,z,h=.42):
    lat('zkb_redp',p[0],p[1],[(.05,z+h),(.10,z+h-.02),(.155,z+h*.75),(.17,z+h*.5),(.155,z+h*.25),(.10,z+.02),(.05,z)],12);tube('zg_dark',[(p[0],p[1],z+h),(p[0],p[1],z+h+.14)],.012,4)
def stairbox(c,d,L,W_,roof=None,key='sub'):
    """지하상가 계단 입구: 돌 난간벽, 열 단 아래 셔터(그 아래는 만들지 않음). d는 내려가는 쪽"""
    c,d=np.array(c,float),np.array(d,float);d/=np.hypot(*d);F=Face(c-d*L/2,c+d*L/2);h=W_/2;g=float(Fz(*(c-d*L/2)));wi=h-.24;P=lambda u,o,z:F.p(u,o,z)
    for q in(F.poly(0,L,-h,-wi),F.poly(0,L,wi,h),F.poly(L-.24,L,-wi,wi)):prism('zkb_wb',q,up(-.1),g+1.05,'zg_kerb',.2,1.6)
    n=10
    for i in range(n):z=g+.012-i*.17;P4('zg_step',[P(i*.3,-wi,z),P(i*.3+.3,-wi,z),P(i*.3+.3,wi,z),P(i*.3,wi,z)],.15,(1.2,1.2));P4('zg_step',[P(i*.3+.3,-wi,z-.17),P(i*.3+.3,wi,z-.17),P(i*.3+.3,wi,z),P(i*.3+.3,-wi,z)][::-1],.15,(1.2,1.2))
    zb=g-n*.17;e=n*.3;E=Face(P(e,wi,0)[:2],P(e,-wi,0)[:2]);E=E if E.n@d<0 else Face(E.b,E.a);E.q('zg_shut',0,E.L,zb,g+.9,.0,res=.12,uvm=1.9)
    P4('zg_kerb',[P(e,-wi,g+.9),P(L-.24,-wi,g+.9),P(L-.24,wi,g+.9),P(e,wi,g+.9)],.2)
    for s in(-1,1):Q=[P(0,s*wi,zb),P(e,s*wi,zb),P(e,s*wi,g+1.05),P(0,s*wi,g+1.05)];P4('zg_white',Q if s<0 else [Q[1],Q[0],Q[3],Q[2]],.15,(1.8,1.8))
    if roof:
        for u in(.3,L-.3):
            for s in(-1,1):q=F.p(u,s*(h-.12),0);tube('zg_steel',[(*q[:2],g+.9),(*q[:2],g+2.75)],.05,8)
        prism(roof,F.poly(-.3,L+.2,-h-.2,h+.2),g+2.72,g+3.02,None,.25,1.8,'zkb_paint')
        for G,l in((Face(P(-.3,h+.2,0)[:2],P(-.3,-h-.2,0)[:2]),W_+.4),(Face(P(-.3,-h-.2,0)[:2],P(L+.2,-h-.2,0)[:2]),L+.5),(Face(P(L+.2,h+.2,0)[:2],P(-.3,h+.2,0)[:2]),L+.5)):G=G if 1 else G;G.pan(key,G.L/2,min(1.7,G.L-.2),.27,g+2.735,o=.01,lit=True,frame=None)
    obs(F.poly(-.02,L,-h,h));return F.poly(0,e,-wi,wi)
