# 신주쿠산초메 두 구역(위층 통로·개찰층, 마루노우치선 승강장)이 함께 쓰는 도구. zone.py가 exec로 불러온다
# 좌표 S(u,v,h): u는 통로를 따라 동남동, v는 왼쪽(북북동), h는 바닥에서 위로. 시작점과 방향은 OSM의 통로·승강장 선(확인), 사진 바닥 줄눈의 방향과도 맞음
exec(open(os.path.join(ZDIR,'../z_marunouchi/zm_util.py')).read())
def _tx(n,p):
    q=_iz.spec_from_file_location(n,p);t=_iz.module_from_spec(q);q.loader.exec_module(t);return t
ZC=_tx('zsc_tex',os.path.join(ZDIR,'../z_sanchome/tex.py')).ZC
O0=np.array([240.,220.]);A0=float(np.arctan2(-.4839,.8751));SE_=np.array([np.cos(A0),np.sin(A0)]);SN_=np.array([-SE_[1],SE_[0]]);V0=0.
ctr=lambda u:(O0+SE_*u+SN_*V0,A0)
def W3(u,v,h):p=O0+SE_*u+SN_*(v+V0);return np.array([p[0],p[1],ZP+h])
def Winv(x,y):d=np.array([x,y])-O0;return float(d@SE_),float(d@SN_-V0)
wp=lambda u,v:W3(u,v,0)[:2]
def wmap(g):
    f=lambda r:[wp(*c) for c in r.coords]
    return unary_union([Polygon(f(p.exterior),[f(r) for r in p.interiors]) for p in polys(g)])
def rf(mat,poly,h,up,res,uvm,collide=False,cu=16.,cv=9.,off=(0.,0.)):
    """u,v 평면의 넓은 면. 빛 그림을 아끼려고 칸으로 나눈다"""
    for p in polys(poly):
        x0,y0,x1,y1=p.bounds
        for i in range(int(np.floor(x0/cu)),int(np.floor(x1/cu))+1):
            for j in range(int(np.floor(y0/cv)),int(np.floor(y1/cv))+1):
                for c in polys(p.intersection(box(i*cu,j*cv,(i+1)*cu,(j+1)*cv))):
                    if c.area<.002:continue
                    a0,b0,a1,b1=c.buffer(.05).bounds;w,k=max(2,int((a1-a0)/res)+1),max(2,int((b1-b0)/res)+1);g,q=np.meshgrid(np.linspace(a0,a1,w),np.linspace(b0,b1,k));N=np.array([0,0,1. if up else -1.])
                    xy=O0+g[...,None]*SE_+(q+V0)[...,None]*SN_;ch=B.chart(np.dstack([xy,np.full(g.shape,ZP+h)])+N*.003,np.broadcast_to(N,g.shape+(3,)));v,f=tri(c);V=np.c_[O0+v[:,:1]*SE_+(v[:,1:]+V0)*SN_,np.full(len(v),ZP+h)]
                    t=(v-off)/uvm;B.addfix(mat,V,np.broadcast_to(N,V.shape),t if up else t*[1,-1],f,B.cuv(ch,(v[:,0]-a0)/(a1-a0),(v[:,1]-b0)/(b1-b0)),collide)
def zs(F,x,z,w,h,k,lit=True,fr='msteel',th=.04,y=0.):
    """벽에 붙은 판 하나"""
    if fr:F.box(fr,x-w/2-.03,x+w/2+.03,y-th,y,z-.03,z+h+.03,'xXyzZ')
    F.quad('zsc_atlit' if lit else 'zsc_at',(x-w/2,y-(th if fr else 0)-.004,z),(w,0,0),(0,0,h),uv=ZC[k],sub=(max(1,int(w/.6)),max(1,int(h/.6))))
def zh(u,v,f,w,k1,k2,z,top,h=None,dark='mnavy'):
    """천장에 매단 안내판"""
    F=wfrm(u,v,f);t=ZC[k1];h=h or w*(t[3]-t[1])*2048/((t[2]-t[0])*4096);F.box(dark,-w/2-.02,w/2+.02,-.06,.06,z-.02,z+h+.02,'xXyYzZ');F.quad('zsc_atlit',(-w/2,-.064,z),(w,0,0),(0,0,h),uv=t,sub=(4,1));F.quad('zsc_atlit',(w/2,.064,z),(-w,0,0),(0,0,h),uv=ZC[k2],sub=(4,1))
    for x in(-w*.36,w*.36):F.box('blackm',x-.015,x+.015,-.015,.015,z+h+.02,top,'xXyY')
