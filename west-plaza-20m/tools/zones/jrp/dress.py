# 안내판, 기둥에 붙은 것, 매점, 울타리, 소품. 광고와 가게는 모두 지어낸 것
M15=mid(WE,EE);DR=lambda y:(lambda g:np.array([g,1.])/np.hypot(g,1))(float(TC['16'](y,1)+TC['15'](y,1))/2)     # 승강장이 뻗은 방향
def hang_(kN,kS,x,y,w,h,z,t=.10,mat='zp_lit',d=None,top=None,case='zp_dark',PE=(WE,EE)):
    """천장에 매단 양면 간판. kS는 남쪽(또는 d 반대쪽)에서 본 면"""
    if y>dict(((id(WE3),RN3),(id(WE4),RN4),(id(WE5),RN5))).get(id(PE[0]),1e3)-.6:return                       # 지붕이 없는 곳에는 매달 수 없다
    d=DR(y) if d is None else np.array(d,float);F=PR.Fr(B,(x,y),-d,Z0+z);F.box(case,-w/2-.03,w/2+.03,-t/2,t/2,-.03,h+.03,'xXyYzZ')
    if kS:pic(F,kS,0,-t/2-.004,0,w,h,mat)
    if kN:G=PR.Fr(B,(x,y),d,Z0+z);pic(G,kN,0,-t/2-.004,0,w,h,mat)
    for a in(-w*.36,w*.36):p=F.p((a,0,h));bar('zp_dark',p,(p[0],p[1],roofz(*PE,p[1],p[0])-.05),.045,.045)
hang=hang_
# 열차 안내(검은 판)와 노란 방향판, 역 이름판
for y in(47.6,79.5,116.,144.5,190.,222.):
    for s,ks,kn in((1,'n15','n15'),(-1,'n16','n16')):
        if y<230:x=float(M15(y))+s*(min(2.35,half(WE,EE,y)-2.4));hang(kn,ks,x,y,2.05,.47,2.86,.14)
    hang('clock','clock',float(M15(y))+.0,y+4.,.52,.52,3.05,.12)
for k,ks,kn,off_ in(('D','dn','ex_s',-.9),('A','dn','ex_s',-.9),('B','dn','ex_s',-.9),('N','ex_n','dn',-.9),('C','ex_n','dn',-1.)):
    F=SF[k];c=W2p(F,0,off_);w=3.3 if 'ex' in ks else 3.1;hang(kn,ks,c[0],c[1],3.2,.30 if 0 else .29,2.95,.10,d=F.ey[:2] if F.ey[1]>0 else -F.ey[:2])
hang('ex_s','ex_n',float(M15(41)),41.,4.2,.34,2.9);hang('up','ex_n',float(M15(38.))+.0,38.2,3.4,.38,2.95);hang('ex_s','ex_n',float(M15(127)),127.,4.2,.34,2.9);hang('ex_s','ex_n',float(M15(205)),205.,3.8,.31,2.9)
for y in(52.,92.,122.,148.,186.,210.,229.):                              # 역 이름판: 선로와 나란히
    d=DR(y);x=float(M15(y))+(0 if y<229 else .0);hang('sta','sta2',x,y-(0 if y!=52 else 1.),1.9,.475,2.80,.12,d=(-d[1],d[0]))
for y in(44.,72.,102.,134.,170.,200.):
    for e,s,k in((WE,1,'b16'),(EE,-1,'b15')):x=float(e(y))+s*1.9;hang(k,k,x,y,1.7,.196,2.62,.09)
PF2=(WE2,EE2)
for y in(49.,79.5,119.,152.,200.,225.):
    c=float(mid(WE2,EE2)(y));hang('n14','n14',c-3.0,y,2.05,.47,2.86,.14,PE=PF2);hang('n13','n13',c+3.0,y,2.05,.47,2.86,.14,PE=PF2);d=DR(y)
    hang('sta','sta2',c,y+8,1.9,.475,2.8,.12,d=(-d[1],d[0]),PE=PF2);hang('ex_s','ex_n',c,y+13,4.2,.34,2.9,PE=PF2) if y in(49.,119.,200.) else None;hang('clock','clock',c,y+4,.52,.52,3.05,.12,PE=PF2)
