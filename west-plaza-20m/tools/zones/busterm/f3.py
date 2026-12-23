"""3층: 고속버스 내리는 곳, 택시 타는 곳, 관광 안내소, 남쪽 데크, 2층·4층과 잇는 계단과 에스컬레이터. 높이 0은 3층 바닥(해발 51.25: 점군에서 계산)"""
ZR=-.18;H4=6.23;Z2=-6.45;HW3,HR3,HK=4.0,4.75,5.35                                         # 차도(추정), 4층 바닥(점군), 2층 홀 바닥(점군), 보도 천장·차도 천장(추정), 데크 위 4층 바닥판 밑
DK=S('3outFl3');F3=S('3Fl3');RD=S('3outFl1')
RM=U_('3Sp24','3Sp37','3Sp32','3Sp39','3Sp38','3Sp13','3Sp20','3Sp47','3Sp12','3Sp41','3Sp3','3Sp0','3Sp28','3Sp29')
KIN=box(-44.5,-72.3,-33.2,-68.);K9=box(-44.5,-78.55,-34.6,-75.15);K12=box(56.4,-119.1,59.7,-105.6)
RM=unary_union([RM,K9,KIN.buffer(.0),K12,box(-62,-162,-50.05,-137.),box(-62,-162,-36.35,-151.55),box(-50.1,-151.7,-47.9,-149.6),box(-8.62,-150,64,-134.8),box(-62,-152,-49.9,-149.3)])
INFO=S('3Sp51').difference(box(-60,-152,-47.9,-149.45)).difference(box(-60,-160,-50.05,-130));INFO=max(polys(INFO),key=lambda p:p.area)
W3=F3.difference(RM).difference(INFO).difference(box(-31.35,-160,-8.6,-144.38)).difference(box(-36.4,-160,-31.,-149.6)).difference(box(-9,-170,70,-140))
W3=max(polys(W3.buffer(-.01)),key=lambda p:p.area).buffer(.012,join_style=2)
K14=box(-24.2,-155.9,-9.98,-152.8);K13=box(36.2,-161.25,54.2,-157.85);FST=box(37.7,-166.6,52.5,-161.28);GST=box(-48.3,-161.75,-38.3,-158.75);K15=box(-7.1,-147.95,8.1,-144.85)
PLN3=[PG(np.array(PL[k][0])).buffer(0) for k in('3outSp14','3outSp15','3outSp16')]
DKW=DK.difference(unary_union([K14,K13,FST,box(-48.4,-162.,-38.0,-158.6),box(-34.4,-157.4,-31.,-151.8),box(-7.1,-149.05,3,-144),box(33,-161.3,36.,-157) if 0 else K14]+PLN3)).buffer(-.01,join_style=2);DKW=max(polys(DKW),key=lambda p:p.area).buffer(.01,join_style=2)
RIM=[box(-25.1,-144.7,-18.05,-144.2),box(-17.05,-144.75,-10.05,-144.2)]
INDOOR=box(-31.75,-147.6,-31.1,-145.2)
# ---------- 바닥
flat('zb_tile3',W3,0,True,.2,4.,True);flat('zb_ddk',INFO,0,True,.15,3.6,True);flat('zu_beige',DKW,0,True,.25,3.6,True);flat('zu_dgrey',unary_union(RIM+[INDOOR]),.003,True,.3,1.,True)
flat('zb_road',RD.buffer(.02).difference(S('3Fl2')).difference(S('3Fl0')).difference(S('3Fl1')).difference(S('3Fl4')),ZR,True,.4,8.)
RMP=box(-10.5,-106.,15.35,-100.1);IS=[S('3Fl0'),S('3Fl2').difference(RMP),S('3Fl1'),S('3Fl4')]
def ledge(P_,top,um,z=0.):
    for g in polys(P_):
        if top:flat(top,g,z,True,.4,um)
        q=np.array(orient(g).exterior.coords)
        for a,b in zip(q,q[1:]):
            if np.hypot(*(b-a))>.02:wall('zu_beige',a,b,ZR,z,nrm_out(a,b),.4,3.,False)
for g in IS:ledge(g,'zu_beige',3.6)
gflat('zb_road',box(-37.,-106.,15.35,-100.1),lambda u,v:ZR+np.clip((11.7-np.asarray(u,float))*.1205,0,9),0,.4,8.)
c=np.array(orient(RD).exterior.coords)
for a,b in zip(c,c[1:]):
    if np.hypot(*(b-a))<.02 or a[0]>60.9 and b[0]>60.9:continue
    h=np.array(nrm_out(b,a));wall('zu_beige',a,b,ZR,0,h,.4,3.,False);q4('zb_white',[(*(a+h*.3),ZR+.006),(*(b+h*.3),ZR+.006),(*(b+h*.44),ZR+.006),(*(a+h*.44),ZR+.006)],(0,0,1))
for y in(-87.,-95.2,-114.,-122.4,-132.):dline('zb_white',((-40.,y),(16.,y-.2)),.14,ZR+.006)
# 길 밖으로 나가는 다리(동쪽)
BRG=box(61.,-144.,98.,-130.7);flat('zb_road',BRG,ZR,True,.5,8.);[wall('zb_wpan',(61.,v),(98.,v),-1.2,1.1,(0,h),.5,3.6,False,step=8.) for v,h in((-130.7,-1),(-130.6,1),(-144.,1),(-144.1,-1))];wall('zb_blk',(98.,-144.),(98.,-130.7),ZR,4.5,(-1,0),.6,3.,False);flat('zb_wpan',BRG,-1.2,False,1.,3.6);dline('zb_white',((61.,-137.3),(97.,-137.3)),.14,ZR+.006)
# ---------- 천장: 보도는 구멍 뚫린 금속판, 차도는 짙은 판
SLAB=box(-57.5,-144.4,61.3,-70.4).union(box(-50,-152.3,-31.4,-140)).difference(box(-48.4,-72.35,-33.5,-70.7)).difference(box(55.9,-119.2,60.2,-109.))
WC=unary_union([W3,K9]).buffer(.25,join_style=2).intersection(SLAB);RC=SLAB.difference(WC).difference(INFO.buffer(.1)).difference(box(-37.,-106.,1.,-99.8) if 0 else box(0,0,1,1)).difference(box(-62,-160,-49.9,-137.3)).difference(box(-9.,-150,64,-144.3)).difference(RM.buffer(-.1).intersection(box(40,-131,64,-70)))
flat('zb_perf',WC,HW3,False,.25,4.8)
for g in polys(RC):flat('zb_dk',g,HR3,False,.5,3.)
for g in polys(WC):
    q=np.array(orient(g).exterior.coords)
    for a,b in zip(q,q[1:]):
        if np.hypot(*(b-a))>.3 and RD.buffer(.4).contains(Point(*((a+b)/2))):wall('zb_wpan',a,b,HW3,HR3,nrm_out(a,b),.4,3.6,False)
