# 철길 밑 큰 굴다리의 다리, 벽, 기둥, 보도와 좁은 보행 굴. zone.py에서 exec로 읽는다(zna_face.py 다음)
# 들보의 방향과 벽의 자리는 zog_plan.py 그대로. 들보 사이의 골판과 덮개, 받침, 관, 등의 모양과 간격은 거리 사진을 보고 어림한 것(추정)
from zn6_atlas import K6,AR6
globals().update(K6V)
r6=np.random.default_rng(606);G6='zn6_gir'
def q6(m,F,u0,u1,o,z0,z1,res=None,uv=None,sub=None):P4(m,[F.p(u0,o,z0),F.p(u1,o,z0),F.p(u1,o,z1),F.p(u0,o,z1)],res,uv=uv,sub=sub)
def at6(F,k,u0,u1,o,z0,z1=None,lit=False,sub=None):
    """그림 한 칸을 벽에"""
    z1=z0+(u1-u0)/AR6(k) if z1 is None else z1;q6('zn6_lit' if lit else 'zn6_at',F,u0,u1,o,z0,z1,uv=K6[k],sub=sub or (max(1,int(u1-u0)),max(1,int(z1-z0))));return z1
def bd6(F,k,u,w,z,o=.05,h=None,lit=False,edge='lgry',back=0.):
    h=h or w/AR6(k);fbx(F,edge,u-w/2-.02,u+w/2+.02,back,o,z-.02,z+h+.02,'flrtb');at6(F,k,u-w/2,u+w/2,o+.004,z,z+h,lit);return h
def wall6(P,row,ztop,u0=0.,gz=None,res=.22):
    """낙서 벽: 그림 한 줄(44.5m x 4.25m)을 벽을 따라 한 번만 씀"""
    L=u0;gz=gz or Fz
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),3.):
            l=np.hypot(*(q-p));zp,zq=float(gz(*p)),float(gz(*q));v=lambda zz,g:(row*600+np.clip(4.25-(zz-g)-.02,.01,4.33)*138)/3072.;U=lambda s:(s%44.4)*138/6144.
            P4('zn6_wal',[(*p,zp-.28),(*q,zq-.28),(*q,ztop),(*p,ztop)],res,uv=[(U(L),v(zp-.0,zp)),(U(L+l) or 1,v(zq-.0,zq)),(U(L+l) or 1,v(ztop,zq)),(U(L),v(ztop,zp))]);L+=l
    return L
ZW=3.24                                                                         # 벽 윗면(받침이 놓이는 턱)의 높이. 추정
def fixtures(F,gz,s0,lamps=True,o0=0.):
    """벽에 붙은 관, 상자, 투광등, 물 내림관"""
    for z,r,k in((ZW-.16,.034,'gry'),(ZW-.27,.022,'lgry')):
        U=np.linspace(.2,F.L-.2,max(2,int(F.L/1.5)+1));pipe([F.p(u,o0+.05,z+.006*sin(u*3)) for u in U],r,7,k);[fbx(F,'dgry',u-.02,u+.02,o0,o0+.05+r,z-r-.008,z+r+.008,'flr') for u in U]
    for i,u in enumerate(np.arange(s0,F.L-.8,7.3)):
        g=float(gz(*F.p(u,.2,0)[:2]))
        if lamps:
            L=loc(F,u,o0+.42,ZW-.10);pipe([F.p(u,o0,ZW-.10),F.p(u,o0+.24,ZW-.04),F.p(u,o0+.42,ZW-.05)],.018,6,'gry');M_=L.tip(-.95);cube(M_,'lgry',-.17,.17,-.05,.06,-.13,.13,.015);cube(M_,'wht',-.15,.15,.06,.068,-.11,.11,0,f='Y',mat=LIT);LAMPS.append((*F.p(u,o0+.75,0)[:2],ZW-.35,8))
        if i%2==0:cube(loc(F,u+1.1,o0,ZW-.42),'gry',-.13,.13,0,.12,0,.34,.01);pipe([F.p(u+1.1,o0+.05,ZW-.42),F.p(u+1.1,o0+.05,ZW-.95)],.014,6,'gry')
        if i%3==1:pipe([F.p(u+3.,o0+.07,ZW-.02),F.p(u+3.,o0+.07,g+.12),F.p(u+3.,o0+.22,g+.03)],.055,8,'gry');[fbx(F,'dgry',u+2.92,u+3.08,o0,o0+.13,z,z+.035,'flrtb') for z in(g+.7,g+1.9,g+3.0)]
