# 안내판, 방, 가벽, 소품. 자리는 사진 각도로 계산, 방 안쪽은 추정. 광고는 지어낸 것
def hang(kN,kS,x,y,w,h,z,t=.10,mat='zr_lit',d=None,case='zr_dark'):
    d=DR(y) if d is None else np.array(d,float);F=PR.Fr(B,(x,y),-d,Z0+z);F.box(case,-w/2-.03,w/2+.03,-t/2,t/2,-.03,h+.03,'xXyYzZ')
    if kS:pic(F,kS,0,-t/2-.004,0,w,h,mat)
    if kN:pic(PR.Fr(B,(x,y),d,Z0+z),kN,0,-t/2-.004,0,w,h,mat)
    for a in(-w*.36,w*.36):p=F.p((a,0,h));bar('zr_dark',p,(p[0],p[1],roofz(*PF,p[1],p[0])-.0),.045,.045)
def at_(y,o):d=DR(y);return np.array([float(M15(y)),y])+np.array([d[1],-d[0]])*o
def room(y0,y1,a,b):
    """y0(남쪽)에서 y1까지, 승강장 가운데에서 동쪽으로 a~b m인 네모. 앞면은 남쪽"""
    ym=(y0+y1)/2;d=DR(ym);n=np.array([d[1],-d[0]]);D_=(y1-y0)/d[1];return PR.Fr(B,at_(ym,(a+b)/2)-d*D_/2,-d,Z0),(b-a)/2,D_
def hoard(y0,y1,a,b,h,ks):
    F,w,D_=room(y0,y1,a,b);F.box('zr_white',-w,w,0,D_,0,h,'xXyY',res=.13);F.quad('zr_dark',(-w,0,h),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,h+.2)
    for i,(G,m) in enumerate(faces(F,w,D_)):
        [G.quad('zr_steel',(x,-.003,0),(.014,0,0),(0,0,h)) for x in np.arange(-m+.95,m-.2,.92)]
        for x in(-m+.02,m-.26):[G.quad('zr_green',(x,-.005,z),(.24,0,-.0),(0,0,.17)) for z in np.arange(.05,h-.2,.34)]
        for x,k,b_,g in ks[i]:pic(G,k,x,-.007,1.0,b_,g)
    return F,w,D_
N1=[(0,'noti',1.,1.)]
def sheets(F,w,D_,h,ms=('zr_steel',),st=1.2):
    S_=faces(F,w,D_);[seams5(G,m,h,st) for G,m in S_];return S_
# ---- 북쪽 끝: 계단 옆 울타리
for e,s in((WE,-1),(EE,1)):
    c=W2p(SF,s*(HW+WT),.25);fence([(float(e(c[1])),c[1]),c],1.25)
