# 게이오 서쪽 출구: 계단 4단, 기둥 홀, 개찰구, 개찰구 안쪽(승강장으로 내려가는 구멍까지)
# 자리는 실내지도(확인)와 사진 두 곳의 방위 계산, 가게 안쪽과 구멍 아래는 추정
x2=lambda a,b:a[0]*b[1]-a[1]*b[0]
RAISED=[(KZ,False,np.array(q.exterior.coords)) for q in polys(KFLOOR)]+[(0.,True,np.array(q.exterior.coords)[:-1]) for q in(STA,STB,RAMP)]
KCOLS=[];WU=unary_union(WELLS);t0_=(np.array([-139.0,131.3])-KO1)@KS                       # 낮은 천장과 높은 천장의 경계
ked=lambda u0,u1,t0,t1:Polygon([KO1+KE*u0+KS*t0,KO1+KE*u1+KS*t0,KO1+KE*u1+KS*t1,KO1+KE*u0+KS*t1])
LOWK=ked(-40,40,-40,t0_);b_=KFLOOR.buffer(.2).bounds
fk=Flat(KZ,True,b_,.12);APR=Polygon([KO2+KE*u-KS*t for u,t in((-9.6,2.3),(12.,2.3),(12.,6.0),(-9.6,6.0))]).intersection(PAIDK);fk.put('kfloor',KFLOOR.difference(WU).difference(APR),3.6,True);fk.put('kapron',APR,3.6,True)
ck=Flat(KC1,False,(-152,130,-108,161),.14);kc2=Flat(KC2,False,(b_[0],86,-118,134),.14)
low_=unary_union([KFLOOR,STA,STB,CANOPY]).intersection(LOWK);ck.put('kceil',low_,2.4);hi_=KFLOOR.difference(LOWK);kc2.put('kceil',hi_,2.4)
def kline(P0_,d,reg):
    L=LineString([P0_-d*80,P0_+d*80]).intersection(reg)
    return [np.array(q.coords) for q in getattr(L,'geoms',[L]) if q.geom_type=='LineString' and q.length>.4]
def kstrips(org,u0,du,reg,z,w,step,on):
    """천장에 남북으로 파인 검은 띠와 그 안의 둥근 등"""
    for k in range(-16,17):
        o=org+KE*(u0+du*k)
        for q in kline(o,KS,reg):
            a,b=(q[0],q[-1]) if (q[-1]-q[0])@KS>0 else (q[-1],q[0]);L=np.hypot(*(b-a));B.quad('kstrip',(*(a-KE*w/2),z-.004),(*(b-a),0),(*(KE*w),0),None,sub=(max(1,int(L/.8)),1)) if x2(b-a,KE)<0 else B.quad('kstrip',(*(a+KE*w/2),z-.004),(*(b-a),0),(*(-KE*w),0),None,sub=(max(1,int(L/.8)),1))
            s0=(a-org)@KS
            for j in range(int(s0/step)-2,int((s0+L)/step)+2):
                s=j*step+(on*step if k%2 else 0)-s0
                if .35<s<L-.35:
                    c=a+KS*s
                    if KREG.boundary.distance(Point(c))<.75:continue
                    if any(np.hypot(*(c-p[:2]))<p[2]+.15 for p in KCOLS):continue
                    B.lathe('trim',*c,[(.165,z-.004),(.165,z-.016),(.13,z-.016)],20);t=np.linspace(0,2*np.pi,17)[:-1];V=np.c_[c[0]+.13*np.cos(t),c[1]+.13*np.sin(t),np.full(16,z-.014)];B.addfix('lamp',np.r_[V,[[*c,z-.014]]],np.tile([0,0,-1.],(17,1)),np.zeros((17,2)),[[i,(i+1)%16,16] for i in range(16)]);LAMPS.append((*c,z-.05,6))
                if .35<s+step/2<L-.35:c=a+KS*(s+step/2);B.lathe('blackm',*c,[(.12,z-.004),(.12,z-.010),(.0,z-.010)],14)
