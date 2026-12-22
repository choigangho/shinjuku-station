# 남쪽: 백화점 입구, 통로, 오다큐 서쪽 지하 개찰구 앞. 외곽은 실내지도(확인), 기둥·발매기·개찰기 자리는 사진 1곳(hlgLX…, 2016)의 방위로 계산(오차 약 1m), 높이는 추정
nS=np.array([-.099,.995]);eS=np.array([.995,.099]);H0=np.array([-100.3,108.2])
cS=Flat(ZS,False,(-120.5,YS-.1,-78,Y0+.2),.16);cS.put('slats',zoneS.intersection(box(-120.5,YS,-78,Y0)),5.4)
cP=Flat(ZP,False,(-114.6,Y0-2.1,-87,186),.16);cP.put('plaster',passg,3.)
# 높이가 다른 천장 사이의 턱
fascia('panelw',(-84.0,Y0),(-86.4,Y0),ZI,ZS,(0,-1));fascia('panelw',(-86.4,Y0),(-91.2,Y0-0.),ZS,ZV,(0,1));fascia('panelw',(-91.2,Y0-2),(-112.,Y0-2),ZP,ZS,(0,-1))
# 홀 쪽 정면: 아치 입구가 있는 돌벽
def arch(a,b,wd,z0,zs,zt,nm=None):
    """a-b 사이 돌벽, 가운데에 폭 wd의 아치(시작 높이 zs)"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));n_=np.array([(b-a)[1],-(b-a)[0]])/L;n_=n_ if n_[1]>0 else -n_;F=PR.Fr(B,(a+b)/2+n_*.02,n_);r=wd/2;t=np.linspace(np.pi,0,25);top=[(r*np.cos(q),zs+r*.80*np.sin(q)) for q in t]
    for sd in(-1,1):
        x0,x1=(-L/2,-r) if sd<0 else (r,L/2)
        if x1-x0>.05:F.quad('odstone',(x0,0,z0),(x1-x0,0,0),(0,0,zt-z0),res=.09,uvm=2.4)
    for (x0,h0),(x1,h1) in zip(top,top[1:]):
        V=np.array([F.p((x0,0,h0)),F.p((x1,0,h1)),F.p((x1,0,zt)),F.p((x0,0,zt))]);k=4;P_=[];
        for q in range(k+1):P_+=[V[0]+(V[3]-V[0])*q/k,V[1]+(V[2]-V[1])*q/k]
        P_=np.array(P_);loc=(P_-F.o)@F.R;B.add('odstone',P_,np.tile(-F.ey,(len(P_),1)),np.c_[loc[:,0],-loc[:,2]]/2.4,None,[g for q in range(k) for g in([2*q,2*q+1,2*q+3],[2*q,2*q+3,2*q+2])])
        e=np.array([F.p((x0,0,h0)),F.p((x1,0,h1)),F.p((x1,.35,h1)),F.p((x0,.35,h0))]);nn=np.cross(e[1]-e[0],e[3]-e[0]);nn/=np.linalg.norm(nn);fl=[[0,1,2],[0,2,3]] if nn[2]<0 else [[0,2,1],[0,3,2]];B.add('odstone',e,np.tile(nn if nn[2]<0 else -nn,(4,1)),e[:,:2]*0,None,fl)
        F.quad('trim',(x0,-.03,h0),(x1-x0,0,h1-h0),(0,0,.12)) if abs(x1-x0)>.02 else None
    F.quad('glass',(-r,.30,zs+.0),(wd,0,0),(0,0,.0+r*.8),sub=(6,3)) if zs>ZP-.2 else None
    F.box('steel',-r,r,.27,.33,ZP-.05,ZP+.03,'xXyYzZ')
    return F,L
a1,a2=np.array([-109.95,184.05]),np.array([-104.95,183.09]);Fa,La=arch(a1,a2,3.9,0,2.65,ZV)
Fb,Lb=arch((-100.2,182.1),(-95.95,181.75),3.6,0,2.65,ZV)
# 정면 돌벽과 상호, 안내판
c1,c2=np.array([-104.93,183.09]),np.array([-100.23,182.08]);F,L=fascia('odstone',c1,c2,0,ZV,(.2,.98),.10,th=.03)
F.quad('odstone',(-L/2,-.04,2.3),(L,0,0),(0,0,ZV-2.3),res=.09,uvm=2.4);F.quad('at4lit',(L/2-2.95,-.06,2.42),(2.9,0,0),(0,0,.70),uv=A4['logo'],sub=(6,2));F.box('blackm',-.65,2.25,-.05,0,.95,2.30);F.quad('at4lit',(-.60,-.055,1.0),(2.8,0,0),(0,0,1.25),uv=A4['b0'],sub=(4,3))
F.quad('at4lit',(-L/2+.1,-.04,1.2),(.7,0,0),(0,0,.95),uv=A4['b3'],sub=(2,3))
w1,w2=np.array([-113.2,183.49]),np.array([-109.95,184.05])
q=np.array([-111.4,183.1])+np.array([.19,.98])*.02
if has('store_directory'):PP.place(B,'store_directory',*q,PP.facing(.19,.98),1.0)
# 통로 안: 어두운 나무 기둥과 붉은 갈색 벽, 등
for k in range(6):
    y=181.2-k*2.9
    for x0_,sg in((-109.65-(181.2-y)*.18,1),(-105.45-(181.2-y)*.18,-1)):
        c=np.array([x0_,y]);B.box('wooddk',(*c,0),E_*.16,UB*.16,ZP,None);B.box('trim',(*c,2.35),E_*.19,UB*.19,.06,None)
    c=np.array([-107.55-(181.2-y)*.18,y-1.4]);downl(*c,ZP)
    c=np.array([-98.0-(181.2-y)*.18,y-1.4]);(downl(*c,ZP) if y>169 else 0)
    c=np.array([-89.2-(181.2-y)*.18,y-1.4])
g1,g2=np.array([-100.15,181.9]),np.array([-103.0,167.2]);F,L=fascia('odorange',g1,g2,0,ZP,(1,-.18),.12,th=.03)
for k in range(4):F.box('trim',-L/2+1.2+k*3.4,-L/2+3.6+k*3.4,-.05,0,.8,2.2);F.quad('at4lit',(-L/2+1.25+k*3.4,-.055,.85),(2.3,0,0),(0,0,1.30),uv=A4[f'b{k}'],sub=(3,2))
# 1층으로 오르는 계단
F=PR.Fr(B,SM,SF2)
for i in range(16):F.box('step',-1.8,1.8,.15+i*.30,.15+(i+1)*.30,i*.16,(i+1)*.16,'yZ',res=.12)
B.col.append(np.array([[F.p((-1.8,.0,0)),F.p((1.8,.0,0)),F.p((1.8,4.95,2.56))],[F.p((-1.8,.0,0)),F.p((1.8,4.95,2.56)),F.p((-1.8,4.95,2.56))]]))
for s in(-1.72,1.72):F.tube('steel',[(s,-.15,.86),(s,.15,.92),(s,4.95,3.44)],.022);F.tube('steel',[(s,-.15,.62),(s,.15,.68),(s,4.95,3.2)],.018)
F.quad('odstone',(-1.85,5.0,2.5),(3.7,0,0),(0,0,2.5),res=.14,uvm=2.4);F.quad('at4lit',(-1.5,-.12,2.95),(3.0,0,0),(0,0,.45),uv=A4['up'],sub=(5,1));F.box('bluem',-1.53,1.53,-.11,.02,2.92,3.43,'xXYzZ')
for y in(1.2,3.6):p=F.p((0,y,ZV-.1));LAMPS.append((p[0],p[1],p[2],5));F.quad('tube',(-.62,y-.1,ZV-.012),(0,.2,0),(1.24,0,0))
# 홀의 기둥: 9.1m 간격 두 줄(사진에서 계산)
Q0=np.array([-96.2,106.0]);PIL=[]
if has('pillar_dark'):PP._C['pillar_dark']={k.replace('prop_charcoal','darkpil'):v for k,v in PP.load('pillar_dark').items()}   # 기둥 몸통만 사진 밝기로
for i in range(-1,6):
    for j in range(2):
        c=Q0+nS*9.1*i+eS*9.1*j
        if not zoneS.buffer(-.6).contains(Point(c)):continue
        PIL.append(c)
        if has('pillar_dark'):PP.place(B,'pillar_dark',*c,PP.facing(*-nS))
        else:
            B.box('darkpil',(*c,0),eS*.85,nS*.85,ZS,.12,1.,True)
            for f,nm in((nS,'b1'),(-nS,'b2')):F=PR.Fr(B,c+f*.853,f);F.box('blackm',-.47,.47,-.03,0,.75,2.05,'xXyZz');F.quad('at4lit',(-.43,-.034,.79),(.86,0,0),(0,0,1.22),uv=A4[nm],sub=(3,4))
        B.box('panelw',(*c,0),eS*.88,nS*.88,.06,None)
# 천장 등과 환기구
pz=unary_union([Point(c).buffer(1.5) for c in PIL])
for i in range(-28,40):
    for j in range(-10,12):
        c=H0+nS*(i*2.9+1.)+eS*(j*3.0+.9)
        if zoneS.buffer(-.5).contains(Point(c)) and not sol.contains(Point(c)) and not pz.contains(Point(c)):
            n0=len(LAMPS);downl(*c,ZS);LAMPS[n0]=(*c,ZS-.06,5)
            if i%3==0 and j%3==0:plc_=c+eS*1.5;PP.place(B,'diffuser',*plc_,PP.facing(*nS),ZS)
# 서쪽 벽: 발매기 자리와 가게 앞면
xw=lambda y:-103.6-(y-100)*.0994 if y<136 else -104.9-(y-137.8)*.11
def wf(y0,y1,o=.02):
    a,b=np.array([xw(y0),y0]),np.array([xw(y1),y1]);L=np.hypot(*(b-a));n_=np.array([(b-a)[1],-(b-a)[0]])/L;n_=n_ if n_[0]>0 else -n_;return PR.Fr(B,(a+b)/2+n_*o,n_),L,n_
F,L,n_=wf(100.8,110.2)
F.box('blackm',-L/2,L/2,-.55,0,.08,.74,'xXy',collide=True,res=.12);F.box('darkpil',-L/2,L/2,-.62,0,.74,.80,'xXyzZ',res=.12);F.box('stone',-L/2,L/2,-.45,0,0,.08,'y');F.quad('white',(-L/2,-.01,.8),(L,0,0),(0,0,1.70),res=.12);F.box('panelw',-L/2,L/2,-.66,0,2.48,ZS,'xXyz',res=.14)
F.quad('at4lit',(-L/2+.05,-.664,2.52),(L-.1,0,0),(0,0,.62),uv=A4['tick'],sub=(10,2));F.quad('at4lit',(-L/2+1.0,-.02,2.0),(4.2,0,0),(0,0,.46),uv=A4['route'],sub=(6,1));F.quad('at4lit',(.6+.0,-.02,2.0),(3.6,0,0),(0,0,.46),uv=A4['route'],sub=(6,1))
F.box('tube',-L/2+.2,L/2-.2,-.60,-.55,2.45,2.48,'xXyYz')
for x in np.arange(-L/2+.7,L/2,1.4):p=F.p((x,-.5,2.40));LAMPS.append((p[0],p[1],p[2],2))
for y,nm in((101.2,'odq_ticket_white'),(102.0,'odq_ticket_white'),(106.0,'odq_ticket_white'),(106.95,'odq_ticket_blue'),(107.9,'odq_ticket_blue2'),(108.85,'odq_ticket_pink')):PP.place(B,nm,*F.p((y-105.5,-.012,0))[:2],PP.facing(*n_))
F.box('plastic',-2.0,-.5,-.42,-.0,.80,1.15,'xXyZ');F.quad('at4lit',(-1.95,-.10,1.16),(1.4,0,0),(0,.05,.45),uv=A4['route'],sub=(3,2));F.quad('at4lit',(-3.4,-.015,.9),(1.0,0,0),(0,0,.95),uv=A4['men'],sub=(2,2))
for y0,y1,nm,sh in((111.6,118.4,'s0',1),(119.4,126.0,'s1',1),(126.6,133.4,'s4',0),(138.6,145.0,'s3',0),(145.6,151.4,'s4',1),(152.0,157.2,'s2',1)):
    F,L,n_=wf(y0,y1);F.box('panelw',-L/2,L/2,-.10,0,2.5,ZS,'xXyz',res=.14);u=A4[nm];w_=min(L-.3,6.2);F.quad('at4lit',(-w_/2,-.105,2.56),(w_,0,0),(0,0,.545),uv=u,sub=(8,1))
    n=int(round(L/2.2))
    for k in range(n):
        x0,x1=-L/2+k*L/n,-L/2+(k+1)*L/n;F.box('steel',x0-.04,x0+.04,-.06,0,0,2.5,'xXy')
        if sh:F.quad('shutterw',(x0+.04,-.01,0),(x1-x0-.08,0,0),(0,0,2.5),res=.12,uvm=1.92)
        else:
            F.quad('plaster',(x0+.04,-.002,0),(x1-x0-.08,0,0),(0,0,2.5),res=.12);pl(('shelf_drink','cooler','shelf_snack')[k%3],F.p(((x0+x1)/2,-.42,0))[:2],n_);p=F.p(((x0+x1)/2,-.8,2.42));LAMPS.append((p[0],p[1],p[2],2))
# 동쪽 벽: 백화점 식품 매장 쪽(따뜻한 벽과 그림)
for (xa,ya),(xb,yb),nm in(((-81.3,109.5),(-83.0,123.5),'dept'),((-83.2,125.),(-86.0,148.5),'deptb')):
    F,L=fascia('odstone',(xa,ya),(xb,yb),0,ZS,(-1,0),.12,th=.03);F.box('bluem' if nm=='dept' else 'purple',-L/2,L/2,-.10,0,2.45,2.98,'xXyzZ')
    x=-L/2+.3
    while x+5.7<L/2:F.quad('at4lit',(x,-.105,2.49),(5.6,0,0),(0,0,.46),uv=A4[nm],sub=(8,1));x+=6.6
    for k in range(int(L/3.1)):x=-L/2+.8+k*3.1;F.box('wooddk',x-.05,x+1.65,-.05,0,.75,2.15);F.quad('at4lit',(x,-.055,.80),(1.6,0,0),(0,0,1.30),uv=A4[f'b{k%4}'],sub=(3,2));p=F.p((x+.8,-.6,2.6));LAMPS.append((p[0],p[1],p[2],2))
# 개찰구 두 줄: 동쪽 줄은 앞, 서쪽 줄은 5m 뒤, 사이에 포스터 벽(사진)
GY=lambda x:96.0+(x+91.)*.0995
def gates(x0,x1,dy,us,skip=()):
    ga,gb=np.array([x0,GY(x0)+dy]),np.array([x1,GY(x1)+dy]);F,L=fascia('bluem',ga,gb,2.50,ZS,nS,.14);F.box('bluem',-L/2,L/2,.0,.35,2.46,2.50,'xXyz');fascia('bluem',ga-nS*.35,gb-nS*.35,2.46,ZS,-nS,.14)
    u=A4['gate'];w_=min(L-.4,8.6);fr=w_/8.6
    F.quad('at4lit',(-L/2+.2 if us else -w_/2,-.012,2.52),(w_,0,0),(0,0,.63),uv=(u[0],u[1],u[0]+(u[2]-u[0])*fr,u[3]),sub=(12,2));k0=0
    for x in np.arange(-L/2+.45,L/2-.3,.75):
        p=F.p((x,.17,0))[:2]
        if min([np.hypot(*(p-c)) for c in PIL]+[9])<1.2 or any(a<x<b for a,b in skip):k0=0;continue
        PP.place(B,'odq_gate'+('_end' if k0==0 else ''),*p,PP.facing(*nS));k0+=1
    return F,L
F,L=gates(-94.2,-79.9,0,1,((-2.75,1.3),))
x=-.3;F.box('wooddk',x-1.2,x+1.2,-.9,.9,0,.95,'xXyY',res=.12,collide=True);F.box('stone',x-1.25,x+1.25,-.95,.95,.95,1.0,'xXyYzZ',res=.12);F.box('steel',x-1.2,x-1.16,-.86,.86,1.0,2.46,'xXyY');F.box('steel',x+1.16,x+1.2,-.86,.86,1.0,2.46,'xXyY');F.box('plastic',x-.4,x+.0,-.3,.1,1.0,1.35);F.quad('at2',(x-1.0,-.905,.25),(.6,0,0),(0,0,.6),uv=A2['notice'],sub=(2,2))
gates(-99.45,-95.8,-5.2,0)
c=np.array([-95.0,GY(-95.)-2.6]);F=PR.Fr(B,c+nS*2.6,nS);EXTRA=[np.array([F.p((x,y,0))[:2] for x,y in((-.8,0),(.8,0),(.8,5.4),(-.8,5.4))])];F.box('panelw',-.8,.8,0,5.4,0,ZS,'xXyY',res=.12,collide=True);F.quad('at4lit',(-.45,-.02,.9),(.9,0,0),(0,0,1.25),uv=A4['b2'],sub=(3,4))
# 개찰구 안쪽 끝: 승강장 번호와 그림(여기부터는 모형의 끝)
F,L=fascia('panelw',(-101.6,YS+.05),(-79.2,YS+.05),0,ZS,(0,1),.16);F.box('blackm',-6,6,-.12,0,2.35,3.0,'xXyzZ');F.quad('at4lit',(-5.9,-.125,2.38),(3.0,0,0),(0,0,.59),uv=A4['no'],sub=(4,1));F.quad('at4lit',(2.9,-.125,2.38),(3.0,0,0),(0,0,.59),uv=A4['no'],sub=(4,1))
for k in range(5):F.quad('at4lit',(-9.5+k*4.2,-.02,.8),(1.9,0,0),(0,0,1.36),uv=A4[f'b{k%4}'],sub=(3,2))
# 매달린 안내: JR 방향(노랑)
for c in((-100.6,132.0),(-101.8,150.0)):
    if has('sign_direction'):PP.place(B,'sign_direction',*c,PP.facing(*-nS),ZS)
# 식품 매장으로 내려가는 에스컬레이터: 아래층은 아직 없어 입구를 보이지 않는 벽으로 막음. 입구는 북쪽(실내지도의 막힌 남쪽 끝, 사진에서 멀리 보이는 손잡이 끝)
PP.place(B,'escalator_down',*ESO,PP.facing(*-ESD));F=PR.Fr(B,ESO,-ESD)      # F: x는 오른쪽, y는 안쪽
B.col.append(np.array([[F.p((-1.7,.3,0)),F.p((1.7,.3,0)),F.p((1.7,.3,2))],[F.p((-1.7,.3,0)),F.p((1.7,.3,2)),F.p((-1.7,.3,2))]]))
for x,e in((-1.70,1),(1.70,-1)):
    V=np.array([F.p((x,.42,-3)),F.p((x,7.,-3)),F.p((x,7.,0)),F.p((x,.42,0))]);nn=np.array([*(F.R[:2,0]*e),0.]);k=8;P_=np.array([V[0]+(V[1]-V[0])*a/k+(V[3]-V[0])*b/4 for b in range(5) for a in range(k+1)]);fl=[]
    for b in range(4):
        for a in range(k):
            q=[b*(k+1)+a,b*(k+1)+a+1,(b+1)*(k+1)+a+1,(b+1)*(k+1)+a];fl+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
    if np.dot(np.cross(P_[1]-P_[0],P_[k+1]-P_[0]),nn)<0:fl=[f[::-1] for f in fl]
    B.add('panelw',P_,np.tile(nn,(len(P_),1)),P_[:,1:]*.5,None,fl)
    B.col.append(np.array([[F.p((x,0,0)),F.p((x,9,0)),F.p((x,9,1.2))],[F.p((x,0,0)),F.p((x,9,1.2)),F.p((x,0,1.2))]]))
F.quad('panelw',(-1.7,7.0,-3),(3.4,0,0),(0,0,3),res=.14)
G_=PR.Fr(B,F.p((0,7.12,0))[:2],ESD)                                  # 남쪽 끝의 유리 칸막이(유리면은 비움)
G_.box('stone',-1.85,1.85,0,.16,0,.22,'xXyYZ',collide=True);G_.box('steel',-1.85,1.85,.05,.11,1.06,1.11,'xXyYzZ');G_.box('green',-1.85,1.85,.07,.09,2.30,2.32,'xXyYzZ')
for x in(-1.82,-.6,.6,1.82):G_.box('steel',x-.025,x+.025,.055,.105,.22,2.32,'xXyYZ')
B.col.append(np.array([[G_.p((-1.85,.08,0)),G_.p((1.85,.08,0)),G_.p((1.85,.08,2))],[G_.p((-1.85,.08,0)),G_.p((1.85,.08,2)),G_.p((-1.85,.08,2))]]))
for x in(-.85,.85):p=F.p((x,3.6,ZS-.06));LAMPS.append((p[0],p[1],p[2],5))
for x0,nm in((-1.72,'down'),(.02,'up')):G_.box('bluem',x0,x0+1.70,-.06,.06,2.42,2.72,'xXyYzZ');G_.quad('at4lit',(x0+.02,-.065,2.44),(1.66,0,0),(0,0,.26),uv=A4[nm],sub=(4,1));G_.box('steel',x0+.3,x0+.33,-.01,.01,2.72,ZS,'xXyY');G_.box('steel',x0+1.3,x0+1.33,-.01,.01,2.72,ZS,'xXyY')
