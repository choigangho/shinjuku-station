# ==================== 3. 서쪽 길과 서던테라스
WWK=TWF.intersection(PG([(-61.35,-78.),(-54.4,-78.),(-54.4,-157.3),(-61.35,-157.3)]));WPL=TWF.intersection(box(-61.35,-172.,-44.,-157.3));MAIN=TWF.difference(WWK).difference(WPL).difference(GAPS)
pave('zu_light',WWK,zT,3.6,.25);pave('zu_beige',WPL,zT,3.6,.25)
MN=MAIN.intersection(box(-95,-262.,-40,-78));MS=MAIN.intersection(box(-95,-340,-40,-262.))
pave('zt_pave',MN,zT,2.1,.3);pave('zt_pavb',MS,zT,2.2,.3)
v_,f_=tri(GAPS);B.col.append(np.c_[C(v_[:,0],v_[:,1]),np.full(len(v_),.9)][f_])
# 흰 줄 격자(사진: 비스듬한 네모)
S_=9.;LN=MAIN.buffer(-.05)
for k in range(-6,40):
    c=-80-k*S_;strip('zt_white',(-90.,c),(-45.,c-45*.42),.30,zT,3.,LN);strip('zt_white',(-90.,c-45*.42),(-45.,c),.30,zT,3.,LN) if k%2 else None
for u in(-78.2,-71.6):strip('zt_white',(u,-79.),(u+4.5,-330.),.30,zT,3.,LN)
# 사이 계단
stairs(-68.2,1,-116.02,-111.58,.92,1.36,.36);pave('zt_pave',box(-68.55,-116.05,-68.18,-111.55),cst(.92),2.1,.2);pave('zt_pave',GAPS.buffer(.4),cst(.90),2.1,.3,False)
for v0_,v1_ in((-116.2,-115.98),(-111.62,-111.4)):bx('zt_mosaic',-68.62,-67.02,v0_,v1_,.8,1.62,'NSWET',.3,1.)
pave('zu_light',box(-67.48,-116.05,-67.05,-111.55),cst(1.36),3.6,.2)
for v in(-111.7,-115.9):B.tube('steel',M([(-68.4,v,.92+.86),(-68.1,v,.92+.86),(-67.4,v,1.36+.86),(-67.,v,1.36+.86)]),.022,8)
# 원뿔 나무가 있는 화단 둘
ZP1=lambda u,v:ipv(v,[(-79.2,.95),(-90,1.05),(-100,1.35),(-111.6,1.75)])+0*np.asarray(u,float);ZP2=lambda u,v:ipv(v,[(-116,1.95),(-126,2.1),(-137.4,2.45)])+0*np.asarray(u,float)
for P_,Zf,s in((P1,ZP1,20),(P2,ZP2,21)):bed(P_,Zf,'zt_mosaic',1.,'zt_ivy',cov=12.,seed=s);i=P_.buffer(-.55);hedge(i.intersection(box(-64.2,-140,-61,-78)),lambda u,v:Zf(u,v)-.1,lambda u,v:Zf(u,v)+.45,s+3,dens=12.)
for i,(u,v) in enumerate(((-64.9,-80.6),(-64.9,-85.),(-65.2,-91.),(-65.5,-97.3),(-65.9,-102.6),(-66.2,-108.1),(-67.2,-119.8),(-67.4,-126.2),(-67.8,-132.6))):cone(u,v,4.6+.5*((i*7)%3),1.55,float((ZP1 if v>-112 else ZP2)(u,v))-.1,30+i)
wrail([(-61.0,-79.3),(-60.85,-111.5)],zT);wrail([(-61.05,-116.1),(-61.15,-137.3)],zT)
# 서쪽 길의 식당 앞면과 지붕 띠
def rest(v0,v1,key,k2=None):
    """식당 앞: 검은 창틀, 따뜻한 안쪽, 나무 화분"""
    L=v0-v1;n=max(2,int(round(L/2.6)));zb=lambda v:float(zT(-57.2,v))
    for i in range(n):
        a,b=v0-L*i/n,v0-L*(i+1)/n;za,zb_=zb(a),zb(b)
        q4('zt_in',[(-56.6,a,za+.3),(-56.6,b,zb_+.3),(-56.6,b,4.0),(-56.6,a,4.0)],(-1,0,0),None,[(i*.42,1),((i+1)*.42,1),((i+1)*.42,0),(i*.42,0)],sub=(2,3));bx('zu_black',-57.02,-56.6,a-.09,a+.09,za-.05,4.0,'WNS')
        q4('zu_dgrey',[(-57.,a,za-.05),(-57.,b,zb_-.05),(-57.,b,zb_+.32),(-57.,a,za+.32)],(-1,0,0),.3)
        if i%3!=1:
            p=box(-58.05,b+.25,-57.1,a-.25);z=min(za,zb_);bed(p,lambda u,v,z=z:np.full(np.shape(u),z+.62),'zt_cumaru',1.2,'zt_ivy',cov=20.,seed=int(-a),rim=.06)
            rg=np.random.default_rng(int(-a*3))
            for k in range(4):q=(rg.uniform(-57.75,-57.4),b+.45+(a-b-.9)*(k+.5)/4);h=rg.uniform(1.,2.3);thin(*q,h,.62,int(-a*7)+k,('zt_leaf','zt_leaf2','zt_ivy','zt_leaf2')[k],z+.55,120,4);grass([(q[0]+.1,q[1]+.3)],z+.5,.6,'zt_leaf2',20)
    wall('zu_black',(-57.,v0),(-57.,v1),3.95,4.9,(-1,0),.3,1.,False);F=FR(-57.03,(v0+v1)/2,'W',4.05);w=min(5.,L*.6);at(F,key,0,.0,w,min(.8,w*.214),-.02,True);solid((-57.,v0),(-57.,v1),-.2,4.6)