# 기둥에 붙은 것
def coldress(WE,EE,ys,oc,hira='hira',rnd=False):
    CX=[];hb_=min(3.8,prof_(WE).hb)
    for i,y in enumerate(ys):
        c=float(mid(WE,EE)(y));h=half(WE,EE,y)-.35-oc
        for j,x in enumerate((c-h,c+h) if y<230 else (c-1.5,c+1.5)):
            x-=.15*(y<35 and j==0 and oc>2.5)                                           # 남쪽 계단 벽과 겹치지 않게
            CX.append((x,y));q_=.21 if rnd and (rnd>1 or not(y>140 and j==1)) else .17;P=box(x-q_,y-q_,x+q_,y+q_);ccl(list(P.exterior.coords)[:-1],Z0,Z0+3.8,True);ccl([(x-.17,y-.17),(x+.17,y+.17)],Z0,Z0+3.8);ccl([(x-.17,y+.17),(x+.17,y-.17)],Z0,Z0+3.8);SOLIDZ.append(np.array(P.exterior.coords[:-1]))
            s=-1 if j==0 else 1
            for sy in(-1,1):
                F=PR.Fr(B,(x,y+sy*q_),(0,sy),Z0)
                if (i+j)%2==0:F.box('zp_white',-.13,.13,-.03,0,.85,2.05,'xXyzZ');pic(F,hira if i%4<2 else 'yel',0,-.033,.86,.25,1.17)
                elif (i+sy)%3:F.box('zp_white',-.14,.14,-.02,0,1.35,1.72,'xXyzZ');pic(F,'nosm',0,-.023,1.36,.27,.34)
            F=PR.Fr(B,(x+s*.22,y),(0,-1),Z0);F.box('zp_ymark' if i%2 else 'zp_steel',-.07,.07,-.10,.10,1.55,1.85,'xXyYzZ')
            F=PR.Fr(B,(x+s*.24,y),(0,-1),Z0);F.box('zp_white',-.12,.12,-.012,.012,2.1,2.56,'xXzZ');pic(F,'emg',0,-.014,2.1,.24,.46);pic(PR.Fr(B,(x+s*.24,y),(0,1),Z0),'emg',0,-.014,2.1,.24,.46)
            if i%2:
                q=Z0+hb_;B.lathe('zp_white',x-s*.35,y+.6,[(.09,q),(.10,q-.10),(.13,q-.22),(.13,q-.23),(.02,q-.21)],14)             # 스피커
            else:PR.cctv(B,x-s*.3,y-.7,Z0+hb_)
            if i%3==j:B.tube('zp_steel',[(x-s*.12,y+.19,Z0+.05),(x-s*.12,y+.19,Z0+hb_)],.03,8);B.tube('zp_steel',[(x-s*.03,y+.19,Z0+1.9),(x-s*.03,y+.19,Z0+hb_)],.018,8)
coldress(WE,EE,COLY,2.55);coldress(WE2,EE2,COLY2,2.05)
# 서쪽 벽의 광고판: 창 아래 작은 것, 북쪽은 큰 것과 비추는 등
for i,y in enumerate(np.arange(35.4,WY1,9.56)):
    F,L=wseg(y-1,y+1);x=0;w,h=1.9,1.18 if 0 else 1.9*.62;F.box('zp_steel',-w/2-.05,w/2+.05,-.5,-.42,-.55,-.55+h+.1,'xXyYzZ');pic(F,f'ad{i%8}',0,-.505,-.5,w,h)
    for a in(-.7,.7):F.box('zp_rust',a-.04,a+.04,-.40,-.32,-.62,.3,'xXyZ')
for i,y in enumerate(np.arange(WY1+2.2,236,4.5)):
    F,L=wseg(y-1,y+1);w=3.2 if i%3 else 2.6;h=w*.62;F.box('zp_steel',-w/2-.06,w/2+.06,-.09,0,.75,.75+h+.12,'xXyzZ');pic(F,f'ad{(i*5+2)%8}',0,-.095,.81,w,h)
    for a in(-.8,.8):F.tube('zp_dark',[(a,0,.75+h+.35),(a,-.45,.75+h+.45)],.015,6);F.box('zp_dark',a-.12,a+.12,-.58,-.42,.75+h+.36,.75+h+.44,'xXyYzZ')
