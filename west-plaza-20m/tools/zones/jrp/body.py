# 승강장 바닥, 선로, 옆벽, 지붕, 기둥
WE,EE=off('16',1.5),off('15',-1.5);WE2,EE2=off('14',1.5),off('13',-1.5);WE3,EE3=off('12',1.5),off('11',-1.5);WE4,EE4=off('10',1.5),off('9',-1.5);WE5,EE5=off('8',1.5),off('7',-1.5);WW=off('16',-2.05)
mid=lambda a,b:(lambda y:(a(y)+b(y))/2)
sh=lambda f,d:(lambda y:f(y)+d)
PY0,PY1=20.3,241.;COLY=[34.3+10.66*i for i in range(19)]
# ---- 계단 자리: 위 끝 가운데, 내려가는 방향, 반폭, 열린 길이
def un_(a):return np.array([np.sin(np.radians(a)),np.cos(np.radians(a))])
_d=np.array([-.0905,.9959])
STR=dict(D=(np.array([-57.85,65.0])-_d*10.08,_d,2.28,7.4,1.05,'zp_stone'),C=(np.array([-61.75,106.2]),np.array([.055,-.998]),1.62,8.4,2.55,'zp_white'),A=(np.array([-62.9,153.7]),np.array([.02,1.]),1.62,10.2,1.05,'zp_wall'),B=(np.array([-62.2,172.8]),np.array([.03,.999]),1.68,8.2,1.05,'zp_stone'),N=(np.array([-60.75,217.9]),np.array([-.043,-.999]),1.02,6.7,1.05,'zp_wall'))
# 13·14번선(이름 끝이 2). D2는 11차 JR 서쪽 통로의 13·14번선 계단과 같은 자리
# 11·12번선(이름 끝이 3). D3는 ST11의 11·12번선 계단과 같은 자리
STR|=dict(D3=(np.array([-24.5,78.9])-_d*10.08,_d,1.70,7.0,1.05,'zp_wall'),N3=(np.array([-31.45,176.0]),np.array([0.,1.]),1.50,10.2,1.05,'zp_white'))
# 9·10번선(이름 끝이 4). D4는 ST11의 9·10번선 계단과 같은 축 위에 있지만, 사진에서 본 자리가 북쪽으로 7.5m 다르다
STR|=dict(D4=(np.array([-8.93,81.23])-_d*10.08,_d,1.72,10.2,1.10,'zp_white'),N4=(np.array([-16.35,171.0]),np.array([-.08,.9968]),1.75,10.2,1.05,'zp_white'))
STR|=dict(D2=(np.array([-41.0,71.2])-_d*10.08,_d,2.40,7.0,1.05,'zp_wall'),C2=(np.array([-43.75,110.5]),np.array([.06,-.998]),1.90,8.8,2.55,'zp_white'),N2=(np.array([-46.2,177.0]),np.array([-.005,1.]),1.65,10.2,1.05,'zp_white'))
SF={k:PR.Fr(B,v[0],-v[1],Z0) for k,v in STR.items()}
WT=.15
sq=lambda F,x0,x1,y0,y1:Polygon([W2p(F,*q) for q in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]).buffer(0)
HOLE={k:sq(SF[k],-v[2],v[2],0,v[3]) for k,v in STR.items()}
SBP=np.array([(-56.03,35.54),(-52.15,35.94),(-50.80,22.81),(-54.68,22.41)]);_ax=(SBP[1]-SBP[0])/np.hypot(*(SBP[1]-SBP[0]))*.15
SB=Polygon([SBP[0]-_ax,SBP[1]+_ax,SBP[2]+_ax,SBP[3]-_ax])               # 남쪽 출구로 오르는 계단(옆 구역이 만든다)
ALLH=unary_union([HOLE[k] for k in STR if not k[-1].isdigit()]+[SB])
SBQ=np.array([(-40.68,38.94),(-34.59,39.25),(-33.93,26.07),(-40.02,25.76)]);_ax=(SBQ[1]-SBQ[0])/np.hypot(*(SBQ[1]-SBQ[0]))*.15;SB2=Polygon([SBQ[0]-_ax,SBQ[1]+_ax,SBQ[2]+_ax,SBQ[3]-_ax])
ESC=(np.array([-42.45,97.8]),np.array([.08,-.9968]),1.50,9.8);FE=PR.Fr(B,ESC[0],-ESC[1],Z0);HE=sq(FE,-ESC[2],ESC[2],0,ESC[3])                     # 에스컬레이터 두 줄
ALLH2=unary_union([HOLE[k] for k in STR if k[-1]=='2']+[SB2,HE]);PY2,PY3=23.6,242.;COLY2=[41.16+10.66*i for i in range(19)]
def sbox(E0,E1,T1,T0):Q=np.array([E0,E1,T1,T0]);a=(Q[1]-Q[0])/np.hypot(*(Q[1]-Q[0]))*.15;return Polygon([Q[0]-a,Q[1]+a,Q[2]+a,Q[3]-a])
SB3=sbox((-23.68,42.36),(-19.48,42.50),(-19.04,29.31),(-23.24,29.17))
ESC3=(np.array([-27.2,104.5]),np.array([.08,-.9968]),.85,9.8);FE3=PR.Fr(B,ESC3[0],-ESC3[1],Z0);HE3=sq(FE3,-ESC3[2],ESC3[2],0,ESC3[3])
ALLH3=unary_union([HOLE[k] for k in STR if k[-1]=='3']+[SB3,HE3]);PY4,PY5=23.6,242.
SB4=sbox((-9.17,45.65),(-2.37,45.76),(-2.16,32.56),(-8.96,32.45));ALLH4=unary_union([HOLE[k] for k in STR if k[-1]=='4']+[SB4]);PY6,PY7=45.3,214.
COLY4=[([52.4+9.117*i for i in range(13)],2.2),([170.9],1.9),([180.,189.1,198.2,207.3],1.7)]                 # 둥근 기둥, 간격 9.12m(사진 각도로 계산)
COLY3=[([36.9],1.5),([47.6,62.2,75.2],1.6),([89.,99.7,110.4,122.7,135.,147.3,157.5,167.6],2.1),([188.3,199.,209.7,220.4,231.],1.5)]      # 기둥 자리(사진 각도로 계산)와 가장자리에서 들어간 거리. 북쪽 넷은 추정
# ---- 바닥
FL=RS(WE,EE,-8.,PY1,Z0,Z0,True,.085)
def bands(FL,WE,EE,y0,y1,holes=None,deck=None,flo='zp_floor',pl='zp_plate',col=False):
    cutp=lambda g:g.difference(holes) if holes is not None else g
    for a,b,k in ((y0,deck[0],0),(deck[0],deck[1],1),(deck[1],y1,0)) if deck else ((y0,y1,0),):
        ln='zp_red' if k else 'zp_mark'
        for m,e,s in(('A',WE,1),('C',EE,-1)):
            S=lambda p,q:strip(sh(e,s*p),sh(e,s*q),a,b) if s>0 else strip(sh(e,s*q),sh(e,s*p),a,b)
            FL.put(ln,S(0,.07),1.,m);FL.put(pl if k else 'zp_perf',S(.07,1.0),1.1 if k else 1.,m);FL.put('zp_tac',S(1.0,1.42),.3,m)
        FL.put(pl if k else flo,cutp(strip(sh(WE,1.42),sh(EE,-1.42),a,b)),1.75 if k else 1.6,'A' if k else 'xy')
