# 광장과 가장자리의 소품 배치. 모형은 props/(소품 스레드), 위치는 사진의 바닥점 계산 또는 추정.
def plc(name,x,y,front=(0,-1),z=None):PP.place(B,name,x,y,PP.facing(*front),H if z is None else z)
# 천장에 기울여 단 큰 화면 상자(사진: 북동쪽)
plc('ceiling_screen',-116.99,202.09,(-1,.05))           # 크기와 자리는 사진에서 계산
# 북동쪽 가게: 간판, 진열대, 매대(안쪽 배치는 추정)
o=STORE;F=PR.Fr(B,o,WF);w=6.4;q2=lambda x,y:F.p((x,y,0))[:2]
F.quad('plaster',(w/2,-.3,2.32),(-w,0,0),(0,1.8,0),res=.1);F.box('plastic',-w/2,w/2,-.34,-.30,2.28,H,'xXyYz')
F.quad('at2lit',(-w/2+.1,-.345,2.33),(w-.2,0,0),(0,0,.5),uv=A2['store'],sub=(10,2))
for k in(-2.1,0,2.1):
    F.box('tube',k-.9,k+.9,.35,.40,2.26,2.30,'xXyYz')
    for i in(-.6,0,.6):p=F.p((k+i,.37,2.24));LAMPS.append((p[0],p[1],p[2],2))
for x,nm in((-2.55,'cooler'),(-1.3,'cooler'),(.05,'shelf_snack'),(1.3,'shelf_drink')):pl(nm,q2(x,.72 if nm=='cooler' else .97),WF)
pl('register',q2(2.5,.80),WF)
for x,nm in((-2.0,'wagon_a'),(-.75,'wagon_b'),(.45,'wagon_c')):pl(nm,q2(x,-.85),WF)
pl('vending_red',q2(3.62,-.62),WF);pl('boxes',q2(-3.0,-.55),WF)
# 남쪽: 노란 식당 창, 콘크리트 토막, 로커 줄(사진에서 바닥점으로 계산. 실내지도의 긴 도형과 약 1.5m 다름)
ya,yb=np.array([-115.35,186.6]),np.array([-116.0,183.7]);uu=(yb-ya)/np.hypot(*(yb-ya));nf=np.array([uu[1],-uu[0]]);m0=(ya+yb)/2
F=PR.Fr(B,m0,nf);F.box('concrete',-1.5,1.5,.0,.9,0,H,'xXY',res=.1,uvm=2.,collide=True);F.quad('concrete',(-1.5,.0,2.6),(3.,0,0),(0,0,H-2.6),res=.1);F.quad('concrete',(-1.5,.004,0),(3.,0,0),(0,0,H),res=.1,uvm=2.);pl('curry_front',m0+nf*.01,nf)
B.box('concrete',(-116.45,183.45,0),-uu*.45,nf*.30,H,.08,2.,True);pl('no_smoking',np.array([-116.45,183.45])+nf*.305,nf)
fa,fb=np.array([-113.2,183.49]),np.array([-115.83,168.9]);uw=(fb-fa)/np.hypot(*(fb-fa));nw=np.array([uw[1],-uw[0]])
pl('map_board',fa+uw*5.6+nw*.01,nw);pl('vending_white',fa+uw*9.9+nw*.78,nw);pl('vending_red',fa+uw*11.0+nw*.78,nw)
i1=np.array([-117.72,184.4]);u_=np.array([.235,.972]);u_/=np.hypot(*u_);n_=np.array([-u_[1],u_[0]])
for k in range(2):
    for s_ in(1,-1):pl('locker_8',i1-u_*(1.53+k*2.92)+n_*s_*.655,n_*s_)
