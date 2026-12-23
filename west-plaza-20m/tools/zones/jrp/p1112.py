# 11·12번선 승강장에만 있는 것: 안내판, 에스컬레이터, 매점, 공사 울타리, 북쪽 끝. 자리는 사진 각도로 계산(북쪽 y 190 위는 추정)
M11=mid(WE3,EE3);PF3=(WE3,EE3)
def hang3(*a,**k):hang(*a,**{**k,'PE':PF3})
for q,o_ in COLY3:coldress(WE3,EE3,q,o_,'hira2')
for y in(55.5,87.,154.,196.,222.):
    c=float(M11(y));d=DR(y);hang3('n12','n12',c-1.75,y,2.05,.47,2.86,.14);hang3('n11','n11',c+1.75,y,2.05,.47,2.86,.14);hang3('clock','clock',c,y,.52,.52,2.84,.12);hang3('sta3','sta4',c,y+8.5,1.9,.463,2.8,.12,d=(-d[1],d[0]))
for y in(66.5,128.5,206.):hang3('o1112','o1112',float(M11(y)),y,4.0,.433,2.9)
for y in(44.5,71.,96.,126.,161.,192.):
    for e,s,k in((WE3,1,'b12'),(EE3,-1,'b11')):x=float(e(y))+s*1.9;hang3(k,k,x,y,1.7,.196,2.62,.09)
for y in(83.,146.,214.):hang3('ex_s','ex_n',float(M11(y)),y,4.2,.34,2.9)
hang3('up','ex_n',float(M11(45.6)),45.6,3.6,.40,2.95)
for k in('D3','N3'):F=SF[k];c=W2p(F,0,-.9);hang3('ex_s','dn',c[0],c[1],3.2,.29,2.95,.10,d=-F.ey[:2] if F.ey[1]<0 else F.ey[:2])
c=W2p(FE3,0,-1.);hang3('dn','ex_n',c[0],c[1],2.6,.26,2.95,.10,d=-FE3.ey[:2])
def down1(F,hw,L,pm='zp_wall'):
    """내려가는 에스컬레이터 한 줄. 위쪽만 보이고 입구는 점검 울타리로 막음"""
    r,t=.20,.346;x0,x1=-hw+.14,hw-.14;F.quad('zp_steel',(-hw,0,-.001),(2*hw,0,0),(0,.9,0),res=.12)
    for i in range(14):y=.9+i*t;F.quad('zp_step',(x1,y,-(i+1)*r),(x0-x1,0,0),(0,0,r),res=.12,uvm=.6);F.quad('zp_step',(x0,y,-(i+1)*r),(x1-x0,0,0),(0,t,0),res=.12,uvm=.6);F.quad('zp_ymark',(x0,y+.002,-(i+1)*r+.004),(x1-x0,0,0),(0,.03,0))
    for x in(x0-.02,x1+.02):
        F.prism('zp_steel',[(-.15,-.4),(-.15,.75),(.0,.92),(.8,.92),(.9+14*t,.92-14*r),(.9+14*t,-.3-14*r),(.9,-.3)][::-1],x-.02,x+.02);F.tube('zp_dark',[(x,-.12,.05),(x,-.20,.45),(x,-.12,.86),(x,.05,.95),(x,.8,.95),(x,.9+14*t,.95-14*r)],.035,8)
    for s in(-1,1):
        G=PR.Fr(B,W2p(F,s*hw,0),-s*F.ex[:2],Z0);sg=1 if G.ex[:2]@F.ey[:2]>0 else -1;wpoly(G,'zp_white',Polygon([(sg*a,z) for a,z in((0,-.3),(6.,-3.2),(L,-3.2),(L,1.05),(0,1.05))]).buffer(0),0,3.2,.12)
        a,b=(hw,hw+WT) if s>0 else(-hw-WT,-hw);F.box(pm,a,b,0,L+WT,0,1.05,'yXx'.replace('x' if s>0 else 'X',''),res=.12,uvm=1.4);F.box('zp_steel',a-.03,b+.03,-.03,L+WT,1.05,1.10,'xXyYZz');F.tube('zp_steel',[((a+b)/2,0,1.15),((a+b)/2,L+WT,1.15)],.035,10)
        F.tube('zp_steel',[(s*(hw+.45),0,0),(s*(hw+.45),0,.95),(s*(hw+.45),-1.5,.95),(s*(hw+.45),-1.5,0)],.025,8) if s<0 else None
    F.quad('zp_dark',(-hw,5.9,-3.4),(2*hw,0,0),(0,0,2.));F.quad('zp_white',(-hw,L,-1.4),(2*hw,0,0),(0,0,2.45),res=.12);F.quad('zp_white',(-hw,L,-1.4),(2*hw,0,0),(0,5.9-L,0),res=.2)
    F.box(pm,-hw-WT,hw+WT,L,L+WT,0,1.05,'Y',res=.12,uvm=1.4);F.box('zp_steel',-hw,hw,L-.03,L+WT+.03,1.05,1.10,'yYZz')
    F.box('zp_white',-hw+.05,hw-.05,-.62,-.57,.1,1.15,'xXyYzZ');[F.box('zp_steel',x-.02,x+.02,-.62,-.57,0,.1,'xXyY') for x in(-hw+.2,hw-.2)];pic(F,'danger',0,-.625,.2,1.2,.74);block(F,-hw-WT,hw+WT,-.65,L+WT,2.2)
    block(F,-hw-.50,-hw-.40,-1.5,0,1.1)