for v in(-90.8,-99.4,-108.3,-117.8,-126.9,-137.4):bx('zb_wpan',-50.,44.,v-.5,v+.5,HR3-.75,HR3,'NSD',.5,3.6)
for u in(-40.,-28.5,-17.,-9.4,2.6,12.8,17.6,32.3):bx('zb_dk',u-.3,u+.3,-137.,-84.,HR3-.4,HR3,'EWD',None,3.)
for u in np.arange(-46,44,6.):
    for v in(-87.,-95.,-114.,-122.4,-132.):
        if RD.contains(Point(u,v)):bx('zu_white',u-.7,u+.7,v-.1,v+.1,HR3-.5,HR3-.42,'NSEW',None);q4('zb_lamp',[(u-.65,v-.08,HR3-.5),(u+.65,v-.08,HR3-.5),(u+.65,v+.08,HR3-.5),(u-.65,v+.08,HR3-.5)],(0,0,-1));LAMPS.append((*C(u,v),HR3-.55,8))
for u in np.arange(-55.5,61,3.6):
    for v in np.arange(-72.5,-143.8,-3.6):
        if W3.buffer(-.6).contains(Point(u,v)) and SLAB.contains(Point(u,v)):dlw(u,v,HW3,8,.12)
for i,(u,v) in enumerate(((-30.,-79.),(-10.,-77.),(8.,-73.),(-54.,-100.),(-54.,-130.),(-24.,-141.6),(-14.,-140.4),(52.,-101.))):p=C(u,v);(PR.smoke,PR.speaker,PR.cctv)[i%3](B,p[0],p[1],HW3)
# ---------- 기둥(실내지도)
seen=[]
for k in PL:
    if not k.startswith(('3Fi','3outFi')):continue
    q=np.array(PL[k][0]);u,v=(q.min(0)+q.max(0))/2;w=np.ptp(q[:,0])
    if any(np.hypot(u-a,v-b)<.4 for a,b in seen):continue
    seen.append((u,v));pt=Point(u,v);dk=DK.contains(pt);onr=RD.buffer(.3).contains(pt);wk=W3.buffer(.5).contains(pt) or DKW.contains(pt) or INFO.contains(pt);z1=HK if dk and v>-152.5 else 3. if dk else HR3 if onr and not W3.contains(pt) else HW3
    if not(wk or onr):continue
    if len(q)>6:rcol(u,v,(HK if v>-150 else 9.7) if dk else z1,.24,'zb_white');continue
    a=w/2+.05;bx('zb_wpan',u-a,u+a,v-a,v+a,-.1,HK if dk else z1,'NSEW',.2,3.6,True);bx('steel',u-a-.01,u+a+.01,v-a-.01,v+a+.01,-.1 if onr else 0,.14,'NSEWT');sol(box(u-a-.02,v-a-.02,u+a+.02,v+a+.02)) if wk else None
    if onr and not W3.buffer(.3).contains(pt):
        for d_,p_ in dict(E=(u+a,v),W=(u-a,v)).items():F=FR(*p_,d_,0);F.box('yellowm',-a,a,-.012,0,.3,1.5,'y');[F.box('zb_blk',-a,a,-.016,0,.3+.4*j,.5+.4*j,'y') for j in range(3)]
# ---------- 벽
def wfn(s,n,a,b):
    L=np.hypot(*(b-a));d=(b-a)/L;hv=(-d[1],d[0]);p=Point(s,n)
    if RD.buffer(.2).contains(p):return None
    if n>-70.8 and L>4:winwall(a,b,hv,HW3,full=True,step=2.);return None
    if K9.buffer(.06).contains(p) or KIN.buffer(.06).contains(p) or K12.buffer(.06).contains(p):return None
    if s<-57. and n<-90 and L>3:                                                          # 서쪽: 세로살 뒤에서 빛이 드는 벽(사진)
        x=s+.02;wall('zb_stage',(a[0],a[1]),(b[0],b[1]),.9,HW3,hv,None,3.,False);wall('zb_wpan',a+np.array(hv)*.3,b+np.array(hv)*.3,0,.95,hv,.2,3.6);q4('zb_white',[(*a,.95),(*b,.95),(*(b+np.array(hv)*.3),.95),(*(a+np.array(hv)*.3),.95)],(0,0,1),.3)
        for q,_ in split(a,b,.24):bx('zb_hub',q[0]+.1,q[0]+.28,q[1]-.02,q[1]+.02,.95,HW3,'NSE')
        return None
    if INFO.buffer(.08).contains(p):return None
    if DK.buffer(.1).contains(p) and n<-144:return None
    if s>61. :winwall(a,b,hv,HW3) if L>4 else None;return None if L>4 else ('zb_wpan',(3.6,3.6),0,HW3)
    return ('zb_wpan',(3.6,3.6),0,HW3)
rngw(W3,wfn)
# 차도 가장자리 울타리(타고 내리는 곳은 트임: 충돌면만)
c=np.array(orient(RD).exterior.coords)
for a,b in zip(c,c[1:]):
    L=np.hypot(*(b-a));h=np.array(nrm_out(a,b))
    if L<.02 or a[0]>60.8 and b[0]>60.8:continue
    m=(a+b)/2
    if not W3.buffer(.5).contains(Point(*m)):continue
    o=h*.12
    if L<4:solid(tuple(a+o),tuple(b+o),-.3,2.);bfence(a+o,b+o) if L>.6 and m[0]<44 else None
    else:
        gp=[(-30.,-24.),(-16.,-10.)] if m[1]>-84. and abs(h[0])<.2 else [(-28.,-21.),(-19.,-12.)] if m[1]<-136 else []
        solid(tuple(a+o),tuple(b+o),-.3,2.)
        for p,q in split(a,b,2.):
            if not any(x0<(p[0]+q[0])/2<x1 for x0,x1 in gp):bfence(p+o,q+o)
        for x0,x1 in gp:
            for x in(x0,(x0+x1)/2,x1):y=a[1]+o[1]+h[1]*.1;belt((x,y),(x+.001,y+.001)) if 0 else B.lathe('zb_orl',*C(x,y),[(.045,0),(.045,.8),(.001,.82)],10)