bands(FL,WE,EE,-8.,PY1,ALLH,(95.,168.))
def solid_floor(WE,EE,a,b,H):
    _Y=np.arange(a-1,b+1.1,2.)
    for e in(WE,EE):ccl(np.c_[e(_Y),_Y],Z0-.4,Z0+2.6)                    # 선로로 떨어지지 않게 하는 보이지 않는 벽
    for p in polys(strip(WE,EE,a-1.5,b+1).buffer(.3).difference(H)):v,f=tri(p);B.col.append(np.c_[v,np.full(len(v),Z0)][f])
solid_floor(WE,EE,PY0,PY1,ALLH);solid_floor(WE2,EE2,PY2,PY3,ALLH2);solid_floor(WE3,EE3,PY4,PY5,ALLH3);solid_floor(WE4,EE4,PY6,PY7,ALLH4)
def edge(WE,EE,y0,y1,r=.15,near=True):
    for e,s in((WE,-1),(EE,1)):
        rib('zp_conc',e,e,y0,y1,Z0-.28,Z0,r,n=(s,0,0),uvm=1.6)
        i=sh(e,-s*.45);rib('zp_dark',e,i,y0,y1,Z0-.28,Z0-.28,None,n=(0,0,-1));rib('zp_block',i,i,y0,y1,ZB,Z0-.28,.3,n=(s,0,0),uvm=2.4)
        if near:
            for y in np.arange(y0+2,y1,3.55):x=float(e(y));B.box('zp_conc',(x-s*.2,y,ZB),(.12,0),(0,.12),Z0-.28-ZB)
