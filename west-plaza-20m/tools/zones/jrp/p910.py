# 9·10번선 승강장에만 있는 것: 안내판, 매점, 흡연실, 도시락 가게, 대합실, 공사 가벽, 양 끝. 자리는 사진 각도로 계산(y 171 북쪽은 추정)
M9=mid(WE4,EE4);PF4=(WE4,EE4)
def hang4(*a,**k):hang(*a,**{**k,'PE':PF4})
for q,o_ in COLY4:coldress(WE4,EE4,q,o_,'hira2',True)
for y in(50.5,96.,150.,190.):
    c=float(M9(y));d=DR(y);o_=2.5 if y<180 else 1.6;hang4('n10','n10',c-o_,y,2.05,.47,2.86,.14);hang4('n9','n9',c+o_,y,2.05,.47,2.86,.14);hang4('clock','clock',c,y+.8,.52,.52,2.95,.12)
for y in(111.,156.5,200.):d=DR(y);hang4('sta3','sta4',float(M9(y)),y,1.9,.463,2.8,.12,d=(-d[1],d[0]))
for y in(68.,107.8,163.5):hang4('o910','o910',float(M9(y)),y,4.0,.433,2.9)
for y in(49.,75.,102.,134.4,157.,186.):
    for e,s,k in((WE4,1,'b10'),(EE4,-1,'b9')):x=float(e(y))+s*1.9;hang4(k,k,x,y,1.7,.196,2.62,.09)
for y in(92.,147.8,159.):hang4('ex_s','ex_n',float(M9(y)),y,4.2,.34,2.9)
hang4('up','ex_n',float(M9(48.6)),48.6,3.8,.42,2.95)
for k in('D4','N4'):F=SF[k];c=W2p(F,0,-.9);hang4('ex_s','dn',c[0],c[1],3.2,.29,2.95,.10,d=F.ey[:2] if F.ey[1]>0 else -F.ey[:2])
def room(y0,y1,a,b):
    """승강장과 나란한 네모 자리. y는 북쪽으로 늘고 앞면(-y)은 남쪽을 봄"""
    ym=(y0+y1)/2;d=DR(ym);F=PR.Fr(B,(float(M9(ym)),ym),-d,Z0);return PR.Fr(B,F.p(((a+b)/2,-(y1-y0)/2,0))[:2],-d,Z0),(b-a)/2,y1-y0
def faces(F,w,D_):
    """네 옆면의 좌표틀: 남, 북, 서, 동"""
    e,n=F.ex[:2],F.ey[:2];return [(PR.Fr(B,F.p((0,0,0))[:2],-n,Z0),w),(PR.Fr(B,F.p((0,D_,0))[:2],n,Z0),w),(PR.Fr(B,F.p((-w,D_/2,0))[:2],-e,Z0),D_/2),(PR.Fr(B,F.p((w,D_/2,0))[:2],e,Z0),D_/2)]
# 매점(지어낸 이름): 동서로 셔터, 북쪽은 살구색 벽
F,w,D_=room(54.9,57.9,-2.75,.85);block(F,-w,w,0,D_,2.6);F.box('zp_pink',-w,w,0,D_,0,2.16,'xXyY',res=.12);F.box('zp_white',-w-.06,w+.06,-.06,D_+.06,2.16,2.52,'xXyYzZ',res=.12);F.box('zp_dark',-w+.3,w-.3,.3,D_-.3,2.52,2.95,'xXyYZ')
for i,(G,h) in enumerate(faces(F,w,D_)):
    pic(G,'kiosk3',0,-.066,2.18,1.6,.32,'zp_lit')
    if i>1:G.box('zp_shut',-h+.2,h-.2,-.03,0,.06,2.12,'xXyzZ',res=.12);[G.quad('zp_steel',(-h+.2,-.034,z),(2*h-.4,0,0),(0,0,.012)) for z in np.arange(.15,2.1,.09)]
    else:[G.box('zp_dark',x-.42,x+.42,-.03,0,.55,1.95,'xXyzZ') for x in(-1.1,)];pic(G,'ad2',-1.1,-.035,1.28,.76,.47,'zp_lit');pic(G,'ad4',-1.1,-.035,.70,.76,.47,'zp_lit');G.quad('zp_steel',(.55,-.003,0),(.02,0,0),(0,0,2.1))