fence([(float(WE(PY1-.05)),PY1-.05),(float(EE(PY1-.05)),PY1-.05)])
for s in(-1,1):c=W2p(SF,s*(HW+WT+.13),.6);B.box('zr_iron',(*c,Z0),(.09,0),(0,.09),CN-.2)
hang('dep','dep',*at_(45.6,.2),3.0,.42,2.75,.16);hang('up2' if 0 else 'central',None,*at_(47.6,.1),2.9,.406,3.05) if 0 else None
# 흰 철판 방과 타일 벽 방(C1uG 사진 자리)
F,w,D_=room(38.9,42.,-1.1,1.5);F.box('zr_white',-w,w,0,D_,0,3.35,'xXyY',res=.13);F.quad('zr_dark',(-w,0,3.35),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,3.4)
S_=sheets(F,w,D_,3.35);G,h=S_[2];[G.quad('zr_steel',(-h,-.003,z),(2*h,0,0),(0,0,.012)) for z in(1.75,)];s=1 if G.ex[1]>0 else -1;pic(G,'near',s*.35,-.01,.95,.95,1.02);pic(G,'noti',s*-.8,-.01,1.0,.9,.9);pic(S_[1][0],'nosm',.6,-.008,1.2,.4,.5);pic(S_[3][0],'ad5',0,-.008,.9,2.,1.24)
F,w,D_=room(32.,38.88,-1.15,1.65);F.box('zr_wall',-w,w,0,D_,0,4.0,'xXyY',res=.13,uvm=3.2);F.quad('zr_dark',(-w,0,4.0),(2*w,0,0),(0,D_,0));F.box('zr_dgrey',-w-.01,w+.01,-.01,D_+.01,0,.10,'xXyY');block(F,-w,w,0,D_,4.)
S_=faces(F,w,D_);G,h=S_[2];s=1 if G.ex[1]>0 else -1;pic(G,'yel',s*-1.,-.01,.9,.2,.93);G.box('zr_dark',s*-1.9-.35,s*-1.9+.35,-.03,0,.75,1.9,'xXyzZ');pic(G,'tm',s*-1.9,-.034,.8,.6,1.05)
G,h=S_[0];pic(G,'near',-.9,-.01,1.0,.75,.80);pic(G,'noti',.05,-.01,1.1,.55,.55);G.box('zr_dark',.45,1.35,-.03,0,.75,2.05,'xXyzZ');pic(G,'ad1',.9,-.034,.95,.84,.52);G.quad('zr_steel',(-.45,-.004,0),(.015,0,0),(0,0,4.0))
# ---- 남쪽 출구 계단의 옆벽: 붉은색과 회색 빗띠, 알림판, 낮은 상자(zFve, YWPI 사진 자리)
def wall_(k,west):
    c=[np.array(q) for q in SBS[k].exterior.coords[:-1]];a,b=((c[0],c[3]) if west else(c[2],c[1])) if k in'np34' and k!='p34s' and k!='s' else((c[1],c[2]) if west else(c[0],c[3]))
    a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));n=np.array([d[1],-d[0]]);m=(a+b)/2;ce=np.array(SBS[k].centroid.coords[0]);n=n if n@(m-ce)>0 else -n;G=PR.Fr(B,m,n,Z0);h=float(np.hypot(*(b-a)))/2;return G,h,(1 if G.ex[:2]@(a-b)>0 else -1)     # 마지막 값: 앞면 좌표에서 계단 아래 끝이 있는 쪽
for k in('n','s'):
    for west in(True,False):
        G,h,s=wall_(k,west);seams5(G,h,6.2,1.55);P=lambda q,z:Polygon([(s*(h-t),zz) for t,zz in q]).buffer(0)
        for m,z0,z1,y_ in(('zr_red',.10,.38,-.006),('zr_dgrey',-.62,.10,-.0055)):q=P([(.6,z0+.62),(2*h-2.,z0+.62+6.5*(2*h-2.6)/11.7),(2*h-2.,z1+.62+6.5*(2*h-2.6)/11.7),(.6,z1+.62)],0).intersection(box(-h,.0,h,6.1));wpoly(G,m,q,y_,1.,.2)
        pic(G,'green',s*(h-1.3),-.012,1.55,1.05,.63);pic(G,'nosm',s*(h-3.9),-.012,.65,.36,.45) if k=='s' else pic(G,'noti',s*(h-2.6),-.012,.55,.7,.7)
G,h,s=wall_('s',True)                                                   # 낮은 상자, 문, 환기구, 관
x=s*(h-8.6);G.box('zr_white',x-1.35,x+1.35,-.42,0,0,1.42,'xXyZ',res=.12);G.box('zr_cream',x-1.42,x+1.42,-.47,0,1.42,1.50,'xXyzZ');pic(G,'noti',x-.7,-.425,.45,.75,.75);pic(G,'nosm',x+.75,-.425,.35,.42,.52);block(G,x-1.35,x+1.35,-.42,.1,1.5)
x=s*(h-11.0);G.box('zr_dgrey',x-.45,x+.45,-.03,0,0,2.05,'xXyZ',res=.12);G.quad('zr_white',(x-.2,-.034,1.25),(.4,0,0),(0,0,.5));G.box('zr_iron',s*(h-9.6)-.35,s*(h-9.6)+.35,-.22,0,1.75,2.2,'xXyzZ');G.box('zr_steel',s*(h-5.6)-.32,s*(h-5.6)+.32,-.02,0,.1,1.35,'xXyzZ')
G.tube('zr_steel',[(s*(h-6.6),-.06,0),(s*(h-6.6),-.06,5.9)],.03,8)
for k in('p34','p34s'):
    for west in(True,False):G,h,s=wall_(k,west);seams5(G,h,6.2,1.55);[pic(G,a,q,-.012,.9,2.,1.24) for a,q in(('ad4',-3.6),('ad0',3.8))];pic(G,'nosm',0,-.012,1.2,.4,.5)
