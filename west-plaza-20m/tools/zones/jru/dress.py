# 안내판, 방, 가벽, 소품. 자리는 사진 각도로 계산, 방 안쪽은 추정. 광고는 지어낸 것
def hang(kN,kS,x,y,w,h,z,t=.10,mat='zv_lit',d=None,case='zv_dark'):
    d=DR(y) if d is None else np.array(d,float);F=PR.Fr(B,(x,y),-d,Z0+z);F.box(case,-w/2-.03,w/2+.03,-t/2,t/2,-.03,h+.03,'xXyYzZ')
    if kS:pic(F,kS,0,-t/2-.004,0,w,h,mat)
    if kN:pic(PR.Fr(B,(x,y),d,Z0+z),kN,0,-t/2-.004,0,w,h,mat)
    for a in(-w*.36,w*.36):p=F.p((a,0,h));bar('zv_dark',p,(p[0],p[1],roofz(*PF,p[1],p[0])-.0),.045,.045)
def at_(y,o):d=DR(y);return np.array([float(M15(y)),y])+np.array([d[1],-d[0]])*o
def room(y0,y1,a,b):
    """y0(남쪽)에서 y1까지, 승강장 가운데에서 동쪽으로 a~b m인 네모. 앞면은 남쪽"""
    ym=(y0+y1)/2;d=DR(ym);n=np.array([d[1],-d[0]]);D_=(y1-y0)/d[1];return PR.Fr(B,at_(ym,(a+b)/2)-d*D_/2,-d,Z0),(b-a)/2,D_
def hoard(y0,y1,a,b,h,ks):
    F,w,D_=room(y0,y1,a,b);F.box('zv_white',-w,w,0,D_,0,h,'xXyY',res=.13);F.quad('zv_dark',(-w,0,h),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,h+.2)
    for i,(G,m) in enumerate(faces(F,w,D_)):
        [G.quad('zv_steel',(x,-.003,0),(.014,0,0),(0,0,h)) for x in np.arange(-m+.95,m-.2,.92)]
        for x in(-m+.02,m-.26):[G.quad('zv_green',(x,-.005,z),(.24,0,-.0),(0,0,.17)) for z in np.arange(.05,h-.2,.34)]
        for x,k,b_,g in ks[i]:pic(G,k,x,-.007,1.0,b_,g)
    return F,w,D_
N1=[(0,'noti',1.,1.)]
def sheets(F,w,D_,h,ms=('zv_steel',),st=1.2):
    S_=faces(F,w,D_);[seams5(G,m,h,st) for G,m in S_];return S_
# ---- 북쪽 끝: 넓은 계단 옆 울타리(SX7o 사진 자리)
for e,s in((WE,-1),(EE,1)):
    c=W2p(SF,s*(HW+WT),.25);fence([(float(e(c[1])),c[1]),c],1.25)
fence([(float(WE(PY1-.05)),PY1-.05),(float(EE(PY1-.05)),PY1-.05)])
F=PR.Fr(B,(float(WE(91.7))+.55,91.8),-DR(91.8),Z0);F.box('zv_dgrey',-.4,.4,0,.5,0,1.5,'xXyYZ',res=.12);block(F,-.4,.4,0,.5,1.5);pic(F,'off5',0,-.01,1.0,.6,.4)
for e,s in((WE,1),(EE,-1)):                                              # 끝쪽 가장자리의 난간
    P=[(float(e(y))+s*.12,y) for y in(80.,84.,88.,91.6)];fence(P,1.15)
# 지붕을 받치는 기둥 두 줄(간격은 사진 각도로 계산, 약 9.7m)
for y in(86.4,76.7,67.1,57.3,47.6):
    for e,s in((WE,1),(EE,-1)):
        x=float(e(y))+s*2.05;d=DR(y);n=np.array([d[1],-d[0]]);F=PR.Fr(B,(x,y),-d,Z0);F.box('zv_ybeam',-.09,.09,-.09,.09,0,CN-.2,'xXyY');block(F,-.12,.12,-.12,.12,3.)
        F.box('zv_white',-.12,.12,-.115,-.09,.7,1.8,'xXzZ');pic(F,'hira5',0,-.12,.72,.23,1.07);pic(F,'hazard',0,-.095,2.2,.18,.4)
        for u in(-1,1):bar('zv_ybeam',(x,y+u*.1,Z0+CN-1.0),(x+d[0]*u*1.2,y+u*1.2,Z0+CN-.12),.07,.09)
    # 흰 판을 두른 좁은 방(_Sge 사진 자리)
