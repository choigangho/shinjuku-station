# ==================== 5. 선로 위 다리와 동쪽 데크
def lineat(u,k):return -282.9+(u+35.)*(-3.5/97.35) if k else -293.7+(u+41.4)*(-3.5/103.75)
BRW=BR.intersection(box(-70,-320,-41.4,-280));BRB=BR.intersection(box(-41.4,-320,70,-280));pave('zu_beige',BRW.intersection(box(-70,-294.3,-40,-280)),zB,3.6,.3);pave('zt_brown',BR.intersection(box(-46.2,-317,-41.3,-294.3)),zB,2.,.3)
def midb(d0,d1):return PG([(u,lineat(u,1)-d0) for u in(-41.4,62.4)]+[(u,lineat(u,1)-d1) for u in(62.4,-41.4)])
Wd=10.6;pave('zt_bgrey',midb(0,1.5).intersection(BRB),zB,2.,.3);pave('zt_bgrey',midb(Wd-1.5,Wd+1.).intersection(BRB),zB,2.,.3);pave('zt_white',midb(1.5,2.1),zB,3.,.3);pave('zt_white',midb(Wd-2.1,Wd-1.5),zB,3.,.3);pave('zt_bpave',midb(2.1,Wd-2.1),zB,3.,.3)
for u in np.arange(-34,60,16.):
    for o,w,m_ in((0,2.4,'zt_bgrey'),(-1.5,.5,'zt_white'),(1.5,.5,'zt_white')):strip(m_,(u+o,lineat(u,1)-.1),(u+o,lineat(u,1)-Wd+.1),w,zB,2.,BRB,.005)
def brail(P_,z,out_):
    """다리 난간: 콘크리트 턱, 세로 기둥, 가로 살, 위쪽 투명 판"""
    for a,b in zip(P_,P_[1:]):
        n=np.array(nrm_out(a,b))*(1 if out_>0 else -1)
        for p,q in split(a,b,2.):
            zp,zq=float(z(*p)),float(z(*q));i=-n*.28
            q4('zt_granite',[(*(p+i),zp),(*(q+i),zq),(*(q+i),zq+.28),(*(p+i),zp+.28)],(*-n,0),.3);q4('zt_granite',[(*(p+i),zp+.28),(*(q+i),zq+.28),(*q,zq+.28),(*p,zp+.28)],(0,0,1),.3)
            d=(q-p)/np.hypot(*(q-p));bx_=[p-d*.05-n*.05,p+d*.05-n*.05];B.tube('zt_metal',M([(*(p-n*.1),zp+.28),(*(p-n*.1),zp+1.45)]),.05,6)
            for h in(.42,.54,.66,.78,.90):B.tube('zt_metal',M([(*(p-n*.1),zp+h),(*(q-n*.1),zq+h)]),.024,5)
            B.tube('zt_metal',M([(*(p-n*.16),zp+1.02),(*(q-n*.16),zq+1.02)]),.045,8);B.tube('zt_metal',M([(*(p-n*.1),zp+1.45),(*(q-n*.1),zq+1.45)]),.035,6)
            for s in(1,-1):e=n*(.10-.005*s);q4('kglasst',[(*(p-e),zp+1.06),(*(q-e),zq+1.06),(*(q-e),zq+1.43),(*(p-e),zp+1.43)],(*(n*s),0))
        for p,q in split(a,b,4.):solid(tuple(p-n*.28),tuple(q-n*.28),min(float(z(*p)),float(z(*q)))-.3,max(float(z(*p)),float(z(*q)))+2.4);sol(orient(PG([tuple(p),tuple(q),tuple(q-n*.28),tuple(p-n*.28)])))
NB=[(-43.4,-282.5),(-35.,-282.9),(62.35,-286.4)];SB=[(-41.4,-316.),(-41.4,-293.7),(62.35,-297.2)]
brail(NB,zB,-1);brail(SB[1:],zB,1);grail(SB[:2],zB,mat='steel');closed((-46.,-315.9),(-41.4,-315.9),zB)
for P_,h in((NB,1),(SB[1:],-1)):
    for a,b in zip(P_,P_[1:]):
        for p,q in split(a,b,6.):zp,zq=float(zB(*p)),float(zB(*q));q4('zu_dgrey',[(*p,zp-1.9),(*q,zq-1.9),(*q,zq+.28),(*p,zp+.28)],(0,h,0),.5,None,3.)