# ---- 공사 가벽(YSPW 사진 자리)
G5=[(0,'noti',.8,.8)]
hoard(-62.6,-61.2,-3.2,-1.75,2.45,[[],[],[],[]]);hoard(-62.9,-61.5,-.1,1.45,2.45,[[],[],[],[]]);hoard(-53.4,-52.,-3.1,-1.8,2.45,[[],[],[],[]])
d=DR(-69.4);x0,y0=at_(-69.4,0);oW=-half(WE,EE,-69.4)+.35+2.75;n=np.array([d[1],-d[0]])
def rrect(cx,cy,w,D,r,n=7):
    P=[]
    for px,py,a0 in((w-r,D-r,0),(-w+r,D-r,90),(-w+r,-D+r,180),(w-r,-D+r,270)):P+=[(cx+px+r*np.cos(np.radians(a0+90*i/n)),cy+py+r*np.sin(np.radians(a0+90*i/n))) for i in range(n+1)]
    return P
F=PR.Fr(B,at_(-69.4,oW+.9),-d,Z0);R_=rrect(0,0,.9,1.25,.55)              # 굵은 기둥을 감싼 둥근 흰 가벽
for a,b in zip(R_,R_[1:]+R_[:1]):
    if np.hypot(b[0]-a[0],b[1]-a[1])>.01:F.quad('zr_white',(*b,0),(a[0]-b[0],a[1]-b[1],0),(0,0,2.55),res=.12) if 0 else F.quad('zr_white',(*a,0),(b[0]-a[0],b[1]-a[1],0),(0,0,2.55),res=.12)
F.quad('zr_dark',(-.85,-1.2,2.54),(1.7,0,0),(0,2.4,0));block(F,-.9,.9,-1.25,1.25,3.);B.box('zr_cream',(*F.p((0,0,0))[:2],Z0+2.5),n*.55,d*.55,SLB-Z0-3.3,res=.3)
for u in(-.3,.3):
    for G,_ in faces(PR.Fr(B,F.p((0,-.55,0))[:2],-d,Z0),.55,1.1):G.quad('zr_hat',(u-.035,-.005,2.6),(.07,0,0),(0,0,SLB-Z0-3.5))