# 흡연실: 낮은 흰 벽, 유리창, 위쪽 환기 루버
def glassroom(F,w,D_,zl,zt,zf,name,n,m):
    S_=faces(F,w,D_);F.quad('zp_floorb',(-w,0,.012),(2*w,0,0),(0,D_,0),res=.12,uvm=1.6);F.quad('zp_white',(-w,D_,zt),(2*w,0,0),(0,-D_,0),res=.14)
    for i,(G,h) in enumerate(S_):
        G.box('zp_white',-h,h,-.0,.08,0,zl,'yYZ',res=.12);G.box('zp_white',-h,h,0,.08,zt,zf,'yYz',res=.12);k=n if i<2 else m
        for j in range(k+1):x=-h+2*h*j/k;G.box('zp_steel',x-.035,x+.035,-.01,.09,zl,zt,'xXyY')
        G.box('zp_steel',-h,h,-.015,.095,zl,zl+.05,'yYZz');G.box('zp_steel',-h,h,-.015,.095,zt-.06,zt,'yYz')
        G.quad('kglasst',(-h,.03,zl),(2*h,0,0),(0,0,zt-zl));G.quad('kglasst',(h,.04,zl),(-2*h,0,0),(0,0,zt-zl))
    F.quad('zp_dark',(-w,0,zf),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,zf)
    for x in(-w*.45,w*.45):
        for y in np.arange(1.,D_-.6,2.):F.quad('zp_glow',(x-.3,y+.6,zt-.004),(.6,0,0),(0,-.6,0));p=F.p((x,y+.3,zt-.05));lamp(*p,8)
    return S_
F,w,D_=room(60.3,66.,-2.2,.75);S_=glassroom(F,w,D_,.78,2.25,2.55,'staff',2,4)
for G,h in S_:
    for z in np.arange(2.62,3.5,.11):G.box('zp_white',-h,h,-.01,.05,z,z+.07,'yYzZ')
    for x in(-h,h):G.box('zp_steel',x-.04,x+.04,0,.08,2.55,3.52,'xXyY')
pic(S_[0][0],'staff',0,-.012,2.28,1.05,.233,'zp_lit');pic(S_[3][0],'staff',-1.2,-.012,2.28,1.05,.233,'zp_lit')
for y in(1.2,2.85,4.5):                                                  # 재떨이 받침
    F.box('zp_slate',-.28,.28,y-.28,y+.28,0,.82,'xXyY');F.box('zp_steel',-.31,.31,y-.31,y+.31,.82,.88,'xXyYzZ')
for x in(-w+.12,w-.12):F.tube('zp_steel',[(x,.4,.95),(x,D_-.4,.95)],.025,8)
# 계단 북쪽 끝의 낮은 상자와 도시락 가게(지어낸 이름)
F,w,D_=room(81.62,83.1,-1.5,1.5);F.box('zp_white',-w,w,0,D_,0,.95,'xXyYZ',res=.12);block(F,-w,w,0,D_,1.0);SOLIDZ.pop()
F2_,w2_,D2_=F,w,D_
F,w,D_=room(83.1,89.2,-2.15,2.15);F.box('zp_white',-w,w,0,D_,0,2.75,'xXyY',res=.12);F.box('zp_slate',-w-.03,w+.03,-.03,D_+.03,2.75,2.9,'xXyYzZ');block(F,-w,w,0,D_,2.9)
q=SOLIDZ.pop();a_=[W2p(F2_,-w2_,0),W2p(F2_,w2_,0),W2p(F2_,w2_,D2_)]
SOLIDZ.append(np.array([*a_,q[1],q[2],q[3],q[0],W2p(F2_,-w2_,D2_)]))                      # 두 덩어리를 한 외곽으로
S_=faces(F,w,D_)
for G,h in S_[2:]:[G.quad('zp_steel',(x,-.003,0),(.012,0,0),(0,0,2.75)) for x in np.arange(-h+.6,h,.6)]
G,h=S_[2];pic(G,'ad0',h-.8,-.006,1.0,1.1,.68);G,h=S_[0];pic(G,'ad7',-1.5,-.006,1.2,1.1,.68)
G,h=S_[1];G.box('zp_orange',-h,h,-.05,0,2.2,2.7,'xXyzZ');pic(G,'shop4',0,-.056,2.24,2.1,.42,'zp_lit');[G.box('zp_orange',x-.09,x+.09,-.05,0,0,2.2,'xXy') for x in(-h+.09,h-.09)];G.box('zp_shut',-h+.2,h-.2,-.03,0,.05,2.18,'xXyz',res=.12);[G.quad('zp_steel',(-h+.2,-.034,z),(2*h-.4,0,0),(0,0,.012)) for z in np.arange(.15,2.15,.09)]
# 대합실: 유리방, 주황 의자
F,w,D_=room(98.5,104.9,-1.2,1.9);S_=glassroom(F,w,D_,.78,2.15,2.9,'room',2,4)
pic(S_[0][0],'room',0,-.012,2.35,1.35,.30,'zp_lit');pic(S_[1][0],'room',0,-.012,2.35,1.35,.30,'zp_lit')
pic(S_[2][0],'timet',.9,-.012,.10,.95,.63);pic(S_[2][0],'nosm',-.2,-.012,.12,.50,.62);pic(S_[3][0],'timet',.4,-.012,.10,.95,.63)
G=S_[0][0];G.box('zp_steel',-.02,.02,-.03,0,0,2.15,'xXy');[G.box('zp_steel',x-.02,x+.02,-.06,-.02,.9,1.5,'xXyYzZ') for x in(-.12,.12)]
for x,n in((-w+.14,1),(w-.14,-1)):
    x0,x1=sorted((x,x+n*.42));F.box('zp_bench',x0,x1,.9,D_-.5,.40,.46,'xXyYzZ');a_,b_=sorted((x,x+n*.05))
    for z in(.62,.78,.94):F.box('zp_bench',a_,b_,.9,D_-.5,z,z+.10,'xXyYzZ')
    [F.box('zp_dark',x0+.05,x1-.05,y,y+.05,0,.40,'xXyY') for y in(1.2,D_/2,D_-.9)]