edge(WE,EE,-8.,PY1);rib('zp_ballast',sh(WE,.44),sh(EE,-.44),PY1,298.,ZB,ZB,.4,uvm=1.5);rib('zp_ballast',sh(WE,.44),sh(EE,-.44),-40.,-8.,ZB,ZB,.4,uvm=1.5)
# ---- 선로
TE=(-40.,298.);XB=34.                                                  # XB: 동쪽 끝(배경 건물)
# 승강장 밑은 비운다. 계단이 지나가는 자리라 자갈이 보이면 안 된다
for a,c in((WW,sh(WE,.46)),(sh(EE,-.46),sh(WE2,.46)),(sh(EE2,-.46),sh(WE3,.46)),(sh(EE3,-.46),sh(WE4,.46)),(sh(EE4,-.46),sh(WE5,.46)),(sh(EE5,-.46),con(XB))):rib('zp_ballast',a,c,*TE,ZB,ZB,.2 if a is not None and c is not None else .33,uvm=1.5)
def track(k,sl=True,y0=TE[0],y1=TE[1]):
    for d in(-.5335,.5335):
        a,b=off(k,d-.034),off(k,d+.034);rib('zp_rail',a,b,y0,y1,ZR,ZR,step=2.5)
        for e,s in((a,-1),(b,1)):rib('zp_rust',e,e,y0,y1,ZR-.15,ZR,step=2.5,n=(s,0,0))
    if sl:
        f=TC[k]
        for y in np.arange(y0+.3,y1,.62):
            x=float(f(y));g=float(f(y,1));t=np.array([g,1.])/np.hypot(g,1);n=np.array([t[1],-t[0]]);B.box('zp_sleep',(x,y,ZB-.02),n*1.0,t*.11,.12)
for k in('16','15','14','13','12','11','10','9'):track(k)
track('8',True,0,250);track('7',False);track('6',False)
def wires(k):
    f=TC[k];Y=np.arange(-20,296,2.5);s=((Y%40)/40-.5)**2*4
    B.tube('zp_dark',np.c_[f(Y),Y,np.full(len(Y),ZR+5.0)],.013,4);B.tube('zp_dark',np.c_[f(Y),Y,ZR+5.45+.35*s],.013,4)
    for y in np.arange(-15,290,5.):B.tube('zp_dark',[(float(f(y)),y,ZR+5.0),(float(f(y)),y,ZR+5.45+.35*((y%40)/40-.5)**2*4)],.007,4)
for k in('16','15','14','13','12','11','10','9'):wires(k)
# ---- 서쪽 옆벽: X자 창(사진 각도로 계산), 광고판, 블록 벽
def winhole():
    w,h,b=3.96,3.97,.56;R=box(-w/2,.80,w/2,.80+h).buffer(-.55).buffer(.55);c=.80+h/2
    for s in(1,-1):R=R.difference(LineString([(-w*.62,c-s*h*.62),(w*.62,c+s*h*.62)]).buffer(b/2,cap_style=2))
    return unary_union([p.buffer(-.20).buffer(.20) for p in polys(R)])