def rwl(v0,v1,m='zt_rwall'):
    edge(m,(-57.,v0),(-57.,v1),lambda u,v:zT(u,v)-.05,4.9,(-1,0),(1.6,1.2));solid((-57.,v0),(-57.,v1),-.2,4.6)
rwl(-78.4,-83.,'zu_panel');rwl(-83.,-84.);rest(-84.,-97.,'s2');rwl(-97.,-98.5);rest(-98.5,-111.,'s1');rwl(-111.,-114.5,'zu_panel');rest(-114.5,-122.,'s5');rwl(-122.,-123.2);rest(-123.2,-136.4,'s0');rwl(-136.4,-138.2)
bx('zt_rwall',-57.,-54.7,-138.25,-138.2,1.8,4.9,'S',.2,(1.6,1.2));fsign(-57.,-112.7,'W','map',2.2,1.6,1.18,True)
flat('zt_soff',box(-59.,-157.,-57.,-78.4),4.9,False,.3,3.6);wall('zu_white',(-59.,-78.4),(-59.,-157.),4.9,6.1,(-1,0),.3,(3.6,1.2),False);wall('zu_white',(-59.,-157.),(-57.,-157.),4.9,6.1,(0,-1),.3,(3.6,1.2),False);flat('zu_ceilg',box(-59.,-157.,-57.,-78.4),6.1,True,.6,2.4);wall('zu_white',(-57.,-138.2),(-57.,-157.),ZC,4.9,(-1,0),.3,3.6,False) if 0 else None
for v in np.arange(-80,-156,-2.7):dl2(-58.2,v,4.9,8)
grail([(-54.85,-151.85),(-54.85,-151.9)],zT) if 0 else None
tacz([(-59.2,-78.6),(-59.2,-143.),(-55.2,-143.),(-55.2,-148.2)],zT);tacz([(-59.2,-143.),(-59.2,-169.)],zT)
# 카페 두 채와 나무 마루
D1=PG([(-76.,-149.8),(-76.,-146.1),(-72.,-145.9),(-72.,-144.5),(-67.2,-144.5),(-66.8,-149.9),(-65.6,-179.2),(-72.9,-179.05),(-74.4,-179.)]);D2=PG([(-74.4,-179.),(-72.9,-179.05),(-73.1,-185.4),(-71.8,-186.),(-70.6,-210.2),(-69.9,-210.5),(-69.6,-217.),(-64.,-214.2),(-61.6,-214.2),(-62.6,-186.),(-65.6,-179.2)])
def deck(P_,z,edges):
    pave('zt_grey',P_,cst(z),1.6,.3,False)
    c=np.array(orient(P_).exterior.coords)
    for a,b in zip(c,c[1:]):
        h=nrm_out(a,b);m=(a+b)/2+np.array(h)*.2
        if TW.contains(Point(*m)):
            for k in range(2):
                o=np.array(h)*.33*k;zt_=z-.17*k;q4('zt_dark',[(*(a+o),zt_-.17),(*(b+o),zt_-.17),(*(b+o),zt_),(*(a+o),zt_)],(*h,0),.3,None,1.)
                if k==0:q4('zt_grey',[(*a,zt_-.17),(*b,zt_-.17),(*(b+np.array(h)*.33),zt_-.17),(*(a+np.array(h)*.33),zt_-.17)],(0,0,1),.3,None,1.6)
            e=np.array(h)*.33;g=PG([tuple(a),tuple(b),tuple(b+e),tuple(a+e)]);sol(orient(g));solid(tuple(a+e),tuple(b+e),.8,z+2.)