F,w,D_=hoard(-76.4,-70.6,oW+.05,oW+.25,2.2,[[],[],N1,[]])
hoard(-97.9,-92.6,-1.9,1.3,2.5,[N1,[(0,'off5',.9,.6)],[(1.5,'ad3',2.,1.24)],[(-1.2,'ad6',2.,1.24)]]) if 0 else None
# 엘리베이터: 유리 상자. 자리는 추정
F,w,D_=room(-99.2,-95.3,-1.3,1.3);block(F,-w,w,0,D_,3.6);F.box('zr_conc',-w-.05,w+.05,-.05,D_+.05,0,.18,'xXyYZ',res=.12);ZT=SLB-Z0
for x in(-w,w):[F.box('zr_slate',x-.07,x+.07,y-.07,y+.07,.18,ZT,'xXyY') for y in(0,D_/2,D_)]
for z in(1.1,2.5,4.0):F.box('zr_slate',-w,w,-.05,.05,z,z+.14,'yYzZ');F.box('zr_slate',-w,w,D_-.05,D_+.05,z,z+.14,'yYzZ');[F.box('zr_slate',x-.05,x+.05,0,D_,z,z+.14,'xXzZ') for x in(-w,w)]
for G,h in faces(F,w,D_):G.quad('kglasst',(-h,0,.18),(2*h,0,0),(0,0,ZT-.2));G.quad('kglasst',(h,.01,.18),(-2*h,0,0),(0,0,ZT-.2))
F.box('zr_slate',-w+.35,w-.35,.5,D_-.4,.02,2.5,'xXyYZ',res=.14);F.box('zr_steel',-.65,.65,-.08,0,0,2.28,'xXyZ',res=.12);F.quad('zr_dark',(-.006,-.085,.05),(.012,0,0),(0,0,2.1));[F.quad('zr_dark',(x-.12,-.086,.85),(.24,0,0),(0,0,1.05)) for x in(-.32,.32)];pic(F,'lift',0,-.09,2.5,1.7,.227,'zr_lit')
p=F.p((0,D_/2,3.0));lamp(*p,8);[F.quad('zr_glow',(x-.04,.6,2.895),(0,D_-1.1,0),(.08,0,0)) for x in(-.6,.6)]
# ---- 남쪽: 빛나는 띠가 둘린 흰 판 사무실(XTqP 사진 자리)
def office(y0,y1,a,b,door,win):
    F,w,D_=room(y0,y1,a,b);F.box('zr_white',-w,w,0,D_,0,2.5,'xXyY',res=.13);F.box('zr_dgrey',-w-.01,w+.01,-.01,D_+.01,0,.12,'xXyY');F.box('zr_steel',-w-.10,w+.10,-.10,D_+.10,2.5,2.60,'xXyYz');F.box('zr_white',-w-.08,w+.08,-.08,D_+.08,2.60,3.05,'xXyY',res=.13);F.box('zr_cream',-w-.12,w+.12,-.12,D_+.12,3.05,3.13,'xXyYzZ');F.quad('zr_dark',(-w,0,3.14),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,3.2);S_=faces(F,w,D_)
    for i,(G,h) in enumerate(S_):
        seams5(G,h,2.5,1.45);[G.quad('zr_steel',(-h,-.003,z),(2*h,0,0),(0,0,.012)) for z in(.95,1.72)]
        [G.quad('zr_glow',(x,-.084,2.68),(1.1,0,0),(0,0,.28)) for x in np.arange(-h+.3,h-1.2,1.3)] if 0 else None
        if i>1:
            s=1 if G.ex[1]>0 else -1
            for x in door:G.box('zr_iron',s*x-.52,s*x+.52,-.02,0,0,2.42,'xXyZ',res=.12);G.box('zr_steel',s*x+s*.38-.03,s*x+s*.38+.03,-.05,0,.85,1.25,'xXyzZ')
            for x in win:G.box('zr_iron',s*x-.62,s*x+.62,-.03,0,1.80,2.32,'xXyzZ');[G.quad('zr_dark',(s*x+q,-.034,1.85),(.55,0,0),(0,0,.42)) for q in(-.58,.03)]
            pic(G,'nosm',s*(h-.8),-.008,1.15,.36,.45);[lamp(*G.p((q,-.35,2.75)),3) for q in(-h*.5,h*.5)];[G.box('zr_white',q-.62,q+.62,-.20,-.10,2.62,2.70,'xXyzZ') for q in(-h*.5,h*.5)];[G.tube('tube',[(q-.58,-.16,2.72),(q+.58,-.16,2.72)],.016,6) for q in(-h*.5,h*.5)]
    return F,w,D_,S_
F,w,D_,S_=office(-203.,-194.2,-1.5,1.7,(-1.15,),(.75,-2.75));pic(S_[0][0],'ad4',.1,-.008,.75,2.,1.24)
F,w,D_=room(-194.1,-187.4,-1.75,1.8);F.box('zr_peach',-w,w,0,D_,0,2.45,'xXyY',res=.13);F.quad('zr_dark',(-w,0,2.45),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,2.7);S_=sheets(F,w,D_,2.45,st=.92);pic(S_[2][0],'noti',1.,-.008,1.,.9,.9);pic(S_[3][0],'ad7',-1.,-.008,.8,2.,1.24);pic(S_[1][0],'ad2',0,-.008,.8,2.,1.24)
F,w,D_=room(-238.6,-227.8,-1.45,1.35);F.box('zr_white',-w,w,0,D_,0,2.75,'xXyY',res=.13);F.quad('zr_dark',(-w,0,2.75),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,2.9);S_=sheets(F,w,D_,2.75,st=1.75)       # 큰 흰 판을 두른 방(MteN 사진 자리)
for i,(G,h) in enumerate(S_):G.box('zr_steel',-h,h,-.012,0,1.68,1.71,'yzZ');G.box('zr_iron',-h,h,-.02,0,2.70,2.78,'yzZ');s=1 if G.ex[1]>0 else -1;pic(G,'nosm',s*-3.6 if i>1 else 0,-.014,.95,.36,.45)
x,y=at_(-250.6,0);B.lathe('zr_steel',x,y,[(.08,Z0),(.08,Z0+3.1)],12);ccl([(x-.1,y),(x+.1,y)],Z0,Z0+2.5);SOLIDZ.append(np.array([(x-.12,y-.12),(x+.12,y-.12),(x+.12,y+.12),(x-.12,y+.12)]));B.box('zr_white',(x,y,Z0+3.05),(.35,0),(0,.12),.12,bottom=True)
hoard(-224.6,-211.,-1.7,1.6,2.1,[N1,N1,[(-4.,'ad3',2.,1.24),(3.,'noti',.9,.9)],[(-2.,'ad6',2.,1.24),(4.,'noti',.9,.9)]])
# 자판기, 의자, 시각표, 쓰레기통
for o,k in((-.75,'vending_red'),(.6,'vending_white')):
    for y,s in((-208.5,1),(31.5,-1)):
        if y<0:x,y_=at_(y,o);d=DR(y);furn(k,x,y_,d[0]*s,d[1]*s,1.2,.85)
