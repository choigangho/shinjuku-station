# 북쪽 지하철 서쪽 개찰구: 넓은 계단, 가게 통로, 발매기, 개찰구. 자리는 실내지도 B2(확인)와 2018년 사진 여덟 곳의 방위 계산
WELLM=Polygon([(-75.6,279.55),(-67.1,280.55),(-67.62,284.98),(-76.12,283.98)])                    # 승강장으로 내려가는 계단 구멍
mb_=MFLOOR.buffer(.3).bounds;fm=Flat(MZ,True,mb_,.11);cm=Flat(MC,False,mb_,.12)
MAPR=unary_union([LineString(q).buffer(1.0,cap_style=2) for q in(((-92.04,278.69),(-89.37,276.21)),((-87.2,275.8),(-77.4,276.95)))]).intersection(MFLOOR)
RAISED+=[(MZ,False,np.array(MFLOOR.exterior.coords)),(0.,True,np.array(MSTAIR.buffer(.02,join_style=2).exterior.coords)[:-1])]
fl_=MFLOOR.difference(WELLM);fm.put('mapron',MAPR.difference(WELLM),2.4,True)
for k_,g_ in((False,fl_.difference(EWL)),(True,fl_.intersection(EWL))):_ew[0]=k_;fm.put('mfloor',g_.difference(MAPR),1.6,True)
cm.put('mceil',fl_.difference(EWL),1.36);cm.put('mceil2',fl_.intersection(EWL),1.68)
# ---------- 벽: 구역 외곽과 가게 덩어리
STL=LineString([MO,MO1])
def mwallq(mat,p,q,z0=MZ,z1=MC,res=.12,col=True):
    """아래 0.10m는 회색 걸레받이. 줄눈 높이 0.62, 1.49, 2.36m(사진 각도로 계산)"""
    L=np.hypot(*(q-p));n=max(1,round(L/1.3))/2 if L>.8 else L/2.6
    if mat!='mwall':B.quad(mat,(*p,z0),(*(q-p),0),(0,0,z1-z0),res,2.,collide=col);return
    v=lambda z:-(z-MZ-.62)/1.74;B.quad(mat,(*p,z0),(*(q-p),0),(0,0,z1-z0),res,uv=(0,v(z1),n,v(z0)),collide=col)
    m_=np.array([(q-p)[1],-(q-p)[0]])/L*.012;B.quad('mbase',(*(p+m_),z0),(*(q-p),0),(0,0,.10),None,sub=(max(1,int(L/.8)),1))
MW=[]
for a,b in bwalls(MFLOOR):
    M_=Point((a+b)/2);L=np.hypot(*(b-a))
    if L<.03 or STL.distance(M_)<.15:continue
    MW.append((b,a));k_=max(1,int(L/9))
    for i in range(k_):p,q=b+(a-b)*i/k_,b+(a-b)*(i+1)/k_;mwallq('mwall',p,q)
MWL=[LineString(w) for w in MW]
def wfr(x,y,off=.0):
    """(x,y)에서 가장 가까운 벽에 붙는 좌표틀: x 오른쪽, y 벽 안쪽, z는 지하철 층 바닥에서"""
    P=Point(x,y);i=min(range(len(MW)),key=lambda i:MWL[i].distance(P));b,a=MW[i];d=(a-b)/np.hypot(*(a-b));t=np.clip((np.array([x,y])-b)@d,0,np.hypot(*(a-b)));n=np.array([d[1],-d[0]]);return PR.Fr(B,b+d*t+n*off,n,MZ),n
# ---------- 넓은 계단: 13단, 난간 네 줄, 기울어진 천장
W_=np.hypot(*(MO1-MO));T0,T1=MO-MS*MRUN,MO1-MS*MRUN;rh=-MZ/13
for i in range(13):
    o=T0+MS*.3*i;B.quad('mstone',(*(o+ME*W_),-(i+1)*rh),(*(-ME*W_),0),(0,0,rh),.12,1.2)
    if i<12:B.quad('mstone',(*o,-(i+1)*rh),(*(ME*W_),0),(*(MS*.3),0),.12,1.2)
    B.quad('rubber',(*(o-MS*.05),-i*rh+.004),(*(ME*W_),0),(*(MS*.054),0),None,sub=(24,1))
