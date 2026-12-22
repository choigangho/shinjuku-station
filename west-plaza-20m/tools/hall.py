# 역 콘코스(건물선 동쪽). 사진(2016~2020)에서 구조만 참고해 새로 만듦. 높이와 구역 경계는 추정(zones.py).
def pl(name,p,front,z=0.):
    """p: 앞면 아래 가운데. 바닥 소품은 원점이 가운데라 깊이의 절반만큼 물린다"""
    f=np.array(front,float);f/=np.hypot(*f);I=PP.INFO[name];p=np.array(p,float)
    if I['kind']=='floor':p=p+f*I['min'][1]
    PP.place(B,name,*p,PP.facing(*f),z)
cV=Flat(ZV,False,(-120,Y0,-76,Y1),.18);mz=mezz.intersection(hallN);zoneU=unary_union([zoneV,mz.buffer(.01)]);cV.put('plaster',zoneU,3.)      # 찻집 위까지 이어진 높은 천장
def tubelight(x,y,z,ang,L=1.24,n=1,kind=1):
    d=np.array([np.cos(ang),np.sin(ang)]);k=np.array([-d[1],d[0]])
    B.box('steel',(x,y,z-.035),d*L/2*n,k*.075,.035,bottom=True);B.box('tube',(x,y,z-.075),d*(L/2*n-.03),k*.028,.04,bottom=True)
    if kind==1:
        for i in range(2*n):LAMPS.append((*(np.array([x,y])+d*(i-(2*n-1)/2)*L/2),z-.10,1))
aU=np.arctan2(UB[1],UB[0]);E_=-WF
def strip3(c,L=3.72):                                      # 천장에 묻힌 두 줄 형광등(길이 3.7m)
    F=PR.Fr(B,c,-UB,ZV);F.box('white',-L/2-.06,L/2+.06,-.17,.17,-.03,0,'xXyYz')
    for s in(-.075,.075):F.quad('tube',(-L/2,s+.05,-.034),(L,0,0),(0,-.10,0),sub=(6,1))
    for i in(-1,0,1):p=np.array(c)+E_*i*1.24;LAMPS.append((*p,ZV-.06,3))
for i in range(-1,9):                                       # 간격 남북 2.4m, 동서 4.6m(사진에서 계산)
    for j in range(-14,20):
        c=P0+E_*(i*4.6+1.6)+UB*(j*2.4+1.2);l=LineString([c-E_*1.95,c+E_*1.95]).buffer(.25)
        if zoneU.buffer(-.7).contains(l) and not sol.intersects(l):strip3(c)
# 둥글게 파인 천장(조개껍데기 모양)과 그 안의 형광등
def rrect(w,h,r,n=8):
    P=[]
    for cx,cy,a in((w-r,h-r,0),(r-w,h-r,90),(r-w,r-h,180),(w-r,r-h,270)):
        for t in np.linspace(a,a+90,n):P.append((cx+r*np.cos(np.radians(t)),cy+r*np.sin(np.radians(t))))
    return np.array(P)
rec=Polygon([MN0+(-.1,0),MN1+(-.1,0),MN1+(-5,0),MN0+(-5.2,0)])               # 발매기 앞은 평평한 천장
coves=[];M2=np.stack([E_,UB],1)
def cove(c0,w,h,r,side):
    P_0=rrect(w,h,r)@M2.T+c0;Q=Polygon(P_0)
    if not zoneI.buffer(-.12).contains(Q) or sol.intersects(Q) or rec.intersects(Q) or Q.buffer(.2).contains(Point(CC)):return
    coves.append(Q);rings=[(1,0),(.985,.07),(.95,.22),(.88,.38),(.77,.48),(.62,.53)];n=len(P_0)
    for (s0,z0),(s1,z1) in zip(rings,rings[1:]):
        A=(P_0-c0)*s0+c0;C=(P_0-c0)*s1+c0;V=np.r_[np.c_[A,np.full(n,ZI+z0)],np.c_[C,np.full(n,ZI+z1)]];nn=np.r_[P_0-c0,P_0-c0];nn=-nn/np.linalg.norm(nn,axis=1)[:,None]
        sl=np.arctan2(z1-z0,(s0-s1)*w);N=np.c_[nn*np.sin(sl),np.full(2*n,-np.cos(sl))];B.addfix('plaster',V,N,V[:,:2]/3,[f for t in range(n) for f in([t,(t+1)%n,(t+1)%n+n],[t,(t+1)%n+n,t+n])])
    C=(P_0-c0)*.62+c0;V=np.r_[np.c_[C,np.full(n,ZI+.53)],[[*c0,ZI+.53]]];B.addfix('plaster',V,np.tile([0,0,-1.],(n+1,1)),V[:,:2]/3,[[t,(t+1)%n,n] for t in range(n)])
    tubelight(*(c0+E_*(w*.65*side)),ZI+.36,aU,1.24,2 if h>1.6 else 1)                # 이웃한 두 칸의 사이 쪽에 붙은 등(사진)