for y in(0.,-27.,-46.,-138.,-164.,-181.):bench(y) if y else None
ttable(-34.);ttable(-150.5);ttable(-242.6);x,y=at_(-157.,.6);d=DR(y);furn('bins_3',x,y,-d[0],-d[1],1.3,.6)
# ---- 안내판
for y in(27.6,3.2,-22.,-44.,-58.5,-92.,-128.,-158.,-184.,-206.,-226.2):
    hw_=half(WE,EE,y)-.35
    for s,k in((-1,'n4'),(1,'n3')):hang(k,k,*at_(y,s*(hw_-2.0)),2.05,.47,2.72,.14)
    hang('clock','clock',*at_(y+1.3,0),.52,.52,2.85,.12)
for y in(29.4,-29.5,-49.,-66.,-101.5,-133.,-168.,-204.,-226.8,-245.):d=DR(y);hang('sta5','sta5',*at_(y,.3),1.9,.463,2.75,.12,d=(-d[1],d[0]))
for y in(-19.5,-40.5,-55.,-125.,-147.,-176.,-240.6):hang('o34','o34',*at_(y,0),4.2,.394,2.85)
hang('central','south',*at_(7.6,0),3.4,.44,2.9);hang('central',None,*at_(26.2,-1.8),2.4,.336,2.75);hang('south','south',*at_(-70.9,1.9),3.0,.30,2.9);hang('south','south',*at_(-123.,0),3.6,.36,2.9)
for y in(1.,-38.,-59.,-92.,-131.,-171.,-207.,-241.):
    for s,k in((-1,'b4'),(1,'b3')):h=half(WE,EE,y)-.35;hang(k,k,*at_(y,s*(h-1.9)),1.7,.196,2.62,.09)
for y in(-32.,-64.5,-142.):hang('dep','dep',*at_(y,1.2),2.6,.364,2.75,.16)
# 바닥 표시와 남쪽 끝 울타리
for y in np.arange(PY0+4,30.,5.):
    for m,e,s in(('A',WE,1),('C',EE,-1)):
        for q in(-.55,.55):
            P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(2.1,0),(2.1,.05),(1.55,.05))]).buffer(0).difference(ALLH.buffer(.3))
            if P.area>.02 and not(-18<y<-2 or 9<y<26):F1.put('zr_red',P,1.,'xy',.006)
for k in SBS:
    c=[np.array(q) for q in SBS[k].exterior.coords[:2]];d=(c[1]-c[0])/np.hypot(*(c[1]-c[0]));m=(c[0]+c[1])/2;n=m-np.array(SBS[k].centroid.coords[0]);n/=np.hypot(*n)
    for u in np.arange(-1.2,1.21,.6):p=m+d*u+n*.45;F1.put('zr_tac',Polygon([p-d*.3-n*.15,p+d*.3-n*.15,p+d*.3+n*.15,p-d*.3+n*.15]),.3,'xy',.006)
fence([(float(WE(PY0+.05)),PY0+.05),(float(EE(PY0+.05)),PY0+.05)]);F=PR.Fr(B,(float(M15(PY0+.05)),PY0+.08),(0,1),Z0);pic(F,'danger',0,-.03,.45,.8,.47)