B.col.append(np.array([[[*T0,0],[*T1,0],[*MO1,MZ]],[[*T0,0],[*MO1,MZ],[*MO,MZ]]]))
B.quad('mstone',(*(T0-MS*.42),-.002),(*(ME*W_),0),(*(MS*.43),0),.12,1.2,collide=True)                # 계단 위 끝의 돌 띠
SZ=2.42                                                                                  # 계단 위쪽 개구부 높이(사진)
V=np.array([[*T0,SZ],[*T1,SZ],[*(MO1+MS*.02),MC],[*(MO+MS*.02),MC]]);n_=np.cross(V[1]-V[0],V[3]-V[0]);n_/=np.linalg.norm(n_);n_=n_ if n_[2]<0 else -n_;g=np.linspace(0,1,9);G_=np.array([V[0]+(V[1]-V[0])*u+(V[3]-V[0])*v for v in g for u in np.linspace(0,1,25)]);B.addfix('panelw',G_,np.tile(n_,(len(G_),1)),G_[:,:2],[t for j in range(8) for i in range(24) for t in([j*25+i,j*25+i+1,j*25+i+26],[j*25+i,j*25+i+26,j*25+i+25])])
for p,q,f in((T0,MO,ME),(T1,MO1,-ME)):fascia('mwall',p,q,MZ,SZ,f,.12);B.col.append(np.array([[[*p,MZ],[*q,MZ],[*q,2.]],[[*p,MZ],[*q,2.],[*p,2.]]]))
F,L=fascia('panelw',T0,T1,SZ,ZI,-MS,.12,th=.02);F.box('steel',-L/2,L/2,-.03,.02,SZ-.03,SZ+.03,'xXyYzZ')
for x,w,k in((-5.7,1.3,'s4'),(-4.2,1.9,'tix'),(-1.0,2.6,'navy'),(2.6,1.9,'tix'),(4.7,1.6,'s5')):F.quad('at6lit',(x,-.034,SZ+.05),(w,0,0),(0,0,.42),uv=A6[k],sub=(6,2))
for t in(.10,.335,.665,.90) if 0 else (.012,.26,.50,.74,.988):
    p=T0+ME*W_*t
    for h_,r_ in((.86,.021),(.64,.017)):B.tube('steel',[[*(p-MS*.3),h_],[*p,h_],[*(p+MS*MRUN),MZ+h_],[*(p+MS*(MRUN+.3)),MZ+h_]],r_,10)
    for s in(0,1.2,2.4,3.6):q=p+MS*s;z=MZ*s/MRUN;B.tube('steel',[[*q,z-.02],[*q,z+.86]],.018,8)
    if 0<t<.9:B.col.append(np.array([[[*p,0],[*(p+MS*MRUN),MZ],[*(p+MS*MRUN),MZ+1.2]],[[*p,0],[*(p+MS*MRUN),MZ+1.2],[*p,1.2]]]))
for c in((-94.64,230.5),(-87.38,229.08)):                                               # 계단 아래쪽 기둥
    c=np.array(c);B.box('mwall',(*c,MZ),ME*.72,-MS*.72*-1,2.95,.12,2.6,True);KCOLS.append((*c,.72,MZ))
for s_ in(.18,.50,.82):                                                                  # 계단 천장의 형광등
    for v in(.35,.8):
        p=T0+ME*W_*s_+MS*MRUN*v;z=SZ+(MC-SZ)*v-.03;B.quad('tube',(*(p-ME*1.2-MS*.05),z+.02*0),(*(MS*.10),(MC-SZ)*.10/MRUN),(*(ME*2.4),0),sub=(1,4));LAMPS.extend([(*(p+ME*q),z-.05,1) for q in(-.8,0,.8)])
# 광장 쪽: 계단 앞 검은 화면 기둥, 로커, 식당가로 오르는 옆 계단
for c in((-94.79,227.0),(-87.45,225.5),(-80.35,224.1)):                                 # 기둥 심은 실내지도, 화면이 달린 겉은 사진
    c=np.array(c)-MS*.35;PP.place(B,'pillar_dark',*c,PP.facing(*-MS),0.);KCOLS.append((*c,.88,0.))
pl('locker_11',(-83.3,225.23),-MS) if 0 else None
F,L=fascia('panelw',(-86.4,225.85),(-81.0,224.8),0,ZI,-MS,.12,th=.03);pl('locker_8',F.p((.1,-.02,0))[:2],-MS);F.box('redm',-1.5,1.5,-.05,0,2.36,2.86,'xXyzZ');F.quad('at6lit',(-1.45,-.054,2.39),(2.9,0,0),(0,0,.44),uv=A6['s5'],sub=(6,2))
F=PR.Fr(B,((-101.75-98.85)/2,(228.98+228.42)/2),-MS,0.);w=1.47
for i in range(15):F.quad('mstone',(-w,i*.3,i*.165),(2*w,0,0),(0,0,.165),res=.14,uvm=1.2);F.quad('mstone',(-w,i*.3,(i+1)*.165),(2*w,0,0),(0,.3,0),res=.14,uvm=1.2);F.quad('yellowm',(-w,i*.3-.003,(i+1)*.165+.003),(2*w,0,0),(0,.04,0),sub=(6,1))
F.quad('panelw',(-w,0,0),(0,4.6,0),(0,0,4.9),res=.14);F.quad('panelw',(w,4.6,0),(0,-4.6,0),(0,0,4.9),res=.14);F.quad('panelw',(-w,4.55,2.4),(2*w,0,0),(0,0,2.5),res=.14);F.quad('panelw',(-w,.0,2.6),(0,4.6,2.2),(2*w,0,0),res=.14);F.box('panelw',-w-.05,w+.05,-.03,.05,2.35,ZI,'xXyYz')
B.col.append(np.array([[F.p((-w-.1,-.02,0)),F.p((w+.1,-.02,0)),F.p((w+.1,-.02,2.5))],[F.p((-w-.1,-.02,0)),F.p((w+.1,-.02,2.5)),F.p((-w-.1,-.02,2.5))]]))
for x in(-w+.07,w-.07):F.tube('steel',[(x,-.2,.86),(x,0,.86),(x,4.5,.86+2.47)],.021);[F.tube('steel',[(x,t,t*.55),(x,t,t*.55+.86)],.016) for t in(0,1.5,3.)]
F.quad('at6lit',(-1.35,-.034,2.40),(2.7,0,0),(0,0,.5),uv=A6['yB'],sub=(6,2));F.box('orange',w+.03,w+.55,-.08,0,0,2.3,'xXyZ');F.quad('at6lit',(w+.06,-.084,.35),(.46,0,0),(0,0,1.9),uv=A6['eat'],sub=(2,5));p=F.p((0,1.8,3.2));LAMPS.append((*p,1));p=F.p((0,3.4,4.0));LAMPS.append((*p,1))
EXTRA.append(np.array(MUPS.exterior.coords)[:4])
# ---------- 천장 등: 반사갓에 묻힌 두 줄 형광등이 길게 이어짐(사진)
BLKD=MFLOOR.buffer(-.35)
def mlight(p,q,w=.30):
    """p-q를 잇는 긴 등. 막힌 곳은 끊는다"""
    p,q=np.array(p,float),np.array(q,float)
    for l in getattr((x_:=LineString([p,q]).intersection(BLKD)),'geoms',[x_]):
        if l.is_empty or l.length<1.2:continue
        a,b=np.array(l.coords[0]),np.array(l.coords[-1]);L=np.hypot(*(b-a));d=(b-a)/L;m=np.array([-d[1],d[0]]);k=int(L/2.5)+1
        B.quad('mrefl',(*(a-m*w/2),MC-.012),(*(m*w),0),(*(d*L),0),sub=(1,k*2))
        for s in(-.065,.065):B.quad('tube',(*(a+m*(s-.018)),MC-.030),(*(m*.036),0),(*(d*L),0),sub=(1,k))
        for s in(-1,1):o=a+m*s*(w/2+.012);B.box('msteel',(*(o+d*L/2),MC-.022),d*L/2,m*.012,.022,bottom=True)
        n=max(1,round(L/1.25))
        for i in range(n):LAMPS.append((*(a+d*(i+.5)*L/n),MC-.05,7))
