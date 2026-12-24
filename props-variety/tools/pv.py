"""종류를 늘린 소품의 공용 도구. 좌표와 원점은 props와 같다: x 오른쪽, 정면 -y, z 위, m.
재질 이름 자리에 그림판의 조각 이름(p_blu, b_gry, rust, w_raw …)을 적으면 그 조각에서 아무 데나 골라 붙인다. 바닥에 닿는 면은 조각의 아래쪽(때가 쌓인 곳)에 맞춘다.
쓰이는 재질은 셋뿐: prop_pv(보통), prop_pvg(윤기 나는 것), prop_pve(켜진 것). 서쪽 광장의 글씨와 광고는 둘째 그림판 prop_pw, prop_pwe(켜진 것).
이름 뒤에 :v :g :e를 붙이면 강제로 바꾼다."""
import numpy as np,json,os
from pm import P
H=os.path.dirname(os.path.abspath(__file__))+'/../';_a=json.load(open(H+'tex/atlas4.json'));SW,PIC=_a['sw'],{**_a['pic'],**_a['pic2']};P2=_a['pic2'];TX=4096.;PX=480.;SW.update({k:v for k,v in P2.items() if k[:2]=='q_'})
TAU=2*np.pi;PROPS={};V3=lambda *a:np.array(a,float)
GLOSS=('b_','g_','v_','k_','x_');GL1={'chrome','sus','sus_g','alu','brass','bag_k','bag_w','bag_y','f_bro','tarp','x_duct'}
def cls(k):return 'e' if k[:2]=='l_' else 'g' if k[:2] in GLOSS or k in GL1 else 'v'
MN={'v':'prop_pv','g':'prop_pvg','e':'prop_pve'}
def mn(k,c):return{'v':'prop_pw','g':'prop_pw','e':'prop_pwe'}[c] if k in P2 else MN[c]
def prop(kin,kind,note,basis='추정',swap=''):
    def f(fn):
        assert fn.__name__ not in PROPS,fn.__name__;PROPS[fn.__name__]=dict(fn=fn,kin=kin,kind=kind,note=note,basis=basis,swap=swap);return fn
    return f
def bend(pts,r=.05,n=5):
    """꺾인 선의 모서리를 둥글린다"""
    q=[V3(*a) for a in pts];o=[q[0]]
    for a,b,c in zip(q,q[1:],q[2:]):
        k=min(r,np.linalg.norm(a-b)*.49,np.linalg.norm(c-b)*.49);u=b+(a-b)/np.linalg.norm(a-b)*k;w=b+(c-b)/np.linalg.norm(c-b)*k
        o+=[(1-t)**2*u+2*t*(1-t)*b+t*t*w for t in np.linspace(0,1,n+1)]
    return np.array(o+[q[-1]])
def sag(a,b,d,n=10):a,b=V3(*a),V3(*b);return np.array([a+(b-a)*t-V3(0,0,4*d*t*(1-t)) for t in np.linspace(0,1,n+1)])
def seg(r):return int(np.clip(np.ceil(np.pi/np.arccos(1-min(.0007/max(r,1e-4),.9))),8,40))
def rr(w,d,r,n=4):
    """모서리가 둥근 네모(반시계)"""
    o=[]
    for (sx,sy),a in zip(((1,1),(-1,1),(-1,-1),(1,-1)),(0,90,180,270)):o+=[(sx*(w/2-r)+r*np.cos(t),sy*(d/2-r)+r*np.sin(t)) for t in np.radians(np.linspace(a,a+90,n+1))]
    return np.array(o)
