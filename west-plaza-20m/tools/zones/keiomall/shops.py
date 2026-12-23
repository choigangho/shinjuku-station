# ---------- 가게. 이름은 모두 지어낸 것, 앞면 나눔은 사진(계산)이 있는 곳만 따르고 나머지는 추정
# 조각: O 열린 앞면, G 살창 유리, F 넓은 유리, A 아치문, D 유리문, K 검은 문, T 타일 벽, S 음식 견본장, L 셔터
FPOLY={};FH=2.42;ROOMS=[];WALKR=[]
def arch(x0,x1,h,r=.28,n=10):
    c=(x0+x1)/2;w=(x1-x0)/2;return Polygon([(x0,-.6),(x1,-.6)]+[(c+w*np.cos(a),h-r+r*np.sin(a)) for a in np.linspace(0,np.pi,n)])
def framed(F,x0,x1,z0,z1,m='zk_frame',nx=1,nz=0,y=.05,w=.035,glass=True,bot=True):
    """유리창: 테두리와 살"""
    if glass:F.quad('kglasst',(x0,y+.012,z0),(x1-x0,0,0),(0,0,z1-z0))
    for a,b,c,d in((x0,x1,z1-w*1.4,z1),(x0,x1,z0,z0+w*1.4),(x0,x0+w,z0,z1),(x1-w,x1,z0,z1))[:4]:F.box(m,a,b,y-.03,y+.03,c,d,'xXyYzZ')
    for i in range(1,nx):q=x0+(x1-x0)*i/nx;F.box(m,q-w/2,q+w/2,y-.02,y+.02,z0,z1,'xXyY')
    for i in range(1,nz+1):q=z0+(z1-z0)*i/(nz+1);F.box(m,x0,x1,y-.015,y+.015,q-w/3,q+w/3,'yYzZ')
def reveal(F,x0,x1,z0,z1,m='zk_white',d=.18):
    F.quad(m,(x0,0,z0),(0,d,0),(0,0,z1-z0),res=.12);F.quad(m,(x1,d,z0),(0,-d,0),(0,0,z1-z0),res=.12);F.quad(m,(x0,d,z1),(x1-x0,0,0),(0,-d,0),res=.12)
def bowl(F,x,y,z,s=1.,c=0):F.lathe(('zk_white','blackm','redm')[c%3],x,y,[(.035*s,z),(.075*s,z+.05*s)],10);F.lathe(f'zk_g{(2,4,5,7)[c%4]}',x,y,[(.07*s,z+.043*s),(.03*s,z+.062*s),(.001,z+.066*s)],8)
def hang(F,k,x,h=2.42,w=.60,m='zk_lit'):
    """벽에서 튀어나온 작은 간판: 앞뒤 두 면"""
    G=PR.Fr(B,F.p((x,-.42,0))[:2],F.ex[:2],F.o[2]);c=w*170/330;G.box('zk_frame',-w/2-.02,w/2+.02,-.025,.025,h,h+c+.04,'xXyYzZ')
    pic(G,'h_'+k,0,-.028,h+.02,w,c,m);G2=PR.Fr(B,F.p((x,-.42,0))[:2],-F.ex[:2],F.o[2]);pic(G2,'h_'+k,0,-.028,h+.02,w,c,m)
    for a in(-w*.35,w*.35):G.tube('steel',[(a,0,h+c+.04),(a,0,h+c+.24)],.008,6)
def poster(F,k,x,z=.75,w=.60,h=1.34,lit=False):
    F.box('steel',x-w/2-.03,x+w/2+.03,-.03,0,z-.03,z+h+.03,'xXyzZ');pic(F,k,x,-.033,z,w,h,'zk_lit' if lit else 'zk_at')
