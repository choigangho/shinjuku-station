# 안내판, 방, 가벽, 소품. 자리는 사진 각도로 계산, 방 안쪽은 추정. 광고는 지어낸 것
def hang(kN,kS,x,y,w,h,z,t=.10,mat='zw_lit',d=None,case='zw_dark'):
    d=DR(y) if d is None else np.array(d,float);F=PR.Fr(B,(x,y),-d,Z0+z);F.box(case,-w/2-.03,w/2+.03,-t/2,t/2,-.03,h+.03,'xXyYzZ')
    if kS:pic(F,kS,0,-t/2-.004,0,w,h,mat)
    if kN:pic(PR.Fr(B,(x,y),d,Z0+z),kN,0,-t/2-.004,0,w,h,mat)
    for a in(-w*.36,w*.36):p=F.p((a,0,h));bar('zw_dark',p,(p[0],p[1],roofz(*PF,p[1],p[0])-.0),.045,.045)
def at_(y,o):d=DR(y);return np.array([float(M15(y)),y])+np.array([d[1],-d[0]])*o
def room(y0,y1,a,b):
    """y0(남쪽)에서 y1까지, 승강장 가운데에서 동쪽으로 a~b m인 네모. 앞면은 남쪽"""
    ym=(y0+y1)/2;d=DR(ym);n=np.array([d[1],-d[0]]);D_=(y1-y0)/d[1];return PR.Fr(B,at_(ym,(a+b)/2)-d*D_/2,-d,Z0),(b-a)/2,D_
def hoard(y0,y1,a,b,h,ks):
    F,w,D_=room(y0,y1,a,b);F.box('zw_white',-w,w,0,D_,0,h,'xXyY',res=.13);F.quad('zw_dark',(-w,0,h),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,h+.2)
    for i,(G,m) in enumerate(faces(F,w,D_)):
        [G.quad('zw_steel',(x,-.003,0),(.014,0,0),(0,0,h)) for x in np.arange(-m+.95,m-.2,.92)]
        for x in(-m+.02,m-.26):[G.quad('zw_green',(x,-.005,z),(.24,0,-.0),(0,0,.17)) for z in np.arange(.05,h-.2,.34)]
        for x,k,b_,g in ks[i]:pic(G,k,x,-.007,1.0,b_,g)
    return F,w,D_
N1=[(0,'noti',1.,1.)]
def sheets(F,w,D_,h,ms=('zw_steel',),st=1.2):
    S_=faces(F,w,D_);[seams5(G,m,h,st) for G,m in S_];return S_
def bs_(kN,kS,x,y,w,h,z,t,**k):
    c=(kN or kS) in('13','14');f=lambda q:q and ('n' if c else 'b')+q;hang(f(kN),f(kS),x,y,*((1.2,.275) if c else (w,h)),z,t,**k)      # 13·14번선은 가는 표지 그림이 없어 큰 번호판을 작게 쓴다
def G_at(y,o,s=1):
    """승강장 가운데에서 동쪽으로 o m 떨어진 곳. s=1이면 앞면이 남쪽을 본다"""
    d=DR(y);return PR.Fr(B,at_(y,o),-d*s,Z0)
# ---- 북쪽 승강장과 만나는 줄: 혼자 쓸 때만 울타리로 막는다
if not JOIN:
    for k in PL:use(k);fence([(float(WE(YJ-.05)),YJ-.05),(float(EE(YJ-.05)),YJ-.05)])
# ---- 남쪽 계단 상자의 옆 좁은 틈: 13·14번선과 9·10번선의 서쪽은 지나갈 수 없다
for k in('p1314','p910'):
    use(k);a=np.array(PL[k]['SN'].exterior.coords[:-1]);E0,E1,T1,T0=a
    fence([(float(WE(E0[1]-.1)),E0[1]-.1),(E0[0],E0[1]-.1)]);fence([(float(WE(T0[1]+.1)),T0[1]+.1),(T0[0],T0[1]+.1)])
    SOLIDZ.append(np.array(orient(Polygon([(float(WE(E0[1]-.1)),E0[1]-.1),(E0[0]+.02,E0[1]-.1),(T0[0]+.02,T0[1]+.1),(float(WE(T0[1]+.1)),T0[1]+.1)]).buffer(0)).exterior.coords[:-1]))