G=S_[1][0];F_=PR.Fr(B,G.p((.3,-.95,0))[:2],-G.ey[:2],Z0);F_.box('zp_slate',-.62,.62,0,.8,0,1.95,'xXyYZ',res=.12);pic(F_,'menu',0,-.006,1.0,1.0,.48,'zp_lit');block(F_,-.62,.62,0,.95,1.95)
# 공사 가벽 둘
def hoard(y0,y1,a,b,h,ks):
    F,w,D_=room(y0,y1,a,b);F.box('zp_white',-w,w,0,D_,0,h,'xXyY',res=.14);F.quad('zp_dark',(-w,0,h),(2*w,0,0),(0,D_,0));F.box('zp_steel',-w-.02,w+.02,-.02,D_+.02,h,h+.04,'xXyYZz');block(F,-w,w,0,D_,h+.2)
    for i,(G,m) in enumerate(faces(F,w,D_)):
        [G.quad('zp_steel',(x,-.003,0),(.016,0,0),(0,0,h)) for x in np.arange(-m+1.35,m-.2,1.4)]
        for x in(-m+.03,m-.21):[G.quad('zp_green',(x,-.005,z),(.18,0,0),(0,0,.15)) for z in np.arange(.08,h-.2,.3)]
        for x,k,b_,g in ks[i]:pic(G,k,x,-.006,1.0,b_,g)
    return F,w,D_
N_=[(0,'noti',1.1,1.1)]
F,w,D_=hoard(113.,131.6,-2.5,2.5,2.35,[N_,N_,[(-6.6,'ad5',2.,1.24),(-4.3,'ad3',2.,1.24),(2.,'bus2',.95,.56),(6.5,'noti',.9,.9)],[(-6.5,'noti',.9,.9),(-1.2,'bus2',.95,.56),(3.8,'ad6',2.,1.24)]])
for x in(-1.7,1.7):[F.tube('zp_steel',[(x,y,2.35),(x,y,3.7)],.045,10) for y in(1.6,5.6,10.2,14.6)]
F,w,D_=hoard(137.,145.8,-1.75,2.05,2.2,[N_,[(-1.,'noti',.9,.9)],[(-2.8,'ad1',1.6,.99),(1.5,'noti',.9,.9)],[(-1.,'bus2',.95,.56),(2.4,'noti',.9,.9)]])
F.box('zp_tarp',-w+.12,w-.12,.12,D_-.12,2.24,3.45,'xXyYZ',res=.2)
# 가벽 북쪽의 쓰레기 보관함과 초록 상자
G=PR.Fr(B,F.p((-.75,D_+.95,0))[:2],F.ey[:2],Z0);P=[(.06,.10),(.88,.10),(.88,.75)]+[(.47+.41*np.cos(t),.75+.32*np.sin(t)) for t in np.linspace(0,np.pi,9)][1:-1]+[(.06,.75)];G.prism('zp_tarp',P,-.85,.85);G.box('zp_steel',-.3,.3,-.0,.05,.78,.82,'xXyzZ');block(G,-.85,.85,0,.92,1.1)
for i,x in enumerate((-1.45,-1.95)):G.box('zp_green',x-.22,x+.22,.15,.75,.12,.72,'xXyYZ');G.box('zp_white',x-.23,x+.23,.13,.77,.72,.80,'xXyYzZ')
block(G,-2.2,-1.2,.1,.8,1.)
# 북쪽 계단: 낮은 흰 가벽
F=SF['N4'];hw=STR['N4'][2];L=STR['N4'][3]
for s in(-1,1):
    G=PR.Fr(B,W2p(F,s*(hw+WT),5.1),s*F.ex[:2],Z0);[G.quad('zp_green',(x,-.005,.86),(.28,0,0),(0,0,.14)) for x in np.arange(-4.9,4.9,.62)];pic(G,'ad4',-1.5,-.006,.18,1.05,.65)