# 섬의 벽(경사로 둘레)
for v,h in((-99.9,1),(-106.15,-1)):wall('zb_wpan',(-37.,v),(8.,v),0,HR3,(0,h),.4,3.6,False,step=6.)
for v,h in((-100.1,-1),(-106.,1)):wall('zb_wpan',(-37.,v),(8.,v),ZR,HR3+1.6,(0,h),.4,3.6,False,step=6.)
wall('zb_wpan',(-37.,-106.2),(-37.,-99.9),0,HR3,(-1,0),.4,3.6,False)
# 차
def car(nm,u,v,deg,z=ZR):
    a=AJ+np.radians(deg);x,y=C(u,v);PP.place(B,nm,x,y,PP.facing(np.cos(a),np.sin(a)),z,False)
for nm,u,v,d in(('taxi_black',-14.,-85.6,180),('taxi_yellow',-21.,-85.6,180),('taxi_black',-28.,-85.6,180),('taxi_green',-6.,-94.4,0),('taxi_black',2.,-94.4,0),('taxi_yellow',10.,-94.4,0),('taxi_black',18.,-94.6,0)):car(nm,u,v,d)
coach(-20.,-135.2,0,1,ZR);coach(27.,-118.3,0,0,ZR);coach(-22.,-124.6,0,3,ZR) if 0 else None
# ---------- 남쪽 문: 도착 홀 -> 데크
def doors(u0,u1,v,dr,z1=HW3,zt=HK,mt='zb_blk'):
    for n_,h in((v+.06,1),(v-.06,-1)):wall('zb_wpan',(u0,n_),(u1,n_),2.9,z1 if h>0 else zt,(0,h),.25,3.6,False)
    bx('zb_hub',u0,u1,v-.07,v+.07,2.5,2.62,'NSDT');cu=[u0]+[x for d in dr for x in d]+[u1]
    for p,q in split((u0,0),(u1,0),1.7):
        for s in(1,-1):q4('kglasst',[(p[0],v+.012*s,2.62),(q[0],v+.012*s,2.62),(q[0],v+.012*s,2.9),(p[0],v+.012*s,2.9)],(0,s,0))
    for a,b in zip(cu[::2],cu[1::2]):
        solid((a,v),(b,v),0,2.8);sol(box(a,v-.05,b,v+.05))
        for p,q in split((a,0),(b,0),1.3):
            bx('zb_hub',p[0]-.035,p[0]+.035,v-.05,v+.05,0,2.5,'NSEW')
            for s in(1,-1):q4('kglasst',[(p[0],v+.012*s,.08),(q[0],v+.012*s,.08),(q[0],v+.012*s,2.5),(p[0],v+.012*s,2.5)],(0,s,0))
        bx('zb_hub',a,b,v-.05,v+.05,0,.08,'NST');bx('zb_hub',b-.035,b+.035,v-.05,v+.05,0,2.5,'NSEW')
doors(-31.35,-8.65,-144.4,[(-25.05,-18.1),(-17.05,-10.1)])
wall('zb_wpan',(-8.65,-144.4),(-8.65,-137.),0,HW3,(-1,0),.2,3.6)
for u in(-21.5,-13.5):wb(u,-144.34,'N',('yel','yel2')[u>-15],2.95,3.6,True)
hb(-20.,-142.,'E','yel',3.2,2.6,HW3,'arr3');hb(-12.,-139.4,'E','navy',3.2,2.6,HW3,'yel2');hb(-44.,-80.,'E','taxi',2.6,2.6,HW3,'navy');hb(-22.,-81.,'E','taxi',2.6,2.6,HW3,'yel2');hb(4.,-74.,'E','taxi',2.6,2.6,HW3,'navy');hb(-54.4,-112.,'N','arr3',2.6,2.6,HW3,'taxi');hb(53.,-104.,'N','navy',3.,2.6,HW3,'taxi')
F=FR(-26.2-.6,-143.95,'W',0) if 0 else None;wb(-8.6-.06,-140.,'W','map',1.,1.5,True);wb(-27.27,-137.0,'S','notaxi',.35,.55) if 0 else None
F=FR(-27.27,-137.9,'S',0);F.box('zb_dk',-.36,.36,-.03,0,1.0,2.9,'xXyzZ');ab(F,'notaxi',0,1.5,.60,1.12,-.035,True);F=FR(-40.45,-137.9,'S',0);ab(F,'notaxi',0,1.5,.60,1.12,-.035,True)
for u,v in((-29.8,-143.6),(-9.8,-143.5),(-26.2+7,-143.7) if 0 else (-17.55,-143.7)):x,y=C(u,v);B.lathe('zu_pot',x,y,[(.42,0),(.55,.7),(.48,.72),(.46,.6),(.001,.6)],20);clump('zt_leaf',(x,y,1.75),.72,1.15,420,np.random.default_rng(int(-u)),.12);B.tube('zt_trunk',[(x,y,.6),(x,y,1.4)],.05,6);g=Point(u,v).buffer(.58,quad_segs=3);sol(g)
_tb=tacb
def tacb(p,**k):[strip('zb_ddk',a,b,.62,cst(0),1.8,dz=.004,res=.6) for a,b in zip(p,p[1:])];_tb(p,**k)
_r=np.random.default_rng(5)
for _ in range(900):
    u,v=_r.uniform(-57,60),_r.uniform(-144,-71);u,v=round(u/.333)*.333,round(v/.333)*.333;h_=_r.random()<.75;g=box(u,v,u+(2.67 if h_ else .167),v+(.167 if h_ else 2.67))
    if W3.buffer(-.4).contains(g) and _<230:flat('zb_ddk',g,.003,True,.5,1.8)
tacb([(-21.6,-144.),(-21.6,-139.6),(-46.5,-139.4) if 0 else (-31.,-139.4),(-48.8,-139.)]);tacb([(-13.6,-144.),(-13.6,-139.6),(-21.6,-139.6)]);tacb([(-54.8,-134.),(-54.8,-82.)]);tacb([(-50.,-81.6),(-10.,-81.6)]);tacb([(-31.6,-73.8),(-31.6,-81.6)]);tacb([(-31.6,-73.8),(56.,-73.2)]);tacb([(53.,-73.2),(53.,-103.),(57.4,-104.4)])
for a in(-46.,-40.):bench((a,-83.0+.6),(a+3.,-82.4),'zt_cumaru')
bench((-56.4,-108.),(-56.4,-105.),'zb_blue');bench((-56.4,-102.),(-56.4,-99.),'zb_blue');liftd(-53.35,-76.7,'E');liftd(46.6-.02,-81.,'W') if 0 else None
# ---------- 관광 안내소(이름은 지어낸 것)
def ifn(s,n,a,b):
    if s>-31.6 and -149.7<n:return None
    if abs(n+140.6)<.2 and s>-50:return ('zb_white',(3.,3.),0,3.6)
    return ('zb_white',(3.,3.),0,3.6)