down1(FE3,ESC3[2],ESC3[3])
G=PR.Fr(B,W2p(FE3,0,ESC3[3]+WT),FE3.ey[:2],Z0);pic(G,'nosm',0,-.006,.35,.42,.52)
# 매점(지어낸 이름): 남쪽 계단 끝 뒤, 밤처럼 셔터가 내려져 있음
y0,y1=76.10,78.60;d=DR(77.3);c=float(M11(77.35));F=PR.Fr(B,(c,y0),-d,Z0);w,D_=2.0,2.5;block(F,-w,w,0,D_,2.5)
q=SOLIDZ.pop();SOLIDZ.append(np.concatenate([[a+(b-a)*i/8 for i in range(8)] for a,b in zip(q,np.roll(q,-1,0))]))       # 남쪽 면 앞이 계단이라 밀어 보기 검사에서 뺀다(15·16번선 매점과 같은 까닭)
F.box('zp_white',-w,w,0,D_,0,2.12,'xXyY',res=.12);F.box('zp_teal',-w-.05,w+.05,-.05,D_+.05,2.12,2.46,'xXyYz',res=.12)
for i in range(6):z=2.46+i*.105;F.box('zp_navy',-w-.05,w+.05,-.05,D_+.05,z,z+.075,'xXyYzZ',res=.2)
F.box('zp_dark',-w,w,.0,D_,2.46,3.06,'xXyYZ');G=PR.Fr(B,F.p((0,D_,0))[:2],d,Z0);pic(G,'kiosk2',0,-.055,2.13,1.85,.32,'zp_lit');pic(F,'kiosk2',0,-.055,2.13,1.85,.32,'zp_lit');pic(F,'icons',0,-.006,1.35,2.6,.709)
G.box('zp_shut',-w+.25,w-.25,-.03,0,.10,2.10,'xXyzZ',res=.12);[G.quad('zp_steel',(-w+.25,-.034,z),(2*w-.5,0,0),(0,0,.012)) for z in np.arange(.18,2.08,.09)]
for s in(-1,1):
    H_=PR.Fr(B,F.p((s*w,D_/2,0))[:2],s*F.ex[:2],Z0);sg=1 if H_.ex[1]>0 else -1;pic(H_,'board',sg*.65,-.006,.95,1.08,1.0);H_.box('zp_shut',-sg*.60-.5,-sg*.60+.5,-.03,0,.95,2.08,'xXyzZ',res=.12);H_.box('zp_dark',-D_/2,D_/2,-.01,0,0,.18,'yZ')