# ---------- 바깥벽: 구역 외곽 가운데 트인 곳을 뺀 나머지
ste=np.array(STE.exterior.coords);STW=LineString([(-129.86,127.35),(-130.4,132.44)])              # 지상 계단 입구
OLDW=WORLD0.buffer(.06);road=[np.array(p) for p in PLFULL.exterior.coords if p[0]>-164.4 and p[1]>152.8 and p[1]<Y0+.1 and p[0]<-150]
road.sort(key=lambda p:p[0]);road=[np.array([-164.2,153.35])]+[p for p in road if p[0]>-164.1]+[np.array([X0+.8,Y0+.0])]
ROADL=LineString(road)
NEWR=unary_union([PLS,KREG]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
def bwalls(g):
    for p in polys(g):
        q=orient(p)
        for r in [q.exterior]+list(q.interiors):
            c=np.array(r.coords)
            for a,b in zip(c,c[1:]):yield a,b
KM_=[]
for a,b in bwalls(NEWR):
    m=(a+b)/2;M_=Point(m);L=np.hypot(*(b-a))
    if L<.03 or OLDW.distance(M_)<.05 or ROADL.distance(M_)<.35 or STW.distance(M_)<.12:continue
    ink=KREG.buffer(.1).contains(M_) and not RAMP.buffer(.12).contains(M_)
    mat='panelw' if ink else('walltile' if a[0]<-140 else 'white')
    k_=max(1,int(L/8))
    for i in range(k_):
        p,q=a+(b-a)*i/k_,a+(b-a)*(i+1)/k_;B.quad(mat,(*q,0),(*(p-q),0),(0,0,KC2 if ink else H+.02),.14,2.,collide=True)     # 안쪽(왼쪽)을 보는 면
# 단면이 드러나는 경계: 계단 위 높은 천장의 턱, 두 천장 사이의 턱
c1,c2=S1+_n*CANW,S2+_n*CANW;fascia('white',c1,c2,H-.01,KC1,-_n,.10,th=0.);fascia('panelw',S1+_n*.0,c1,H,KC1,S2-S1,.12);fascia('panelw',S2,c2,H,KC1,S1-S2,.12)
for q in kline(KO1+KS*t0_,KE,KFLOOR):fascia('kstrip',q[0],q[-1],KC1-.06,KC2,KS,.14)
a,b=np.array([-119.4,159.08]),np.array([-111.28,157.42]);fascia('panelw',a,b,min(ZS,KC1),max(ZS,KC1),(a-b)[::-1]*[1,-1],.12);fascia('panelw',a,b,min(ZS,KC1),max(ZS,KC1),-(a-b)[::-1]*[1,-1],.12)
# ---------- 계단 두 곳: 4단, 끝마다 자주색·크림색 띠
def kstep(L0,L1,U0,U1,rail=True):
    """L: 아래 끝 선, U: 위 끝 선"""
    L0,L1,U0,U1=[np.array(p,float) for p in(L0,L1,U0,U1)];d=((U0-L0)+(U1-L1))/2;D=np.hypot(*d);d/=D;e=(L1-L0)/np.hypot(*(L1-L0));W=np.hypot(*(L1-L0));g=D/3
    if x2(e,d)<0:L0,L1,U0,U1,e=L1,L0,U1,U0,-e
    for i in range(4):
        o=L0+d*g*i;B.quad('step',(*o,i*.15),(*(e*W),0),(0,0,.15),.10,1.2)
        if i<3:B.quad('kfloor',(*o,(i+1)*.15),(*(e*W),0),(*(d*g),0),.10,3.6)
        for mt,s0,w in(('nose',-.003,.045),('cream',.045,.028),('nose',.075,.02)):B.quad(mt,(*(o+d*s0),(i+1)*.15+.003),(*(e*W),0),(*(d*w),0),None,sub=(24,1))
        B.quad('nose',(*(o-d*.004),(i+1)*.15-.035),(*(e*W),0),(0,0,.038),None,sub=(24,1))
    B.col.append(np.array([[[*L0,0],[*L1,0],[*U1,KZ]],[[*L0,0],[*U1,KZ],[*U0,KZ]]]))
    for p,s in((L0,1),(L1,-1)):
        q=p+e*s*.10
        for z,r in((.86,.02),(.62,.016),(.40,.016)):B.tube('steel',[[*(q-d*.25),z],[*q,z],[*(q+d*D),z+KZ],[*(q+d*(D+.3)),z+KZ]],r,10)
        for t in(0,D):B.tube('steel',[[*(q+d*t),KZ*t/D],[*(q+d*t),KZ*t/D+.86]],.018,8)
kstep(S1,S2,(-146.83,136.24),(-130.9,144.35));kstep((-119.4,159.08),(-111.28,157.42),(-119.58,158.13),(-111.49,156.46))
# 경사로: 게이오 쪽 0.60m에서 서쪽 광장 바닥까지
ra=np.array([[-146.83,136.24],[-148.72,137.86],[-150.71,137.72],[-159.68,133.81],[-160.65,133.75]]);rb=np.array([[-146.64,135.85],[-148.6,134.75],[-150.19,135.59],[-159.13,131.73],[-160.56,131.56]]);sl=np.array([0,1.9,3.9,13.7,14.7]);rz=KZ*(1-sl/14.7)
for i in range(4):
    V=np.array([[*ra[i],rz[i]],[*ra[i+1],rz[i+1]],[*rb[i+1],rz[i+1]],[*rb[i],rz[i]]]);B.addfix('floor',V,np.tile([0,0,1.],(4,1)),V[:,:2]/2.4,[[0,1,2],[0,2,3]],None,True)
    if i:                                                       # 광장 쪽 낮은 벽과 손잡이
        a,b=ra[i],ra[i+1];zt=1.0
        for s,nn in((0,1),(.12,-1)):
            d=(b-a)/np.hypot(*(b-a));m=np.array([-d[1],d[0]]);m=m if m@(rb[i]-a)>0 else -m;p,q=a+m*s,b+m*s;N_=np.array([*(-m if s==0 else m),0.]);V=np.array([[*p,0],[*q,0],[*q,rz[i+1]+zt],[*p,rz[i]+zt]]);B.addfix('walltile',V,np.tile(N_,(4,1)),np.c_[[0,np.hypot(*(q-p))/1.2]*1+[np.hypot(*(q-p))/1.2,0],-V[:,2]/1.2],[[0,1,2],[0,2,3]],None,True)
        V=np.array([[*a,rz[i]+zt],[*b,rz[i+1]+zt],[*(b+m*.12),rz[i+1]+zt],[*(a+m*.12),rz[i]+zt]]);B.addfix('stone',V,np.tile([0,0,1.],(4,1)),V[:,:2],[[0,1,2],[0,2,3]]);B.tube('steel',[[*(a+m*.2),rz[i]+.85],[*(b+m*.2),rz[i+1]+.85]],.02,10)
cr=Flat(H,False,(-161,131,-146,138.2),.16);cr.put('plaster',RAMP,3.);fascia('panelw',ra[0]+[0,0],rb[0],H,KC1,KE,.14)
fp.put('floor',unary_union([RAMP,STA]).buffer(.06).intersection(box(-164.5,130.6,-116.2,Y0)),2.4,True)                   # 계단과 경사로 밑, 가장자리 틈 막기
# ---------- 지상으로 오르는 계단(동쪽)
F=PR.Fr(B,(-130.13,129.895),-KE,KZ);W2=2.52                         # F: y가 안쪽(동쪽), x는 오른쪽
for i in range(15):F.box('step',-W2,W2,i*.31,(i+1)*.31,i*.16,(i+1)*.16,'yZ',res=.12);F.quad('nose',(-W2,i*.31-.003,(i+1)*.16+.003),(2*W2,0,0),(0,.05,0),sub=(8,1))
F.quad('kfloor',(-W2,4.65,2.4),(2*W2,0,0),(0,2.2,0),res=.14,uvm=3.6)
B.col.append(np.array([[F.p((-W2,0,0)),F.p((W2,0,0)),F.p((W2,4.65,2.4))],[F.p((-W2,0,0)),F.p((W2,4.65,2.4)),F.p((-W2,4.65,2.4))],[F.p((-W2,4.65,2.4)),F.p((W2,4.65,2.4)),F.p((W2,6.85,2.4))],[F.p((-W2,4.65,2.4)),F.p((W2,6.85,2.4)),F.p((-W2,6.85,2.4))]]))
F.quad('white',(-W2,0,-.6),(0,6.85,0),(0,0,6.6),res=.14,collide=True);F.quad('white',(W2,6.85,-.6),(0,-6.85,0),(0,0,6.6),res=.14,collide=True);F.quad('white',(-W2,6.85,2.4),(2*W2,0,0),(0,0,3.6),res=.14,collide=True)
F.quad('sky',(-W2,2.4,6.0),(0,4.45,0),(2*W2,0,0),sub=(2,2));F.quad('white',(-W2,0,6.0),(0,2.4,0),(2*W2,0,0),res=.2);F.quad('at5lit',(-2.2,6.80,3.6),(4.4,0,0),(0,0,.5),uv=A5['up'],sub=(6,1))
fascia('panelw',(-129.86,127.35),(-130.4,132.44),KC1-.02,6.6,KE,.16,th=0.);fascia('panelw',(-129.86,127.35),(-130.4,132.44),KC1-.5,KC2,-KE,.14)
F.quad('at5lit',(-1.7,-.03,KC1-KZ-.46),(3.4,0,0),(0,0,.40),uv=A5['up'],sub=(6,1))
for x in(-W2+.10,-.05,W2-.10):
    for z,r in((.86,.021),(.62,.017)):F.tube('steel',[(x,-.3,z),(x,0,z),(x,4.65,2.4+z),(x,5.2,2.4+z)],r)
    for t in(0,1.55,3.1,4.65):F.tube('steel',[(x,t,2.4*t/4.65),(x,t,2.4*t/4.65+.86)],.017)
# ---------- 기둥
def kbox(c,hw,mat,z1,z0=KZ):B.box(mat,(*c,z0),KE*hw,-KS*hw,z1-z0,.12,2.,True);KCOLS.append((c[0],c[1],hw,KZ))
def kscreen(c):
    """네 면에 화면이 달린 흰 상자를 두른 기둥(사진)"""
    kbox(c,.50,'panelw',KC2 if not LOWK.contains(Point(c)) else KC1);B.box('panelw',(*c,KZ+.12),KE*.74,-KS*.74,1.78,.10,2.,True);B.box('steel',(*c,KZ),KE*.70,-KS*.70,.12);KCOLS[-1]=(c[0],c[1],.74,KZ)
    for j,f in enumerate((KE,KS,-KE,-KS)):F=PR.Fr(B,c+f*.742,f,KZ);F.box('blackm',-.48,.48,-.03,0,.28,1.76,'xXyZz');F.quad('gloss2',(-.44,-.032,.32),(.88,0,0),(0,0,1.40),sub=(3,4)) if (j+int(c[1]))%3==0 else F.quad('at5lit',(-.44,-.032,.38),(.88,0,0),(0,0,1.26),uv=A5[f's{(j+int(c[1]))%4}'],sub=(3,4))
HALLP=[np.array(p) for p in((-139.25,132.52),(-138.55,125.68),(-137.85,118.82),(-137.13,111.96))]
for c in HALLP:kscreen(c)
kbox(np.array([-139.94,139.42]),.52,'plaster',KC1);kbox(np.array([-139.82,138.62]),.50,'panelw',KC1);PL_E=[np.array([-127.88,119.86]),np.array([-127.20,112.97])]
def kred(c,red,z=KC2):
    kbox(c,.50,'kred' if red else 'panelw',z);F=PR.Fr(B,c,KS,KZ);B.box('kred',(*c,4.02),KE*.62,-KS*.62,.16,None,1.,False,True);B.box('kglow',(*c,4.19),KE*.515,-KS*.515,KC2-4.19)      # 기둥 위쪽의 붉은 갓과 빛
for c in PL_E:kred(c,False)
RP=[np.array([-145.80,97.52]),np.array([-135.85,98.52]),np.array([-125.90,99.52])]
for c in RP:kred(c,True)
kred(np.array([-146.45,103.55]),False)
F=PR.Fr(B,RP[1]-KS*.503,-KS,KZ);F.quad('at5',(-.18,-.012,1.36),(.36,0,0),(0,0,.56),uv=A5['wifi'],sub=(2,2));F.quad('at5',(-.45,-.012,.88),(.90,0,0),(0,0,.30),uv=A5['toilet'],sub=(3,2))
for p,k in((RP[0],0),(RP[2],1)):F=PR.Fr(B,p-KS*.503,-KS,KZ);F.quad('at5lit',(-.3,-.012,.95),(.6,0,0),(0,0,.84),uv=A5[f's{k+1}'],sub=(2,3))
kstrips(KO1,.17,2.75,low_.difference(CANOPY.buffer(.3)).difference(STA.buffer(.2)),KC1,.40,3.9,.5);kstrips(KO2,-.25,2.3,hi_.difference(WU.buffer(-.4)),KC2,.36,3.0,.5)
for s in np.arange(1.6,17,2.6):                                    # 계단 위 천장의 둥근 등(띠 없음)
    c=S1+(S2-S1)*s/np.hypot(*(S2-S1))-_n*.10;downl(*c,KC1);LAMPS[-1]=(*c,KC1-.05,6)
# 계단 위 천장과 홀 천장의 경계: 셔터 홈과 어두운 띠
u1,u2=np.array([-146.83,136.24]),np.array([-130.9,144.35]);e=(u2-u1)/np.hypot(*(u2-u1));m=-_n
B.quad('kstrip',(*(u1+m*.62),KC1-.006),(*(m*-.44),0),(*(u2-u1),0),None,sub=(1,16)) if x2(m*-.44,u2-u1)<0 else B.quad('kstrip',(*(u1+m*.18),KC1-.006),(*(m*.44),0),(*(u2-u1),0),None,sub=(1,16))
F=PR.Fr(B,(u1+u2)/2+m*.10,_n);L=np.hypot(*(u2-u1));F.box('steel',-L/2,L/2,-.05,.05,KC1-.05,KC1,'xXyYz')
for p,s in((u2,-1),(u1,1)):c=p+e*s*.08+m*.10;B.box('blackm',(*c,KZ),e*.05,m*.07,KC1-KZ)
# ---------- 카레 가게(어두운 회색 정면)와 붉은 상점가
def kfront(a,b,front,mat,z1=KC1,th=.02):return fascia(mat,a,b,KZ,z1,front,.10,th=th)
F,L=kfront((-130.52,139.92),(-130.92,143.95),-KE,'slate');z=KZ                      # 북쪽 계단에서 오른쪽(남쪽)으로
F.quad('at5lit',(-L/2+.15,-.012,z+2.18),(2.75,0,0),(0,0,.40),uv=A5['curry'],sub=(5,1));F.box('slate',-L/2+.05,-L/2+1.75,-.035,0,z,z+2.0,'xXyZ');F.box('blackm',-L/2+.60,-L/2+.61,-.038,-.03,z,z+2.0,'y');F.box('steel',-L/2+.52,-L/2+.56,-.09,-.035,z+.95,z+1.1)
F.box('odstone',-L/2+1.80,-L/2+3.05,-.02,0,z,z+1.18,'xXyZ');F.box('orange',-L/2+1.84,-L/2+3.0,-.012,0,z+1.22,z+1.95,'y');F.quad('glass',(-L/2+1.84,-.014,z+1.22),(1.16,0,0),(0,0,.73),sub=(3,2));F.box('panelw',-L/2+3.12,L/2,-.05,0,z+.55,z+2.05,'xXyzZ');F.box('blackm',-L/2+3.2,L/2-.08,-.06,-.05,z+.72,z+1.86,'xXyzZ');F.quad('at5lit',(-L/2+3.23,-.062,z+.75),(L-3.23-.11,0,0),(0,0,1.08),uv=A5['menu'],sub=(2,4))
F,L=kfront((-129.52,139.93),(-119.84,148.88),(.68,-.73),'slate')
F.quad('at5lit',(-3.2,-.012,z+2.2),(5.2,0,0),(0,0,.55),uv=A5['curry'],sub=(8,1))
for k in range(4):x=-L/2+1.0+k*3.0;F.box('steel',x-.05,x+2.45,-.03,0,z+.75,z+2.0,'xXyzZ');F.quad('at5lit' if k%2 else 'glass',(x,-.034,z+.8),(2.4,0,0),(0,0,1.15),uv=A5['wall'] if k%2 else None,sub=(5,3))
F,L=kfront((-129.83,134.04),(-123.14,140.18),(-.68,.73),'kred');F.quad('at5lit',(-3.0,-.012,z+2.42),(4.4,0,0),(0,0,.44),uv=A5['red1'],sub=(6,1))
F.box('steel',-L/2+1.1,L/2-.5,-.04,0,z+2.28,z+2.36,'xXyz');F.quad('shutterw',(-L/2+1.15,-.02,z),(L-1.7,0,0),(0,0,2.30),res=.10,uvm=1.92)
F,L=kfront((-123.14,140.18),(-120.51,142.59),(-.68,.73),'kred');F.box('blackm',-L/2+.3,L/2-.3,-.03,0,z,z+2.25,'xXyZ');F.quad('at5lit',(-L/2+.5,-.034,z+.5),(1.2,0,0),(0,0,1.68),uv=A5['s2'],sub=(3,4))
F,L=kfront((-120.51,142.59),(-115.68,143.0),(0,1),'kred');F.quad('at5lit',(-2.2,-.012,z+2.42),(4.4,0,0),(0,0,.44),uv=A5['red2'],sub=(6,1));F.quad('shutterw',(-2.2,-.02,z),(4.4,0,0),(0,0,2.30),res=.10,uvm=1.92)
F,L=kfront((-115.66,143.1),(-116.46,150.8),(-1,0),'panelw')
for k in range(3):x=-L/2+.5+k*2.5;F.box('trim',x-.05,x+1.55,-.05,0,z+.7,z+2.15);F.quad('at5lit',(x,-.055,z+.75),(1.5,0,0),(0,0,1.35),uv=A4[f'b{k}'] if 0 else A5[f's{k}'],sub=(3,3))
F,L=kfront((-119.62,150.2),(-120.08,155.3),(1,0),'panelw');F.box('hydr' if 0 else 'trim',-1.2,1.2,-.05,0,z+.7,z+2.2);F.quad('at5lit',(-1.15,-.055,z+.75),(2.3,0,0),(0,0,1.40),uv=A5['big'],sub=(4,3))
pl('hydrant',(-126.95,126.4),-KE,KZ);pl('aed_box',(-126.6,121.6),-KE,KZ)
# ---------- 서쪽: 매점(붉은 띠, 유리), 크림색 골판 벽, 큰 화면, 여행 창구
F,L=kfront((-150.41,130.88),(-149.83,124.6),KE,'panelw',KC1);F.quad('at5lit',(-3.0,-.02,z+2.45),(6.0,0,0),(0,0,.50),uv=A5['kiosk'],sub=(8,1));F.box('kred',-L/2,L/2,-.018,0,z+2.38,z+3.0,'xXyzZ')
for k in range(4):x=-L/2+.1+k*(L-.2)/4;pl(('cooler','shelf_drink','shelf_snack','register')[k],F.p((x+.75,-.02,0))[:2]+KE*.45,KE,KZ);F.box('steel',x-.03,x+.03,-.05,0,z,z+2.38,'xXy');p=F.p((x+.75,-.7,z+2.3));LAMPS.append((*p[:3],2))
for a,b,f in(((-148.18,126.32),(-143.28,126.85),-KS),((-143.28,126.85),(-142.72,121.55),KE)):F,L=kfront(a,b,f,'ribs',KC2)
F,L=fascia('panelw',(-148.99,134.54),(-148.63,131.07),KZ,KC2,KE,.12,th=.02);F.box('blackm',-1.25,1.25,-.08,0,z+.95,z+2.2);F.quad('at5lit',(-1.2,-.085,z+1.0),(2.4,0,0),(0,0,1.15),uv=A5['big'],sub=(5,3))
F,L=kfront((-143.67,121.44),(-142.56,111.1),KE,'panelw',KC2)
for k in range(3):x=-L/2+.8+k*3.2;F.box('trim',x-.06,x+2.06,-.05,0,z+.7,z+2.25);F.quad('at5lit',(x,-.055,z+.76),(2.0,0,0),(0,0,1.43),uv=A5[f's{k}'],sub=(3,3))
F,L=kfront((-157.3,109.93),(-147.6,110.9),KS,'panelw',KC2);F.quad('at5lit',(-3.6,-.02,z+2.45),(5.4,0,0),(0,0,.52),uv=A5['tour'],sub=(8,1));F.box('bluem',-L/2,L/2,-.018,0,z+2.40,z+3.02,'xXyzZ');F.quad('shutterw',(1.2,-.015,z),(3.4,0,0),(0,0,2.38),res=.12,uvm=1.92)
for k in range(3):pl('rack_mag',F.p((-4.1+k*1.3,-.05,0))[:2],KS,KZ)
pl('flyer_stand',(-151.5,108.4),KS,KZ);pl('flyer_stand',(-149.6,108.7),KE,KZ)
F,L=kfront((-158.2,109.1),(-157.65,103.7),KE,'brick',KC2);F.box('white',-1.9,1.9,-.03,0,z,z+2.6,'xXyZ',res=.12)      # 서쪽 끝은 공사 가림벽(사진)으로 막음
# ---------- 발매기 벽(동쪽)
F,L=kfront((-126.26,118.0),(-125.06,106.45),-KE,'panelw',KC2);F.box('blackm',-L/2+.3,L/2-.4,-.42,0,z+.08,z+.74,'xXy',collide=True,res=.12);F.box('kred',-L/2+.3,L/2-.4,-.46,0,z+.74,z+.80,'xXyzZ',res=.12);F.box('stone',-L/2+.3,L/2-.4,-.36,0,z,z+.08,'xXy')
F.quad('at5lit',(-L/2+.4,-.16,z+2.10),(L-.9,0,0),(0,.12,.86),uv=A5['fare'],sub=(14,2));F.box('kred',-L/2+.3,L/2-.4,-.2,0,z+3.0,z+3.45,'xXyzZ');F.box('tube',-L/2+.4,L/2-.5,-.30,-.24,z+2.05,z+2.08,'xXyYz')
PP._C['keio_ticket']={k.replace('prop_print3','prop_print3'):v for k,v in PP.load('odq_ticket_pink').items()}
for k in range(9):x=-L/2+1.0+k*1.12;PP.place(B,('odq_ticket_pink','odq_ticket_white')[k%4==3],*F.p((x,-.012,0))[:2],PP.facing(*-KE),KZ);p=F.p((x,-.6,z+2.05));LAMPS.append((*p[:3],2)) if k%2==0 else 0
# ---------- 개찰구: 붉은 띠, 개찰기, 안내소
PP._C['kgate']={k.replace('prop_salmon','kgate').replace('prop_blue','prop_grey'):v for k,v in PP.load('odq_gate').items()};PP._C['kgate_end']={k.replace('prop_salmon','kgate').replace('prop_blue','prop_grey'):v for k,v in PP.load('odq_gate_end').items()}
def kgates(a,b,uv,n):
    a,b=np.array(a),np.array(b);F,L=fascia('kred',a,b,KZ+3.4,KC2,KS,.12);fascia('kred',a,b,KZ+3.4,KC2,-KS,.12,th=.34);F.box('kred',-L/2,L/2,0,.34,KZ+3.38,KZ+3.40,'z');w=min(L-.3,8.0)
    F.quad('at5lit',(-w/2,-.012,KZ+3.48),(w,0,0),(0,0,.78),uv=uv,sub=(12,2));G2=PR.Fr(B,(a+b)/2-KS*.342,-KS,0);G2.quad('at5lit',(-w/2,-.012,KZ+3.48),(w,0,0),(0,0,.78),uv=uv,sub=(12,2))
    F.box('blackm',-L/2,L/2,.05,.29,KZ+2.92,KZ+3.38,'xXyYz')
    for k in range(n):
        x=-L/2+.45+k*(L-.9)/(n-1);p=F.p((x,.17,0))[:2];PP.place(B,'kgate'+('_end' if k==n-1 else ''),*p,PP.facing(*KS),KZ)
        if k<n-1:
            for Q,s in((F,1),(G2,-1)):q=Q.p((0,0,0))[:2];xm=((F.p((x,0,0))+F.p((x+(L-.9)/(n-1),0,0)))/2)[:2];xx=(xm-q)@Q.ex[:2];Q.quad('at5lit',(xx-.36,.046 if s>0 else .10,KZ+2.98),(.72,0,0),(0,0,.20),uv=A5['ind'],sub=(2,1))
    return F,L
kgates((-144.3,106.62),(-138.3,107.25),A5['gateL'],8);kgates((-135.75,107.45),(-128.5,108.22),A5['gateR'],9)
F=PR.Fr(B,(-137.0,107.1),KS,KZ);F.box('panelw',-1.25,1.25,.0,.9,0,1.02,'xXyYZ',res=.1,collide=True);F.box('stone',-1.28,1.28,-.03,.93,1.02,1.06,'xXyYzZ');
F.box('plastic',.5,.9,.3,.6,1.06,1.42);F.box('plastic',-.8,-.4,.3,.6,1.06,1.42)
F=PR.Fr(B,(-136.35,104.55),KS,KZ);F.box('steel',-.48,.48,0,.42,0,2.55,'xXyY',res=.1,collide=True);F.box('blackm',-.42,.42,-.02,0,.55,2.12,'xXyzZ');F.quad('at5lit',(-.39,-.022,.58),(.78,0,0),(0,0,1.51),uv=A5['s1'],sub=(3,4));F.box('panelw',-1.08,1.08,-.12,.54,2.62,KC2-KZ,'xXyYz',res=.12);F.quad('at5',(-1.0,-.124,2.68),(2.0,0,0),(0,0,1.69),uv=A5['info'],sub=(3,3));PR.Fr(B,F.p((0,.544,0))[:2],-KS,KZ).quad('at5',(-1.0,0,2.68),(2.0,0,0),(0,0,1.69),uv=A5['info'],sub=(3,3))
# ---------- 개찰구 안: 승강장으로 내려가는 두 구멍, 번호가 적힌 위쪽 벽, 화분, 유리 난간
def kglass(a,b,z0=KZ,h=1.12):
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));d=(b-a)/L;m=np.array([-d[1],d[0]])*.04
    B.box('stone',(*(a+b)/2,z0),d*L/2,m*1.6,.10);B.tube('steel',[[*a,z0+h],[*b,z0+h]],.025,10);B.col.append(np.array([[[*a,z0],[*b,z0],[*b,z0+1.6]],[[*a,z0],[*b,z0+1.6],[*a,z0+1.6]]]));B.tube('green',[[*a,z0+h-.12],[*b,z0+h-.12]],.007,6)
    for t in np.linspace(0,L,max(2,int(L/1.5)+1)):B.box('steel',(*(a+d*t),z0),d*.022,m*.6,h)
