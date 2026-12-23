# ==================== 2. 바깥 광장
# 붉은 갈색 경사 나무 바닥과 그 남쪽의 긴 띠 의자
pave('zt_red',RR,zR,2.,.25)
BN=[(-46.6,-166.6),(-42.,-168.2),(-37.5,-169.9),(-32.5,-171.3),(-28.,-172.3),(-23.,-173.1),(-16.,-173.9),(-11.5,-174.6)]
bed(PG([(-44.6,-162.35),(-36.,-162.35),(-28.3,-163.85),(-26.8,-163.45),(-30.1,-160.75),(-44.6,-160.75)]),1.35,'zu_beige',3.6,cov=12.,seed=4) if 0 else None
P4_=PG([(-37.9,-162.3),(-36.,-162.3),(-28.4,-163.8),(-27.,-163.4),(-30.2,-160.75),(-37.9,-160.75)]);bed(P4_,lambda u,v:np.maximum(zR(u,-162.4)+.25,.75),'zu_beige',3.6,cov=14.,seed=4)
for i,(u,v) in enumerate(((-36.6,-161.6),(-34.2,-161.7),(-31.6,-162.2))):thin(u,v,3.6,1.1,310+i,'zt_leaf2',float(max(zR(u,-162.4),.5))+.2,170,4)
# 남쪽 화단(풀, 관목, 어린 나무)과 띠 의자
G1=PG(BN[:]+[(-10.7,-177.7),(-6.3,-178.35),(-6.3,-186.7),(-15.1,-185.7),(-15.1,-177.6),(-23.,-176.5),(-35.,-174.8),(-41.5,-172.8),(-45.8,-169.7),(-47.5,-168.)]);assert G1.is_valid
ZG1=lambda u,v:ip(u,[(-47,2.35),(-43,2.0),(-38,1.65),(-30,1.55),(-6,1.5)])+0*np.asarray(v,float);bed(G1,ZG1,'zt_dark',1.,'zt_ivy',cov=15.,seed=6,rim=.12)
def bband(P,z0f,h=.44):
    """검은 살과 흰 판의 긴 의자(광장과 경사로 쪽)"""
    for a,b in zip(P,P[1:]):
        n=np.array(nrm_out(b,a))
        for p,q in split(a,b,2.4):
            z=[float(z0f(*p)),float(z0f(*q))];t=[max(z[0]+h,1.0),max(z[1]+h,1.0)];o=n*.62
            q4('zu_white',[(*p,t[0]),(*q,t[1]),(*(q+o),t[1]),(*(p+o),t[0])],(0,0,1),.25,None,1.);q4('zu_black',[(*(p+o*.9),z[0]),(*(q+o*.9),z[1]),(*(q+o*.9),t[1]),(*(p+o*.9),t[0])],(*n,0),.25);q4('zu_white',[(*(p+o),t[0]-.07),(*(q+o),t[1]-.07),(*(q+o),t[1]),(*(p+o),t[0])],(*n,0),.25)
            for k in np.arange(0,1,.12):c=p*(1-k)+q*k+o*.95;zz=z[0]*(1-k)+z[1]*k;B.tube('zu_grey',M([(*c,zz),(*c,t[0]*(1-k)+t[1]*k-.07)]),.02,4)
            solid(tuple(p+o),tuple(q+o),min(z)-.2,max(t)+1.4)
        g=PG([tuple(a),tuple(b),tuple(np.array(b)+n*.62),tuple(np.array(a)+n*.62)]);sol(orient(g))