def front(k,p,q,segs,sign=True,z=None,signx=None,hangx=None,sw=None):
    F,L=seg(p,q);zo=F.o[2];A_,B_=zf(p)-zo,zf(q)-zo;gz=lambda x:A_+(B_-A_)*(x/L+.5);P=Polygon([(-L/2,A_-.02),(L/2,B_-.02),(L/2,B_+CH+.02),(-L/2,A_+CH+.02)]);x=-L/2;cs=SHOPS[k][4] if k in SHOPS else '';cl='zk_c_'+k if k in SHOPS else 'zk_white';holes=[];op=[]
    tot=sum(w for _,w in segs);segs=[(c,w*L/tot) for c,w in segs];X=[]
    for c,w in segs:X.append((c,x,x+w));x+=w
    for c,a,b in X:
        g=max(gz(a),gz(b))
        if c=='O':
            holes.append(box(a,-1,b,FH));reveal(F,a,b,-.02,FH,'zk_frame' if k in('e10','w9') else 'zk_white',.16);op.append((a,b));F.box('steel',a,b,.0,.10,-.01,.004,'yZ',res=.12)
        elif c=='A':holes.append(arch(a+.05,b-.05,2.2));reveal(F,a+.05,b-.05,-.02,1.92,'zk_white');op.append((a+.05,b-.05));[F.box('zk_ceil',s-.035,s+.035,-.02,.0,0,1.95,'xXyZ') for s in(a+.03,b-.03)]
        elif c=='D':
            a2,b2=a+.06,b-.06;holes.append(box(a2,g-.0,b2,g+2.12));reveal(F,a2,b2,g,g+2.12,'zk_white');framed(F,a2,b2,g+.01,g+2.12,'zk_white' if cs not in('food','cafe') else 'zk_frame',1,0,.10);F.tube('steel',[(b2-.12,.05,g+.85),(b2-.12,.05,g+1.35)],.014,8);ccol(F,a2,b2,.10,g-.3,g+2.2);F.box('steel',a2,b2,-.004,.2,min(gz(a),gz(b))-.02,g+.012,'yZ',res=.12)
        elif c=='K':F.box('zk_dkwd',a+.05,b-.05,-.02,0,g,g+2.12,'xXyZ',res=.12);pic(F,'v_'+k,(a+b)/2,-.024,g+.72,min(.56,(b-a)*.7),1.2) if k in SHOPS else None;F.lathe('steel',b-.14,-.05,[(.0,g+1.0),(.022,g+1.0),(.022,g+1.03),(.0,g+1.03)],10)
        elif c in'GF':
            z0=g+(.42 if c=='G' else .10);z1=min(A_,B_,0)+FH-(.0 if c=='F' else .06);a2,b2=a+.05,b-.05;holes.append(box(a2,z0,b2,z1));reveal(F,a2,b2,z0,z1,'zk_frame' if c=='G' else 'zk_dkwd');n=max(1,round((b-a)/(.36 if c=='G' else 1.05)));framed(F,a2,b2,z0,z1,'zk_frame' if cs in('food','cafe','cloth','books','bags') else 'zk_white',n,3 if c=='G' else 0,.08);F.box('zk_stone',a2,b2,.02,.30,z0-.03,z0,'yZ',res=.12);ccol(F,a2,b2,.08,z0-.8,z1)
        elif c=='S':
            z0,z1=g+.72,g+2.12;a2,b2=a+.08,b-.08;holes.append(box(a2,z0,b2,z1));reveal(F,a2,b2,z0,z1,'zk_dkwd',.42);F.quad('zk_warm',(a2,.42,z0),(b2-a2,0,0),(0,0,z1-z0),res=.10);F.quad('zk_glow',(a2,.02,z1-.012),(b2-a2,0,0),(0,.05,0));F.quad('kglasst',(a2,.02,z0),(b2-a2,0,0),(0,0,z1-z0));F.quad('zk_dkwd',(a2,0,z0),(b2-a2,0,0),(0,.42,0),res=.12)
            for r_ in range(3):
                zz=z0+.02+r_*.42;d0=.04+r_*.10;F.box('zk_dkwd',a2,b2,d0,.42,zz-.02,zz,'yZ') if r_ else None
                for i,xx in enumerate(np.arange(a2+.13,b2-.08,.21)):bowl(F,xx,d0+.10,zz,1.1,i+r_*2+KEYS.index(k));F.quad('zk_white',(xx-.045,d0+.005,zz),(.09,0,0),(0,.02,.05))
            ccol(F,a2,b2,.02,z0-1,z1);lamp(F.p(((a+b)/2,.12,0))[:2],zo+z1-.05,1)
        elif c=='L':
            a2,b2=a+.05,b-.05;holes.append(box(a2,-1,b2,FH));F.quad('zk_shw',(a2,.06,A_-.05),(b2-a2,0,0),(0,0,FH-A_+.05),res=.08,uvm=1.92);reveal(F,a2,b2,-.02,FH,'steel',.06);F.box('steel',a2,b2,.03,.06,0,.06,'yZ');ccol(F,a2,b2,.06,-.5,FH)
    m0='zk_tile';PH=P.difference(unary_union(holes)) if holes else P;wpoly(F,m0,PH,0,1.6);FPOLY.setdefault(k,[]).append((F,L,PH,zo))
    for c,a,b in X:
        if c in'TKSGFLD':ccol(F,a,b,0.,min(A_,B_)-.1,max(A_,B_)+(CH if c in'TK' else .1))
    ccol(F,-L/2,L/2,0,FH+.05+max(A_,B_,0)*0,CH)
    if sign:                                                              # 가게 앞 띠 간판: 열린 앞면이나 유리 위에
        sx=[(a,b) for c,a,b in X if c in(sw or 'OFLGDS')];a,b=(min(v[0] for v in sx),max(v[1] for v in sx)) if signx is None else signx
        F.box(cl,a-.02,b+.02,-.09,.0,FH,FH+.50,'xXyzZ',res=.12);w=min((b-a)*.96,4.7);h=w*128/1356
        c=(a+b)/2;F.quad('zk_lit',(c-w/2,-.094,FH+.25-h/2),(w,0,0),(0,0,h),uv=AK['f_'+k],sub=(8,1));F.box('steel',a-.02,b+.02,-.10,-.0,FH-.02,FH,'xXyz')
    if hangx is not None:hang(F,k,hangx*L)
    np_=0
    for c,a,b in X:                                                       # 벽 조각의 포스터와 안내판
        if c=='T' and b-a>1.0 and k in SHOPS and not np_:np_=1;poster(F,'v_'+k,(a+b)/2+(.15 if b-a>1.6 else 0),max(gz(a),gz(b))+.78,.56,1.25)
        if c=='T' and b-a>2.4:F.box('zk_white',a+.35,a+.80,-.015,0,gz(a)+1.0,gz(a)+1.35,'xXyzZ');F.box('zk_white',b-.6,b-.42,-.01,0,gz(b)+.35,gz(b)+.55,'xXyzZ')
    return F,L,[(F,a,b) for a,b in op]
