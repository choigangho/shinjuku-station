"""서던테라스 쪽 구역의 바닥 높이, 걷는 곳의 모양, 화단·나무·난간 도구. 높이 0은 신남쪽 개찰구 바닥(해발 44.55, 모형 +12.15)"""
_t2=_iu.spec_from_file_location('zttex',TD+'/tex.py');ZT2=_iu.module_from_spec(_t2);_t2.loader.exec_module(ZT2);AT=ZT2.AT
ip=lambda x,k:np.interp(x,[a for a,_ in k],[b for _,b in k])
def ipv(v,k):return np.interp(-np.asarray(v,float),[-a for a,_ in k],[b for _,b in k])
# ==================== 높이(도쿄도 점군에서 계산한 해발에서 44.55를 뺌)
KT=[(-78.4,.05),(-84,.05),(-90,.2),(-96,.4),(-102,.65),(-108,.9),(-114,.93),(-120,1.02),(-126,1.15),(-132,1.35),(-138,1.5),(-150,1.55),(-162,1.65),(-168,1.75),(-174,1.9),(-180,1.97),(-186,2.),(-255,2.),(-259,1.85),(-264,1.55),(-270,1.25),(-294,1.22),(-300,.95),(-306,.6),(-312,.38),(-318,.17),(-334,.15)]
KW=[(-78.4,0.),(-84,.3),(-90,.6),(-96,.85),(-102,1.05),(-108,1.33),(-126,1.42),(-132,1.72),(-138,1.85),(-152,1.88),(-157,2.),(-160,2.2),(-180,2.2)]
KL=[(-60,.25),(45,.25),(52,.12),(57,-.05),(62,-.3),(66,-.35),(90,-.35)]
KB=[(-60,3.85),(-40,3.85),(-35,3.75),(-30,3.55),(-25,3.4),(-20,3.1),(-10,2.75),(0,2.25),(10,1.8),(20,1.3),(30,.93),(40,.45),(50,.05),(60,-.32),(62.2,-.35),(90,-.35)]
def zT(u,v):
    u,v=np.asarray(u,float),np.asarray(v,float);t,w=ipv(v,KT),ipv(v,KW);a=np.clip((u+69)/7.5,0,1);k=np.where(v<-137.3,a,np.where(v>-79.3,np.clip((u+66.6)/5.3,0,1),(u>.3+ipv(v,[(-79.2,-66.6),(-111.6,-67.7),(-111.61,-67.8),(-115.99,-67.8),(-116.,-68.9),(-137.4,-70.4)])).astype(float)))*(v>-200);return t*(1-k)+w*k
def zH(u,v):
    """홀과 아래 광장, 타워 쪽 통로"""
    u,v=np.asarray(u,float),np.asarray(v,float);L=ip(u,KL);a=np.clip((-109.3-v)/31.,0,1);b=np.clip((-131.4-v)/7.,0,1);return np.where(u>52.3,np.where(v>-140.3,L*a,L),np.where(v>-138.4,L*b,L))