SC=Polygon([(-90,Y0-1),(-79.5,Y0-1),(-79.5,180.6),(-90,180.6)])
for i in range(-2,14):
    for j in range(-9,11):
        c0=P0+E_*(i*4.+2.)+UB*(j*4.+2.)
        if not SC.contains(Point(c0)):cove(c0,1.72,1.72,1.05,1 if i%2==0 else -1)
for y in(177.2,173.6,170.2):xb=np.interp(y,[Y0,175.,195.3],[-86.4,-85.1,-81.3]);xw=-81.0+(y-179.3)*.272;cove(np.array([(xb+xw)/2,y]),.98,1.45,.85,1)    # 남쪽 발매기 통로
cI=Flat(ZI,False,(-120,Y0,-70,Y1),.18);cI.put('plaster',zoneI.difference(unary_union(coves)),3.)
def downl(x,y,z):B.lathe('trim',x,y,[(.12,z),(.12,z-.012),(.095,z-.012)],20);V=np.r_[[[x+.095*np.cos(t),y+.095*np.sin(t),z-.010] for t in np.linspace(0,2*np.pi,17)[:-1]],[[x,y,z-.010]]];B.addfix('lamp',V,np.tile([0,0,-1.],(17,1)),np.zeros((17,2)),[[(i),(i+1)%16,16] for i in range(16)]);LAMPS.append((x,y,z-.02,1))
for t in np.arange(.06,1,.11):
    for o in(1.1,3.2):p=MN0+(MN1-MN0)*t-np.array([o,0]);(downl(*p,ZI) if zoneI.contains(Point(p)) and not sol.contains(Point(p)) else 0)
# 개찰구의 평천장: 큰 금속판, 검은 줄눈, 네모난 매립등(판 3.0 x 3.6m는 사진에서 계산)
cJ=Flat(ZJ,False,(-78,Y0,X1,207),.16);cJ.put('jrceil',jrc,3.)
JO=np.array([-73.9,183.6])
for i in range(-3,8):
    for j in range(-6,8):
        c=JO+E_*(i*3.)+UB*(j*3.6);q=Polygon([c+E_*a+UB*b for a,b in((-.55,-.55),(.55,-.55),(.55,.55),(-.55,.55))])
        if not jrc.contains(q) or sol.intersects(q):continue
        F=PR.Fr(B,c,-UB,ZJ);F.box('white',-.52,.52,-.52,.52,-.018,0,'xXyYz')
        for s in(-.27,0,.27):F.quad('tube',(-.42,s+.06,-.021),(.84,0,0),(0,-.12,0),sub=(2,1))
        LAMPS.append((*c,ZJ-.05,4))
for i in range(-3,8):
    for ax in(0,1):
        a=JO+(E_*(i*3.+1.5) if ax==0 else UB*((i-1)*3.6+1.8));v=UB if ax==0 else E_;L=LineString([a-v*40,a+v*40]).intersection(jrc.difference(sol))
        for l in getattr(L,'geoms',[L]):
            if l.length<.2:continue
            p,q=np.array(l.coords[0]),np.array(l.coords[-1]);k=np.array([-(q-p)[1],(q-p)[0]])/l.length*.012;B.quad('blackm',(*(p+k),ZJ-.002-.0005*ax),(*(q-p),0),(*(-2*k),0),sub=(max(1,int(l.length)),1))
def fascia(mat,a,b,z0,z1,front,res=.16,back=None,th=.0):
    """a-b를 잇는 세로판. front: 보이는 방향"""
    a,b=np.array(a,float),np.array(b,float);f=np.array(front,float);L=np.hypot(*(b-a));n_=np.array([(b-a)[1],-(b-a)[0]])/L
    if n_@f<0:n_=-n_
    F=PR.Fr(B,(a+b)/2+n_*th,n_);F.quad(mat,(-L/2,0,z0),(L,0,0),(0,0,z1-z0),res=res);return F,L
for a,b in zip(JW,JW[1:]):fascia('blackm',a,b,ZJ-.0,ZI+.002,(-1,0),None)
g0,g1=np.array([-75.9,178.3]),np.array([-75.0,188.0]);L=np.hypot(*(g1-g0))   # 천장에서 내려온 연기막이 유리판
for n_ in((-1,.09),(1,-.09)):F=PR.Fr(B,(g0+g1)/2,n_);F.quad('jrceil',(-L/2,-.034,2.565),(L,0,0),(0,0,.33),res=.14);F.box('dark',-L/2,L/2,-.036,.0,2.53,2.57,'xXyz');[F.box('dark',x-.025,x+.025,-.038,-.03,2.53,ZJ,'xXy') for x in np.linspace(-L/2+.03,L/2-.03,5)]
# 높은 홀과 낮은 천장의 경계 벽
band=[np.array(p) for p in BL];FB=[]
for a,b in zip(band,band[1:]):
    nf=(0,-1) if abs(a[1]-b[1])<.5 else (-1,0);F,L=fascia('panelw',a,b,ZB if a[1]<217 else ZI,ZV,nf);F.box('steel',-L/2,L/2,0,.22,ZI,ZB+.02,'yYz',res=.16);FB.append((F,L))
    for x in np.arange(-L/2+.9,L/2,1.8):F.box('steel',x-.02,x+.02,-.03,0,ZB,ZV,'xXy')
