# 오에도선 승강장 북쪽 끝에서 게이오몰 쪽 개찰구까지: 에스컬레이터 세 번(지하 7층 -> 꺾는 참 -> 통로 -> 지하 1층)
# 근거: 에스컬레이터와 통로의 자리·방향은 OSM(ODbL), 개찰구 줄은 국토교통성 실내지도. 중간 높이와 마감은 추정. 구분은 NOTES.md
ODIR=os.path.join(os.path.dirname(ZDIR),'oedo');exec(compile(open(ODIR+'/common.py').read(),'common','exec'))
ZF=ZJ['floor'];HA,HT,HG=Z7-ZF,-22.3-ZF,-1.15-ZF;SO,CH=1.75,2.6;TN=32.;UC=-4.1;TL0,TL1=50.,53.5;TP=32.4;CS,CN=21.5,25.5;UW_,UT=-54.,-51.5;TC3=28.2
G0,G1=[np.array([(np.array(q)-C0)@EA,(np.array(q)-C0)@NA]) for q in((-171.0,-111.3),(-173.5,-105.6))]                       # 개찰구 줄(남쪽 끝, 북쪽 끝)
# ---------- 경사 통로 셋
shaft(33.4,49.,HA,HT,TN,TL0,'zo_floor','zo_floor2',SO,CH,ads=(37.,41.,45.))
frame((UC,0),(0,-1));shaft(-49.,-33.4,HT,0.,-TL0,-TP,'zo_floor2','zo_floorm',SO,CH,ads=(-45.,-41.,-37.))
frame((0,TC3),(1,0));shaft(-50.5,-29.4,0.,HG,UT,-28.6,'zo_floorm','zo_floor1',SO,CH,ads=(-47.,-43.,-39.,-35.));frame()
def ceil(a,b,c,d,h,m='zo_slat'):floor(m,a,b,c,d,h+CH,.12,2.,up=False)
for a,b,t,h in((-1.,1.,32.7,HA),(-1.,1.,49.5,HT),(UC-1.,UC+1.,49.5,HT),(UC-1.,UC+1.,32.9,0.)):fixture(a,t,h+CH);fixture(b,t,h+CH)
# ---------- 꺾는 참(지하 5층쯤)
u0,u1=UC-SO,SO;floor('zo_floor2',u0,u1,TL0,TL1,HT);ceil(u0,u1,TL0,TL1,HT)
for p,q,m in(((u1,TL0),(u1,TL1),'zo_white'),((u1,TL1),(u0,TL1),'zo_blue'),((u0,TL1),(u0,TL0),'zo_white'),((UC+SO,TL0),(-SO,TL0),'zo_white')):wallt(m,p,q,HT,HT+CH,(1.83,2.6) if m=='zo_blue' else (2.4,2.6))
for u in(-4.6,-2.2,.3):fixture(u,52.4,HT+CH,1.25,'u');lamp(u,51.6,HT+.3,9)
panel(-2.05,TL1,HT+1.35,2.6,.38,'exitn','S',True,fr='mbase',th=.05);panel(.6,TL1,HT+.95,.86,1.02,'ad2','S',fr='zo_steel');panel(-4.8,TL1,HT+.95,.86,1.02,'ad3','S',fr='zo_steel');put('extinguisher',u1-.2,TL1-.3,'W',HT)
# ---------- 통로: 남쪽으로 온 뒤 서쪽으로 꺾어 이어진다
floor('zo_floorm',u0,UC+SO,CN,TP);ceil(u0,UC+SO,CN,TP,0)
def strip(a,b,n):
    for i in range(n):x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;floor('zo_floorm',x0,x1,CS,CN);ceil(x0,x1,CS,CN,0)
strip(UW_,UC+SO,5);floor('zo_floorm',UW_,UT,CN,TC3+SO);ceil(UW_,UT,CN,TC3+SO,0)
E_,WW=UC+SO,(2.4,2.6)
for p,q,m in(((E_,CS),(E_,TP),'zo_white'),((UW_,CS),(E_,CS),'zo_blue'),((u0,CN),(UT,CN),'zo_white'),((u0,TP),(u0,CN),'zo_white'),((UW_,TC3+SO),(UW_,CS),'zo_white'),((UT,TC3+SO),(UW_,TC3+SO),'zo_white'),((UT,CN),(UT,TC3-SO),'zo_white')):wallt(m,p,q,0,CH,(1.83,2.6) if m=='zo_blue' else WW)
for h in(.85,1.7,2.3):W.box('zo_steel',UW_,E_,CS,CS+.006,h-.006,h+.006,'Y')
for i,u in enumerate(np.arange(-52.6,-2.4,3.35)):
    fixture(u,23.5,CH,1.6,'u');lamp(u,22.6,.3,9);lamp(u+1.6,24.4,.3,9)
    if i%2:[lamp(u+1.6,t,CH-.1,8) for t in(22.7,24.3)]