bband(BN[:5],lambda u,v:zR(u,v+.4));bband(BN[4:],lambda u,v:zH(u,v))
rg0=np.random.default_rng(21)
def grass(q,z0,h,mat,n=26):
    for (u,v) in q:
        z=float(z0(u,v))-.1 if callable(z0) else z0
        x,y=C(u,v);a=rg0.uniform(0,6.283,n);l=h*rg0.uniform(.6,1.15,n);t=rg0.uniform(.15,.5,n);d=np.stack([np.cos(a),np.sin(a)],1);P0=np.c_[np.full(n,x),np.full(n,y),np.full(n,z)]+np.c_[d*.05,np.zeros(n)];P1_=P0+np.c_[d*(t*l)[:,None]*.5,l*.75];P2_=P0+np.c_[d*(t*l)[:,None]*1.3,l];w=np.c_[-d[:,1],d[:,0],np.zeros(n)]*.022
        V=np.stack([P0-w,P0+w,P1_+w,P1_-w,P2_],1).reshape(-1,3);N=np.repeat(np.c_[d*.5,np.ones(n)],5,0);N/=np.linalg.norm(N,axis=1,keepdims=True);i=np.arange(n)[:,None]*5;f=np.concatenate([i+[0,1,2],i+[0,2,3],i+[3,2,4],i+[0,2,1],i+[0,3,2],i+[3,4,2]]);B.add(mat,V,N,np.tile([[0,0],[.05,0],[.05,.3],[0,.3],[.02,.5]],(n,1)),None,f)
q=scat(G1.buffer(-.5),1.1,rg0);grass(q[::2],ZG1,.95,'zt_leaf2');grass(q[1::4],ZG1,1.2,'zt_leaf')
for i,(u,v) in enumerate(q[3::9]):clump(('zt_leaf','zt_leaf2','zt_ivy')[i%3],(*C(u,v),float(ZG1(u,v))+.2),.55,.7,110,rg0,.10)
for i,(u,v,h,m_) in enumerate(((-39.,-172.,4.2,'zt_aut'),(-30.5,-173.8,3.8,'zt_aut'),(-20.,-175.2,4.4,'zt_leaf2'),(-12.8,-180.5,4.8,'zt_leaf2'),(-8.6,-183.4,4.,'zt_leaf'))):thin(u,v,h,1.5,330+i,m_,float(ZG1(u,v))-.1,260,4)
# 서쪽 위 광장의 돌바닥, 울타리, 나무 계단과 나무 벽
def lines_(P,z,mat='zu_grey',w=.05):
    for a,b in zip(P,P[1:]):strip(mat,a,b,w,z,1.,dz=.005,res=.5)
lines_([(-56.8,-160.),(-48.2,-171.)],zT);lines_([(-61.2,-164.),(-50.,-164.)],zT);thin(-55.8,-165.2,6.2,1.5,349,'zt_leaf2',2.2,330,5);sol(Point(-55.8,-165.2).buffer(.32,quad_segs=2));q=np.array(Point(-55.8,-165.2).buffer(.25,quad_segs=2).exterior.coords);[solid(a,b,2.,4.6) for a,b in zip(q,q[1:])];pave('zt_dark',Point(-55.8,-165.2).buffer(.45),zT,1.,.3,False,.006)
FN=PG([(-61.1,-171.4),(-54.1,-171.4),(-47.,-179.6),(-61.1,-179.6)])
for a,b in zip(list(FN.exterior.coords),list(FN.exterior.coords)[1:]):
    if a[1]<-179.5 and b[1]<-179.5 or a[0]<-61 and b[0]<-61:continue
    h=nrm_out(*((a,b) if FN.exterior.is_ccw else (b,a)));wall('zu_white',a,b,2.1,4.6,h,.25,(1.8,2.5),True,2.1,3.6);bx('zu_white',0,0,0,0,0,0,'')
