# 승강장을 만드는 도우미. 9~16번선 구역(tools/zones/jrp)의 것을 옮겨 왔다
TC={k:CubicSpline(TJ['y'],TJ[k]) for k in TJ if k!='y'}
def off(k,d):
    """선로 k의 중심에서 옆으로 d m(동쪽이 +) 떨어진 선"""
    f=TC[k];g=f.derivative();return lambda y:f(y)+d*np.sqrt(1+g(y)**2)
con=lambda v:(lambda y:np.full(np.shape(y),float(v)) if np.shape(y) else float(v))
W2p=lambda F,x,y:F.p((x,y,0))[:2]
def rib(mat,A,C,y0,y1,za,zc,res=None,step=2.,uvm=1.,uvs=None,n=(0,0,1),collide=False,uv=None,vs=None):
    """두 곡선 A(y,za)와 C(y,zc) 사이를 잇는 띠. n은 앞면이 보는 쪽. uv=(폭 쪽 배수, 길이 쪽 배수)"""
    k=max(2,int(round((y1-y0)/step))+1);Y=np.linspace(y0,y1,k);za=za(Y) if callable(za) else np.full(k,za);zc=zc(Y) if callable(zc) else np.full(k,zc)
    P=np.stack([A(Y),Y,za],1);Q=np.stack([C(Y),Y,zc],1);wd=np.linalg.norm(Q-P,axis=1).mean();T=np.gradient(P,axis=0);N=np.cross(T,Q-P);N/=np.linalg.norm(N,axis=1)[:,None];s=1. if (N@np.array(n,float)).mean()>0 else -1.;N=N*s
    V=np.concatenate([P,Q]);NN=np.concatenate([N,N]);a=Y/uvm;UV=np.concatenate([np.c_[a,np.zeros(k)],np.c_[a,np.full(k,wd/uvm)]])
    if n[2]==0:UV=np.concatenate([np.c_[a,-P[:,2]/uvm],np.c_[a,-Q[:,2]/uvm]])
    if vs:UV=UV[:,::-1]
    F=[];[F.extend([[i,i+1,i+k],[i+1,i+k+1,i+k]]) for i in range(k-1)];LM=None
    if res:
        w=max(2,int(wd/res)+1);h=max(2,int((y1-y0)/res)+1);yy=np.linspace(y0,y1,h).clip(y0+.004,y1-.004);b=np.linspace(0,1,w).clip(.004,.996)[None,:,None]
        G=lambda f,z:np.stack([f(yy),yy,np.interp(yy,Y,z)],1)[:,None];gp=G(A,za)*(1-b)+G(C,zc)*b;gn=np.stack([np.interp(yy,Y,N[:,j]) for j in range(3)],1)[:,None].repeat(w,1);ch=B.chart((gp+gn*.003).transpose(1,0,2),gn.transpose(1,0,2));t=np.linspace(0,1,k);LM=np.concatenate([B.cuv(ch,t,np.zeros(k)),B.cuv(ch,t,np.ones(k))])      # 긴 쪽을 가로로 눕혀 빛 그림의 자리를 아낀다
    B.addfix(mat,V,NN,UV,F,LM,collide)
class RS:
    """두 곡선 사이의 바닥이나 지붕 한 장. 다각형을 잘라 붙인다"""
    def __init__(s,A,C,y0,y1,za,zc,up,res):
        s.A,s.C,s.y0,s.y1,s.za,s.zc,s.up=A,C,y0,y1,za,zc,up;Y=np.linspace(y0,y1,max(2,int((y1-y0)/res)+1)).clip(y0+.004,y1-.004);wd=abs(float(C((y0+y1)/2)-A((y0+y1)/2)));w=max(2,int(np.hypot(wd,zc-za)/res)+1);b=np.linspace(0,1,w).clip(.004,.996)[None,:]
        X=A(Y)[:,None]*(1-b)+C(Y)[:,None]*b;P=np.stack([X,np.broadcast_to(Y[:,None],X.shape),np.broadcast_to(za+(zc-za)*b,X.shape)],-1);n=np.array([-(zc-za)/wd*np.sign(float(C(y0)-A(y0))),0,1.]);s.n=n/np.linalg.norm(n)*(1 if up else -1);s.ch=B.chart((P+s.n*.003).transpose(1,0,2),np.broadcast_to(s.n,P.shape).transpose(1,0,2))
    def put(s,mat,poly,uvm,mode='xy',dz=0.,collide=False,c=4.):
        x0,y0,x1,y1=poly.bounds
        for i in range(int(np.floor(y0/c)),int(np.ceil(y1/c))):
            for p in polys(poly.intersection(box(x0-1,i*c,x1+1,(i+1)*c))):
                v,f=tri(p);a0,a1=s.A(v[:,1]),s.C(v[:,1]);a=(v[:,0]-a0)/(a1-a0);b=(v[:,1]-s.y0)/(s.y1-s.y0);assert a.min()>-.01 and a.max()<1.01 and b.min()>-.001 and b.max()<1.001,(mat,a.min(),a.max(),b.min(),b.max())
                a=a.clip(0,1);z=s.za+(s.zc-s.za)*a+dz;UV=np.c_[v[:,0],-v[:,1]]/uvm if mode=='xy' else np.c_[v[:,1],(v[:,0]-a0) if mode=='A' else (a1-v[:,0])]/uvm
                B.addfix(mat,np.c_[v,z],np.tile(s.n,(len(v),1)),UV,f,B.cuv(s.ch,b.clip(0,1),a),collide)