sR=lambda u,v:(np.asarray(u)+44.9)*.927-(np.asarray(v)+162.4)*.375
zR=lambda u,v:np.clip(2.2-1.95*np.clip(sR(u,v)/17.,0,1),.25,2.2)
zP=lambda u,v:ip(u,[(-43,1.25),(-26,.5)])
zB=lambda u,v:ip(u,KB)
cst=lambda c:(lambda u,v:np.full(np.shape(u),float(c)))
# ==================== 걷는 곳
P1=PG([(-66.6,-79.2),(-61.3,-79.2),(-61.1,-111.6),(-67.7,-111.6)]);P2=PG([(-68.9,-116.),(-61.3,-116.),(-61.4,-137.4),(-70.4,-137.4)])
CORE=[(-78.1,-78.4),(-79.9,-80.2),(-79.9,-99.),(-84.6,-99.),(-84.6,-112.6),(-81.,-115.4),(-79.6,-117.),(-79.8,-126.),(-82.2,-131.),(-83.,-135.),(-86.5,-136.),(-86.5,-139.3),(-84.5,-139.3),(-84.5,-150.),(-87.6,-150.),(-87.6,-157.3),(-84.,-157.3),(-82.3,-172.),(-82.2,-185.6),(-86.,-185.6),(-86.,-191.6),(-82.5,-191.6),(-80.,-200.),(-78.6,-210.),(-79.,-231.3),(-79.7,-232.),(-79.9,-246.),(-83.,-247.),(-83.,-255.4),(-76.2,-255.6),(-75.3,-264.),(-75.2,-272.6),(-82.,-272.8),(-82.,-279.),(-80.,-279.),(-80.,-283.4),(-71.6,-283.6),(-71.3,-296.),(-70.3,-304.),(-70.3,-317.6),(-76.,-317.6),(-76.,-330.)]
EAST=[(-57.2,-330.),(-57.4,-307.),(-49.6,-307.),(-49.6,-294.),(-60.45,-294.),(-62.1,-272.),(-61.8,-262.),(-62.2,-255.),(-66.7,-254.7),(-66.7,-248.),(-68.5,-247.6),(-69.6,-217.),(-69.9,-210.5),(-70.6,-210.2),(-71.8,-186.),(-73.1,-185.4),(-72.9,-179.),(-74.4,-179.),(-76.,-149.8),(-76.,-146.1),(-72.,-145.9),(-72.,-144.5),(-67.2,-144.5),(-66.8,-149.9),(-61.3,-149.9)]
WPE=[(-61.2,-171.2),(-50.9,-171.2),(-47.7,-168.),(-46.6,-166.6),(-44.9,-162.4),(-47.4,-162.4),(-47.4,-159.),(-54.9,-159.),(-54.9,-151.8),(-54.7,-151.8),(-54.7,-138.2),(-56.9,-138.2),(-57.,-78.4)]
PL_=PG([(-59.,-297.),(-61.6,-297.),(-60.5,-315.),(-57.9,-315.)])
TW=PG(CORE+EAST+WPE).buffer(0)
TB=PG([(-69.6,-217.),(-68.5,-247.6),(-66.7,-248.),(-66.7,-254.7),(-62.2,-255.),(-61.8,-262.),(-55.6,-262.),(-51.6,-246.),(-57.4,-216.),(-64.,-214.2)])
RPT=Point(-79.9,-223.).buffer(2.7,quad_segs=8)
GAPS=PG([(-68.55,-111.55),(-67.05,-111.55),(-67.05,-116.05),(-68.55,-116.05)])
TWF=TW.difference(P1).difference(P2).difference(PL_).difference(RPT)
HL=PG([(-51.,-138.25),(-18.5,-138.25),(-18.5,-136.1),(-8.6,-136.1),(-8.6,-131.35),(-.8,-131.35),(-.8,-137.9),(3.5,-137.9),(3.5,-139.65),(53.4,-139.65),(53.4,-111.3),(52.4,-111.3),(52.4,-109.25),(67.7,-109.25),(67.7,-129.),(68.5,-129.),(68.5,-133.),(67.7,-133.),(67.7,-146.2),(67.,-146.2),(66.6,-158.),(66.2,-158.2),(66.2,-179.6),(62.,-179.6),(62.,-173.1),(16.6,-173.1),(11.,-174.9),(5.,-176.6),(-1.,-178.2),(-6.2,-178.3),(-10.6,-177.8),(-11.5,-174.6),(-16.,-173.9),(-23.,-173.1),
 (-26.4,-168.),(-28.2,-163.9),(-26.6,-163.4),(-30.,-160.6),(-47.2,-160.6),(-47.2,-151.8),(-31.3,-151.8),(-31.3,-148.6),(-51.,-148.6)])