for W_,sg,nm in zip(WELLS,(1,-1),('n3','n12')):
    c=np.array(W_.exterior.coords)[:4];nw,ne,se,sw=c                      # 북서, 북동, 남동, 남서
    x0,x1=(ne-KE*2.35,ne) if sg>0 else (nw,nw+KE*2.35)                   # 붉은 기둥 쪽에 붙은 계단 입구(사진)
    F=PR.Fr(B,(x0+x1)/2,-KS,KZ);w=np.hypot(*(x1-x0))/2                    # F: y가 남쪽
    for i in range(20):F.quad('step',(-w,i*.31,-(i+1)*.16),(2*w,0,0),(0,.31,0),res=.16,uvm=1.2);F.quad('nose',(-w,i*.31-.02,-(i)*.16+.003),(2*w,0,0),(0,.05,0))
    B.col.append(np.array([[F.p((-w,.05,0)),F.p((w,.05,0)),F.p((w,.05,2))],[F.p((-w,.05,0)),F.p((w,.05,2)),F.p((-w,.05,2))]]))
    for x in(-w+.05,w-.05):F.tube('steel',[(x,-.2,.86),(x,0,.86),(x,6.2,-3.2+.86)],.021);F.tube('steel',[(x,-.2,.62),(x,0,.62),(x,6.2,-3.2+.62)],.017);[F.tube('steel',[(x,t,-3.2*t/6.2),(x,t,-3.2*t/6.2+.86)],.016) for t in(0,1.55,3.1)]
    EXTRA.append(c);kglass(sw,se)
    o_=(nw,x0) if sg>0 else (x1,ne);kglass(*o_);kglass(sw,nw) if sg>0 else kglass(ne,se);kglass(ne,se) if sg>0 else kglass(sw,nw)
    q=Polygon(c);r=orient(q);cc_=np.array(r.exterior.coords)
    for a,b in zip(cc_,cc_[1:]):B.quad('panelw',(*b,-3.4),(*(a-b),0),(0,0,KZ+3.4),.16,2.)
    B.quad('kfloor',(*sw,-2.75),(*(se-sw),0),(*(nw-sw),0),.18,3.6)
    o=(nw+ne)/2+KS*1.3;L=np.hypot(*(ne-nw));F=PR.Fr(B,o,-KS,KZ);F.quad('panelw',(-L/2,0,2.05),(L,0,0),(0,-.55,KC2-KZ-2.05),res=.12);F.box('panelw',-L/2,L/2,.01,.3,2.05,KC2-KZ,'Yz',res=.16)       # 앞으로 기운 벽
    sl_=lambda x,z,w,h,k,m='at5lit':F.quad(m,(x,-.55*(z-2.05)/(KC2-KZ-2.05)-.012,z),(w,0,0),(0,-.55*h/(KC2-KZ-2.05),h),uv=A5[k],sub=(3,2))
    i=-sg;sl_(-i*2.6-.85,2.4,1.7,1.2,nm,'at5');[sl_(i*.3-1.35,2.55+.27*q_,2.7,.24,'led') for q_ in range(4)];sl_(i*2.9-.25,2.9,.52,.52,'clock')
    for x in(-L/2+.4,-L/6,L/6,L/2-.4):F.box('plaster',x-.22,x+.22,.05,.4,-3.3,2.1,'xXyY')
    for t in(.35,1.6,2.85):                                              # 유리 난간 앞 화분
        p=(o_[0] if sg>0 else o_[1])+KE*sg*(t+.6)-KS*.45;B.box('wooddk',(*p,KZ),KE*.42,KS*.20*-1,.42,None,1.,True)
        for a_ in range(60):v=R.normal(0,1,3);v/=np.linalg.norm(v);g=np.array([*p,KZ+.72])+v*np.array([.36,.20,.30])*R.uniform(.5,1);s_=.10;u_=np.cross(v,R.normal(0,1,3));u_/=np.linalg.norm(u_);w_=np.cross(v,u_);V=np.array([g-u_*s_-w_*s_*.4,g+u_*s_-w_*s_*.4,g+u_*s_*.2+w_*s_]);B.addfix('leaf',V,np.tile(v,(3,1)),V[:,:2],[[0,1,2]])
    p=(x0+x1)/2-KS*2.0;B.quad('at5',(*(p+KE*.85-KS*.2),KZ+.004),(*(-KE*1.7),0),(*(KS*.40),0),uv=A5['stop'])
    for x,y,k in(((nw+ne)/2)[0],((nw+ne)/2)[1],2),(((se+sw)/2)[0],((se+sw)/2)[1],2):[LAMPS.append((x+KE[0]*q_,y+KE[1]*q_,KZ-.5,6)) for q_ in(-2.4,0.,2.4)]