deck(D1,2.4,0);deck(D2,2.45,0)
UD=unary_union([D1,D2]).buffer(.9,join_style=2).intersection(TW);pave('zt_pave',UD,zT,2.1,.4,False,-.012)
for P_,z in((D1,2.4),(D2,2.45)):
    for a,b in zip(*(lambda c:(c,c[1:]))(np.array(orient(P_).exterior.coords))):[q4('zt_dark',[(*a,1.),(*b,1.),(*b,z-.005),(*a,z-.005)],(*nrm_out(a,b),0),.3,None,1.)]
    pave('zt_grey',P_.buffer(.33,join_style=2,mitre_limit=1.2).difference(unary_union([D1,D2])).intersection(TW),cst(z-.176),1.6,.3,False)
def cafe(P_,z,h,key,roofz,ov,seed):
    """유리벽 단층 카페: 흰 지붕, 둥근 흰 기둥"""
    P_=orient(PG(P_));c=np.array(P_.exterior.coords);R_=orient(P_.buffer(ov,join_style=2));r=np.array(R_.exterior.coords)
    for a,b in zip(c,c[1:]):
        L=np.hypot(*(b-a));hh=nrm_out(a,b)
        if L>8:
            wall('zt_cafe',a,b,z+.25,z+2.9,hh,None,(5.6,2.7),False,z+2.95,3.);wall('zu_white',a,b,z,z+.27,hh,.3,1.,False);wall('zu_white',a,b,z+2.9,h,hh,.3,3.,False)
            for p,q in split(a,b,2.4):o=np.array(hh)*.04;B.tube('zu_white',M([(*(p+o),z+.2),(*(p+o),z+2.95)]),.045,6)
        else:wall('zu_wpanel',a,b,z,h,hh,.3,(2.4,1.6),False)
    for a,b in zip(r,r[1:]):wall('zu_white',a,b,h,roofz,nrm_out(a,b),.3,3.,False,step=6.)
    flat('zt_soff',R_,h,False,.4,3.6);flat('zt_roof',R_,roofz,True,1.,4.)