def kerb6(P,S=None,h=.13,w=.32):
    """벽 밑의 낮은 콘크리트 턱(흙먼지가 쌓임)"""
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),4.):
            G=Face(p,q);z=[float(Fz(*G.p(u,w,0)[:2])) for u in(0,G.L)];A=lambda u,o,k:(*G.p(u,o,0)[:2],z[k]+h);C=lambda u,o,k:(*G.p(u,o,0)[:2],z[k]-.12);P4('zna_krb',[A(0,w,0),A(G.L,w,1),A(G.L,0,1),A(0,0,0)],.2,(3.6,3.6));P4('zna_krb',[C(0,w,0),C(G.L,w,1),A(G.L,w,1),A(0,w,0)],.2,(3.6,3.6))
# ---------- 가운데와 북쪽의 기둥벽, 북쪽 끝 벽
def pier6(P,rows):
    c=np.array(orient(P).exterior.coords);j=0
    for a,b in zip(c,c[1:]):
        L=np.hypot(*(b-a))
        if L>12:wall6([a,b],rows[j%2],ZW);F=Face(a,b);fixtures(F,Fz,2.6+j*1.9);kerb6([a,b]);bd6(F,('dmg','cam')[j%2],F.L*.5,.55,ZW-1.05,.02) if 1 else None;j+=1
        else:wall6([a,b],rows[0],ZW,43.)
    sheet('zg_conc',P,ZW,2.,False,.5);Q=P.buffer(-.28,join_style=2);[prism('zg_conc',q,ZW,ZW+.10,None,.5,2.) for q in polys(Q)];obs(P.buffer(.1,join_style=2))
pier6(MP,(0,1));pier6(NP,(2,3))
NWa,NWb=(-91.2,NB(-91.2)),(-50.2,NB(-50.2));FNW=Face(NWa,NWb);FNW=FNW if FNW.n[1]<0 else Face(NWb,NWa);wall6([FNW.a,FNW.b],4,ZW);fixtures(FNW,Fz,3.);kerb6([FNW.a,FNW.b]);bd6(FNW,'dmg',FNW.L*.42,.6,ZW-1.1,.02)
FM=Face(CW,CE);FM=FM if FM.n@E2>0 else Face(CE,CW)
for F in(FNW,FM):                                                                # 받침 턱과 그 뒤의 어두운 벽
    P4('zg_conc',[F.p(0,0,ZW),F.p(F.L,0,ZW),F.p(F.L,-.75,ZW),F.p(0,-.75,ZW)],.4,(2.,2.),sub=(12,1));P4('zna_con',[F.p(0,-.75,ZW),F.p(F.L,-.75,ZW),F.p(F.L,-.75,4.55),F.p(0,-.75,4.55)],.4,(3.6,3.6),sub=(12,1))
def shoe(p,d,k):
    """들보 밑의 무쇠 받침: 판, 굽은 받침, 갈비"""
    L=Loc((*p,ZW),(d[1],-d[0],0),(d[0],d[1],0));cube(L,'dbrn',-.30,.30,-.24,.24,0,.05,.006,f='xXyYZ');cube(L,'rust',-.20,.20,-.15,.15,.05,.14,.01,f='xXyY');cube(L,'brn' if k%3 else 'rust',-.26,.26,-.20,.20,.14,.24,.012,f='xXyYz');cube(L,'dbrn',-.24,.24,-.26,.26,.24,3.55-ZW,0,f='xXyY')
    for x in(-.17,0,.17):
        for s in(1,-1):cube(L,'rust',x-.013,x+.013,*sorted((s*.15,s*.235)),.05,.145,0,f='xXyYZ')