for t in(27.4,30.2):fixture(UC,t,CH,1.6);lamp(UC,t,.3,9)
fixture(-52.7,27.6,CH,1.6);lamp(-52.7,27.6,.3,9)
for i,u in enumerate(np.arange(-48.,-8.,3.9)):
    k=('ad1','poster','ad4','ad2','ad3')[i%5];panel(u,CN,.95,.86,1.02,k,'S',fr='zo_steel')
    if i%3!=1:panel(u+1.,CN,.95,.86,1.02,('ad3','ad1','note','ad4')[i%4],'S',fr='zo_steel')
panel(-30.,CS,.85,1.5,1.45,'map','N',True,fr='zo_boardg',th=.06);panel(-28.2,CS,.85,1.0,1.45,'info','N',True,fr='zo_boardg',th=.06);put('hydrant',-20.,CS+.1,'N');put('vending_white',-38.,CS+.42,'N');put('vending_red',-36.8,CS+.42,'N');put('bins_2',-35.5,CS+.3,'N')
pdoor(-13.5,CS,'N');panel(UW_,25.4,1.35,2.2,.34,'exitn','E',True,fr='mbase',th=.05)
def hangu(u,k,w,h,f,z=2.1):
    """통로를 가로질러 매단 표지. 동서로 걷는 사람이 봄"""
    e=.07 if f=='E' else -.07;W.box('zo_steel',u-.07,u+.07,23.5-w/2-.03,23.5+w/2+.03,z-.03,z+h+.03,'xXyYzZ');panel(u+e,23.5,z,w,h,k,f,True,fr=None,th=.004);[W.tube('mbase',[(u,23.5+o,z+h),(u,23.5+o,CH)],.014,6) for o in(-w/3,w/3)]
hangu(-10.,'exitn',2.2,.34,'E');hangu(-34.,'exitn',2.2,.34,'E');hangu(-46.,'dirn',2.6,.26,'W');hangu(-22.,'dirn',2.6,.26,'W')
for u in(-44.,-26.,-8.):
    for n_,o in(('speaker',0),('smoke',1.2),('diffuser',2.5)):p=W.p((u+o,23.5+(.9 if n_!='diffuser' else .6),CH));PP.place(B,n_,p[0],p[1],0,p[2])
guide([((-52.85,28.2),(-52.85,23.5)),((-52.85,23.5),(UC,23.5)),((UC,23.5),(UC,32.2)),((-52.85,28.2),(-52.0,28.2))],pads=[((UC-1.45,TP-.35),(UC+1.45,TP-.35)),((-51.95,TC3-1.45),(-51.95,TC3+1.45))])
guide([((UC,52.05),(0.,52.05)),((UC,52.05),(UC,50.6)),((0.,52.05),(0.,50.6))],HT,pads=[((UC-1.45,50.45),(UC+1.45,50.45)),((-1.45,50.45),(1.45,50.45))])
# ---------- 지하 1층 개찰구 안쪽
Q=[(-28.6,G0[1]),tuple(G0),tuple(G1),(-28.6,G1[1])]
def polyf(mat,h,up):
    q=[(a,b,h) for a,b in Q];patch(mat,q if up else [q[3],q[2],q[1],q[0]],.10,(3.6,3.6) if up else (2.,2.))