F,w,D_=room(44.6,57.9,-.75,.95);F.box('zv_white',-w,w,0,D_,0,3.55,'xXyY',res=.13);F.quad('zv_dark',(-w,0,3.55),(2*w,0,0),(0,D_,0));F.box('zv_dgrey',-w-.01,w+.01,-.01,D_+.01,0,.08,'xXyY');block(F,-w,w,0,D_,3.6)
S_=sheets(F,w,D_,3.55,st=1.35);[G.quad('zv_steel',(-h,-.003,z),(2*h,0,0),(0,0,.012)) for G,h in S_ for z in(1.15,2.3)]
G,h=S_[1];G.box('zv_dark',-.62,.62,-.04,0,.55,1.95,'xXyzZ');pic(G,'tm',0,-.045,.6,1.1,1.3);pic(G,'plat',.6,-.01,2.35,.26,.42);pic(G,'plat',-.6,-.01,2.35,.26,.42)
for i in(2,3):G,h=S_[i];s=1 if G.ex[1]>0 else -1;[pic(G,k,s*(h-x),-.01,1.25,.5,.62) for x,k in((1.0,'nosm'),(1.9,'nosm'))];pic(G,'ad3',s*(h-6.),-.01,.9,2.,1.24);pic(G,'ad5',s*(h-9.4),-.01,.9,2.,1.24);G.box('zv_iron',s*(h-3.9)-.3,s*(h-3.9)+.3,-.02,0,1.3,2.0,'xXyzZ')
# ---- 남쪽 출구 쪽 계단 상자: 크림색 벽, 동쪽 아래는 창이 난 회색 방(QTkq, fwPB 사진 자리)
def wall_(k,west):
    c=[np.array(q) for q in SBS[k].exterior.coords[:-1]];a,b=(c[0],c[3]) if west else(c[2],c[1])
    d=(b-a)/np.hypot(*(b-a));n=np.array([d[1],-d[0]]);m=(a+b)/2;ce=np.array(SBS[k].centroid.coords[0]);n=n if n@(m-ce)>0 else -n;G=PR.Fr(B,m,n,Z0);h=float(np.hypot(*(b-a)))/2;y0=a[1] if west else b[1];y1=b[1] if west else a[1];return G,h,(1 if (G.ex[1]>0)==(y0>y1) else -1)
G,h,s=wall_('n',True);seams5(G,h,6.2,1.65);G.quad('zv_steel',(-h,-.004,2.62),(2*h,0,0),(0,0,.03))
for q,k,z,w_,h_ in((h-8.0,'nosm',1.05,.85,1.06),(h-9.3,'hira5',.7,.24,1.12),(h-10.6,'plat',1.05,.52,.84),(h-5.6,'near',.8,.95,1.02),(h-2.2,'ad1',.85,2.,1.24)):pic(G,k,s*q,-.012,z,w_,h_)
G,h,s=wall_('n',False);seams5(G,h,6.2,1.65)
q=Polygon([(-s*h,0),(-s*h,4.6),(s*(h-9.6),4.6),(s*(h-6.2),2.0),(s*(h-6.2),0)]).buffer(0);wpoly(G,'zv_gpan',q,-.03,1.,.14)
for z in np.arange(.42,4.5,.42):G.quad('zv_steel',(min(-s*h,s*(h-6.3)),-.033,z),(abs(2*h-6.3),0,0),(0,0,.008)) if z<2 else G.quad('zv_steel',(min(-s*h,s*(h-9.7+(4.6-z)*1.25)),-.033,z),(abs(2*h-9.7+(4.6-z)*1.25),0,0),(0,0,.008))
for u in(h-7.9,h-10.6):G.box('zv_steel',s*u-1.18,s*u+1.18,-.07,0,1.45,2.0,'xXyzZ');[G.quad('zv_dgrey',(s*u+o,-.074,1.50),(1.08,0,0),(0,0,.45)) for o in(-1.12,.04)]
for q,k,w_ in((h-1.2,'near',.7),(h-2.6,'nosm',.42),(h-4.,'noti',.7)):pic(G,k,s*q,-.012,1.0,w_,w_*1.07 if k=='near' else w_*1.25 if k=='nosm' else w_)
F,w,D_=room(4.6,15.3,-1.75,1.55);F.box('zv_gpan',-w,w,0,D_,0,3.7,'xXyY',res=.13);F.quad('zv_dark',(-w,0,3.7),(2*w,0,0),(0,D_,0));F.box('zv_dgrey',-w-.01,w+.01,-.01,D_+.01,0,.1,'xXyY');block(F,-w,w,0,D_,3.8);S_=sheets(F,w,D_,3.7,st=1.8)
for i in(2,3):G,h=S_[i];s=1 if G.ex[1]>0 else -1;G.box('zv_iron',s*2.9-.45,s*2.9+.45,-.02,0,0,2.1,'xXyZ',res=.12);pic(G,'off5',s*2.9,-.025,1.35,.4,.27);pic(G,'green',s*-.6,-.01,1.2,1.2,.72);pic(G,'ad0',s*-3.4,-.01,.9,2.,1.24)
pic(S_[0][0],'timet',0,-.01,.95,1.8,1.2)
G,h,s=wall_('p12',True);seams5(G,h,6.2,1.55);[pic(G,a,q,-.012,.9,2.,1.24) for a,q in(('ad4',-3.6),('ad0',3.8))];G,h,s=wall_('p12',False);seams5(G,h,6.2,1.55);[pic(G,a,q,-.012,.9,2.,1.24) for a,q in(('ad2',-3.6),('ad6',3.8))]
# ---- 신남쪽 에스컬레이터 앞: 노란 빗금 바닥, 굵은 크림색 기둥(Xnuo 사진 자리)
P=strip(sh(WE,1.44),sh(EE,-1.44),-69.6,-68.0);F1.put('zv_ymark',P.difference(ALLH.buffer(.02)),1.,'xy',.004);x0,y0,x1,y1=P.bounds
for u in np.arange(x0-1.6,x1,.34):
    q=Polygon([(u,y0),(u+.15,y0),(u+1.75,y1),(u+1.6,y1)]).intersection(P)
    if q.area>.01:F1.put('zv_dark',q,1.,'xy',.0055)