for u in(-57.8,-55.):fsign(u,-171.38,'N','work',3.1,.6,.6,fr=None,th=.01)
for i in range(6):q=2.1+i*.42;fsign(-54.4,-171.37,'N','arr',q,.01,.01,fr=None) if 0 else None;bx('dgreen',-54.5,-54.2,-171.41,-171.36,q,q+.21,'N')
for u,v in((-59.,-174.),(-55.6,-176.),(-57.8,-177.4),(-52.6,-177.8)):thin(u,v,4.6,1.5,int(400-u),'zt_leaf',2.1,260,5)
flat('zt_ivy',FN,2.05,True,.6,1.8)
G2=PG([(-54.,-171.25),(-50.95,-171.25),(-49.15,-173.05),(-42.7,-179.55),(-46.9,-179.55)]);bed(G2,2.75,'zt_cumaru',1.2,'zt_ivy',cov=16.,seed=8,rim=.3,rimm='zt_cumaru',zmin=.9)
q=scat(G2.buffer(-.6),1.6,rg0);grass(q[::2],2.6,.9,'zt_leaf2');[clump(('zt_leaf','zt_ivy')[i%2],(*C(u,v),2.95),.6,.75,120,rg0,.11) for i,(u,v) in enumerate(q[1::3])]
thin(-49.6,-175.4,5.4,2.2,350,'zt_aut',2.6,300,5);thin(-47.4,-178.,4.6,1.8,351,'zt_leaf',2.6,260,4)
B.tube('steel',M([(-50.6,-171.5,3.15),(-48.95,-173.15,2.25),(-42.9,-179.2,2.05)]),.025,8);[B.tube('steel',M([(u,v,z-.95),(u,v,z)]),.02,6) for u,v,z in((-50.5,-171.6,3.1),(-48.8,-173.3,2.25),(-45.8,-176.3,2.15),(-43.,-179.1,2.05))]
with frame((-50.9,-171.2),-45.):
    n=6;L_=4.53
    for i in range(n):
        s0=i*.42;z=2.2-(i+1)*.95/n;q4('zt_brown',[(s0,0,z),(s0,L_,z),(s0,L_,z+.95/n),(s0,0,z+.95/n)],(1,0,0),.2,None,2.);q4('zt_brown',[(s0,0,z),(s0+.42 if i<n-1 else 2.55,0,z),(s0+.42 if i<n-1 else 2.55,L_,z),(s0,L_,z)],(0,0,1),.2,None,2.);q4('zt_globe',[(s0+.02,0.05,z+.95/n-.03),(s0+.02,L_-.05,z+.95/n-.03),(s0+.02,L_-.05,z+.95/n-.05),(s0+.02,.05,z+.95/n-.05)],(1,0,0)) if 0 else None
    R=M([(0,0,2.2),(0,L_,2.2),(2.1,L_,1.25),(2.1,0,1.25),(2.6,L_,1.25),(2.6,0,1.25)]);B.col.append(np.array([R[[0,1,2]],R[[0,2,3]],R[[3,2,4]],R[[3,4,5]]]))
pave('zt_brown',PW,zP,2.,.25);pave('zu_beige',SP,cst(.5),3.6,.25);pave('zt_brown',TD_,cst(1.15),2.,.25)
grail([(-42.6,-179.5),(-26.8,-179.5)],zP);grail([(-26.75,-179.6),(-26.75,-189.25),(33.15,-189.25),(33.15,-186.8)],cst(.5))
for a,b,z in(((-61.,-179.6),(-26.8,-179.6),1.),((-26.8,-179.6),(-26.8,-189.4),.5),((-26.8,-189.4),(33.3,-189.4),.5),((33.3,-189.4),(33.3,-179.7),.5),((33.3,-179.7),(64.5,-179.7),.3)):h=nrm_out(a,b);wall('zu_white',a,b,-1.6,z,h,.4,3.,False,step=8.)
flat('zu_dgrey',PG([(-61.,-179.6),(-26.8,-179.6),(-26.8,-189.4),(33.3,-189.4),(33.3,-179.7),(64.5,-179.7),(66,-130.),(-57,-130.)]),-1.6,False,1.5,3.)
# 둥근 의자
def ringseat(u,v,r0,r1,z,h=.42):
    p=C(u,v);B.lathe('zt_cumaru',*p,[(r0,z),(r0,z+h)],40,inward=True);B.lathe('zt_cumaru',*p,[(r1,z),(r1,z+h)],40);B.lathe('zt_cumaru',*p,[(r1,z+h),(r0,z+h)],40);g=Point(u,v).buffer(r1,quad_segs=8);sol(g);c=np.array(g.exterior.coords);[solid(a,b,z-.2,z+1.6) for a,b in zip(c,c[1:])]
