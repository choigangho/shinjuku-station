# 안내판, 방, 가벽, 소품. 자리는 사진 각도로 계산, 방 안쪽은 추정. 광고는 지어낸 것
def hang(kN,kS,x,y,w,h,z,t=.10,mat='zq_lit',d=None,case='zq_dark'):
    d=DR(y) if d is None else np.array(d,float);F=PR.Fr(B,(x,y),-d,Z0+z);F.box(case,-w/2-.03,w/2+.03,-t/2,t/2,-.03,h+.03,'xXyYzZ')
    if kS:pic(F,kS,0,-t/2-.004,0,w,h,mat)
    if kN:pic(PR.Fr(B,(x,y),d,Z0+z),kN,0,-t/2-.004,0,w,h,mat)
    for a in(-w*.36,w*.36):p=F.p((a,0,h));bar('zq_dark',p,(p[0],p[1],roofz(*PF,p[1],p[0])-.0),.045,.045)
def at_(y,o):d=DR(y);return np.array([float(M15(y)),y])+np.array([d[1],-d[0]])*o
def room(y0,y1,a,b):
    """y0(남쪽)에서 y1까지, 승강장 가운데에서 동쪽으로 a~b m인 네모. 앞면은 남쪽"""
    ym=(y0+y1)/2;d=DR(ym);n=np.array([d[1],-d[0]]);D_=(y1-y0)/d[1];return PR.Fr(B,at_(ym,(a+b)/2)-d*D_/2,-d,Z0),(b-a)/2,D_
def hoard(y0,y1,a,b,h,ks):
    F,w,D_=room(y0,y1,a,b);F.box('zq_white',-w,w,0,D_,0,h,'xXyY',res=.13);F.quad('zq_dark',(-w,0,h),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,h+.2)
    for i,(G,m) in enumerate(faces(F,w,D_)):
        [G.quad('zq_steel',(x,-.003,0),(.014,0,0),(0,0,h)) for x in np.arange(-m+.95,m-.2,.92)]
        for x in(-m+.02,m-.26):[G.quad('zq_green',(x,-.005,z),(.24,0,-.0),(0,0,.17)) for z in np.arange(.05,h-.2,.34)]
        for x,k,b_,g in ks[i]:pic(G,k,x,-.007,1.0,b_,g)
    return F,w,D_
N1=[(0,'noti',1.,1.)]
hoard(-93.2,-89.1,-2.1,3.0,2.5,[N1,[(-1.2,'off5',.9,.6)],[],[(0,'noti',1.,1.)]])                       # 공사 가벽
hoard(-102.3,-99.4,1.25,3.3,2.35,[[],[(0.,'off5',.6,.4)],[(.6,'noti',.7,.7)],[]])
hoard(-264.,-249.2,-2.2,1.9,2.4,[N1,N1,[(-4.,'ad3',2.,1.24),(3.,'noti',.9,.9)],[(-2.,'ad6',2.,1.24),(4.,'noti',.9,.9)]])
for y in(-70.,):hoard(y-.7,y+.7,-.7,.7,3.2,[[],[],[],[]])
# 엘리베이터: 유리 상자
F,w,D_=room(-106.5,-102.6,-1.75,1.0);block(F,-w,w,0,D_,3.6);F.box('zq_conc',-w-.05,w+.05,-.05,D_+.05,0,.18,'xXyYZ',res=.12);ZT=SLB-Z0
for x in(-w,w):[F.box('zq_slate',x-.07,x+.07,y-.07,y+.07,.18,ZT,'xXyY') for y in(0,D_/2,D_)]
for z in(1.1,2.5,4.0):F.box('zq_slate',-w,w,-.05,.05,z,z+.14,'yYzZ');F.box('zq_slate',-w,w,D_-.05,D_+.05,z,z+.14,'yYzZ');[F.box('zq_slate',x-.05,x+.05,0,D_,z,z+.14,'xXzZ') for x in(-w,w)]
for G,h in faces(F,w,D_):G.quad('kglasst',(-h,0,.18),(2*h,0,0),(0,0,ZT-.2));G.quad('kglasst',(h,.01,.18),(-2*h,0,0),(0,0,ZT-.2))
F.box('zq_slate',-w+.4,w-.4,.5,D_-.4,.02,2.5,'xXyYZ',res=.14);F.box('zq_steel',-.65,.65,-.08,0,0,2.28,'xXyZ',res=.12);F.quad('zq_dark',(-.006,-.085,.05),(.012,0,0),(0,0,2.1));[F.quad('zq_dark',(x-.12,-.086,.85),(.24,0,0),(0,0,1.05)) for x in(-.32,.32)];pic(F,'lift',0,-.09,2.5,1.7,.227,'zq_lit')
p=F.p((0,D_/2,3.0));lamp(*p,8);[F.box('zq_white',x-.05,x+.05,.6,D_-.5,2.9,2.95,'xXyYzZ') for x in(-.6,.6)];[F.quad('zq_glow',(x-.04,.6,2.895),(0,D_-1.1,0),(.08,0,0)) for x in(-.6,.6)]
# 흰 사무실: 파란 문과 높은 창
def office(y0,y1,a,b,doors,mat='zq_white'):
    F,w,D_=room(y0,y1,a,b);F.box(mat,-w,w,0,D_,0,2.85,'xXyY',res=.13);F.box('zq_steel',-w-.05,w+.05,-.05,D_+.05,2.85,2.95,'xXyYzZ');F.quad('zq_dark',(-w,0,2.96),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,3.2);S_=faces(F,w,D_);[seams5(G,h,2.85,1.3) for G,h in S_];return F,w,D_,S_