at=lambda u,t:MO+ME*u+MS*t
ew=lambda u,t:np.array([-92.0,279.0])+MD*u+MN*t
mlight(at(-1.6,1.6),at(-1.6,38.));mlight(at(1.7,22.),at(1.7,38.));mlight(at(8.1,1.6),at(8.1,37.));mlight(at(15.6,1.2),at(15.6,38.));mlight(at(1.6,1.6) if 0 else at(3.5,1.7),at(13.0,1.7));mlight(at(4.4,24.5),at(14.,24.5));mlight(at(10.2,30.),at(17.2,30.))
for a,b in(((-30,10.9),(-4.,10.9)),((-.5,11.3),(30,11.3)),((-30,6.6),(-4.5,6.6)),((-30,1.),(-9.,1.)),((-3.2,13.8),(-3.2,19.5)),((3.,1.4),(19.,1.4)),((3.,6.6),(15.5,6.6)),((-3.6,-6.),(-3.6,8.5)),((-30,-5.2),(-7.,-5.2)),((20.,-4.2),(41.,-4.2)),((7.5,-2.6),(17.,-2.6)),((-2.,-5.4),(19.,-5.4)),((-3.,-12.),(17.,-12.))):mlight(ew(*a),ew(*b))
# ---------- 기둥: 흰 판으로 감싼 네모 기둥, 둥근 기둥
def mpil(c,hx,hy,ax,sq=True):
    c=np.array(c,float);ay=np.array([-ax[1],ax[0]]);cs=[c-ax*hx-ay*hy,c+ax*hx-ay*hy,c+ax*hx+ay*hy,c-ax*hx+ay*hy]
    for i in range(4):mwallq('mwall',cs[i],cs[(i+1)%4])
    for s in(cs[0],cs[1]):o=2*c-s;B.col.append(np.array([[[*s,MZ],[*o,MZ],[*o,MC]],[[*s,MZ],[*o,MC],[*s,MC]]]))
    KCOLS.append((*c,min(hx,hy),MZ));MP.append((c,hx,hy,ax))
MP=[];mpil((-88.87,260.04),1.15,1.0,ME)
for c in((-89.90,270.28),(-82.73,271.13),(-75.55,271.98)):mpil(c,1.15,1.0,MD)
mpil((-109.8,289.53),.95,1.25,MD);mpil((-98.4,280.0),1.35,1.75,MD) if 0 else None
for c,r in(((-107.66,280.22),.65),((-103.35,280.3),.62),((-105.3,295.6),.45),((-111.31,294.9),.45),((-113.95,280.0),1.0),((-64.26,280.65),.45),((-59.26,281.14),.45),((-65.07,287.48),.45),((-60.09,288.07),.45),((-63.06,284.18),.5),((-111.9,300.),.4)):
    if not MFLOOR.buffer(-r-.05).contains(Point(c)):continue
    B.lathe('mwall',*c,[(r,MZ+.10),(r,MC)],40,res=.12,uvm=1.74);B.lathe('mbase',*c,[(r+.008,MZ),(r+.008,MZ+.10)],40);KCOLS.append((*c,r,MZ));t=np.linspace(0,2*np.pi,17)
    for a,b in zip(t,t[1:]):p0,p1=[c[0]+r*np.cos(a),c[1]+r*np.sin(a)],[c[0]+r*np.cos(b),c[1]+r*np.sin(b)];B.col.append(np.array([[[*p0,MZ],[*p1,MZ],[*p1,MC]],[[*p0,MZ],[*p1,MC],[*p0,MC]]]))
# 기둥 면의 포스터와 안내
def onp(k,f,x,z,w,h,uv,lit=True,fr='steel'):
    c,hx,hy,ax=MP[k];ay=np.array([-ax[1],ax[0]]);n=(ax,ay,-ax,-ay)[f];F=PR.Fr(B,c+n*((hx,hy)[f%2]+.004),n,MZ)
    if fr:F.box(fr,x-w/2-.03,x+w/2+.03,-.035,0,z-.03,z+h+.03,'xXyzZ')
    F.quad('at6lit' if lit else 'at6',(x-w/2,-.038 if fr else -.004,z),(w,0,0),(0,0,h),uv=A6[uv],sub=(3,3));return F