class Q(P):
    def __init__(s,seed=0):super().__init__();s.r=np.random.default_rng(seed)
    def tri(s,mat,V,N,UV,F):
        k,_,c=mat.partition(':')
        if k in SW:
            x,y,w,h=SW[k];V=np.asarray(V,float);UV=np.array(UV,float);N=np.broadcast_to(np.asarray(N,float),V.shape);m=s.M[-1];z=V@m[2,:3]+m[2,3];nz=N@m[2,:3]
            up=np.abs(nz).mean()<.6 and np.ptp(z)>.004
            if up and np.ptp(UV[:,1])>1e-6 and ((z-z.mean())*(UV[:,1]-UV[:,1].mean())).sum()>0:UV[:,1]*=-1
            UV-=UV.min(0);e=np.maximum(UV.max(0),1e-6);sc=np.minimum(240. if k in P2 else PX,np.array([w-2,h-2])/e);UV*=sc;sl=np.array([w-2,h-2])-e*sc;o=s.r.random(2)*sl
            if up:o[1]=max(0,sl[1]-max(0,z.min())*(240. if k in P2 else PX))
            UV=(UV+o+(x+1,y+1))/(TX,3072. if k in P2 else TX);mat=mn(k,c or cls(k))
        super().tri(mat,V,N,UV,F)
    def uv(s,k,a=0,b=0,c=1,d=1):
        x,y,w,h=PIC[k] if k in PIC else SW[k];t=3072. if k in P2 else TX;return((x+1+(w-2)*a)/TX,(y+1+(h-2)*b)/t,(x+1+(w-2)*c)/TX,(y+1+(h-2)*d)/t)
    def pic(s,k,x,y,z,w,h=None,c='v',sub=(0,0,1,1),rz=0,div=None):
        """정면(-y)을 보는 그림. (x,z)는 가운데, y는 앞면"""
        h=h or w*PIC[k][3]/PIC[k][2]
        with s.push((x,y,z),rz=rz):s.quad(mn(k,c),(-w/2,0,-h/2),(w,0,0),(0,0,h),s.uv(k,*sub),div=div)
    def lab(s,k,r,z0,z1,a0=-150,a1=-30,c='v',n=None,r1=None,sub=(0,0,1,1)):
        """둥근 몸통에 감은 그림"""
        s.lathe(mn(k,c),[(r,z0),(r1 or r,z1)],n or max(4,int(seg(r)*(a1-a0)/360)),s.uv(k,*sub),arc=(a0,a1))
    def loft(s,mat,R,hard=35,cap='bt',wrap=True):
        """닫힌 고리들을 이은 겉면. R[i][j]=(x,y,z), 위로 갈수록 뒤 차례, 고리는 반시계"""
        R=np.asarray(R,float);R=np.concatenate([R,R[:,:1]],1) if wrap else R;h,n=R.shape[:2]
        du=np.gradient(R,axis=1)
        if wrap:du[:,0]=du[:,-1]=(R[:,1]-R[:,-2])/2
        dv=np.diff(R,axis=0);ns=np.stack([np.cross((du[i]+du[i+1])/2,dv[i]) for i in range(h-1)]);ns/=np.maximum(np.linalg.norm(ns,axis=-1,keepdims=True),1e-9)
        U=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R[np.argmax([np.ptp(q,axis=0).sum() for q in R])],axis=0),axis=1))];L=np.r_[0,np.cumsum(np.linalg.norm(dv,axis=-1).mean(1))];ch=np.cos(np.radians(hard));i=0
        def mixn(a,b):o=(a*b).sum(-1,keepdims=True)>ch;return np.where(o,a+b,a)
        for i in range(h-1):
            a=mixn(ns[i],ns[i-1]) if i else ns[i];b=mixn(ns[i],ns[i+1]) if i<h-2 else ns[i]
            s.grid(mat,R[i:i+2],np.stack([a,b]),np.stack([np.stack([U,np.full(n,-L[i])],-1),np.stack([U,np.full(n,-L[i+1])],-1)]))
        for q,sg,f in((0,-1,'b'),(-1,1,'t')):
            if f in cap:c=R[q][:-1] if wrap else R[q];m=len(c);X=np.r_[c,[c.mean(0)]];s.tri(mat,X,(0,0,sg),np.c_[X[:,0],-X[:,1]],[[j,(j+1)%m,m] for j in range(m)])
    def rbox(s,mat,w,d,z0,z1,r=.03,w1=None,d1=None,e=.006,cap='bt',lip=0,n=4):
        """모서리가 둥근 통. 위로 갈수록 (w1,d1)"""
        w1=w1 or w;d1=d1 or d;f=lambda a,z,o=0:np.c_[rr(w+(w1-w)*a-2*o,d+(d1-d)*a-2*o,max(r-o,.002),n),np.full(4*(n+1),z)]
        s.loft(mat,[f(0,z0,e),f(0,z0+e),f(1,z1-e),f(1,z1,e)] if e else[f(0,z0),f(1,z1)],cap=cap)
    def torus(s,mat,c,R,r,ax='y',n=None,m=8,arc=(0,360)):
        n=n or seg(R);a=np.radians(np.linspace(*arc,int(n*abs(arc[1]-arc[0])/360)+1))[:,None];b=np.linspace(0,TAU,m+1)[None];X=np.stack([(R+r*np.cos(b))*np.cos(a),(R+r*np.cos(b))*np.sin(a),np.broadcast_to(r*np.sin(b),(len(a),m+1))],-1);N=np.stack([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.broadcast_to(np.sin(b),(len(a),m+1))],-1)
        o={'z':(0,1,2),'y':(0,2,1),'x':(2,0,1)}[ax];s.grid(mat,X[...,o]+np.array(c,float),N[...,o],np.stack(np.broadcast_arrays(b*r,a*R),-1))
    sub=False
    def rod(s,mat,a,b,r=.006,n=6,cap=True):
        # sub: 끝이 다른 물건에 묻혀도 그늘이 가운데로 번지지 않게 끝 가까이를 나눈다
        a,b=V3(*a),V3(*b);L=np.linalg.norm(b-a);e=min(.03+r,L*.25);s.tube(mat,[a+(b-a)*t for t in np.r_[0,np.linspace(e/L,1-e/L,max(2,int(L/.5)+1)),1]] if s.sub and L>.18 else [a,b],r,n,cap)
    def pipe(s,mat,pts,r=.012,br=.05,n=None,cap=True):s.tube(mat,bend(pts,br) if len(pts)>2 else pts,r,n or min(seg(r),14),cap)
    def wire(s,mat,a,b,d=.05,r=.004,n=5,m=10):s.tube(mat,sag(a,b,d,m),r,n,False)
    def disc(s,mat,c,r,d=.004,ax='y',n=None,b=.001):
        """납작한 원판. c는 붙는 면의 가운데, 앞(-y)이나 위(z)로 d만큼"""
        with s.push(c,rx=90 if ax=='y' else 0,ry=90 if ax=='x' else 0):s.lathe(mat,[(r,0),(r,d-b),(r-b,d),(0,d)],n or seg(r))
    def panel(s,mat,x0,x1,z0,z1,y,c=.07):s.quad(mat,(x0,y,z0),(x1-x0,0,0),(0,0,z1-z0),div=(max(2,int((x1-x0)/c)),max(2,int((z1-z0)/c))))  # 테 안쪽의 판. 촘촘히 나눠 가장자리 그늘이 번지지 않게
    def warp(s,fn):return _W(s,fn)
    def tilt(s,x,y,z,rz=0,rx=0,ry=0):return s.push((x,y,z),rz,rx,ry)