def strip(A,C,y0,y1,st=2.):
    Y=np.arange(np.ceil(y0/st),np.floor(y1/st)+1)*st;Y=np.unique(np.r_[y0,Y,y1]);return Polygon(np.r_[np.c_[A(Y),Y],np.c_[C(Y),Y][::-1]])
def bar(mat,p,q,w,h,ends=False):
    """두 점을 잇는 각재. w 가로, h 세로"""
    p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.linalg.norm(d);u=d/L;c=.04 if L>.4 else 0.;p=p+u*c;d=d-2*u*c;s=np.cross(u,(0,0,1.));s=np.array([1.,0,0]) if np.linalg.norm(s)<1e-3 else s/np.linalg.norm(s);t=np.cross(s,u);a,b=s*w/2,t*h/2;k=max(5 if L>.4 and max(w,h)>.05 else 1,int(L/1.5))
    for o,v in((a,b),(-a,-b)):
        B.quad(mat,p+o-v,d,2*v,sub=(k,1));B.quad(mat,p+v+o,d,-2*o,sub=(k,1))
def ccl(pts,z0,z1,close=False):
    pts=[np.array(p,float) for p in pts];T=[]
    for a,b in zip(pts,pts[1:]+(pts[:1] if close else [])):
        if np.hypot(*(b-a))<1e-6:continue
        p,q,r,s=(*a,z0),(*b,z0),(*b,z1),(*a,z1);T+=[[p,q,r],[p,r,s]]
    B.col.append(np.array(T,float))
def block(F,x0,x1,y0,y1,h,z=0.):
    """충돌 상자(가운데까지 막음)와 못 들어가는 덩어리 등록"""
    P=[W2p(F,*q) for q in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];zz=F.o[2]+z;ccl(P,zz,zz+h,True);ccl([P[0],P[2]],zz,zz+h);ccl([P[1],P[3]],zz,zz+h);SOLIDZ.append(np.array(P))
def wpoly(F,mat,P,y,uvm,res=.1):
    x0,z0,x1,z1=P.bounds;ch=B.plane_chart(F.p((x0,y,z0)),F.d((x1-x0,0,0)),(0,0,z1-z0),res)
    for q in polys(P):
        v,f=tri(q);V=np.array([F.p((a,y,b)) for a,b in v]);B.addfix(mat,V,np.tile(F.d((0,-1,0)),(len(v),1)),np.c_[V[:,1]/uvm if abs(F.ex[1])>.7 else v[:,0]/uvm,-V[:,2]/uvm],f,B.cuv(ch,(v[:,0]-x0)/(x1-x0),(v[:,1]-z0)/(z1-z0)))