WH=winhole();WPER=4.78;WTOP=8.9
def wseg(y0,y1):
    p,q=np.array([float(WW(y0)),y0]),np.array([float(WW(y1)),y1]);d=(q-p)/np.hypot(*(q-p));return PR.Fr(B,(p+q)/2,(d[1],-d[0]),Z0),float(np.hypot(*(q-p)))
y=33.
while y<128.4:
    F,L=wseg(y,y+WPER);wpoly(F,'zp_wall',box(-L/2,ZB-Z0,L/2,WTOP).difference(WH),0,3.2,.11)
    for p in polys(WH):
        c=np.array(orient(p).exterior.coords)
        for a,b in zip(c[:-1],c[1:]):F.quad('zp_bronze',(a[0],0,a[1]),(0,.34,0),(b[0]-a[0],0,b[1]-a[1]))
        for a,b in zip(c[:-1],c[1:]):n=np.array([b[1]-a[1],-(b[0]-a[0])])/max(np.hypot(b[0]-a[0],b[1]-a[1]),1e-6)*.07;F.quad('zp_bronze',(a[0]+n[0],-.012,a[1]+n[1]),(b[0]-a[0],0,b[1]-a[1]),(-n[0],0,-n[1]))
    for z in(1.55,3.9):F.box('zp_bronze',-1.9,1.9,.20,.25,z,z+.06,'yZz')
    y+=WPER
WY1=y
for a,b,i in((20.,33.,1),(-40.,20.,1),(WY1,176.,1)):
    m='zp_wall';rib(m,WW,WW,a,b,ZB,Z0+WTOP,.16,n=(1,0,0),uvm=3.2)
rib('zp_block',WW,WW,176.,TE[1],ZB,Z0+WTOP,.2,n=(1,0,0),uvm=2.6)
rib('zp_conc',sh(WW,.0),sh(WW,.42),-40.,TE[1],ZB+.62,ZB+.62,.2,uvm=1.6);rib('zp_conc',sh(WW,.42),sh(WW,.42),-40.,TE[1],ZB,ZB+.62,.2,n=(1,0,0),uvm=1.6)       # 벽 밑 턱
bk=sh(WW,-2.4);yk=np.arange(33.,WY1,14.34)
for a in yk:
    b=min(a+14.34,WY1);p=(float(bk(a)),a,Z0-.4);q=(float(bk(b)),b,Z0-.4);d=np.subtract(q,p);B.quad('zp_dim',p,d,(0,0,6.2),uv=AP['inside'],sub=(8,3))
rib('zp_conc',bk,WW,33.,WY1,Z0+.35,Z0+.35,.4);rib('zp_white',bk,WW,33.,WY1,Z0+5.5,Z0+5.5,.4,n=(0,0,-1))
for a,s in((33.,1),(WY1,-1)):x=float(WW(a));B.quad('zp_white',*(((x-2.4,a,Z0-.4),(2.4,0,0)) if s<0 else ((x,a,Z0-.4),(-2.4,0,0))),(0,0,6.2))
rib('zp_beam',sh(WW,.10),sh(WW,.10),-10.,250.,Z0+5.6,Z0+5.75,n=(1,0,0));rib('zp_beam',WW,sh(WW,.10),-10.,250.,Z0+5.6,Z0+5.6,n=(0,0,-1))
# ---- 지붕: 맞배, 골함석, 천창. 높이는 추정(기둥 위 보 3.8, 처마 3.7, 용마루 6.3)
EV,RG=3.70,6.30
def half(WE,EE,y):return (float(EE(y))-float(WE(y)))/2+.35
def roofz(WE,EE,y,x):c=float(mid(WE,EE)(y));return Z0+RG-(RG-EV)*abs(x-c)/half(WE,EE,y)
def roof(WE,EE,y0,y1,cut=None,sky=(75.,200.),res=.2):
    M=mid(WE,EE);g=lambda f,t:(lambda y:M(y)+(f(y)-M(y))*t)
    for A,s in((sh(WE,-.35),-1),(sh(EE,.35),1)):
        R=RS(A,M,y0,y1,Z0+EV,Z0+RG,False,res);P=strip(A,M,y0,y1) if s<0 else strip(M,A,y0,y1);S=[]
        if sky:
            for a in np.arange(sky[0],sky[1],10.66/2):S.append(strip(g(A,.42),g(A,.10),a+.45,a+4.95) if s<0 else strip(g(A,.10),g(A,.42),a+.45,a+4.95))
            S=unary_union(S)
        if cut is not None:P=P.difference(cut)
        if sky:P=P.difference(S);R.put('zp_skl',S,1.6,'A' if s<0 else 'C')
        R.put('zp_corr',P,1.6,'A' if s<0 else 'C')
        rib('zp_beam',A,A,y0,y1,Z0+EV-.12,Z0+EV+.05,n=(s,0,0))
        rib('zp_beam',A,A,y0,y1,Z0+EV-.12,Z0+EV+.05,n=(-s,0,0))
    return M