# ---------- 들보: 배 부분, 리벳이 박힌 아래 날개, 세운 갈비, 엇갈린 버팀
WL,EL=LineString([CW,*[p for p in BW if 421<p[1]<464],(-91.2,NB(-91.2))]),LineString([CE,*[p for p in BE if 410<p[1]<466],(-50.,NB(-50.))]);NG=19;COV=lambda i:i in(1,2,6,7,8,12,13,17)
GL_=[[np.array(WL.interpolate(t,True).coords[0])*(1-f)+np.array(EL.interpolate(t,True).coords[0])*f for t in np.linspace(0,1,9)] for f in np.linspace(0,1,NG+1)]
sup=[LineString([CW,CE]),LineString([(-86.6,438.75),(-43.6,427.25)]),LineString([(-90.6,453.6),(-48.05,453.05)]),LineString([NWa,NWb])]
for i,P in enumerate(GL_):
    ed=i in(0,NG);zb=3.42 if ed else 3.55;zt=TOP+.55 if ed else 4.52;S_=0.
    for a,b in zip(P,P[1:]):
        F=Face(a,b);uv=lambda y0,y1:(S_/4,y0/2,(S_+F.L)/4,y1/2)
        for G,s in((F,1),(Face(b,a),-1)):
            if not ed and COV(i if s>0 else i-1):continue
            q6(G6,G,0,G.L,.02,zb+.03,zt,.5 if ed else .7,uv(0,min(1.5,zt-zb-.03)),(2,1))
            q6(G6,G,0,G.L,.24,zb,zb+.035,None,uv(1.52,1.56));P4(G6,[G.p(0,.24,zb+.035),G.p(G.L,.24,zb+.035),G.p(G.L,.02,zb+.035),G.p(0,.02,zb+.035)],None,uv=uv(1.55,1.70))
            for u in np.arange(.65,G.L,1.3 if ed else 1.9):fbx(G,'grnb',u-.012,u+.012,.02,.21,zb+.035,zt-(.03 if ed else .05),'flr')
        P4(G6,[F.p(0,-.24,zb),F.p(F.L,-.24,zb),F.p(F.L,.24,zb),F.p(0,.24,zb)],.4,uv=uv(1.51,1.99),sub=(2,1));S_+=F.L
    LG=LineString(P)
    for k,s in enumerate(sup):
        x=LG.intersection(s)
        if x.is_empty:continue
        p=np.array(x.coords[0] if x.geom_type=='Point' else x.centroid.coords[0]);d=np.array(P[4])-np.array(P[3]);d/=np.hypot(*d);off={0:.42,1:0,2:0,3:-.42}[k]
        for o in((-.62,.62) if k==1 else (off,)):shoe(p+d*o,d,i+k)
def bay6(i):
    """들보 사이 한 칸: 위의 골판이나, 아래를 덮은 잿빛 판"""
    A,C=GL_[i],GL_[i+1];w=.22
    for j in range(8):
        a,b,c,d=A[j],A[j+1],C[j+1],C[j];e=lambda p,q,t:p+(q-p)*t/np.hypot(*(q-p));Q=[e(a,d,w),e(b,c,w),e(c,b,w),e(d,a,w)];z=3.60 if COV(i) else 4.50;m='zn6_cvr' if COV(i) else 'zn6_sof';o=float(r6.random()) if j%3==0 else 0
        n=2 if COV(i) else 1
        for k in range(n):
            f=lambda p,q,t:p+(q-p)*t;q0,q1,q2,q3=f(Q[0],Q[1],k/n),f(Q[0],Q[1],(k+1)/n),f(Q[3],Q[2],(k+1)/n),f(Q[3],Q[2],k/n);zs=[z-(.035*r6.random() if COV(i) else 0) for _ in range(4)];um=3.6 if COV(i) else 2.4
            L=np.hypot(*(q1-q0));W_=np.hypot(*(q3-q0));s=(j*n+k)*L;V=[(*q3,zs[3]),(*q2,zs[2]),(*q1,zs[1]),(*q0,zs[0])];V=V if np.cross(np.r_[q2-q3,0],np.r_[q0-q3,0])[2]<0 else V[::-1];uv=[(W_/um,s/um),(W_/um,(s+L)/um),(0,(s+L)/um),(0,s/um)];P4(m,V,.45,uv=uv if V[0][:2]==tuple(q3) else uv[::-1],sub=(2,2))
        if not COV(i):                                                          # 엇갈린 버팀과 아래 가로대
            p,q=e(a,d,.03),e(d,a,.03)
            if j:pipe([(*p,3.66),(*q,4.42)],.028,4,'grnb');pipe([(*p,4.42),(*q,3.66)],.028,4,'grnb');pipe([(*p,3.64),(*q,3.64)],.032,4,'grnb')
        elif j%3==1:c_=(a+c)/2;L=Loc((*c_,3.585),(1,0,0),(0,1,0));rev(Loc((*c_,3.57),(1,0,0),(0,-1,0),(0,0,-1)),[(.20,-.03),(.20,.012),(.16,.02),(.001,.02)],'dgry',14)