C1=[(-75.1,-151.6),(-69.4,-151.2),(-67.4,-178.6),(-73.7,-178.8)];C2=[(-71.3,-187.),(-64.8,-186.6),(-63.2,-205.4),(-64.2,-209.4),(-69.9,-209.6)]
cafe(C1,2.4,5.6,'s3',6.4,.75,1);cafe(C2,2.45,5.7,'s3',6.5,.7,2)
F=FR(-72.6,-151.4,'N',2.4);F.quad('zt_cafe',(-2.3,-.02,.2),(4.6,0,0),(0,0,2.5),uv=(0,.05,.85,1),sub=(3,2));at(F,'s3',0,2.72,2.4,.51,-.03);at(F,'cafe',-1.7,1.5,.6,.6,-.05);p=C(-74.9,-147.6)
for u,v in((-75.3,-147.),(-70.4,-146.)):q=C(u,v);B.lathe('zu_white',*q,[(.16,2.4),(.16,5.6)],16)
flat('zt_soff',PG([(-75.9,-151.),(-75.9,-146.),(-68.6,-145.),(-68.3,-151.)]),5.6,False,.4,3.6);g=orient(PG([(-75.9,-150.9),(-75.9,-146.),(-68.6,-145.),(-68.3,-150.6)]));c=np.array(g.exterior.coords);[wall('zu_white',a,b,5.6,6.4,nrm_out(a,b),.3,3.,False) for a,b in zip(c,c[1:])];flat('zt_roof',g,6.4,True,1.,4.)
F=FR(-68.2,-186.75,'N',2.45);F.box('zu_dgrey',-2.2,-.2,-.05,0,1.0,2.5,'xXyzZ');F.quad('zt_cafe',(-2.1,-.055,1.1),(1.8,0,0),(0,0,1.3),uv=(0,.1,.4,.6));F.box('shutterw',.5,2.1,-.05,0,0,2.4,'xXyZ',uvm=1.92);at(F,'cafe',1.3,2.55,.7,.7,-.06)
q_=C(-67.,-201.);B.lathe('zu_white',*q_,[(3.1,6.5),(3.1,9.3)],36,res=.4);B.lathe('zt_roof',*q_,[(3.1,9.3),(.001,9.4)],36)
def cafeset(u,v,z,rg):
    x,y=C(u,v);B.lathe('zu_black',x,y,[(.36,z+.70),(.36,z+.73),(.001,z+.73)],16);B.tube('zu_black',[(x,y,z),(x,y,z+.7)],.03,6);a0=rg.uniform(0,6)
    for k in range(3):
        a=a0+k*2.09;p=np.array([x+.72*np.cos(a),y+.72*np.sin(a)]);d=np.array([np.cos(a),np.sin(a)]);t=np.array([-d[1],d[0]]);B.box('zu_black',(*p,z+.42),d*.2,t*.2,.03);[B.tube('zu_black',[(*(p+d*.18*s+t*.18*w),z),(*(p+d*.18*s+t*.18*w),z+(.42 if s<0 else .85))],.013,4) for s in(-1,1) for w in(-1,1)]
        for h in(.58,.70,.82):B.tube('zu_black',[(*(p+d*.18-t*.18),z+h),(*(p+d*.18+t*.18),z+h)],.016,4)
rg1=np.random.default_rng(3)
for u,v in((-73.4,-148.6),(-70.4,-147.6),(-71.2,-181.4),(-69.4,-183.8),(-67.4,-181.6),(-66.6,-184.6)):cafeset(u,v,2.4,rg1)
hedge(box(-64.9,-184.8,-64.1,-180.),2.4,3.5,5)
# 길 동쪽의 낮은 담과 울타리(선로 쪽)
CAP=PG([(-65.05,-150.),(-61.35,-150.),(-61.2,-179.6),(-60.4,-195.),(-57.1,-216.),(-50.6,-250.),(-44.,-282.4),(-47.4,-282.4),(-51.5,-262.),(-53.4,-250.),(-58.,-226.),(-61.6,-205.),(-63.6,-186.)]);bed(CAP,2.8,'zt_mosaic',1.,'zt_ivy',cov=5.,seed=14,zmin=1.4)
hedge(PG([(-64.6,-150.4),(-63.5,-150.4),(-62.9,-186.),(-63.5,-186.)]),2.7,3.75,6,dens=14.);wrail([(-61.5,-150.1),(-61.35,-179.5),(-60.55,-195.),(-57.3,-216.),(-50.8,-250.),(-44.2,-282.3)],cst(2.8),1.1)
# 큰 나무 화단
ZTB=cst(2.55);bed(TB,ZTB,'zt_mosaic',1.,'zt_ivy',cov=1.,seed=15,zmin=1.4)
def hump(poly,z0,h,mat,seed,dens=11.,w=1.6):
    """가운데가 솟은 관목 덤불"""
    ln=poly.exterior;zf=lambda u,v:z0+h*ss_(np.array([poly.boundary.distance(Point(a,b)) for a,b in zip(np.ravel(u),np.ravel(v))]).reshape(np.shape(u))/w)
    gflat(mat,poly,zf,0.,.5,1.8,cell=1.6);cover(poly,zf,mat,dens,.18,.08,seed)