def frames(WE,EE,ys,det=2,y0=22.,y1=PY1,skip=(),oc=2.55,fix=True,rnd=False):
    M=mid(WE,EE)
    for y in ys:
        c=float(M(y));h=half(WE,EE,y)-.35;xc=[c-(h-oc),c+(h-oc)] if y<230 else [c-1.5,c+1.5];xc[0]-=.15*(y<35 and fix);rz=lambda x:roofz(WE,EE,y,x)-.14
        for i,x in enumerate(xc):
            if (y,i) in skip:continue
            F=PR.Fr(B,(x,y),(0,-1),Z0)
            if rnd and not(y>140 and i==1):                                                                 # 둥근 기둥
                B.lathe('zp_slate',x,y,[(.21,Z0),(.21,Z0+.6),(.21,Z0+1.2),(.21,Z0+1.8),(.21,Z0+2.4)],20);B.lathe('zp_steel',x,y,[(.216,Z0+2.4),(.216,Z0+2.44)],20);B.lathe('zp_col',x,y,[(.205,Z0+2.44),(.205,Z0+3.1),(.205,Z0+3.86)],20);B.lathe('zp_dark',x,y,[(.215,Z0),(.215,Z0+.08)],20)
                if y>100:
                    u0,v0,u1,v1=AP['hazard'];w_=2*.218*np.sin(np.pi/12)
                    for a in np.arange(12)*np.pi/6:n_=np.array([np.cos(a),np.sin(a)]);G=PR.Fr(B,(x+n_[0]*.2106,y+n_[1]*.2106),n_,Z0);k_=int(round(a/(np.pi/6)))%3;G.quad('zp_at',(-w_/2,-.006,1.86),(w_,0,0),(0,0,.46),uv=(u0+(u1-u0)*k_/3,v0,u0+(u1-u0)*(k_+1)/3,v1))
                for s in(-1,1):bar('zp_beam',(x,y+s*.15,Z0+3.1),(x,y+s*1.0,Z0+3.86),.10,.10)
                continue
            for u in(-.13,.12):F.box('zp_col',-.15,.15,u,u+.012,0,3.85,'xXyY',uvm=1.)                      # H형강
            F.box('zp_col',-.006,.006,-.118,.12,0,3.85,'xX');F.box('zp_dark',-.17,.17,-.15,.152,0,.10,'xXyYZ')
            if det>1:
                for q in('y','Y','x','X'):F.quad('zp_at',*{'y':((-.155,-.136,2.32),(.31,0,0)),'Y':((.155,.138,2.32),(-.31,0,0)),'x':((-.156,.137,2.32),(0,-.273,0)),'X':((.156,-.136,2.32),(0,.273,0))}[q],(0,0,.46),uv=AP['hazard'])
            for s in(-1,1):bar('zp_beam',(x,y+s*.1,Z0+3.1),(x,y+s*1.0,Z0+3.86),.10,.10)
        if det and y0<y-12:
            o=.0;L,R_=xc;bar('zp_beam',(c-h-.3,y,rz(c-h-.3)),(c,y,rz(c)),.12,.16);bar('zp_beam',(c+h+.3,y,rz(c+h+.3)),(c,y,rz(c)),.12,.16)
            t=Z0+4.05;bar('zp_beam',(L,y,t),(c,y,t+.55),.10,.12);bar('zp_beam',(c,y,t+.55),(R_,y,t),.10,.12);bar('zp_beam',(c,y,t+.55),(c,y,rz(c)),.09,.09)
            for s,x in((-1,L),(1,R_)):
                a=(x+c)/2;bar('zp_beam',(a,y,t+.27),(a,y,rz(a)),.07,.07);bar('zp_beam',(a,y,t+.27),(c,y,rz(c)-.1),.07,.07);bar('zp_beam',(x,y,t),(a,y,rz(a)-.05),.07,.07);bar('zp_beam',(x,y,Z0+3.2),(x+s*1.7,y,rz(x+s*1.7)),.09,.09)
            if det>1 and y+5.33<y1:                                                                        # 사이 서까래와 가새
                q=y+5.33;c2=float(M(q));h2=half(WE,EE,q)-.35
                for s in(-1,1):bar('zp_beam',(c2+s*(h2+.3),q,roofz(WE,EE,q,c2+s*(h2+.3))-.12),(c2,q,Z0+RG-.12),.08,.12)
                bar('zp_beam',(c,y,t+.55),(c2,q,Z0+RG-.2),.06,.06);y2=y+10.66;c3=float(M(y2));bar('zp_beam',(c2,q,Z0+RG-.2),(c3,y2,t+.55),.06,.06)
