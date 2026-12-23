"""고슈카이도와 신남쪽 개찰구가 함께 쓰는 도구. 높이 0은 콩코스 바닥(해발 44.55, 모형 +12.15)"""
SOL=[];CYL=[];RSD=[];OUT=[];LANES=[];LG=[];TMPC=[]
Z=lambda h:h-.55                                                                          # JR 남쪽 출구 바닥(해발 44.0)에서 잰 높이 -> 이 구역의 높이
PG=Polygon
W2=lambda g:[orient(p) for p in polys(swz(g))]
def sol(g):SOL.extend(W2(g))
def solline(s0,s1,n0,n1):
    """경사 위의 난간·옆판 자리. 검사 프로그램의 벽 밀기는 경사 바닥 높이를 모르므로 둘레를 0.45m로 잘게 나눠 그 검사에서 빠지게 한다"""
    k=int((s1-s0)/.45)+1;t=np.linspace(s0,s1,k+1);sol(Polygon([(a,n0) for a in t]+[(a,n1) for a in t[::-1]]))
def out(g):OUT.extend(W2(g.buffer(.002,join_style=2)))
def rsd(z,sl,g):RSD.extend((z,sl,np.array(p.exterior.coords)) for p in W2(g))
MERGE=os.environ.get('MERGE','')=='1'                                                      # 1이면 JR 남쪽 출구 새 판과 이을 때 쓰는 모형(임시 벽과 하늘을 빼고 저장)
TERR=os.environ.get('TERR','')=='1'                                                        # 1이면 서던테라스 구역(z_terrace)과 이어지게 남쪽 세 곳을 튼다
OPEN=os.environ.get('OPEN','').split(',')
def tmp(fn):
    """임시 벽: 재질 zu_tmp, zu_tmpf로만 만든다. MERGE=1이면 빛 계산 뒤 lift.py가 지우고, 충돌면은 처음부터 넣지 않는다"""
    k=len(B.col);fn()
    if MERGE:del B.col[k:]
def face(a,b,k,z,w,h,lit=False,t=.5,off=0.,fr='steel',th=.03):
    """a에서 b로 가는 벽(왼쪽이 벽 안)에 붙인 것. t: 벽 위 자리"""
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.hypot(*(b-a));p=a+(b-a)*t+d*off;x,y=C(*p);h_=dirv(0,(d[1],-d[0]))[:2];F=PR.Fr(B,(x,y),h_,0)
    if fr:F.box(fr,-w/2-.03,w/2+.03,-th,0,z-.03,z+h+.03,'xXyzZ')
    if k:sign(F,k,0,z,w,h,-th-.005,lit)
    return F
def block(g,h,fn,top=None,z0=0.,collide=True):
    for p in polys(g):
        p=orient(p);c=np.array(p.exterior.coords)
        for a,b in zip(c,c[1:]):
            L=np.hypot(*(b-a))
            if L<.05:continue
            m=(a+b)/2;d=(b-a)/L;h_=(d[1],-d[0]);k=fn(m[0],m[1],h_,L)
            if k:wall(k[0],a,b,z0,h,h_,.12,k[1])
        if top:flat(top,p,h,True,.3,2.)
        if collide:sol(p)
def putp(name,s,n,d,z=0.,back=True):
    prop(name,s,n,d,z,back);I=PP.INFO[name];w,dp=I['max'][0]-I['min'][0],I['max'][1]-I['min'][1];e=DS[d];q=(s+e[0]*(dp/2 if back else 0),n+e[1]*(dp/2 if back else 0));a,b=(w/2,dp/2) if d in 'NS' else (dp/2,w/2);sol(box(q[0]-a,q[1]-b,q[0]+a,q[1]+b))
def vpoly(mat,pts,v,hint,um,ax='u',res=None):
    """세운 다각형(박공 등). pts: (가로, z). ax=u면 v에 고정, v면 u에 고정"""
    P=np.array(pts,float);f=earcut.triangulate_float64(P,np.array([len(P)],'u4')).reshape(-1,3).astype(int);uu,vv=um if isinstance(um,tuple) else (um,um)
    # 넓은 면은 빛이 고르게 되도록 잘게 나눈다
    from shapely.geometry import Polygon as S
    x0,y0=P.min(0);x1,y1=P.max(0);st=6.
    for i in range(int(np.ceil((x1-x0)/st))):
        for j in range(int(np.ceil((y1-y0)/st))):
            for p in polys(S(P).buffer(0).intersection(box(x0+i*st,y0+j*st,x0+(i+1)*st,y0+(j+1)*st))):
                q,t=tri(p);V=M(np.c_[q[:,0],np.full(len(q),v),q[:,1]] if ax=='u' else np.c_[np.full(len(q),v),q[:,0],q[:,1]]);n=dirv(0,(*((0,hint) if ax=='u' else (hint,0)),0));B.addfix(mat,V,np.tile(n,(len(q),1)),np.c_[q[:,0]/uu,-q[:,1]/vv],t)
