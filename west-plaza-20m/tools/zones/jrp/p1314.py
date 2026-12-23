# 13·14번선 승강장에만 있는 것: 에스컬레이터, 안내판, 울타리, 대합실, 북쪽 끝
M13=mid(WE2,EE2)
def hang2(*a,**k):hang(*a,**{**k,'PE':PF2})
for k,ks,kn,o in(('D2','dn','ex_s',-.9),('N2','dn','ex_s',-.9),('C2','ex_n','dn',-1.)):
    F=SF[k];c=W2p(F,0,o);hang2(kn,ks,c[0],c[1],3.2,.29,2.95,.10,d=F.ey[:2] if F.ey[1]>0 else -F.ey[:2])
c=W2p(FE,0,-1.);hang2('dn','ex_n',c[0],c[1],3.2,.29,2.95,.10,d=-FE.ey[:2]);hang2('up','ex_n',float(M13(41.6)),41.6,3.6,.40,2.95)
# 에스컬레이터: 위쪽만 보이고, 입구는 점검 울타리로 막음
F=FE;hw,L=ESC[2],ESC[3];r,t=.20,.346
F.quad('zp_steel',(-hw,0,-.001),(2*hw,0,0),(0,.9,0),res=.12)
for s in(-1,1):
    x0,x1=(.08,hw-.12) if s>0 else(-hw+.12,-.08)
    for i in range(14):y=.9+i*t;F.quad('zp_step',(x1,y,-(i+1)*r),(x0-x1,0,0),(0,0,r),res=.12,uvm=.6);F.quad('zp_step',(x0,y,-(i+1)*r),(x1-x0,0,0),(0,t,0),res=.12,uvm=.6);F.quad('zp_ymark',(x0,y+.002,-(i+1)*r+.004),(x1-x0,0,0),(0,.03,0))
    for x in(x0-.02,x1+.02):
        P=[(-.15,-.4),(-.15,.75),(.0,.92),(.8,.92),(.9+14*t,.92-14*r),(.9+14*t,-.3-14*r),(.9,-.3)];F.prism('zp_steel',[(a,b) for a,b in P][::-1],x-.02,x+.02);F.tube('zp_blue',[(x,-.12,.05),(x,-.20,.45),(x,-.12,.86),(x,.05,.95),(x,.8,.95),(x,.9+14*t,.95-14*r)],.035,8)
for s in(-1,1):G=PR.Fr(B,W2p(F,s*hw,0),-s*F.ex[:2],Z0);sg=1 if G.ex[:2]@F.ey[:2]>0 else -1;wpoly(G,'zp_white',Polygon([(sg*a,z) for a,z in((0,-.3),(6.,-3.2),(L,-3.2),(L,1.05),(0,1.05))]).buffer(0),0,3.2,.12)
F.quad('zp_dark',(-hw,5.9,-3.4),(2*hw,0,0),(0,0,.0+2.0));F.quad('zp_white',(-hw,L,-1.4),(2*hw,0,0),(0,0,2.45),res=.12);F.quad('zp_white',(-hw,L,-1.4),(2*hw,0,0),(0,5.9-L,0),res=.2)
for s in(-1,1):x0,x1=(hw,hw+WT) if s>0 else(-hw-WT,-hw);F.box('zp_wall',x0,x1,0,L+WT,0,1.05,'yXx'.replace('x' if s>0 else 'X',''),res=.12,uvm=1.4);F.box('zp_steel',x0-.03,x1+.03,-.03,L+WT,1.05,1.10,'xXyYZz');F.tube('zp_steel',[((x0+x1)/2,0,1.15),((x0+x1)/2,L+WT,1.15)],.035,10)
F.box('zp_wall',-hw-WT,hw+WT,L,L+WT,0,1.05,'Y',res=.12,uvm=1.4);F.box('zp_steel',-hw,hw,L-.03,L+WT+.03,1.05,1.10,'yYZz')
G=PR.Fr(B,W2p(F,0,L+WT),F.ey[:2],Z0);pic(G,'bus',.7,-.006,.5,1.8,.30);pic(G,'nosm',-1.1,-.006,.35,.42,.52)
F.box('zp_white',-1.35,1.35,-.62,-.57,.1,1.15,'xXyYzZ');[F.box('zp_steel',x-.02,x+.02,-.62,-.57,0,.1,'xXyY') for x in(-1.2,1.2)];pic(F,'danger',0,-.625,.2,1.3,.80);block(F,-hw-WT,hw+WT,-.65,L+WT,2.2)
# 북쪽 계단: 흰 난간벽의 초록 줄
F=SF['N2'];hw=STR['N2'][2]
for s in(-1,1):
    x0,x1=(hw,hw+WT) if s>0 else(-hw-WT,-hw);[F.quad('zp_green',(x0-.0,-.033,z),(x1-x0,0,0),(0,0,.13)) for z in(.08,.34,.6,.86)]
    G=PR.Fr(B,W2p(F,s*(hw+WT),5.1),s*F.ex[:2],Z0);[G.quad('zp_green',(x,-.005,.88),(.28,0,0),(0,0,.14)) for x in np.arange(-4.9,4.9,.62)]
    for y in(.3,5.2,10.):F.box('zp_white',s*(hw+.45)-.07,s*(hw+.45)+.07,y-.07,y+.07,0,3.5,'xXyY');[F.box('zp_green',s*(hw+.45)-.073,s*(hw+.45)+.073,y-.073,y+.073,z,z+.17,'xXyY') for z in np.arange(.2,2.4,.4)];block(F,s*(hw+.45)-.09,s*(hw+.45)+.09,y-.09,y+.09,3.5)