RR=PG([(-44.9,-162.4),(-36.,-162.4),(-28.2,-163.9),(-26.4,-168.),(-23.,-173.1),(-28.,-172.3),(-32.5,-171.3),(-37.5,-169.9),(-42.,-168.2),(-46.6,-166.6)])
STW=PG([(-54.7,-138.2),(-51.,-138.25),(-51.,-148.6),(-54.7,-148.6)]);RPW=PG([(-54.7,-148.6),(-31.3,-148.6),(-31.3,-151.8),(-54.7,-151.8)])
zRW=lambda u,v:.25+(1.88-.25)*np.clip((-31.3-np.asarray(u,float))/22.4,0,1)
_d=np.array([.7071,-.7071]);SPS=PG([(-50.9,-171.2),(-47.7,-168.),(-45.9,-169.8),(-49.1,-173.)])
PW=PG([(-49.1,-173.),(-45.9,-169.8),(-41.5,-172.9),(-35.,-174.9),(-23.,-176.6),(-15.2,-177.7),(-15.2,-179.6),(-42.6,-179.6)])
SP=PG([(-26.8,-179.6),(-15.2,-179.6),(-15.2,-185.8),(-6.2,-186.8),(33.2,-186.8),(33.2,-189.3),(-26.8,-189.3)])
_c=np.array([17.6,5.])/np.hypot(17.6,5.);_p=np.array([_c[1],-_c[0]]);A0,A1=np.array([-1.,-178.2]),np.array([16.6,-173.2]);TD_=PG([A0+_p*2.5,A1+_p*2.5,(17.3,-185.5),(-.3,-185.5)])
SPT=PG([A0,A1,A1+_p*2.5,A0+_p*2.5]);SPD=box(-.3,-186.8,17.3,-185.5)
RT=PG([(-60.1,-262.2),(-55.6,-262.2),(-54.4,-281.6),(-54.4,-294.),(-58.65,-294.),(-60.3,-272.)])
SRT=PG([(-62.1,-272.),(-60.3,-272.),(-58.65,-294.),(-60.45,-294.)]);SBR=box(-54.4,-294.,-52.,-282.5)
BR=PG([(-52.,-282.5),(-43.4,-282.5),(-35.,-282.9),(62.35,-286.4),(62.35,-297.2),(-41.4,-293.7),(-41.4,-316.),(-46.,-316.),(-46.,-294.2),(-52.,-294.)])
ED=PG([(66.2,-158.2),(71.3,-158.2),(71.3,-216.),(75.8,-216.),(75.8,-221.),(73.3,-226.),(71.9,-234.),(71.5,-243.),(71.9,-252.),(73.3,-260.),(75.8,-265.),(75.8,-270.),(71.3,-270.),(71.3,-335.),(61.9,-335.),(62.35,-297.2),(62.35,-286.4),(64.4,-179.6),(66.2,-179.6)])
REG=[('TW',TWF,zT),('HL',HL,zH),('RR',RR,zR),('RPW',RPW,zRW),('PW',PW,zP),('SP',SP,cst(.5)),('TD',TD_,cst(1.15)),('RT',RT,cst(2.4)),('BR',BR,zB),('ED',ED,cst(-.35))]
STR=[('GAPS',GAPS,1.2),('STW',STW,1.),('SPS',SPS,1.7),('SPT',SPT,.8),('SPD',SPD,.9),('SRT',SRT,1.8),('SBR',SBR,3.)]
for n,g,*_ in REG+STR:assert g.is_valid,n
from shapely.prepared import prep
_RG=[(prep(g.buffer(.02)),f) for n,g,f in REG]
def zz_(u,v):
    p=Point(u,v)
    for g,f in _RG:
        if g.contains(p):return float(f(u,v))
    return 0.
# ==================== 도구
def at(F,k,x,z,w,h,y=-.004,lit=False):F.quad('zt_atlit' if lit else 'zt_at',(x-w/2,y,z),(w,0,0),(0,0,h),uv=AT[k],sub=(max(1,int(w/1.)),max(1,int(h/1.))))
def fsign(u,v,d,k,z,w,h,lit=False,fr='zu_dgrey',th=.06):F=FR(u,v,d,z);F.box(fr,-w/2-.04,w/2+.04,-th,0,-.04,h+.04,'xXyzZ') if fr else None;at(F,k,0,0,w,h,-th-.005,lit);return F
def hang2(u,v,d,k,z,w,h,zc,k2=None):
    op={'W':'E','E':'W','N':'S','S':'N'};F=FR(u,v,d,z);F.box('zu_dgrey',-w/2-.04,w/2+.04,-.09,.09,-.04,h+.04,'xXyYzZ');at(F,k,0,0,w,h,-.095,True);G_=FR(u,v,op[d],z);at(G_,k2 or k,0,0,w,h,-.095,True)
    for x in(-w*.36,w*.36):F.box('zu_dgrey',x-.03,x+.03,-.03,.03,h,zc-z,'xXyY')