# 공사 울타리: 흰 가벽으로 둘러싼 자리(안은 비어 있고 들어갈 수 없음)
d=DR(114.5);F=PR.Fr(B,(float(M11(108.6)),108.6),-d,Z0);w,D_,h=1.50,11.9,2.1;F.box('zp_white',-w,w,0,D_,0,h,'xXyY',res=.14);F.quad('zp_dark',(-w,0,h),(2*w,0,0),(0,D_,0));F.box('zp_steel',-w-.02,w+.02,-.02,D_+.02,h,h+.04,'xXyYZz');block(F,-w,w,0,D_,h+.3)
for s,n in((-1,4),(1,4)):
    H_=PR.Fr(B,F.p((s*w,D_/2,0))[:2],s*F.ex[:2],Z0);[H_.quad('zp_steel',(x,-.003,0),(.018,0,0),(0,0,h)) for x in np.arange(-D_/2+.95,D_/2,.95)]
    for x,k,b,g in((-4.3,'bus2',.95,.56),(-2.7,'noti',.9,.9),(-1.3,'ad5',1.1,.68),(1.5,'noti',.9,.9),(3.9,'bus2',.95,.56)):pic(H_,k,s*-x,-.006,1.0,b,g)
    for x in(-D_/2+.03,D_/2-.21):[H_.quad('zp_green',(x,-.005,z),(.18,0,0),(0,0,.14)) for z in np.arange(.08,2.,.28)]
for y in(0,D_):
    H_=PR.Fr(B,F.p((0,y,0))[:2],-F.ey[:2] if y==0 else F.ey[:2],Z0);pic(H_,'noti',0,-.006,.7,1.1,1.1);[H_.quad('zp_steel',(x,-.003,0),(.018,0,0),(0,0,h)) for x in(-.75,.75)];[H_.quad('zp_green',(x,-.005,z),(.18,0,0),(0,0,.14)) for x in(-w+.03,w-.21) for z in np.arange(.08,2.,.28)]
for a,b in((-1.72,3.),(1.72,6.5),(-1.72,9.)):                            # 주황 고깔
    p=F.p((a,b,0));B.lathe('zp_orange',p[0],p[1],[(.17,Z0),(.17,Z0+.03),(.12,Z0+.04),(.025,Z0+.62),(.001,Z0+.63)],14)
for a in(-1.1,.6):F.tube('zp_steel',[(a,.4,h),(a,.4,3.6)],.03,8)
# 북쪽 계단: 동쪽의 흰 가벽과 초록 줄, 싸맨 기둥
F=SF['N3'];hw=STR['N3'][2];L=STR['N3'][3];s=1 if F.ex[0]>0 else -1;a,b=sorted((s*(hw+.0),s*(hw+.75)));F.box('zp_white',a,b,-2.0,L+WT,0,2.2,'xXyYZ',res=.13);block(F,a,b,-2.0,L+WT,2.3)
for sd in(-1,1):
    G=PR.Fr(B,F.p(((a if sd<0 else b),-.2 if sd*s<0 else L/2-1,0))[:2],sd*F.ex[:2],Z0);[G.quad('zp_steel',(x,-.003,1.1 if sd*s<0 and 0 else 0),(.018,0,0),(0,0,2.2)) for x in(np.arange(-1.6,1.6,.9) if sd*s<0 else np.arange(-4.8,4.8,.95))]
    if sd*s>0:pic(G,'noti',-2.6,-.006,.8,1.1,1.1);pic(G,'bus2',0.,-.006,1.,1.2,.71);pic(G,'ad1',2.4,-.006,1.,1.3,.81)
