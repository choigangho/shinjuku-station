# 오에도선 신주쿠역 승강장(지하 7층)과 지하 4층으로 오르는 에스컬레이터
# 근거: 위치와 방향 OSM(ODbL), 폭·기둥·천장은 사진의 각도로 계산, 깊이는 위키백과 인용값(36.6m), 남북 끝과 막힌 덩어리의 길이는 추정. 자세한 구분은 NOTES.md
ODIR=ZDIR;exec(compile(open(ODIR+'/common.py').read(),'common','exec'))
TN,TS=32.,-105.;TB=24.;UE,UP=5.87,5.45;HB=1.95;GN,GS=TN+18,TS-18                          # 승강장 북쪽·남쪽 끝, 북쪽 덩어리의 끝(그 너머에 북쪽 에스컬레이터 앞), 끝선, 승강장 문 앞면, 막힌 덩어리의 반폭, 터널 끝
TM,HM=-33.,3.0                                                                          # 에스컬레이터 쪽 덩어리의 북쪽 끝과 반폭(사진 124의 각도로 계산)
BLK=[(1.1,TB),(-64.,TM),(-98.,-86.)];HALL=[(TM,3.8),(-86.,-64.),(TS,-98.),(TB,TN)]    # 파란 덩어리 셋과 트인 곳 넷
MOD=5.5;COLS=[t for t in 4.0-MOD*np.arange(20) if not any(a+3.2<t<b-3.2 or b-3.2<t<b+.4 and b<0 or b==TM and a-.6<t<b for a,b in BLK) and t>TS+1]+[26.]
BP=[(.42,2.74),(.72,3.08)];VP=[(.72,3.08),(1.,3.04),(1.3,2.965),(1.6,2.865),(1.9,2.735),(2.13,2.615)];OP=[(2.17,2.57),(2.7,2.50),(3.42,2.45),(4.2,2.475),(4.8,2.53),(5.3,2.60)]    # 천장 단면(반쪽): 가운데 보, 둥근 천장, 낮은 천장
WP=[(0,0),(0,.9),(.03,1.5),(.09,2.0),(.19,2.35),(.30,2.62)]                        # 파란 벽 단면: 위쪽이 통로 쪽으로 휨
mi=lambda p,s:[(s*a,b) for a,b in p]
# ---------- 바닥: 가운데와 승강장 끝
for a,b in HALL[1:]+[(TM,1.1)]:floor('zo_floor',-HB,HB,a,b)
for s in(-1,1):
    x=sorted((s*HB,s*UE));floor('zo_floor',*x,TS,TN);floor('zo_floor',*sorted((s*1.5,s*HB)),1.1,3.8);q=lambda a,b:sorted((s*a,s*b))
    for i in range(int((TN-TS)/2.75)):
        t=TS+i*2.75+.2
        W.quad('bdots',(q(4.48,4.78)[0],t-.2,.004),(.30,0,0),(0,2.75,0),uvm=.3,sub=(1,3));W.quad('edgerib',(q(5.02,5.44)[1],t-.2,.003),(0,2.75,0),(-.42,0,0),uvm=.6,sub=(4,1))
        for k in range(9):W.quad('zo_psd',(q(4.92,4.965)[0],t+k*.305-.2,.004),(.045,0,0),(0,.2,0))