ss_=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
hump(TB.buffer(-.3),2.45,1.05,'zt_leaf',16,16.)
for i,(u,v,h,r,m_) in enumerate(((-66.6,-220.5,9.5,3.4,'zt_leaf'),(-65.4,-227.,10.5,3.6,'zt_leaf2'),(-66.2,-234.,10.,3.4,'zt_leaf'),(-64.8,-241.,10.5,3.6,'zt_leaf2'),(-65.,-248.5,9.,3.,'zt_leaf'),(-61.4,-223.,8.,3.2,'zt_leaf'),(-60.,-231.,7.5,3.,'zt_leaf'),(-58.6,-239.5,8.,3.2,'zt_leaf'),(-57.6,-248.,7.5,3.,'zt_leaf2'),(-58.,-257.,8.,3.2,'zt_leaf'),(-62.4,-216.5,6.,2.4,'zt_leaf'))):tree(u,v,h,r,60+i,m_,3.2,.17 if h<9 else .22,.62,low=.34 if h>9 else .25)
hedge(PG([(-61.6,-254.8),(-56.,-254.8),(-55.9,-256.4),(-61.7,-256.4)]),2.5,3.5,7)
# 서쪽 가장자리: 생울타리, 화단, 나무
def wbed(P_,z,hz,seed,strip_=1.2):
    bed(P_,z,'zt_mosaic',1.,'zt_ivy',cov=14.,seed=seed,zmin=.4);h=P_.buffer(-.35);b=P_.bounds
    if hz:hedge(h.intersection(box(b[0],b[1],b[0]+strip_+.6,b[3])),float(z)-.1,hz,seed+1,dens=13.)
wbed(box(-88.3,-150.,-84.55,-139.4),2.35,3.6,40);wbed(PG([(-87.6,-157.4),(-84.05,-157.4),(-82.35,-172.),(-82.25,-185.5),(-87.6,-185.5)]),2.55,4.4,41,2.2);wbed(PG([(-87.5,-191.7),(-82.55,-191.7),(-80.05,-200.),(-78.65,-210.),(-78.85,-219.5),(-87.5,-221.)]),2.6,4.4,42,3.6)
hedge(PG([(-84.2,-160.),(-83.3,-160.),(-83.1,-185.),(-84.,-185.)]),2.4,3.0,43)
B.lathe('zu_pot',*C(-79.9,-223.),[(2.6,1.9),(2.6,3.0),(2.35,3.0),(2.35,2.85)],36,res=.25);c=np.array(RPT.exterior.coords);[solid(a,b,1.8,5.) for a,b in zip(c,c[1:])];sol(RPT);x_,y_=C(-79.9,-223.);B.lathe('zt_ivy',x_,y_,[(2.36,2.88),(1.2,3.15),(.001,3.2)],24,uvm=1.8);q=scat(Point(-79.9,-223.).buffer(2.3),20.,rg1);leafs('zt_ivy',np.c_[C(q[:,0],q[:,1]),2.95+.25*(1-np.hypot(q[:,0]+79.9,q[:,1]+223.)/2.3)],np.tile([0,0,1.],(len(q),1)),.2,rg1);tree(-79.9,-223.,8.5,3.3,80,'zt_leaf',3.,.30,.75,low=.42)
for a,b,k in(((-81.,-256.),(-76.4,-264.2),44),((-81.2,-264.8),(-75.4,-272.4),45)):P_=PG([(a[0],a[1]),(b[0],a[1]),(b[0]+.8 if k==44 else b[0],b[1]),(a[0],b[1])]);wbed(P_,2.4,0,k);[clump(('zt_leaf','zt_leaf2')[i%2],(*C(u,v),2.7),.7,.7,150,rg1,.11) for i,(u,v) in enumerate(scat(P_.buffer(-.7),.5,rg1))]
for i,(u,v) in enumerate(((-78.6,-259.6),(-78.4,-268.6))):tree(u,v,7.5,2.9,90+i,'zt_leaf',2.4,.2,.75)
solid((-83.,-255.45),(-76.2,-255.65),1.5,4.5);solid((-75.2,-272.7),(-82.,-272.9),.9,4.5)
wbed(PG([(-75.6,-284.2),(-71.65,-283.7),(-71.35,-296.),(-70.35,-304.),(-70.35,-317.5),(-74.4,-317.5),(-75.4,-300.)]),2.0,2.9,46,3.)
for i,v in enumerate((-287.,-293.,-302.,-307.6,-313.)):tree(-73.,v,5.6,2.2,100+i,('zt_conif','zt_leaf')[i%2],1.9,.16,.9,'zt_conif',low=.22)
wbed(PL_,1.95,0,47);hedge(PL_.buffer(-.4),1.85,2.75,48)
for i,(u,v) in enumerate(((-60.2,-299.6),(-59.8,-305.4),(-59.4,-311.4))):tree(u,v,7.6,3.,110+i,'zt_leaf2',1.9,.17,.75,low=.36)
# 끝을 막는 울타리와 바깥 가장자리 벽
closed((-76.,-329.9),(-57.2,-329.9),zT);CR=[(a,b) for a,b in zip(CORE,CORE[1:])]
def side(a,b,m,h,um=1.):
    hh=nrm_out(b,a);hh=(-hh[0],-hh[1]) if 0 else hh;edge(m,a,b,lambda u,v:np.full(np.shape(u),-.4),h,hh,um,.35);solid(a,b,-.4,5.)