for i in range(NG):bay6(i)
sheet('zg_conc',DECK,4.62,3.,True)                                              # 골판 위의 막음
DE=np.array(orient(DECK).exterior.coords);ring('zg_conc',DECK,4.54,TOP-.02,res=.6,uvm=2.)
# 바깥 들보: 위 날개, 걸어 둔 점검 발판과 난간, 삼각 받침
for i,s0 in((0,-1),(NG,1)):
    P=GL_[i]
    for a,b in zip(P,P[1:]):
        G=Face(a,b);G=G if G.n[0]*s0>0 else Face(b,a);fbx(G,'grnb',0,G.L,-.04,.30,TOP+.55,TOP+.60,'flrtbk');q6(G6,G,0,G.L,.302,TOP+.50,TOP+.60,None,(0,.79,G.L/4,.84))
        for u in np.arange(.65,G.L,2.6):
            fbx(G,'grnb',u-.03,u+.03,.02,.62,TOP+.06,TOP+.12,'flrtb');pipe([G.p(u,.03,TOP-.55),G.p(u,.58,TOP+.07)],.025,4,'grnb');pipe([G.p(u,.58,TOP+.10),G.p(u,.58,TOP+1.28)],.026,6,'grn')
        fbx(G,'dgrn',0,G.L,.05,.62,TOP+.12,TOP+.145,'flrtb')
        for h,r in((1.26,.026),(.90,.018),(.54,.018)):pipe([G.p(0,.58,TOP+h),G.p(G.L,.58,TOP+h)],r,6,'grn')
        fbx(G,'grn',0,G.L,.595,.605,TOP+.14,TOP+.27,'fk')
for E_,ks in((WL,((.16,'rd2'),(.34,'rd3'),(.60,'rd2'),(.80,'rd3'))),(EL,((.18,'rd0'),(.38,'rd1'),(.60,'rd1'),(.82,'rd1')))):
    w=E_ is WL
    for t,k in ks:
        c=np.array(E_.interpolate(t,True).coords[0]);e=np.array(E_.interpolate(t+.02,True).coords[0])-c;e/=np.hypot(*e);G=Face(c-e*1.3,c+e*1.3);G=G if G.n[0]*(-1 if w else 1)>0 else Face(G.b,G.a);bd6(G,k,1.3,2.6,TOP+.30,.74,back=.68);[pipe([G.p(u,.62,TOP-.1),G.p(u,.66,TOP+1.65)],.03,6,'lgry') for u in(.4,2.2)]
    for t in(.10,.70):
        c=np.array(E_.interpolate(t,True).coords[0]);e=np.array(E_.interpolate(t+.02,True).coords[0])-c;e/=np.hypot(*e);G=Face(c-e*.5,c+e*.5);G=G if G.n[0]*(-1 if w else 1)>0 else Face(G.b,G.a);bd6(G,'trd',.5,1.5,TOP-.95,.27,back=.05);bd6(G,'hl',-1.1,.72,TOP-1.0,.27,back=.05)
# ---------- 줄무늬 기둥: 이가 나간 칠, 위의 머리와 쇠띠
def haz(x,y,r):
    z=float(Fz(x,y));B.lathe('zog_haz',x,y,[(r,z-.2),(r+.004,z+1.4),(r,3.0)],32,res=.2,uvm=2.2);L=Loc((x,y,0),(1,0,0),(0,1,0));B.lathe('zna_con',x,y,[(r-.02,3.0),(r+.16,3.10),(r+.16,3.36),(r+.02,3.44),(r+.02,3.60)],32,res=.3,uvm=3.6);rev(L,[(r+.015,3.0),(r+.035,3.02),(r+.035,3.10),(r+.015,3.12)],'gry',28);rev(L,[(r+.10,z-.15),(r+.10,z+.10),(r+.0,z+.16)],'con',28);obs(Point(x,y).buffer(r+.05,quad_segs=4))
haz(-87.2,438.75,1.75);haz(-91.0,453.6,.95);haz(-43.0,427.1,.95);haz(-47.4,452.,1.5)
# ---------- 남쪽 보도: 벽화가 걸린 안벽, 물결 띠, 난간벽, 등 상자
F=FM;L_=0.
H_=lambda u:float(zw(*F.p(u,.1,0)[:2]))
for p,q in seg((0,0),(F.L,0),3.):
    a,b=p[0],q[0];P4('zna_pan',[F.p(a,0,H_(a)-.3),F.p(b,0,H_(b)-.3),F.p(b,0,ZW),F.p(a,0,ZW)],.18,uv=[(a/4.8,-(H_(a)-.3)/4.8),(b/4.8,-(H_(b)-.3)/4.8),(b/4.8,-ZW/4.8),(a/4.8,-ZW/4.8)])
