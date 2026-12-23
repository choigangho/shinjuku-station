# 지하상가 구역의 도구: 방향을 맞춘 바닥, 임의 사각면, 계단, 매단 안내
import importlib.util as _iz
def _tx(n,p):
    q=_iz.spec_from_file_location(n,p);t=_iz.module_from_spec(q);q.loader.exec_module(t);return t
ZT=_tx('zsn_tex',os.path.join(ZDIR,'tex.py')).ZT
def q4(mat,P,res=None,uvm=1.,uv=None,sub=(1,1),collide=False,UV=None):
    """네 점(반시계, 앞에서 보아)의 면"""
    P=np.asarray(P,float);nu,nv=sub;a,b=[k.ravel() for k in np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1))]
    f=lambda a,b:P[0]*((1-a)*(1-b))[...,None]+P[1]*(a*(1-b))[...,None]+P[2]*(a*b)[...,None]+P[3]*((1-a)*b)[...,None]
    n=np.cross(P[2]-P[0],P[3]-P[1]);n/=np.linalg.norm(n);V=f(a,b);lu,lv=np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[3]-P[0])
    if UV is not None:U=np.asarray(UV,float);t=U[0]*((1-a)*(1-b))[:,None]+U[1]*(a*(1-b))[:,None]+U[2]*(a*b)[:,None]+U[3]*((1-a)*b)[:,None]
    elif uv is not None:t=np.c_[uv[0]+a*(uv[2]-uv[0]),uv[3]+b*(uv[1]-uv[3])]
    else:t=np.c_[a*lu/uvm,-b*lv/uvm]
    L=None
    if res:
        w,h=max(2,int(round(lu/res))+1),max(2,int(round(lv/res))+1);g,k=np.meshgrid(np.linspace(.004,.996,w),np.linspace(.004,.996,h));Q=f(g,k)+n*.003;L=B.cuv(B.chart(Q,np.broadcast_to(n,Q.shape)),a,b)
    F=[t_ for j in range(nv) for i in range(nu) for k in[j*(nu+1)+i] for t_ in([k,k+1,k+nu+2],[k,k+nu+2,k+nu+1])];B.addfix(mat,V,np.tile(n,(len(V),1)),t,F,L,collide)
def rflat(mat,poly,z,up,o,e,res,uvm,collide=False,cu=16.,cv=9.):
    """방향 e에 맞춘 넓은 면. 빛 그림을 아끼려고 칸으로 나눈다"""
    o,e=np.array(o,float),np.array(e,float);n=np.array([-e[1],e[0]]);R_=np.array([e,n]);q=[Polygon((np.array(p.exterior.coords)-o)@R_.T,[(np.array(r.coords)-o)@R_.T for r in p.interiors]) for p in polys(poly)]
    for p in q:
        x0,y0,x1,y1=p.bounds
        for i in range(int(np.floor(x0/cu)),int(np.floor(x1/cu))+1):
            for j in range(int(np.floor(y0/cv)),int(np.floor(y1/cv))+1):
                for c in polys(p.intersection(box(i*cu,j*cv,(i+1)*cu,(j+1)*cv))):
                    if c.area<.002:continue
                    c=c.buffer(.006,join_style=2)                                     # 칸 사이의 머리카락 틈을 막으려고 6mm 겹침
                    a0,b0,a1,b1=c.buffer(.05).bounds;w,h=max(2,int((a1-a0)/res)+1),max(2,int((b1-b0)/res)+1);g,k=np.meshgrid(np.linspace(a0,a1,w),np.linspace(b0,b1,h));N=np.array([0,0,1. if up else -1.]);W_=o+g[...,None]*e+k[...,None]*n
                    ch=B.chart(np.dstack([W_,np.full(g.shape,z)])+N*.003,np.broadcast_to(N,g.shape+(3,)));v,f=tri(c);V=np.c_[o+v[:,:1]*e+v[:,1:]*n,np.full(len(v),z)]
                    B.addfix(mat,V,np.broadcast_to(N,V.shape),v/uvm if up else v*[1,-1]/uvm,f,B.cuv(ch,(v[:,0]-a0)/(a1-a0),(v[:,1]-b0)/(b1-b0)),collide)
def wcl(p,q,z0,z1):B.col.append(np.array([[[*p,z0],[*q,z0],[*q,z1]],[[*p,z0],[*q,z1],[*p,z1]]]))
def zsign(F,x,z,w,h,k,lit=True,fr='msteel',th=.04,y=0.):
    if fr:F.box(fr,x-w/2-.03,x+w/2+.03,y-th,y,z-.03,z+h+.03,'xXyzZ')
    F.quad('zsn_atlit' if lit else 'zsn_at',(x-w/2,y-(th if fr else 0)-.004,z),(w,0,0),(0,0,h),uv=ZT[k],sub=(max(1,int(w/.6)),max(1,int(h/.6))))