onp(0,2,-.35,.75,.62,.86,'p1',0);onp(0,2,.4,.75,.62,.86,'p2',0);onp(0,3,.55,.72,.62,.95,'p3',0);onp(0,3,0,2.18,1.7,.40,'purp');onp(0,1,0,.62,1.5,.95,'wide');onp(0,0,0,2.18,1.7,.40,'navy2')
for k in(1,2,3):onp(k,3,0,2.02,1.35,.42,'east',0,None);onp(k,1,-.35,.8,.7,1.0,f'p{k}',0);onp(k,0,0,.8,.7,1.0,f'p{(k+1)%4}',0);onp(k,2,0,.75,1.3,.72,'wide')
c,hx,hy,ax=MP[2];F=PR.Fr(B,c-MN*(hy+.004),-MN,MZ);F.box('msteel',-.38,.42,-.05,0,.02,1.38,'xXyZ',res=.1);F.lathe if 0 else None;F.quad('redm',(-.22,-.054,1.14),(.14,0,0),(0,0,.14));F.quad('redm',(0,-.054,1.17),(.08,0,0),(0,0,.08));F.box('blackm',-.38,.42,-.052,-.05,1.06,1.07,'y')
# ---------- 가게: 덧문 내린 앞면, 주황 띠와 간판(이름은 모두 지어냄)
def mshop(x,y,w,sg,mat='mshut',band=True,x0=0.,z1=2.12):
    F,n=wfr(x,y);F.quad(mat,(x0-w/2,-.02,0),(w,0,0),(0,0,z1),res=.12,uvm=1.92 if 'shut' in mat else 1.6)
    for s in(-w/2,w/2):F.box('msteel',x0+s-.05,x0+s+.05,-.06,0,0,z1,'xXy')
    d=.42 if band else .06
    if band:F.box('orange',x0-w/2-.05,x0+w/2+.05,-.42,0,2.40,MH,'xXyz',res=.14);F.quad('at6lit',(x0+w/2-.75,-.425,2.44),(.7,0,0),(0,0,.24),uv=(A6['band'][0]+.158,A6['band'][1],A6['band'][2],A6['band'][3]),sub=(2,1))
    F.box('blackm' if sg in('s0','s2','s4') else 'white',x0-w/2-.05,x0+w/2+.05,-d,0,z1-.02,2.40,'xXyz',res=.14)
    if sg:l=min(w-.2,1.9);F.quad('at6lit',(x0-l/2,-d-.004,z1),(l,0,0),(0,0,.27),uv=A6[sg],sub=(5,2))
    F.quad('at6',(x0+w/2-1.0,-.026,.35),(.75,0,0),(0,0,.20),uv=(A6['band'][0],A6['band'][1],A6['band'][0]+.14,A6['band'][3]));return F
# 가운데 얇은 가게 덩어리(동·서·남·북 면), 그 북쪽 빵 가게, 매점 덩어리
mshop(-86.2,233.86,2.0,'s0');mshop(-87.35,235.2,2.0,'s0');mshop(-84.95,235.5,2.0,'s0')
for y,s in((239.5,'s1'),(243.6,'s4'),(247.8,'s2')):u=at(13.2,y-231.4)[0];mshop(-84.1+(y-239.5)*.1945,y,3.3,s);mshop(-85.6+(y-239.5)*.1945,y+.3,3.3,s if y>241 else 's3')
mshop(-83.0,251.5,2.0,'s2');mshop(-82.3,254.9,2.0,'s3');mshop(-80.9,256.5,3.2,'s3');mshop(-83.3,256.8,3.2,'s3',band=True);mshop(-81.5,259.4,2.0,'s3')
for x,y,w in((-81.15,262.35,2.7),(-79.35,263.75,3.1),(-82.3,264.35,3.1),(-80.55,265.75,2.7)):
    F,n=wfr(x,y);F.quad('mshut',(-w/2,-.02,0),(w,0,0),(0,0,2.1),res=.12,uvm=1.92);F.box('white',-w/2-.1,w/2+.1,-.30,0,2.1,2.5,'xXyzZ',res=.14);F.quad('at5lit',(-w/2,-.304,2.14),(w,0,0),(0,0,.32),uv=A5['kiosk'],sub=(6,1))
    for q in(-w/2+.12,w/2-.12):F.box('mnavy',q-.06,q+.06,-.05,0,0,2.1,'xXy');F.box('bluem',q-.06+(.16 if q<0 else -.16),q+.06+(.16 if q<0 else -.16),-.045,0,0,2.1,'xXy')
# 동쪽 벽: 구두 수선, 철문, 자판기, 물품 보관, 승강기, 닫힌 가게
F=mshop(-79.35,235.0,2.6,'s5','white',False);F.box('bluem',-1.35,-1.0,-.12,0,0,2.1,'xXyZ');F.box('bluem',1.0,1.35,-.12,0,0,2.1,'xXyZ')
F,n=wfr(-80.2,231.4);F.box('msteel',-.75,.75,-.03,0,0,2.0,'xXyZ',res=.1);[F.box('blackm',-.68,.68,-.034,-.03,.15+i*.085,.17+i*.085,'yz') for i in range(20)]
def mp(name,x,y,o=.02):F,n=wfr(x,y);pl(name,F.p((0,-o,0))[:2],n,MZ)
mp('vending_white',-78.6,238.6);mp('vending_red',-78.4,239.8);mshop(-77.1,245.7,2.9,None,'shutterw',False);F,n=wfr(-77.1,245.7);F.quad('at6lit',(-1.3,-.07,2.2),(2.6,0,0),(0,0,.42),uv=A6['purp'],sub=(5,2))
F,n=wfr(-77.75,242.0);F.box('orange',-.45,.45,-.05,0,0,2.1,'xXyZ');F.quad('at6lit',(-.38,-.054,.35),(.76,0,0),(0,0,1.6),uv=A6['eat'],sub=(3,4))
for y in(251.2,253.6,255.6):                                                              # 승강기 문 세 짝
    F,n=wfr(-74.7+(y-253.6)*.19,y);F.box('msteel',-.62,.62,-.05,0,0,2.2,'xXyZ',res=.1);F.box('doorg',-.5,.5,-.056,-.05,0,2.1,'y');F.box('blackm',-.004,.004,-.058,-.056,0,2.1,'y');F.box('steel',.72,.86,-.02,0,.95,1.35,'xXyzZ')