def band(o,h0,h1,k,w,am=.10):
    U=np.linspace(0,F.L,int(F.L/.35)+1);V=[];
    for u in U:x=F.p(u,o,0);z=H_(u);e=am*sin(u*w);V+=[(x[0],x[1],z+h0),(x[0],x[1],z+h1+e)]
    cpt(AT,np.array(V),np.tile(np.r_[F.n,0],(len(V),1)),[f for i in range(len(U)-1) for j in[2*i] for f in([j,j+2,j+3],[j,j+3,j+1])],k)
band(.012,-.1,.66,'dgrn',.55);band(.009,-.1,.80,'grn',.55,.13)
for i in range(8):
    u=F.L*(i+.5)/8;w=3.55;h=w/AR6('mu0');z=H_(u)+1.02;bd6(F,f'mu{i}',u,w,z,.05);[fbx(F,'stl',u+s*(w/2+.02)-.03,u+s*(w/2+.02)+.03,0,.065,z-.05,z+h+.05,'flrtb') for s in(-1,1)];fbx(F,'stl',u-w/2-.05,u+w/2+.05,0,.065,z+h,z+h+.05,'fltrb')
for u in F.L*np.arange(1,8)/8:q6('zna_at' if 0 else 'zn6_at',F,u-.28,u+.28,.02,H_(u)+1.15,H_(u)+1.15+.41,uv=K6['dmg']) if int(u)%2 else fbx(F,'gry',u-.16,u+.16,0,.12,H_(u)+1.2,H_(u)+1.75,'flrtb')
fixtures(F,zw,5.4,False);fbx(F,'rust',0,F.L,-.02,.05,ZW-.07,ZW+.0,'ftb')
RT=[T(s,(TR0+TR1)/2) for s in np.linspace(-177.8,-134.8,23)];c=np.array(orient(RETW).exterior.coords)
for a,b in zip(c,c[1:]):
    for p,q in seg(a,b,2.):l=np.hypot(*(q-p));P4('zna_con',[(*p,float(Fz(*p))-.25),(*q,float(Fz(*q))-.25),(*q,float(zw(*q))+.35),(*p,float(zw(*p))+.35)],.2,(3.6,3.6))
sheet('zna_krb',RETW,lambda x,y:zw(x,y)+.35,3.6,False,.3);obs(RETW.buffer(.1))
for i,(a,b) in enumerate(zip(RT,RT[1:])):
    A=lambda t,h:(*(np.array(a)+(np.array(b)-a)*t),float(zw(*(np.array(a)+(np.array(b)-a)*t)))+h)
    pipe([A(0,1.25),A(1,1.25)],.03,8,'grn');pipe([A(0,.50),A(1,.50)],.020,6,'grn');pipe([A(.0,.30),A(.0,1.27)],.036,8,'grn');[pipe([A(t,.50),A(t,1.25)],.011,4,'grn') for t in np.linspace(.09,.91,11)]
for s in np.arange(-174.,-138,4.6):
    p=np.array(T(s,TR0+.1));z=float(zw(*p));pipe([(*p,z+.3),(*p,z+2.72)],.04,8,'lgry');cube(Loc((*p,z+.35),(*E1,0),(*E2,0)),'lgry',-.09,.09,-.07,.07,0,.02,0);L=Loc((*(p-E2*.12),z+2.66),(*E1,0),(*E2,0));cube(L,'lgry',-.48,.48,-.20,.20,.02,.28,.02);cube(L,'wht',-.44,.44,-.17,.17,.0,.02,0,f='z',mat=LIT);cube(L,'wht',-.44,.44,-.205,-.20,.06,.24,0,f='y',mat=LIT);LAMPS.append((*(p-E2*.12),z+2.45,8))
for x in np.arange(DECK.bounds[0]+2.5,DECK.bounds[2],5.):                       # 사진에서는 굴다리 안이 더 밝게 보여, 보이지 않는 등으로 빛을 보탬(추정). 8은 아래로, 9는 바닥에서 되비친 빛을 천장에
    for y in np.arange(DECK.bounds[1]+2.5,DECK.bounds[3],5.):
        if DECK.buffer(-1.8).contains(Point(x,y)):LAMPS+=[(float(x),float(y),3.1,8),(float(x),float(y),float(Fz(x,y))+.5,9)]