# 개찰구 안 벽: 동쪽 끝의 산 그림, 서쪽 안내
F,L=fascia('panelw',(-122.95,106.5),(-121.4,91.),KZ,KC2,-KE,.14,th=.02);F.quad('at5lit',(-L/2+.6,-.012,z+1.9),(7.2,0,0),(0,0,1.06),uv=A5['wall'],sub=(12,2));F.quad('at5lit',(-L/2+7.9,-.012,z+1.9),(7.0,0,0),(0,0,1.06),uv=A5['wall'],sub=(12,2));F.box('doorg',-3.2,-1.6,-.03,0,z,z+1.85,'xXyZ')
F,L=fascia('panelw',(-155.9,99.4),(-155.05,87.6),KZ,KC2,KE,.14,th=.02);F.quad('at5lit',(-2.6,-.012,z+1.9),(5.2,0,0),(0,0,.80),uv=A5['wall'],sub=(9,2))
F=PR.Fr(B,(-148.6,102.3),KS,KZ)
# ---------- 점자블록(게이오 쪽): 위치는 실내지도, 개찰구 안은 사진
def ktac(a,b,w=1):
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));d=(b-a)/L;m=np.array([-d[1],d[0]])
    for i in range(int(L/.3)):
        for j in range(w):
            c=a+d*(.15+i*.3)+m*(j-(w-1)/2)*.3
            if not KFLOOR.buffer(-.1).contains(Point(c)) or WU.contains(Point(c)) or any(np.hypot(*(c-p[:2]))<p[2]*.9 for p in KCOLS):continue
            B.box('ktac',(*c,KZ),d*.148,m*.148,.004,uvm=.6)
            for q in range(4):o=c+m*(-.1125+.075*q);B.quad('ktac',(*(o-d*.135-m*.012),KZ+.0085),(*(d*.27),0),(*(m*.024),0),uvm=.6)