F,w,D_,S_=office(-202.5,-193.6,-2.1,3.1,())
for i in(2,3):
    G,h=S_[i];s=1 if G.ex[1]>0 else -1
    for y in(-2.8,3.05):G.box('zq_steel',s*y-1.05,s*y+1.05,-.03,0,1.78,2.12,'xXyzZ');[G.quad('zq_dark',(s*y+x,-.034,1.82),(.94,0,0),(0,0,.26)) for x in(-.98,.04)]
    G.box('zq_blue',s*.04-.47,s*.04+.47,-.02,0,0,2.1,'xXyZ',res=.12);G.quad('zq_dark',(s*.04-.28,-.024,1.35),(.56,0,0),(0,0,.45));pic(G,'off5',s*.04,-.026,1.02,.38,.25);pic(G,'nosm',s*1.42,-.008,1.15,.40,.50);pic(G,'noti',s*-3.2,-.008,.95,.8,.8)
pic(S_[1][0],'ad4',0,-.008,.9,2.,1.24)
# 화장실: 갈색 아랫벽, 어두운 입구
F,w,D_,S_=office(-212.,-205.7,-2.1,3.1,())
for i,(G,h) in enumerate(S_):
    G.box('zq_bronze',-h,h,-.012,0,0,1.05,'yZ',res=.12)
    if i>1:
        s=1 if G.ex[1]>0 else -1
        for y in(-1.6,1.6):G.box('zq_steel',s*y-.62,s*y+.62,-.04,0,0,2.2,'xXyZ',res=.12);G.quad('zq_dark',(s*y-.54,-.044,0),(1.08,0,0),(0,0,2.12));pic(G,'icons',s*y,-.05,2.3,.9,.25,'zq_lit')
        G.quad('zq_dark',(0,-.01,0),(0,0,0),(0,0,0)) if 0 else None
F_=S_[0][0];hang('wc','wc',*at_(-204.1,-3.6),1.2,.375,2.75)
for o,k in((-.95,'vending_red'),(.45,'vending_white'),(1.9,'vending_red')):x,y=at_(-212.75,o);d=DR(y);furn(k,x,y,-d[0],-d[1],1.2,.85)
# 대합실: 둥근 모서리의 낮은 회색 벽과 유리
F,w,D_=room(-225.6,-219.3,-1.5,2.5);r=.55
def rr(w,D,r,n=6):
    P=[]
    for cx,cy,a0 in((w-r,D-r,0),(-w+r,D-r,90),(-w+r,r,180),(w-r,r,270)):P+=[(cx+r*np.cos(np.radians(a0+90*i/n)),cy+r*np.sin(np.radians(a0+90*i/n))) for i in range(n+1)]
    return P