def disc_(mat,u,v,h,r,n=12):
    t=np.linspace(0,2*np.pi,n+1)[:-1];c=W3(u,v,h);V=np.vstack([c,c+np.c_[np.cos(t)*r,np.sin(t)*r,0*t]]);B.addfix(mat,V,np.tile([0,0,-1.],(n+1,1)),V[:,:2],[[0,i+1,(i+1)%n+1] for i in range(n)])
def tline(L,area,st=.3):
    """점자블록: 꺾인 선을 따라 30cm 판"""
    for a,b in zip(L,L[1:]):
        a,b=np.array(a,float),np.array(b,float);k=np.hypot(*(b-a));d=(b-a)/k;m=np.array([-d[1],d[0]]);wd,wm=SE_*d[0]+SN_*d[1],SE_*m[0]+SN_*m[1]
        for i in range(max(1,int(round(k/st)))):
            c=a+d*(.15+i*st)
            if not area.contains(Point(c)):continue
            p=wp(*c);B.box('ktac',(*p,ZP),wd*.148,wm*.148,.004,uvm=.6);end=i in(0,max(1,int(round(k/st)))-1)
            for q in range(4):B.quad('ktac',(*(p+wm*(-.1125+.075*q)-wd*.135-wm*.012),ZP+.0085),(*(wd*.27),0),(*(wm*.024),0),uvm=.6)
def wedge(p,q,h0,h1,mat,res=.14,uvm=1.8,col=True,out=0.):
    """p에서 q로 가는 벽(u,v). 앞에서 보아 왼쪽에서 오른쪽"""
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));n=np.array([(q-p)[1],-(q-p)[0]])/L*out;k=max(1,int(L/8))
    for i in range(k):
        a,b=p+(q-p)*i/k+n,p+(q-p)*(i+1)/k+n;wq(mat,[(*a,h0),(*b,h0),(*b,h1),(*a,h1)],res=res,UV=[((i*L/k)/uvm,-h0/uvm),(((i+1)*L/k)/uvm,-h0/uvm),(((i+1)*L/k)/uvm,-h1/uvm),((i*L/k)/uvm,-h1/uvm)])
    if col:wcol(tuple(p),tuple(q),h0,h1)
def frame_(p,q):
    """벽 p-q의 가운데에 놓는 좌표틀과 폭"""
    a,b=wp(*p),wp(*q);d=(b-a);L=np.hypot(*d);n=np.array([d[1],-d[0]])/L;return PR.Fr(B,(a+b)/2,n,ZP),L
def exstair(p,q,dep,hc,key=None,wall='zsc_wpanel'):
    """땅 위로 오르는 계단 출구. 보이기만 하고 막혀 있음. 단 수와 기울기는 추정"""
    F,w=frame_(p,q);P=F.p;h=min(2.35,hc-.05);wcol(p,q,0,2.6);F.quad('zsc_white',(-w/2,0,h),(w,0,0),(0,0,hc-h),res=.14);y0=.9;n=int((dep-y0)/.3);top=n*.165;Y=y0+n*.3
    F.quad('mstone',(-w/2,0,.002),(w,0,0),(0,y0,0),res=.14,uvm=1.2)
    for i in range(n):F.quad('mstone',(-w/2,y0+i*.3,i*.165),(w,0,0),(0,0,.165),res=.16,uvm=1.2);F.quad('mstone',(-w/2,y0+i*.3,(i+1)*.165),(w,0,0),(0,.3,0),res=.16,uvm=1.2);F.quad('kstrip',(-w/2,y0+i*.3-.002,(i+1)*.165+.003),(w,0,0),(0,.04,0),sub=(4,1))
    for x,s in((-w/2,1),(w/2,-1)):
        A=[(x,0,0),(x,Y,0),(x,Y,top+2.5),(x,0,h)];Q=A if s>0 else [A[1],A[0],A[3],A[2]];q4(wall,[P(k) for k in Q],res=.14,UV=[(k[1]/1.8,-k[2]/1.8) for k in Q])
    q4('zsc_white',[P(k) for k in((-w/2,Y,top+2.5),(w/2,Y,top+2.5),(w/2,0,h),(-w/2,0,h))],res=.16);F.quad('zsc_sky',(-w/2,Y,top),(w,0,0),(0,0,2.5),sub=(3,3))
    for x in((-w/2+.09,0,w/2-.09) if w>2.6 else(-w/2+.09,w/2-.09)):F.tube('steel',[(x,y0-.4,.82),(x,y0,.86),(x,Y,top+.86)],.02,8);F.tube('steel',[(x,y0-.3,0),(x,y0-.3,.84)],.016,6)
    for t in(.3,.75):
        y=y0+n*.3*t;zz=h+(top+2.5-h)*(y/Y)-.03
        for s in(-1,1):x=s*w*.24;k=(top+2.5-h)/Y;q4('tube',[P((x-.5,y+.05,zz+.05*k)),P((x+.5,y+.05,zz+.05*k)),P((x+.5,y-.05,zz-.05*k)),P((x-.5,y-.05,zz-.05*k))],sub=(3,1))
        LAMPS.append((*P((0,y,zz-.25)),1))
    F.box('msteel',-w/2,w/2,-.04,.04,h-.05,h+.02,'xXyYzZ')
    if key:zs(F,0,h+.04 if hc-h>.36 else h-.36,.52,.34,'x'+key,True,'yellowm',.05,y=-.03)