F1.put('zv_grey',strip(sh(WE,1.44),sh(EE,-1.44),-71.5,-69.7).difference(ALLH.buffer(.05)),1.,'xy',.003)
def fat(y,o):
    d=DR(y);n=np.array([d[1],-d[0]]);F=PR.Fr(B,at_(y,o),-d,Z0);F.box('zv_cream',-.42,.42,-.42,.42,0,SLB-Z0-.9,'xXyY',res=.13);block(F,-.42,.42,-.42,.42,4.)
    for G,_ in faces(PR.Fr(B,F.p((0,-.42,0))[:2],-d,Z0),.42,.84):[G.quad('zv_steel',(u,-.004,0),(.02,0,0),(0,0,SLB-Z0-1.)) for u in(-.16,.14)];pic(G,'nosm',0,-.01,1.35,.45,.56)
fat(-70.6,-2.2);fat(-93.,-1.8);fat(-93.,1.8)
for y in(-51.6+6.2,):pass
# 엘리베이터: 자리는 추정
F,w,D_=room(-100.2,-96.3,-1.3,1.3);block(F,-w,w,0,D_,3.6);F.box('zv_conc',-w-.05,w+.05,-.05,D_+.05,0,.18,'xXyYZ',res=.12);ZT=SLB-Z0
for x in(-w,w):[F.box('zv_slate',x-.07,x+.07,y-.07,y+.07,.18,ZT,'xXyY') for y in(0,D_/2,D_)]
for z in(1.1,2.5,4.0):F.box('zv_slate',-w,w,-.05,.05,z,z+.14,'yYzZ');F.box('zv_slate',-w,w,D_-.05,D_+.05,z,z+.14,'yYzZ');[F.box('zv_slate',x-.05,x+.05,0,D_,z,z+.14,'xXzZ') for x in(-w,w)]
for G,h in faces(F,w,D_):G.quad('kglasst',(-h,0,.18),(2*h,0,0),(0,0,ZT-.2));G.quad('kglasst',(h,.01,.18),(-2*h,0,0),(0,0,ZT-.2))
F.box('zv_slate',-w+.35,w-.35,.5,D_-.4,.02,2.5,'xXyYZ',res=.14);F.box('zv_steel',-.65,.65,-.08,0,0,2.28,'xXyZ',res=.12);F.quad('zv_dark',(-.006,-.085,.05),(.012,0,0),(0,0,2.1));[F.quad('zv_dark',(x-.12,-.086,.85),(.24,0,0),(0,0,1.05)) for x in(-.32,.32)];pic(F,'lift',0,-.09,2.5,1.7,.227,'zv_lit')
p=F.p((0,D_/2,3.0));lamp(*p,8);[F.quad('zv_glow',(x-.04,.6,2.895),(0,D_-1.1,0),(.08,0,0)) for x in(-.6,.6)]
# ---- 남쪽: 동쪽 가장자리의 흰 난간(jzBQ 사진 자리)
fence([(float(EE(y))-.10,y) for y in np.arange(-213.4,PY0,-3.)]+[(float(EE(PY0+.05))-.10,PY0+.05)],1.15)
# 의자, 시각표, 자판기, 쓰레기통
for y in(-18.,-38.,-118.,-139.,-161.,73.):bench(y)
ttable(-27.);ttable(-128.);ttable(80.);x,y=at_(-150.,.5);d=DR(y);furn('bins_3',x,y,-d[0],-d[1],1.3,.6)
for o,k in((-.7,'vending_red'),(.65,'vending_white')):x,y=at_(3.95,o);d=DR(y);furn(k,x,y,-d[0],-d[1],1.2,.85)
# ---- 안내판
for y in(83.,63.,38.,-6.,-32.,-54.,-94.5,-124.,-156.,-182.):
    hw_=half(WE,EE,y)-.35
    for s,k in((-1,'n2'),(1,'n1')):hang(k,k,*at_(y,s*(hw_-2.1)),2.05,.47,2.72,.14)
    hang('clock','clock',*at_(y+1.3,0),.52,.52,2.85,.12)