R_=rr(w,D_,r);Rp=[W2p(F,*q) for q in R_]
for a,b in zip(R_,R_[1:]+R_[:1]):
    if np.hypot(b[0]-a[0],b[1]-a[1])<.01:continue
    A_,B_=np.array(b),np.array(a);du=(*(B_-A_),0);L=np.hypot(*(B_-A_))
    for m,z0,z1 in(('zq_slate',0.,.10),('zq_steel',.10,.95),('zq_white',2.42,3.05)):F.quad(m,(*A_,z0),du,(0,0,z1-z0),res=.12);F.quad(m,(*B_,z0),(*(A_-B_),0),(0,0,z1-z0),res=.12) if m!='zq_slate' else None
    F.quad('kglasst',(*A_,.95),du,(0,0,1.47));F.quad('kglasst',(*B_,.95),(*(A_-B_),0),(0,0,1.47))
    k=max(1,int(round(L/1.3)))
    for i in range(k):
        if L>1:p=A_+(B_-A_)*i/k;F.box('zq_steel',p[0]-.03,p[0]+.03,p[1]-.03,p[1]+.03,.95,2.42,'xXyY')
F.box('zq_white',-w+.03,w-.03,.03,D_-.03,2.40,2.42,'z',res=.2);F.quad('zq_dark',(-w,0,3.05),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,3.2)
for y in(1.6,3.2,4.8):
    F.quad('zq_glow',(-1.2,y+.15,2.395),(2.4,0,0),(0,-.3,0));p=F.p((0,y,2.35));lamp(*p,3)
for s in(-1,1):F.box('zq_bench',s*(w-.45)-.22,s*(w-.45)+.22,.7,D_-.7,.36,.44,'xXyYzZ',res=.12);F.box('zq_bench',s*(w-.2)-.03,s*(w-.2)+.03,.7,D_-.7,.55,.85,'xXyYzZ',res=.12)
F.box('zq_bench',-1.,1.,.35,.75,.36,.44,'xXyYzZ',res=.12)
for G,h in faces(F,w,D_):G.box('zq_dark',-.62,.62,-.03,0,2.55,2.95,'xXyzZ');pic(G,'wait',0,-.034,2.56,1.2,.375,'zq_lit')
# 안내판
for y in(-64.,-84.,-140.,-168.,-190.,-216.,-246.,-276.):
    for o,k in((-2.9,'n6'),(2.9,'n5')):x,y_=at_(y,o);hang(k,k,x,y_,2.05,.47,2.72,.14)
    hang('clock','clock',*at_(y+1.2,0),.52,.52,2.85,.12)
for y in(-76.,-97.,-134.,-156.,-191.8,-217.,-237.5,-268.5):d=DR(y);hang('sta5','sta5',*at_(y,0),1.9,.463,2.75,.12,d=(-d[1],d[0]))
for y in(-81.,-150.,-229.,-247.):hang('o56','o56',*at_(y,0),4.2,.394,2.85)
hang('south','south',*at_(-127.2,0),3.6,.36,2.9);hang('south','south',*at_(-164.,0),3.6,.36,2.9)
for y in(-74.,-95.,-131.,-160.,-199.,-228.,-255.):
    for s,k in((-1,'b6'),(1,'b5')):d=DR(y);h=half(WE,EE,y)-.35;hang(k,k,*at_(y,s*(h-1.9)),1.7,.196,2.62,.09)
# 의자, 시각표, 쓰레기통
for y in(-236.3,-144.,-172.,-78.5):bench(y)
ttable(-152.5);ttable(-239.5);x,y=at_(-166.,.8);d=DR(y);furn('bins_3',x,y,-d[0],-d[1],1.3,.6)
# 바닥 표시와 양 끝 울타리
for y in np.arange(-280.,-58.,5.):
    for m,e,s in(('A',WE,1),('C',EE,-1)):
        for q in(-.55,.55):F1.put('zq_red',Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(2.1,0),(2.1,.05),(1.55,.05))]).buffer(0),1.,'xy',.003)
for a in(46.35,46.9,47.5,48.1,48.65):F1.put('zq_tac',box(a-.3,-125.1,a+.3,-124.8).difference(SB.buffer(.02)),.3,'xy',.003)
for y,s in((PY0+.05,1),(PY1-.05,-1)):
    if s<0:                                                                  # 북쪽 끝은 계단 상자의 양옆만 막는다
        for e,o in((WE,-1.65),(EE,1.65)):t=(y-SF6.o[1]-SF6.ex[1]*o)/SF6.ey[1];x=float(SF6.p((o,t,0))[0]);fence([(float(e(y)),y),(x,y)])
        continue
    fence([(float(WE(y)),y),(float(EE(y)),y)]);F=PR.Fr(B,(float(M15(y)),y+s*.03),(0,s),Z0);pic(F,'danger',0,-.03,.45,.8,.47)
