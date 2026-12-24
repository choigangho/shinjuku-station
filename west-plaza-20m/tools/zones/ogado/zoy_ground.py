# 골목 바닥의 촘촘한 빛 그림과, 골목 쪽 둑 벽·골함석 울타리. zone.py에서 exec로 읽는다
DG=(-124.17,-104.17,-68.17,331.83,431.83);DR=.055                             # 골목 둘레만 5.5cm 간격(나머지 땅은 25cm). 칸은 땅 높이 격자(4m)에 맞춤
def dense_chart(x0,x1):
    y0,y1=DG[3:];w,h=int((y1-y0)/DR)+1,int((x1-x0)/DR)+1;Y,X=np.meshgrid(np.linspace(y0,y1,w),np.linspace(x0,x1,h));e=.3;gx=(Fz(X+e,Y)-Fz(X-e,Y))/2/e;gy=(Fz(X,Y+e)-Fz(X,Y-e))/2/e;n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return B.chart(np.stack([X,Y,Fz(X,Y)+.012],-1),n)
DCH=[(a,b,dense_chart(a,b)) for a,b in((DG[0],DG[1]),(DG[1],DG[2]))]
FINE=((-134,-98,324,354),(-146,-90,416,460))                                  # 땅이 비틀린 칸에서 흰 줄이 아스팔트에 묻히지 않게
def ground(mat,poly,uvm,dz=0.,col=False,rot=0.):
    """땅 높이를 따라가는 바닥. 골목 둘레는 촘촘한 빛 그림을 씀"""
    c,s=np.cos(rot),np.sin(rot);x0,y0,x1,y1=GB
    for p in polys(poly.intersection(box(*GB))):
        a,b,e,d=p.bounds
        for i in range(int(np.floor((a+.17)/4)),int(np.ceil((e+.17)/4))):
            for j in range(int(np.floor((b+.17)/4)),int(np.ceil((d+.17)/4))):
                X0,Y0=i*4-.17,j*4-.17;D_=next((q for q in DCH if q[0]-.01<X0 and X0+4<q[1]+.01 and DG[3]-.01<Y0 and Y0+4<DG[4]+.01),None)
                m=4 if mat in('zg_asph','zg_line') and any(u0<=X0<u1 and v0<=Y0<v1 for u0,u1,v0,v1 in FINE) else 1      # 건널목 둘레의 찻길은 1m로 더 나눔
                for q in (q for k in range(m*m) for q in polys(p.intersection(box(X0+k%m*4/m,Y0+k//m*4/m,X0+(k%m+1)*4/m,Y0+(k//m+1)*4/m)))):
                    v,f=tri(orient(q));V=np.c_[v,Fz(v[:,0],v[:,1])+dz];LM=B.cuv(D_[2],(v[:,1]-DG[3])/(DG[4]-DG[3]),(v[:,0]-D_[0])/(D_[1]-D_[0])) if D_ else B.cuv(GCH,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0));B.addfix(mat,V,np.tile([0,0,1.],(len(V),1)),np.c_[(v[:,0]*c+v[:,1]*s)/uvm,-(v[:,1]*c-v[:,0]*s)/uvm],f,LM,col)
def bankgap(a,b):
    """보행 굴 입구가 있는 구간(벽을 따라 u0, u1)"""
    l=np.hypot(*(b-a));x=LineString([a,b]).intersection(LineString([(-90,TY(-90)),(20,TY(20))]))
    if x.is_empty or abs(x.x+64.2)>6:return None
    u=np.hypot(x.x-a[0],x.y-a[1]);return max(0,u-1.25),min(l,u+1.25)
# ---------- 동쪽 둑 벽. 남쪽은 볼트로 조인 흰 철판과 기둥(사이로 어두운 틈), 북쪽은 물때 흐른 모르타르 위에 철판과 골함석. 높이는 사진의 각도로 계산(눈높이 1.6m로 봄), 갈리는 자리와 판 너비는 추정
EMB='zoy_emb';YS_,YR_,YN_=340.5,348.0,379.                                     # 남쪽 끝, 골판 구간 끝, 북쪽 모르타르가 시작하는 y
def ekind(y):return 'N' if y<YS_ or y>=YN_ else 'R' if y<YR_ else 'S'
def etop(y):return 6.25 if ekind(y)=='N' else round((float(np.interp(y,[340,355,372,385],[4.05,3.55,2.85,2.35]))+3.42)*4)/4
def equad(F,u0,u1,Z,V,o=(0,0,0,0),s=None,res=.05):
    """Z, V는 (왼쪽 아래, 오른쪽 아래, 오른쪽 위, 왼쪽 위)의 높이와 그림 세로 자리(m)"""
    if u1-u0<.01:return
    s=u0 if s is None else s;U=(s,s+u1-u0,s+u1-u0,s);P4(EMB,[F.p(u,q,z) for u,q,z in zip((u0,u1,u1,u0),o,Z)],res,uv=[(a/6.4,b/6.4) for a,b in zip(U,V)])
def ebox(F,u0,u1,o0,o1,z0,z1,f='flrt',s=1.,v=.30):
    """칠한 쇠: 철판 그림의 고른 자리를 입힌 상자"""
    h=min(z1-z0,.62);q=lambda P,a,b:P4(EMB,P,.05,uv=[(s/6.4,(v+b)/6.4),((s+a)/6.4,(v+b)/6.4),((s+a)/6.4,v/6.4),(s/6.4,v/6.4)])
    for a,b in seg((z0,0),(z1,0),.62):
        a,b=a[0],b[0]
        if 'f' in f:q([F.p(u0,o1,a),F.p(u1,o1,a),F.p(u1,o1,b),F.p(u0,o1,b)],u1-u0,b-a)
        if 'l' in f:q([F.p(u0,o0,a),F.p(u0,o1,a),F.p(u0,o1,b),F.p(u0,o0,b)],o1-o0,b-a)
        if 'r' in f:q([F.p(u1,o1,a),F.p(u1,o0,a),F.p(u1,o0,b),F.p(u1,o1,b)],o1-o0,b-a)
    if 't' in f:q([F.p(u0,o1,z1),F.p(u1,o1,z1),F.p(u1,o0,z1),F.p(u0,o0,z1)],u1-u0,o1-o0)
def ebolt(F,u,o,z,r=.017):rev(Loc(F.p(u,o,z),(*F.d,0),(0,0,1.),(*F.n,0)),[(r*1.5,0),(r*1.5,.003),(r,.0035),(r,.014),(r*.6,.017),(.001,.017)],('ntt','rust','crm')[int(u*37+z*91)%3],6)
def ecol(F,u,z0,z1,w=.19,o=.13,k=0):
    """ㄷ자 쇠기둥: 바깥 날개, 가운데 배, 두 줄 볼트"""
    ebox(F,u-w/2,u+w/2,o-.045,o,z0,z1,'flrt',1.+k*.37,.28);ebox(F,u-w/2+.03,u+w/2-.03,-.02,o-.045,z0,z1,'lr',3.1,.3)
    for z in np.arange(z0+.22,z1-.08,.40):
        for x in(-.05,.05):ebolt(F,u+x,o,z)
def eribs(F,u0,u1,z0,z1,o=.085,back=True):
    """실제로 골이 진 골함석"""
    n=max(2,int((u1-u0)/.08*8));u=np.linspace(u0,u1,n+1);S_=shift(F);ph=(u+S_)/.08*2*np.pi;q=o+.014*np.sin(ph);dn=.014*2*np.pi/.08*np.cos(ph);N=np.stack([F.n[0]-F.d[0]*dn,F.n[1]-F.d[1]*dn,0*u],-1);N/=np.linalg.norm(N,axis=1,keepdims=True)
    V=[np.c_[F.a[0]+F.d[0]*u+F.n[0]*q,F.a[1]+F.d[1]*u+F.n[1]*q,np.full_like(u,z)] for z in(z0,z1)];U=[np.c_[(u+S_)/3.2,np.full_like(u,-z/3.2)] for z in(z0,z1)];w=n+1;T=[f for k in range(n) for f in([k,k+1,k+w+1],[k,k+w+1,k+w])]
    L_=u1-u0;h,wc=max(4,int((z1-z0)/.05)),max(2,int(L_/.05)+1);X,Y=np.meshgrid(np.linspace(u0+.004,u1-.004,wc),np.linspace(z0+.02,z1-.02,h));ch=B.chart(np.stack([F.a[0]+F.d[0]*X+F.n[0]*(o+.03),F.a[1]+F.d[1]*X+F.n[1]*(o+.03),Y],-1),np.broadcast_to(np.r_[F.n,0],(h,wc,3)));LM=np.concatenate([B.cuv(ch,(u-u0)/L_,np.full_like(u,k)) for k in(0,1)]);B.addfix('zoy_tin',np.concatenate(V),np.tile(N,(2,1)),np.concatenate(U),T,LM)
    if back:G=Face(F.b,F.a);G.q('zoy_tin',G.L-u1,G.L-u0,z0,z1,-o+.03,uvm=1.6)
def eastwall(P,zdoor):
    P=[np.array(q,float) for q in P[::-1]];S_=0.;ge=np.random.default_rng(77)
    for a,b in zip(P,P[1:]):
        F=Face(a,b);w=bankgap(a,b);cu=[0.,F.L]                                 # 굴 입구와 갈래가 바뀌는 자리에서 자름
        if w:cu+=list(w)
        for y in(YS_,YR_,YN_):
            u=(y-a[1])/(F.d[1] or 1e-9)
            if .05<u<F.L-.05:cu.append(u)
        cu=sorted(cu);M_=[]
        for u0,u1 in zip(cu,cu[1:]):
            if u1-u0<.02:continue
            n=max(1,round((u1-u0)/1.6));M_+=[(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n) for i in range(n)]
        for m,(u0,u1) in enumerate(M_):
            c=F.p((u0+u1)/2,0,0);y=c[1];k=ekind(y);g0,g1=[float(Fz(*F.p(u,.1,0)[:2])) for u in(u0,u1)];g=(g0+g1)/2;T=etop(y);door=w and w[0]-.01<(u0+u1)/2<w[1]+.01;e0,e1=[ge.normal(0,.022) for _ in 'ab'];i=int(ge.integers(4))
            G=Face(F.b,F.a);G.q('zg_white',F.L-u1,F.L-u0,TOP-.05,T,-.0 if k=='N' else .03,uvm=1.6) if k!='N' else None      # 선로 쪽에서 보이는 뒷면
            if k=='N':
                zp=TOP-1.10;z=[zdoor]*2 if door else [g0-.4,g1-.4];zb=zp if door else min(zp-.35,round((g+1.0)*2.5)/2.5);t=S_+u0
                equad(F,u0,u1,(zp,zp,TOP,TOP),(4.29,4.29,3.41,3.41),(.028,)*4,t);P4(EMB,[F.p(u0,0,zp),F.p(u1,0,zp),F.p(u1,.028,zp),F.p(u0,.028,zp)][::-1],None,uv=(.1,.688,.2,.69))
                if door:equad(F,u0,u1,(*z,zp,zp),(4.33+zp-zdoor,)*2+(4.33,)*2,s=t)
                else:equad(F,u0,u1,(zb,zb,zp,zp),(4.31+min(1.22,zp-zb),)*2+(4.31,)*2,s=t);equad(F,u0,u1,(*z,zb,zb),(6.395,6.395,6.40-min(.85,zb-g1),6.40-min(.85,zb-g0)),(.0,)*4,t)
                ebox(F,u0,u1,.0,.052,zp-.035,zp+.012,'ft',t,.6);ebox(F,u0,u1,.0,.105,TOP-.06,TOP-.01,'fbt',t,.6);eribs(F,u0,u1,TOP-.02,T)
                for v in np.arange(u0+.1,u1,.8):ebolt(F,v,.098,TOP+.9,.011);ebolt(F,v+.03,.098,TOP+.2,.011)
                L=loc(F,0,0,0);cube(L,'gry',u0,u1,.05,.125,T-.01,T+.03,.006)
                continue
            zb=round((g+(1.55 if k=='R' else 1.25))*8)/8+ge.normal(0,.012);v_=lambda z,q:max(1.82,3.35-(z-q));t=S_+u0
            equad(F,u0,u1,(g0-.35,g1-.35,zb,zb),(3.39,3.39,v_(zb,g1),v_(zb,g0)),s=t);L=loc(F,0,0,0)
            if k=='R':ebox(F,u0,u1,.0,.10,zb-.05,zb+.02,'ftlr',t,.6);eribs(F,u0,u1,zb+.02,T-.02);cube(L,'gry',u0,u1,.05,.125,T-.03,T+.01,.006);continue
            z1=zb+.36;z2=z1+.80;P4(AT,[F.p(u0,-.55,zb),F.p(u1,-.55,zb),F.p(u1,-.55,z1+.1),F.p(u0,-.55,z1+.1)],None,uv=np.tile(uc('tar'),(4,1)));P4(EMB,[F.p(u0,0,zb),F.p(u1,0,zb),F.p(u1,-.55,zb),F.p(u0,-.55,zb)],.06,uv=[(t/6.4,.97),((t+1.6)/6.4,.97),((t+1.6)/6.4,.99),(t/6.4,.99)]);P4(AT,[F.p(u0,-.55,z1+.1),F.p(u1,-.55,z1+.1),F.p(u1,0,z1),F.p(u0,0,z1)],None,uv=np.tile(uc('tar'),(4,1)))
            for u,s in((u0,1),(u1,-1)):Q=[(0,zb-.1),(-.55,zb-.1),(-.55,z1+.12),(0,z1+.12)];Q=Q if s>0 else [Q[1],Q[0],Q[3],Q[2]];P4(AT,[F.p(u,o,z) for o,z in Q],None,uv=np.tile(uc('tar'),(4,1)))
            for q in range(int(ge.integers(1,4))):                              # 틈 안에 쌓인 것: 상자, 널, 비닐
                v=ge.uniform(u0+.2,u1-.45);h=ge.uniform(.08,.27);cube(loc(F,v,-ge.uniform(.12,.3),zb,ge.normal(0,.25)),('gry','brn','ntt','dgry','lblu')[int(ge.integers(5))],-.16,ge.uniform(.12,.34),-.12,.1,0,h,.012)
            s=.25+1.6*i;W_=u1-u0;equad(F,u0,u1,(z1+e0,z1+e1,z2+e1*.6,z2+e0*.6),(1.79,1.79,.96,.96),(.030,.030,.012,.012),s+.3);j=(i+2)%4;s=.25+1.6*j;zu=z2+.045;equad(F,u0,u1,(zu-e1*.5,zu-e0*.5,T,T),(.945,.945,.945-min(.93,T-zu),.945-min(.93,T-zu)),(.055,)*4,s)
            P4(AT,[F.p(u0,.004,z2-.05),F.p(u1,.004,z2-.05),F.p(u1,.004,zu+.05),F.p(u0,.004,zu+.05)],None,uv=np.tile(uc('tar'),(4,1)));ebox(F,u0,u1,-.02,.058,T-.01,T+.012,'ft',s,.4)
            wide=(m+int(a[1]))%2==0;zc=g0-.2 if wide else zb-ge.uniform(.35,.75);ecol(F,u0+(.02 if m else .11),zc,T+(.07 if wide else -.62),.20 if wide else .12,.15 if wide else .095,m)
            if m==len(M_)-1 or ekind(F.p(M_[m+1][0]+.3,0,0)[1])!='S':ecol(F,u1-.11,g1-.2,T+.05,.20,.15,m+3)
            for h,r,q in((.10,.055,'blk'),(.24,.02,'gry')):pipe([F.p(u,-.06,T+h+.015*np.sin((t+u-u0)*1.3)) for u in np.linspace(u0,u1,3)],r,8,q)
        S_+=F.L
def eshelf(P):
    """벽 밑의 턱: 남쪽은 젖은 검은 한 단, 북쪽은 콘크리트 두 단"""
    Q=LineString(P);n=int(Q.length/.8);D_=[Q.length*i/n for i in range(n+1)]
    for t0,t1 in zip(D_,D_[1:]):
        (p,e,nn),(q,_,n2)=along(t0,0.),along(t1-1e-3,0.);y=(p[1]+q[1])/2
        if y<341.5 or abs(y-TY(p[0]))<2.4:continue
        N_=y>=YN_;z=lambda v,h:(*v,float(Fz(*v))+h);st=((0.,.60,.13),) if not N_ else((0.,.66,.24),(.66,.92,.10))
        for o0,o1,h in st:
            m=EMB if N_ else 'zoy_asp';U=[(t0/2,0),(t1/2,0)];a,b,c,d=p+nn*o1,q+n2*o1,q+n2*o0,p+nn*o0;g=lambda v:float(Fz(*(v)));T_=[(*a,g(a)+h),(*b,g(b)+h),(*c,g(b)+h),(*d,g(a)+h)];S__=[(*a,g(a)-.05),(*b,g(b)-.05),(*b,g(b)+h),(*a,g(a)+h)]
            f=lambda R_:R_ if np.cross(np.subtract(R_[1],R_[0]),np.subtract(R_[2],R_[1]))@np.r_[nn,1.]>0 else [R_[1],R_[0],R_[3],R_[2]]
            u=lambda va,vb:[(t0/6.4,.36+va/6.4),(t1/6.4,.36+va/6.4),(t1/6.4,.36+vb/6.4),(t0/6.4,.36+vb/6.4)] if N_ else [(t0/3,va/3),(t1/3,va/3),(t1/3,vb/3),(t0/3,vb/3)]
            P4(m,f(T_),.05,uv=u(o0,o1));P4(m,f(S__),.05,uv=u(.95+h,.95) if N_ else u(h,0))
