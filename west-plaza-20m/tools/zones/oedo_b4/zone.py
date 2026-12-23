# 지하 4층 환승 통로: 에스컬레이터 위 끝(t -34.5)에서 신선 쪽 통로와 만나는 선(t 0)까지. 이 통로 안 사진이 없어 마감은 같은 역 콩코스 사진을 따른 추정
ODIR=os.path.join(os.path.dirname(ZDIR),'oedo');exec(compile(open(ODIR+'/common.py').read(),'common','exec'))
T0,T1,TA=-34.5,0.,-33.4;TO=-28.   # t -33.4~-28의 동쪽은 남쪽 개찰구에서 내려온 참(z_oedo_s)으로 열린다
S0,S1,CH=1.75,2.5,2.6
floor('zo_floor4',-S0,S0,T0,TA);floor('zo_floor4',-S1,S1,TA,T1,uvm=3.6);floor('zo_slat',-S0,S0,T0,TA,CH,.14,2.,up=False);floor('zo_slat',-S1,S1,TA,T1,CH,.12,2.,up=False)
def wl(s,x,a,b,mat):
    P_=[(s*x,a,0),(s*x,b,0),(s*x,b,CH),(s*x,a,CH)];patch(mat,P_[::-1] if s>0 else P_,.10,(1.83,2.6) if mat=='zo_blue' else (2.4,2.6));wallc(s*x,a,s*x,b);seg('mbase',*sorted((s*x,s*(x-.012))),a,b,0,.10,'x' if s>0 else 'X')
for s in(-1,1):
    wl(s,S0,T0,TA,'zo_white');n=5;A0=TO if s>0 else TA
    for i in range(n):a=A0+(T1-A0)*i/n;b=A0+(T1-A0)*(i+1)/n;wl(s,S1,a,b,'zo_white' if s>0 else 'zo_blue')
    x=sorted((s*S0,s*S1));patch('zo_white',[(x[1],TA,0),(x[0],TA,0),(x[0],TA,CH),(x[1],TA,CH)],.10);wallc(x[0],TA,x[1],TA)
for h in(.85,1.7,2.3):seg('zo_steel',-S1,-S1+.006,TA,T1,h-.006,h+.006,'X')
for u in(-1.05,1.05):seg('kstrip',u-.02,u+.02,TA,T1,CH-.004,CH,'z')
for i,t in enumerate(np.arange(-32.4,-.6,2.6)):
    for u in(-1.55,1.55) if i%2 else (0.,):fixture(u,t,CH,1.6)
    fixture(0. if i%2 else 1.55,t+1.3,CH,1.25) if i%2==0 else None
for u in(-1.,1.):lamp(u,-35.4,CH-.1,3)                                                           # 옆 구역(에스컬레이터 위) 등의 빛
for t in(-32.4,-29.8):lamp(4.6,t,CH-.1,3)
for t in np.arange(-33.,0,2.75):lamp(-1.2,t,.3,9);lamp(1.2,t,.3,9)                          # 바닥에서 되비친 빛 보정
for t in(-29,-17,-5):p=W.p((.55,t+.6,CH));PP.place(B,'speaker',p[0],p[1],0,p[2]);p=W.p((-.55,t+3.,CH));PP.place(B,'smoke',p[0],p[1],0,p[2]);p=W.p((-.5,t-1.2,CH));PP.place(B,'diffuser',p[0],p[1],0,p[2])
floor('tactile2',.62,.92,-33.8,-.01,.004,.5,.3,2.75,False)
for t,k in((-27.6,'poster'),(-26.2,'ad3'),(-20.,'ad2'),(-18.6,'ad4'),(-12.,'poster'),(-10.6,'ad1'),(-9.2,'ad4')):panel(S1,t,.95,.86,1.02,k,'W',fr='zo_steel')
panel(S1,-23.2,.85,1.5,1.45,'map','W',True,fr='zo_yel',th=.06);panel(S1,-4.6,.85,1.5,1.45,'map','W',True,fr='zo_boardg',th=.06);panel(S1,-2.9,.85,1.0,1.45,'info','W',True,fr='zo_boardg',th=.06)
put('extinguisher',-S1+.2,-8.,'E');put('vending_white',-S1+.42,-21.,'E');put('vending_red',-S1+.42,-19.8,'E');put('bins_2',-S1+.3,-18.5,'E');put('hydrant',-S1+.1,-13.,'E')
W.box('zo_steel',-S1,-S1+.03,-29.2,-28.2,0,2.1,'XyYZ',res=.1);panel(-S1+.03,-28.7,1.5,.3,.14,'door','E',fr=None,th=.003)
def sign(t,k,w,h,f,z=2.06):
    W.box('zo_steel',-w/2-.03,w/2+.03,t-.07,t+.07,z-.03,z+h+.03,'xXyYzZ');panel(0,t+(.07 if f=='N' else -.07),z,w,h,k,f,True,fr=None,th=.004);[W.tube('mbase',[(o,t,z+h),(o,t,CH)],.014,6) for o in(-w/3,w/3)]
sign(-30.,'xfer',.92,.46,'S');sign(-15.,'xfer',.92,.46,'S');sign(-25.,'dir7',2.2,.32,'N');sign(-6.,'dir6',2.2,.32,'N')
OUTZ=unary_union([R2(-S0,S0,T0,TA+.01),R2(-S1,S1,TA,T1)]).buffer(.005,join_style=2)