for p,q in split((-52,0),(62.35,0),8.):q4('zu_dgrey',[(p[0],-283.,float(zB(*p))-1.9),(q[0],-283.,float(zB(*q))-1.9),(q[0],-297.,float(zB(*q))-1.9),(p[0],-297.,float(zB(*p))-1.9)],(0,0,-1),1.5)
for u in(-26.,-8.,8.,24.,40.,56.):bx('zu_conc',u-.6,u+.6,-295.,-286.5,-8.,float(zB(u,0))-1.8,'NSEW',.8,3.)
def blamp(u,v,n):
    """다리의 원뿔 갓 가로등"""
    x,y=C(u,v);z=float(zB(u,v));B.lathe('zt_brz',x,y,[(.22,z),(.22,z+.3),(.10,z+.36),(.075,z+3.7)],14);B.lathe('zt_globe',x,y,[(.12,z+3.7),(.40,z+4.15)],18);B.lathe('zt_brz',x,y,[(.46,z+4.15),(.46,z+4.22),(.12,z+4.42),(.001,z+4.5)],18);B.lathe('zt_brz',x,y,[(.40,z+4.14),(.46,z+4.15)],18);sol(Point(u,v).buffer(.27,quad_segs=2));p=C(u,v);[solid((u-.2,v+k),(u+.2,v+k),z-.2,z+2.6) for k in(-.2,.2)]
for u in np.arange(-34,60,16.):blamp(u,lineat(u,1)-.62,1);blamp(u+0.,lineat(u,1)-Wd+.62,-1) if u>-40 else None
# 승강기 탑(닫힘)
g=box(-51.4,-297.4,-48.4,-294.15);[bx('zu_wpanel' if f!='N' else 'zt_curt',-51.4,-48.4,-297.4,-294.15,.3,8.2,f,.4,(1.2,1.6)) for f in 'NSEWT'];F=FR(-49.9,-294.15,'N',3.85);F.box('steel',-.75,.75,-.05,0,0,2.2,'xXyZ',res=.2);F.box('blackm',-.008,.008,-.056,-.05,0,2.1,'xXy');F.box('zu_white',-1.4,1.4,-1.0,0,2.7,2.8,'xXyzZ');at(F,'ev',0,2.25,.6,.35,-.06)
sol(g);solid((-51.4,-294.12),(-48.4,-294.12),2.,8.)
# 동쪽 데크
STG=[box(60,v-.55,77,v+.55) for v in np.arange(-166,-335,-12.)];U_=unary_union(STG);pave('zt_orange',ED.difference(U_),cst(-.35),2.4,.3);pave('zt_ogrey',ED.intersection(U_),cst(-.35),2.,.3)
strip('zt_ogrey',(66.9,-160.),(65.9,-334.),.7,cst(-.35),2.,ED);tacz([(66.8,-178.),(66.9,-284.),(66.6,-334.)],cst(-.35))
wl=lambda v:np.interp(-v,[179.6,286.4,297.2,335.],[64.4,62.35,62.35,61.9])
def pier(u,v,z=-.35):
    bx('zt_granite',u-.36,u+.36,v-.36,v+.36,z-.4,z+1.5,'NSEWT',.25,1.,True);sol(box(u-.38,v-.38,u+.38,v+.38));p=C(u,v);B.lathe('zt_brz',*p,[(.16,z+1.5),(.10,z+1.62)],12);ball('zt_globe',(*p,z+1.92),.30,1.,np.random.default_rng(0),14,9)
def dgl(v0,v1):
    n=max(1,int(round((v0-v1)/8.)));q=[(float(wl(v))+.28,v) for v in np.linspace(v0,v1,n+1)]
    for a in q:pier(*a)
    grail(q,cst(-.35),1.2,'zt_brz',step=2.);a,b=q[0],q[-1];wall('zu_conc',(a[0]-.4,a[1]),(b[0]-.4,b[1]),-1.8,-.35,(-1,0),.5,3.,False)
dgl(-180.4,-285.6);dgl(-298.,-334.);closed((61.9,-334.9),(71.3,-334.9),cst(-.35))
flat('zu_dgrey',ED.buffer(.0),-1.8,False,1.5,3.)
for v in np.arange(-190,-335,-18.):bx('zu_conc',66.,67.2,v-.6,v+.6,-8.,-1.8,'NSEW',.8,3.)
# 백화점 앞면(지어낸 이름)
H1,H2=38.,63.
def ds(a,b,h,m='zt_store',um=(10.,10.),z1=H1):
    wall('zu_pinks',a,b,-.5,.6,h,.35,(1.6,2.4),False,step=8.);wall('zu_show',a,b,.6,3.2,h,None,(5.6,2.7),False,3.2,6.);wall('zu_white',a,b,3.2,4.6,h,.4,3.,False,step=8.);wall(m,a,b,4.6,z1,h,1.2,um,False,z1,12.);solid(a,b,-.8,4.)