rib('zp_steel',sh(WW,.10),sh(WW,.10),176.,298.,ZB,Z0+.45,.3,n=(1,0,0));rib('zp_steel',WW,sh(WW,.10),176.,298.,Z0+.45,Z0+.45)
Y=np.arange(20,WY1+1,2.4)                                                # 선로 옆 난간
for z in(-.55,-.10,.30):f=sh(WW,.36);B.tube('zp_rust',np.c_[f(Y),Y,np.full(len(Y),Z0+z)],.022,6)
for y in Y:B.box('zp_rust',(float(WW(y))+.36,y,ZB+.62),(.025,0),(0,.025),.98)
for d,r,z in((.58,.08,.12),(.80,.05,.06)):f=sh(WW,d);Y=np.arange(-30,290,4.);B.tube('zp_conc' if r>.06 else 'zp_dark',np.c_[f(Y)+rgp.normal(0,.05,len(Y)),Y,np.full(len(Y),ZB+z)],r,8)
f=lambda y:(TC['15'](y)+TC['14'](y))/2;Y=np.arange(-30,290,3.);B.tube('zp_conc',np.c_[f(Y)+rgp.normal(0,.04,len(Y)),Y,np.full(len(Y),ZB+.10)],.10,8);rib('zp_conc',sh(f,.25),sh(f,.62),-30,290,ZB+.12,ZB+.12,step=4.)
# 매점(지어낸 이름): 동쪽을 봄
d=DR(66.);F=PR.Fr(B,(-56.45,66.4),(d[1],-d[0]),Z0);w,D_,hh=3.45,2.45,2.62;block(F,-w,w,0,D_,hh)
q=SOLIDZ.pop();SOLIDZ.append(np.concatenate([[a+(b-a)*i/8 for i in range(8)] for a,b in zip(q,np.roll(q,-1,0))]))       # 남쪽 면 바로 앞은 아래로 내려가는 계단이라, 밀어 보기 검사가 매점 밑으로 지나간다. 면을 잘게 나눠 그 검사에서 뺀다(벽은 격자와 걷기로 확인)
F.box('zp_lime',-w,w,0,D_,0,hh,'xXY',res=.12);F.quad('zp_dark',(-w,0,hh),(2*w,0,0),(0,D_,0))
F.quad('zp_lime',(-w,0,0),(2*w,0,0),(0,0,.95),res=.1);F.box('zp_white',-w,w,-.16,.0,.95,1.0,'xXyzZ');F.box('zp_lime',-w,w,-.10,.0,2.12,hh,'xXyz',res=.12);pic(F,'kiosk',0,-.105,2.16,2.45,.42,'zp_lit')
for a,b in((-w,-w+.25),(-.95,-.8),(1.4,1.6),(w-.25,w)):F.quad('zp_lime',(a,0,1.0),(b-a,0,0),(0,0,1.12),res=.1)
[F.quad('zp_lime',(a,.02,1.0),(b-a,0,0),(0,0,1.12),res=.12) for a,b in((-w,-.8),(1.4,w))];pic(F,'menu',-2.0,-.01,1.12,1.75,.84,'zp_lit');pic(F,'menu',2.5,-.01,1.15,1.6,.77,'zp_lit')
F.quad('zp_white',(-.8,.9,1.0),(2.2,0,0),(0,0,1.12),res=.1);F.quad('zp_white',(-.8,0,1.001),(2.2,0,0),(0,.9,0),res=.1);F.quad('zp_glow',(-.8,.9,2.11),(2.2,0,0),(0,-.9,0))
for s,x in((1,-.8),(-1,1.4)):F.quad('zp_lime',*(((x,0,1.0),(0,.9,0)) if s>0 else ((x,.9,1.0),(0,-.9,0))),(0,0,1.12),res=.1)
for i in range(7):                                                       # 과일과 컵
    x=-.65+i*.3;m=('zp_ymark','zp_red','zp_lime')[i%3];F.lathe('zp_steel',x,.35,[(.09,1.0),(.11,1.22),(.10,1.22)],14)
    for q in range(4):a=F.p((x+.05*np.cos(q*1.6),.35+.05*np.sin(q*1.6),1.23));B.lathe(m,a[0],a[1],[(.001,a[2]-.03),(.035,a[2]),(.045,a[2]+.03),(.03,a[2]+.065),(.001,a[2]+.075)],10)
G=PR.Fr(B,F.p((0,D_,0))[:2],(-d[1],d[0]),Z0);G.quad('zp_lime',(-w,0,0),(2*w,0,0),(0,0,hh),res=.12);[(G.box('zp_steel',x-.95,x+.95,-.03,0,.95,2.15,'xXyzZ'),pic(G,k_,x,-.034,.99,1.8,1.12)) for x,k_ in((-2.2,'ad5'),(0.,'ad1'),(2.2,'ad7'))]
for i in range(18):F.quad('zp_mark',(-w,-.003,.05+i*.05),(2*w,0,0),(0,0,.004)) if i%2 else None
# 남쪽 계단(D) 매점 쪽 끝의 유리막과 버스 안내
for k in('D','D2'):
    F=SF[k];hw=STR[k][2];L=STR[k][3]
    for a,b in((-hw,0),(0,hw)):F.quad('kglasst',(a+.04,L+.07,1.15),(b-a-.08,0,0),(0,0,1.45));F.quad('kglasst',(b-.04,L+.07,1.15),(a-b+.08,0,0),(0,0,1.45))
    for x in(-hw,0,hw):F.box('zp_steel',x-.03,x+.03,L+.04,L+.10,1.1,2.65,'xXyY')
    F.box('zp_steel',-hw,hw,L+.04,L+.10,2.6,2.66,'yYzZ')
    G=PR.Fr(B,W2p(F,hw+WT,2.4),F.ex[:2],Z0);pic(G,'bus',0,-.006,.42,2.4,.38);G=PR.Fr(B,W2p(F,-hw-WT,2.6),-F.ex[:2],Z0);pic(G,'bus',0,-.006,.42,2.4,.38)