for y,s in((259.5,None),(263.2,'s4'),(267.2,'s1'),(270.7,None)):mshop(-74.2+(y-262)*.195,y,3.3,s,'shutterw',False)
# 서쪽 벽: 찻집, 닫힌 출입구, 관광 안내판, 발매기
mshop(-100.6,236.6,4.4,'s4','mshut',False);F,n=wfr(-99.3,243.2);F.quad('shutterw',(-1.4,-.02,0),(2.8,0,0),(0,0,2.3),res=.12,uvm=1.92);F,n=wfr(-99.2,247.0);F.quad('shutterw',(-2.4,-.02,0),(4.8,0,0),(0,0,2.3),res=.12,uvm=1.92)
for s in(-.8,1.5):F.box('msteel',s-.45,s+.45,-.04,-.02,0,2.05,'xXyZ',res=.1)
F,n=wfr(-99.0,247.0);F.quad('at6lit',(-1.4,-.05,2.34),(2.8,0,0),(0,0,.34),uv=A6['yA'],sub=(5,1))
F,n=wfr(-96.95,254.3);F.box('msteel',-.6,.6,-.05,0,0,2.2,'xXyZ',res=.1);F.box('doorg',-.45,.45,-.056,-.05,.05,2.08,'y')
F,n=wfr(-96.0,258.8);F.box('redm',-2.85,2.85,-.10,0,.12,2.62,'xXyzZ',res=.12);F.quad('at6lit',(-2.8,-.104,.16),(5.6,0,0),(0,0,2.42),uv=A6['board'],sub=(12,6));F.box('steel',-2.8,.2,-.24,-.10,.86,.90,'xXyzZ')
for q in(-2.2,-1.4,-.6):pl('rack_mag',F.p((q,-.30,0))[:2],n,MZ) if 0 else None
F,n=wfr(-94.55,266.5);F.box('bluem',-3.1,3.1,-.03,0,.0,2.1,'xXy',res=.12);F.box('panelw',-3.1,3.1,-.42,0,.0,.74,'xXyZ',res=.12,collide=True);F.quad('at6lit',(-3.0,-.30,2.0),(6.0,0,0),(0,.16,.60),uv=A6['fare'],sub=(12,2));F.box('white',-3.1,3.1,-.46,0,2.60,MH,'xXyz',res=.14);F.box('tube',-3.0,3.0,-.40,-.35,2.56,2.59,'xXyYz')
for k in range(7):q=-2.62+k*.87;PP.place(B,('odq_ticket_blue','odq_ticket_blue2')[k%3==2],*F.p((q,-.034,0))[:2],PP.facing(*n),MZ)
for q in(-2.4,-.8,.8,2.4):p=F.p((q,-.6,2.5));LAMPS.append((*p[:3],2))
# 가운데 에스컬레이터 덩어리: 음식 그림 벽과 주황 모서리
for y in(240.8,243.6,246.4,249.2):
    F,n=wfr(-95.4+(y-240.8)*.1945,y);F.box('orange',-1.36,1.36,-.03,0,.2,2.3,'xXyzZ');F.quad('at6lit',(-1.33,-.034,.24),(2.66,0,0),(0,0,2.02),uv=A6['mural'],sub=(5,4))
for y in(241.3,248.4):F,n=wfr(-89.6+(y-241.3)*.1945,y);F.box('steel',-1.15,1.15,-.05,0,.55,1.98,'xXyzZ');F.quad('at6lit',(-1.1,-.054,.6),(2.2,0,0),(0,0,1.33),uv=A6['wide'],sub=(4,3))
F,n=wfr(-95.0,239.3);F.box('orange',-.75,.75,-.03,0,0,2.3,'xXyZ');F.quad('at6lit',(-.72,-.034,.15),(.5,0,0),(0,0,2.05),uv=A6['eat'],sub=(2,5));F.quad('at6lit',(-.2,-.034,.15),(.92,0,0),(0,0,2.05),uv=(A6['mural'][0],A6['mural'][1],A6['mural'][0]+.10,A6['mural'][3]),sub=(3,5))
F,n=wfr(-93.3,237.5);F.quad('at6lit',(-.85,-.02,2.2),(1.7,0,0),(0,0,.42),uv=A6['purp'],sub=(4,2));F.box('blackm',.25,.75,-.04,0,.9,1.7,'xXyzZ');F.quad('at6lit',(.28,-.044,.93),(.44,0,0),(0,0,.74),uv=A6['p2'],sub=(2,3))
# 남쪽 끝: 계단 옆 덧문
F=mshop(-82.2,228.9,2.6,None,'shutterw',False);F=mshop(-99.7,232.2,2.8,None,'shutterw',False)
# ---------- 개찰구: 분홍·파랑 개찰기, 노란 안내 띠, 화강석 바닥 띠
for nm,to in(('mgate_','mgate'),('mgateb_','mgateb')):
    for e_ in('','_end'):PP._C[nm+e_]={k.replace('prop_salmon',to):v for k,v in PP.load('odq_gate'+e_).items()}
