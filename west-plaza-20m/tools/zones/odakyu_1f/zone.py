# 오다큐 신주쿠역 지상: 1~6번 승강장과 서쪽 지상 개찰구 안쪽
# 근거: 양쪽 벽과 승강장 폭·기둥·천장은 2016-12 사진의 각도로 계산, 선로와 계단 자리는 OSM(ODbL), 개찰구 줄은 국교성 실내지도. 바닥 높이 5.10m와 남쪽 끝은 추정. 자세한 구분은 NOTES.md
ODIR=ZDIR+'/../odakyu';sys.path.insert(0,ODIR)
from zd_line import *
LN=GF;exec(compile(open(ODIR+'/common.py').read(),'common','exec'))
Z=F1;HL,HC,HT,HS=Z+3.02,Z+3.95,Z+4.30,Z+2.98                                # 바닥, 등 달린 보, 가운데 천장, 선로 위 천장, 남쪽 낮은 천장
TS,TN,TC,TG=-89.,110.6,113.5,137.                                          # 승강장 남쪽 끝, 선로 북쪽 끝, 북쪽 콩코스 시작, 개찰구 줄
TL=8.                                                                      # 이보다 남쪽은 2층 홀 아래라 천장이 낮음
eg=lambda k:(lambda t:gedges(t)[k])
A1,B2,A2,B4,A4,B6=[eg(k) for k in range(6)]                                # 1번 서쪽, 2·3번 동·서, 4·5번 동·서, 6번 동쪽 끝선
SL_=[(B2,A1),(B4,A2),(B6,A4)]                                              # 선로 자리 셋(서쪽 선, 동쪽 선)
ISL=[(A2,B2),(A4,B4)]                                                      # 두 섬 승강장(서쪽 끝, 동쪽 끝)
WX,EX=-21.57,21.33                                                         # 북쪽 콩코스의 서쪽 벽과 동쪽 벽
HA=[scibox(GF,'S'),scibox(GF,'L')]                                         # 지하로 내려가는 계단 구멍: 2·3번, 4·5번
off=lambda f,o:(lambda t:f(t)+o);avg=lambda f,g:(lambda t:(f(t)+g(t))/2)
# ---------- 바닥
flat('zd_stone',GW,B6,TS,TC,Z);flat('zd_stone',A1,off(GE,.06),TS,TC,Z)
for (a,b),(ha,hm,hb,h0,h1) in zip(ISL,HA):
    flat('zd_stone',a,b,TS,h0,Z);flat('zd_stone',a,ha,h0,h1,Z);flat('zd_stone',hb,b,h0,h1,Z);flat('zd_stone',a,b,h1,TC,Z)