# 큰길 쪽(북서)의 승강 계단 옆벽과 낮은 건물
bx('zu_wpanel',-84.4,-80.,-99.,-80.2,-.4,3.4,'NESWT',.35,(2.4,1.6));solid((-79.95,-80.2),(-79.95,-99.),-.3,5.);solid((-84.6,-99.02),(-79.9,-99.02),-.3,5.);grail([(-80.1,-80.4),(-80.1,-98.8)],cst(3.4),1.1,solid_=False);closed((-78.1,-78.45),(-79.9,-80.2),zT)
wbed(PG([(-88.,-112.6),(-88.,-99.),(-84.65,-99.),(-84.65,-112.6)]),1.7,2.9,49)
# 나무 기둥과 유리의 이층 가게
KB_=orient(PG([(-90.2,-113.),(-84.6,-112.6),(-81.,-115.4),(-80.9,-126.),(-83.2,-134.8),(-88.2,-135.6)]));c=np.array(KB_.exterior.coords)
for a,b in zip(c,c[1:]):
    h=nrm_out(a,b);L=np.hypot(*(b-a))
    if h[0]<-.7:wall('zu_wpanel',a,b,-.4,8.6,h,.5,(2.4,1.6),False);continue
    wall('zt_in',a,b,1.4,4.6,h,None,(5.6,3.2),False,4.6,3.);wall('zu_glassd',a,b,5.4,8.4,h,.5,(4.,3.),False);wall('zu_white',a,b,8.4,9.0,h,.5,3.,False);wall('zt_cumaru',a,b,4.6,5.4,h,.3,1.2,False);wall('zt_dark',a,b,.4,1.4,h,.3,1.,False)
    for p,q in split(a,b,.9):o=p+np.array(h)*.14;bb=np.array(h)*.12;d=(q-p)/np.hypot(*(q-p))*.05;q4('zt_cumaru',[(*(o-d),1.2),(*(o+d),1.2),(*(o+d),8.4),(*(o-d),8.4)],(*h,0),None,None,1.);[q4('zt_cumaru',[(*(o+d*s),1.2),(*(o+d*s-bb),1.2),(*(o+d*s-bb),8.4),(*(o+d*s),8.4)],(*(d*s*20),0),None,None,1.) for s in(-1,1)]
flat('zt_roof',KB_,9.,True,1.,4.);F=FR(-80.75,-121.,'E',4.65);at(F,'s7',0,.05,4.6,.66,-.02,True)
AP=PG([(-84.6,-112.6),(-81.,-115.4),(-79.6,-117.),(-79.8,-126.),(-82.2,-131.),(-83.,-135.),(-83.2,-134.8),(-80.9,-126.),(-81.,-115.4)]).buffer(0);bed(AP,1.45,'zt_mosaic',1.,'zt_dark',cov=.001,seed=50,zmin=.5) if 0 else None
APR=orient(PG([(-81.,-115.4),(-80.9,-126.),(-83.2,-134.8),(-83.,-135.),(-82.2,-131.),(-79.8,-126.),(-79.6,-117.)]));pave('zu_pinks',APR,cst(1.42),1.6,.3,False);c=np.array(APR.exterior.coords)
for a,b in zip(c,c[1:]):
    h=nrm_out(a,b)
    if h[0]>.3 or a[0]>-79.9 and b[0]>-79.9:wall('zu_pinks',a,b,.4,1.42,h,.3,1.6,False)
def bnds(P_,h):
    for a,b in zip(P_,P_[1:]):solid(a,b,-.4,h)