# ---- 신남쪽 에스컬레이터 앞의 홀과 양옆 울타리(XIv0 사진: 11·12번선. 나머지는 같은 모양으로 추정)
for k,p in PL.items():
    use(k);c=[np.array(q) for q in p['SS'].exterior.coords[:-1]];E0,E1,T1,T0=c;u=(E0-T0)/np.hypot(*(E0-T0));LH=3.6
    for (a,sd) in((E0,-1),(E1,1)):
        b=a+u*LH;m=(a+b)/2;nin=np.array([u[1],-u[0]])*(-sd)                 # 홀 안쪽을 보는 방향
        for n_,q_ in((nin,0),(-nin,1)):
            G=PR.Fr(B,m-nin*(.0 if q_==0 else .12),n_,Z0);P=box(-LH/2,0,LH/2,CE);sg=1 if G.ex[:2]@u>0 else -1;W_=[(-1.15,-.75),(-.35,.05),(.55,.95)]
            for w0,w1 in W_:P=P.difference(box(min(sg*w0,sg*w1),.72,max(sg*w0,sg*w1),2.75))
            wpoly(G,'zw_cream',P,0,3.2,.13);[G.quad('kglasst',(min(sg*w0,sg*w1),.06,.72),(w1-w0,0,0),(0,0,2.03)) for w0,w1 in W_]
            for w0,w1 in W_:
                for x in(sg*w0,sg*w1):G.box('zw_steel',x-.02,x+.02,-.012,.05,.70,2.77,'xXy')
            G.quad('zw_dark',(-LH/2,-.004,0),(LH,0,0),(0,0,.09))
        F=PR.Fr(B,b,u,Z0);F.box('zw_cream',(-.12 if F.ex[:2]@nin>0 else 0),(0 if F.ex[:2]@nin>0 else .12),-.01,.0,0,CE,'y',res=.13)
        ccl([a,b],Z0,Z0+3.3);ccl([a-nin*.12,b-nin*.12,b],Z0,Z0+3.3);e=WE if sd<0 else EE
        q=[a,b,b-nin*.12,a-nin*.12];SOLIDZ.append(np.array(orient(Polygon(q)).exterior.coords[:-1]))
        ye=float(b[1])-.3;xe=float(e(ye))                                       # 홀 북쪽 끝에서 가장자리로, 그리고 가장자리를 따라 북쪽으로
        gap=(float(b[0])-xe)*(-sd)
        if gap*1>.15:
            fence([(xe,ye),(b[0]-nin[0]*.06,ye)]);SOLIDZ.append(np.array(orient(Polygon([(xe,ye),(b[0]-nin[0]*.06,ye),(a[0]+nin[0]*.05,a[1]+.1),(a[0]+nin[0]*.05-u[0]*2,a[1]-1.6),(float(e(p['y0']))-nin[0]*.3,p['y0']-.6)]).convex_hull).exterior.coords[:-1]))
        Yf=np.arange(ye,ye+15.1,3.);fence(np.c_[e(Yf)-sd*.32,Yf],1.2);fence([(float(e(Yf[-1])),Yf[-1]),(float(e(Yf[-1]))-sd*.32,Yf[-1])],1.2)
        SOLIDZ.append(np.array(orient(strip(*((sh(e,-.02),sh(e,.32)) if sd<0 else(sh(e,-.32),sh(e,.02))),ye+.05,ye+15.)).exterior.coords[:-1]))
        S=PR.Fr(B,(T0+E0)/2 if sd<0 else (T1+E1)/2,-nin,ZB);S.quad('zw_conc',(-6.7,-.002,0),(13.4,0,0),(0,0,Z0-ZB),res=.4,uvm=1.6)                 # 승강장 남쪽으로 나간 상자의 밑동
    F,L=side(T0,T1);F.quad('zw_conc',(-L/2,-.002,ZB-Z0),(L,0,0),(0,0,Z0-ZB),res=.4,uvm=1.6)
    c0=(E0+E1)/2+u*1.9;F=PR.Fr(B,c0,u,Z0)
    for x,y in((-.8,-1.1),(.8,-1.1),(-.8,.9),(.8,.9)):F.box('zw_white',x-.32,x+.32,y-.32,y+.32,CE-.07,CE,'xXyYz');F.quad('zw_glow',(x-.27,y+.27,CE-.074),(.54,0,0),(0,-.54,0));lamp(*F.p((x,y,CE-.14)),8)
    c1=(E0+E1)/2+u*(LH+.5);h=(E1-E0);hang('up','up',*c1,3.3,.367,2.72,.12,d=u) if 0 else None
    a,b=p['w'],p['e'];bs_(None,a,*(c1-np.array([u[1],-u[0]])*.9),1.7,.196,2.72,.10,d=u);bs_(None,b,*(c1+np.array([u[1],-u[0]])*.9),1.7,.196,2.72,.10,d=u);hang('south',None,*(c1+u*.6),3.2,.32,2.78,.12,d=u)
    Q=PR.Fr(B,(E0+E1)/2,-u,Z0);F.quad('zw_tac',(-1.55,1.35,.004),(3.1,0,0),(0,.30,0),res=.12,uvm=.3)