rngw(INFO,ifn,.15);flat('zb_dk',INFO,3.6,False,.25,3.);wall('zb_blk',(-49.9,-140.5),(-31.4,-140.5),0,HW3,(0,1),.3,3.,True)
F=FR(-31.33,-147.6,'E',0);wall('zb_blk',(-31.33,-144.4),(-31.33,-140.5),0,HW3,(1,0),.3,3.,True)
bx('zb_blk',-31.45,-31.3,-149.6,-144.4,2.5,3.6,'EWD',.3,3.);[bx('zb_blk',-31.44,-31.32,v-.05,v+.05,0,2.5,'NSEW') for v in(-149.55,-147.6,-146.4,-145.2,-144.5)]
for a,b in((-144.4,-145.2),(-147.6,-149.6)):
    for s in(1,-1):q4('kglasst',[(-31.38+.01*s,a,.05),(-31.38+.01*s,b,.05),(-31.38+.01*s,b,2.5),(-31.38+.01*s,a,2.5)],(s,0,0))
    solid((-31.38,a),(-31.38,b),0,2.6);sol(box(-31.42,b,-31.34,a))
F=FR(-31.3,-146.6,'E',0);ab(F,'info',0,2.72,4.4,.587,-.02,True);F=FR(-39.5,-140.45,'N',0);ab(F,'info',0,2.6,5.4,.72,-.02,True);[F.box('zb_dk',x-1.3,x+1.3,-.05,0,.3,2.4,'xXyzZ') for x in(-6.,-2.,2.,6.)];[ab(F,('scr','map','scr','plate')[i],x,.5,2.3 if i!=3 else 1.6,1.6,-.06,True) for i,x in enumerate((-6.,-2.,2.,6.))]
def ovalc(u,v,a,b,w=.55,h=.98):
    """둥근 흰 안내 창구"""
    t=np.linspace(0,2*np.pi,33);E=lambda r,s:np.stack([u+(a-r)*np.sign(np.cos(t))*np.abs(np.cos(t))**.75,v+(b-r)*np.sign(np.sin(t))*np.abs(np.sin(t))**.75],1);o,i=E(0,0),E(w,0)
    for p,q,r,s in zip(o,o[1:],i,i[1:]):
        n=np.array(nrm_out(p,q));q4('zb_white',[(*p,0),(*q,0),(*q,h),(*p,h)],(*n,0),.15,None,3.);q4('zb_white',[(*r,0),(*s,0),(*s,h),(*r,h)],(*-n,0),.2);q4('zb_cream',[(*(p+n*.05),h+.03),(*(q+n*.05),h+.03),(*s,h+.03),(*r,h+.03)],(0,0,1),.15,None,2.4);q4('zb_cream',[(*(p+n*.05),h),(*(q+n*.05),h),(*(q+n*.05),h+.03),(*(p+n*.05),h+.03)],(*n,0));solid(tuple(p),tuple(q),0,1.8)
    sol(orient(PG(o)));k=E(-.35,0);k2=E(1.0,0)
    for p,q,r,s in zip(k,k[1:],k2,k2[1:]):n=np.array(nrm_out(p,q));q4('zb_white',[(*p,2.95),(*q,2.95),(*q,3.6),(*p,3.6)],(*n,0),.2);q4('zb_white',[(*r,2.95),(*s,2.95),(*s,3.6),(*r,3.6)],(*-n,0),.2);q4('zb_white',[(*p,2.95),(*q,2.95),(*s,2.95),(*r,2.95)],(0,0,-1),.2)
    for j in range(0,32,3):m=(k[j]+k2[j])/2;dlw(*m,2.95,8,.07)
ovalc(-39.8,-145.2,4.2,2.0);F=FR(-40.,-149.4,'N',0);F=FR(-41.5,float(INFO.bounds[1])+.02,'N',0);ab(F,'scr',0,.75,4.6,2.45,-.05,True,(4,3));F.box('zb_blk',-2.36,2.36,-.045,0,.69,3.26,'xXyzZ')
for u in np.arange(-48.5,-32,2.4):
    for v in(-141.8,-143.4,-147.6):dlw(u,v,3.6,8,.08) if INFO.buffer(-.3).contains(Point(u,v)) else None
for u in(-46.4,-44.):putp('flyer_stand',u,-140.95,'S')
putp('flyer_board',-48.6 if 0 else -47.2,-141.0,'S') if 0 else None
# ---------- 데크: 흰 테두리, 난간, 둥근 화단
UND=DK.difference(unary_union([box(37.65,-167.,53.2,-157.7),box(-24.3,-156.,-8.8,-152.7),K13,FST,GST]))
c=np.array(orient(DK).exterior.coords)
for a,b in zip(c,c[1:]):
    L=np.hypot(*(b-a));m=(a+b)/2
    if L<.05:continue
    h=nrm_out(a,b);hh=np.array(h);t=m-hh*.3
    if m[1]<-157.7 or m[0]>16.6 and m[1]<-150 and h[0]>.5 or m[0]<-31.6 and m[1]<-158 :
        if any(g.buffer(.4).contains(Point(*m)) for g in(FST,K13)) or box(-48.6,-162.,-38.05,-158.5).contains(Point(*m)) :continue
        wall('zu_white',a,b,-.6,.12,h,.3,3.,False);grail([tuple(a-hh*.1),tuple(b-hh*.1)],cst(0),1.15,step=2.)
flat('zu_ceilg',UND.difference(box(-70,-150,70,-100)),-.6,False,.5,2.4)
for i,g in enumerate(PLN3):
    bed(g,.52,'zb_white',3.,'zt_ivy',cov=9.,seed=60+i,zmin=0.,zg=lambda u,v:0.);q=scat(g.buffer(-.8),.35,np.random.default_rng(90+i));[clump(('zt_leaf','zt_leaf2','zt_ivy')[j%3],(*C(u,v),.75),.5,.75,130,np.random.default_rng(int(j)),.11) for j,(u,v) in enumerate(q[::2])];[thin(u,v,2.6+.4*(j%2),1.1,500+10*i+j,'zt_leaf2' if j%2 else 'zt_leaf',.4,240,4) for j,(u,v) in enumerate(q[1::5][:6])]