class _W:
    """with p.warp(f): 안에서 더한 것을 f로 휜다. 법선도 함께 고친다. 좌표는 with를 연 자리 기준"""
    def __init__(s,p,f):s.p,s.f=p,f
    def __enter__(s):s.old,s.p.g=s.p.g,type(s.p.g)(s.p.g.default_factory);s.m=s.p.M[-1];s.p.M.append(np.eye(4));return s.p
    def __exit__(s,*a):
        p,new,m=s.p,s.p.g,s.m;p.M.pop();p.g=s.old
        for k,g in new.items():
            if not g[4]:continue
            V,N=np.concatenate(g[0]),np.concatenate(g[1]);e=1e-4;X=s.f(V.copy());J=np.stack([(s.f(V+np.eye(3)[i]*e)-X)/e for i in range(3)],-1);N=np.einsum('nji,nj->ni',np.linalg.inv(J+np.eye(3)*1e-9),N);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
            P.tri(p,k,X,N,np.concatenate(g[2]),np.concatenate(g[3]))
def bump(seed,amp=.01,f=9.):
    """매끈한 잡음으로 찌그러뜨리기"""
    r=np.random.default_rng(seed);K=r.normal(0,f,(7,3));A=r.normal(0,1,(7,3))*amp/2.2;h=r.uniform(0,TAU,7);return lambda V:V+np.sin(V@K.T+h)@A