# ---- 7·8번선: 지하로 내려가는 에스컬레이터(자리는 b6RP 사진, 발판 수와 아래쪽은 추정). 아래에서 5·6번선 연결 통로(z_jr56link)와 만난다
use('p78');F=WF;hw,L=WHW,WL;NS_=26;r,t=5.10/NS_,.346;YB=.9+NS_*t
F.quad('zw_steel',(-hw,0,-.001),(2*hw,0,0),(0,.9,0),res=.12)
for s in(-1,1):
    cx=s*(hw-.72);x0,x1=cx-.50,cx+.50
    for i in range(NS_):y=.9+i*t;F.quad('zw_step',(x1,y,-(i+1)*r),(x0-x1,0,0),(0,0,r),res=.12,uvm=.6);F.quad('zw_step',(x0,y,-(i+1)*r),(x1-x0,0,0),(0,t,0),res=.12,uvm=.6);F.quad('zw_ymark',(x0,y+.002,-(i+1)*r+.004),(x1-x0,0,0),(0,.03,0))
    for x in(x0-.07,x1+.07):
        P=[(-.15,-.4),(-.15,.75),(.0,.92),(.8,.92),(.9+NS_*t,.92-NS_*r),(.9+NS_*t,-.3-NS_*r),(.9,-.3)];F.prism('zw_steel',P[::-1],x-.05,x+.05);F.tube('zw_blue',[(x,-.12,.05),(x,-.20,.45),(x,-.12,.86),(x,.05,.95),(x,.8,.95),(x,.9+NS_*t,.95-NS_*r)],.04,8)
F.quad('zw_steel',(-(hw-1.29),.9,-.05),(2*(hw-1.29),0,0),(0,NS_*t,-NS_*r),res=.2)
for s in(-1,1):G=PR.Fr(B,W2p(F,s*hw,0),-s*F.ex[:2],Z0);sg=1 if G.ex[:2]@F.ey[:2]>0 else -1;wpoly(G,'zw_white',Polygon([(sg*a,z) for a,z in((0,-.3),(.9,-.3),(YB,-5.1),(L,-5.1),(L,1.0),(0,1.0))]).buffer(0),0,3.2,.12);[G.box('zw_glow',sg*a-.45,sg*a+.45,-.04,0,-.9,-.80,'xXyzZ') for a in(6.4,9.)];[lamp(*G.p((sg*a,-.12,-.85)),3) for a in(6.4,9.)];lamp(*G.p((sg*(L-.5),-.5,-2.6)),3)
F.quad('zw_white',(-hw,L,-1.85),(2*hw,0,0),(0,0,2.85),res=.12);F.quad('zw_steel',(-hw,YB,-5.10),(2*hw,0,0),(0,L-YB,0),res=.12)      # 아래 통로의 천장(+3.25)까지 내려온 벽, 발치의 철판
_c=lambda x,y,z:F.p((x,y,z));B.col.append(np.array([[_c(-hw,0,0),_c(hw,0,0),_c(hw,.9,0)],[_c(-hw,0,0),_c(hw,.9,0),_c(-hw,.9,0)],[_c(-hw,.9,0),_c(hw,.9,0),_c(hw,YB,-5.10)],[_c(-hw,.9,0),_c(hw,YB,-5.10),_c(-hw,YB,-5.10)],[_c(-hw,YB,-5.10),_c(hw,YB,-5.10),_c(hw,L+.05,-5.10)],[_c(-hw,YB,-5.10),_c(hw,L+.05,-5.10),_c(-hw,L+.05,-5.10)]]))
for x in(-hw,-(hw-1.29),hw-1.29,hw):                                          # 옆벽의 충돌면. 북쪽 4.5m는 밑으로 연결 통로(z_jr56link)가 지나가므로 밑면 높이까지만 내린다
    y0,y1=(0.,L) if abs(x)>hw-.1 else(.2,YB+.3)
    for a,b,z in((y0,2.5,Z0-1.4),(2.5,4.5,Z0-2.35),(4.5,y1,Z0-5.3)):ccl([W2p(F,x,a),W2p(F,x,b)],z,Z0+1.2)