PP.place(B,'locker_end',*i1,PP.facing(*u_))
La,Lb=np.array([-130.26,185.75]),np.array([-125.67,186.08]);u_=(Lb-La)/np.hypot(*(Lb-La));n_=np.array([-u_[1],u_[0]]);pl('locker_11',(La+Lb)/2+n_*.70-u_*.1,n_)
# 소화전 묶음(있을 법한 시설. 사진에서 확인 못 해 비교 시점에서 안 보이는 남쪽 통로에 둠)
pl('hydrant',fa+uw*7.0+nw*.01,nw);pl('extinguisher',fa+uw*7.65+nw*.01,nw);pl('notice_board',fa+uw*3.6+nw*.01,nw);pl('aed_box',fa+uw*2.4+nw*.01,nw)
# 서남쪽 큰 안내판(사진: 오른쪽 위의 빛나는 판)
c=np.array([-130.6,187.9]);board(c,np.array([-.35,3.3]),.62,2.18,2,'big',.14,'signlit')
for t in(-.8,.8):B.box('steel',(*(c+np.array([-.35,3.3])*t),2.80),(.015,0),(0,.015),.10)
# 안내대와 쓰레기통
PP.place(B,'info_stand',-123.44,195.88,PP.facing(1.25,.36));pl('bins_3',(-127.9,212.6),(.15,-1.));pl('bins_2',fa+uw*8.6+nw*.52,nw)
# 천장 설비: 감시 카메라 한 대는 사진 위치, 나머지는 추정
occ=unary_union(holes+[Point(x,y).buffer(r+.3) for x,y,r in cols]+[Point(x,y).buffer(.35) for x,y,z,k in LAMPS if k==0]+[sol.buffer(.2)]+[Point(-117.0,202.1).buffer(1.)])
def putc(name,i0,j0,di,dj):
    for i in range(ni0+(i0-ni0)%di,ni1,di):
        for j in range(nj0+(j0-nj0)%dj,nj1,dj):
            x,y=LX+i*PX+CX,LY+j*PY+CY
            if ceil_reg.buffer(-.4).contains(Point(x,y)) and not occ.contains(Point(x,y)) and Point(x,y).distance(CORE)<14:plc(name,x,y)
putc('speaker',6,3,8,9);putc('smoke',3,7,8,9);putc('sprinkler',1,2,4,4)
for a,b in((-2.97,-.29),(3.4,5.6),(-7.5,8.2),(4.2,-7.8)):plc('cctv',CX+a,CY+b)
plc('exit_sign',-129.0,216.,(.1,-1))
# 바닥의 작은 노란 점자판(사진: 아스팔트 위)과 배수구
for x,y in((-119.9,192.1),(-121.8,191.3)):
    for i in range(2):B.box('tactile',(x+i*.31,y,0),(.148,0),(0,.148),.005,uvm=.6)
for x,y in((-128.2,192.2),(-115.6,191.6)):
    F=PR.Fr(B,(x,y),(0,-1));F.box('steel',-.25,.25,0,.25,0,.004,'xXyYZ')
    for k in range(9):F.quad('blackm',(-.22+k*.05,.02,.0055),(.02,0,0),(0,.21,0))
plc('cone_bar',-149.6,196.6,(1,0),0);plc('cone',-150.2,205.5,z=0)
# 서쪽 차도: 택시와 밴(앞이 -x인 모형을 남북으로 돌림)
for x,y,nm in((-155.2,190,'taxi_yellow'),(-155.4,195.6,'taxi_green'),(-155.2,201.2,'taxi_black'),(-159.8,186.5,'van_white'),(-160.,205.5,'van_white'),(-155.3,207.2,'taxi_yellow')):PP.place(B,nm,x,y,88.,0.)
for y in np.arange(172,236,9.):B.box('concrete',(-164,y,0),(.5,0),(0,.5),4.4,.3,2.)
for az,k in((290.,'wa'),):                                              # 게이오 동쪽 복도의 빈 벽(자리는 추정)
    p,n=aim(-117.5,156.,az,WORLD);F=PR.Fr(B,p+n*.004,n,KZ);F.box('steel',-.74,.74,-.03,0,.75,1.90,'xXyzZ');F.quad('at7lit',(-.70,-.034,.79),(1.40,0,0),(0,0,1.07),uv=A7[k],sub=(4,3))