ringseat(-20.3,-183.6,1.5,2.1,.5);thin(-20.3,-183.6,5.,1.7,360,'zt_leaf2',.5,300,5);B.lathe('zt_core',*C(-20.3,-183.6),[(1.4,.55),(.001,.6)],20)
# 계단식 나무 자리
with frame(tuple(A0),np.degrees(np.arctan2(_p[1],_p[0]))):
    LT=18.3
    for a,b in((0.,6.6),(10.6,LT)):
        for i in range(3):
            s0=.0+i*.83;z=.15+(i+1)*.333;q4('zt_dark',[(s0,a,0.),(s0,b,0.),(s0,b,z),(s0,a,z)],(-1,0,0),.2,None,1.);q4('zt_brown',[(s0,a,z),(s0+(.83 if i<2 else .86),a,z),(s0+(.83 if i<2 else .86),b,z),(s0,b,z)],(0,0,1),.2,None,2.);solid((s0,a),(s0,b),-.2,z+1.4)
        for e in(a,b):solid((0,e),(2.5,e),-.2,2.6)
        for e,h in((a,-1),(b,1)):q4('zt_dark',[(0,e,0.),(2.5,e,0.),(2.5,e,1.15),(0,e,1.15)],(0,h,0),.2);solid((2.5,a),(2.5,b),1.,2.6) if e==a else None
        sol(box(-.01,a,2.5,b))
    stairs(.1,1,6.6,10.6,.25,1.15,.42)
# 뒤쪽 낮은 계단과 긴 의자
with frame((-.3,-186.8),90.):stairs(.1,1,-17.6,0.,.5,1.15,.36)
grail([(-.35,-178.4),(-.35,-185.4)],cst(1.15));grail([(17.35,-175.),(17.35,-185.4)],cst(1.15))
for u in(2.,5.2,8.4,11.6):bx('zt_cumaru',u,u+2.6,-182.4,-181.9,1.55,1.63,'NSEWTD',None,1.);[bx('zu_black',k-.04,k+.04,-182.35,-181.95,1.15,1.55,'NSEW') for k in(u+.3,u+2.3)];sol(box(u,-182.4,u+2.6,-181.9));solid((u,-182.15),(u+2.6,-182.15),1.,2.8);solid((u,-182.4),(u+2.6,-182.4),1.,2.8);solid((u,-181.9),(u+2.6,-181.9),1.,2.8)
# 받침 위의 둥근 조각(지어낸 것)과 기둥 안내
ST=box(-6.2,-186.7,-2.6,-178.35);bed(ST,2.0,'zu_beige',3.6,'zu_beige',cov=0.001,seed=9);x_,y_=C(-4.4,-181.6);a=np.linspace(0,2*np.pi,49);B.tube('zt_brz',[(x_+1.15*np.cos(t)*np.cos(AJ+.5),y_+1.15*np.cos(t)*np.sin(AJ+.5),3.4+1.15*np.sin(t)) for t in a],.17,12);ball('zt_brz',(x_,y_,3.4),.42,1.,np.random.default_rng(1),18,11);B.lathe('zt_granite',x_,y_,[(.7,1.9),(.6,2.15),(.001,2.15)],24)
def totem(u,v,z,ds='NS'):
    x,y=C(u,v)
    for d in 'NSEW':F=FR(u,v,d,z);F.box('zu_dgrey',-.55,.55,-.55,-.5,0,3.3,'xXyzZ');at(F,'totem',0,.1,1.,3.1,-.56,True)
    sol(box(u-.6,v-.6,u+.6,v+.6));[solid(p,q,z-.2,z+3.) for p,q in(((u-.55,v-.55),(u+.55,v-.55)),((u+.55,v-.55),(u+.55,v+.55)),((u+.55,v+.55),(u-.55,v+.55)),((u-.55,v+.55),(u-.55,v-.55)))]