bnds([(-84.6,-112.6),(-81.,-115.4),(-79.6,-117.),(-79.8,-126.),(-82.2,-131.),(-83.,-135.),(-86.5,-136.),(-86.5,-139.3),(-84.5,-139.3)],6.);bnds([(-87.6,-150.),(-87.6,-157.3)],6.);bnds([(-86.,-185.6),(-86.,-191.6)],7.);bnds([(-78.85,-219.5),(-79.,-231.3),(-79.7,-232.),(-79.9,-246.),(-83.,-247.),(-83.,-255.4)],7.);bnds([(-82.,-272.8),(-82.,-279.),(-80.,-279.),(-80.,-283.4),(-71.6,-283.6)],6.);bnds([(-70.3,-317.6),(-76.,-317.6),(-76.,-330.)],6.)
wbed(PG([(-88.2,-139.3),(-88.2,-135.7),(-83.,-135.1),(-86.55,-136.),(-86.55,-139.3)]).buffer(0),2.2,0,51)
# 건물로 오르는 넓은 계단들(막힘)
def upst(u0,D,v0,v1,z0,n,r=.15,t=.34):
    for i in range(n):a=u0+D*i*t;z=z0+i*r;q4('zt_pavb',[(a,v0,z),(a,v1,z),(a,v1,z+r),(a,v0,z+r)],(-D,0,0),.3,None,3.);q4('zt_pavb',[(a,v0,z+r),(a+D*(t if i<n-1 else 8.),v0,z+r),(a+D*(t if i<n-1 else 8.),v1,z+r),(a,v1,z+r)],(0,0,1),.3,None,3.)