for u,v in((-20.,-158.4),(9.,-156.6),(22.,-158.2)):bench((u,v),(u+2.6,v),'zt_cumaru')
tacb([(-21.6,-144.7),(-21.6,-150.2),(-26.4,-150.2),(-26.4,-154.4),(-24.6,-154.4)]);tacb([(-21.6,-150.2),(-9.8,-150.2)]);tacb([(-13.6,-144.7),(-13.6,-150.2)]);tacb([(-9.8,-150.2),(-9.8,-146.4),(-7.8,-146.4)])
# 건물 남쪽 벽(3층 가게 앞면과 4층 바깥), 데크 쪽
def fwall(a,b,h,z1,shop=None):
    wall('zb_wpan',a,b,3.2 if shop else 0,z1,h,.25,3.6,False,step=6.);solid(a,b,0,2.6)
    if shop:q4('zu_shelf%d'%shop[1],[(*a,.1),(*b,.1),(*b,2.7),(*a,2.7)],(*h,0),None,[(0,1),(np.hypot(b[0]-a[0],b[1]-a[1])/5.4,1),(np.hypot(b[0]-a[0],b[1]-a[1])/5.4,0),(0,0)],sub=(6,3));wall('zb_blk',a,b,2.7,3.2,h,.3,3.,False);wall('zb_dk',a,b,0,.1,h,None,3.,False);[bxl('zb_hub',p+(q-p)*0,p+(q-p)*.03,np.array(h)*.06,0,2.7) for p,q in split(a,b,1.5)]
fwall((16.7,-156.5),(36.2,-156.5),(0,-1),6.,('s',0));fwall((12.2,-150.5),(16.7,-150.5),(0,-1),HK);fwall((16.7,-150.5),(16.7,-156.5),(-1,0),6.,('s',1));fwall((2.2,-148.5),(12.2,-148.5),(0,-1),HK,('s',2));fwall((12.2,-148.5),(12.2,-150.5),(-1,0) if 0 else (-1,0),HK);fwall((2.2,-149.05),(2.2,-148.5),(-1,0),HK)
fwall((36.2,-157.7),(52.7,-157.7),(0,-1),6.);fwall((36.2,-156.5),(36.2,-157.8),(-1,0),6.)
wall('zb_wpan',(-7.05,-149.05),(2.2,-149.05),-.6,.3,(0,-1),.3,3.6,False);grail([(-7.05,-149.05),(2.2,-149.05)],cst(0),1.15)
# 4층 바깥(남쪽): 창 띠와 흰 판
def ext4(a,b,h,z0,z1):wall('zb_wpan',a,b,z0,H4+1.1,h,.4,3.6,False,step=6.);wall('zu_glassa',a,b,H4+1.1,H4+3.1,h,.5,(5.2,2.),False,step=6.);wall('zb_wpan',a,b,H4+3.1,z1,h,.4,3.6,False,step=6.)
ext4((-28.,-152.65),(16.6,-152.65),(0,-1),HK,H4+3.95);ext4((-37.,-157.5),(-27.6,-157.5),(0,-1),2.7,H4+4.35);ext4((-27.6,-157.5),(-27.6,-152.65),(1,0),HK,H4+4.35)
for z0,z1,m_ in((6.,7.,'zb_wpan'),(7.,10.2,'zu_glassb'),(10.2,11.4,'zb_wpan'),(11.4,14.6,'zu_glassa'),(14.6,18.6,'zu_wpanel')):wall(m_,(16.6,-156.55),(52.9,-156.55),z0,z1,(0,-1),.5,(5.2,3.4),False,step=8.);wall(m_,(16.6,-152.6),(16.6,-156.55),z0,z1,(-1,0),.5,(5.2,3.4),False);wall(m_,(52.9,-156.55),(51.6,-148.5),z0,z1,(1,0),.5,(5.2,3.4),False);wall(m_,(51.6,-148.5),(61.3,-148.5),z0,z1,(0,-1),.5,(5.2,3.4),False);wall(m_,(61.3,-148.5),(61.3,-131.),z0 if z0>6 else 5.,z1,(1,0),.5,(5.2,3.4),False,step=8.)
wall('zb_wpan',(16.6,-152.6),(16.6,-157),H4+3.,18.6,(-1,0),.5,3.6,False) if 0 else None;flat('zt_roof',box(15.5,-156.55,59.5,-70.7),18.6,True,2.,4.);flat('zb_wpan',box(16.6,-156.6,53.,-150.5),6.,False,.5,3.6) if 0 else None
wall('zb_wpan',(52.7,-157.7),(52.7,-150.),-.6,6.,(1,0),.4,3.6,False);wall('zb_wpan',(52.7,-148.6),(61.,-148.6),-.6,6.,(0,-1),.4,3.6,False);wall('zb_wpan',(61.05,-148.6),(61.05,-144.1),-.6,6.,(1,0),.4,3.6,False)
# 데크 위 4층 바닥판의 밑(에스컬레이터 우물은 뚫림)
flat('zb_cpan',box(-31.4,-152.65,16.7,-144.4).difference(box(-25.,-149.,8.,-144.4)).difference(box(-34,-160,-30.9,-151)),HK,False,.25,3.6);[wall('zb_wpan',a,b,HK,H4,h,.3,3.6,False) for a,b,h in(((-25.,-149.),(8.,-149.),(0,1)),((-25.,-144.46),(8.,-144.46),(0,-1)),((-25.,-149.),(-25.,-144.4),(1,0)),((8.,-149.),(8.,-144.4),(-1,0)))]
for u in np.arange(-29.4,15,3.6):dlw(u,-150.9,HK,8)
# 서남쪽 낮은 지붕(점군: 해발 55.2)과 계단탑
flat('zt_roof',box(-59.8,-157.3,-45.,-137.),3.95,True,1.,4.);[wall('zb_wpan',a,b,-.6,4.2,h,.4,3.6,False,step=6.) for a,b,h in(((-59.8,-157.35),(-36.4,-157.35),(0,-1)),((-59.8,-157.35),(-59.8,-137.),(-1,0)))];flat('zu_ceilg',box(-59.8,-157.35,-36.4,-150),-.6,False,.6,2.4)
# ---------- 계단과 에스컬레이터. 이름 LN: 걷기 검사가 오르내릴 줄
LN={}
def st1(n0,n1,sb,D,zb,zt,tr,side=(1,1),ug=None):
    L=stairs(sb,D,n0,n1,zb,zt,tr);s1=sb+D*L;zl=lambda s:zb+(zt-zb)*np.clip((s-sb)*D/L,0,1)
    for n,sd,k in((n0,1,side[0]),(n1,-1,side[1])):
        if not k:continue
        for a,b in zip((sb,)+tuple(sb+D*L*q for q in(.33,.66)),tuple(sb+D*L*q for q in(.33,.66,1.))):
            q4('zb_white',[(a,n,zl(a)-.55),(b,n,zl(b)-.55),(b,n,zl(b)+.32),(a,n,zl(a)+.32)],(0,-sd,0),.3,None,3.);q4('zb_white',[(a,n+sd*.03,zl(a)-.1),(b,n+sd*.03,zl(b)-.1),(b,n+sd*.03,zl(b)+.32),(a,n+sd*.03,zl(a)+.32)],(0,sd,0),.3,None,3.);q4('zb_white',[(a,n,zl(a)+.32),(b,n,zl(b)+.32),(b,n+sd*.03,zl(b)+.32),(a,n+sd*.03,zl(a)+.32)],(0,0,1))
            for o,s_ in((.005,1),(-.005,-1)):q4('kglasst',[(a,n+sd*.015+o,zl(a)+.34),(b,n+sd*.015+o,zl(b)+.34),(b,n+sd*.015+o,zl(b)+1.15),(a,n+sd*.015+o,zl(a)+1.15)],(0,s_,0))
            solid((a,n),(b,n),min(zl(a),zl(b))-.3,max(zl(a),zl(b))+2.)
        B.tube('zt_metal',M([(sb,n+sd*.015,zb+1.15),(sb+D*L*.5,n+sd*.015,(zb+zt)/2+1.15),(s1,n+sd*.015,zt+1.15)]),.035,8);B.tube('steel',M([(sb,n+sd*.12,zb+.86),(sb+D*L*.5,n+sd*.12,(zb+zt)/2+.86),(s1,n+sd*.12,zt+.86)]),.02,8)
    if ug:q4('zb_white',[(sb,n0,zb-.0),(s1,n0,zt-.55),(s1,n1,zt-.55),(sb,n1,zb-.0)],(0,0,-1),.4,None,3.)
    return s1