def pic(F,k,x,y,z,w,h,mat='zw_at'):F.quad(mat+'2' if k in AP2 else mat+'3' if k in AP3 else mat,(x-w/2,y,z),(w,0,0),(0,0,h),uv=AP2.get(k) or AP3.get(k) or AP[k],sub=(max(1,int(w/.5)),max(1,int(h/.5))))
def lamp(x,y,z,k=3):LAMPS.append((float(x),float(y),float(z),k))
mid=lambda a,b:(lambda y:(a(y)+b(y))/2)
sh=lambda f,d:(lambda y:f(y)+d)
sq=lambda F,x0,x1,y0,y1:Polygon([W2p(F,*q) for q in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]).buffer(0)
def sbox(E0,E1,T1,T0):Q=np.array([E0,E1,T1,T0]);a=(Q[1]-Q[0])/np.hypot(*(Q[1]-Q[0]))*.15;return Polygon([Q[0]-a,Q[1]+a,Q[2]+a,Q[3]-a])
def bands(FL,WE,EE,y0,y1,holes=None,deck=None,flo='zw_floor',pl='zw_plate',col=False):
    cutp=lambda g:g.difference(holes) if holes is not None else g
    for a,b,k in ((y0,deck[0],0),(deck[0],deck[1],1),(deck[1],y1,0)) if deck else ((y0,y1,0),):
        ln='zw_red' if k else 'zw_mark'
        for m,e,s in(('A',WE,1),('C',EE,-1)):
            S=lambda p,q:strip(sh(e,s*p),sh(e,s*q),a,b) if s>0 else strip(sh(e,s*q),sh(e,s*p),a,b)
            FL.put(ln,cutp(S(0,.07)),1.,m);FL.put(pl if k else 'zw_perf',cutp(S(.07,1.0)),1.1 if k else 1.,m);FL.put('zw_tac',cutp(S(1.0,1.42)),.3,m)
        FL.put(pl if k else flo,cutp(strip(sh(WE,1.42),sh(EE,-1.42),a,b)),1.75 if k else 1.6,'A' if k else 'xy')
def solid_floor(WE,EE,a,b,H):
    _Y=np.arange(a-1,b+1.1,2.)
    for e in(WE,EE):ccl(np.c_[e(_Y),_Y],Z0-.4,Z0+2.6)                    # 선로로 떨어지지 않게 하는 보이지 않는 벽
    G=strip(sh(WE,-.3),sh(EE,.3),a-1.5,b+1).difference(H);x0,y0,x1,y1=G.bounds       # 가늘고 긴 삼각형 사이로 빠지지 않게 6m씩 나누고 1cm 겹친다
    for y in np.arange(y0,y1,6.):
        for p in polys(G.intersection(box(x0-1,y-.01,x1+1,y+6.))):v,f=tri(p);B.col.append(np.c_[v,np.full(len(v),Z0)][f])
def edge(WE,EE,y0,y1,r=.15,near=True):
    for e,s in((WE,-1),(EE,1)):
        rib('zw_conc',e,e,y0,y1,Z0-.28,Z0,r,n=(s,0,0),uvm=1.6)
        i=sh(e,-s*.45);rib('zw_dark',e,i,y0,y1,Z0-.28,Z0-.28,None,n=(0,0,-1));rib('zw_block',i,i,y0,y1,ZB,Z0-.28,.3,n=(s,0,0),uvm=2.4)
        if near:
            for y in np.arange(y0+2,y1,3.55):x=float(e(y));B.box('zw_conc',(x-s*.2,y,ZB),(.12,0),(0,.12),Z0-.28-ZB)
def half(WE,EE,y):return (float(EE(y))-float(WE(y)))/2+.35
def side(a,b):d=(b-a)/np.hypot(*(b-a));return PR.Fr(B,(a+b)/2,(d[1],-d[0]),Z0),float(np.hypot(*(b-a)))
def southbox(SB,wm='zw_wall',south=False):
    c=[np.array(p) for p in SB.exterior.coords[:-1]];E0,E1,T1,T0=c
    for a,b in((E0,T0),(T1,E1)):F,L=side(a,b);wpoly(F,wm,box(-L/2,0,L/2,6.4),0,3.2,.14);F.box('zw_dark',-L/2,L/2,-.02,0,0,.12,'yZ')
    F,L=side(E1,E0);wpoly(F,wm,box(-L/2,3.2,L/2,6.3),0,3.2,.14)       # 계단 입구 위
    if not JOIN:F.box('zw_shut',-L/2,L/2,.0,.03,0,3.2,'y',res=.12);ccl([E0,E1],Z0,Z0+3.3);pic(F,'noti',-.0,-.01,.9,1.4,1.4)
    if south:F,L=side(T0,T1);wpoly(F,wm,box(-L/2,0,L/2,6.2),0,3.2,.14)          # 남쪽 끝 막음(승강장이 더 남쪽까지 이어짐)
    ccl([E1,T1,T0,E0],Z0,Z0+6);SOLIDZ.append(np.array(c) if not JOIN else np.concatenate([[a_+(b_-a_)*i/20 for i in range(20)] for a_,b_ in zip(c,np.roll(np.array(c),-1,0))]))      # 트인 입구가 밀어 보기 검사에 걸리지 않게 잘게 나눔
