# 후쿠토신선 신주쿠산초메 세 구역이 함께 쓰는 도구. zsd_util.py 위에 곧은 좌표를 얹는다
# 좌표 F(u,v,h): u는 OSM 승강장 선(279,-54.4)->(380.3,132.2)을 따라 북북동, v는 왼쪽(서북서). 사진의 바닥 줄눈 방향(28.5도)과 맞음
exec(open(os.path.join(ZDIR,'../z_s3toei/zsd_util.py')).read())
ZF=_tx('zsf_tex',os.path.join(ZDIR,'../z_s3fuku/tex.py')).ZF
FD=np.array([101.3,186.6]);FD/=np.hypot(*FD);FN=np.array([-FD[1],FD[0]]);FO=np.array([279.,-54.4]);FA=float(np.arctan2(FD[1],FD[0]));VC=0.;FR='F'
def MP(u,v):
    u,v=np.asarray(u,float),np.asarray(v,float)
    if FR=='S':return O0+u[...,None]*SE_+v[...,None]*SN_
    return FO+u[...,None]*FD+(v+VC)[...,None]*FN
def ctr(u):return MP(u,0.),(A0 if FR=='S' else FA)
def Winv(x,y):
    if FR=='S':d=np.array([x,y])-O0;return float(d@SE_),float(d@SN_)
    d=np.array([x,y])-FO;return float(d@FD),float(d@FN)-VC
def wmap(g):
    f=lambda r:MP(*np.array(r.coords).T);return unary_union([Polygon(f(p.exterior),[f(r) for r in p.interiors]) for p in polys(g)])
ZF_UP,ZF_PL,ZF_B1=-6.40,-11.515,-2.10                                                       # 지하 2층 통로, 승강장, 지하 1층. 단 수(26단, 31단 x .165)로 어림한 추정
def zf(F,x,z,w,h,k,lit=True,fr='msteel',th=.04,y=0.):
    if fr:F.box(fr,x-w/2-.03,x+w/2+.03,y-th,y,z-.03,z+h+.03,'xXyzZ')
    F.quad('zsf_atlit' if lit else 'zsf_at',(x-w/2,y-(th if fr else 0)-.004,z),(w,0,0),(0,0,h),uv=ZF[k],sub=(max(1,int(w/.6)),max(1,int(h/.6))))
def zfh(u,v,f,w,k1,k2,z,top,dark='mnavy'):
    F=wfrm(u,v,f);t=ZF[k1];h=w*(t[3]-t[1])*1024/((t[2]-t[0])*4096);F.box(dark,-w/2-.02,w/2+.02,-.06,.06,z-.02,z+h+.02,'xXyYzZ')
    for s,k in((1,k1),(-1,k2)):
        t=ZF[k];r=h*(t[2]-t[0])*4096/((t[3]-t[1])*1024);r=min(r,w);F.quad('zsf_atlit',(-s*r/2,-s*.064,z),(s*r,0,0),(0,0,h),uv=t,sub=(4,1))
    for x in(-w*.36,w*.36):F.box('blackm',x-.015,x+.015,-.015,.015,z+h+.02,top,'xXyY')
def two(mat,Q,**k):q4(mat,Q,**k);q4(mat,Q[::-1],**k)
def glassw(p,q,h,h0=0.,g1=2.45,mat='kglasst'):
    """위로 매단 유리 벽(사진): 아래 스테인리스 턱, 유리, 위쪽 쇠막대. 양쪽에서 보임"""
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));wcol(tuple(p),tuple(q),h0,h0+2.4);F,_=frame_(p,q);F.box('steel',-L/2,L/2,-.05,.05,h0,h0+.14,'yYZ',res=.2);n=max(1,round(L/1.35))
    for i in range(n):x0,x1=-L/2+L*i/n+.006,-L/2+L*(i+1)/n-.006;two(mat,[F.p((x0,0,h0+.14)),F.p((x1,0,h0+.14)),F.p((x1,0,h0+g1)),F.p((x0,0,h0+g1))])
    for i in range(0,n+1,2):x=-L/2+L*i/n;F.box('steel',x-.02,x+.02,-.03,.03,h0+g1-.12,h0+h,'xXyY');F.box('steel',x-.08,x+.08,-.035,.035,h0+g1-.12,h0+g1-.02,'xXyYzZ')