G=PR.Fr(B,F.p(((a+b)/2,-2.,0))[:2],-F.ey[:2],Z0);[G.quad('zp_green',(-.36,-.004,z),(.2,0,0),(0,0,.16)) for z in np.arange(.1,2.1,.32)];pic(G,'bus2',.1,-.006,1.3,.42,.25)
for x,y in((-s*(hw+.45),-1.6),(-s*(hw+.45),5.),(-s*(hw+.45),10.)):F.box('zp_white',x-.16,x+.16,y-.16,y+.16,0,2.3,'xXyYZ',res=.12);F.box('zp_col',x-.08,x+.08,y-.08,y+.08,2.3,3.6,'xXyY');[F.box('zp_green',x-.163,x+.163,y-.163,y+.163,z,z+.17,'xXyY') for z in np.arange(.2,2.1,.4)];block(F,x-.16,x+.16,y-.16,y+.16,3.5)
# 남쪽 끝과 북쪽 끝
fence([(float(WE3(PY4)),PY4),(float(EE3(PY4)),PY4)])
for x in(-21.5,):F=PR.Fr(B,(x,PY4+.03),(0,1),Z0);pic(F,'danger',0,-.03,.45,.8,.47)
Yw=np.r_[np.arange(214.,PY5-1,3.),PY5]
for e,s in((WE3,1),(EE3,-1)):fence(np.c_[e(Yw)+s*1.45,Yw]);fence([(float(e(214)),214.),(float(e(214))+s*1.45,214.)])
SOLIDZ+=[np.array(orient(strip(WE3,sh(WE3,1.45),214.,PY5-.02)).exterior.coords[:-1]),np.array(orient(strip(sh(EE3,-1.45),EE3,214.,PY5-.02)).exterior.coords[:-1])]
x0,x1=float(WE3(PY5)),float(EE3(PY5));F=PR.Fr(B,((x0+x1)/2,PY5),(0,-1),Z0);w=(x1-x0)/2;F.box('zp_white',-w,w,0,.12,0,2.5,'xXyYZ',res=.12);ccl([(x0,PY5),(x1,PY5)],Z0,Z0+3);[F.quad('zp_steel',(x,-.004,0),(.02,0,0),(0,0,2.5)) for x in np.arange(-w+.7,w,.95)];pic(F,'danger',0,-.008,1.1,1.1,.65)
# 의자, 노선도판, 자판기, 쓰레기통
_m=M15;M15=M11
for y in(56.5,86.,132.,162.,203.):bench(y)
ttable(152.5);ttable(193.);M15=_m
furn('vending_white',float(M11(80.))-.0,79.25,0,1,1.2,.85) if 0 else None;furn('bins_3',float(M11(124.)),123.4,0,1,1.3,.6);furn('vending_red',float(M11(209)),207.6,0,-1,1.2,.85);furn('vending_white',float(M11(209)),208.6,0,1,1.2,.85)
# 바닥 표시
for y in np.arange(46.,210.,5.):
    for m,e,s in(('A',WE3,1),('C',EE3,-1)):
        for q in(-.55,.55,-1.0,1.0):
            w=2.6 if abs(q)<.8 else 2.2;P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(w,0),(w,.05),(1.55,.05))]).buffer(0).difference(ALLH3.buffer(.2))
            if P.area>.02:F3.put('zp_mark',P,1.,'xy',.003)
for F,hw in[(SF[k],STR[k][2]) for k in('D3','N3')]+[(FE3,ESC3[2])]:
    for e in(WE3,EE3):
        c=W2p(F,0,-.46);n=1 if e is WE3 else -1;x=float(e(c[1]));P=box(min(c[0]-n*hw,x+n*1.42),c[1]-.15,max(c[0]-n*hw,x+n*1.42),c[1]+.15).difference(ALLH3).difference(sq(F,-hw,hw,-.62,-.30));F3.put('zp_tac',P,.3,'xy',.003)