def edge(mat,a,b,zlo,zhi,hint,um=1.,res=.25,collide=False,step=3.):
    """바닥 높이가 바뀌는 곳의 옆면. zlo, zhi: (u,v)->높이"""
    zl=zlo if callable(zlo) else cst(zlo);zh=zhi if callable(zhi) else cst(zhi)
    for p,q in split(a,b,step):
        z=[float(zl(*p)),float(zl(*q)),float(zh(*q)),float(zh(*p))]
        if max(z[2]-z[1],z[3]-z[0])<.01:continue
        q4(mat,[(*p,z[0]),(*q,z[1]),(*q,z[2]),(*p,z[3])],(*hint,0),res,None,um,collide,0.)
def nrm_out(a,b):d=np.array(b,float)-np.array(a,float);d/=np.hypot(*d);return (d[1],-d[0])          # 반시계 외곽의 바깥쪽
_q4=q4
def q4(mat,P,hint,res=None,uv=None,*a,**k):
    P=np.asarray(P,float)
    if np.linalg.norm(np.cross(P[1]-P[0],P[3]-P[0]))<1e-7:
        if np.linalg.norm(np.cross(P[3]-P[2],P[1]-P[2]))<1e-7:return
        P=np.roll(P,-2,0);uv=None if uv is None else np.roll(np.asarray(uv,float),-2,0)
    return _q4(mat,P,hint,res,uv,*a,**k)
def leafs(mat,P,N,s,rg):
    """잎 조각(마름모)을 흩어 놓음. P 자리, N 바깥 방향(빛 계산용)"""
    n=len(P)
    if not n:return
    a=rg.normal(0,1,(n,3));a/=np.linalg.norm(a,axis=1,keepdims=True);d=N+rg.normal(0,.55,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);x=np.cross(a,d);x/=np.linalg.norm(x,axis=1,keepdims=True);y=np.cross(d,x);s=np.broadcast_to(s,(n,))[:,None]*rg.uniform(.7,1.25,(n,1))
    V=np.stack([P-x*s,P+y*s*.62,P+x*s,P-y*s*.62],1).reshape(-1,3);nn=N+np.array([0,0,.25]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);o=rg.random((n,1,2));uv=(o+np.array([[0,.12],[.12,.24],[.24,.12],[.12,0]])*s[:,None]*3).reshape(-1,2);i=np.arange(n)[:,None]*4;f=np.concatenate([i+[0,1,2],i+[0,2,3],i+[0,2,1],i+[0,3,2]])
    B.add(mat,V,np.repeat(nn,4,0),uv,None,f)
def ball(mat,c,r,sq,rg,nu=10,nv=6):
    t=np.linspace(0,2*np.pi,nu+1);p=np.linspace(-1.5,1.5,nv);T,Q=np.meshgrid(t,p);D=np.stack([np.cos(Q)*np.cos(T),np.cos(Q)*np.sin(T),np.sin(Q)*sq],-1);k=1+.12*np.sin(T*3+rg.random()*6)*np.cos(Q*2);V=(np.array(c)+D*(r*k)[...,None]).reshape(-1,3);N=D.reshape(-1,3);N/=np.linalg.norm(N,axis=1,keepdims=True);w=nu+1
    B.addfix(mat,V,N,np.c_[T.ravel()*r*.3,Q.ravel()*r*.3],[f for j in range(nv-1) for i in range(nu) for q in[j*w+i] for f in([q,q+1,q+w+1],[q,q+w+1,q+w])])
def clump(mat,c,r,sq,n,rg,s=.2,core='zt_core'):
    if core:ball(core,c,r*.80,sq,rg)
    d=rg.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);d=d[d[:,2]>-.75];leafs(mat,np.array(c)+d*[1,1,sq]*r*rg.uniform(.84,1.10,(len(d),1)),d,s,rg)