# 양 끝
a=np.array(SB4.exterior.coords[:-1]);E0,E1,T1,T0=a
if not SOUTH:fence([(float(WE4(PY6)),PY6),(E0[0],PY6)]);fence([(E1[0],PY6),(float(EE4(PY6)),PY6)])
if SOUTH:                                                                # 계단 서쪽의 좁은 틈은 막는다
    for p in(E0,T0):s_=-.1 if p is E0 else .1;fence([(float(WE4(p[1]+s_)),p[1]+s_),(p[0],p[1]+s_)])
    SOLIDZ.append(np.array(orient(Polygon([(float(WE4(E0[1]-.1)),E0[1]-.1),(E0[0]+.02,E0[1]-.1),(T0[0]+.02,T0[1]+.1),(float(WE4(T0[1]+.1)),T0[1]+.1)])).exterior.coords[:-1]))
for a,b,u0,u1,h in((193.,198.4,1.2,5.6,3.2),(198.6,201.6,1.2,5.6,3.95),(204.8,207.4,2.0,4.3,4.6)):                       # 울타리 너머의 관계자 건물(자리와 높이는 점군, 생김새는 추정)
    y=(a+b)/2;d=DR(y);n=np.array([d[1],-d[0]]);B.box('zp_wall',(float(WE4(y))+(u0+u1)/2,y,Z0),n*(u1-u0)/2,d*(b-a)/2,h,res=.25,uvm=3.2);B.box('zp_dark',(float(WE4(y))+(u0+u1)/2,y,Z0+h),n*((u1-u0)/2+.08),d*((b-a)/2+.08),.10,res=.4)
x0,x1=float(WE4(PY7)),float(EE4(PY7));F=PR.Fr(B,((x0+x1)/2,PY7),(0,-1),Z0);w=(x1-x0)/2;F.box('zp_white',-w,w,0,.12,0,2.5,'xXyYZ',res=.12);ccl([(x0,PY7),(x1,PY7)],Z0,Z0+3);[F.quad('zp_steel',(x,-.004,0),(.02,0,0),(0,0,2.5)) for x in np.arange(-w+.7,w,.95)];pic(F,'danger',0,-.008,1.1,1.1,.65)
# 의자, 노선도판, 자판기
_m=M15;M15=M9
for y in(94.6,155.,165.):bench(y)
ttable(109.6);ttable(160.5);M15=_m
furn('vending_white',float(M9(91.6))-1.2,90.0,0,1,1.2,.85) if 0 else None;furn('bins_3',float(M9(135.8)),136.45,0,-1,1.3,.6)
# 바닥 표시
for y in np.arange(49.,182.,5.):
    for m,e,s in(('A',WE4,1),('C',EE4,-1)):
        for q in(-.55,.55,-1.0,1.0):
            w=2.1;P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(w,0),(w,.05),(1.55,.05))]).buffer(0).difference(ALLH4.buffer(.2))
            if P.area>.02:F4.put('zp_mark',P,1.,'xy',.003)
for k in('D4','N4'):
    F=SF[k];hw=STR[k][2]
    for e in(WE4,EE4):
        c=W2p(F,0,-.46);n=1 if e is WE4 else -1;x=float(e(c[1]));P=box(min(c[0]-n*hw,x+n*1.42),c[1]-.15,max(c[0]-n*hw,x+n*1.42),c[1]+.15).difference(ALLH4).difference(sq(F,-hw,hw,-.62,-.30));F4.put('zp_tac',P,.3,'xy',.003)