def dent(c,R,d):
    """점 c 둘레 R 안을 방향 d로 민다"""
    c,d=V3(*c),V3(*d);return lambda V:V+np.exp(-((V-c)**2).sum(1)/R**2*2)[:,None]*d
def chain(*fs):
    def f(V):
        for q in fs:V=q(V)
        return V
    return f
# ================= 여러 소품이 함께 쓰는 부품
def bolt(p,x,y,z,r=.006,m='rust'):p.disc(m,(x,y,z),r,.005,n=6)
def bagk(p,m,x,y,z,w,h,seed,tie=True):
    """묶은 비닐 봉지"""
    r=np.random.default_rng(seed);n,k=26,14;a=np.linspace(0,TAU,n+1)[:-1];T=np.linspace(0,1,k);K=r.normal(0,1,(9,2))*[4,5];K[:,0]=np.round(K[:,0]);ph=r.uniform(0,TAU,9);R=[]
    for t in T:
        b=np.sin(np.pi*np.clip(t*.94+.06,0,1)**.62)**.55*(1 if t<.8 else 1-(t-.8)*3.2);b=max(b,.1);z_=h*t;nz=sum(np.sin(K[i,0]*a+K[i,1]*t*3+ph[i]) for i in range(9))*.022*(1+t);R.append(np.c_[(w/2*b*(1+nz))*np.cos(a),(w/2*b*(1+nz))*.88*np.sin(a),np.full(n,z_)+nz*.1*h*(t>.05)])
    with p.push((x,y,z),rz=r.uniform(0,360)):
        p.loft(m,R,hard=70)
        if tie:
            for q in(-1,1):p.loft(m,[np.c_[rr(.03+t*.05,.012+.02*t,.005,2)+[q*t*.05,r.normal(0,.01)*t],np.full(12,h+t*.07)] for t in(0,.5,1)],hard=60)
def umb(p,x,y,z,ax,ay,k,L=.86,hook=1):
    """접은 우산. 아래 끝이 (x,y,z)"""
    with p.push((x,y,z),rx=ax,ry=ay):
        a=np.linspace(0,TAU,17)[:-1];p.loft(k,[np.c_[(q*(1+.28*np.cos(a*8/2)))*np.cos(a),(q*(1+.28*np.cos(a*8/2)))*np.sin(a),np.full(16,zz)] for q,zz in((.008,.06),(.020,.2),(.028,.42),(.024,.54),(.012,.6))],hard=60)
        p.rod('chrome',(0,0,0),(0,0,L-.1),.005);p.pipe('w_dk' if hook else 'g_blk',[(0,0,L-.14),(0,0,L),(.05,0,L+.03),(.075,0,L-.04)] if hook else [(0,0,L-.14),(0,0,L-.02)],.009,.05,8)
def plantb(p,x,y,z,R,h,n,m=('leaf1','leaf2'),L=.12,seed=1,droop=.4):
    """잎 다발"""
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(0,TAU);q=r.uniform(.1,1);c=V3(x+R*q*np.cos(a),y+R*q*np.sin(a),z+h*r.uniform(.15,1)*(1.15-q*.5));d=V3(np.cos(a+r.normal(0,.6)),np.sin(a+r.normal(0,.6)),r.uniform(-droop,.8));d/=np.linalg.norm(d);u=np.cross(d,r.normal(size=3));u/=np.linalg.norm(u);l=L*r.uniform(.6,1.2);w=l*.23;nn=np.cross(u,d);X=np.array([c,c+d*l*.4+u*w,c+d*l*.4-u*w,c+d*l-V3(0,0,l*.25),c+d*l*.4+nn*w*.4])
        for sg in(1,-1):p.tri(m[i%len(m)],X,np.tile(nn*sg+[0,0,.4],(5,1)),np.c_[[0,w,-w,0,0],[0,.4*l,.4*l,l,.4*l]],[[0,1,4],[0,4,2],[1,3,4],[4,3,2]])
        if i%3==0:p.rod('leaf1',(x+(c[0]-x)*.2,y+(c[1]-y)*.2,z),c,.0025,3,False)