def rail_(p,q,h0,h=1.1):
    """흰 난간(사진 220): 세로 살과 가로대"""
    p,q=np.array(p,float),np.array(q,float);F,L=frame_(p,q)
    for z,t in((h0+.25,.03),(h0+.55,.03),(h0+.83,.03),(h0+h-.05,.05)):F.box('zsf_white',-L/2,L/2,-.02,.02,z,z+t,'yYzZ',res=.25)
    for x in np.linspace(-L/2+.03,L/2-.03,max(2,int(L/1.4)+1)):F.box('zsf_white',x-.025,x+.025,-.03,.03,h0,h0+h,'xXyYZ',res=.25)
def escal(P,xe,RUN,DROP,zb0=True):
    """멈춰 있는 에스컬레이터. y 0(위)에서 RUN(아래)까지. 위아래를 막는 판까지"""
    w=.50;n=int(DROP/.19);L=RUN-3.2;d=DROP/n
    for y0,z0 in((0,0),(RUN-1.6,-DROP)):q4('msteel',[P(xe-w,y0,z0+.012),P(xe+w,y0,z0+.012),P(xe+w,y0+1.6,z0+.012),P(xe-w,y0+1.6,z0+.012)],res=.2)
    for i in range(n):
        y=1.6+i*L/n;y1=y+L/n;z=-(i+1)*d;q4('mbase',[P(xe+w,y,z),P(xe-w,y,z),P(xe-w,y,z+d),P(xe+w,y,z+d)]);q4('msteel',[P(xe-w,y,z),P(xe+w,y,z),P(xe+w,y1,z),P(xe-w,y1,z)]);q4('yellowm',[P(xe-w,y,z+.004),P(xe+w,y,z+.004),P(xe+w,y+.03,z+.004),P(xe-w,y+.03,z+.004)])
    pts=[(0,0),(1.6,0),(RUN-1.6,-DROP),(RUN,-DROP)]
    for s in(-1,1):
        x=xe+s*.62
        for (a,za),(b,zb) in zip(pts,pts[1:]):
            for o in(-.09,.09):Q=[P(x+o,a,za-.5),P(x+o,b,zb-.5),P(x+o,b,zb+.93),P(x+o,a,za+.93)];q4('steel',Q if o>0 else [Q[1],Q[0],Q[3],Q[2]],sub=(4,1))
            q4('msteel',[P(x-.09,a,za+.93),P(x+.09,a,za+.93),P(x+.09,b,zb+.93),P(x-.09,b,zb+.93)],sub=(1,4))
        for y,z in((0,0),(RUN,-DROP)):two('steel',[P(x+.09,y,z),P(x-.09,y,z),P(x-.09,y,z+.93),P(x+.09,y,z+.93)])
        B.tube('rubber',[P(x,a,z+.97) for a,z in pts],.034,8)
    a,b,c,e=P(xe-.71,0,-.55),P(xe+.71,0,-.55),P(xe+.71,RUN,-DROP-.55),P(xe-.71,RUN,-DROP-.55);q4('mbase',[a,e,c,b],sub=(1,6))                        # 밑면
    for y,z in((-.06,0),(RUN+.06,-DROP)):
        for o in(-.03,.03):two('redm',[P(xe-.5,y+o,z+.55),P(xe+.5,y+o,z+.55),P(xe+.5,y+o,z+.95),P(xe-.5,y+o,z+.95)])
        for x in(-.45,.45):B.tube('steel',[P(xe+x,y,z),P(xe+x,y,z+.55)],.02,6)