def zhang(F,w,h,z,k1,k2,top):
    F.box('msteel',-w/2-.02,w/2+.02,-.06,.06,z-.02,z+h+.02,'xXyYzZ');F.quad('zsn_atlit',(-w/2,-.064,z),(w,0,0),(0,0,h),uv=ZT[k1],sub=(4,1));F.quad('zsn_atlit',(w/2,.064,z),(-w,0,0),(0,0,h),uv=ZT[k2],sub=(4,1))
    for x in(-w*.36,w*.36):F.box('blackm',x-.015,x+.015,-.015,.015,z+h+.02,top,'xXyY')
def disc(mat,x,y,z,r,ry=None,e=(1,0),n=20,up=False,uv=None):
    """수평 타원판"""
    ry=ry or r;t=np.linspace(0,2*np.pi,n+1)[:-1];e=np.array(e,float);m=np.array([-e[1],e[0]]);V=np.vstack([[x,y,z],np.c_[np.array([x,y])+np.outer(np.cos(t)*r,e)+np.outer(np.sin(t)*ry,m),np.full(n,z)]]);B.addfix(mat,V,np.tile([0,0,1. if up else -1.],(n+1,1)),V[:,:2],[[0,i+1,(i+1)%n+1] for i in range(n)])
def band(mat,x,y,z0,z1,r,ry=None,e=(1,0),n=24,inward=False,uv=None,r2=None):
    """타원 띠"""
    ry=ry or r;t=np.linspace(0,2*np.pi,n+1);e=np.array(e,float);m=np.array([-e[1],e[0]]);k=(r2 or r)/r;c=np.array([x,y]);C=np.outer(np.cos(t)*r,e)+np.outer(np.sin(t)*ry,m);N=np.outer(np.cos(t)*ry,e)+np.outer(np.sin(t)*r,m);N/=np.linalg.norm(N,axis=1)[:,None];N=-N if inward else N
    V=np.r_[np.c_[c+C,np.full(n+1,z0)],np.c_[c+C*k,np.full(n+1,z1)]];u=np.linspace(0,1,n+1);U=np.r_[np.c_[u,0*u+1],np.c_[u,0*u]]
    if uv:U=U*[uv[2]-uv[0],uv[3]-uv[1]]+[uv[0],uv[1]]
    B.addfix(mat,V,np.r_[np.c_[N,0*t],np.c_[N,0*t]],U,[f for i in range(n) for f in([i,i+1,i+n+2],[i,i+n+2,i+n+1])])
# ---------- 상가 바닥의 깊이(계산: PLATEAU 신주쿠구 2025 지하 모형의 바닥 면). ZS(-6.42)에서 얼마나 더 내려가는지
SK=([34.,49.,87.],[0.,-.70,-.92]);AK=([-105.,-85.],[-1.91,-.92])      # 남북 통로를 따라 s, 상가를 따라 a. -6.42 -> -7.12 -> -7.34, 서쪽은 -8.33
Sof=lambda p:(p[...,0]-140.)*.4310+(p[...,1]-302.)*.9023
Aof=lambda p:p[...,0]*.9622-p[...,1]*.2723
def DEEP(p):
    """점 (n,2+) -> 내려갈 깊이. 계단 광장과 통로(x<130, y<345)는 0"""
    p=np.asarray(p,float);d=np.where(p[...,0]<130,np.interp(Aof(p),*AK),np.interp(Sof(p),*SK));return np.where((p[...,0]<130)&(p[...,1]<345)|(Sof(p)<SK[0][0])&(p[...,0]>=130),0.,d)
def LEVELS(st=.12):
    """걷기 검사에 줄 [높이, 범위]. 비탈은 st마다 잘라 평평한 조각으로"""
    from shapely.geometry import box as _b
    from shapely import affinity
    def strip(o,e,a,b):n=np.array([-e[1],e[0]]);return Polygon([o+e*a+n*500,o+e*a-n*500,o+e*b-n*500,o+e*b+n*500])
    oS,eS=np.array([140.,302.]),np.array([.4310,.9023]);oA,eA=np.array([0.,0.]),np.array([.9622,-.2723]);E_=_b(130,200,400,600);W_=_b(-100,345,130.02,600);r=[]
    for K,V,o,e,G in((*SK,oS,eS,E_),(*AK,oA,eA,W_)):
        r+=[(ZS+V[0],strip(o,e,-600,K[0]).intersection(G)),(ZS+V[-1],strip(o,e,K[-1],600).intersection(G))]
        for a,b,u,v in zip(K,K[1:],V,V[1:]):
            n=int(np.ceil(abs(v-u)/st));r+=[(ZS+u+(v-u)*(i+.5)/n,strip(o,e,a+(b-a)*i/n-.01,a+(b-a)*(i+1)/n+.01).intersection(G)) for i in range(n)]
    return r