def mgates(a,b,n,nin,blue=()):
    """a-b를 잇는 개찰기 줄. nin: 바깥(표를 넣기 전) 방향"""
    a,b=np.array(a,float),np.array(b,float);nin=np.array(nin,float);F,L=PR.Fr(B,(a+b)/2,nin,MZ),np.hypot(*(b-a))
    for k in range(n):x=-L/2+.12+k*(L-.24)/(n-1);PP.place(B,('mgateb_' if k in blue else 'mgate_')+('_end' if k==n-1 else ''),*F.p((x,0,0))[:2],PP.facing(*nin),MZ)
def mband(a,b,nin,w=.16):
    a,b=np.array(a,float),np.array(b,float);nin=np.array(nin,float);L=np.hypot(*(b-a))
    for n_ in(nin,-nin):F=PR.Fr(B,(a+b)/2+n_*w,n_,MZ);F.quad('at6lit',(-L/2,-.004,2.24),(L,0,0),(0,0,.44),uv=A6['gate'] if L>5 else (A6['gate'][0],A6['gate'][1],A6['gate'][0]+.20,A6['gate'][3]),sub=(14,2))
    F.box('msteel',-L/2-.02,L/2+.02,-.012,2*w+.012,2.68,MH,'xXyY');F.box('msteel',-L/2-.02,L/2+.02,-.012,2*w+.012,2.20,2.24,'xXyYz')
Gd=np.array([-89.37,276.21])-np.array([-92.04,278.69]);Gd/=np.hypot(*Gd);Gn=np.array([Gd[1],-Gd[0]]);Gn=Gn if Gn[1]<0 else -Gn
mgates((-87.07,275.79),(-84.53,276.09),4,-MN,(3,));mgates((-82.35,276.35),(-77.76,276.89),6,-MN,(0,4,5));mgates((-92.04,278.69),(-89.37,276.21),5,Gn,(1,2));mgates((-92.30,283.80),(-92.08,281.99),3,(-1,-.12),(1,))
mgates((-88.83,287.29),(-87.57,287.44),2,MN,(0,));mband((-87.9,275.7),(-76.5,277.05),-MN);mband((-92.1,278.75),(-89.0,275.87),Gn);mband((-92.35,284.4),(-92.0,281.4),(-1,-.12))
def mpc(a,b,h=MH):                                                                        # 개찰구 사이 흰 기둥
    a,b=np.array(a,float),np.array(b,float);mpil((a+b)/2,np.hypot(*(b-a))/2,.62,(b-a)/np.hypot(*(b-a)))