for a,b in SL_:flat('zd_stone',off(a,-.04),off(b,.04),TN+.12,TC,Z-.003)
flat('zd_stone',WX,EX,TC,TG+3.6,Z)
# ---------- 승강장 끝과 선로
for f,s in((A1,-1),(B2,1),(A2,-1),(B4,1),(A4,-1),(B6,1)):edge(f,TS,TN-6.,Z,s);cwu(f,TS,TN-6.,Z,Z+2.4);wall('bwall',f,TN-6.,TN,Z-.28,Z,'E' if s>0 else 'W',.2,(2.,2.))
TX=TS-10.
for a,b in SL_:
    c=avg(a,b);track(c,TX,TN,Z,GS/2);flat('zd_panc',off(a,-.16),off(b,.16),TX,TL,HT,.16,1.2,False,False);[wall('zd_grey',q_,TX,TS+.02,Z-.3,HT+.02,g_,.3) for q_,g_ in((off(a,-.01),'E'),(off(b,.01),'W'))];cross('blackm',float(a(TX))-.2,float(b(TX))+.2,TX,Z-1.1,HT,'N',None)
    for o in(-.16,.16):
        for x,y in br(TX,TN-1.5,10.):B.tube('zd_wire',[XP(c(t)+o,t,HT-.42) for t in np.linspace(x,y,4)],.011,5);B.tube('zd_wire',[XP(c(t)+o,t,HT-.26) for t in np.linspace(x,y,4)],.008,5)
    for t in np.arange(TS+3,TN-2,7.5):
        for o in(-.16,.16):q=LN.p(float(c(t))+o,t);B.lathe('zd_dark',*q,[(.012,HT-.26),(.012,HT-.14),(.075,HT-.13),(.085,HT-.10),(.03,HT-.05),(.03,HT)],10)
        bx('zd_wire',float(c(t))-.2,float(c(t))+.2,t-.01,t+.01,HT-.43,HT-.41,'yYz')
    # 선로 끝: 멈춤 장치와 유리 난간
    bx('zd_grey',float(c(TN))-.62,float(c(TN))+.62,TN-1.3,TN-.35,Z-1.1,Z-.12,'xXyYZ',.12);[B.lathe('steel',*LN.p(float(c(TN))+o,TN-1.45),[(.11,Z-.5),(.11,Z-.32),(.001,Z-.32)],14) for o in(-.38,.38)];panel(c,TN-1.31,'S','nosm',.3,.34,Z-.62,frm=None,th=.003)
    cross('steel',float(a(TN)),float(b(TN)),TN,Z-1.1,Z+.14,'S',.12);cross('steel',float(a(TN))-.1,float(b(TN))+.1,TN+.12,Z,Z+.14,'N',.12)
    r=.55;L=[(float(a(TN-6.))-.06,TN-6.),(float(a(TN))-.06,TN+.06-r)]+[(float(a(TN))-.06+r*(1-np.cos(q)),TN+.06-r+r*np.sin(q)) for q in np.linspace(.3,np.pi/2,5)];M=[(float(b(TN-6.))+.06,TN-6.),(float(b(TN))+.06,TN+.06-r)]+[(float(b(TN))+.06-r*(1-np.cos(q)),TN+.06-r+r*np.sin(q)) for q in np.linspace(.3,np.pi/2,5)];P=L+M[::-1]
    B.tube('steel',[XP(*q,Z+1.02) for q in P],.035,12)
    for p,q in zip(P,P[1:]):
        for s in(0,1):
            V=[XP(*p,Z+.05),XP(*q,Z+.05),XP(*q,Z+.99),XP(*p,Z+.99)];n=np.cross(V[1]-V[0],V[3]-V[0]);n/=np.linalg.norm(n);B.addfix('kglasst',V,np.tile(n*(1-2*s),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        cw(LN.p(*p),LN.p(*q),Z,Z+2.4)
    for p in P[:1]+P[1:2]+P[6:7]+P[-7:-6]+P[-2:]:B.tube('steel',[XP(*p,Z),XP(*p,Z+1.02)],.024,8)
    for x in np.linspace(float(a(TN))+.8,float(b(TN))-.8,3):B.tube('steel',[XP(x,TN+.06,Z),XP(x,TN+.06,Z+1.02)],.02,8)
    for f,o in((a,-.06),(b,.06)):[B.tube('steel',[XP(f(t)+o,t,Z),XP(f(t)+o,t,Z+1.02)],.02,8) for t in(TN-4.5,TN-3.,TN-1.8)]
    # 선로 바닥이 아래층 홀(천장 5.0m)로 내려오는 곳은 아래에서 큰 보로 보이게 감쌈
    y0,y1=78.,TN+.1;bx('zd_beam',off(a,-.25),off(b,.25),y0,y1,Z-1.16,Z-.02,'xXyYz',None)
# ---------- 천장
for a,b in SL_:flat('zd_panc',off(a,-2.60),off(b,2.60),TL,TC,HT,.16,1.2,False,False)
flat('zd_panc',GW,off(B6,-2.50),TL,TC,HT,.16,1.2,False,False);flat('zd_panc',off(A1,2.50),GE,TL,TC,HT,.16,1.2,False,False)
for a,b in ISL:
    flat('zd_panc',off(a,2.55),off(b,-2.55),TL,TC,HC,.16,1.2,False,False);wall('zd_white',off(a,2.55),TL,TC,HC,HT,'W',.2);wall('zd_white',off(b,-2.55),TL,TC,HC,HT,'E',.2);flat('zd_rib',off(a,.12),off(b,-.12),TS-2,TL,HS,.15,1.,False,False)
    for f,s in((a,1),(b,-1)):
        wall('zd_white',off(f,.12*s),TS-2,TL,HS,HT,'W' if s>0 else 'E',.2);line_lamp(off(f,1.0*s),TS+1,TL-.5,HS,.15,8,.05,1.6)
        lo,hi=sorted((.42*s,1.66*s));o0,o1=off(f,lo),off(f,hi);bx('zd_white',o0,o1,TL,TN+1.5,HL+.10,HL+.30,'xXyYZ',.2);flat('zd_mesh',o0,o1,TL,TN+1.5,HL+.10,.2,.5,False,False)       # 등이 달린 보
        for u0,u1 in((lo,lo+.07),(hi-.07,hi)):bx('zd_white',off(f,u0),off(f,u1),TL,TN+1.5,HL,HL+.10,'xXyYz',.2)
        line_lamp(off(f,1.0*s),TL+.5,TN+1.,HL+.09,.15,3,.05,1.6)
        for t in np.arange(TL+4,TN,7.5):[B.tube('zd_white',[XP(f(t)+o*s,t,HL+.3),XP(f(t)+o*s,t,HT if o<2 else HC)],.012,5) for o in(.5,1.58)]
        for o,h,r in((1.95,HL+.52,.055),(2.15,HL+.62,.035)):
            for x,y in br(TL+2,TN-1.,12.):B.tube('zd_cream',[XP(f(t)+o*s,t,h) for t in np.linspace(x,y,5)],r,8)
    cross('zd_white',float(a(TL))+.12,float(b(TL))-.12,TL,HS,HT,'N',.2)
for u0,u1 in((GW,off(B6,-.12)),(off(A1,.12),GE)):
    flat('zd_rib',u0,u1,TS-2,TL,HS,.15,1.,False,False);cross('zd_white',float(V_(u0,TL)),float(V_(u1,TL)),TL,HS,HT,'N',.2)
wall('zd_white',off(B6,-.12),TS-2,TL,HS,HT,'E',.2);wall('zd_white',off(A1,.12),TS-2,TL,HS,HT,'W',.2);line_lamp(off(B6,-1.),TS+1,TL-.5,HS,.15,8,.05,1.6);line_lamp(off(A1,1.),TS+1,TL-.5,HS,.15,8,.05,1.6)
HG=Z+3.35;TH=127.;flat('zd_panc',WX,EX,TC,TH,HT,.16,1.2,False,False);cross('zd_white',WX,EX,TC,HC,HT,'N',.2) if HC<HT else None;cross('zd_white',WX,EX,TH,HG,HT,'S',.2);flat('zd_panc',WX,EX,TH,TG+3.6,HG,.16,1.2,False,False)
for t in(129.6,132.2,134.8):flat('zd_brown',WX,EX,t-.14,t+.14,HG-.004,None,1.,False,False)
# ---------- 기둥
PT=[t for t in np.arange(107.,TS+3,-7.5)];BLUE=lambda t:t<47
ST=[dict(k=0,n0=7.5,n1=-13.5,w=1.85),dict(k=1,n0=4.0,n1=-16.6,w=1.85)]       # 2층으로 가는 계단: 섬, 북쪽 끝, 남쪽 끝, 반폭
def deco(u,t,s,inw,i,isl):
    """기둥에 붙은 것. inw는 승강장 가운데 쪽 방향(+1 동쪽)"""
    fi,fo=('E','W') if inw>0 else ('W','E');sg=1 if inw>0 else -1
    if BLUE(t):bx('zd_blue',u-s-.004,u+s+.004,t-s-.004,t+s+.004,Z+1.52,Z+1.66,'xXyY')
    elif i%2==0:
        for f,du,dt in(('S',0,-s),('N',0,s),('E',s,0),('W',-s,0)):panel(u+du,t+dt,f,'hatch',2*s,.34,Z+2.15,frm=None,th=.001)
    if t>47:                                                                # 회색 냉난방 상자
        c=u;y0,y1=(t+s,t+s+.42) if i%2 else (t-s-.42,t-s);bx('zd_metal',c-s,c+s,y0,y1,Z,Z+2.62,'xXyYZ',.12);colbox(c-s,c+s,y0,y1,Z,Z+2.4);f=1 if i%2 else -1;yy=y1 if f>0 else y0
        for z0,z1,n in((1.98,2.12,3),(.62,1.22,14)):
            for k in range(n):z=Z+z0+(z1-z0)*k/n;bx('zd_dark' if n==3 else 'zd_grey',c-s+.06,c+s-.06,min(yy,yy+f*.004),max(yy,yy+f*.004),z,z+(z1-z0)/n*.5,'Y' if f>0 else 'y')
        for z in(.40,1.95):bx('zd_grey',c-s-.003,c+s+.003,y0-.003,y1+.003,Z+z,Z+z+.012,'xXyY')
        SOLIDZ.append(np.array(rz(c-s,c+s,min(y0,t-s),max(y1,t+s)).exterior.coords))
    else:solidbox(u-s,u+s,t-s,t+s)
    if i%2==0:                                                              # 안쪽 면의 긴 의자
        x=sorted((u+sg*s,u+sg*(s+.42)));bx('zd_brown',*x,t-.62,t+.62,Z+.40,Z+.45,'xXyYzZ',.12);[bx('zd_metal',*x,t+q-.02,t+q+.02,Z,Z+.40,'xXyY') for q in(-.6,.6)];colbox(*x,t-.62,t+.62,Z,Z+1.);solidbox(*x,t-.62,t+.62);panel(u+sg*s,t,fi,('ad','a1','a3','a0')[i//2%4] if i//2%4 else 'a2',.62,.89,Z+.95)
    else:panel(u+sg*s,t,fi,('pil2','timeb','pil','mapv')[i//2%4],.62,(1.5,1.2,1.5,1.28)[i//2%4],Z+.55)
    panel(u,t+(-s if i%2 else s),'S' if i%2 else 'N',('a1','notice','a3','a0')[i%4],.6 if i%4!=1 else .5,.86 if i%4!=1 else .37,Z+.95)
    panel(u-sg*s,t,fo,'nameV',.24,.94,Z+.75,frm=None,th=.012)
for n,((a,b),(ha,hm,hb,h0,h1)) in enumerate(zip(ISL,HA)):
    for i,t in enumerate(PT):
        w=float(b(t)-a(t))
        if w<8.2:u=float(avg(a,b)(t));pillar(u,t,.42,Z,HS,'zd_colp',uvm=(1.12,1.12));panel(u-.42,t,'W','nameV',.24,.94,Z+.75,frm=None,th=.012);panel(u,t-.42,'S','timeb',.6,1.17,Z+.6);panel(u+.42,t,'E','notice',.5,.37,Z+1.3);continue
        for f,sg in((a,1),(b,-1)):
            u=float(f(t))+sg*2.1;s=.55
            if h0-1.6<t<h1+1.6 and (float(ha(t))-.75<u<float(hb(t))+.75):u=float(f(t))+sg*1.62;s=.42
            top=HS if t<TL else HT;pillar(u,t,s,Z,top,'zd_white' if BLUE(t) else 'zd_colp',uvm=(1.1,1.1),solid=False)
            if s<.5:solidbox(u-s,u+s,t-s,t+s);panel(u,t-s,'S','nameV',.24,.94,Z+.75,frm=None,th=.012)
            else:deco(u,t,s,sg,i,n)
    for t in np.arange(TN-1.5,TL+1,-7.5):                                    # 가운데 천장의 둥근 등 여섯 개씩
        for o in(-.65,.65):
            for d in(-.95,0,.95):down(off(avg(a,b),o),t+d,HC,.10,2 if d else 5)
    for t in np.arange(TS+2,TL-1,3.75):
        if any(q['k']==n and q['n1']-.6<t<q['n0']+.6 for q in ST):continue
        down(avg(a,b),t,HS,.10,5)
for t in np.arange(TN+1,TS,-2.5):
    h=HT if t>TL else HS
    for u in(off(GW,1.3),off(GE,-1.0)):down(u,t,h,.10,5 if int(round((TN+1-t)/2.5))%2==0 else 2)
# ---------- 구멍 둘레의 난간과 표지
for (a,b),(ha,hm,hb,h0,h1),k in zip(ISL,HA,'SL'):
    top=Z+.95;wall('zd_pan',ha,h0,h1,Z,top,'W',.12,(1.8,1.8));wall('zd_pan',hb,h0,h1,Z,top,'E',.12,(1.8,1.8));m0,m1=float(hm(h0)),float(hm(h1))
    cross('zd_pan',m0-.12,float(hb(h0)),h0,Z,top,'S',.12,(1.8,1.8));cross('zd_pan',float(ha(h1)),m1+.12,h1,Z,top,'N',.12,(1.8,1.8));cross('zd_pan',float(ha(h0)),float(ha(h0))+.14,h0,Z,top,'S',.12);cross('zd_pan',float(hb(h1))-.14,float(hb(h1)),h1,Z,top,'N',.12)
    cwu(ha,h0,h1,Z,Z+2.4);cwu(hb,h0,h1,Z,Z+2.4);cwt(m0-.12,float(hb(h0)),h0,Z,Z+2.4);cwt(float(ha(h1)),m1+.12,h1,Z,Z+2.4);SOLIDZ.append(soft(rz(ha,hb,h0,h1)))
    x0,x1=m0-1.16,m1+1.16;tac(x0-.9,x0+.9,h0-.75,h0-.15,Z);tac(x1-.9,x1+.9,h1+.15,h1+.75,Z)
    for x,t,f,o in((x0,h0-.1,'S','N'),(x1,h1+.1,'N','S')):hang(x,t,'stairs',2.0,.455,Z+2.4,HC,f+o,k2='west');hang(x,t,'d89',2.0,.28,Z+2.08,Z+2.4,f+o,rods=False)
    for t in(h0+2.5,(h0+h1)/2,h1-2.5):lamp(hm,t,Z-2.7,2)                       # 아래층에서 올라오는 빛
# ---------- 6번 승강장의 지하 계단(아래는 셔터로 막음)
t0,t1=66.,79.;hw=off(GW,1.72);g0,g1=float(t1-1.5),6                      # 아래는 이미 만든 지하 1층(천장 3.9m 아래)이라 여섯 단만 내려감
def recess():
    """북쪽 끝에서 남쪽으로 내려가는 계단. 계단참의 셔터에서 끝남"""
    zt=lambda t:Z-np.clip((g0-t)/.3,0,g1)*RI
    for i in range(g1):
        t=g0-i*.3;cross('zd_step',float(GW(t)),float(hw(t)),t,Z-(i+1)*RI,Z-i*RI,'S',.12,(1.2,1.2));flat('zd_step',GW,hw,t-.3,t,Z-(i+1)*RI,.12,1.2,False);flat('zd_nose',GW,hw,t-.045 if i else t,t if i else t+.045,Z-i*RI+.003,None,1.,False)
    te=g0-g1*.3;zb=Z-g1*RI;flat('zd_step',GW,hw,te-1.4,te,zb,.12,1.2,False);cross('shutterw',float(GW(te-1.4)),float(hw(te-1.4)),te-1.4,zb,Z,'N',.12,(1.9,1.9));wall('zd_green',GW,te-1.4,g0+.05,zb,Z+.6,'E',.12,(1.6,1.6));wall('zd_green',hw,te-1.4,g0,zb,Z,'W',.12,(1.6,1.6))
    bx('zd_pan',hw,off(hw,.16),te-1.5,g0,Z,Z+.95,'xXyY',.12,(1.8,1.8));bx('zd_step',off(hw,-.02),off(hw,.18),te-1.52,g0+.02,Z+.95,Z+.99,'xXyYZ',.12,(1.2,1.2));bx('zd_pan',GW,off(hw,.16),te-1.56,te-1.4,Z,Z+.95,'xXyYZ',.12,(1.8,1.8))
    for h_ in(.85,.62):rail([XP(GW(t)+.07,t,float(zt(t))+h_) for t in(g0+.3,g0,te,te-1.2)],wall_=-LN.E(te))
    colbox(GW,off(hw,.16),te-1.56,g0,Z,Z+2.4);solidbox(off(GW,-.05),off(hw,.16),te-1.56,g0);m=float(avg(GW,hw)(g0));q=LN.E(g0);PP.place(B,'cone_bar',*LN.p(m,g0+.3),PP.facing(-q[1],q[0]),Z,False);tac(m-.7,m+.7,g0+.55,g0+1.15,Z);return te-1.56
RE=recess();RT=g0
# ---------- 양쪽 벽
wall('zd_pan',GW,TS-2,TL,Z,HS,'E',.12,(1.8,1.8));wall('zd_pan',GW,TL,TC,Z,HT,'E',.12,(1.8,1.8));cwu(GW,TS-2,TC,Z,Z+2.4);cwu(GE,TS-2,TC,Z,Z+2.4)
for i,t in enumerate(np.arange(107.,TS+6,-9.)):
    h=2.35 if t>TL else 1.95;hh=.92 if t>TL else .78;bx('steel',GW,off(GW,.10),t-4.45,t+4.45,Z+h-.10,Z+h-.03,'xXyYzZ');bx('steel',GW,off(GW,.10),t-4.45,t+4.45,Z+h+hh+.05,Z+h+hh+.11,'xXyYzZ')
    for o,k in((-3.,i),(0.,i+1),(3.,i+2)):
        k%=5;panel(GW,t+o,'E',('b0','b1','b2','b3','lcd')[k],hh*(2.04 if k<4 else 1.87),hh,Z+h,lit=k!=1,th=.06)
    if not RE-3<t<RT+3:panel(GW,t+2.,'E','wide',2.6,.546,Z+1.35,th=.015);panel(GW,t-1.6,'E',('timeb','map','pil','notice')[i%4],(.62,.8,.6,.6)[i%4],(1.21,.775,1.56,.45)[i%4],Z+(.75 if i%4!=3 else 1.3),th=.02);panel(GW,t-3.4,'E','nameV',.26,1.02,Z+.9,th=.012,frm=None)
MODL,SPAN=7.1,[(i,103.-i*7.1) for i in range(20)];PL=lambda t:59<t<77 or t<-32       # 창이 없는 곳
from shapely.affinity import scale as _sc,translate as _tr
rd=lambda P,r=.22:Polygon(P).buffer(-r,join_style=2).buffer(r,quad_segs=5)
WLO,WUP=rd([(-2.15,.48),(2.15,.48),(0,2.42)]),rd([(-2.05,4.02),(2.05,4.02),(0,3.02)],.18);WR=rd([(.72,2.72),(2.05,4.0),(2.82,4.0),(2.82,1.28),(2.12,1.28)])
def lattice(tc):
    """엑스 자 벽돌벽 한 칸(7.1m): 둥근 창 넷과 주황색 창틀"""
    W_=MODL/2;wl=_sc(WR,-1,1,origin=(0,0));frm=[Polygon([(2.02,4.14),(W_,4.14),(W_,1.12),(2.02,1.12),(.50,2.72)]),None];frm[1]=_sc(frm[0],-1,1,origin=(0,0));HH=HT-Z
    ch=B.chart(*(lambda s,h:(np.concatenate([LN.p(GE(tc+s),tc+s),h[...,None]],-1)+np.r_[-LN.E(tc),0]*.006,np.broadcast_to(np.r_[-LN.E(tc),0],(*s.shape,3))))(*np.meshgrid(np.linspace(-W_,W_,60),np.linspace(Z+.01,HT-.01,36))))
    def put_(mat,g,o,uv):
        for p in polys(g):
            v,f=tri(orient(p));t=tc+v[:,0];V=np.concatenate([LN.p(GE(t)-o,t),(Z+v[:,1])[:,None]],-1);B.addfix(mat,V,np.tile(np.r_[-LN.E(tc),0],(len(V),1)),uv(v,t),f,B.cuv(ch,(v[:,0]+W_)/(2*W_),v[:,1]/HH))
    holes=unary_union([WLO,WUP,WR,wl]);fr_=unary_union(frm);buv=lambda v,t:np.c_[-t/2.4,-v[:,1]/2.4]
    put_('zd_brickw',box(-W_,0,W_,HH).difference(holes).difference(fr_),0.,buv);put_('zd_orn',fr_.difference(holes),.03,lambda v,t:np.c_[np.zeros(len(v))+.5,-v[:,1]/3.0*.72])
    for g in frm:                                                           # 주황 판은 벽보다 3cm 나옴
        c=np.array(orient(g).exterior.coords)
        for p,q in zip(c,c[1:]):
            V=[np.r_[LN.p(GE(tc+x)+o,tc+x),Z+z] for (x,z),o in((p,-.03),(p,.01),(q,.01),(q,-.03))];n=np.cross(V[1]-V[0],V[3]-V[0]);k=np.array(g.centroid.coords[0]);d=np.r_[LN.p(GE(tc+k[0]),tc+k[0]),Z+k[1]]-V[0];n/=np.linalg.norm(n);n=n if n@d<0 else -n;B.addfix('zd_org',V,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    for g in(WLO,WUP,WR,wl):
        put_('zd_win',g.buffer(.02),-.14,lambda v,t:np.zeros((len(v),2)));m='zd_org' if g in(WR,wl) else 'zd_dark';c=np.array(g.exterior.coords)
        for p,q in zip(c,c[1:]):
            V=[np.r_[LN.p(GE(tc+x)+o,tc+x),Z+z] for (x,z),o in((p,-.03),(q,-.03),(q,.14),(p,.14))];n=np.cross(V[1]-V[0],V[3]-V[0]);k=np.array(g.centroid.coords[0]);d=np.r_[LN.p(GE(tc+k[0]),tc+k[0]),Z+k[1]]-V[0]
            n=n/max(np.linalg.norm(n),1e-9);n=n if n@d>0 else -n;B.addfix(m,V,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        x0,z0,x1,z1=g.bounds;xs=[(x0+x1)/2] if g is not WUP else [0.]
        for x in xs:
            k=g.intersection(LineString([(x,-1),(x,6)])).bounds;bx('zd_dark',off(GE,.10),off(GE,.13),tc+x-.02,tc+x+.02,Z+k[1],Z+k[3],'xyY')
LT=[t for _,t in SPAN if t+3.6<TC and not PL(t) and t-3.55>TL]
for t in LT:lattice(t)
k=[TS-2]+sorted(sum([[t-MODL/2,t+MODL/2] for t in LT],[]))+[TC]
for a,b in zip(k[::2],k[1::2]):
    if b-a>.02:
        for x,y,h in((a,min(b,TL),HS),(max(a,TL),b,HT)):
            if y-x>.02:wall('zd_brickw',GE,x,y,Z,h,'W',.13,(2.4,2.4))
for t in np.arange(-6.,TS+4,-12.):
    bx('zd_win',off(GE,-.03),GE,t-3.,t+3.,Z+1.0,Z+2.3,'xyYzZ',.2);[bx('zd_org',off(GE,-.045),off(GE,-.03),t+o-.04,t+o+.04,Z+1.,Z+2.3,'xyY') for o in(-3.,-1.,1.,3.)];bx('zd_org',off(GE,-.045),off(GE,-.03),t-3.04,t+3.04,Z+.95,Z+1.02,'xyYzZ');bx('zd_org',off(GE,-.045),off(GE,-.03),t-3.04,t+3.04,Z+2.28,Z+2.35,'xyYzZ')
bx('zd_grey',off(GE,-.03),GE,67.,68.8,Z,Z+2.1,'xyYZ',.12);panel(off(GE,-.03),67.9,'W','fdoor',.6,.17,Z+1.5,frm=None,th=.003);panel(GE,71.5,'W','timeb',.62,1.21,Z+.8);panel(GE,64.,'W','nameH',1.6,.42,Z+1.5,lit=True)
for t in(-14.5,-40.,-66.):panel(GE,t,'W','nameH',1.5,.40,Z+1.5,lit=True)
# ---------- 4·5번 승강장 문
for f,s in((B4,1),(A4,-1)):
    X='X' if s>0 else 'x';q=lambda a,b:(lambda t:f(t)-s*a,lambda t:f(t)-s*b) if s<0 else (lambda t:f(t)-s*b,lambda t:f(t)-s*a)
    for i in range(38):
        t=TN-9.-i*5.0;a,b=t-1.45,t+1.45
        if a<TS+1:break
        u0,u1=q(.12,.40);bx('zd_psd',u0,u1,a,b,Z,Z+1.30,'xXyYZ',.13);bx('zd_psd',*q(.10,.42),a-.01,b+.01,Z+1.30,Z+1.34,'xXyYzZ');SOLIDZ.append(np.array(rz(*q(.0,.40),a,b).exterior.coords));colbox(u0,u1,a,b,Z,Z+1.3)
        for y in(a,b):bx('zd_navy',*q(.17,.21),y-.012,y+.012,Z+.05,Z+1.28,'xXyY');bx('zd_navy',*q(.30,.34),y-.012,y+.012,Z+.05,Z+1.28,'xXyY')
        inn='W' if s>0 else 'E';panel(off(f,-s*.40),t-.75,inn,'psd',.42,.15,Z+1.02,frm=None,th=.002);[bx(m_,*q(.10,.12),y-.05,y+.05,Z+.02+j*.21,Z+.23+j*.21,X) for y in(a+.05,b-.05) for j in range(6) for m_ in(('yellowm','blackm')[j%2],)]
        for k in range(4):                                                    # 줄 서는 자리 표시
            for d,m in((-.42,'zd_red'),(.42,'zd_blue')):y=t+2.5+d;flat(m,*q(1.3+k*.45,1.55+k*.45),y-.05,y+.05,Z+.004,None,1.,False)
# ---------- 2층으로 가는 계단(위는 셔터로 막음)
UPH=6.5                                                                     # 2층까지의 높이(11.60m, JR 남쪽 출구 스레드가 점군에서 계산한 값에 맞춤)
def vee(a,b,n0,n1,hw_):
    """양쪽에서 올라 가운데에서 만나는 계단"""
    m=avg(a,b);L_,R_=off(m,-hw_),off(m,hw_);tm=(n0+n1)/2;N=38;r=UPH/N;d=(n0-n1)/2-.6;tr=d/N;ZT=Z+UPH+2.7;W=.16
    for s,t0 in((-1,n0),(1,n1)):
        f,g=('N','S') if s<0 else ('S','N');hs=lambda t:Z+np.clip((t-t0)*s/tr,0,N)*r
        for i in range(N):
            t=t0+s*i*tr;cross('zd_step',float(L_(t))+W,float(R_(t))-W,t,Z+i*r,Z+(i+1)*r,f,.13,(1.2,1.2));y=sorted((t,t+s*tr));flat('zd_step',off(L_,W),off(R_,-W),*y,Z+(i+1)*r,.13,1.2,False);y=sorted((t,t+s*.04));flat('zd_nose',off(L_,W),off(R_,-W),*y,Z+(i+1)*r+.003,None,1.,False)
        y=t0+s*d;cross('shutterw',float(L_(y)),float(R_(y)),y+s*.4,Z+UPH,ZT,f,.15,(1.9,1.9));flat('zd_step',L_,R_,*sorted((y,y+s*.4)),Z+UPH,.13,1.2,False)
        K=[t0]+[t0+s*d*k/6 for k in range(1,7)]+[y+s*.4]
        for U,sg in((L_,1),(R_,-1)):
            for p,q in zip(K,K[1:]):
                o=sorted((p,q));zz=[float(hs(t)) for t in o]
                P=[(o[0],zz[0]),(o[1],zz[1]),(o[1],max(zz[1]+.95,Z+0)),(o[0],zz[0]+.95)]                  # 안쪽 면(난간)
                for uo,face,Q in((sg*W,'E' if sg>0 else 'W',P),(0.,'W' if sg>0 else 'E',[(o[0],Z),(o[1],Z),(o[1],min(zz[1]+.95,HS)),(o[0],min(zz[0]+.95,HS))])):
                    Q=Q if face=='E' else [Q[1],Q[0],Q[3],Q[2]];P4('zd_white',[XP(float(U(t))+uo,t,z) for t,z in Q],.13)
                Q=[(0,o[0],zz[0]),(sg*W,o[0],zz[0]),(sg*W,o[1],zz[1]),(0,o[1],zz[1])];Q=Q if sg>0 else Q[::-1];P4('zd_step',[XP(float(U(t))+u,t,z+.95) for u,t,z in Q],.13,(1.2,1.2))
                Q=[(o[0],max(zz[0]+.9,HS)),(o[1],max(zz[1]+.9,HS)),(o[1],ZT),(o[0],ZT)];Q=Q if sg>0 else [Q[1],Q[0],Q[3],Q[2]];P4('zd_cream',[XP(float(U(t)),t,z) for t,z in Q],.16)
            cross('zd_white',*sorted((float(U(t0)),float(U(t0))+sg*W)),t0,Z,Z+.95,f,.12)
            for h_ in(.80,.58):rail([XP(float(U(t))+sg*(W+.07),t,float(hs(t))+h_) for t in(t0-s*.3,t0,y,y+s*.3)],wall_=LN.E(t0)*-sg)
        cross('zd_cream',float(L_(t0)),float(R_(t0)),t0,HS,ZT,g,.16);cwt(float(L_(t0)),float(R_(t0)),t0,Z,Z+2.4);e=LN.E(t0);PP.place(B,'cone_bar',*LN.p(float(m(t0)),t0-s*.4),PP.facing(*(np.array([-e[1],e[0]])*-s)),Z,False);tac(off(m,-1.5),off(m,1.5),*sorted((t0-s*.75,t0-s*1.35)),Z);hang(m,t0-s*.1,'south',1.9,.40,Z+2.45,HS if t0<TL else HC,f+g)
    flat('zd_rib',L_,R_,n1,n0,ZT,.16,1.,False,False)
    for t in np.arange(n1+1.5,n0,2.4):fx=float(m(t));bx('tube',fx-.6,fx+.6,t-.05,t+.05,ZT-.06,ZT,'xXyYz');lamp(m,t,ZT-.1,3)
    cwu(L_,n1,n0,Z,Z+2.4);cwu(R_,n1,n0,Z,Z+2.4);SOLIDZ.append(np.array(rz(L_,R_,n1,n0).exterior.coords))
for q in ST:vee(*ISL[q['k']],q['n0'],q['n1'],q['w'])
# ---------- 승강장 위의 방: 매점, 특급권 매표소, 엘리베이터
def room(a,b,t0,t1,hw_,h,mat,sign,sh,base=None):
    m=avg(a,b);u0,u1=off(m,-hw_),off(m,hw_);bx(mat,u0,u1,t0,t1,Z,Z+h,'xXyYZ',.12,(2.4,2.4));colbox(u0,u1,t0,t1,Z,Z+2.4);SOLIDZ.append(np.array(rz(u0,u1,t0,t1).exterior.coords))
    for f,u in(('W',u0),('E',u1)):n=max(1,int((t1-t0)/(sh*6.5)));[panel(u,t0+(t1-t0)*(i+.5)/n,f,sign,(t1-t0)/n-.08,sh,Z+h-sh,lit=True,frm='trim',th=.05) for i in range(n)]
    for f,t in(('S',t0),('N',t1)):panel(m,t,f,sign,2*hw_-.1,sh,Z+h-sh,lit=True,frm='trim',th=.05)
    return m,u0,u1
a,b=ISL[0];m,u0,u1=room(a,b,25.,33.,1.75,2.55,'brick','kiosk',.40)
for f,u in(('W',u0),('E',u1)):
    s=-1 if f=='W' else 1;bx('zd_glow',*((off(u,-.004),u) if s<0 else (u,off(u,.004))),26.,30.6,Z+1.02,Z+2.08,'x' if s<0 else 'X');bx('zd_wood',*((off(u,-.32),u) if s<0 else (u,off(u,.32))),25.9,30.7,Z+.94,Z+1.0,'xXyYzZ');colbox(*((off(u,-.32),u) if s<0 else (u,off(u,.32))),25.9,30.7,Z,Z+1.);solidbox(*((off(u,-.32),u) if s<0 else (u,off(u,.32))),25.9,30.7)
    for k in range(4):panel(u,26.6+k*1.15,f,('menu','a0','a3','menu')[k],.9 if k%3==0 else .6,.54 if k%3==0 else .86,Z+1.12,lit=True,frm='zd_brown',th=.02)
    put('vending_white',off(u,s*.4),32.2,f,Z);solidbox(*((off(u,-.8),u) if s<0 else (u,off(u,.8))),31.65,32.75)
a,b=ISL[0];m,u0,u1=room(a,b,40.5,49.,1.75,2.55,'zd_cream','wait',.36)
for f,u in(('W',u0),('E',u1)):
    s=-1 if f=='W' else 1;w=lambda x,y:((off(u,-y),off(u,-x)) if s<0 else (off(u,x),off(u,y)));bx('zd_brown',*w(0,.02),40.5,49.,Z,Z+.85,'xXyYZ',.12);bx('zd_win',*w(0,.012),44.2,48.7,Z+.95,Z+2.05,'xX',.2);bx('zd_brown',*w(0,.30),41.,43.8,Z+.80,Z+.86,'xXyYzZ',.12);colbox(*w(0,.30),41.,43.8,Z,Z+1.);solidbox(*w(0,.30),41.,43.8)
    for k in range(2):put('odq_ticket_pink',off(u,s*.012),41.8+k*1.2,f,Z,False)
    for t in(44.2,45.7,47.2,48.7):bx('zd_brown',*w(0,.03),t-.03,t+.03,Z+.85,Z+2.15,'xXyY')
a,b=ISL[1];m=avg(a,b);t0,t1=31.,33.6;bx('zd_win',off(m,-1.15),off(m,1.15),t0,t1,Z,Z+2.9,'xXyY',.15);bx('zd_white',off(m,-1.15),off(m,1.15),t0,t1,Z+2.9,HC,'xXyY',.15);colbox(off(m,-1.2),off(m,1.2),t0-.05,t1+.05,Z,Z+2.4);SOLIDZ.append(np.array(rz(off(m,-1.2),off(m,1.2),t0-.05,t1+.05).exterior.coords))
for u in(-1.15,1.15):
    for t in(t0,t1):bx('yellowm',off(m,u-.10),off(m,u+.10),t-.10,t+.10,Z,Z+2.35,'xXyYZ',.12)
for t,f in((t0,'S'),(t1,'N')):e=(t-.02,t) if f=='S' else (t,t+.02);bx('msteel',off(m,-.5),off(m,.5),*e,Z,Z+2.1,'xXyYZ',.12);bx('mbase',off(m,-.004),off(m,.004),e[0]-.002,e[1]+.002,Z,Z+2.1,'yY');panel(m,t,f,'west',1.6,.22,Z+2.3,lit=True)
c=LN.p(float(m(26.)),26.);B.lathe('zd_white',*c,[(.36,Z+.2),(.36,HC)],40,res=.1);B.lathe('zd_metal',*c,[(.41,Z),(.41,Z+.2),(.36,Z+.2)],40,res=.1);KCOLS.append((*c,.41,Z));n=14;P=[c+.4*np.array([np.cos(q),np.sin(q)]) for q in np.linspace(0,2*np.pi,n+1)];[cw(p,q,Z,Z+2.4) for p,q in zip(P,P[1:])]
# ---------- 매단 안내
for t in(101.,62.,16.,-24.,-48.):
    h=Z+2.38;top=HC if t>TL else HS;h=h if t>TL else Z+2.30
    for (a,b),(k1,k2) in zip(ISL,(('n3','n2'),('n5','n4'))):hang(off(a,1.0) if float(b(t)-a(t))<8.2 else off(a,3.7),t,k1,1.7,.24,h,top,'SN');hang(off(b,-1.0) if float(b(t)-a(t))<8.2 else off(b,-3.7),t,k2,1.7,.24,h,top,'SN')
    hang(off(B6,-1.3),t,'n6',1.4,.20,h,HT if t>TL else HS,'SN');hang(off(A1,1.3),t,'n1',1.4,.20,h,HT if t>TL else HS,'SN')
for t in(95.,56.):
    a,b=ISL[0];m=avg(a,b);F=1.
    hang(m,t,'lcd',1.7,.62,Z+2.45,HC,'SN',tk=.16);hang(off(m,1.2),t,'clock',.5,.5,Z+2.5,HC,'SN',rods=False,tk=.15)
    a,b=ISL[1];m=avg(a,b);hang(m,t,'route',2.6,.635,Z+2.42,HC,'SN',tk=.16)
for t in(88.5,38.,12.,-30.,-56.,-76.):
    for a,b in ISL:hang(avg(a,b),t,'ledg' if t>0 else 'led',1.2,.31,Z+(2.5 if t>TL else 2.35),HC if t>TL else HS,'SN',lit=True)
for t in(105.,37.,-26.,-70.):
    for a,b in ISL:hang(avg(a,b),t,'west1',2.4,.335,Z+(2.55 if t>TL else 2.35),HC if t>TL else HS,'S')
for t in(82.,40.,2.,-44.):hang(off(GW,2.2),t,'west1',2.0,.28,Z+(2.75 if t>TL else 2.35),HT if t>TL else HS,'S')
for (a,b) in ISL:
    for t in(98.,60.,20.):
        put('exit_sign',avg(a,b),t-3.,'S',HC-.9);B.tube('mbase',[XP(float(avg(a,b)(t-3.)),t-3.,HC-.9),XP(float(avg(a,b)(t-3.)),t-3.,HC)],.012,6);put('smoke',avg(a,b),t+3.,'S',HC);put('diffuser',avg(a,b),t+1.2,'S',HC)
    for t in(88.2,-30.,-60.):put('bins_2' if t>0 else 'info_stand',off(avg(a,b),2.2 if t>0 else 0),t,'S',Z)
for t in(100.,30.,-34.):put('hydrant',GW,t+4.4,'E',Z) if t!=30. else None;put('extinguisher',GE,t-1.7,'W',Z) if t<TL else None
# ---------- 북쪽 콩코스: 벽, 가게, 매표기, 개찰구
TW=135.4;GX0,GX1=-8.2,10.9
wall('zd_pan',WX,TC,TW,Z,HT,'E',.12,(1.8,1.8));cwu(WX,TC,TW,Z,Z+2.4);cross('zd_pan',WX,GX0-.4,TW,Z,HG,'S',.12,(1.8,1.8));cwt(WX,GX0-.4,TW,Z,Z+2.4)
s0,s1=114.6,128.6;SX=WX+1.9;bx('zd_cream',WX,SX,s0,s1,Z,Z+2.45,'xXyYZ',.12);colbox(WX,SX,s0,s1,Z,Z+2.4);solidbox(WX-.05,SX,s0,s1);bx('brick',SX,SX+.02,s0,s0+3.,Z,Z+1.3,'Xy',.12,(2.,2.));bx('zd_glow',SX,SX+.01,s0+.4,s0+2.7,Z+1.35,Z+2.3,'X')
wall('shutterw',SX+.012,s0+3.2,s1-.2,Z,Z+2.35,'E',.12,(1.9,1.9));bx('yellowm',WX,SX+.25,s0-.05,s1+.05,Z+2.66,Z+3.05,'xXyYzZ',.15);bx('green',WX,SX+.32,s0-.1,s1+.1,Z+2.45,Z+2.66,'xXyYzZ',.15)
for i in range(3):panel(SX+.32,s0+2.4+i*4.6,'E','shop',4.2,.48,Z+2.50,lit=True,frm=None,th=.02)
put('vending_white',SX+.42,s0+3.9,'E',Z);put('vending_red',SX+.42,s0+5.1,'E',Z);panel(SX+.02,s0+1.5,'E','a3',.7,1.,Z+.25,frm=None,th=.003);panel(WX,132.,'E','fare',3.6,1.05,Z+1.35,lit=True)
for k in range(6):put(('odq_ticket_blue','odq_ticket_white','odq_ticket_pink')[k%3],-18.6+k*1.05,TW-.012,'S',Z)
panel(-16.,TW,'S','ticket',2.6,.55,Z+2.2,lit=True);panel(-11.4,TW,'S','fare',1.9,.57,Z+1.35,lit=True);panel(-9.4,TW,'S','mapv',.6,1.24,Z+.8,lit=True)
# 개찰구 줄: 유리 기둥 셋, 주황 줄과 파란 줄
for u in(GX0,2.2,GX1):bx('zd_gbox',u-.42,u+.42,TG-.42,TG+.42,Z+.16,HG,'xXyY',.12);bx('zd_base',u-.45,u+.45,TG-.45,TG+.45,Z,Z+.16,'xXyYZ',.12);colbox(u-.42,u+.42,TG-.42,TG+.42,Z,Z+2.4);solidbox(u-.42,u+.42,TG-.42,TG+.42);panel(u,TG-.42,'S','a1' if u<0 else 'a2' if u<5 else 'a3',.55,.8,Z+1.05,th=.012);panel(u,TG+.42,'N','a0',.55,.8,Z+1.05,th=.012)
for u0,u1,m,k in((GX0+.75,1.55,'zdg_o','west1'),(2.95,6.9,'zdg_b2','west1')):
    X=np.arange(u0,u1,.8)
    for i,x in enumerate(X):
        nm=m+('_end' if i==len(X)-1 else '');base='odq_gate'+('_end' if i==len(X)-1 else '')
        if m=='zdg_b2':PP._C[nm]={q.replace('prop_salmon','bluem'):v for q,v in PP.load(base).items()};put(nm,x,TG,'S',Z)
        else:put(base,x,TG,'S',Z)
    c=(u0+u1)/2;bx('zd_white',u0-.4,u1+.4,TG-.16,TG+.16,Z+2.35,HG,'xXyYz',.14)
    for f,t in(('S',TG-.16),('N',TG+.16)):panel(c,t,f,k,min(u1-u0+.3,5.4),min(u1-u0+.3,5.4)*.14,Z+2.42,lit=True,frm=None,th=.01)
OX=7.3;bx('zd_woodp',OX,GX1-.42,TG-.6,TG+3.6,Z,Z+1.05,'xXyY',.12,(1.,1.));bx('zd_step',OX-.05,GX1-.42,TG-.66,TG+3.6,Z+1.05,Z+1.1,'xXyYzZ',.12,(1.2,1.2));bx('zd_woodp',OX+1.1,GX1-.42,TG+.9,TG+3.6,Z+1.1,HG,'xy',.12,(1.,1.));colbox(OX,GX1,TG-.6,TG+3.6,Z,Z+2.4);solidbox(OX,GX1+.1,TG-.6,TG+3.6);panel(8.6,TG-.6,'S','lost',.8,.6,Z+.25,frm=None,th=.004);lamp(9.2,TG+.2,HG-.05,5)
TE=TG+3.5;cross('shutterw',GX1,EX,TE,Z,HG,'S',.13,(1.9,1.9));cwt(GX1,EX,TE,Z,Z+2.4);wall('zd_pan',GX0-.4,TW,TE,Z,HG,'E',.12,(1.8,1.8));cwu(GX0-.4,TW,TE,Z,Z+2.4);
for u in():panel(u,TE,'S',('a0','ad_long','a2')[int(u>-4)+int(u>0)],(.8,2.6,.8)[int(u>-4)+int(u>0)],(1.15,.42,1.15)[int(u>-4)+int(u>0)],Z+1.,lit=True)
for t in np.arange(TC+1.4,TH,2.6):
    for u in np.arange(-18.,12.,3.):down(u,t,HT,.10,5)
for t in np.arange(TH+1.3,TE,2.6):
    for u in np.arange(-18.,12.,3.):
        if not(t>TW-.4 and u<GX0):down(u,t,HG,.10,5)
for u,t in((-9.6,121.5),(1.,121.5),(9.8,121.5),(-9.6,130.),(1.,130.)):
    pillar(u,t,.55,Z,HT if t<TH else HG,'zd_colp',uvm=(1.1,1.1));[panel(u+du,t+dt,f,k,.62,1.5,Z+.5) for f,du,dt,k in(('S',0,-.55,'pil'),('N',0,.55,'pil2'),('E',.55,0,'mapv'),('W',-.55,0,'timeb'))]
hang(-4.,117.,'west1',3.4,.475,Z+2.6,HT,'SN',k2='d45');hang(-13.5,126.,'ticket',2.2,.47,Z+2.55,HT,'S');hang(5.4,117.,'d23',2.8,.39,Z+2.6,HT,'NS',k2='west1');hang(-4.4,TN+2.3,'route',3.4,.83,Z+2.6,HT,'NS',k2='lcd',tk=.2)
# ---------- 북동쪽의 주황색 찻집
CX0,CX1,C0_,C1_=12.8,EX,115.2,TE;ZC=Z+2.9;wall('zd_org',EX,TC,C1_,Z,HT,'W',.13);cwu(EX,TC,C1_,Z,Z+2.4)
SOLIDZ.append(np.array(rz(CX0,EX+.05,C0_,C1_+.05).exterior.coords))
for u0,u1,t0,t1 in((CX0,EX,C0_,C0_+.55),(CX0,CX0+.55,C0_+.55,TG-1.)):bx('zd_org',u0,u1,t0,t1,Z+.08,Z+1.0,'xXyY',.12);bx('zd_grey',u0+.02,u1,t0+.02,t1,Z,Z+.08,'xy');bx('zd_white',u0-.03,u1,t0-.03,t1+.03,Z+1.0,Z+1.05,'xXyYzZ',.12);colbox(u0,u1,t0,t1,Z,Z+2.4)
cross('kglasst',CX0+.1,EX,C0_+.12,Z+1.05,Z+1.5,'S',None);wall('kglasst',CX0+.12,C0_+.12,TG-1.,Z+1.05,Z+1.5,'W',None)
cross('zd_org',CX0,EX,C1_-.06,Z,HG,'S',.13);bx('zd_org',CX0,CX0+.9,TG-1.,C1_,Z,HG,'xXyY',.13);colbox(CX0,CX0+.9,TG-1.,C1_,Z,Z+2.4);flat('zd_white',CX0-.4,EX,C0_-.4,TH,ZC,.16,1.,False,False);bx('zd_grey',CX0-.4,EX,C0_-.4,TH,ZC,ZC+.55,'xXyY',.2);flat('zd_white',CX0,EX,TH,C1_,ZC,.16,1.,False,False);cross('zd_org',CX0,EX,TH,ZC,HG,'S',.2)
flat('zd_floorc',CX0+.55,EX,C0_+.55,C1_,Z+.004,.12,1.2,False)
for x in np.arange(18.4,EX-.1,.24):bx('zd_white',x,x+.09,C1_-.34,C1_-.14,Z,Z+2.5,'xXyYZ')
r_=np.random.default_rng(3)
for u,t in((14.9,119.),(17.4,118.6),(19.8,119.2),(15.2,122.6),(17.8,122.2),(20.,123.),(15.,126.6),(17.6,127.),(20.,126.4),(15.6,131.),(18.6,131.4)):
    c=LN.p(u,t);B.lathe('zd_white',*c,[(.001,Z+.74),(.34,Z+.74),(.34,Z+.71),(.03,Z+.71),(.03,Z+.03),(.2,Z+.02),(.2,Z)][::-1],20)
    for q in range(2 if r_.random()<.4 else 3):
        a=r_.uniform(0,.7)+q*2.1;d=np.array([np.cos(a),np.sin(a)]);F=PR.Fr(B,c+d*.55,d,Z);mt='zd_org' if r_.random()<.5 else 'zd_white';F.box(mt,-.2,.2,-.2,.2,.43,.46,'xXyYzZ');F.box(mt,-.2,.2,-.22,-.19,.46,.82,'xXyYzZ');[F.tube('steel',[(x,y,0),(x*.85,y*.85,.43)],.009,5) for x in(-.18,.18) for y in(-.18,.18)]
for t in np.arange(C0_+1.5,C1_,2.6):
    for u in np.arange(14.2,EX-.5,2.4):down(u,t,ZC,.09,5)
panel(EX,118.8,'W','cafe',3.0,.86,Z+2.0,frm=None,th=.004) if ZC>Z+2.86 else None;panel(16.4,C0_,'S','menu',.9,.54,Z+.3,frm=None,th=.004);panel(19.,C0_,'S','cafe',1.6,.457,Z+.36,frm=None,th=.004);panel(CX0,121.,'W','menu',.9,.54,Z+.3,frm=None,th=.004);panel(CX0,126.,'W','cafe',1.6,.457,Z+.36,frm=None,th=.004);panel(17.,C1_-.06,'S','menu',1.6,.96,Z+1.5,lit=True)
bx('steel',CX0+1.,CX0+3.2,C0_+.6,C0_+1.1,Z+1.05,Z+1.4,'xXyYZ',.12);put('flyer_stand',9.6,C0_+6.98,'N',Z)
# ---------- 점자블록
def line(P,h=Z):
    for p,q in zip(P,P[1:]):tacw(p,q,h)
line([(-3.6,TN+1.8),(-3.6,134.9)]);line([(8.6,TN+1.8),(-3.2,TN+1.8)]);line([(-4.,TN+1.8),(-17.,TN+1.8)]);line([(-3.2,132.6),(4.9,132.6)]);line([(4.9,132.9),(4.9,134.9)]);line([(-4.,132.6),(-13.,132.6)]);line([(-13.,132.9),(-13.,134.4)])
for (a,b),(ha,hm,hb,h0,h1) in zip(ISL,HA):                                 # 계단 입구에서 북쪽 콩코스까지
    q=avg(a,b);o=float(hm(h1))+1.16-float(q(h1));T=np.linspace(h1+.75,TN+1.5,7);line([(float(q(t))+o,float(t)) for t in T]);u=float(q(TN+1.8))+o;tac(u-.3,u+.3,TN+1.5,TN+2.1,Z+.001)
for u,t in((-3.6,TN+1.8),(-3.6,132.6),(4.9,132.6),(-13.,132.6)):tac(u-.3,u+.3,t-.3,t+.3,Z+.001)
for u,t in((-3.6,135.3),(4.9,135.3)):tac(u-.45,u+.45,t-.3,t+.3,Z)
# ---------- 남쪽 끝
for a,b,k in((GW,B6,'n6'),(A4,B4,'south'),(A2,B2,'south'),(A1,GE,'n1')):
    u0,u1=float(V_(a,TS)),float(V_(b,TS));cross('zd_pan',u0,u1,TS,Z,HS,'N',.12,(1.8,1.8));cwt(u0,u1,TS,Z,Z+2.4);m=(u0+u1)/2;w=min(2.6,u1-u0-.6);bx('shutterw',m-w/2,m+w/2,TS,TS+.02,Z,Z+2.2,'Y',.12,(1.9,1.9));panel(m,TS+.02,'N',k,min(w,1.9),min(w,1.9)*(.21 if k=='south' else .14),Z+2.3,lit=True)
# ---------- 걷는 구역
co=rz(GX0-.4,EX,TC-.1,TE-.05).union(rz(WX,GX0-.3,TC-.1,TW-.02));pf=[rz(GW,B6,TS+.05,TC),rz(A4,B4,TS+.05,TC),rz(A2,B2,TS+.05,TC),rz(A1,GE,TS+.05,TC)]+[rz(off(a,-.01),off(b,.01),TN+.12,TC) for a,b in SL_]
OUTZ=unary_union([co]+pf).buffer(.02,join_style=2).buffer(-.02,join_style=2);OUTZ=max(polys(OUTZ),key=lambda g:g.area);OUTZ=Polygon(OUTZ.exterior)