# 가벽(C, C2): 이음선, 알림, 초록 줄
for k in('C','C2'):
    F=SF[k];hw=STR[k][2];L=STR[k][3];o=hw+WT+.02;h=2.55
    for s in(-1,1):
        G=PR.Fr(B,W2p(F,s*o,L/2),s*F.ex[:2],Z0);G.box('zp_white',-L/2-WT,L/2,0,.02,0,h,'xXyZ' ,res=.12) if s>0 else G.box('zp_white',-L/2,L/2+WT,0,.02,0,h,'xXyZ',res=.12)
        for x in np.arange(-L/2+.6,L/2,1.05):G.quad('zp_steel',(x,-.003,0),(.018,0,0),(0,0,h))
        pic(G,'noti',s*-1.2,-.006,.45,1.45,1.45);pic(G,'bus',s*1.6,-.006,1.25,2.0,.32)
        for x in(-L/2+.05,L/2-.2):[G.quad('zp_green',(x,-.004,z),(.16,0,0),(0,0,.15)) for z in np.arange(.1,2.3,.3)]
    G=PR.Fr(B,W2p(F,0,L+WT+.02),F.ey[:2],Z0);G.box('zp_white',-o,o,0,.02,0,h,'xXyZ',res=.12);pic(G,'noti',0,-.006,.45,1.6,1.6);[G.quad('zp_steel',(x,-.003,0),(.018,0,0),(0,0,h)) for x in(-1.1,1.1)]
    for x in(-hw,hw):F.box('zp_white',x-(.02 if x<0 else WT),x+(WT if x<0 else .02),-.02,.0,0,h,'y')
# 울타리: 남쪽 끝, 북쪽 끝 양옆
def fence(P,h=1.15,pic_=None):
    P=[np.array(p,float) for p in P]
    for a,b in zip(P,P[1:]):
        L=np.hypot(*(b-a));n=max(1,int(round(L/1.5)))
        for z in(.12,h):bar('zp_white',(*a,Z0+z),(*b,Z0+z),.04,.04)
        for i in range(n+1):p=a+(b-a)*i/n;B.box('zp_white',(*p,Z0),(.025,0),(0,.025),h)
        for i in range(int(L/.13)):p=a+(b-a)*(i+.5)/int(L/.13);bar('zp_white',(*p,Z0+.12),(*p,Z0+h),.012,.012)
        ccl([a,b],Z0,Z0+2.4)
cr=lambda y,o0=.2,o1=.2:[(float(WE(y))+o0,y),(float(EE(y))-o1,y)]
if not SOUTH:fence([(float(WE(PY0)),PY0),(-54.72-.18,PY0+.0)]);fence([(-50.5+.0,PY0),(float(EE(PY0)),PY0)]);fence([(-54.9,PY0),(-50.5,PY0)])
for x in(() if SOUTH else (-57.2,-48.6)):F=PR.Fr(B,(x,PY0+.03),(0,1),Z0);pic(F,'danger',0,-.03,.45,.8,.47)
Yf=np.r_[np.arange(209.,PY1-1,3.),PY1];fence(np.c_[WE(Yf)+1.5,Yf]);Yg=np.r_[np.arange(227.,PY1-1,3.),PY1];fence(np.c_[EE(Yg)-1.5,Yg]);fence([(float(WE(209)),209.),(float(WE(209))+1.5,209.)]);fence([(float(EE(227)),227.),(float(EE(227))-1.5,227.)])
SOLIDZ+=[np.array(orient(strip(WE,sh(WE,1.5),209.,PY1-.02)).exterior.coords[:-1]),np.array(orient(strip(sh(EE,-1.5),EE,227.,PY1-.02)).exterior.coords[:-1])]
a,b=np.array([float(WE(PY1)),PY1]),np.array([float(EE(PY1)),PY1]);F=PR.Fr(B,(a+b)/2,(0,-1),Z0);w=(b-a)[0]/2;F.box('zp_white',-w,w,0,.12,0,2.5,'xXyYZ',res=.12);ccl([a,b],Z0,Z0+3);[F.quad('zp_steel',(x,-.004,0),(.02,0,0),(0,0,2.5)) for x in np.arange(-w+.7,w,.95)];pic(F,'danger',0,-.008,1.1,1.1,.65);pic(F,'nosm',1.3,-.008,1.3,.36,.45)
# 자판기, 쓰레기통, 의자, 시각표
def furn(name,x,y,nx,ny,bw,bd):
    PP.place(B,name,x,y,PP.facing(nx,ny),Z0,True);a=np.array([nx,ny],float);a/=np.hypot(*a);t=np.array([a[1],-a[0]]);SOLIDZ.append(np.array([np.array([x,y])+t*bw/2*i+a*bd/2*j for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]))