def gflat(mat,poly,zf,dz=0.,res=.2,um=3.,collide=False,cell=2.5,chunk=24.,rot=False):
    """높이가 바뀌는 바닥. zf(u,v) -> 높이"""
    for poly in polys(poly):
        s0,n0,s1,n1=poly.bounds;k=max(1,int(np.ceil((s1-s0)/chunk)))
        for i in range(k):
            a,b=s0+(s1-s0)*i/k,s0+(s1-s0)*(i+1)/k;g=poly.intersection(box(a,n0-1,b,n1+1))
            if g.is_empty or g.area<1e-4:continue
            c0,m0,c1,m1=g.bounds;w,h=max(2,int((c1-c0)/res)+2),max(2,int((m1-m0)/res)+2);S,Nn=np.meshgrid(np.linspace(c0+.01,c1-.01,w),np.linspace(m0+.01,m1-.01,h));P=np.concatenate([C(S,Nn),(zf(S,Nn)+dz+.006)[...,None]],-1);nz=np.array([0,0,1.]);ch=B.chart(P,np.broadcast_to(nz,P.shape))
            X=np.arange(np.floor(c0/cell),np.ceil(c1/cell))*cell;Y=np.arange(np.floor(m0/cell),np.ceil(m1/cell))*cell
            for x in X:
                for y in Y:
                    for p in polys(g.intersection(box(x,y,x+cell,y+cell))):
                        v,f=tri(p);z=zf(v[:,0],v[:,1])+dz;uv=v/um if not rot else v[:,::-1]/um;B.addfix(mat,np.c_[C(v[:,0],v[:,1]),z],np.tile(nz,(len(v),1)),uv,f,B.cuv(ch,(v[:,0]-c0)/(c1-c0),(v[:,1]-m0)/(m1-m0)),collide)
def machine(F,ic,ends,w=.11,L=1.75):
    m='zu_green' if ic else 'zu_gatek';F.box('zu_gatek',-w,w,.10,L-.10,.10,.90,'xX',res=.12);F.box('blackm',-w+.01,w-.01,.05,L-.05,0,.10,'xXyY')
    F.prism(m,[(0,.10),(.10,.10),(.10,1.0),(.03,.97),(0,.80)],-w,w);F.prism(m,[(L-.10,.10),(L,.10),(L,.80),(L-.03,.97),(L-.10,1.0)],-w,w)
    top=[(.05,.98),(.22,1.03),(.5,1.06),(L-.5,1.06),(L-.22,1.03),(L-.05,.98)]
    for (a,za),(b,zb) in zip(top,top[1:]):
        for s in(-1,1):F.quad(m,(s*w,a if s>0 else b,.88),(0,(b-a)*s,0),(0,0,(za+zb)/2-.88))
        P=np.array([F.p((-w,a,za)),F.p((w,a,za)),F.p((w,b,zb)),F.p((-w,b,zb))]);n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n);B.addfix('zu_grey',P,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        for s in(-1,1):Q=np.array([F.p((s*w*.80,a,za+.006)),F.p((s*w*.99,a,za+.006)),F.p((s*w*.99,b,zb+.006)),F.p((s*w*.80,b,zb+.006))]);B.addfix('zu_line',Q,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    for y,sg in((-.004,1),(L+.004,-1)):
        F.quad('zu_atlit',(-.07*sg,y,.60),(.14*sg,0,0),(0,0,.14),uv=AZ['stop' if ends[0 if sg>0 else 1]=='x' else 'go'])
        if ic:F.quad('zu_atlit',(-.075*sg,y,.76),(.15*sg,0,0),(0,0,.15),uv=AZ['ic'])
        F.quad('yellowm',(-.05*sg,y,.40),(.10*sg,0,0),(0,0,.10));F.quad('ledblue',(-.07,.12 if sg>0 else L-.26,1.022),(.14,0,0),(0,.14,.03 if sg>0 else -.03))
    for y in(L*.5-.35,L*.5+.35):
        for s in(-1,1):F.box('zu_green',min(s*w,s*(w+.17)),max(s*w,s*(w+.17)),y-.015,y+.015,.58,.82,'xXyYzZ')
    F.box('steel',-w,w,0,L,0,1.25,'',collide=True)
def gates(a,b,ks,inn):
    """a에서 b로 가는 선에 가운데를 맞춘 개찰기 줄. inn: 안쪽 방향. ks: (거리, 초록 여부). 개찰기 사이가 통로"""
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.hypot(*(b-a));m=np.array(inn,float);m-=d*(m@d);m/=np.hypot(*m);W_=dirv(0,-m)[:2];L=1.75
    for i,(k,ic) in enumerate(ks):
        p=a+d*k;o=p-m*L/2;F=PR.Fr(B,C(*o),W_,0);machine(F,ic,'ox' if i%3==0 else('xo' if i%3==1 else 'oo'));q=[o-d*.13,o+d*.13,o+d*.13+m*L,o-d*.13+m*L];sol(PG([tuple(x) for x in q]))
    for (k0,_),(k1,_) in zip(ks,ks[1:]):LG.append((a+d*(k0+k1)/2,m))
def rail2(a,b,h=1.05,mat='steel',bars=True,sol_=True,step=.14):
    """세로살 난간"""
    L=np.hypot(b[0]-a[0],b[1]-a[1])
    for z in(.12,h):B.tube(mat,M([(*a,z),(*b,z)]),.02,8)
    for t in np.linspace(0,1,int(L/1.5)+2):q=np.array(a)*(1-t)+np.array(b)*t;B.tube(mat,M([(*q,0),(*q,h)]),.026,8)
    if bars:
        for t in np.linspace(0,1,int(L/step)+1)[1:-1]:q=np.array(a)*(1-t)+np.array(b)*t;B.tube(mat,M([(*q,.12),(*q,h)]),.007,5)
    solid(a,b,0,2.2)