# ---------- 천장
for a,b in HALL:
    b_=1.1 if b==3.8 else b
    for s in(-1,1):sweep('zo_ceil',mi(VP,s),a,b,-s,uvm=(2.75,2.));sweep('zo_beam',mi(BP,s),a,b_,-s,uvm=(2.,1.));seg('blackm',*sorted((s*1.0-.012,s*1.0+.012)),a,b,3.02,3.034,'z');sweep('trim',[(s*2.13,2.615),(s*2.17,2.57)],a,b,-s,res=.3)
    floor('zo_beam',-.42,.42,a,b_,2.74,.14,1.,11.,up=False)
    for t in np.arange(a+1.,b_-.9,1.83):                                                     # 보 옆면의 바람구멍
        for s in(-1,1):
            p=lambda e,t_,o=.006:W.p((s*(.42+.30*e+o),t_,2.74+.34*e-o));Q=[p(.16,t-.4),p(.16,t+.4),p(.84,t+.4),p(.84,t-.4)];n=W.d((s*.75,0,-.66));B.addfix('white',Q,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]]);Q=[p(.24,t-.35,.010),p(.24,t+.35,.010),p(.76,t+.35,.010),p(.76,t-.35,.010)]
            B.addfix('mbase',Q,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
            for k in range(9):x=t-.33+k*.082;Q=[p(.24,x-.012,.014),p(.24,x+.012,.014),p(.76,x+.012,.014),p(.76,x-.012,.014)];B.addfix('trim',Q,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    for t in np.arange(b-1.1 if b!=3.8 else -.55,a+.6,-2.75):                                # 둥근 등
        for s in(-1,1):
            c=W.p((s*1.32,t,2.945));B.lathe('trim',c[0],c[1],[(.16,c[2]+.02),(.155,c[2]-.018),(.10,c[2]-.012)],20);k=np.linspace(0,2*np.pi,17)[:-1];V=np.c_[c[0]+.10*np.cos(k),c[1]+.10*np.sin(k),np.full(16,c[2]-.013)]
            B.addfix('lamp',np.r_[V,[[c[0],c[1],c[2]-.013]]],np.tile([0,0,-1.],(17,1)),np.zeros((17,2)),[[i,(i+1)%16,16] for i in range(16)]);LAMPS+=[(c[0],c[1],c[2]-.03,k_) for k_ in(8,2)]
for s in(-1,1):
    sweep('zo_ceil',mi(OP,s),TS,TN,-s,uvm=(2.75,3.));sweep('zo_cave',[(s*5.3,2.6),(s*5.3,3.7)],GS,GN,-s,res=.5,smooth=False)
    for a,b in((GS,TS),(TN,GN)):sweep('zo_cave',[(s*2.,2.6),(s*5.3,2.6)],a,b,-s,res=.5)
    n=int((TN-TS)/2.5)
    for i in range(n):
        t=TS+(i+.5)*(TN-TS)/n;W.box('trim',s*5.0-.17,s*5.0+.17,t-1.25,t+1.25,2.50,2.56,'xXyYz');W.box('tube',s*5.0-.085,s*5.0+.085,t-1.23,t+1.23,2.455,2.50,'xXyYz')
        [lamp(s*5.0,t+o,2.43,k_) for o,k_ in((-.62,1),(0,8),(.62,1))]
    for t in np.arange(TS+1.4,TN,2.75):lamp(s*2.3,t,.3,9)                                       # 바닥에서 되비친 빛을 천장에 더함(사진의 천장 밝기에 맞춘 보정)
    for t in np.arange(TS+3,TN,11.):p=W.p((s*4.1,t,2.47));PP.place(B,'speaker',p[0],p[1],0,p[2]);p=W.p((s*2.9,t+4,2.485));PP.place(B,'smoke',p[0],p[1],0,p[2])
    for t in(-12.,-45.,-75.,18.):p=W.p((s*3.9,t,2.46));PP.place(B,'cctv',p[0],p[1],0,p[2])
# ---------- 파란 덩어리의 옆벽과 끝벽
def side(a,b,hb):
    for s in(-1,1):
        sweep('zo_blue',[(s*(hb+x),z) for x,z in WP],a,b,-s,.12,(1.83,2.7),9.15);seg('mbase',*sorted((s*(hb-.005),s*(hb+.012))),a,b,0,.09,'X' if s>0 else 'x');wallc(s*hb,a,s*hb,b)
def endw(t,face,hb,u0=None,u1=None,h0=0.,h1=3.12):
    a,b=(-hb if u0 is None else u0),(hb if u1 is None else u1);wallq=[(a,t,h0),(b,t,h0),(b,t,h1),(a,t,h1)] if face=='S' else [(b,t,h0),(a,t,h0),(a,t,h1),(b,t,h1)];patch('zo_bluec',wallq,.10);wallc(a,t,b,t)
side(1.1,3.8,1.5);side(3.8,TB,HB);side(-64,TM,HM);side(-98,-86,HB)
endw(1.1,'S',1.5+.3);endw(3.8,'S',HB+.3);endw(TB,'N',HB+.3);endw(TM,'N',HM+.3);endw(-86.,'N',HB+.3);endw(-98.,'S',HB+.3)
SO=1.75;[endw(-64.,'S',0,a,b) for a,b in((-HM-.3,-SO),(SO,HM+.3))];patch('zo_bluec',[(-SO,-64.,2.5),(SO,-64.,2.5),(SO,-64.,3.12),(-SO,-64.,3.12)],.10)
for t,f in((1.1,'S'),(TB,'N'),(TM,'N'),(-86.,'N'),(-98.,'S')):
    e=-.006 if f=='S' else .006;[W.box('zo_steel',u-.006,u+.006,min(t,t+e),max(t,t+e),.0,2.9,'y' if f=='S' else 'Y') for u in(-1.0,1.0)];W.box('mbase',*((-1.5,1.5) if t==1.1 else (-HM,HM) if t==TM else (-HB,HB)),min(t,t+2*e),max(t,t+2*e),0,.09,'y' if f=='S' else 'Y')
W.box('zo_steel',-.25,.72,1.05,1.1,0,2.05,'xXyZ',res=.1);W.box('mbase',.62,.65,1.02,1.05,.95,1.08,'xXyzZ');[W.box('mbase',.0,.55,1.044,1.05,.15+i*.04,.165+i*.04,'y') for i in range(10)];panel(.22,1.05,1.5,.26,.12,'door','S',fr=None,th=.003)
W.box('zo_steel',-.80,-.35,.90,1.1,.25,1.75,'xXyzZ',res=.1);W.box('blackm',-.72,-.36,.98,1.1,1.95,2.2,'xXyzZ');panel(-.54,.98,1.99,.32,.17,'led7','S',True,fr=None,th=.003);SOLIDZ+=[np.array(R2(-1.5,1.5,1.1,3.8).exterior.coords),np.array(R2(-HB,HB,3.8,TB).exterior.coords),np.array(R2(-HB,HB,-98,-86).exterior.coords)]
def solid(u0,u1,t0,t1,soft):
    """격자에서 빼는 덩어리. soft에 적은 면(W E S N)은 0.4m보다 잘게 나눠 밀기 검사에서 뺀다: 경사로 쪽이나 다음 구역으로 열린 면"""
    P=[]
    for f,a,b in(('S',(u0,t0),(u1,t0)),('E',(u1,t0),(u1,t1)),('N',(u1,t1),(u0,t1)),('W',(u0,t1),(u0,t0))):
        n=int(np.hypot(b[0]-a[0],b[1]-a[1])/.4)+1 if f in soft else 1;P+=[W.p((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,0))[:2] for i in range(n)]
    SOLIDZ.append(np.array(P+P[:1]))
solid(-HM,-SO,-64,TM,'E');solid(SO,HM,-64,TM,'W');solid(-SO,SO,-34.5,TM,'SEW')
# ---------- 기둥
def column(u,t,k):
    c=W.p((u,t,0));z=c[2];r=.53;top=2.47
    B.lathe('zo_steel',c[0],c[1],[(r+.008,z),(r+.008,z+.14)],40,res=.12);B.lathe('zo_bluec',c[0],c[1],[(r,z+.14),(r,z+2.30)],48,res=.09);B.lathe('zo_steel',c[0],c[1],[(r+.012,z+2.30),(r+.012,z+top)],40,res=.12)
    for q in range(4):a=np.radians(44+90*q);p=c[:2]+np.array([np.cos(a),np.sin(a)])*r;B.box('zo_steel',(*p,z+.14),(.006,0),(0,.006),2.16)
    n=16;P=[c[:2]+np.array([np.cos(a),np.sin(a)])*r for a in np.linspace(0,2*np.pi,n+1)]
    for p,q in zip(P,P[1:]):B.col.append(np.array([[[*p,z],[*q,z],[*q,z+2.4]],[[*p,z],[*q,z+2.4],[*p,z+2.4]]]))
    KCOLS.append((c[0],c[1],r,z));s=np.sign(u);l='6' if s>0 else '7'
    def on(key,w,h,h0,ang,lit=False,fr=None):f=np.array([np.sin(np.radians(ang)),np.cos(np.radians(ang))]);f=EA*f[0]+NA*f[1];curved(c,r+.012,f,w,h,h0,key,fr)
    i=int(round((4.0-t)/MOD))
    if i in(2,14):on('time'+l,.52,1.12,.92,-s*22,fr='zo_red');on('note',.32,.62,1.28,s*36)
    elif i in(4,):on('line'+l,.56,1.15,.62,-s*20)
    elif i in(3,5,13):on('n'+l,.30,.30,1.92,-s*25);on('note',.3,.3,1.2,s*120)
    elif i in(6,15):on('exit',.56,1.45,.62,-s*15)
    elif i in(1,):on('exit',.56,1.45,.62,180+s*15);on('note',.3,.4,1.3,-s*70)
def curved(c,r,f,w,h,h0,key,fr=None):
    """기둥 면을 따라 휜 그림"""
    a0=np.arctan2(f[1],f[0]);z=c[2]+h0
    for m,ex,rr in(((fr,.035,r-.004),) if fr else ())+(('zo_at',0.,r),):
        da=(w/2+ex)/r;t=np.linspace(-da,da,9);V=[];N=[];U=[];u=AO[key]
        for j,(zz,v) in enumerate(((z-ex,u[3]),((2*z+h)/2,(u[1]+u[3])/2),(z+h+ex,u[1]))):
            for q in t:d=np.array([np.cos(a0+q),np.sin(a0+q)]);V.append([*(c[:2]+d*rr),zz]);N.append([*d,0]);U.append([u[0]+(q+da)/(2*da)*(u[2]-u[0]),v])
        B.addfix(m,V,N,U,[g for j in range(2) for i in range(8) for g in([j*9+i,j*9+i+1,j*9+i+10],[j*9+i,j*9+i+10,j*9+i+9])])
for t in COLS:
    for s in(-1,1):column(s*3.42,t,0)
# ---------- 승강장 문: 흰 상자 3.4m와 문 두 짝 2.1m가 5.5m마다
for s in(-1,1):
    f,g=('x','X') if s>0 else ('X','x');q=lambda a,b:sorted((s*a,s*b))
    for i in range(-20,6):
        a,b=.1+MOD*i,3.5+MOD*i;a_,b_=max(a,TS),min(b,TN)
        if b_-a_>.5:
            x=q(5.45,5.80);W.box('zo_psd',*x,a_,b_,0,1.33,'yY'+f,res=.14);W.box('dback',*x,a_,b_,0,1.33,g,res=.3);W.box('zo_psd',x[0]-.012,x[1]+.012,a_-.01,b_+.01,1.33,1.37,'xXyYZz');x=q(5.446,5.45);W.box('zo_red',*x,a_,b_,1.10,1.25,f,res=.3);W.box('zo_red',*x,a_,b_,1.275,1.30,f)
            for k in(1.13,2.27):
                if a_<a+k<b_:W.box('mbase',*q(5.445,5.45),a+k-.004,a+k+.004,.02,1.33,f)
            if b_-a_>3.2:panel(s*5.45,a+.35,.80,.46,.26,'decal','W' if s>0 else 'E',fr=None,th=.002);W.box('blackm',*q(5.444,5.45),a+1.5,a+2.2,.93,1.01,f);panel(s*5.45,b-.4,.45,.34,.20,'ban','W' if s>0 else 'E',fr=None,th=.002) if i%3==0 else None
        for k in range(2):
            a,b=3.5+MOD*i+1.05*k,3.5+MOD*i+1.05*(k+1)
            if a<TS-.1 or b>TN+.1:continue
            W.box('zo_leaf',*q(5.58,5.64),a+.006,b-.006,.05,1.22,'xXyYZz',res=.2,mats={g:'dback'})
        t=3.5+MOD*i
        if TS<t<TN-2.1:
            for k in range(7):W.quad('bdots',(q(5.02,5.42)[0],t+k*.3,.006),(.40,0,0),(0,.294,0),uvm=.3)
    wallc(s*UP,TS,s*UP,TN,0,2.5)
# ---------- 선로와 터널
RW=[(9.10,-.02),(9.27,.6),(9.32,1.2),(9.22,1.85),(8.98,2.45),(8.55,3.02)]
for s in(-1,1):
    f='x' if s>0 else 'X';sweep('bwall',[(s*UE,-1.1),(s*UE,-.001)],GS,GN,-s,.25);sweep('zo_psd',[(s*UE,-.1),(s*UE,-.001)],TS,TN,-s,.3);x=sorted((s*UE,s*8.75));floor('bcave2',*x,GS,GN,-1.1,.25,2.,12.,False)
    sweep('bwall',[(s*8.75,-1.1),(s*8.75,-.06)],GS,GN,s,.2);sweep('bwall',[(s*8.75,-.06),(s*9.12,-.06)],GS,GN,s,.25);sweep('zo_wall',mi(RW,s),GS,GN,s,.14,(2.2,3.6));sweep('zo_cave',mi([(8.55,3.02),(7.4,3.6),(5.3,3.7)],s),GS,GN,s,.35)
    for t in np.arange(GS+1,GN,4.4):W.box('zo_cave',*sorted((s*8.55,s*8.75)),t-.13,t+.13,-1.1,-.06,'yY'+f)
    c=s*7.2
    for o in(-.7175,.7175):seg('rail',c+o-.032,c+o+.032,GS,GN,-.97,-.82,'xXZ',11.);seg('msteel',c+o-.030,c+o+.030,GS,GN,-.822,-.818,'Z',11.)
    seg('zo_steel',c-.18,c+.18,GS,GN,-.90,-.875,'xXZ',5.5)
    for t in np.arange(GS+1,GN,1.25):W.box('bwall',c-1.0,c+1.0,t-.12,t+.12,-1.1,-.97,'yYZ')
    for h,u_ in((2.86,8.62),(2.76,8.70)):W.tube('zo_cave',[(s*u_,t,h) for t in(GS,TS,-40,0,TN,GN)],.035,6)
    seg('zo_cave',*sorted((s*8.3,s*8.62)),GS,GN,2.94,3.04,'xXz',11.)
    for t in np.arange(TS+2,TN,5.5):W.box('mbase',*sorted((s*6.3,s*7.3)),t-.05,t+.05,3.36,3.44,'xXyYz');W.box('mbase',*sorted((s*6.9,s*7.1)),t-.12,t+.12,3.18,3.36,'xXyYz')
    wf='W' if s>0 else 'E';nm='name6' if s>0 else 'name7'
    for j,t in enumerate(np.arange(1.35+27.5,TS+2,-5.5)):
        if j%2==1:W.box('zo_steel',*sorted((s*9.02,s*9.2)),t-1.03,t+1.03,1.49,2.17,'yYzZ'+f);panel(s*9.02,t,1.52,2.0,.62,nm,wf,True,fr='mbase',th=.02)
        elif j%4==0:
            for o,k in((-.55,'ad1'),(.55,'ad2')) if j%8 else ((-.55,'ad4'),(.55,'ad3')):panel(s*9.14,t+o,.95,.92,1.08,k,wf,True,fr='zo_steel',th=.05)
        elif j%8==2:panel(s*9.2,t,1.0,.42,.45,'sos',wf,th=.03)
for t,sg in((GN,1),(GS,-1)):
    for s in(-1,1):x=sorted((s*UE,s*9.4));P_=[(x[0],t,-1.1),(x[1],t,-1.1),(x[1],t,3.8),(x[0],t,3.8)];patch('blackm',P_ if sg>0 else [P_[1],P_[0],P_[3],P_[2]],.6)
# 승강장 양 끝: 막는 벽과 울타리
for t,f,sg in((TN,'S',1),(TS,'N',-1)):
    for a,b in(((-UE,-1.75),(1.75,UE)) if sg>0 else ((-UE,UE),)):endw(t,f,0,a,b,0,3.12)
    for s in(-1,1):
        F=sorted((s*(UE-.05),s*(HB+.3)))
        for h in(.35,.7,1.05):W.tube('zo_steel',[(F[0],t-sg*.35,h),(F[1],t-sg*.35,h)],.018,8)
        for u in np.linspace(*F,5):W.tube('zo_steel',[(u,t-sg*.35,0),(u,t-sg*.35,1.05)],.018,8)
        wallc(F[0],t-sg*.35,F[1],t-sg*.35)
# ---------- 에스컬레이터 두 대와 경사 통로
E0,E1,RISE=-62.4,-36.25,Z4-Z7;NS=65;sl=RISE/(E1-E0);TOPT=-34.5;hf=lambda t:np.clip((t-E0)*sl,0,RISE);hc=lambda t:float(np.interp(t,(-64,-62.8,-62.8+(RISE+.1)/sl,TOPT),(2.5,2.5,RISE+2.6,RISE+2.6)))
floor('zo_floor',-SO,SO,-64.,E0);floor('zo_floor4',-SO,SO,E1,TOPT,RISE)
K=sorted({-64.,E0,E1,TOPT,-62.8,-62.8+(RISE+.1)/sl,*np.linspace(E0+4,E1-3,5)})
for a,b in zip(K,K[1:]):
    for s in(-1,1):
        P_=[(s*SO,a,hf(a)-.05),(s*SO,b,hf(b)-.05),(s*SO,b,hc(b)),(s*SO,a,hc(a))];patch('zo_white',P_[::-1] if s>0 else P_,.12,(2.4,2.4));p,q,r_,t_=(W.p(x) for x in((s*SO,a,hf(a)),(s*SO,b,hf(b)),(s*SO,b,hf(b)+2.2),(s*SO,a,hf(a)+2.2)));B.col.append(np.array([[p,q,r_],[p,r_,t_]]))
    P_=[(-SO,b,hc(b)),(SO,b,hc(b)),(SO,a,hc(a)),(-SO,a,hc(a))];patch('zo_slat',P_,.14,(2.,2.))
dt=(E1-E0)/NS;dz=RISE/NS
for uc in(-.82,.82):
    for i in range(NS):
        t=E0+i*dt;h=(i+1)*dz;W.quad('msteel',(uc-.5,t,h),(1.,0,0),(0,dt,0));W.quad('mbase',(uc-.5,t,h-dz),(1.,0,0),(0,0,dz));W.quad('yellowm',(uc-.5,t,h+.003),(1.,0,0),(0,.03,0))
        for o in(-.485,.46):W.quad('yellowm',(uc+o,t,h+.003),(.025,0,0),(0,dt,0))
    a,b=[W.p((uc-.62,E0,0)),W.p((uc+.62,E0,0))],[W.p((uc-.62,E1,RISE)),W.p((uc+.62,E1,RISE))];B.col.append(np.array([[a[0],a[1],b[1]],[a[0],b[1],b[0]]]))
    for t,h in((E0,0),(E1,RISE)):W.quad('msteel',(uc-.5,t-(.9 if h==0 else 0),h+.004),(1.,0,0),(0,.9,0))
    for s in(-1,1):
        OX={1:(-.115,.31 if uc>0 else .20),-1:(-.20 if uc>0 else -.31,.115)};x=uc+s*.62;   # 손잡이 밑 판은 벽과 옆 대까지 덮음
        pts=[(E0-.55,0.),(E0,0.),(E1,RISE),(E1+.55,RISE)]
        for (ta,ha),(tb,hb_) in zip(pts,pts[1:]):
            for sg in(-1,1):
                o_=.05 if sg==s else .115                                                       # 발판 쪽 옆판은 발판에 붙임
                for m_,p_,q_ in(('zo_steel',-.40,.30),('kglasst',.30,.88)):
                    o_=o_ if m_=='zo_steel' else .05
                    n_=max(1,int((tb-ta)/2.5));V=[];T=np.linspace(ta,tb,n_+1);Hh=np.linspace(ha,hb_,n_+1)
                    for tt,hh in zip(T,Hh):V+=[W.p((x+sg*o_,tt,hh+p_)),W.p((x+sg*o_,tt,hh+q_))]
                    B.addfix(m_,V,np.tile(W.d((sg,0,0)),(len(V),1)),np.zeros((len(V),2)),[g for i in range(n_) for g in([2*i,2*i+2,2*i+3],[2*i,2*i+3,2*i+1])])
            n_=max(1,int((tb-ta)/2.5));T=np.linspace(ta,tb,n_+1);Hh=np.linspace(ha,hb_,n_+1);V=[W.p((x+o,tt,hh+.30)) for tt,hh in zip(T,Hh) for o in OX[s]];nn=W.d((0,-(hb_-ha),tb-ta));nn/=np.linalg.norm(nn);B.addfix('zo_steel',V,np.tile(nn,(len(V),1)),np.zeros((len(V),2)),[g for i in range(n_) for g in([2*i,2*i+1,2*i+3],[2*i,2*i+3,2*i+2])])
            a,b=W.p((x,ta,ha-.2)),W.p((x,tb,hb_-.2));B.col.append(np.array([[a,b,b+[0,0,1.5]],[a,b+[0,0,1.5],a+[0,0,1.5]]]))
        a,b=x+OX[s][0],x+OX[s][1]
        for P_ in([(a,E0-.55,0),(b,E0-.55,0),(b,E0-.55,.3),(a,E0-.55,.3)],[(b,E1+.55,RISE),(a,E1+.55,RISE),(a,E1+.55,RISE+.3),(b,E1+.55,RISE+.3)]):patch('zo_steel',P_,.15)
        W.tube('rubber',[(x,E0-.50,.22),(x,E0-.68,.42),(x,E0-.70,.62),(x,E0-.58,.83),(x,E0-.40,.91),*[(x,t,hf(t)+.91) for t in np.linspace(E0,E1,8)],(x,E1+.40,RISE+.91),(x,E1+.58,RISE+.83),(x,E1+.70,RISE+.62),(x,E1+.68,RISE+.42),(x,E1+.50,RISE+.22)],.038,10)
for t in np.arange(-61.,E1-.4,2.6):                                                            # 경사 천장의 등: 천장을 따라 기운 등기구
    for s in(-1,1):
        q=lambda t_,o,d:W.p((s*1.2+o,t_,hc(t_)-d));nd=W.d((0,sl,-1.));nd/=np.linalg.norm(nd)
        for m_,w_,d in(('trim',.16,.02),('tube',.07,.05)):Q=[q(t-.6,-w_,d),q(t+.6,-w_,d),q(t+.6,w_,d),q(t-.6,w_,d)];B.addfix(m_,Q,np.tile(nd,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        LAMPS+=[(*q(t,0,.09),k_) for k_ in(8,2,2)]
for u in(-1.,1.):fixture(u,-35.4,RISE+2.6)
lamp(0,-32.4,RISE+2.5,3)                                                                    # 옆 구역(지하 4층 통로) 첫 등의 빛
for t,s in((-58.,1),(-53.,-1),(-48.,1),(-43.,-1)):                                              # 벽의 액자
    h=hf(t)+1.15;Q=[(s*(SO-.012),t-.35,h-.35*sl),(s*(SO-.012),t+.35,h+.35*sl),(s*(SO-.012),t+.35,h+.85+.35*sl),(s*(SO-.012),t-.35,h+.85-.35*sl)];u=AO[('ad2','ad4','ad1','ad3')[int(-t)%4]];U=np.array([(u[0],u[3]),(u[2],u[3]),(u[2],u[1]),(u[0],u[1])]);U=U if s<0 else U[[1,0,3,2]]
    B.addfix('zo_at',[W.p(x) for x in Q],np.tile(W.d((-s,0,0)),(4,1)),U,[[0,1,2],[0,2,3]])

# ---------- 안내판, 자판기, 매달린 표지
def board(t0,sg=-1):
    """가운데 줄의 안내판 두 짝: 흰 기둥과 초록 틀"""
    z=ZJ['floor'];y=lambda d:t0+sg*d
    for d,h in((0,2.36),(1.80,2.2),(1.98,2.2),(3.42,2.2)):W.box('zo_psd',-.05 if d else -.085,.05 if d else .085,y(d)-.05,y(d)+.05,.02,h,'xXyYZ',res=.1)
    panel(0,y(0)+(.05 if sg<0 else -.05),1.9,.09,.09,'info','N' if sg<0 else 'S',fr=None,th=.002)
    for p,q,ks in((.06,1.74,(('guideh',1.88,.24),('map',.72,1.14),('info',.72,1.14),('guidef',.46,.24))),(2.04,3.36,(('name6',1.82,.30),('net',1.30,.48),('map',.62,.66)))):
        a,b=sorted((y(p),y(q)));W.box('zo_boardg',-.04,.04,a,b,.42,2.14,'xXyYzZ',res=.12)
        for f,s in(('E',1),('W',-1)):
            for k,h0,h in ks:
                w=b-a-.08;c=(a+b)/2
                if k=='map' and len(ks)==4:w=(b-a)*.56;c=(a+w/2+.04) if s>0 else (b-w/2-.04)
                if k=='info':w=(b-a)*.36;c=(b-w/2-.04) if s>0 else (a+w/2+.04)
                panel(s*.04,c,h0,w,h,k,f,k!='guidef' and k!='net',fr=None,th=.004)
    boxc(-.09,.09,*sorted((y(-.06),y(3.48))));SOLIDZ.append(np.array(R2(-.09,.09,*sorted((y(-.06),y(3.48)))).exterior.coords))
board(-4.1);board(-69.5)
put('vending_white',.0,-9.3,'E');put('bins_2',.0,-10.6,'E');put('vending_red',-.9,TM+.4,'N');put('vending_white',.25,TM+.4,'N');panel(1.7,TM,1.0,.8,.95,'map','N',True,fr='zo_boardg');put('vending_red',-.8,-85.6,'N')
panel(.7,-86.,.9,.62,1.15,'exit','N',True)
def hang(u,t,k,w,h,z,faces='NS',lit=True):
    p=W.p((u,t,0));W.box('zo_steel',u-w/2-.02,u+w/2+.02,t-.05,t+.05,z-.02,z+h+.02,'xXyYzZ')
    for f in faces:panel(u,t+(.05 if f=='N' else -.05),z,w,h,k,f,lit,fr=None,th=.004)
    for o in(-w/2+.12,w/2-.12):W.tube('mbase',[(u+o,t,z+h),(u+o,t,2.98)],.012,6)
for t0 in(-8.6,-24.,-73.):
    for s,k in((1,'dir6'),(-1,'dir7')):hang(s*1.02,t0,k,1.16,.17,2.16);hang(s*1.05,t0+2.5,'led'+k[-1],.50,.25,2.22)
for s in(-1,1):                                                                                # 막힌 덩어리 옆벽의 세로 역명판과 노란 출구 안내
    f='E' if s>0 else 'W'
    for t in(9.,20.,-40.,-58.,-92.):panel(s*((HM if -64<t<TM else HB)+.02),t,.62,.36,1.38,'nameV',f,fr='trim',th=.02)
    for t in(6.,-37.,-61.,-95.):panel(s*((HM if -64<t<TM else HB)+.02),t,.55,.62,1.15,'exit',f,True,fr='mbase',th=.02)
    for t in(14.,-48.,-52.):panel(s*((HM if -64<t<TM else HB)+.02),t,.9,.62,.73,'ad4' if t>0 else 'ad2',f,fr='zo_steel',th=.02)
    put('hydrant',s*(HM+.12),-45.,f)
hang(0,-66.,'xfer',.92,.44,2.26)
# 남쪽 끝의 엘리베이터 문
W.box('zo_steel',-.75,.75,-98.06,-98.,0,2.25,'xXyZ',res=.1);W.box('msteel',-.5,.5,-98.075,-98.06,0,2.08,'xXyZ',res=.1);W.box('mbase',-.004,.004,-98.08,-98.075,0,2.08,'y');panel(1.15,-98.,1.35,.34,.36,'ev','S',True);W.box('zo_steel',.86,.98,-98.03,-98.,.95,1.2,'xXyzZ')
SN=1.75;patch('zo_bluec',[(-SN,TN,2.6),(SN,TN,2.6),(SN,TN,3.12),(-SN,TN,3.12)],.10);panel(0,TN-.12,2.22,2.2,.34,'exitn','S',True,fr='mbase',th=.05);lamp(0,33.2,2.5,3);put('vending_white',-.7,TB+.4,'N');put('bins_2',.4,TB+.3,'N');panel(1.35,TB,.95,.8,.95,'map','N',True,fr='zo_boardg')
OUTZ=unary_union([R2(-UP,UP,TS+.35,TN-.35),R2(-SN,SN,TN-.36,TN)])      # 북쪽 끝 가운데는 z_oedo_n으로 열린다
D3=(E1-E0)/3;RAISEDZ=[(Z7,False,OUTZ)]+[(Z7+RISE*(i+1)/3,True,R2(-SO,SO,E0+D3*i,E0+D3*(i+1))) for i in range(3)]+[(Z4,False,R2(-SO,SO,E1,TOPT))]
for a,b in((-.20,.20),(-SO,-1.44),(1.44,SO)):solid(a,b,E0-.55,E1+.55,'WESN')