def shutter(p,q,h,key=None,hc=None):
    """막아 둔 곳: 내린 셔터"""
    F,w=frame_(p,q);n=max(1,round(w/2.8));wcol(p,q,0,2.6)
    for i in range(n):F.quad('shutterw',(-w/2+w*i/n+.04,-.0,.02),(w/n-.08,0,0),(0,0,h),res=.12,uvm=1.92);F.box('msteel',-w/2+w*i/n-.04,-w/2+w*i/n+.04,-.05,.02,0,h,'xXy')
    F.box('msteel',w/2-.04,w/2+.04,-.05,.02,0,h,'xXy');F.box('zsc_white',-w/2,w/2,-.10,.02,h,hc or h+.3,'yz',res=.14)
    if key:t=ZC[key];ww=min(w-.4,2.6);k=min(.28,(hc or h+.3)-h-.02);r=(t[2]-t[0])*2/(t[3]-t[1]);ww=min(ww,k*r);F.quad('zsc_atlit',(-ww/2,-.104,h+.01),(ww,0,0),(0,0,ww/r),uv=t,sub=(4,1))
# ---------- 걷기 검사 길: 격자에서 가장 짧은 길로 들를 곳을 잇고, 곧게 보이는 만큼 줄인다
import heapq
from shapely.prepared import prep
def autoroute(FREE,VIS,gs=.4,lim=22):
    PF=prep(FREE);fc={}
    def fr(c):
        if c not in fc:fc[c]=PF.contains(Point(c[0]*gs,c[1]*gs))
        return fc[c]
    def snap(p):
        c=(int(round(p[0]/gs)),int(round(p[1]/gs)));r=min(((c[0]+i,c[1]+j) for i in range(-6,7) for j in range(-6,7) if fr((c[0]+i,c[1]+j))),key=lambda k:np.hypot(k[0]*gs-p[0],k[1]*gs-p[1]),default=None)
        if r is None:print('길 못 찾음',p)
        return r
    def path(a,b):
        Q=[(0,a)];D={a:0};P_={}
        while Q:
            f,u=heapq.heappop(Q)
            if u==b:break
            for i,j in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                v=(u[0]+i,u[1]+j);g=D[u]+np.hypot(i,j)
                if fr(v) and g<D.get(v,1e9):D[v]=g;P_[v]=u;heapq.heappush(Q,(g+np.hypot(v[0]-b[0],v[1]-b[1]),v))
        r=[b]
        while r[-1]!=a:
            if r[-1] not in P_:print('끊긴 길',np.array(a)*gs,np.array(b)*gs);return [a]
            r.append(P_[r[-1]])
        return r[::-1]
    S_=[s for s in(snap(v) for v in VIS) if s];RT=[S_[0]]
    for a,b in zip(S_,S_[1:]):
        if a==b:continue
        r=path(a,b);i=0
        while i<len(r)-1:
            j=i+1
            for k in range(len(r)-1,i,-1):
                if (k-i)*gs<lim and PF.contains(LineString([np.array(r[i])*gs,np.array(r[k])*gs])):j=k;break
            RT.append(r[j]);i=j
    return [(c[0]*gs,c[1]*gs) for c in RT]