def leds(F,x0,ks,z=3.44):                                    # 회색 전광판(소품): 한 칸 2.4m
    for i,k in enumerate(ks):PP.place(B,f'train_board_{k}',*F.p((x0+1.2+i*2.4,-.03,0))[:2],PP.facing(*(-F.ey[:2])),z)
    F.box('steel',x0,x0+2.4*len(ks),-.30,-.26,4.86,4.90)
F,L=FB[2];leds(F,-L/2+.15,(1,2,3))
F,L=FB[3];leds(F,-L/2+.1,(4,5))
for k,(x,nm) in enumerate(((5.2,'a1'),(8.6,'a3'),(12.0,'a0'))):F.box('steel',-L/2+x-.04,-L/2+x+3.14,-.06,-.0,3.36,4.86);F.quad('at3lit',(-L/2+x,-.065,3.40),(3.1,0,0),(0,0,1.42),uv=A3[nm],sub=(6,3))
F,L=FB[0]
for k,nm in enumerate(('a0','a2','a1','a3')):
    x=L/2-3.5-k*3.4;F.box('steel',x-.04,x+3.04,-.06,-.0,3.40,4.82);F.quad('at3lit',(x,-.065,3.44),(3.0,0,0),(0,0,1.34),uv=A3[nm],sub=(6,3))
a,b=(-107,217+22*.1816),(-83.3,217-1.7*.1816);F,L=fascia('panelw',a,b,ZI,ZV,(0,-1));F.box('steel',-L/2,L/2,0,.2,ZI-.02,ZI+.05,'yYz')
for x in np.arange(-L/2+.5,L/2,1.2):F.box('blackm',x-.006,x+.006,-.004,0,ZI+.05,ZV,'y')
# 찻집이 있는 가운데 바닥판: 청록 띠, 안내 띠, 유리 난간
def slabside(a,b,front,signs,name):
    F,L=fascia('panelw',a,b,ZI-.0,4.05,front,.14);F.box('steel',-L/2,L/2,-.05,.12,2.56,2.62,'xXyYz');F.box('panelw',-L/2,L/2,-.03,.12,2.62,3.14,'xXyY',res=.14);F.box('steel',-L/2,L/2,-.06,.0,3.14,3.20,'xXyzZ');F.box('steel',-L/2,L/2,-.05,.05,4.05,4.10,'xXyYzZ')
    G_=PR.Fr(B,(np.array(a)+np.array(b))/2+F.ey[:2]*.14,F.ey[:2]);G_.quad('panelw',(-L/2,0,3.3),(L,0,0),(0,0,.78),res=.2);G_.quad('panelw',(-L/2,0,2.6),(L,0,0),(0,0,ZI-2.6),sub=(20,1))
    for x in np.arange(-L/2+.1,L/2,2.0):F.box('steel',x-.02,x+.02,-.03,.03,4.1,ZV,'xXyY')
    n=max(1,round((L-.5)/6.4));w_=(L-.5)/n
    for k in range(n):F.quad('at2lit',(-L/2+.25+k*w_,-.055,3.24),(w_-.08,0,0),(0,0,.76),uv=A2['gallery'],sub=(8,2))
    x=-L/2+.3;k=0;wm=sum(u[2] for u in signs)/len(signs);n=round((L-.6)/(wm+.25));sc=(L-.6+.25)/sum(signs[k%len(signs)][2]+.25 for k in range(n))
    for k in range(n):u=signs[k%len(signs)];w_=(u[2]+.25)*sc-.25;F.quad(u[0],(x,-.036,2.66),(w_,0,0),(0,0,.44),uv=u[1],sub=(8,2));x+=w_+.25
    return F,L