def lnd(u0,u1,v0,v1,z,und=True):
    g=box(u0,v0,u1,v1);flat('zu_beige',g,z,True,.3,3.6,True)
    if und:flat('zb_white',g,z-.4,False,.4,3.)
def slp(u0,u1,v0,v1,z):g=box(u0,v0,u1,v1);SL.append(g);rsd(z,True,g.buffer(.12,join_style=2))
SL=[]
# 서쪽 바깥 계단(2층 위 광장 -> 데크, 점군에서 계산)
G0=-4.50;s1=st1(-161.6,-159.1,-48.35,1,G0,-2.65,.32,ug=1);lnd(s1,-43.2,-161.6,-159.1,-2.65);s2=st1(-161.6,-159.1,-43.2,1,-2.65,0,.32,ug=1);colq(s2,-37.7,-161.6,-159.1,0.);LN['G']=[(-49.6,-160.3,G0),(-48.7,-160.3,G0),(s1+.1,-160.3,-2.65),(-43.5,-160.3,-2.65),(s2+.2,-160.3,0),(-36.,-160.3,0)];flat('zu_beige',box(s2,-161.6,-37.8,-159.1),0,True,.3,3.6)
for v,h in((-161.6,-1),(-159.1,1)):wall('zb_white',(s1,v),(-43.2,v),-3.1,-2.3,(0,h),.3,3.,False);grail([(s1,v-.03*h),(-43.2,v-.03*h)],cst(-2.65),1.15)
slp(-48.7,s2+.1,-161.6,-159.1,-2.2)
# 동쪽 바깥 계단
F0=-6.60;s1=st1(-166.35,-161.45,52.3,-1,F0,-2.75,.32,ug=1);lnd(43.,s1,-166.35,-161.45,-2.75);s2=st1(-166.35,-161.45,43.,-1,-2.75,0,.32,ug=1);colq(37.2,s2,-166.35,-161.45,0.);flat('zu_beige',box(37.6,-166.35,s2,-161.45),0,True,.3,3.6);LN['F']=[(54.4,-163.9,F0),(52.7,-163.9,F0),(s1-.1,-163.9,-2.75),(43.3,-163.9,-2.75),(s2-.2,-163.9,0),(35.6,-163.9,0)]
for v,h in((-166.35,-1),(-161.45,1)):wall('zb_white',(43.,v),(s1,v),-3.2,-2.4,(0,h),.3,3.,False);grail([(43.,v-.03*h),(s1,v-.03*h)],cst(-2.75),1.15)
slp(s2-.1,52.7,-166.35,-161.45,-3.)
def esc3(nm,st,D,ns,zt,zb,w=.5,skin=True,top=1.3):
    L=(zt-zb)/np.tan(np.radians(30));
    for i,n in enumerate(ns):escal(st,D,n,zt,zb,w)
    lo,hi=min(ns)-w-.27,max(ns)+w+.27;e=st+D*L;zl=lambda s:zt-np.clip((s-st)*D,0,L)*np.tan(np.radians(30))
    if skin:
        for n,h in((lo,-1),(hi,1)):
            for a,b in zip((st-D*1.3,st,st+D*L/2,e),(st,st+D*L/2,e,e+D*1.3)):q4('zb_white',[(a,n+.01*h,zl(a)-.75),(b,n+.01*h,zl(b)-.75 if b!=e+D*1.3 else zb-.05),(b,n+.01*h,zl(b)+.3),(a,n+.01*h,zl(a)+.3)],(0,h,0),.3,None,3.)
        q4('zb_white',[(st,lo,zt-.75),(e,lo,zb-.75),(e,hi,zb-.75),(st,hi,zt-.75)],(0,0,-1),.4,None,3.)
    LN[nm]=[(st-D*2.2,ns[0],zt),(st-D*.2,ns[0],zt),(e+D*.2,ns[0],zb),(e+D*2.2,ns[0],zb)];a,b=sorted((st-D*1.35,e+D*1.35));SL.append(box(a,lo,b,hi));return e
with frame((0.,0.),0.):
    esc3('K14',-23.1,1,(-153.6,-155.14),0,Z2);esc3('K13',39.8,1,(-158.75,-160.3),0,-6.58);esc3('K15',5.05,-1,(-145.68,-147.2),H4,0);esc3('K16',29.2,-1,(-146.1,-147.53,-148.96),H4,Z2,.45);esc3('K10',-46.3,1,(-71.55,),H4,0);esc3('K9',-36.9,-1,(-76.05,-77.6),0,-6.70)
with frame((0.,0.),90.):
    esc3('K12',-117.7,1,(-57.3,-58.84),H4,0);LK=LN['K12'];LN['K12']=[(-n,s,z) for s,n,z in LK];SL[-1]=box(56.5,-119.05,59.7,-105.5)