polyf('zo_floor1',HG,True);polyf('zo_slatv',HG+CH,False)
k=[W.p((*q,HG)) for q in Q];B.col.append(np.array([[k[0],k[1],k[2]],[k[0],k[2],k[3]]]))
wallt('zo_white',(-28.6,G0[1]),tuple(G0),HG,HG+CH,WW);wallt('zo_white',tuple(G1),(-28.6,G1[1]),HG,HG+CH,WW);wallt('zo_white',(-28.6,G1[1]),(-28.6,TC3+SO),HG,HG+CH,WW)
if TC3-SO-G0[1]>.02:wallt('zo_white',(-28.6,TC3-SO),(-28.6,G0[1]),HG,HG+CH,WW)
panel(-28.6,31.3,HG+.95,.86,1.15,'info','E',True,fr='zo_boardg',th=.05);panel(-27.4,G1[1],HG+.95,.8,1.0,'ad1','S',fr='zo_steel');panel(-28.6,30.35,HG+1.0,.42,1.1,'nameV','E',fr='zo_steel')
for t in(27.3,29.5,31.7):fixture(-27.7,t,HG+CH,1.25,'u');lamp(-27.7,t,HG+.3,9)
# 개찰구 줄에 맞춘 좌표계: u 남쪽, t 바깥(동쪽)
L=G1-G0;LL=np.hypot(*L);dn=np.array([L[1],-L[0]])/LL;frame((G0+G1)/2,dn);sg=1. if abs(np.dot(W.p((LL/2,0,0))[:2]-(C0+EA*G0[0]+NA*G0[1]),[1,1]))<.5 else -1.;assert sg>0
for k in('odq_gate','odq_gate_end'):PP._C['z'+k]={m.replace('prop_salmon','zo_steel').replace('prop_blue','zo_gated'):v for m,v in PP.load(k).items()}
floor('zo_gated',-LL/2+.02,LL/2-.02,-2.05,-.02,HG+.004,.12,3.6,col=False);TG=-.95
for i,u in enumerate((2.92,1.95,.97,0.,-1.0)):
    put('zodq_gate_end' if i==4 else 'zodq_gate',u,TG,'N',HG);p=('stop','stop','ic','go','go')[i]
    for f,e in(('S',-1),('N',1)):panel(u,TG+e*.885,HG+.62,.17,.17 if p!='ic' else .25,p,f,True,fr=None,th=.002)
    if i in(1,2,3):[patch('zo_gpink',[(u-.075*q,TG+q*.642,HG+.12),(u+.075*q,TG+q*.642,HG+.12),(u+.075*q,TG+q*.642,HG+.42),(u-.075*q,TG+q*.642,HG+.42)][::q],.1) for q in(-1,1)]
W.box('zo_steel',-LL/2,-LL/2+.55,TG-.8,TG+.8,HG,HG+1.02,'XyYZ',res=.1);W.box('zo_blue',-LL/2+.55,-LL/2+.56,TG-.7,TG+.7,HG+.12,HG+.85,'XyYzZ',res=.1);W.box('kglasst',-LL/2+.5,-LL/2+.51,TG-.8,TG+.8,HG+1.02,HG+1.9,'xX');panel(-LL/2+.02,TG,HG+2.0,1.5,.40,'wind','E',True)     # 창구(북쪽 끝)
q=[(-LL/2,TG-.8),(-LL/2+.55,TG-.8),(-LL/2+.55,TG+.8),(-LL/2,TG+.8)];[wallc(*q[i],*q[i+1],HG,HG+2.4) for i in range(3)];SOLIDZ.append(np.array(R2(-LL/2-.05,-LL/2+.55,TG-.8,TG+.8).exterior.coords))
def hang2(u,t,k,w,h,z,f):
    W.box('zo_steel',u-w/2-.03,u+w/2+.03,t-.07,t+.07,HG+z-.03,HG+z+h+.03,'xXyYzZ');panel(u,t+(.07 if f=='N' else -.07),HG+z,w,h,k,f,True,fr=None,th=.004);[W.tube('mbase',[(u+o,t,HG+z+h),(u+o,t,HG+CH)],.014,6) for o in(-w/3,w/3)]
hang2(.9,TG+.35,'gateN',3.7,.26,2.22,'N');hang2(.9,TG-.35,'exitn',2.2,.34,2.18,'S')
for u in(-2.,0.,2.):fixture(u,-.45,HG+CH,1.25,'u',8);lamp(u,.8,HG+2.5,3)                               # 바깥 홀(옆 구역)의 빛
frame()
lamp(0,31.,HA+2.6,3)
# ---------- 걷는 구역
OUTZ=unary_union([R2(-SO,SO,TN,TL0+.01),R2(u0,E_,TP-.01,TL0+.01),R2(u0,u1,TL0,TL1),R2(u0,E_,CS,TP),R2(UW_,E_,CS,CN),R2(UW_,UT,CS,TC3+SO),R2(UT-.01,-28.59,TC3-SO,TC3+SO),Polygon([W.p((a,b,0))[:2] for a,b in Q])]).buffer(.004,join_style=2)
RAISEDZ=[(ZF,False,OUTZ)]+RAISEDZ+[(ZF+HT,False,R2(u0-.1,u1+.1,TL0,TL1+.1)),(ZF+HG,False,Polygon([W.p((a,b,0))[:2] for a,b in Q]).buffer(.05))]