def tree(u,v,h,r,seed,mat='zt_leaf',z=None,trunk=.16,dens=1.,mats2='zt_leaf2',low=.32):
    """넓은 잎 나무: 갈라진 줄기와 잎 덩어리 여럿"""
    rg=np.random.default_rng(seed);x,y=C(u,v);z=zz_(u,v) if z is None else z;th=h*low;B.tube('zt_trunk',[(x,y,z-.1),(x+.04,y,z+th*.5),(x+.08,y+.05,z+th)],trunk,9);sol(Point(u,v).buffer(trunk+.12,quad_segs=2));B.lathe('zt_trunk',x,y,[(trunk,z),(trunk,z+2.)],8,collide=True)
    n=9+int(r*2.4)
    for i in range(n):
        a=i*2.4+rg.uniform(0,.8);q=r*.62*np.sqrt((i+.2)/n);c=np.array([x+q*np.cos(a),y+q*np.sin(a),z+th+(h-th)*(.16+(.78*(1-q/r)**.7*rg.uniform(.8,1.05) if i%3 else .30*rg.random()))]);b=r*rg.uniform(.36,.50)
        B.tube('zt_trunk',[(x+.08,y+.05,z+th*.92),((x+c[0])/2,(y+c[1])/2,z+th+(c[2]-z-th)*.62),tuple(c)],trunk*.34,5);clump(mat if (i+seed)%4 else mats2,c,b,.80,int(330*b*b*dens)+80,rg,.165)
def cone(u,v,h,r,z,seed):
    """원뿔 모양 침엽수"""
    rg=np.random.default_rng(seed);x,y=C(u,v);B.tube('zt_trunk',[(x,y,z-.1),(x,y,z+.6)],.13,8);pr=[(r*.55,z+.35),(r*.92,z+.9),(r*.86,z+h*.32),(r*.62,z+h*.58),(r*.30,z+h*.84),(.01,z+h)];B.lathe('zt_core',x,y,[(a*.86,b) for a,b in pr],14)
    n=int(1000*r*h/4);t=rg.random(n)**1.5;q=np.interp(z+.35+t*(h-.35),[b for _,b in pr],[a for a,_ in pr])*rg.uniform(.84,1.08,n);a=rg.uniform(0,6.283,n);P=np.stack([x+q*np.cos(a),y+q*np.sin(a),z+.35+t*(h-.35)],1);N=np.stack([np.cos(a),np.sin(a),np.full(n,.35)],1);N/=np.linalg.norm(N,axis=1,keepdims=True);leafs('zt_conif',P,N,.125,rg)
def thin(u,v,h,r,seed,mat='zt_leaf2',z=None,n=170,stems=4):
    n=int(n*2.1)
    """가는 줄기 여럿인 어린 나무"""
    rg=np.random.default_rng(seed);x,y=C(u,v);z=zz_(u,v) if z is None else z;T_=[]
    for i in range(stems):a=i*6.283/stems+rg.random();e=np.array([x+r*.55*np.cos(a),y+r*.55*np.sin(a),z+h*rg.uniform(.75,.95)]);m=np.array([x+r*.16*np.cos(a),y+r*.16*np.sin(a),z+h*.42]);B.tube('zt_trunk',[(x+.05*np.cos(a),y+.05*np.sin(a),z-.05),m,e],.028,6);T_+=[e,(m+e)/2]
    T_=np.array(T_);k=rg.integers(len(T_),size=n);d=rg.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);leafs(mat,T_[k]+d*r*.52*rg.random((n,1))**.5*[1,1,.7],d,.105,rg)
def scat(poly,dens,rg):
    a,b,c,d=poly.bounds;n=int((c-a)*(d-b)*dens);q=np.c_[rg.uniform(a,c,n),rg.uniform(b,d,n)]
    from shapely import contains_xy
    return q[contains_xy(poly,q[:,0],q[:,1])]
def cover(poly,zt,mat='zt_ivy',dens=9.,s=.17,h=.10,seed=1,hump=None):
    """화단 위를 덮는 잎"""
    rg=np.random.default_rng(seed);q=scat(poly.buffer(-.12),dens,rg)
    if not len(q):return
    z=zt(q[:,0],q[:,1])+rg.uniform(.0,h,len(q));leafs(mat,np.c_[C(q[:,0],q[:,1]),z],np.tile([0,0,1.],(len(q),1)),s,rg)