slabside((WX(203.5),203.5),(WX(183.2),183.2),WF,[('at2lit',A2['met'],5.6),('at2lit',A2['odq'],5.6)],'W')
slabside((EX(202.),202.),(EX(183.6),183.6),-WF,[('at3lit',A3['yellow2'],3.9),('at2lit',A2['met'],5.6),('at3lit',A3['yellow'],3.9)],'E')
c=np.array([WX(198.5),198.5])+WF*.25;F=PR.Fr(B,c,WF);F.box('panelw',-1.6,1.6,0,.08,4.12,4.72,'xXyYzZ');F.quad('at3lit',(-1.57,-.004,4.14),(3.14,0,0),(0,0,.56),uv=A3['cafe'],sub=(4,2))
cT=Flat(3.3,True,(-108,176,-90,206),.3);cT.put('stone',mz.difference(sol),1.2)
# 광장 쪽에서 들어왔을 때 돌아보면 보이는 안내 띠
q=on(199.6,-.36);F=PR.Fr(B,q,-WF,2.98);F.quad('at2lit',(-3.6,-.02,0),(7.2,0,0),(0,0,.42),uv=A2['met'],sub=(8,2));F.quad('at3lit',(3.7,-.02,0),(3.7,0,0),(0,0,.42),uv=A3['yellow2'],sub=(6,2))
# 유리 기둥 네 개
for i in range(4):
    x,y=P0+E_*PG*i;PP.place(B,'screen_pillar',x,y,PP.facing(*(WF if i%2==0 else UB)))
    z1=ZV if zoneV.contains(Point(x,y)) else ZI;B.box('glass',(x,y,.0),UB*.99,E_*.99,.05) if 0 else None
    B.box('panelw',(x,y,2.75),E_*.70,UB*.70,z1-2.75,.14)
    for sx in(-1,1):                                          # 바깥 유리와 모서리 틀(폭 2.0m)
        for sy in(-1,1):B.box('steel',(*(np.array([x,y])+E_*sx*.94+UB*sy*.94),0),E_*.03,UB*.03,min(z1,4.6))
    for f in(E_,-E_,UB,-UB):F=PR.Fr(B,np.array([x,y])+f*.95,f);F.box('steel',-.94,.94,-.02,.02,0,.12,'yYZ');F.box('steel',-.94,.94,-.02,.02,min(z1,4.6)-.05,min(z1,4.6),'yYzZ')
    B.col.append(np.array([[[*(np.array([x,y])+E_*a+UB*b),z] for a,b,z in t] for t in sum([[((a*.97,b*.97,0),(c_*.97,d*.97,0),(c_*.97,d*.97,2.5)),((a*.97,b*.97,0),(c_*.97,d*.97,2.5),(a*.97,b*.97,2.5))] for (a,b),(c_,d) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1)),((-1,-1),(1,1)),((1,-1),(-1,1)))],[])]))
# 매표소: 창구 방, 카운터, 모니터
o,f=TK,TF;F=PR.Fr(B,o,f);w=6.6
F.quad('plaster',(w/2,-0.0,2.5),(-w,0,0),(0,1.6,0),res=.12);F.box('tube',-2.6,2.6,.8,.86,2.42,2.46,'xXyYz')
for i in range(8):p=F.p((-2.45+i*.7,.83,2.40));LAMPS.append((p[0],p[1],p[2],2))
F.box('stone',-w/2,w/2,-.12,.38,0,1.02,'xXyYZ',res=.1,collide=True);F.box('steel',-w/2,w/2,-.17,-.12,.90,.95,'xXyZz');F.box('white',-w/2,w/2,-.2,.4,1.02,1.06,'xXyYZz')
F.box('at2',-w/2,w/2,-.14,.0,2.18,2.56,'xXyYZz',mats={k:'plastic' for k in 'xXYZz'}|{'y':'plastic'});F.quad('at2lit',(-w/2+.1,-.145,2.2),(5.2,0,0),(0,0,.34),uv=A2['ticket'],sub=(6,2));F.quad('at2lit',(w/2-1.2,-.145,2.2),(1.1,0,0),(0,0,.34),uv=A2['screen2'],sub=(2,2))
for i in range(6):
    x=-w/2+.55+i*1.1;F.box('steel',x-.56,x-.54,-.1,-.07,1.06,2.18,'xXyY');F.box('blackm',x-.22,x+.2,.12,.2,1.08,1.42);F.quad('ledblue',(x-.19,.118,1.12),(.36,0,0),(0,0,.27));F.box('plastic',x+.27,x+.42,.05,.25,1.06,1.18);F.quad('at2',(x-.35,-.085,1.75),(.3,0,0),(0,0,.36),uv=A2['flyer2'])
    F.box('plastic',x-.3,x+.3,1.30,1.58,.0,1.9,'xXyZ');[F.box('goods',x-.28+k*.09,x-.2+k*.09,1.29,1.31,1.1+j*.35,1.38+j*.35,'xXyZ',uv=PR.cell()) for k in range(6) for j in range(2)]