# 울타리: 남쪽 끝, 계단 서쪽의 좁은 곳, 북쪽 양옆
a=np.array(SB2.exterior.coords[:-1]);E0,E1,T1,T0=a
fence([(float(WE2(E0[1])),E0[1]-.1),(E0[0],E0[1]-.1)]);SOLIDZ.append(np.array(orient(Polygon([(float(WE2(38.8)),38.8),(E0[0]+.02,38.8),(T0[0]+.02,T0[1])]+([(float(WE2(T0[1])),T0[1])] if SOUTH else [(T0[0]+.02,PY2),(float(WE2(PY2)),PY2)])+[(float(WE2(30.)),30.)])).exterior.coords[:-1]))
if SOUTH:fence([(float(WE2(T0[1]+.1)),T0[1]+.1),(T0[0],T0[1]+.1)])      # 계단 서쪽 좁은 틈의 남쪽 끝
else:fence([(T1[0],PY2),(float(EE2(PY2)),PY2)]);fence([(T1[0],T1[1]),(T1[0],PY2)]);SOLIDZ.append(np.array(orient(Polygon([(T0[0]-.02,PY2-.1),(T1[0],PY2-.1),(T1[0],T1[1]),(T0[0]-.02,T0[1])])).exterior.coords[:-1]))
Yw=np.r_[np.arange(236.,PY3-1,3.),PY3];Ye=np.r_[np.arange(214.,PY3-1,3.),PY3];fence(np.c_[WE2(Yw)+1.45,Yw]);fence(np.c_[EE2(Ye)-1.45,Ye]);fence([(float(WE2(236)),236.),(float(WE2(236))+1.45,236.)]);fence([(float(EE2(214)),214.),(float(EE2(214))-1.45,214.)])
SOLIDZ+=[np.array(orient(strip(WE2,sh(WE2,1.45),236.,PY3-.02)).exterior.coords[:-1]),np.array(orient(strip(sh(EE2,-1.45),EE2,214.,PY3-.02)).exterior.coords[:-1])]
x0,x1=float(WE2(PY3)),float(EE2(PY3));F=PR.Fr(B,((x0+x1)/2,PY3),(0,-1),Z0);w=(x1-x0)/2;F.box('zp_white',-w,w,0,3.,0,2.9,'xXyZ',res=.14);ccl([(x0,PY3),(x1,PY3)],Z0,Z0+3);F.box('zp_wall',-w-.02,w+.02,-.03,0,2.05,2.9,'xXyz',res=.12)
F.box('zp_steel',-.5,.5,-.05,0,0,2.05,'xXyZ');F.quad('zp_dark',(-.42,-.054,.95),(.84,0,0),(0,0,.95));pic(F,'nosm',1.0,-.01,.95,.36,.45);[F.box('zp_dark',a-.62,a+.62,-.02,0,1.05,1.95,'xXyzZ') for a in(-1.9,2.)]
# 화면 달린 자판기 두 대, 대합실
d=DR(224.);X=float(EE2(224.))-1.45-.55
for y in(226.6,228.0):
    F=PR.Fr(B,(X-.40,y),(-1,0),Z0);F.box('zp_dark',-.62,.62,0,.8,0,1.9,'xXyYZ');pic(F,'menu',0,-.006,.95,1.0,.72,'zp_lit');F.box('zp_steel',-.4,.4,-.02,0,.25,.42,'xXyzZ');block(F,-.62,.62,0,.8,1.9)