for g,z in zip(SL[2:],(-3.2,-3.2,3.1,0.,3.1,-3.3,3.1)):rsd(z,True,g.buffer(.05,join_style=2))
# 안쪽 계단(3층 데크 <-> 4층)
s1=st1(-156.55,-154.75,-36.6,-1,0,3.11,.33,side=(0,1));lnd(-45.,-43.1+.05,-156.55,-152.6,3.11,False);s2=st1(-154.6,-152.65,-43.05,1,3.11,H4,.33,side=(1,0));LN['L']=[(-35.2,-155.6,0),(-36.3,-155.6,0),(s1-.2,-155.6,3.11),(-44.,-155.6,3.11),(-44.,-153.6,3.11),(-43.2,-153.6,3.11),(s2+.15,-153.6,H4)]
for a,b,h in(((-36.4,-156.6),(-45.05,-156.6),(0,1)),((-45.05,-156.6),(-45.05,-152.6),(1,0)),((-45.05,-152.6),(-36.65,-152.6),(0,-1))):wall('zb_wpan',a,b,-.1,H4+3.4,h,.25,3.6)
colq(s1-.6,s1,-156.55,-154.7,3.11);colq(s2,-36.2,-154.6,-152.6,H4);flat('zb_tile',box(s2,-154.6,-36.6,-152.6),H4,True,.3,4.);slp(-45.,-36.3,-156.55,-152.6,3.);q4('zb_white',[(-43.05,-152.7,2.6),(s2,-152.7,H4-.4),(s2,-154.6,H4-.4),(-43.05,-154.6,2.6)],(0,0,-1),.4);wall('zb_wpan',(-36.6,-154.65),(-36.6,-152.6),2.4,H4,(1,0),.3,3.6,False);wall('zb_wpan',(-36.6,-154.65),(-36.6,-152.6),0,2.4,(1,0),.3,3.6);sol(box(-45.,-154.65,-36.5,-152.6)) if 0 else None
# 계단탑의 바깥면과 지붕
for a,b,h in(((-36.4,-156.66),(-45.11,-156.66),(0,-1)),((-45.11,-156.66),(-45.11,-152.55),(-1,0)),((-45.11,-152.55),(-36.65,-152.55),(0,1))):wall('zb_wpan',a,b,3.9,H4+3.4,h,.4,3.6,False)
flat('zt_roof',box(-45.11,-156.66,-36.4,-152.55),H4+3.4,True,.6,4.);flat('zb_cpan',box(-45.05,-156.6,-36.4,-152.6),H4+3.38,False,.4,3.6);[dlw(u,-154.6,H4+3.38,8) for u in(-43.6,-38.4)]
q4('zb_wpan',[(-43.05,-154.66,0),(-36.6,-154.66,0),(-36.6,-154.66,H4-.35),(-43.05,-154.66,2.65)],(0,-1,0),.3,None,3.6,True);flat('zu_beige',box(-45.,-154.76,-36.4,-154.55),0,True,.3,3.6)
LND=box(-36.5,-154.6,-34.4,-151.6)
# 에스컬레이터 벽: K9(북쪽 바깥), K16(3층을 지나는 닫힌 통), K14·K13의 데크 구멍 난간
for a,b,h in(((-50.,-78.5),(-34.5,-78.5),(0,1)),((-50.,-75.2),(-34.5,-75.2),(0,-1))):wall('zb_wpan',a,b,Z2-.3,HW3 if h[1]>0 else -.5,h,.25,3.6)
for a,b in(((-45.4,-75.1),(-34.6,-75.1)),((-34.55,-78.6),(-45.4,-78.6))):grail([a,b],cst(0),1.15)
grail([(-45.4,-75.1),(-45.4,-78.6)],cst(0),1.15);wall('zb_wpan',(-45.45,-78.5),(-45.45,-75.2),-.6,0,(-1,0),.3,3.6,False);flat('zb_cpan',box(-50.,-78.5,-45.45,-75.2),-2.6,False,.3,3.6);wall('zb_wpan',(-45.45,-78.5),(-45.45,-75.2),-2.6,-.6,(-1,0),.3,3.6,False) if 0 else None
grail([(-33.95,-72.45),(-44.7,-72.45)],cst(0),1.1);solid((-44.8,-72.45),(-44.8,-70.6),0,2.2)
for a,b in(((56.4,-106.9),(56.4,-119.1)),((59.75,-119.1),(59.75,-106.9))):solid(a,b,0,2.5)
wall('zb_wpan',(56.4,-119.15),(59.75,-119.15),0,3.8,(0,-1),.3,3.6);[wall('zb_white',a,b,HW3,H4,h,.3,3.,False) for a,b,h in(((55.9,-119.2),(60.2,-119.2),(0,1)),((55.9,-109.),(60.2,-109.),(0,-1)),((55.9,-119.2),(55.9,-109.),(1,0)),((60.2,-119.2),(60.2,-109.),(-1,0)),((-48.4,-72.35),(-33.5,-72.35),(0,1)),((-33.5,-72.35),(-33.5,-70.7),(-1,0)),((-48.4,-72.35),(-48.4,-70.7),(1,0)))]
for a,b in(((8.,-149.75),(31.,-149.75)),((8.,-145.32),(31.,-145.32))):
    h=1 if a[1]<-148 else -1;wall('zb_wpan',(18.4,a[1]),(30.7,a[1]),-.3,H4+0,(0,h),.25,3.6)
    zc=lambda u:np.clip(-3.55+(u-13.)*.57735,-2.05,9.);[q4('zb_wpan',[(p[0],a[1],Z2 if 0 else -2.05),(q[0],a[1],-2.05),(q[0],a[1],-.3),(p[0],a[1],-.3)],(0,h,0),.3,None,3.6,True) for p,q in split((5.6,0),(18.4,0),3.2)]