F.box('green',-w/2-.35,-w/2,-.22,.05,0,2.56,'xXyYZ',res=.1,collide=True);F.quad('at2',(-w/2-.31,-.224,1.6),(.27,0,0),(0,0,.27),uv=A2['info']);PP.place(B,'flyer_stand',*F.p((-w/2-.75,-.10,0))[:2],PP.facing(*f));PP.place(B,'flyer_stand',*F.p((w/2+.4,-.10,0))[:2],PP.facing(*f))
# 매표소 서쪽 면: 셔터를 내린 선물 매점
wl=np.array([-99.0,207.3]);PR.shutterfront(B,wl+WF*.04,WF,3.2,2.25,'sweets',.45) if 0 else None
K=np.array([-101.72,206.35]);F=PR.Fr(B,K,SF);F.box('blackm',-0.8,0.8,0,1.8,2.2,2.75,'xXyYZz',res=.12);F.box('plastic',-0.8,0.8,.05,1.75,0,2.2,'xXY',res=.12,collide=True);F.quad('at2lit',(-.76,-.01,2.26),(1.52,0,0),(0,0,.42),uv=A2['sweets'],sub=(4,2));F.box('blackm',-0.8,0.8,-.02,.03,1.72,2.2,'xXyz');F.quad('at2lit',(-.77,-.024,1.76),(.76,0,0),(0,0,.40),uv=A2['curry'],sub=(2,2));F.quad('at2lit',(.01,-.024,1.76),(.76,0,0),(0,0,.40),uv=A2['curry2'],sub=(2,2));F.quad('shutter',(-.78,.03,0),(1.56,0,0),(0,0,2.2),res=.1,uvm=1.92);F.box('at2',0.44,0.82,-.05,.1,0,2.2,'xXy',mats={'x':'bluem','X':'bluem','y':'bluem'});F.quad('at2',(.45,-.054,.9),(.36,0,0),(0,0,1.1),uv=A2['flyer'],sub=(1,3))
# 북서 블록 남쪽 면: 멈춘 에스컬레이터 문(2020년 사진의 회색 문)과 셔터 내린 과자점
e0,e1=np.array([-106.3,207.25]),np.array([-103.9,206.76]);nf=np.array([(e1-e0)[1],-(e1-e0)[0]]);nf/=np.hypot(*nf);m0=(e0+e1)/2;F=PR.Fr(B,m0,nf)
for s_ in(-1,1):F.box('doorg',min(s_*.02,s_*.92),max(s_*.02,s_*.92),-.03,0,.02,2.25,'xXyZ',res=None);F.box('steel',s_*.12-.015,s_*.12+.015,-.08,-.03,.95,1.25)
F.quad('at2',(-.35,-.034,1.15),(.5,0,0),(0,0,.62),uv=(A2['notice'][0]+.0605,A2['notice'][1],A2['notice'][0]+.121,A2['notice'][3]),sub=(2,2));F.box('plastic',-.98,.98,-.12,0,2.32,2.70);F.quad('at2lit',(-.96,-.123,2.34),(1.92,0,0),(0,0,.34),uv=A2['bank'],sub=(5,2))
g0,g1=np.array([-106.47,207.28]),np.array([-102.62,206.5]);nf=np.array([(g1-g0)[1],-(g1-g0)[0]]);nf/=np.hypot(*nf);F=PR.Fr(B,(g0+g1)/2+nf*.03,nf);F.box('panelw',-1.9,1.9,-.02,0,2.75,ZV,'y',res=.16)
# 건물선 안쪽 콘크리트 벽(사진: 기둥과 회색 문 사이)
c=on(207.6,-.28);B.box('concrete',(*c,0),UB*1.95,WF*.28,ZV,.05,2.,True)
# 셔터 홈: 천장의 검은 선과 기둥 옆 세로 홈
p=on(Y0+.1);q=on(Y1-.1);B.quad('blackm',(*(q+WF*.10),H-.004),(*(p-q),0),(*(-WF*.07),0))if 0 else None
F=PR.Fr(B,(p+q)/2+WF*.05,WF);LL=np.hypot(*(q-p));F.box('blackm',-LL/2,LL/2,-.03,.03,H-.012,H,'yYz')
PIER=np.array(PIER)
for y in(194.45,195.6,204.7,205.95,209.6,183.8):F=PR.Fr(B,on(y)+WF*.06,WF);F.box('blackm',-.05,.05,-.03,.06,0,2.72,'xXyY')
# ---------- JR 서쪽 개찰구 앞: 발매기, 벽돌 벽, 기둥, 개찰기, 표지
def has(n):return n in PP.INFO
MACH=['ticket_green','ticket_pink','ticket_black']
def machines(a,b,front,seq,fas=1.):
    """a-b: 벽 앞면. 아래 선반, 발매기 줄, 위쪽 빛나는 간판과 요금표"""
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));f=np.array(front,float);n_=np.array([(b-a)[1],-(b-a)[0]])/L;n_=n_ if n_@f>0 else -n_;F=PR.Fr(B,(a+b)/2,n_)
    F.box('stone',-L/2,L/2,-.36,.02,.10,.72,'xXyY',res=.12,collide=True);F.box('blackm',-L/2,L/2,-.30,.02,0,.10,'xXy');F.box('steel',-L/2,L/2,-.40,.02,.72,.75,'xXyYZz',res=.12);F.quad('panelw',(-L/2,-.004,.75),(L,0,0),(0,0,ZI-.75),res=.12)
    n=int((L-.3)/.74);x0=-n*.74/2+.37
    for i in range(n):
        x=x0+i*.74;k=seq[int(i*len(seq)/n)];p=F.p((x,-.004,0))[:2]
        if has(MACH[k]):PP.place(B,MACH[k],*p,PP.facing(*n_))
        else:
            F.box(('green','redm','blackm')[k],x-.36,x+.36,-.20,0,.75,1.95,'xXyYZ',mats={'y':'plastic'});F.quad('at3',(x-.34,-.205,.77),(.68,0,0),(0,0,1.16),uv=A3[f'm{k}'],sub=(3,4))
    F.box('white',-L/2,L/2,-.42,.0,2.10,2.13,'xXyz');F.box('panelw',-L/2,L/2,-.42,0,2.13,ZI,'xXy');x=-L/2+.1
    while x+4.<L/2:F.quad('at3lit',(x,-.425,2.15),(4.,0,0),(0,0,.30),uv=A3['tix'],sub=(6,1));F.quad('at3lit',(x,-.425,2.48),(4.,0,0),(0,0,.44),uv=A3['fare'],sub=(6,1));x+=4.3
    for x in np.arange(-L/2+.8,L/2,1.5):F.box('tube',x-.55,x+.55,-.30,-.26,2.08,2.11,'xXyYz');p=F.p((x,-.28,2.04));LAMPS.append((p[0],p[1],p[2],1))
    return F,L