for p in tw:
    for a,b in zip(p,p[1:]):
        L=LineString([a,b]).intersection(KFLOOR)
        for l in getattr(L,'geoms',[L]):
            if not l.is_empty and l.length>.35:ktac(l.coords[0],l.coords[-1])
g_=u1+m*1.0;ktac(u1+e*.4+m*.75,u2-e*.3+m*.75,2);ktac((-129.4+-.9,127.7),(-130.9-.4,132.2),2)
ktac(ku(-17,-.75),ku(12.5,-.75));ktac(ku(.95,5.2),ku(2.1,-.6));ktac(ku(2.9,-.9),ku(2.9,-2.2));ktac(ku(-2.1,-.9),ku(-2.1,-2.2));ktac((-138.6,97.0),(-136.8,97.2),2);ktac((-134.8,97.4),(-133.0,97.6),2)
# ---------- 매달린 안내와 광장 쪽 소품
F=PR.Fr(B,(-137.6,144.2),-_n,0);F.box('blackm',-3.3,3.3,-.06,.06,2.30,2.72,'xXyYzZ')
for Q in(F,PR.Fr(B,F.p((0,.0,0))[:2],_n,0)):Q.quad('at5lit',(-3.2,-.064,2.33),(2.2,0,0),(0,0,.36),uv=A5['yel'],sub=(4,1));Q.quad('at5lit',(.4,-.064,2.33),(2.2,0,0),(0,0,.36),uv=A5['yel2'],sub=(4,1))
for x in(-2.8,2.8):F.box('steel',x-.015,x+.015,-.015,.015,2.72,H,'xXyY')
# 백화점 입구 쪽: 접힌 검은 격자문(사진)
for y0,y1 in((159.5,162.6),(167.2,168.3)):
    n=int((y1-y0)/.11)
    for k in range(n+1):
        y=y0+(y1-y0)*k/n;c=np.array([bl(y)-.12+.07*(k%2),y]);B.box('blackm',(*c,.04),(.012,0),(0,.014),2.5)
        if k<n:
            y_=y0+(y1-y0)*(k+1)/n;c2_=np.array([bl(y_)-.12+.07*((k+1)%2),y_])
            for z_ in np.arange(.15,2.3,.42):B.tube('blackm',[[*c,z_],[*c2_,z_+.30]],.007,5);B.tube('blackm',[[*c,z_+.30],[*c2_,z_]],.007,5)
    a,b=np.array([bl(y0)-.12,y0]),np.array([bl(y1)-.12,y1]);B.col.append(np.array([[[*a,0],[*b,0],[*b,2.5]],[[*a,0],[*b,2.5],[*a,2.5]]]))