def hedge(poly,z0,z1,seed=2,mat='zt_leaf',dens=16.,side=True):
    """네모나게 깎은 생울타리"""
    rg=np.random.default_rng(seed);zl=z0 if callable(z0) else cst(z0);zh=z1 if callable(z1) else cst(z1)
    for p in polys(poly):
        gflat(mat,p,zh,0.,.35,1.6,cell=3.);cover(p,zh,mat,dens,.12,.05,seed)
        c=np.array(orient(p).exterior.coords)
        for a,b in zip(c,c[1:]):
            if np.hypot(*(b-a))<.05:continue
            h=nrm_out(a,b);edge(mat,a,b,zl,zh,h,1.6,.3)
            L=np.hypot(*(b-a));n=int(L*max(.2,float(zh(*a)-zl(*a)))*dens);t=rg.random(n);k=rg.random(n);q=a+(b-a)*t[:,None]+np.array(h)*rg.uniform(-.02,.07,n)[:,None];zq=zl(q[:,0],q[:,1])*(1-k)+zh(q[:,0],q[:,1])*k;N=np.tile(dirv(0,(*h,.1)),(n,1));leafs(mat,np.c_[C(q[:,0],q[:,1]),zq],N,.12,rg)
def bed(poly,ztop,side='zt_mosaic',um=1.,top='zt_ivy',zg=None,rim=.18,cov=9.,seed=1,soil=.10,col=True,rimm=None,zmin=None):
    """화단: 둘레 벽(걷는 바닥에서 위까지), 테두리, 흙 위를 덮은 잎"""
    zt=ztop if callable(ztop) else cst(ztop);zg=zg or zz_
    for p in polys(poly):
        p=orient(p);c=np.array(p.exterior.coords)
        for a,b in zip(c,c[1:]):
            if np.hypot(*(b-a))<.03:continue
            h=nrm_out(a,b);m=(a+b)/2+np.array(h)*.06
            lo=(lambda k:(lambda u,v:np.array([zg(uu+k[0]*.06,vv+k[1]*.06)-.05 for uu,vv in zip(np.ravel(u),np.ravel(v))])))(h) if zmin is None else cst(zmin)
            for q,w in split(a,b,3.):
                l0,l1=float(lo(*q)[0]) if zmin is None else zmin,float(lo(*w)[0]) if zmin is None else zmin;h0,h1=float(zt(*q)),float(zt(*w))
                if h0-l0>.02 or h1-l1>.02:q4(side,[(*q,l0),(*w,l1),(*w,max(l1,h1)),(*q,max(l0,h0))],(*h,0),.25,None,um)
                if col:solid(tuple(q),tuple(w),min(l0,l1)-.1,max(h0,h1)+1.6)
        i=p.buffer(-rim,join_style=2);gflat(rimm or side,p.difference(i),zt,0.,.3,um,cell=3.)
        for g in polys(i):gflat(top,g,zt,-soil,.35,1.8,cell=3.);cover(g,lambda u,v:zt(u,v)-soil,top,cov,.17,.12,seed)
        if col:sol(p)
def lampS(u,v,h=.75,z=None):
    """허리 아래 높이의 녹색 기둥등"""
    x,y=C(u,v);z=zz_(u,v) if z is None else z;B.lathe('zt_brz',x,y,[(.09,z),(.09,z+h-.22),(.075,z+h-.22),(.075,z+h-.06),(.10,z+h-.06),(.09,z+h),(.001,z+h)],12);B.lathe('zt_globe',x,y,[(.078,z+h-.21),(.078,z+h-.07)],12)
def grail(pts,z,h=1.15,mat='zt_metal',glass=True,step=1.5,lo=.12,top=.035,solid_=True):
    """유리 난간"""
    f=z if callable(z) else cst(z)
    for a,b in zip(pts,pts[1:]):
        for p,q in split(a,b,step):
            zp,zq=float(f(*p)),float(f(*q));B.tube(mat,M([(*p,zp-.02),(*p,zp+h)]),.03,7);B.tube(mat,M([(*p,zp+h),(*q,zq+h)]),top,8)
            if glass:
                d=(q-p)*.04;n=np.array(nrm_out(p,q))
                for s in(1,-1):q4('kglasst',[(*(p+d+n*.006*s),zp+lo),(*(q-d+n*.006*s),zq+lo),(*(q-d+n*.006*s),zq+h-.08),(*(p+d+n*.006*s),zp+h-.08)],(*(n*s),0))
        q=np.array(b);B.tube(mat,M([(*q,float(f(*q))-.02),(*q,float(f(*q))+h)]),.03,7)
        if solid_:
            for p,q in split(a,b,3.):solid(tuple(p),tuple(q),min(float(f(*p)),float(f(*q)))-.3,max(float(f(*p)),float(f(*q)))+2.2)