dn=(MN1-MN0)/np.hypot(*(MN1-MN0));machines(MN0+dn*.5,MN1-dn*.3,(-1,0),[1,1,0,0,0,2,2,2,2,1])
ds=(MS1-MS0)/np.hypot(*(MS1-MS0));machines(MS0+ds*1.7,MS1-ds*.2,(-1,0),[0,0,2,2,1,2,2,2])
def brick(a,b,front,z1=ZI):return fascia('brick',a,b,0,z1,front,.10,th=.012)
def bquad(a,b,front,z1):                                     # 벽돌 무늬 크기(1.6m에 20장)를 맞춘 면
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));n_=np.array([(b-a)[1],-(b-a)[0]])/L;n_=n_ if n_@np.array(front,float)>0 else -n_;F=PR.Fr(B,(a+b)/2+n_*.012,n_);F.quad('brick',(-L/2,0,0),(L,0,0),(0,0,z1),res=.10,uvm=2.4);return F,L
F,L=bquad((-78.2,201.6),(-72.1,200.4),(0,-1),ZI);F.box('doorg',-.6,.5,-.02,0,.02,2.1,'xXyZ');F.box('steel',.32,.42,-.08,-.02,.95,1.1);F.box('steel',-2.4,-1.3,-.04,0,1.2,2.0,'xXyZz');F.quad('at2',(-2.36,-.044,1.24),(1.02,0,0),(0,0,.72),uv=A2['notice'],sub=(3,2))
for k,nm in enumerate(('a2','a3')):F.box('blackm',1.1+k*.95,1.98+k*.95,-.06,0,.5,2.1,'xXyZz');F.quad('at3lit',(1.14+k*.95,-.064,.55),(.80,0,0),(0,0,1.5),uv=(A3[nm][0]+.02,A3[nm][1],A3[nm][0]+.105,A3[nm][3]),sub=(2,4))
bquad((-78.4,203.9),(-78.2,201.6),(-1,0),ZI);bquad(MN0,(-78.4,203.9),(0,1),ZI)
bquad(MS0,MS0+ds*1.6,(-1,0),ZI);F,L=bquad(MS0,(-79.3,179.0),(0,1),ZI)
def pier(c,hw,mat,z1,ax=None):
    ax=UB if ax is None else ax;ay=np.array([-ax[1],ax[0]]);B.box(mat,(*c,0),ax*hw,ay*hw,z1,.07,2.,True)
pier(CA,.75,'concrete',ZB+.0);B.box('panelw',(*CA,ZB),E_*.75,UB*.75,ZV-ZB,.14)
pier(CC,.62,'concrete',ZI)
if has('map_pillar'):PP.place(B,'map_pillar',*CC,PP.facing(*WF))
else:
    B.box('blackm',(*CC,0),E_*.85,UB*.85,2.1,.12,1.,True)
    for f in(E_,-E_,UB,-UB):F=PR.Fr(B,CC+f*.852,f);F.quad('at3lit',(-.70,-.002,.62),(1.4,0,0),(0,0,1.34),uv=A3['map'],sub=(3,3))