totem(-14.5,-171.2,.25)
# 동쪽 화단: 부채꼴과 긴 화단
G4=PG([(17.45,-173.25),(62.,-173.25),(62.,-179.55),(33.35,-179.55),(33.35,-186.7),(17.45,-186.7)]);bed(G4,1.3,'zu_beige',3.6,'zt_ivy',cov=12.,seed=11,rim=.25)
q=scat(G4.buffer(-.7),.55,rg0);grass(q[::3],1.2,.9,'zt_leaf2');[clump(('zt_leaf','zt_leaf2','zt_ivy')[i%3],(*C(u,v),1.45),.6,.72,120,rg0,.11) for i,(u,v) in enumerate(q[1::3])]
for i,(u,v,h,m_) in enumerate(((21.,-176.4,5.2,'zt_leaf2'),(26.5,-181.,4.4,'zt_aut'),(38.,-176.6,4.,'zt_leaf2'),(46.,-176.2,4.4,'zt_leaf'),(54.5,-176.6,4.,'zt_aut'),(30.5,-184.4,4.2,'zt_leaf'))):thin(u,v,h,1.6,370+i,m_,1.2,260,4)
grail([(62.1,-179.5),(64.35,-179.5)],zH);solid((62.,-173.2),(62.,-179.6),-1.,2.8)
# 긴 탁자와 의자(사진의 나무 탁자)
for i,(u,v) in enumerate(((-18.,-168.6),(-18.,-170.6),(-3.,-168.4))):
    for dv,w,z in((0,.32,.74),(-.62,.14,.44),(.62,.14,.44)):bx('zt_cumaru',u-1.1,u+1.1,v+dv-w,v+dv+w,.25+z-.04,.25+z,'NSEWTD',None,1.);[bx('zu_dgrey',u+k-.03,u+k+.03,v+dv-w*.8,v+dv+w*.8,.25,.25+z-.04,'NSEW') for k in(-.85,.85)]
    g=box(u-1.15,v-.8,u+1.15,v+.8);sol(g);c=np.array(g.exterior.coords);[solid(a,b,0,1.9) for a,b in zip(c,c[1:])]
# 유리 난간의 3층 계단(서쪽, 닫힘)과 동쪽 계단(닫힘)
def bigst(u0,u1,v0,v1,z0,z1,D,full=False):
    n=int(round((z1-z0)/.165));L=(u1-u0)/n;dz=(z1-z0)/n
    for i in range(n):
        u=u0+i*L;z=z0+i*dz;q4('zu_beige',[(u,v0,z),(u,v1,z),(u,v1,z+dz),(u,v0,z+dz)],(-D,0,0),.3,None,3.6);q4('zu_beige',[(u,v0,z+dz),(u+L,v0,z+dz),(u+L,v1,z+dz),(u,v1,z+dz)],(0,0,1),.3,None,3.6)
    zl=lambda u:z0+(z1-z0)*(u-u0)/(u1-u0)
    for v,h in((v0,-1),(v1,1)):
        for p,q in split((u0,v),(u1,v),3.):
            q4('zu_white',[(p[0],v,0 if full else max(0,zl(p[0])-.9)),(q[0],v,0 if full else max(0,zl(q[0])-.9)),(q[0],v,zl(q[0])+.25),(p[0],v,zl(p[0])+.25)],(0,h,0),.3,None,3.)
            for s in(1,-1):q4('kglasst',[(p[0],v+.01*s,zl(p[0])+.27),(q[0],v+.01*s,zl(q[0])+.27),(q[0],v+.01*s,zl(q[0])+1.2),(p[0],v+.01*s,zl(p[0])+1.2)],(0,s,0))
        B.tube('zt_metal',M([(u0,v,z0+1.2),(u1,v,z1+1.2)]),.04,8);[B.tube('zt_metal',M([(u,v,zl(u)+.2),(u,v,zl(u)+1.2)]),.025,6) for u in np.linspace(u0,u1,8)]
    q4('zu_white',[(u0,v0,max(0,z0-.9)),(u1,v0,z1-.9),(u1,v1,z1-.9),(u0,v1,max(0,z0-.9))],(0,0,-1),.4,None,3.,sub=(4,1))