for y in(82.,69.,35.,-12.,-44.,-60.,-110.,-134.,-170.,-196.,-222.):d=DR(y);hang('sta5','sta5',*at_(y,.3),1.9,.463,2.75,.12,d=(-d[1],d[0]))
for y in(74.6,32.5,-22.,-49.,-116.,-146.,-176.):hang('o12','o12',*at_(y,0),4.2,.394,2.85)
hang('exits','south',*at_(59.6,0),4.4,.405,2.85);hang('exits','south',*at_(1.2,0),4.4,.405,2.85);hang('south','south',*at_(-66.4,.6),3.6,.36,2.9);hang('exits','south',*at_(-89.5,0),4.,.368,2.85)
for y in(72.,41.,-4.,-35.,-58.,-91.,-130.,-164.):
    for s,k in((-1,'b2'),(1,'b1')):h=half(WE,EE,y)-.35;hang(k,k,*at_(y,s*(h-1.9)),1.7,.196,2.62,.09)
for y in(80.,-40.,-62.5):hang('dep','dep',*at_(y,1.3),2.6,.364,2.75,.16)
# 바닥 표시
for y in np.arange(PY0+4,88.,5.):
    for m,e,s in(('A',WE,1),('C',EE,-1)):
        for q in(-.55,.55):
            P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(2.1,0),(2.1,.05),(1.55,.05))]).buffer(0).difference(ALLH.buffer(.3))
            if P.area>.02 and not(7<y<31 or -72<y<-67):F1.put('zv_ymark' if y>31 else 'zv_red',P,1.,'xy',.006)
for k in SBS:
    c=[np.array(q) for q in SBS[k].exterior.coords[:2]];d=(c[1]-c[0])/np.hypot(*(c[1]-c[0]));m=(c[0]+c[1])/2;n=m-np.array(SBS[k].centroid.coords[0]);n/=np.hypot(*n)
    for u in np.arange(-1.2,1.21,.6):p=m+d*u+n*.45;F1.put('zv_tac',Polygon([p-d*.3-n*.15,p+d*.3-n*.15,p+d*.3+n*.15,p-d*.3+n*.15]),.3,'xy',.006)
fence([(float(WE(PY0+.05)),PY0+.05),(float(EE(PY0+.05)),PY0+.05)]);F=PR.Fr(B,(float(M15(PY0+.05)),PY0+.08),(0,1),Z0);pic(F,'danger',0,-.03,.45,.8,.47)
# ---- 1번선 바깥: 연두색 골판 담장과 광고판, 남쪽은 철망 울타리(fwPB, jzBQ 사진 자리)
fo=off('1',4.6);FY=np.arange(-40.,118.,4.)
rib('zv_conc',off('1',2.6),off('1',2.6),-60.,118.,ZB,ZB+.35,.5,n=(-1,0,0),uvm=2.4);rib('zv_conc',off('1',2.6),off('1',4.65),-60.,118.,ZB+.35,ZB+.35,.5)
rib('zv_fen',fo,fo,-40.,118.,ZB+.3,ZB+3.1,.4,n=(-1,0,0),uvm=1.6);rib('zv_steel',fo,sh(fo,.08),-40.,118.,ZB+3.1,ZB+3.1,None)
for y in FY:x=float(fo(y));B.box('zv_fen',(x-.05,y,ZB+.3),(.05,0),(0,.06),2.85)
for i,y in enumerate(np.arange(30.,114.,6.4)):
    d=DR(y);x=float(fo(y));g=(float(fo(y+.5))-float(fo(y-.5)));u=np.array([g,1.])/np.hypot(g,1);G=PR.Fr(B,(x-.14,y),(-u[1],u[0]),ZB);G.box('zv_iron',-2.5,2.5,-.02,.05,1.25,3.45,'xXyzZ');pic(G,f'ad{(i*3)%8}',0,-.025,1.3,3.4,2.1) if i%3 else pic(G,f'ad{(i*3+1)%8}',0,-.025,1.3,3.3,2.05)
Y=np.arange(-250.,-41.,2.6);fs=off('1',4.6)
for z in(.55,1.1,1.65,2.1):B.tube('zv_steel',np.c_[fs(Y),Y,np.full(len(Y),ZB+z)],.016,5)
for y in Y:B.box('zv_steel',(float(fs(y)),y,ZB),(.03,0),(0,.03),2.15)