for s in(-1,1):
    x0,x1=(hw,hw+WT) if s>0 else(-hw-WT,-hw);F.box('zw_white',x0,x1,0,L+WT,0,1.0,'yXx'.replace('x' if s>0 else 'X',''),res=.12);F.tube('zw_steel',[((x0+x1)/2,0,1.06),((x0+x1)/2,L+WT/2,1.06)],.10,12)
    G=PR.Fr(B,W2p(F,s*(hw+WT),L/2),s*F.ex[:2],Z0)
    for i,kk in enumerate(('ad3','ad6','ad1','ad4','ad2')):pic(G,kk,-4.3+i*2.15,-.008,.06,2.0,.88)
F.box('zw_blue',-hw-WT,hw+WT,L,L+WT,0,1.0,'Y',res=.12);F.tube('zw_steel',[(-hw-WT/2,L+WT/2,1.06),(hw+WT/2,L+WT/2,1.06)],.10,12)
G=PR.Fr(B,W2p(F,0,L+WT),F.ey[:2],Z0);[pic(G,kk,x,-.008,.06,1.9,.88) for x,kk in((-1.,'ad5'),(1.,'ad7'))]
for x0,x1 in((hw,hw+WT),(-hw-WT,-hw)):block(F,x0,x1,0,L+WT,1.2)
block(F,-hw-WT,hw+WT,L,L+WT,1.2);_q=SOLIDZ.pop();SOLIDZ.append(np.concatenate([[a_+(b_-a_)*i/12 for i in range(12)] for a_,b_ in zip(_q,np.roll(_q,-1,0))]))      # 이 난간벽 밑은 연결 통로로 트여 있어, 밀어 보기 검사에 걸리지 않게 잘게 나눔(kit.py의 입구와 같은 방법)
# 계단 상자의 옆벽: 비스듬한 이음선, 광고판, 알림(LUjh 사진)
def boxside(k,west):
    a=np.array(PL[k]['SN'].exterior.coords[:-1]);E0,E1,T1,T0=a;p,q=(E0,T0) if west else(T1,E1);G,L_=side(p,q);return G,L_/2,(1 if G.ex[1]>0 else -1)
for k in PL:
    use(k)
    for west in(True,False):
        G,h,s=boxside(k,west);seams5(G,h,CE if k=='p78' else 6.2,1.75);q=[(s*h*.98,.9),(s*h*.55,1.35),(-s*h*.98,5.9)]
        for a,b in zip(q,q[1:]):G.tube('zw_dgrey',[(a[0],-.004,a[1]),(b[0],-.004,b[1])],.012,4)
        G.quad('zw_dark',(-h,-.003,0),(2*h,0,0),(0,0,.10))
        if k in('p1314','p910') and west:continue
        x=s*1.2;G.box('zw_steel',x-1.75,x+1.75,-.05,0,1.0,2.18,'xXyzZ')
        for i,kk in enumerate(('ad1','ad4','ad3')):pic(G,kk,x-1.14+i*1.14,-.055,1.24,1.08,.67)
        pic(G,'noti',s*-1.7,-.01,1.1,.9,.9);pic(G,'nosm',s*-2.9,-.01,1.35,.38,.48);pic(G,'yel',s*3.7,-.01,.95,.22,1.03)
# ---- 안내판
O_={'p1516':None,'p1314':None,'p1112':'o1112','p910':'o910','p78':'o78'}
for k,p in PL.items():
    use(k);a,b=p['w'],p['e']
    for y in(-24.,-47.) if k!='p78' else(-29.5,-52.):
        o=float(EE(y)-WE(y))/2-1.95;[hang('n'+q,'n'+q,*at_(y,s*o),1.75,.401,2.72,.14) for q,s in((a,-1),(b,1))];hang('clock','clock',*at_(y+1.4,0),.52,.52,2.75,.12)
    for y in(-9.8,-38.4,-62.):
        for q,s in((a,-1),(b,1)):bs_(q,q,*at_(y,s*(float(EE(y)-WE(y))/2-1.75)),1.7,.196,2.62,.09)
    for y in(-32.2,-55.):d=DR(y);hang('sta3','sta4',*at_(y,0),1.9,.463,2.72,.12,d=(-d[1],d[0]))
    if O_[k]:hang(O_[k],O_[k],*at_(-43.2,0),3.6,.39,2.75)
    hang('south','up',*at_(-13.4 if k!='p78' else -12.6,0),2.9,.29,2.85);hang('south','south',*at_(-58.4,0),2.9,.29,2.85)