mpc((-89.1,276.0),(-87.45,275.75));mpc((-84.15,276.13),(-82.75,276.3));mpc((-77.4,277.0),(-75.9,277.2))
def mfence(a,b,kind='glass'):
    """개찰구 안팎을 나누는 낮은 벽과 유리(모양은 사진, 높이는 추정)"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));d=(b-a)/L;m=np.array([-d[1],d[0]]);c=(a+b)/2
    B.box('mwall' if kind!='blue' else 'mnavy',(*c,MZ),d*L/2,m*.06,1.0 if kind!='blue' else 1.75,.12,2.6,True)
    if kind!='blue':
        for z in(1.0,1.96):B.box('steel',(*c,MZ+z),d*L/2,m*.03,.035,bottom=True)
        for t in np.linspace(0,L,max(2,int(L/1.6)+1)):B.box('steel',(*(a+d*t),MZ),d*.025,m*.03,1.99)
    B.col.append(np.array([[[*a,MZ],[*b,MZ],[*b,MZ+2.]],[[*a,MZ],[*b,MZ+2.],[*a,MZ+2.]]]))
mfence((-87.5,287.45),(-78.2,288.6));mfence((-78.2,288.6),(-78.05,287.77));mfence((-78.05,287.77),(-70.2,288.70));mfence((-92.05,281.9),(-91.84,279.9),'blue');mfence((-91.84,279.9),(-92.05,278.85),'blue')
mfence((-92.3,283.9),(-90.6,286.5));mfence((-90.6,286.5),(-88.95,287.25))
F=PR.Fr(B,(-89.4,285.0),(-.70,.72),MZ);F.box('panelw',-1.2,1.2,0,.7,0,1.04,'xXyYZ',res=.1,collide=True);F.box('stone',-1.25,1.25,-.05,.75,1.04,1.08,'xXyYzZ');F.box('plastic',-.8,-.4,.2,.5,1.08,1.42);F.box('blackm',.3,.8,.25,.3,1.10,1.45);F.box('mnavy',-1.2,1.2,-.02,.72,2.3,MH,'xXyYz')
for q in(-1.2,1.2):F.box('steel',q-.03,q+.03,.3,.36,1.08,2.3,'xXyY')
# 개찰구 안: 승강장 계단(막힘), 파란 기계, 포스터
wc=np.array(WELLM.exterior.coords)[:4];EXTRA.append(wc);r=np.array(orient(WELLM).exterior.coords)
for a,b in zip(r,r[1:]):
    if np.hypot(*((a+b)/2-(wc[0]+wc[3])/2))<.2:continue
    B.quad('mwall',(*b,MZ-3.4),(*(a-b),0),(0,0,3.4+(MH if a[0]>-70 or 1 else 0)),.16,2.6,collide=True)
F=PR.Fr(B,(wc[0]+wc[3])/2,-MD,MZ);w=np.hypot(*(wc[0]-wc[3]))/2
for i in range(20):F.quad('mstone',(-w,i*.3,-(i+1)*.165),(2*w,0,0),(0,.3,0),res=.16,uvm=1.2);F.quad('yellowm',(-w,i*.3-.01,-i*.165+.003),(2*w,0,0),(0,.04,0),sub=(8,1))
F.quad('mfloor',(-w,6.,-3.3),(2*w,0,0),(0,2.6,0),res=.18,uvm=1.6);F.quad('mceil2',(-w,0,MH),(0,8.6,-2.6),(2*w,0,0),res=.16,uvm=1.68)
B.col.append(np.array([[F.p((-w,.05,-.1)),F.p((w,.05,-.1)),F.p((w,.05,2))],[F.p((-w,.05,-.1)),F.p((w,.05,2)),F.p((-w,.05,2))]]))
for x in(-w+.07,0,w-.07):
    for h_,r_ in((.86,.021),(.62,.017)):F.tube('steel',[(x,-.5,h_),(x,0,h_),(x,6.,h_-3.3)],r_)
    for t in(0,1.5,3.,4.5):F.tube('steel',[(x,t,-.55*t),(x,t,-.55*t+.86)],.017)
F.quad('at6lit',(-1.6,.9,2.0),(3.2,0,0),(0,0,.36),uv=A6['navy'],sub=(6,1));[LAMPS.append((*F.p((x_,y_,2.3-y_*.33)),1)) for x_ in(-1.2,1.2) for y_ in(1.5,4.,6.5)]
for x in(-1.2,1.2):F.quad('tube',(x-.05,3.0,MH-.93),(0,1.2,-.363),(.10,0,0),sub=(3,1))
for x,y,m_ in((-85.6,283.6,'bluem'),(-84.6,283.75,'bluem'),(-88.6,280.9,'mnavy')):F=PR.Fr(B,(x,y),-MN,MZ);F.box(m_,-.42,.42,0,.6,0,1.75,'xXyYZ',res=.1,collide=True);F.box('gloss2',-.32,.32,-.01,0,.95,1.5,'y');F.box('plastic',-.3,.3,-.012,0,.4,.8,'y')
# ---------- 개찰구 바깥 북쪽·서쪽 벽
F,n=wfr(-88.4,292.6);F.box('steel',-1.5,.1,-.05,0,.62,1.92,'xXyzZ');F.quad('at6lit',(-1.47,-.054,.65),(1.54,0,0),(0,0,1.24),uv=A6['wide'],sub=(4,3))
for k,(x,y) in enumerate(((-86.6,292.6),(-83.,292.6),(-80.6,292.9))):F,n=wfr(x,y);F.box('blackm',-.72,.72,-.04,0,.7,1.9,'xXyzZ');[F.quad('at6lit',(q,-.044,.73),(.67,0,0),(0,0,1.14),uv=A6[f'p{(k*2+i)%4}'],sub=(2,3)) for i,q in enumerate((-.69,.02))]
F,n=wfr(-91.3,292.0);F.quad('at6',(-.28,-.012,.55),(.56,0,0),(0,0,1.45),uv=A6['b14'],sub=(2,3));mp('hydrant',-78.45,293.2);mp('vending_white',-76.2,293.6);mp('vending_red',-75.,293.7);mp('flyer_stand',-73.6,293.9)
F,n=wfr(-102.9,289.2);F.quad('at6',(-.33,-.012,.5),(.66,0,0),(0,0,1.7),uv=A6['b14'],sub=(2,3));F,n=wfr(-101.2,289.2);F.quad('at6lit',(-.28,-.03,1.2),(.56,0,0),(0,0,.80),uv=A6['lost'],sub=(2,2));F,n=wfr(-99.9,289.3);F.box('steel',-.42,.42,-.05,0,.6,1.9,'xXyzZ');F.quad('at6lit',(-.39,-.054,.63),(.78,0,0),(0,0,1.24),uv=A6['p0'],sub=(3,3))
for x,y in((-96.4,297.0),):pass
for k,x in enumerate((-97.3,-94.9)):F,n=wfr(x,300.3);pl('locker_8' if k else 'locker_4',F.p((0,-.02,0))[:2],n,MZ)
# 분홍 매점 덩어리와 자동 발권기
for x,y,w in((-97.8,282.0,1.5),(-96.0,280.2,2.9),(-99.3,280.0,2.4),(-97.3,278.3,1.5)):F,n=wfr(x,y);F.quad('mpink',(-w/2,-.012,.10),(w,0,0),(0,0,MH-.10),res=.12)
F,n=wfr(-97.2,278.1);F.box('plastic',-.55,.55,-.65,0,0,1.95,'xXyZ',res=.1,collide=True);F.quad('at6lit',(-.5,-.655,1.62),(1.0,0,0),(0,0,.24),uv=A6['tix'],sub=(3,1));F.box('gloss2',-.35,.35,-.66,-.65,.95,1.4,'y')
for k,x in enumerate((-123.4,)):pass
for y in np.arange(275.,299.,4.6):F,n=wfr(-123.95,y);F.quad('shutterw',(-2.2,-.02,0),(4.4,0,0),(0,0,2.3),res=.14,uvm=1.92) if MFLOOR.buffer(.1).contains(Point(-123.5,y)) else None
for y in np.arange(278.,293.,4.6):F,n=wfr(-50.05,y);F.quad('shutterw',(-2.2,-.02,0),(4.4,0,0),(0,0,2.3),res=.14,uvm=1.92) if MFLOOR.buffer(.1).contains(Point(-50.5,y)) else None
for x in(-117.,-112.,-107.5):F,n=wfr(x,271.3);F.box('steel',-1.05,1.05,-.05,0,.7,1.95,'xXyzZ');F.quad('at6lit',(-1.02,-.054,.73),(2.04,0,0),(0,0,1.19),uv=A6['wide'] if int(-x)%2 else A6['mural'],sub=(4,3))
for k,x in enumerate((-66.5,-62.,-57.5)):
    for y in(276.,293.3):F,n=wfr(x,y);F.box('steel',-.75,.75,-.05,0,.7,1.95,'xXyzZ');F.quad('at6lit',(-.72,-.054,.73),(1.44,0,0),(0,0,1.19),uv=A6['wide'] if (k+int(y))%2 else A6['mural'],sub=(4,3))
# ---------- 매달린 안내(뒷면도 같은 그림)
def mhang(c,f,w,h,uv,z=2.12,uv2=None):
    c=np.array(c,float);f=np.array(f,float)
    for s,u in((1,uv),(-1,uv2 or uv)):F=PR.Fr(B,c+f*s*.07,f*s,MZ);F.quad('at6lit',(-w/2,-.004,z),(w,0,0),(0,0,h),uv=A6[u],sub=(8,2))
    F.box('msteel',-w/2-.02,w/2+.02,-.006,.146,z-.025,z,'xXyYz');F.box('msteel',-w/2-.02,w/2+.02,-.006,.146,z+h,z+h+.025,'xXyYZ');F.box('msteel',-w/2-.02,-w/2,-.006,.146,z,z+h,'xXyY');F.box('msteel',w/2,w/2+.02,-.006,.146,z,z+h,'xXyY')
    if z+h<MH-.05:
        for x in(-w*.35,w*.35):F.tube('white',[(x,.07,z+h),(x,.07,MH)],.016,8)
mhang(at(15.2,4.6),-MS,2.9,.32,'navy',2.16,'yA');mhang(at(3.1,2.6),-MS,2.4,.30,'navy',2.2,'yA');mhang(at(3.4,30.),-MS,2.3,.33,'tix',2.18,'yA');mhang(at(15.6,27.),-MS,2.4,.33,'tix',2.18,'purp');mhang(at(11.4,33.6),MS,2.6,.30,'yA',2.2,'navy')
mhang((-79.2,271.6),-MN,2.6,.30,'navy',2.2,'yA');mhang((-94.6,289.9),MD,2.6,.32,'yB',2.2,'navy');mhang((-95.4,275.),-MN,2.4,.30,'navy',2.2,'yA');mhang((-103.6,284.5),MD,2.4,.30,'navy2',2.2,'yB');mhang((-73.,290.6),-MD,2.4,.30,'yB',2.2,'navy2');mhang((-100.4,287.8),-MD,1.9,.30,'navy',2.2,'yB') if 0 else None
# 점자블록: 자리는 실내지도 B2
def mtac(a,b):
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));d=(b-a)/L;m=np.array([-d[1],d[0]])
    for i in range(int(L/.3)):
        c=a+d*(.15+i*.3)
        if WELLM.buffer(.1).contains(Point(c)) or any(np.hypot(*(c-p[:2]))<p[2] and p[3]<-1 for p in KCOLS):continue
        B.box('ktac',(*c,MZ),d*.148,m*.148,.004,uvm=.6)
        for q in range(4):o=c+m*(-.1125+.075*q);B.quad('ktac',(*(o-d*.135-m*.012),MZ+.0085),(*(d*.27),0),(*(m*.024),0),uvm=.6)
for _,ps in load('TWSILine','B2'):
    for p in ps:
        p=[np.array(q)+((2.85,-.55) if abs(q[0]+86.1)<.6 and abs(q[1]-267.9)<.8 else (2.5,-.3) if abs(q[0]+88.1)<.6 and abs(q[1]-255.1)<.8 else (0,0)) for q in p]      # 사진(2018)에서는 매점과 점자블록이 도면보다 동쪽
        for a,b in zip(p,p[1:]):
            L=LineString([a,b]).intersection(MFLOOR.buffer(-.15))
            for l in getattr(L,'geoms',[L]):
                if not l.is_empty and l.length>.35:mtac(l.coords[0],l.coords[-1])
mtac(MO+MS*.45+ME*.4,MO1+MS*.45-ME*.4);mtac(T0-MS*.6+ME*.3,T1-MS*.6-ME*.3) if 0 else None
for t in np.arange(.4,W_-.3,.3):                                                           # 계단 위 끝(광장 쪽) 점자블록
    c=T0+ME*t-MS*.55
    if any(np.hypot(*(c-p[:2]))<1.05 and p[3]>-1 for p in KCOLS):continue
    B.box('ktac',(*c,0),ME*.148,MS*.148,.004,uvm=.6);[B.lathe('ktac',*(c+ME*(-.11+.055*2*i)+MS*(-.11+.11*j)),[(.012,.004),(.009,.009),(0,.009)],8) for i in range(3) for j in range(3)]
mtac((-91.0,277.9),(-88.5,280.6));mtac((-88.5,280.6),(-77.0,281.95));mtac((-80.1,277.2),(-80.5,281.5))
# 천장의 작은 것들
for x,y,k in((-97.5,238.5,'cctv'),(-83.6,232.6,'speaker'),(-95.8,250.,'smoke'),(-79.6,248.,'diffuser'),(-92.8,256.,'speaker'),(-86.,262.,'cctv'),(-94.,272.8,'diffuser'),(-99.5,285.,'diffuser'),(-84.6,281.,'diffuser'),(-81.,291.,'smoke'),(-101.,276.,'speaker'),(-72.,277.,'cctv')):
    if MFLOOR.contains(Point(x,y)):PP.place(B,k,x,y,0.,MC)
PP.place(B,'exit_sign',-94.6,252.5,PP.facing(*MS),MC);PP.place(B,'exit_sign',-90.6,291.,PP.facing(*MD),MC)