pier(CJ,.62,'concrete',ZJ)
for f in(E_,-E_,UB,-UB):F=PR.Fr(B,CJ+f*.625,f);F.box('jrgreen',-.42,.42,-.03,0,1.0,2.30,'xXyZz');F.quad('at3lit',(-.41,-.034,1.01),(.82,0,0),(0,0,1.28),uv=A3['jrw'],sub=(3,4))
# 개찰기 줄: 남북으로 한 줄(확인: 실내지도의 경계선 x=-72.2)
gx=lambda y:-72.25+(y-190)*.012
gy=np.r_[178.9,180.10+np.arange(0,19.6,.75)]                         # 남쪽 끝 한 칸은 넓은 통로(폭 1.0m, 추정)
for i,y in enumerate(gy):PP.place(B,'gate_end' if i<2 else('gate_mid' if i%7==4 and has('gate_mid') else 'gate'),gx(y),y,PP.facing(-1,.012))
for y in(178.35,200.05):PP.place(B,'rail',gx(y),y,PP.facing(0,1) if 0 else PP.facing(-1,0))
if has('sign_west_gate'):
    for x,y in((-71.9,194.6),(-79.08,185.8)):PP.place(B,'sign_west_gate',x,y,PP.facing(-1,0),ZJ if x>-77 else ZI)
else:
    for y in(184.6,194.0):
        F=PR.Fr(B,(-74.0,y),(-1,0));F.box('jrgreen',-2.,2.,-.07,.07,2.34,2.76,'xXyYzZ')
        for r_ in(1,-1):G_=PR.Fr(B,(-74.0-r_*.072,y),(-r_,0));G_.quad('at2lit',(-1.95,0,2.36),(3.9,0,0),(0,0,.38),uv=A2['gates'],sub=(6,1))
        for x in(-1.6,1.6):F.box('steel',x-.015,x+.015,-.015,.015,2.76,ZJ,'xXyY')
for c in((-78.94,185.8),):
    if has('sign_direction'):PP.place(B,'sign_direction',*c,PP.facing(1,0),ZI);continue
    F=PR.Fr(B,c,(1,0));F.box('yellowm',-2.,2.,-.07,.07,2.36,2.81,'xXyYzZ')
    F.quad('at3lit',(-1.97,-.072,2.38),(3.94,0,0),(0,0,.41),uv=A3['yellow'],sub=(6,1));G_=PR.Fr(B,(c[0]-.072,c[1]),(-1,0));G_.quad('at2lit',(-1.97,0,2.38),(3.94,0,0),(0,0,.41),uv=A2['gates'],sub=(6,1))
    for x in(-1.6,1.6):F.box('steel',x-.015,x+.015,-.015,.015,2.81,ZI,'xXyY')
# 남쪽 벽: 로커와 현금인출기
sa,sb=np.array([-81.0,179.3]),np.array([-66.5,176.9]);us=(sb-sa)/np.hypot(*(sb-sa));ns=np.array([-us[1],us[0]])
wp=lambda t,o=0.:sa+us*t+ns*o
F,L=fascia('panelw',sa,sb,0,ZJ,ns,.10,th=.006)
pl('locker_8',wp(5.7,.72),ns)
for k,t in enumerate((1.95,2.95,3.95)):
    nm=('atm_red','atm_blue','atm_blue')[k]
    if has(nm):pl(nm,wp(t,1.0),ns)
    else:F=PR.Fr(B,wp(t,.92),ns);m_=('redm','bluem','bluem')[k];F.box(m_,-.47,.47,0,.9,0,2.1,'xXyZ',collide=True);F.quad('at3lit',(-.45,-.004,.62),(.9,0,0),(0,0,1.44),uv=A3['bnk' if k==0 else 'bnk2'],sub=(3,4))
# 개찰구 안쪽: 번호 기둥, 승강장으로 오르는 계단(모양은 추정)
for c,n_ in(((-64.6,179.6),'n15'),((-63.4,192.6),'n16'),((-61.0,198.4),'n15')):
    c=np.array(c);B.box('blackm',(*c,0),E_*.48,UB*.48,ZJ,.14,1.,True)
    for f in(E_,-E_,UB,-UB):F=PR.Fr(B,c+f*.484,f);F.quad('at3lit',(-.24,0,1.75),(.48,0,0),(0,0,.72),uv=A3[n_],sub=(2,2))
F=PR.Fr(B,(-61.6,184.25),(-1,0));F.quad('panelw',(-4.2,-.006,0),(8.4,0,0),(0,0,ZJ),res=.12)
for i in range(16):F.box('step',-3.9+i*.30,.9,-1.5,-.02,i*.16,(i+1)*.16,'xZ',res=None);
F.box('steel',-3.9,.9,-1.56,-1.50,0,.02,'yZ')
for i in range(16):                                         # 계단 옆판
    x0,x1=-3.9+i*.3,-3.6+i*.3;z0,z1=.16+i*.15,.16+(i+1)*.15;zz=np.linspace(0,1,4);V=np.array([F.p((x,-1.53,z*q)) for q in zz for x,z in((x0,z0),(x1,z1))]);B.add('panelw',V,np.tile(-F.ey,(8,1)),V[:,:2]*0,None,[t for q in range(3) for t in([2*q,2*q+1,2*q+3],[2*q,2*q+3,2*q+2])])