F=PR.Fr(B,(-46.95,212.9),(0,-1),Z0);w,D_=1.55,6.2
F.box('zp_white',-w-.05,w+.05,-.05,D_+.05,2.35,2.65,'xXyYzZ',res=.14);F.box('zp_steel',-w,w,0,D_,0,.12,'xXyYZ')
for x in(-w,0,w):[F.box('zp_steel',x-.03,x+.03,y-.03,y+.03,0,2.35,'xXyY') for y in((0,D_) if x==0 else(0,D_/3,2*D_/3,D_))]
for a,b in(((-w,0),(w,0)),((-w,D_),(w,D_)),((-w,0),(-w,D_)),((w,0),(w,D_))):
    for p,q in((a,b),(b,a)):F.quad('kglasst',(*p,.12),(q[0]-p[0],q[1]-p[1],0),(0,0,2.23))
pic(F,'ad3',0,-.02,1.15,1.5,.93,'zp_lit');[F.box('zp_blue',x-.2,x+.2,.9,D_-.6,.40,.46,'xXyYzZ') for x in(-1.1,1.1)];F.quad('zp_glow',(-.5,.6,2.33),(0,D_-1.2,0),(1.,0,0));block(F,-w,w,0,D_,2.5)
# 쓰레기통, 의자, 시각표
furn('bins_2',-44.6,141.5,0,-1,1.,.6);furn('bins_3',float(M13(75.5)),75.5,0,-1,1.3,.6);furn('vending_white',float(M13(76.8))-.62,76.8,0,1,1.2,.85);furn('vending_red',float(M13(76.8))+.62,76.8,0,1,1.2,.85)
_m=M15;M15=M13
for y in(56.,83.,131.,160.,204.):bench(y)
ttable(146.);ttable(196.);M15=_m
for y in np.arange(46.,232.,5.):
    for m,e,s in(('A',WE2,1),('C',EE2,-1)):
        if s<0 and y>210:continue
        for q in(-.55,.55,-1.0,1.0):
            w=2.75 if abs(q)<.8 else 2.3;P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(w,0),(w,.05),(1.55,.05))]).buffer(0).difference(ALLH2.buffer(.2))
            if P.area>.02:F2.put('zp_mark' if s>0 else 'zp_ymark',P,1.,'xy',.003)
for F,hw in[(SF[k],STR[k][2]) for k in('D2','C2','N2')]+[(FE,ESC[2])]:
    for e in(WE2,EE2):
        c=W2p(F,0,-.46);n=1 if e is WE2 else -1;x=float(e(c[1]));P=box(min(c[0]-n*hw,x+n*1.42),c[1]-.15,max(c[0]-n*hw,x+n*1.42),c[1]+.15).difference(ALLH2).difference(sq(F,-hw,hw,-.62,-.30));F2.put('zp_tac',P,.3,'xy',.003)
# 승강장들은 다른 구역을 거쳐야 오갈 수 있다. 외곽이 하나여야 해서 폭 3mm 띠로 잇는다
OUTZ=unary_union([strip(WE,EE,PY0+.02,PY1-.02),strip(WE2,EE2,PY2+.02,PY3-.02),strip(WE3,EE3,PY4+.02,PY5-.02),box(-58.5,205.0131,-49.,205.0161),box(-46.,165.0131,-33.,165.0161),strip(WE4,EE4,PY6+.02,PY7-.02),strip(WE5,EE5,PY8+.02,PY9-.02),box(-12.,160.0131,-2.,160.0161),box(-30.,165.0131,-19.,165.0161)])