def longs(WE,EE,y0,y1,n=5,oc=2.55):
    """길이 방향 부재: 기둥 위 보, 도리"""
    M=mid(WE,EE);A=np.arange(y0,y1+.01,2.) if y1-y0>2 else [y0,y1]
    fz=lambda y,x:roofz(WE,EE,y,x)
    for s,e in((-1,WE),(1,EE)):
        f=sh(e,-s*oc) if not callable(oc) else (lambda e,s:(lambda y:e(y)-s*oc(y)))(e,s)
        for d in(-.09,.09):rib('zp_beam',sh(f,d),sh(f,d),y0,y1,Z0+3.80,Z0+4.08,n=(np.sign(d),0,0))
        rib('zp_beam',sh(f,-.09),sh(f,.09),y0,y1,Z0+3.80,Z0+3.80,n=(0,0,-1))
        for i in range(n):
            t=(i+.5)/n;g=(lambda t:(lambda y:M(y)+(e(y)+s*.35-M(y))*t))(t);z=Z0+RG-(RG-EV)*t-.10
            for d in(-.03,.03):rib('zp_beam',sh(g,d),sh(g,d),y0,y1,z,z+.10,step=4.,n=(np.sign(d),0,0))
            rib('zp_beam',sh(g,-.03),sh(g,.03),y0,y1,z,z,step=4.,n=(0,0,-1))
def tubes(WE,EE,y0,y1,step=2.665,full=True):
    for s,e in((-1,WE),(1,EE)):
        f=sh(e,-s*.95);Y=np.arange(y0+1.4,y1-1,step)
        for y in Y:
            x=float(f(y));g=float(f(y+.1)-f(y))/.1;u=np.array([g,1.])/np.hypot(g,1);n=np.array([u[1],-u[0]])
            for d in(-1.22,.02):
                c=np.array([x,y])+u*(d+.6);B.box('zp_white',(*c,Z0+3.43),n*.075,u*.6,.07,bottom=True);B.tube('tube',[(*(c-u*.585),Z0+3.405),(*(c+u*.585),Z0+3.405)],.018,8)
            lamp(x,y,Z0+3.39)
        if full:
            rib('zp_steel',sh(f,-.05),sh(f,.05),y0,y1,Z0+3.52,Z0+3.52,n=(0,0,-1),step=4.);[rib('zp_steel',sh(f,d),sh(f,d),y0,y1,Z0+3.50,Z0+3.60,n=(np.sign(d),0,0),step=4.) for d in(-.05,.05)]
            for y in Y[::2]:bar('zp_steel',(float(f(y)),y,Z0+3.6),(float(f(y)),y,roofz(WE,EE,y,float(f(y)))),.025,.025)