F.quad('panelw',(.9,-1.53,0),(0,1.5,0),(0,0,2.9),sub=(2,4),collide=True)
for z in(.86,.60):F.tube('jrgreen',[(-4.1,-1.5,z),(-3.9,-1.5,z+.1),(.9,-1.5,z+2.05 if z+2.05<2.9 else 2.88)],.022)
F.box('white',.9,4.1,-1.53,0,2.55,2.9,'xyz');F.quad('at3lit',(1.3,-.02,1.0),(1.35,0,0),(0,0,.84),uv=A3['a0'],sub=(3,2));F.quad('at3lit',(2.8,-.02,1.0),(1.35,0,0),(0,0,.84),uv=A3['a2'],sub=(3,2))
B.col.append(np.array([[F.p((-3.95,-1.55,0)),F.p((.95,-1.55,0)),F.p((.95,-1.55,2.5))],[F.p((-3.95,-1.55,0)),F.p((.95,-1.55,2.5)),F.p((-3.95,-1.55,2.5))],[F.p((-3.95,0,0)),F.p((-3.95,-1.55,0)),F.p((-3.95,-1.55,2.5))],[F.p((-3.95,0,0)),F.p((-3.95,-1.55,2.5)),F.p((-3.95,0,2.5))]]))
F=PR.Fr(B,(X1-.02,192.),(-1,0));F.quad('panelw',(-14,0,0),(28,0,0),(0,0,ZJ),res=.2);[F.quad('at3lit',(-12+k*4.6,-.02,.95),(2.2,0,0),(0,0,1.37),uv=A3[f'a{k%4}'],sub=(3,2)) for k in range(5)]
# 남서쪽 매점(보라색 간판): 실내지도 건물선에 맞춘 앞면, 물건은 소품
a,b=np.array([-87.60,182.45]),np.array([-90.95,167.95]);u_=(b-a)/np.hypot(*(b-a));n_=np.array([-u_[1],u_[0]]);n_=n_ if n_[0]>0 else -n_;L=np.hypot(*(b-a));F=PR.Fr(B,(a+b)/2+n_*.03,n_)
F.box('purple',-L/2,L/2,-.10,0,2.28,2.86,'xXyzZ',res=.14);x=-L/2+.2
while x+5.<L/2:F.quad('at3lit',(x,-.104,2.38),(5.,0,0),(0,0,.32),uv=A3['shop'],sub=(8,1));x+=6.2
for k,t in enumerate(np.arange(-L/2+.05,L/2-1.2,1.55)):
    F.box('purple',t,t+.10,-.06,0,0,2.28,'xXy')
    if k%4==0:F.quad('at3lit',(t+.12,-.01,.35),(1.40,0,0),(0,0,1.85),uv=(A3['a1'][0],A3['a1'][1],A3['a1'][0]+.10,A3['a1'][3]),sub=(3,3))
    elif k%4==1:F.quad('shutter',(t+.1,-.01,0),(1.45,0,0),(0,0,2.28),res=.12,uvm=1.92)
    else:
        F.quad('blackm',(t+.1,-.002,0),(1.45,0,0),(0,0,2.28));p=F.p((t+.82,-.30,0))[:2];pl(('cooler','shelf_drink','shelf_snack')[k%3],p+n_*0,n_)
        LAMPS.append((*(F.p((t+.8,-.6,0))[:2]),2.2,2))
pl('boxes',F.p((-2.2,-.75,0))[:2],n_);pl('wagon_b',F.p((-5.2,-1.1,0))[:2],n_)
# 남쪽 블록 앞면: 승강기·백화점 입구 자리
for (xa,ya),(xb,yb),k in(((-104.93,183.09),(-100.23,182.08),0),((-90.76,183.24),(-87.64,182.63),1)):
    a_,b_=np.array([xa,ya]),np.array([xb,yb]);nf=np.array([-(b_-a_)[1],(b_-a_)[0]]);nf/=np.hypot(*nf);c=(a_+b_)/2
    if k==0:
        PP.place(B,'poster_curry_b',*(c+nf*.01+(a_-b_)/np.hypot(*(a_-b_))*1.4),PP.facing(*nf));PP.place(B,'notice_board',*(c+nf*.01-(a_-b_)/np.hypot(*(a_-b_))*1.3),PP.facing(*nf));F=PR.Fr(B,c+nf*.02,nf);F.box('panelw',-2.4,2.4,-.02,0,2.8,ZV,'y',res=.16)
    else:PP.place(B,'map_board',*(c+nf*.01),PP.facing(*nf))
# 북쪽 통로 벽의 광고틀
for xx,yy,k in((-101.5,220,'curry2'),(-100.6,214,'map2'),(-90.4,206,'curry')):
    n_=-WF;PP.place(B,{'curry':'poster_curry_a','curry2':'poster_curry_b','map2':'map_board'}[k],*(np.array({-101.5:[-99.93,220.0],-100.6:[-101.12,214.],-90.4:[-90.97,206.]}[xx])+n_*.02),PP.facing(*n_))