upst(-79.75,-1,-246.6,-231.6,2.,6);upst(-86.,-1,-191.6,-185.6,2.,10);upst(-87.6,-1,-157.3,-150.,1.6,10)
for v in(-233.,-245.6):B.tube('steel',M([(-79.6,v,2.86),(-81.6,v,3.76),(-84.,v,3.76)]),.025,8);[B.tube('steel',M([(u,v,z),(u,v,z+.86)]),.02,6) for u,z in((-79.7,2.),(-81.6,2.9),(-83.9,2.9))]
wall('zu_conc',(-83.05,-247.),(-83.05,-255.4),1.5,3.1,(1,0),.3,3.,False);grail([(-82.1,-279.),(-82.1,-272.9)],zT,solid_=False);wall('zu_wpanel',(-80.05,-283.4),(-80.05,-279.),1.,4.5,(1,0),.4,(2.4,1.6),False);wall('zu_wpanel',(-82.,-279.05),(-80.,-279.05),1.,4.5,(0,1),.4,(2.4,1.6),False);wbed(PG([(-79.9,-283.5),(-71.7,-283.7),(-75.6,-284.2),(-79.9,-285.5)]).buffer(0),2.,3.,52);wall('zt_curt',(-76.05,-317.55),(-76.05,-330.),.1,8.,(1,0),.6,8.,False);wall('zt_curt',(-74.4,-317.55),(-76.05,-317.55),.1,8.,(0,-1),.6,8.,False)
# 등과 표지
for v in np.arange(-146,-256,-13.):lampS(-81.6 if v>-190 and v<-158 else -79.4 if v<-196 and v>-220 else -83.9,v) if v>-150 or -190<v<-158 or -219<v<-196 else None
for u,v in((-67.8,-113.8),(-70.6,-140.),(-69.2,-222.),(-62.6,-258.),(-61.2,-292.),(-61.9,-309.)):lampS(u-1.0,v)
F=FR(-70.8,-138.4,'N',1.6);[F.box('zt_metal',x-.04,x+.04,-.04,.04,0,2.4,'xXyYzZ') for x in(-1.1,1.1)];F.box('zu_white',-1.15,1.15,-.05,.05,1.3,2.35,'xXyYzZ');at(F,'plate',0,1.55,2.1,.51,-.055);G_=FR(-70.8,-138.4,'S',1.6);at(G_,'plate',0,1.55,2.1,.51,-.055);sol(box(-72.1,-138.5,-69.6,-138.3));solid((-72.,-138.4),(-69.7,-138.4),1.,4.)
# ==================== 4. 한 단 높은 마당, 넓은 계단, 남쪽 건물
pave('zu_beige',RT,cst(2.4),3.6,.3)
with frame((-62.1,-272.),4.16):stairs(.02,1,-22.07,-.02,1.23,2.4,.26)
stairs(-54.4,1,-294.,-282.4,2.4,3.85,.30)
edge('zt_mosaic',(-62.1,-272.),(-60.2,-272.),1.1,2.5,(0,1));bed(PG([(-61.9,-262.1),(-60.15,-262.1),(-60.3,-271.95),(-62.05,-271.95)]),2.75,'zt_mosaic',1.,'zt_leaf',cov=18.,seed=53,zmin=1.);solid((-60.1,-262.2),(-55.6,-262.2),1.5,5.);solid((-62.1,-272.),(-60.3,-272.),1.,5.)
wall('zu_beige',(-60.45,-294.),(-52.,-294.),1.,2.4,(0,-1),.3,3.6,False);wall('zu_beige',(-54.4,-294.),(-46.,-294.),2.3,3.85,(0,-1),.3,3.6,False)
grail([(-58.6,-293.95),(-54.4,-293.95)],cst(2.4));grail([(-54.4,-293.95),(-51.7,-293.95),(-46.05,-294.15),(-46.05,-315.9)],lambda u,v:np.where(np.asarray(u)<-51.9,2.4+(np.asarray(u,float)+54.4)*.58,3.85),mat='steel');solline(-54.4,-52.,-294.05,-293.9)
SHB=orient(PG([(-55.45,-262.),(-51.9,-262.),(-45.2,-282.35),(-54.25,-282.35)]));c=np.array(SHB.exterior.coords)
for a,b in zip(c,c[1:]):h=nrm_out(a,b);wall('zu_wpanel' if h[0]>-.5 else 'zt_curt',a,b,2.2,9.4,h,.5,(2.4,1.6) if h[0]>-.5 else 8.,False,step=6.);solid(tuple(a),tuple(b),2.,6.)
flat('zt_roof',SHB,9.4,True,1.,4.);bx('zu_white',-56.4,-53.6,-281.6,-263.,5.2,5.5,'NSWTD',.3,3.);solid((-54.3,-282.42),(-43.4,-282.42),2.,6.5);wall('zu_concp' if 0 else 'zu_beige',(-54.25,-282.4),(-45.2,-282.4),3.6,9.4,(0,-1),.4,3.6,False)
for v in(-266.,-272.,-278.):fsign(-55.2,v,'W',('p2','p0','p1')[int(-v)%3],3.2,1.1,1.55,True)
SHS=box(-57.,-334.,-46.6,-307.2)
for a,b,h in(((-57.,-307.2),(-57.,-334.),(-1,0)),((-46.6,-307.2),(-57.,-307.2),(0,1)),((-46.6,-334.),(-46.6,-307.2),(1,0))):wall('zt_in' if h!=(1,0) else 'zu_wpanel',a,b,.6,3.6,h,None if h!=(1,0) else .5,(5.6,3.2),False,3.6,3.);wall('zu_black',a,b,3.6,4.6,h,.4,1.,False);wall('zu_glassd',a,b,4.6,7.4,h,.5,(4.,3.),False);wall('zu_black',a,b,7.4,8.4,h,.4,1.,False);wall('zu_dgrey',a,b,-.2,.62,h,.3,1.,False);solid(a,b,-.4,5.)
flat('zt_roof',SHS,8.4,True,1.,4.);F=FR(-57.05,-320.,'W',3.7);at(F,'s4',0,.0,4.,.86,-.02,True);F=FR(-52.,-307.15,'N',3.7);at(F,'s4',0,.0,4.,.86,-.02,True)
bed(PG([(-49.6,-294.1),(-47.6,-294.1),(-47.6,-307.1),(-49.6,-307.1)]),2.2,'zt_mosaic',1.,'zt_leaf',cov=18.,seed=54,zmin=.3)
# 막힌 계단 둘레의 바닥(걷는 곳과 건물 사이)
pave('zt_pave',box(-85.4,-265.,-78.,-191.6).difference(unary_union([TWF.buffer(.02),PG([(-87.5,-191.7),(-82.55,-191.7),(-80.05,-200.),(-78.65,-210.),(-78.85,-219.5),(-87.5,-221.)])])),cst(1.97),2.1,.4,False)