# 차도: 바닥, 말뚝, 막는 면, 바깥 벽
RD=box(-178,150,-148,Y0).difference(PLFULL).difference(PLS);RD=[q for q in polys(RD) if q.distance(Point(-170,162))<.1];ft=Flat(-.02,True,(-178.1,149.9,-147.9,Y0+.05),.4)
for q in RD:ft.put('asphalt',q,2.,True)
for d in np.arange(.6,ROADL.length,1.7):
    p=ROADL.interpolate(d);q=ROADL.interpolate(min(ROADL.length,d+.1));t=np.array([q.x-p.x,q.y-p.y]);t/=max(1e-6,np.hypot(*t));m=np.array([t[1],-t[0]]);p=np.array([p.x,p.y])+m*.4
    if PLS.contains(Point(p)):PP.place(B,'bollard',*p)
rc=np.array(ROADL.coords)
for a,b in zip(rc,rc[1:]):
    B.col.append(np.array([[[*a,0],[*b,0],[*b,3]],[[*a,0],[*b,3],[*a,3]]]));L=np.hypot(*(b-a));t=(b-a)/L;m=np.array([-t[1],t[0]]);fascia('concrete',a,b,H,4.4,m,.3);B.quad('concrete',(*a,-.02),(*(b-a),0),(0,0,.02),None)