def oldst():
    bigst(-47.35,-38.,-162.3,-159.1,2.2,6.1,1,True);wall('zu_white',(-38.,-162.3),(-38.,-159.1),0,5.9,(1,0),.3,3.,False);closed((-47.45,-162.35),(-47.45,-159.0),2.2);UST=box(-47.3,-162.32,-37.95,-159.05);sol(UST);c=np.array(UST.exterior.coords);[solid(a,b,-.2,7.) for a,b in zip(c,c[1:])]
    bigst(53.4,45.,-166.,-161.,.2,3.95,-1);bx('zu_white',40.,45.,-166.,-161.,3.75,3.95,'NSTD',.3,3.);solid_block(box(39.25,-166.,45.,-161.05),'zu_panel',3.75);g=box(45.,-166.1,53.5,-160.95);sol(g);c=np.array(g.exterior.coords);[solid(a,b,-.3,5.) for a,b in zip(c,c[1:])];closed((53.45,-166.),(53.45,-161.),zH)
    grail([(40.,-161.),(45.,-161.)],cst(3.95),solid_=False);grail([(45.,-166.),(40.,-166.)],cst(3.95),solid_=False)
def newst():
    """위층 구역의 바깥 계단 밑: 서쪽은 땅까지 막힌 흰 벽, 동쪽은 계단참 아래 상자"""
    zl=lambda u:np.interp(u,[-48.35,-45.2,-43.2,-38.4],[1.65,3.5,3.5,6.1])
    for v,h in((-162.34,-1),(-159.08,1)):
        for p,q in zip((-48.35,-45.2,-43.2),(-45.2,-43.2,-38.)):q4('zu_white',[(p,v,-.1),(q,v,-.1),(q,v,zl(q)),(p,v,zl(p))],(0,h,0),.3,None,3.)
    for p,q in zip((-48.35,-45.2,-43.2),(-45.2,-43.2,-38.)):
        for v0,v1 in((-162.34,-161.55),(-159.15,-159.08)):q4('zu_white',[(p,v0,zl(p)),(q,v0,zl(q)),(q,v1,zl(q)),(p,v1,zl(p))],(0,0,1),.3,None,3.)
    wall('zu_white',(-48.35,-162.34),(-48.35,-161.55),0,1.7,(-1,0),.3,3.,False);solid((-48.35,-162.34),(-48.35,-161.6),0,4.)
    wall('zu_white',(-38.,-162.34),(-38.,-159.08),0,6.1,(1,0),.3,3.,False);under(-162.34,-159.08,-48.3,-38.,6.6)
    solid_block(box(39.25,-166.,44.6,-161.05),'zu_panel',3.5);under(-166.35,-161.45,52.2,44.7,3.3)
newst() if BUS else oldst()
tacz([(60.5,-141.2),(62.8,-159.),(64.,-172.),(66.8,-178.)],zH)
# 가림막 아래와 조각 받침 옆의 빈 틈
pave('zu_beige',box(-61.3,-171.6,-53.9,-171.15).difference(TWF.buffer(.0)),zT,3.6,.3,False)
bx('zu_beige',-2.7,-.36,-186.,-178.75,-.2,1.15,'NT',.3,3.6)