def sealend(F,A,C,z0,z1,m):
    for s in(1,-1):F.quad(m,(A if s>0 else C,.186+.002*(s<0),z0),(s*(C-A),0,0),(0,0,z1-z0),res=.12)
def sealop(F,x0,x1,a,b,z,ch,m):
    """열린 앞면 둘레의 틈: 방 끝과 입구 끝 사이, 입구 위 안쪽 벽, 비탈 문턱. z는 방 바닥 높이"""
    zo=F.o[2];g=lambda x:zf(F.p((x,0,0))[:2])-zo;zr=z-zo;t=zr+ch+.02
    def two(m,A,B_,za,zb,ta,tb,y,r=.12):
        P=[np.array(F.p(v)) for v in((A,y,za),(B_,y,zb),(B_,y,tb),(A,y,ta))]
        for Q,s in((P,1),(P[::-1],-1)):n=F.d((0,-s,0));B.addfix(m,np.array(Q),np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    two(m,a-.03,b+.03,FH-.012,FH-.012,t,t,.162)
    lo=min(g(a),g(b),zr)-.03
    if abs(g(a)-g(b))>.01 or abs(g(a)-zr)>.01:two('zk_stone',a-.03,b+.03,lo,lo,max(g(a)-.002,zr-.006),max(g(b)-.002,zr-.006),.0)
    F.quad('zk_stone',(a-.03,-.12,lo),(b-a+.06,0,0),(0,.42,0))
def room(k,at,fronts,depth,walk,z,style,ch=2.72,lamps=None):
    """앞면 뒤의 방. 앞면 선에서 depth만큼. walk면 걸어 들어갈 수 있다"""
    SPc=space(*at);strips=[]
    for F,L,_ in fronts:strips.append(Polygon([F.p(v)[:2] for v in((-L/2,.0,0),(L/2,.0,0),(L/2,depth,0),(-L/2,depth,0))]))
    R=max(polys(SPc.intersection(unary_union(strips)).buffer(-.13,join_style=2)),key=lambda g:g.area).simplify(.02);doors=[]
    for F,L,op in fronts:
        for _,a,b in op:doors.append(Polygon([F.p(v)[:2] for v in((a+.01,-.03,0),(b-.01,-.03,0),(b-.01,.22,0),(a+.01,.22,0))]))
    RR=jn(R,*[d for d in doors]);RR=max(polys(RR),key=lambda g:g.area);b=R.union(unary_union(doors) if doors else R).bounds;bb=(b[0]-.05,b[1]-.05,b[2]+.05,b[3]+.05)
    WM_,FM,CM=dict(shop=('zk_white','zk_wood','zk_white'),pale=('zk_white','zk_wht_r','zk_white'),warm=('zk_warm','zk_wood','zk_warm'),dark=('zk_warm','zk_dkwd','zk_dkwd'),wood=('zk_wood','zk_wood','zk_warm'))[style]
    if FM=='zk_wht_r':FM='zk_whts'
    G_=RR.difference(MALL).difference(HS) if walk else R;f=Flat(z,True,bb,.08);f.put(FM,G_,1.58,walk);f=Flat(z+ch,False,bb,.11);f.put(CM,R,1.6)
    r=np.array(orient(R).exterior.coords);D=unary_union(doors).buffer(.03) if doors else None;WL=[]
    vis=[LineString([F.p((-L/2-.2,.13,0))[:2],F.p((L/2+.2,.13,0))[:2]]).buffer(.05) for F,L,_ in fronts] if not walk else []
    for a,b_ in zip(r,r[1:]):
        L=LineString([b_,a])
        if any(v.contains(L) for v in vis):continue                       # 유리 앞면 뒤에는 벽을 두지 않는다
        L=L.difference(D) if D is not None else L
        for l in getattr(L,'geoms',[L]):
            if l.is_empty or l.length<.05:continue
            p,q=np.array(l.coords[0]),np.array(l.coords[-1]);near=min(LineString([F.p((-L_/2,0,0))[:2],F.p((L_/2,0,0))[:2]]).distance(l.centroid) for F,L_,_ in fronts)<.2
            G=PR.Fr(B,(p+q)/2,np.array([(q-p)[1],-(q-p)[0]]),z);w=l.length
            if near and walk:
                if w>.02:ccol(G,-w/2,w/2,0,0,ch)
            else:G.quad(WM_,(-w/2,0,0),(w,0,0),(0,0,ch),res=.10,uvm=1.6,collide=walk)
            WL.append((G,w,near))
            if not near:G.box('zk_dkwd',-w/2,w/2,-.012,0,0,.08,'yZ')
    if walk:                                                              # 앞벽의 안쪽 면: 창과 문 자리를 똑같이 뚫는다
        for F,L_,PH,zo in FPOLY[k]:
            I=LineString([F.p((-L_/2,.13,0))[:2],F.p((L_/2,.13,0))[:2]]).intersection(RR.buffer(.03));xs=[(np.array(c)-F.o[:2])@F.ex[:2] for g in getattr(I,'geoms',[I]) for c in g.coords]
            Q=PH.intersection(box(min(xs),-.01,max(xs),ch));G=PR.Fr(B,F.p((0,.13,0))[:2],F.ey[:2],zo);wpoly(G,WM_,affine_transform(Q,[-1,0,0,1,0,0]),0,1.6,.10)
    c=np.array(R.centroid.coords[0]);u0,t0,u1,t1=affine_transform(R,[UE[0],UE[1],UN[0],UN[1],-O0@UE,-O0@UN]).bounds
    nu,nt_=max(1,round((u1-u0)/2.6)),max(1,round((t1-t0)/2.6))
    for i in range(nu):
        for j in range(nt_):
            p=W2(u0+(u1-u0)*(i+.5)/nu,t0+(t1-t0)*(j+.5)/nt_)
            if R.buffer(-.4).contains(Point(p)):
                if style in('shop','pale'):louver(p,z+ch,8,.26)
                else:downl(p,z+ch,.09,1)
    for F,L_,op in fronts:                                                # 방 끝과 앞면 끝 사이의 세로 틈
        xs=[(np.array(c)-F.o[:2])@F.ex[:2] for g in polys(R.intersection(Polygon([F.p(v)[:2] for v in((-L_/2-.3,.1,0),(L_/2+.3,.1,0),(L_/2+.3,.5,0),(-L_/2-.3,.5,0))]))) for c in g.exterior.coords]
        for A,C in((-L_/2-.02,min(xs)+.012),(max(xs)-.012,L_/2+.02)) if xs else ():
            if .045<C-A<.5:sealend(F,A,C,z-F.o[2]-.1,z-F.o[2]+ch+.02,WM_)
    if walk:
        for F,L_,op in fronts:
            I=LineString([F.p((-L_/2,.14,0))[:2],F.p((L_/2,.14,0))[:2]]).intersection(R.buffer(.03));xs=[(np.array(c)-F.o[:2])@F.ex[:2] for g in getattr(I,'geoms',[I]) for c in g.coords]
            for _,a,b in op:sealop(F,min(xs)+.02,max(xs)-.02,a,b,z,ch,WM_) if xs else print('틈 막기 건너뜀',k)
            e_=[min(xs)-.02]+sorted(v for _,a,b in op for v in(a,b))+[max(xs)+.02];zo=F.o[2]                # 안쪽 앞벽 아래와 방 바닥 사이
            for a,b in zip(e_[::2],e_[1::2]):
                h=max(zf(F.p((v,0,0))[:2]) for v in(a,b))+.04
                if b-a>.03 and h-z>.05:F.quad('zk_dkwd',(b,.128,z-.02-zo),(a-b,0,0),(0,0,h-z+.02),res=.12)
        WALKR.append(RR)
    return dict(R=R,W=WL,D=doors,z=z,k=k,walk=walk,fr=fronts)
def place(rm,F,x0,x1,y0,y1,h,gap=.95,force=False):
    """자리가 비었는지 보고 차지한다"""
    P=Polygon([F.p(v)[:2] for v in((x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0))])
    if not rm['R'].buffer(.02).contains(P):return False
    for d in rm['D']:
        if P.distance(d)<(1.0 if not force else .5):return False
    for Q in rm.setdefault('fx',[]):
        if .06<P.distance(Q)<gap or P.intersection(Q).area>.003:return False
    rm['fx'].append(P)
    if rm['walk']:SOLIDZ.append(np.array(P.exterior.coords));F.box('steel',x0,x1,y0,y1,0,h,'',collide=True)
    return True
def rack(F,x,w,m0=0):
    """옷걸이대: 봉과 옷"""
    for s in(-w/2,w/2):F.tube('steel',[(x+s,.28,0),(x+s,.28,1.42)],.014,6);F.box('steel',x+s-.012,x+s+.012,.02,.54,0,.02,'xXyZ')
    F.tube('steel',[(x-w/2,.28,1.42),(x+w/2,.28,1.42)],.012,6);q=x-w/2+.06;c=rgk.integers(8)
    while q<x+w/2-.06:
        if rgk.random()<.3:c=rgk.integers(8)
        l=rgk.uniform(.62,.95);t=rgk.uniform(.025,.05);F.box(f'zk_g{c}',q,q+t,.05,.51,1.36-l,1.36,'xXyYz');q+=t+rgk.uniform(.012,.03)
def mannequin(F,x,y,c):
    F.lathe('zk_white',x,y,[(.13,0),(.13,.015),(.012,.02),(.012,.75)],14);F.lathe(f'zk_g{c%8}',x,y,[(.17,.62),(.15,.85),(.125,1.05),(.165,1.28),(.15,1.42),(.05,1.47)],14);F.lathe('zk_white',x,y,[(.045,1.46),(.05,1.54),(.085,1.62),(.08,1.72),(.001,1.79)],14)
    for s in(-1,1):F.tube(f'zk_g{c%8}',[(x+s*.17,y,1.40),(x+s*.23,y-.02,1.1),(x+s*.21,y-.08,.86)],.04,8)
def shoes(F,x0,x1,h=1.9):
    F.box('zk_wood',x0,x1,.0,.34,0,.12,'xXyZ');F.quad('zk_wood',(x0,.33,.12),(x1-x0,0,0),(0,0,h-.12),res=.12);n=6
    for i in range(n):
        z=.14+i*(h-.2)/n;F.box('zk_wood',x0,x1,.03,.33,z-.02,z,'yZz')
        for x in np.arange(x0+.09,x1-.12,.27):
            m=f'zk_g{rgk.integers(8)}' if rgk.random()<.7 else 'blackm'
            for s in(0,.10):F.prism(m,[(.06,z),(.29,z),(.29,z+.09),(.22,z+.085),(.14,z+.045),(.07,z+.035)],x+s,x+s+.075)
    for x in(x0,x1-.02):F.box('zk_wood',x,x+.02,0,.34,.1,h,'xXyZ')
def books(F,x0,x1,h=2.0,D=.30):
    F.quad('zk_wood',(x0,D-.01,0),(x1-x0,0,0),(0,0,h),res=.12)
    for x in(x0,x1-.025):F.box('zk_wood',x,x+.025,0,D,0,h,'xXyZ')
    for i in range(6):
        z=.1+i*(h-.1)/6;F.box('zk_wood',x0,x1,0,D,z-.02,z,'yZz');x=x0+.03
        while x<x1-.07:
            w=rgk.uniform(.014,.04);k=rgk.integers(1,5);hh=rgk.uniform(.17,.26);m=('goods',f'zk_g{rgk.integers(8)}','zk_white')[rgk.integers(3)];F.box(m,x,x+w*k,.05,.22,z,z+hh,'xXyZ',uv=PR.cell() if m=='goods' else None);x+=w*k+.002
def table(F,x,y,w=.7,d=.6,ch=2):
    F.box('zk_wood',x-w/2,x+w/2,y-d/2,y+d/2,.70,.74,'xXyYZz');F.lathe('zk_frame',x,y,[(.22,0),(.22,.02),(.03,.04),(.03,.70)],12)
    for s in(-1,1)[:ch]:
        cx=x+s*(w/2+.26);F.lathe('redm' if ch==1 else 'zk_dkwd',cx,y,[(.18,.42),(.18,.46),(.001,.465)],14);F.lathe('zk_frame',cx,y,[(.16,0),(.02,.03),(.02,.42)],10)
def counter(F,x0,x1,y,h=1.0,d=.55,m='zk_wood'):F.box(m,x0,x1,y,y+d,0,h,'xXyY',res=.12,uvm=1.6);F.box('zk_dkwd',x0-.03,x1+.03,y-.04,y+d+.03,h,h+.035,'xXyYZz')
def furnish(rm):
    k=rm['k'];kd=SHOPS[k][4];i=0
    for F,w,near in sorted(rm['W'],key=lambda v:-v[1]):
        if near and k in SEE:continue
        F=PR.Fr(B,F.p((0,-.02,0))[:2],F.p((0,-1,0))[:2]-F.p((0,0,0))[:2],rm['z']);dp=dict(cloth=.56,shoes=.36,books=.32).get(kd,.42);n=int((w-.1)/1.25)
        for j in range(n):
            x=(j-(n-1)/2)*1.25;G=PR.Fr(B,F.p((x,-dp,0))[:2],F.p((0,-1,0))[:2]-F.p((0,0,0))[:2],rm['z'])
            if not place(rm,G,-.60,.60,0,dp-.01,1.9):continue
            i+=1
            if kd=='cloth':
                rack(G,0,1.12);G.box('zk_wood',-.6,.6,.10,.5,1.72,1.75,'xXyzZ')
                for q in range(4):G.box(f'zk_g{rgk.integers(8)}',-.52+q*.27,-.29+q*.27,.14,.46,1.75,1.75+rgk.uniform(.06,.2),'xXyZ')
            elif kd=='shoes':shoes(G,-.6,.6)
            elif kd=='books':books(G,-.6,.6)
            elif kd=='glasses':
                G.box('zk_white',-.6,.6,.05,.41,0,.8,'xXyZ',res=.12);G.quad('zk_cove',(-.56,.38,.86),(1.12,0,0),(0,0,.9))
                for q in range(5):
                    z=.88+q*.18;G.box('kglasst',-.58,.58,.2,.38,z-.008,z,'yZz')
                    for x_ in np.arange(-.48,.5,.19):
                        for s in(-.032,.032):G.tube('blackm' if (q+i)%2 else 'zk_g7',[(x_+s+.026*np.cos(a),.24,z+.03+.02*np.sin(a)) for a in np.linspace(0,2*np.pi,9)],.003,4)
            elif kd=='bags':
                G.box('zk_wood',-.6,.6,.36,.41,0,2.1,'xXyZ',res=.12)
                for q in range(4):
                    z=.35+q*.45;G.box('zk_wood',-.58,.58,.05,.37,z-.025,z,'xXyzZ')
                    for x_ in(-.38,0,.38):c=rgk.integers(8);h=rgk.uniform(.18,.27);G.box(f'zk_g{c}',x_-.14,x_+.14,.12,.27,z,z+h,'xXyYZ');G.tube(f'zk_g{c}',[(x_-.07,.19,z+h),(x_-.05,.19,z+h+.08),(x_+.05,.19,z+h+.08),(x_+.07,.19,z+h)],.008,5)
            else:PR.shelf(B,G.p((0,0,0))[:2],-G.ey[:2],1.18,1.85,.40,5 if kd!='cosme' else 6,rm['z'],True,(2,4) if kd in('drug','cosme') else (4,),False)
    # 가운데: 매대와 계산대
    R=rm['R'];u0,t0,u1,t1=affine_transform(R,[UE[0],UE[1],UN[0],UN[1],-O0@UE,-O0@UN]).bounds;reg=False
    for uu in np.arange(u0+.9,u1-.6,.45):
        for tt in np.arange(t0+.9,t1-.6,.45):
            G=PR.Fr(B,W2(uu,tt),rm['fr'][0][0].ey[:2]*-1,rm['z'])
            if not reg and Point(G.p((0,.3,0))[:2]).distance(rm['D'][0])>2.6:
                if place(rm,G,-.8,.8,0,.6,1.0):
                    PP.place(B,'register',*G.p((0,.3,0))[:2],PP.facing(*-G.ey[:2]),rm['z'],False);reg=True;continue
            if not place(rm,G,-.6,.6,0,.66,.95):continue
            if kd=='cloth' and rgk.random()<.7:rack(G,0,1.15)
            elif kd in('shoes','bags','glasses','books','cloth'):
                counter(G,-.6,.6,0,.72,.64,'zk_white')
                for q in range(4):
                    for w_ in range(2):
                        if kd=='books':G.box('goods',-.55+q*.28,-.55+q*.28+.2,.06+w_*.3,.06+w_*.3+.25,.755,.755+rgk.uniform(.05,.2),'xXyYZ',uv=PR.cell())
                        elif kd=='shoes':[G.prism(f'zk_g{(q+w_)%8}',[(.05+w_*.3,.76),(.29+w_*.3,.76),(.29+w_*.3,.85),(.15+w_*.3,.81),(.06+w_*.3,.795)],-.5+q*.28+s,-.5+q*.28+s+.075) for s in(0,.1)]
                        else:G.box(f'zk_g{rgk.integers(8)}',-.54+q*.28,-.32+q*.28,.06+w_*.3,.06+w_*.3+.24,.755,.755+rgk.uniform(.04,.16),'xXyYZ')
            else:
                for s in(0,1):
                    g=PR.Fr(B,G.p((0,.66*s,0))[:2],G.ey[:2]*(1 if s else -1),rm['z']);PR.shelf(B,g.o[:2],-g.ey[:2],1.18,1.3,.32,4,rm['z'],True,(),False)
def dine(rm,bar=True):
    """닫힌 음식점 안: 식탁, 조리대, 매단 등. 유리 너머로만 보인다"""
    F,L,_=rm['fr'][0];zl=rm['z']-F.o[2];z=rm['z'];G=PR.Fr(B,F.o[:2],-F.ey[:2],z);R=rm['R'].buffer(-.25)
    for x in np.arange(-L/2+.95,L/2-.8,1.75):
        for y in(1.0,2.35):
            if R.contains(Point(G.p((x,y,0))[:2])):
                table(G,x,y);c=G.p((x,y,0));G.tube('blackm',[(x,y,1.95),(x,y,2.7)],.006,4);G.lathe('zk_glow',x,y,[(.02,1.95),(.10,1.88),(.12,1.78),(.08,1.70),(.001,1.68)],12);bowl(G,x-.15,y,.74,1.3,int(x*3)%4)
    y=3.35
    if bar:
        xs=[x for x in np.arange(-L/2,L/2,.2) if R.contains(Point(G.p((x,y+.5,0))[:2]))]
        if xs:
            counter(G,min(xs),max(xs),y,1.05);G.quad('zk_lit',(min(xs)+.1,y+.66,1.75),(min(2.4,max(xs)-min(xs)-.2),0,0),(0,0,.62),uv=AK[f'food{KEYS.index(rm["k"])%3}'],sub=(4,2))
            for x in np.arange(min(xs)+.2,max(xs)-.1,.32):G.lathe('zk_white',x,y+.2,[(.05,1.085),(.09,1.13)],10);[G.tube('zk_g7',[(x,y+.35,1.085),(x,y+.35,1.2)],.03,8)]
def noren(F,x0,x1,z,m='zk_noren',h=.48,n=4):
    F.tube('zk_wood',[(x0-.08,-.10,z),(x1+.08,-.10,z)],.016,8);w=(x1-x0)/n
    for i in range(n):
        for s in(0,1):F.quad(m,(x0+w*i+.012 if not s else x0+w*(i+1)-.012,-.10,z-h),((w-.024)*(1-2*s),0,0),(0,0,h))
SEE={'e1','w4','w2'}                                                      # 유리창 너머로 안이 보여 앞벽 안쪽을 낮춘 가게
S0=dict(
 w1d=('w1',[('T',.9),('O',3.2),('T',2.07)],dict(sign=True,hangx=.42)),w1=('w1',[('O',4.1),('T',.72)],dict()),
 w2=('w2',[('T',1.1),('O',3.9),('A',1.05),('T',3.5),('K',.95)],dict(hangx=.12)),
 w3=('w3',[('O',7.1),('T',1.3)],dict(hangx=.45)),w4=('w4',[('O',5.6),('T',2.1),('G',1.9)],dict(sw='O',hangx=.20)),
 w5=('w5',[('T',1.),('O',5.2),('T',2.3)],dict(hangx=.34)),w6=('w6',[('F',3.4),('D',1.),('T',1.5),('G',2.8)],dict(sw='F',hangx=.10)),w7=('w7',[('G',2.6),('T',1.2),('D',1.),('F',3.9)],dict(sw='F',hangx=-.12)),
 w8=('w8',[('G',2.4),('T',1.6),('F',3.6),('D',1.),('T',2.),('G',2.1)],dict(sw='F',hangx=.12)),
 w9=('w9',[('F',2.2),('D',1.),('F',2.6)],dict(hangx=-.49)),w10=('w10',[('T',.9),('S',1.5),('D',1.),('T',.7),('F',2.2)],dict(hangx=-.40)),w11=('w11',[('S',1.3),('D',.95),('F',1.6)],dict(hangx=.0)),w12=('w12',[('T',1.),('S',1.7),('D',1.),('F',2.6),('T',1.2)],dict(hangx=.36)),w13=('w13',[('T',.5),('D',1.),('F',3.4),('T',.7),('S',1.6)],dict(hangx=-.2)),
 e1=('e1',[('O',6.7),('T',2.2),('G',1.9),('T',2.64)],dict(sw='O',hangx=.045)),e1d=('e1',[('T',.8),('O',6.3),('T',2.17)],dict()),
 e2=('e2',[('O',6.6),('T',1.2)],dict(hangx=.43)),e3=('e3',[('T',.9),('O',4.4),('T',3.5)],dict(hangx=.12)),e5=('e5',[('T',.7),('O',4.6),('T',2.1)],dict(hangx=.22)),
 e6=('e6',[('S',1.2),('D',1.1),('F',2.2)],dict(hangx=-.48)),e7=('e7',[('T',.6),('S',1.2),('D',1.1),('T',1.1)],dict(hangx=.27)),e8=('e8',[('F',1.2),('D',1.),('S',1.7)],dict(hangx=-.48)),e9=('e9',[('T',.8),('S',1.5),('D',1.),('F',2.4),('T',1.1)],dict(hangx=.34)),e10=('e10',[('T',2.),('L',5.4),('T',1.2)],dict(hangx=-.27)))
FSEG={};FO={};FA={}
for n_,(k,sg_,kw) in S0.items():
    F,L,op=front(k,*FR[n_],sg_,**kw);FO.setdefault(k,[]).append((F,L,op));FSEG.setdefault(k,[]).append((n_,sg_));FA[n_]=(F,L)
AT=dict(w1=(-162,-81.5),w2=(-164,-74),w3=(-165,-65),w4=(-163.5,-54),w5=(-165,-40),w6=(-168,-31.5),w7=(-168,-23),w8=(-168.5,-12),w9=(-171,8),w10=(-172,14),w11=(-172,19),w12=(-173,25),w13=(-174,33),e1=(-151,-67),e2=(-151,-55.3),e3=(-152,-47),e5=(-160,6),e6=(-160,12),e7=(-160,16),e8=(-160,20),e9=(-160,26),e10=(-162,34.5))
STY=dict(w1='warm',w2='shop',w3='warm',w4='pale',w5='pale',e1='warm',e2='pale',e3='shop',e5='warm',w6='shop',w7='wood',w8='wood',w9='dark',e8='shop',e6='wood')
OPENS=[k for k in FO if any(op for _,_,op in FO[k])]
for k in FO:
    if k=='e10':continue
    walk=k in OPENS;zz=FO[k][0][0].o[2];rm=room(k,AT[k],FO[k],5.6 if walk else 4.3,walk,zz,STY.get(k,'warm'));ROOMS.append(rm)
    if walk:furnish(rm)
    elif k in('w6','w7','w8'):
        F,L,_=FO[k][0];G=PR.Fr(B,F.o[:2],-F.ey[:2],zz)
        for x in np.arange(-L/2+.8,L/2-.6,1.35):
            if not rm['R'].contains(Point(G.p((x,2.0,0))[:2])):continue
            if k=='w6':mannequin(G,x,.62,int(x*5)%8);g=PR.Fr(B,G.p((x,2.0,0))[:2],-G.ey[:2],zz);rack(g,0,1.15)
            elif k=='w7':
                g=PR.Fr(B,G.p((x,3.7,0))[:2],-G.ey[:2],zz);books(g,-.62,.62,2.1);g=PR.Fr(B,G.p((x,1.1,0))[:2],-G.ey[:2],zz);counter(g,-.5,.5,0,.72,.6);[g.box('goods',-.45+q*.24,-.25+q*.24,.05+w_*.28,.28+w_*.28,.755,.8+rgk.uniform(0,.15),'xXyYZ',uv=PR.cell()) for q in range(4) for w_ in range(2)]
            else:
                for yy in(.55,2.6):
                    g=PR.Fr(B,G.p((x,yy,0))[:2],-G.ey[:2],zz);counter(g,-.5,.5,0,.7 if yy<1 else 1.1,.4)
                    for x_ in(-.3,.12):c=rgk.integers(8);h=.24;zb=.735 if yy<1 else 1.135;g.box(f'zk_g{c}',x_-.15,x_+.15,.12,.28,zb,zb+h,'xXyYZ');g.tube(f'zk_g{c}',[(x_-.07,.2,zb+h),(x_-.05,.2,zb+h+.09),(x_+.05,.2,zb+h+.09),(x_+.07,.2,zb+h)],.009,5)
    else:dine(rm)
for n_ in('w10','w11','e6','e7','e9'):                                    # 음식점 문의 천
    F,L=FA[n_];x=-L/2;tot=sum(w for _,w in S0[n_][1])
    for c,w in S0[n_][1]:
        w=w*L/tot
        if c=='D':noren(F,x+.02,x+w-.02,2.10,'zk_noren' if n_ in('e6','e9') else 'zk_g6' if n_=='w11' else 'zk_c_'+n_)
        x+=w
F,L=FA['w4'];G=PR.Fr(B,F.p((L/2-1.0,.65,0))[:2],-F.ey[:2],F.o[2])
F,L=FA['e1']                                                              # 살창 유리 너머 마네킹
for i,x in enumerate((1.75,2.35,2.95)):mannequin(F,x,.62,(6,0,5)[i])