RY0=23.2
roof(WE,EE,RY0,PY1+3,SB);frames(WE,EE,COLY,2);longs(WE,EE,36.2,PY1+2);tubes(WE,EE,RY0,PY1-1)
for (s,x,r,m) in((1,-1.1,.055,'zp_steel'),(1,-1.35,.035,'zp_steel'),(-1,1.3,.075,'zp_beam'),(-1,1.0,.03,'zp_steel')):       # 지붕 밑 배관
    f=sh(EE,-2.55+x) if s>0 else sh(WE,2.55+x);Y=np.arange(38,238,3.);B.tube(m,np.c_[f(Y),Y,[roofz(WE,EE,a,float(f(a)))-.34 for a in Y]],r,8)
# ---- 13·14번선 승강장, 그 너머(7·8번선)는 걸을 수 없는 간단한 배경
F2=RS(WE2,EE2,-8.,246.,Z0,Z0,True,.1);bands(F2,WE2,EE2,-8.,246.,ALLH2,(99.,180.));edge(WE2,EE2,-8.,246.,.2)
roof(WE2,EE2,RY0,246.,SB2,(75.,200.),.25);frames(WE2,EE2,COLY2,2,y1=246.,oc=2.05,fix=False);longs(WE2,EE2,40.2,246.,5,2.05);tubes(WE2,EE2,RY0,245.)
for x,r,m in((1.9,.055,'zp_steel'),(2.15,.03,'zp_steel'),(-1.8,.07,'zp_beam')):
    f=sh(EE2,-2.05-x) if x>0 else sh(WE2,2.05-x);Y=np.arange(42,240,3.);B.tube(m,np.c_[f(Y),Y,[roofz(WE2,EE2,a,float(f(a)))-.34 for a in Y]],r,8)
# 11·12번선 승강장
F3=RS(WE3,EE3,-8.,246.,Z0,Z0,True,.1);bands(F3,WE3,EE3,-8.,246.,ALLH3,(106.5,176.));edge(WE3,EE3,-8.,246.,.2)
roof(WE3,EE3,RY0,246.,SB3,(75.,200.),.25);longs(WE3,EE3,43.4,246.,5,lambda y:np.interp(y,[75.2,89.,167.6,188.3],[1.6,2.1,2.1,1.5]));tubes(WE3,EE3,RY0,245.)
for i,(q,o_) in enumerate(COLY3):frames(WE3,EE3,q,2,y0=22. if i else 30.,y1=246.,oc=o_,fix=False)
for x,r,m in((1.7,.055,'zp_steel'),(1.95,.03,'zp_steel'),(-1.6,.07,'zp_beam')):
    f=sh(EE3,-2.05-x) if x>0 else sh(WE3,2.05-x);Y=np.arange(45,240,3.);B.tube(m,np.c_[f(Y),Y,[roofz(WE3,EE3,a,float(f(a)))-.34 for a in Y]],r,8)
# 9·10번선 승강장
F4=RS(WE4,EE4,-8.,218.,Z0,Z0,True,.1);bands(F4,WE4,EE4,-8.,218.,ALLH4,(112.,171.));edge(WE4,EE4,-8.,218.,.2)
OC4=lambda y:np.interp(y,[161.,170.9,180.],[2.2,1.9,1.7])
roof(WE4,EE4,RY0,218.,SB4,(92.,165.),.25);longs(WE4,EE4,46.3,218.,5,OC4);tubes(WE4,EE4,RY0,217.)
for q,o_ in COLY4:frames(WE4,EE4,q,2,y1=218.,oc=o_,fix=False,rnd=True)
for x,r,m in((1.7,.055,'zp_steel'),(1.95,.03,'zp_steel'),(-1.6,.07,'zp_beam')):
    f=sh(EE4,-2.2-x) if x>0 else sh(WE4,2.2-x);Y=np.arange(47,205,3.);B.tube(m,np.c_[f(Y),Y,[roofz(WE4,EE4,a,float(f(a)))-.34 for a in Y]],r,8)