def ecol(P,x,y,z,x1,y1,z1,h=2.4,lo=.3):p,q=P(x,y,z)[:2],P(x1,y1,z1)[:2];z0=min(P(x,y,z)[2],P(x1,y1,z1)[2])-lo;zt=max(P(x,y,z)[2],P(x1,y1,z1)[2])+h;B.col.append(np.array([[[*p,z0],[*q,z0],[*q,zt]],[[*p,z0],[*q,zt],[*p,zt]]]))
def stair2(P,x0,x1,n1,n2,mat='mstone',nl=1.5):
    """n1단, 계단참, n2단. 보이는 단과 경사 충돌면, 양쪽 손잡이. 돌려주는 것: 옆모습 점"""
    S=[(0,0),(n1*.3,-n1*.165),(n1*.3+nl,-n1*.165),((n1+n2)*.3+nl,-(n1+n2)*.165)];flight(P,n1,.165,.3,x0,x1,mat);y,z=S[2];q4(mat,[P(x0,S[1][0],z),P(x1,S[1][0],z),P(x1,y,z),P(x0,y,z)],res=.14,uvm=2.5);flight(lambda a,b,c:P(a,b+y,c+z),n2,.165,.3,x0,x1,mat)
    for a,b in zip(S,S[1:]):scol(P,x0,x1,*a,*b)
    G=[(-.3,0)]+S+[(S[-1][0]+.3,S[-1][1])]
    for x in(x0+.08,x1-.08):grips(P,x,G);[B.tube('steel',[P(x,y_,np.interp(y_,*np.array(S).T)-.02),P(x,y_,np.interp(y_,*np.array(S).T)+.86)],.017,6) for y_ in np.arange(.1,S[-1][0]+.1,1.6)]
    return S
def slopewalls(P,x0,x1,S,top,mat,uvm=1.2,res=.15):
    """계단 양옆 벽: 아래는 맨 밑바닥, 위는 top(y)"""
    zb=S[-1][1];Y=S[-1][0];e=np.linspace(-.0,Y,5)
    for x,s in((x0,1),(x1,-1)):
        for a,b in zip(e,e[1:]):
            Q=[P(x,a,zb),P(x,b,zb),P(x,b,top(b)),P(x,a,top(a))];U=[(a/uvm,0),(b/uvm,0),(b/uvm,-(top(b)-zb)/uvm),(a/uvm,-(top(a)-zb)/uvm)]
            if s<0:Q=[Q[1],Q[0],Q[3],Q[2]];U=[U[1],U[0],U[3],U[2]]
            q4(mat,Q,res=res,UV=U)
        ecol(P,x,0,0,x,Y,zb,2.5)
def liftdoor(p,q,x=0.):
    F,_=frame_(p,q);F.box('steel',x-.62,x+.62,-.04,0,0,2.2,'xXyZ',res=.1);F.quad('kglasst',(x-.45,-.044,.08),(.9,0,0),(0,0,1.95));F.box('blackm',x-.006,x+.006,-.05,-.04,0,2.05,'y');zs(F,x+.82,1.35,.22,.22,'ev')
def door_(F,x,w=1.,mat='zsf_door'):F.box('zsf_metal',x-w/2-.05,x+w/2+.05,-.02,0,0,2.12,'xXyZ',res=.14);F.box(mat,x-w/2,x+w/2,-.03,-.02,.01,2.06,'y',res=.14);F.box('steel',x+w/2-.14,x+w/2-.09,-.07,-.03,.92,1.08,'xXyzZ')
def edgefloor(g,e=.06,cut=None):
    """가장자리에서 발밑이 비지 않게 조금 넓힌 충돌 바닥"""
    g=g.buffer(e,join_style=2);g=g.difference(cut) if cut is not None else g                    # 계단 위 끝에는 턱이 생기지 않게 도려냄
    for c in polys(wmap(g)):v,f=tri(c);V=np.c_[v[:,:2],np.full(len(v),ZP)];B.col.append(V[np.array(f)])
def split(R,L=14):
    o=[R[0]]
    for r in R[1:]:
        a=o[-1];k=int(np.ceil(np.hypot(r[0]-a[0],r[1]-a[1])/L));o+=[tuple(a[j]+(r[j]-a[j])*i/k for j in range(len(r))) for i in range(1,k+1)] if k else []
    return o