# ---- 의자, 시각표, 자판기, 쓰레기통(자판기 한 대와 7·8번선 가벽은 사진, 나머지는 추정)
for k,ys in dict(p1516=(-19.1,-47.9),p1314=(-22.7,-44.3),p1112=(-19.1,-44.3),p910=(-29.9,-51.5),p78=(-37.,)).items():
    use(k);[bench(y,3) for y in ys]
for k,y in(('p1516',-36.5),('p1314',-34.),('p1112',-28.),('p910',-41.)):use(k);ttable(y)
def ven(k,y,o,name,s=1,w=1.2,dp=.85):use(k);x,y_=at_(y,o);d=DR(y)*s;furn(name,x,y_,d[0],d[1],w,dp)
ven('p910',-20.4,.0,'vending_red',-1);ven('p910',-19.5,.0,'vending_white',1);ven('p1516',-31.,.0,'vending_white',-1);ven('p1112',-52.,.0,'bins_3',1,1.3,.6);ven('p1516',-54.,.0,'bins_3',1,1.3,.6);ven('p1314',-55.6,.0,'vending_red',1);ven('p910',-57.,.0,'bins_2',1,1.,.6)
use('p78')
hoard(-53.,-41.5,-1.0,2.2,2.4,[N1,N1,[(-3.6,'noti',.9,.9),(2.2,'ad6',2.,1.24)],[(-3.,'ad3',2.,1.24),(2.8,'noti',.9,.9)]])
hoard(-69.5,-57.5,-1.6,1.9,2.4,[N1,N1,[(-3.8,'ad5',2.,1.24),(3.,'noti',.9,.9)],[(-2.,'noti',.9,.9),(3.2,'ad2',2.,1.24)]])
# ---- 바닥의 줄 서는 자리(-2Q9 사진: 9·10번선은 초록과 주황 줄), 점자 블록
for k,p in PL.items():
    use(k);F=p['F'];BL=unary_union([p['ALL'].buffer(.15)]+([WOUT.buffer(.1)] if k=='p78' else []));ys=float(p['s'][0][1])+20
    for y in np.arange(ys,17.,5.):
        for m,e,s in(('A',WE,1),('C',EE,-1)):
            for q in(-.55,.55):
                P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.5,0),(2.0,0),(2.0,.06),(1.5,.06))]).buffer(0).difference(BL)
                if P.area>.02:F.put('zw_teal' if k=='p910' else 'zw_red',P,1.,'xy',.003)
for y in(-9.,-14.,-27.):
    use('p910');d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(EE(y))-3.4,y])
    for m,o,L_ in(('zw_teal',0,2.2),('zw_orange',.35,1.6)):
        for a,b in((-L_/2,-L_/2+.06),(L_/2-.06,L_/2)):PL['p910']['F'].put(m,Polygon([c+n*(q-o*.2)+d*r for q,r in((-1.1+o,a),(1.1,a),(1.1,b),(-1.1+o,b))]).buffer(0),1.,'xy',.003)
        PL['p910']['F'].put(m,Polygon([c+n*(q-o*.2)+d*r for q,r in((-1.1+o,-L_/2),(-1.04+o,-L_/2),(-1.04+o,L_/2),(-1.1+o,L_/2))]).buffer(0),1.,'xy',.003)
for k,p in PL.items():
    use(k);a=np.array(p['SN'].exterior.coords[:-1]);E0,E1=a[0],a[1];u=(a[0]-a[3])/np.hypot(*(a[0]-a[3]));P=Polygon([E0+u*.3,E1+u*.3,E1+u*.6,E0+u*.6]);p['F'].put('zw_tac',P,.3,'xy',.004)
F=PL['p78']['F'];F.put('zw_tac',Polygon([W2p(WF,x,y) for x,y in((-1.95,-1.35),(1.95,-1.35),(1.95,-1.05),(-1.95,-1.05))]),.3,'xy',.004)