for a,b,g in((WE5,EE5,0),):
    R=RS(a,b,0.,205.,Z0,Z0,True,.4);bands(R,a,b,0.,205.,None,None,flo='zp_floorb');edge(a,b,0.,205.,.5,False);roof(a,b,RY0,205.,None,None,.5);frames(a,b,COLY[:-3],0,y1=205.)
    for s,e in((1,a),(-1,b)):
        f=sh(e,s*.95)
        for y in np.arange(26,204,2.665):B.tube('tube',[(float(f(y)),y,Z0+3.4),(float(f(y+2.45)),y+2.45,Z0+3.4)],.018,6)
        for y in np.arange(27,204,5.33):lamp(float(f(y)),y,Z0+3.39)
# ---- 남쪽: 위층 콩코스의 밑면(z 11.0)과 어두운 끝
SLB=11.0;rib('zp_conc',WW,con(XB),-40.,22.,SLB,SLB,.5,n=(0,0,-1),uvm=1.6)
B.quad('zp_conc',(XB-.1,22.,SLB),(-60.-XB,0,0),(0,0,3.),res=.5,uvm=1.6);B.quad('zp_dark',(XB,-39.,ZB),(-60-XB,0,0),(0,0,8.4))
for y in range(-34,22,8):
    for k in((WE,EE),(WE2,EE2),(WE3,EE3),(WE4,EE4),(WE5,EE5)):
        for e,s in((k[0],2.4),(k[1],-2.4)):x=float(e(y))+s;B.box('zp_conc',(x,y,ZB if y<-8 else Z0),(.35,0),(0,.35),SLB-(ZB if y<-8 else Z0),res=.4,uvm=1.6)
for e,s in((WE,.95),(EE,-.95),(WE2,.95),(EE2,-.95),(WE3,.95),(EE3,-.95),(WE4,.95),(EE4,-.95),(WE5,.95)):
    f=sh(e,s)
    for y in np.arange(-6,21,2.665):B.tube('tube',[(float(f(y)),y,Z0+3.4),(float(f(y+2.4)),y+2.4,Z0+3.4)],.018,6);B.box('zp_white',(float(f(y+1.2)),y+1.2,Z0+3.43),(.07,0),(0,1.2),.07);lamp(float(f(y+1.2)),y+1.2,Z0+3.39)
# ---- 하늘과 먼 건물
B.quad('zp_sky',(-75,330,70),(120,0,0),(0,-360,0));B.quad('zp_sky',(-75,330,2),(120,0,0),(0,0,68));B.quad('zp_bldg',(XB,300,ZB),(0,-341,0),(0,0,30),uvm=26,sub=(20,3));B.quad('zp_sky',(XB+.1,330,ZB+29),(0,-370,0),(0,0,42))
def bld(x0,x1,y0,y1,h,u=24):B.box('zp_bldg',((x0+x1)/2,(y0+y1)/2,ZB),((x1-x0)/2,0),(0,(y1-y0)/2),h,uvm=u)
bld(-75,-64.5,300,320,34);bld(-58,-44,322,328,22,20);bld(-40,-22,318,328,40,28);bld(-18,8,312,326,28,22)
rib('zp_bldg',sh(WW,-2.5),sh(WW,-2.5),-40.,298.,Z0+WTOP-.1,48.,None,n=(1,0,0),uvm=26);rib('zp_conc',sh(WW,-2.5),WW,-40.,298.,Z0+WTOP,Z0+WTOP,None)
