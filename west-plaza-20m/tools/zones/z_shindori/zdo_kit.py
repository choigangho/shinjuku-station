# 신주쿠도리 구역의 만들기 도구(동쪽 출구 지상 구역의 것을 고침). 좌표는 길에 맞춘 (u,v), 끝에서 세계 좌표로 돌림. zone.py에서 exec로 읽는다(B, polys, tri, orient 등은 build.py의 것)
from zdo_atlas import AO
Fz=Ground(ZDIR+'/ground.npz');zf=lambda z,x,y:z(x,y) if callable(z) else np.full(np.shape(x),float(z))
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
GB=(-158.,-46.,206.,46.);GR=.2
def ground_chart():
    x0,y0,x1,y1=GB;w,h=int((x1-x0)/GR)+1,int((y1-y0)/GR)+1;X,Y=np.meshgrid(np.linspace(x0,x1,w),np.linspace(y0,y1,h));Z=Fz(X,Y);gy,gx=np.gradient(Z,GR);n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return B.chart(np.stack([X,Y,Z+.02],-1),n)
GCH=ground_chart()
def ground(mat,poly,uvm,dz=0.,col=True,rot=0.):
    """땅 높이를 따라가는 바닥. 4m 칸으로 나눠 같은 높이 격자를 씀"""
    c,s=np.cos(rot),np.sin(rot);x0,y0,x1,y1=GB
    for p in polys(poly.intersection(box(*GB))):
        a,b,e,d=p.bounds
        for i in range(int(np.floor((a+.17)/CU)),int(np.ceil((e+.17)/CU))):
            for j in range(int(np.floor((b+.17)/CV)),int(np.ceil((d+.17)/CV))):
                for q in polys(p.intersection(box(i*CU-.17,j*CV-.17,i*CU+CU-.17,j*CV+CV-.17))):
                    v,f=tri(orient(q));V=np.c_[v,Fz(v[:,0],v[:,1])+dz];B.addfix(mat,V,np.tile([0,0,1.],(len(V),1)),np.c_[(v[:,0]*c+v[:,1]*s)/uvm,-(v[:,1]*c-v[:,0]*s)/uvm],f,B.cuv(GCH,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0)),col)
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
        s.q('zdo_lit' if lit else 'zdo_at',u-w/2,u+w/2,z,z+h,o+.006,uv=AO[k],sub=(max(1,int(w)),max(1,int(h))))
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
def bus(cx,cy,ang,mat,L=10.4,W=2.45):
    d=np.array([np.cos(ang),np.sin(ang)]);n=np.array([-d[1],d[0]]);c=np.array([cx,cy]);K=[c-d*L/2-n*W/2,c+d*L/2-n*W/2,c+d*L/2+n*W/2,c-d*L/2+n*W/2];P=Polygon(K);z=float(Fz(cx,cy));obs(P.buffer(.1,join_style=2))
    for i in range(4):
        F=Face(K[i],K[(i+1)%4]);l=F.L;lo=(.35,1.25,2.45,3.02);F.q('zg_dark',0,l,z+.12,z+lo[0],-.05);F.q(mat,0,l,z+lo[0],z+1.02);F.q('zg_cream',0,l,z+1.02,z+lo[1]);F.q('zg_glass',.1,l-.1,z+lo[1],z+lo[2],-.02);F.q('zg_cream',0,l,z+lo[2],z+lo[3],0,-.10)
        for u in(np.arange(0,l+.1,1.55) if l>5 else (0,l-.12)):F.box('zg_cream',min(u,l-.12),min(u,l-.12)+.12,-.03,.004,z+lo[1],z+lo[2],'f')
        if i in(0,2):
            for u in((2.4,L-2.7) if i==0 else (2.7,L-2.4)):
                q=F.p(u,-.12,z+.48);a=np.linspace(0,2*np.pi,19);tw=[(.48,.13,'zg_dark'),(.27,.135,'zg_metal')]
                for r,o,m in tw:V=np.array([q+np.r_[F.d*np.cos(t)*r,0]+np.array([0,0,1.])*np.sin(t)*r+np.r_[F.n*o,0] for t in a]);B.addfix(m,np.r_[V,[q+np.r_[F.n*o,0]]],np.tile(np.r_[F.n,0],(len(V)+1,1)),np.zeros((len(V)+1,2)),[[k,k+1,len(V)] for k in range(len(V)-1)])
        else:
            for u in(.25,l-.55):F.box('zg_cream',u,u+.3,0,.02,z+.65,z+.85,'f')
            F.q('zg_dark',.5,l-.5,z+2.55,z+2.92,.004,-.07)
    sheet('zg_cream',P.buffer(-.1,join_style=2),z+3.02);sheet('zg_dark',P,z+.12,down=True);F=Face(K[0],K[1]);F.box('zg_metal',L*.45,L*.75,-W+.4,-.4,z+3.02,z+3.24)