ds((71.3,-158.),(71.3,-216.),(-1,0));ds((71.3,-270.),(71.3,-337.),(-1,0));ds((137.,-158.),(71.3,-158.),(0,1));ds((71.3,-337.),(137.,-347.),(0,-1))
for v0,v1 in((-158.,-216.),(-270.,-337.)):
    for v in np.arange(v0-4,v1,-8.):bx('zu_pinks',70.95,71.3,v-.5,v+.5,-.4,4.6,'WNS',.3,(1.6,2.4));solid((70.95,v-.5),(70.95,v+.5),-.6,3.);sol(box(70.93,v-.52,71.35,v+.52))
    n=0
    for v in np.arange(v0-8,v1+4,-8.):bx('zt_red2' if n%2 else 'zu_awn',70.2,71.3,v-3.3,v+3.3,3.05,3.35,'WNSTD',.3,1.);n+=1
wall('zu_white',(71.3,-216.),(75.8,-216.),3.4,H1,(0,-1),.8,3.,False);wall('zu_white',(75.8,-270.),(71.3,-270.),3.4,H1,(0,1),.8,3.,False);flat('zt_ceil',box(71.3,-270,76.,-216.),7.,False,.6,3.6) if 0 else None
BAY=[(75.8,-216.),(75.8,-221.),(73.3,-226.),(71.9,-234.),(71.5,-243.),(71.9,-252.),(73.3,-260.),(75.8,-265.),(75.8,-270.)]
for a,b in zip(BAY,BAY[1:]):
    h=nrm_out(a,b);wall('zt_teal',a,b,-.4,H1-2.,h,.8,(6.,6.),False,H1-2.,6.);solid(a,b,-.8,4.)
    for p,q in split(a,b,1.5):o=np.array(h)*.06;B.tube('zu_white',M([(*(p+o),-.35),(*(p+o),7.)]),.045,6)
    for z in(1.15,2.65,4.15,5.65):B.tube('zu_white',M([(*(np.array(a)+np.array(h)*.06),z),(*(np.array(b)+np.array(h)*.06),z)]),.04,6)
for v in(-217.,-269.):x,y=C(72.2,v);B.lathe('zu_white',x,y,[(.42,-.35),(.42,H1)],20,res=.8);sol(Point(72.2,v).buffer(.45,quad_segs=4));p=np.array(Point(72.2,v).buffer(.42,quad_segs=3).exterior.coords);[solid(a,b,-.6,3.) for a,b in zip(p,p[1:])]
wall('zt_teal',(78.,-222.),(78.,-264.),H1-2.,H1+6.,(-1,0),1.2,(6.,6.),False);flat('zt_roof',box(71.3,-337.,137.,-158.),H1,True,3.,8.)
for a,b,h in(((86.,-164.),(86.,-330.),(-1,0)),((132.,-164.),(86.,-164.),(0,1)),((86.,-330.),(132.,-338.),(0,-1))):wall('zu_glassa',a,b,H1,H2,h,1.5,(12.,8.),False,H2,20.)
F=FR(71.4,-243.,'W',26.);F.box('zu_white',-7.,7.,-.4,0,-.3,5.2,'xXyzZ');at(F,'roof',0,0,13.6,4.8,-.41);F=FR(71.2,-196.,'W',20.);F.box('zu_white',-4.6,4.6,-.3,0,-.2,3.4,'xXyzZ');at(F,'roof2',0,0,9.,3.15,-.31)
bx('zt_soff',66.4,71.3,-172.,-158.2,4.2,4.6,'NSWTD',.4,3.);[bx('zu_white',66.5,66.9,v-.2,v+.2,-.5,4.2,'NSEW',.3) for v in(-160.,-165.8,-171.6)];[sol(box(66.48,v-.22,66.92,v+.22)) for v in(-160.,-165.8,-171.6)];[solid((66.7,v-.2),(66.7,v+.2),-.6,3.) for v in(-160.,-165.8,-171.6)]