for name,x,y,ny,bw,bd in(('vending_white',float(WE(227.))+2.15,227.1,-1,1.2,.85),('bins_3',float(M15(168.2)),168.0,-1,1.3,.6),('bins_3',float(M15(76.9))+.6,77.2,-1,1.3,.6),('vending_red',float(M15(90))-.65,90.2,-1,1.2,.85),('vending_white',float(M15(90))+.65,90.2,-1,1.2,.85),('vending_white',float(M15(90))-.65,91.2,1,1.2,.85),('vending_red',float(M15(90))+.65,91.2,1,1.2,.85),('bins_2',float(M15(130.2))-2.35,131.1,1,1.,.6)):
    furn(name,x,y,0,ny,bw,bd)
def bench(y,n=4):
    d=DR(y);x=float(M15(y))
    for s in(-1,1):
        F=PR.Fr(B,np.array([x,y])+s*.06*np.array([d[1],-d[0]]),s*np.array([d[1],-d[0]]),Z0);w=n*.55/2
        for i in range(n):
            a=-w+i*.55+.04;F.prism('zp_green',[(-.52,.40),(-.10,.37),(-.02,.80),(.0,.80),(-.06,.33),(-.52,.36)],a,a+.47)
        F.box('zp_steel',-w,w,-.32,-.26,.30,.35,'xXyYzZ');[F.box('zp_steel',q-.03,q+.03,-.32,-.26,0,.30,'xXyY') for q in(-w+.3,w-.3)]
    F=PR.Fr(B,(x,y),(d[1],-d[0]),Z0);block(F,-n*.55/2,n*.55/2,-.62,.62,.85)
for y in(83.,113.,147.,188.,201.,223.):bench(y)
def ttable(y):
    d=DR(y);F=PR.Fr(B,(float(M15(y)),y),-d,Z0);F.box('zp_dark',-1.12,1.12,-.05,.05,.65,2.0,'xXyYzZ');[F.box('zp_dark',a-.03,a+.03,-.03,.03,0,.65,'xXyY') for a in(-1.,1.)];block(F,-1.12,1.12,-.05,.05,2.0)
    for G in(F,PR.Fr(B,(float(M15(y)),y),d,Z0)):pic(G,'tm',-.5,-.056,.75,1.1,1.1,'zp_lit');pic(G,'timet',.57,-.056,.95,.95,.63,'zp_lit')
for y in(121.,196.):ttable(y)
# 바닥 표시: 문 자리 줄과 점자 블록 길
for y in np.arange(42.,226.,5.):
    for m,e,s in(('A',WE,1),('C',EE,-1)):
        if s>0 and y>206:continue
        for q in(-.55,.55,-1.0,1.0):
            P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(2.75 if abs(q)<.8 else 2.3,0),(2.75 if abs(q)<.8 else 2.3,.05),(1.55,.05))]).buffer(0).difference(ALLH.buffer(.2));FL.put('zp_ymark' if abs(q)<.8 else 'zp_mark',P,1.,'xy',.003) if P.area>.02 else None
for k in STR:
    F=SF[k];hw=STR[k][2]
    if k[-1].isdigit():continue
    for s,e in((-1,WE),(1,EE)):                                          # 계단 앞에서 양쪽 가장자리로
        c=W2p(F,0,-.46);x=float(e(c[1]));n=1 if e is WE else -1;P=box(min(c[0]+n*-hw,x+n*1.42),c[1]-.15,max(c[0]-n*hw,x+n*1.42),c[1]+.15).difference(ALLH).difference(sq(F,-hw,hw,-.62,-.30))
        FL.put('zp_tac',P,.3,'xy',.003)
for f_ in('p1314','p1112','p910','p78'):exec(compile(open(f'{ZDIR}/{f_}.py').read(),f'{ZDIR}/{f_}.py','exec'))