fascia('concrete',(-178,151.2),(-164.2,153.3),-.1,4.4,(0,1),.3);B.col.append(np.array([[[-153.2,Y0,0],[-151.0,Y0-.5,0],[-151.0,Y0-.5,3]],[[-153.2,Y0,0],[-151.0,Y0-.5,3],[-153.2,Y0,3]]]))
for x,y,nm,dg in((-156.5,164.5,'taxi_yellow',62.),(-161.5,158.2,'taxi_green',28.),(-168.5,161.5,'van_white',35.)):PP.place(B,nm,x,y,dg,0.)
plc_=lambda name,x,y,f,z=0.:PP.place(B,name,x,y,PP.facing(*f),z)
F=PR.Fr(B,(-161.8,145.6),(.2,-.98));pl('vending_white',(-158.9,146.9),(.98,.2)) if 0 else None
pl('bins_3',(-131.6,150.8),(-1,.1));pl('vending_red',(-132.35,153.6),(-1,.08));pl('map_board',(-126.0,156.4),(-.2,.98));pl('notice_board',(-123.6,157.0),(-.2,.98))
plc_('cone',-149.0,140.4,(0,1));plc_('cone',-148.4,140.9,(0,1))
PP.place(B,'exit_sign',-140.0,152.,PP.facing(.4,-.9),H);PP.place(B,'cctv',-136.,150.,0.,H)