def wrail(pts,z,h=1.0,bars=True):
    """흰 세로살 난간(은색 손잡이)"""
    f=z if callable(z) else cst(z)
    for a,b in zip(pts,pts[1:]):
        for p,q in split(a,b,2.):
            zp,zq=float(f(*p)),float(f(*q));n=np.array(nrm_out(p,q));B.tube('zt_wrail',M([(*p,zp),(*p,zp+h)]),.035,6);B.tube('zt_wrail',M([(*p,zp+h),(*q,zq+h)]),.03,6);B.tube('zt_wrail',M([(*p,zp+.2),(*q,zq+.2)]),.02,5);B.tube('steel',M([(*(p+n*.1),zp+h*.80),(*(q+n*.1),zq+h*.80)]),.022,7)
            for t in(np.arange(1,14)/14. if bars else()):k=p*(1-t)+q*t;zk=zp*(1-t)+zq*t;B.tube('zt_wrail',M([(*k,zk+.2),(*k,zk+h)]),.009,4)
        for p,q in split(a,b,3.):solid(tuple(p),tuple(q),min(float(f(*p)),float(f(*q)))-.3,max(float(f(*p)),float(f(*q)))+2.2)
def pave(mat,poly,z,um,res=.25,col=True,dz=0.):gflat(mat,poly.buffer(0),z if callable(z) else cst(z),dz,res,um,collide=col,cell=2.5)
def strip(mat,a,b,w,z,um=3.,clip=None,dz=.004,res=.3):
    g=LineString([a,b]).buffer(w/2,cap_style=2);g=g.intersection(clip) if clip is not None else g
    if not g.is_empty:pave(mat,g,z,um,res,False,dz)
def closed(a,b,z,h=1.):
    """접이식 울타리(걷는 곳의 끝)"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));n=max(1,int(np.ceil(L/1.9)));d=(b-a)/L;f=z if callable(z) else cst(z)
    for i in range(n):
        s0=a+d*(L*i/n+.06);s1=a+d*(L*(i+1)/n-.06);z0,z1=float(f(*s0)),float(f(*s1))
        for k in(.12,.98):B.tube('steel',M([(*s0,z0+k),(*s1,z1+k)]),.022,8)
        for s,zz in((s0,z0),(s1,z1)):B.tube('steel',M([(*s,zz),(*s,zz+.98)]),.022,8)
        for t in np.linspace(.1,.9,9):s=s0*(1-t)+s1*t;zz=z0*(1-t)+z1*t;B.tube('steel',M([(*s,zz+.12),(*s,zz+.98)]),.008,5)
    solid(tuple(a),tuple(b),min(float(f(*a)),float(f(*b)))-.4,max(float(f(*a)),float(f(*b)))+2.4)
def pillar(u,v,w=1.35,dz=1.35,zc=4.65,z=.25,k=None):
    a,b=w/2,dz/2;bx('zu_panel',u-a,u+a,v-b,v+b,z-.2,zc,'NSEW',.2,(1.35,1.6),True,zr=z);bx('zu_dgrey',u-a-.01,u+a+.01,v-b-.01,v+b+.01,z,z+.12,'NSEW');sol(box(u-a-.02,v-b-.02,u+a+.02,v+b+.02))
    if k:fsign(u-a,v,'W',k,z+1.,.8,1.12,True);fsign(u+a,v,'E',k,z+1.,.8,1.12,True)
def dl2(u,v,z,k=8,lamp=True):
    p=C(u,v);PR.Fr(B,p,(0,-1)).lathe('zu_lampbox',0,0,[(.001,z-.008),(.085,z-.008),(.11,z-.001)],14)
    if lamp:LAMPS.append((*p,z-.08,k))
def fac(mat,a,b,z0,z1,hint,um,step=1000.,res=None):wall(mat,a,b,z0,z1,hint,res,um,False,z1,step)