# ---------- 좁은 보행 굴: 갈색 벽돌 타일, 긴 벽화, 이어진 등 상자, 우그러진 노란 천장 판
U0,U1=[float(v) for v in(TUNB.bounds[0],TUNB.bounds[2])];gt=lambda x:float(Fz(x,TY(x)));N6=40;XS=np.linspace(U0,U1,N6+1)
for s,ks in((1,('tn0','tn1')),(-1,('ts0','ts1'))):
    X=XS if s>0 else XS[::-1];S_=0.
    for i,(x0,x1) in enumerate(zip(X,X[1:])):
        l=abs(x1-x0);Y=lambda x,o:TY(x)+s*(1.25-o);W=lambda m,z0,z1,o=0.,res=.12,uv=None,sub=None:P4(m,[(x0,Y(x0,o),gt(x0)+z0),(x1,Y(x1,o),gt(x1)+z0),(x1,Y(x1,o),gt(x1)+z1),(x0,Y(x0,o),gt(x0)+z1)],res,uv=uv,sub=sub)
        C=lambda k,o0,o1,z,dn:P4(AT,([(x0,Y(x0,o1),gt(x0)+z),(x1,Y(x1,o1),gt(x1)+z),(x1,Y(x1,o0),gt(x1)+z),(x0,Y(x0,o0),gt(x0)+z)])[::(-1 if dn else 1)],None,uv=[uc(k)]*4)
        W('zn6_stn',-.06,.92,uv=[(S_/1.6,0),((S_+l)/1.6,0),((S_+l)/1.6,-.98/1.59),(S_/1.6,-.98/1.59)]);m=16.2;k=ks[int(S_/m)%2];u0,v0,u1,v1=K6[k];a,b=(S_%m)/m,min(1.,(S_%m+l)/m);W('zn6_at',.95,1.60,.012,.1,uv=[(u0+(u1-u0)*a,v1),(u0+(u1-u0)*b,v1),(u0+(u1-u0)*b,v0),(u0+(u1-u0)*a,v0)])
        for z0,z1,o,kk in((.92,.95,.025,'stl'),(1.60,1.635,.025,'stl')):W(AT,z0,z1,o,None,uv=[uc(kk)]*4);C(kk,0,o,z1,False)
        W(LIT,1.635,1.86,.02,None,uv=[uc('wht')]*4,sub=(1,1));W(AT,1.86,1.95,.09,None,uv=[uc('blk')]*4);C('blk',0,.09,1.86,True);W(AT,1.95,2.16,.05,None,uv=[uc('dbrn')]*4)
        cube(Loc((x0,Y(x0,.02),gt(x0)+1.635),(1,0,0),(0,-s,0)),'dgry',-.016,.016,0,.03,0,.23,0)
        if i%2==0:LAMPS.append(((x0+x1)/2,Y((x0+x1)/2,.30),gt((x0+x1)/2)+1.75,8))
        if i%9==5:G=Face((x0,Y(x0,0)),(x1,Y(x1,0)));G=G if G.n[1]*-s>0 else Face(G.b,G.a);bd6(G,'meter',.75,.44,gt(x0)+.22,.03,edge='crm')
        S_+=l
for i,(a,b) in enumerate(zip(XS,XS[1:])):P4('zn6_ceil',[(a,TY(a)+1.25,tz(a)),(b,TY(b)+1.25,tz(b)),(b,TY(b)-1.25,tz(b)),(a,TY(a)-1.25,tz(a))],.12,uv=[(a/3,1.25/3),(b/3,1.25/3),(b/3,-1.25/3),(a/3,-1.25/3)],sub=(1,2))
for x,s in((U0,-1),(U1,1)):                                                      # 굴 입구: 쇠틀, 높이 표지, 안내판
    F=Face((x+s*.02,TY(x)+2.*-s),(x+s*.02,TY(x)+2.*s));z=tz(x);tbx(F,'con',.40,3.60,-.1,.16,z-.02,z+.34,'flrtb');[tbx(F,'con',u,u+.24,-.1,.13,z-2.5,z,'flr') for u in(.50,3.26)];fbx(F,'yel',.75,3.25,.14,.17,z-.02,z+.08,'fb');[fbx(F,'blk',u,u+.12,.171,.173,z-.02,z+.08,'f') for u in np.arange(.80,3.2,.25)]
    if s>0:bd6(F,'rd0',2.,1.5,z+.42,.12);bd6(F,'blu',-.12,.42,z-1.5,.30,back=.1)
    else:F.pan('kin',2.,1.6,1.2,z+.42,o=.08)