q4('zb_cpan',[(5.6,-149.75,-2.05),(5.6,-145.32,-2.05),(5.6,-145.32,.8),(5.6,-149.75,.8)],(1,0,0),.3,None,3.6);q4('zb_cpan',[(5.6,-149.75,.7),(12.5,-149.75,.7),(12.5,-145.32,.7),(5.6,-145.32,.7)],(0,0,-1),.3,None,3.6);[q4('zb_wpan',[(p,v,-.3),(q,v,-.3),(q,v,y1),(p,v,y0)],(0,h,0),.3,None,3.6) for v,h in((-149.75,1),(-145.32,-1)) for p,q,y0,y1 in((5.6,12.5,.7,.7),(12.5,18.4,.7,4.1))]
q4('zb_cpan',[(12.5,-149.75,.7),(22.4,-149.75,H4+.2),(22.4,-145.32,H4+.2),(12.5,-145.32,.7)],(0,0,-1),.25,None,3.6)
for s in(8.,11.5):[LAMPS.append((*C(s,v),.6,8)) for v in(-146.5,-148.5)];dlw(s,-147.5,.7,8)
for s in(15.,18.,21.):q4('zb_lamp',[(s-.1,-148.2,.7+(s-.1-12.5)*.579-.02),(s+.1,-148.2,.7+(s+.1-12.5)*.579-.02),(s+.1,-146.8,.7+(s+.1-12.5)*.579-.02),(s-.1,-146.8,.7+(s-.1-12.5)*.579-.02)],(.5,0,-1));LAMPS.append((*C(s,-147.5),.5+(s-12.5)*.579,8))
for a,b in(((-24.25,-152.72),(-10.,-152.72)),((-10.,-155.98),(-24.25,-155.98)),((-10.,-152.72),(-10.,-155.98))):grail([a,b],cst(0),1.15);
for a,b,h in(((-25.,-152.78),(-9.95,-152.78),(0,-1)),((-25.,-155.95),(-9.95,-155.95),(0,1)),((-9.95,-155.95),(-9.95,-152.78),(-1,0)),((-24.35,-155.95),(-24.35,-152.78),(1,0))):wall('zb_wpan',a,b,-2.05 if h[0]>=0 or 1 else 0,.05,h,.3,3.6,False)
flat('zu_beige',box(-24.4,-155.95,-24.2,-152.75),0,True,.3,3.6)
grail([(38.4,-161.3),(52.3,-161.3)],cst(0),1.15) if 0 else None;solid((36.3,-157.8),(54.,-157.8),-3,3.);solid((36.3,-161.35),(40.,-161.35),-3,2.4);flat('zu_beige',box(36.2,-161.4,38.5,-157.85),0,True,.3,3.6,True);wall('zb_wpan',(38.5,-161.4),(38.5,-157.85),-.6,0,(1,0),.3,3.6,False);wall('zb_wpan',(36.2,-157.8),(54.,-157.8),-1.4,0,(0,-1),.3,3.6,False)
flat('zu_beige',box(36.2,-166.6,37.7,-161.3),0,True,.3,3.6);grail([(-38.1,-161.8),(-31.8,-161.8)],cst(0)) if 0 else None
flat('zu_beige',box(-50.02,-78.45,-48.2,-75.22),-6.70,True,.3,3.6);colq(-50.05,-48.45,-78.45,-75.22,-6.70)
flat('zb_tile',box(6.3,-148.95,8.03,-144.62),H4,True,.3,4.,True);flat('zb_tile',box(-48.3,-72.3,-47.5,-70.85),H4,True,.3,4.,True);flat('zb_tile',box(30.4,-149.97,30.72,-145.27),H4,True,.3,4.,True)   # 4층 바닥과 디딤판 사이
_f=unary_union([DKW,W3]).buffer(.005)                                                      # 디딤판과 바닥 사이의 틈
for g in(box(-8.8,-148.0,-6.95,-144.8),box(-35.7,-78.45,-34.4,-75.22),box(-24.5,-155.95,-24.0,-152.8),box(-34.4,-72.35,-33.0,-70.75)):
    for h in polys(g.difference(_f)):flat('zu_beige',h,0,True,.3,3.6,True)
for g in polys(unary_union([W3,DKW]).buffer(.03,join_style=2).buffer(-.02,join_style=2)):v_,f_=tri(g);B.col.append(np.c_[C(v_[:,0],v_[:,1]),np.full(len(v_),-.003)][f_])   # 조각 사이 머리카락 틈으로 빠지지 않게 받치는 충돌면
# 안내
wb(-9.4,-156.05,'S','navy2',.3,2.6) if 0 else None;hb(-26.,-151.2,'E','navy2',3.,2.7,HK,'yel');hb(-14.,-150.6,'W','navy',3.,2.7,HK,'yel2');hb(14.6,-151.9,'W','yel',2.6,2.7,HK,'navy')
wb(-36.42,-151.0,'E','wait',1.6,2.,True) if 0 else None;liftd(-32.7,-151.78,'N');sol(box(-34.5,-157.4,-31.,-151.75));[wall('zb_wpan',a,b,0,HK,h,.25,3.6) for a,b,h in(((-34.45,-151.8),(-31.05,-151.8),(0,1)),((-31.05,-151.8),(-31.05,-157.4),(1,0)),((-31.05,-157.4),(-34.45,-157.4),(0,-1)),((-34.45,-157.4),(-34.45,-151.8),(-1,0)))]
wall('zb_wpan',(-36.4,-151.6),(-36.4,-149.6),0,HK,(1,0),.25,3.6);wall('zb_wpan',(-36.4,-149.74),(-31.33,-149.74),0,HK,(0,-1),.25,3.6);wall('zb_wpan',(-31.33,-149.74),(-31.33,-144.4),3.58,HK,(1,0),.3,3.6,False);wall('zb_wpan',(-36.4,-157.35),(-36.4,-156.55),0,3.,(1,0),.25,3.6);flat('zb_cpan',box(-37,-157.4,-31.,-149.6),HK,False,.3,3.6)
# 빛을 가리는 것(굽고 나면 뺀다): 4층 지붕
def shade():
    q4('zu_tmp',[(-58,-79,H4+4.5),(16,-79,H4+4.5),(16,-70,H4+4.5),(-58,-70,H4+4.5)],(0,0,-1),None,None,3.);q4('zu_tmp',[(-31,-152.7,H4+3.5),(62,-152.7,H4+3.5),(62,-144.5,H4+3.5),(-31,-144.5,H4+3.5)],(0,0,-1),None,None,3.);q4('zu_tmp',[(16,-144.5,H4+3.4),(62,-144.5,H4+3.4),(62,-70,H4+3.4),(16,-70,H4+3.4)],(0,0,-1),None,None,3.);q4('zu_tmp',[(-46,-157.6,H4+3.4),(-28,-157.6,H4+3.4),(-28,-152.6,H4+3.4),(-46,-152.6,H4+3.4)],(0,0,-1),None,None,3.)
    q4('zu_tmp',[(-57.6,-144.4,H4),(15.6,-144.4,H4),(15.6,-72.4,H4),(-57.6,-72.4,H4)],(0,0,1),None,None,3.);q4('zu_tmp',[(-8.6,-152.7,Z2),(18.,-152.7,Z2),(18.,-139.,Z2),(-8.6,-139.,Z2)],(0,0,1),None,None,3.)
tmp(shade)
NR=SL
WALKA=unary_union([W3,INFO,DKW,box(-31.75,-147.55,-31.1,-145.25),*[box(a,-144.75,b,-144.1) for a,b in((-25.,-18.15),(-17.,-10.15))]]).buffer(.03,join_style=2).buffer(-.03,join_style=2).difference(unary_union(SL).buffer(.02))
WALKA=max(polys(WALKA),key=lambda p:p.area);ENV=(-18.,-141.)
exec(compile(open(TD+'/route3.py').read(),'route3.py','exec'),globals())