def fence(P,h=1.15,pic_=None):
    P=[np.array(p,float) for p in P]
    for a,b in zip(P,P[1:]):
        L=np.hypot(*(b-a));n=max(1,int(round(L/1.5)))
        for z in(.12,h):bar('zw_white',(*a,Z0+z),(*b,Z0+z),.04,.04)
        for i in range(n+1):p=a+(b-a)*i/n;B.box('zw_white',(*p,Z0),(.025,0),(0,.025),h)
        for i in range(int(L/.13)):p=a+(b-a)*(i+.5)/int(L/.13);bar('zw_white',(*p,Z0+.12),(*p,Z0+h),.012,.012)
        ccl([a,b],Z0,Z0+2.4)
def furn(name,x,y,nx,ny,bw,bd):
    PP.place(B,name,x,y,PP.facing(nx,ny),Z0,True);a=np.array([nx,ny],float);a/=np.hypot(*a);t=np.array([a[1],-a[0]]);SOLIDZ.append(np.array([np.array([x,y])+t*bw/2*i+a*bd/2*j for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]))
def bench(y,n=4):
    d=DR(y);x=float(M15(y))
    for s in(-1,1):
        F=PR.Fr(B,np.array([x,y])+s*.06*np.array([d[1],-d[0]]),s*np.array([d[1],-d[0]]),Z0);w=n*.55/2
        for i in range(n):
            a=-w+i*.55+.04;F.prism('zw_green',[(-.52,.40),(-.10,.37),(-.02,.80),(.0,.80),(-.06,.33),(-.52,.36)],a,a+.47)
        F.box('zw_steel',-w,w,-.32,-.26,.30,.35,'xXyYzZ');[F.box('zw_steel',q-.03,q+.03,-.32,-.26,0,.30,'xXyY') for q in(-w+.3,w-.3)]
    F=PR.Fr(B,(x,y),(d[1],-d[0]),Z0);block(F,-n*.55/2,n*.55/2,-.62,.62,.85)
def ttable(y):
    d=DR(y);F=PR.Fr(B,(float(M15(y)),y),-d,Z0);F.box('zw_dark',-1.12,1.12,-.05,.05,.65,2.0,'xXyYzZ');[F.box('zw_dark',a-.03,a+.03,-.03,.03,0,.65,'xXyY') for a in(-1.,1.)];block(F,-1.12,1.12,-.05,.05,2.0)
    for G in(F,PR.Fr(B,(float(M15(y)),y),d,Z0)):pic(G,'tm',-.5,-.056,.75,1.1,1.1,'zw_lit');pic(G,'timet',.57,-.056,.95,.95,.63,'zw_lit')
def faces(F,w,D_):
    """네 옆면의 좌표틀: 남, 북, 서, 동"""
    e,n=F.ex[:2],F.ey[:2];return [(PR.Fr(B,F.p((0,0,0))[:2],-n,Z0),w),(PR.Fr(B,F.p((0,D_,0))[:2],n,Z0),w),(PR.Fr(B,F.p((-w,D_/2,0))[:2],-e,Z0),D_/2),(PR.Fr(B,F.p((w,D_/2,0))[:2],e,Z0),D_/2)]
def glassroom(F,w,D_,zl,zt,zf,name,n,m):
    S_=faces(F,w,D_);F.quad('zw_floorb',(-w,0,.012),(2*w,0,0),(0,D_,0),res=.12,uvm=1.6);F.quad('zw_white',(-w,D_,zt),(2*w,0,0),(0,-D_,0),res=.14)
    for i,(G,h) in enumerate(S_):
        G.box('zw_white',-h,h,-.0,.08,0,zl,'yYZ',res=.12);G.box('zw_white',-h,h,0,.08,zt,zf,'yYz',res=.12);k=n if i<2 else m
        for j in range(k+1):x=-h+2*h*j/k;G.box('zw_steel',x-.035,x+.035,-.01,.09,zl,zt,'xXyY')
        G.box('zw_steel',-h,h,-.015,.095,zl,zl+.05,'yYZz');G.box('zw_steel',-h,h,-.015,.095,zt-.06,zt,'yYz')
        G.quad('kglasst',(-h,.03,zl),(2*h,0,0),(0,0,zt-zl));G.quad('kglasst',(h,.04,zl),(-2*h,0,0),(0,0,zt-zl))
    F.quad('zw_dark',(-w,0,zf),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,zf)
    for x in(-w*.45,w*.45):
        for y in np.arange(1.,D_-.6,2.):F.quad('zw_glow',(x-.3,y+.6,zt-.004),(.6,0,0),(0,-.6,0));p=F.p((x,y+.3,zt-.05));lamp(*p,8)
    return S_
def seams5(G,h,z,st=1.2):[G.quad('zw_steel',(x,-.003,0),(.012,0,0),(0,0,z)) for x in np.arange(-h+st,h-.2,st)]
