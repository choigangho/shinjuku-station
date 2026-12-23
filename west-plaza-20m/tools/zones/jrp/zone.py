# JR 9~16번선 지상 승강장. 선로 중심선은 OSM(확인), 폭·기둥·계단 자리는 사진 각도로 계산, 지붕 높이와 안쪽은 추정. 근거는 NOTES.md
from zp_atlas import A as AP,A2 as AP2
JOIN=os.environ.get('JOIN','')                                          # 1이면 옆 구역과 만나는 곳의 임시 벽을 뺀다
Z0=5.10;ZR=Z0-1.10;ZB=Z0-1.27;TJ=json.load(open(ZDIR+'/tracks.json'));rgp=np.random.default_rng(16)
from scipy.interpolate import CubicSpline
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
def pic(F,k,x,y,z,w,h,mat='zp_at'):F.quad(mat+'2' if k in AP2 else mat,(x-w/2,y,z),(w,0,0),(0,0,h),uv=AP2.get(k) or AP[k],sub=(max(1,int(w/.5)),max(1,int(h/.5))))
def lamp(x,y,z,k=3):LAMPS.append((float(x),float(y),float(z),k))
for f in('body','stairs','dress'):exec(compile(open(f'{ZDIR}/{f}.py').read(),f'{ZDIR}/{f}.py','exec'))
