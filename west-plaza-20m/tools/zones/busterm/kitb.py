# ==================== 실내지도 도형, 버스·정류장·울타리 도구. 높이 0은 그 층의 걷는 바닥
_t3=_iu.spec_from_file_location('zbtex',TD+'/tex.py');ZT3=_iu.module_from_spec(_t3);_t3.loader.exec_module(ZT3);AB=ZT3.AT
PL=json.load(open(TD+'/plan.json'))
def S(k,i=0):return orient(PG(PL[k][i]).buffer(0))
U_=lambda *k:unary_union([S(a) if isinstance(a,str) else a for a in k])
def ab(F,k,x,z,w,h,y=-.004,lit=False,sub=None):F.quad('zb_atlit' if lit else 'zb_at',(x-w/2,y,z),(w,0,0),(0,0,h),uv=AB[k],sub=sub or (max(1,int(w/1.)),max(1,int(h/1.))))
def asp(k,w):a=AB[k];return w*(a[3]-a[1])/(a[2]-a[0])
def hb(u,v,d,k,w,zb,zc,k2=None,mat='zb_blk'):
    """천장에 매단 두 면 안내판"""
    h=asp(k,w)
    for s,(dd,kk) in enumerate(((d,k),({'W':'E','E':'W','N':'S','S':'N'}[d],k2 or k))):
        F=FR(u,v,dd,zb)
        if s==0:F.box(mat,-w/2-.04,w/2+.04,-.08,.08,-.04,h+.04,'xXyYzZ');[F.box(mat,x-.025,x+.025,-.025,.025,h,zc-zb,'xXyY') for x in(-w*.36,w*.36)]
        ab(F,kk,0,0,w,h,-.085,True)
def wb(u,v,d,k,z,w,lit=False,fr='zb_dk',th=.05):
    F=FR(u,v,d,z);h=asp(k,w)
    if fr:F.box(fr,-w/2-.03,w/2+.03,-th,0,-.03,h+.03,'xXyzZ')
    ab(F,k,0,0,w,h,-th-.005,lit);return F
def fl(k,u,v,d,w):
    """바닥에 붙인 안내"""
    F=FR(u,v,{'W':'E','E':'W','N':'S','S':'N'}[d],0);h=asp(k,w);F.quad('zb_at',(-w/2,-h/2,.008),(w,0,0),(0,h,0),uv=AB[k],sub=(2,2))
def rcol(u,v,z1,r,mat,z0=0.):
    x,y=C(u,v);B.lathe('zu_white',x,y,[(r+.07,z0),(r+.07,z0+.34),(r,z0+.36)],20,res=None);B.lathe(mat,x,y,[(r,z0+.36),(r,z1-.08)],20);B.lathe('zu_white',x,y,[(r+.03,z1-.08),(r+.03,z1)],20);g=Point(u,v).buffer(r+.09,quad_segs=3);sol(g);c=np.array(g.exterior.coords);[solid(a,b,z0,z0+2.4) for a,b in zip(c,c[1:])]
def bfence(a,b,z=0.,h=1.0):
    """흰 관 울타리(사진: 허리 높이, 세로살)"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a))
    t_=np.unique(np.r_[0,.09/L,np.linspace(.09/L,1-.09/L,int(L/1.2)+2),1])
    for k in(.14,h):B.tube('zb_white',M([(*(a+(b-a)*t),z+k) for t in t_]),.028 if k==h else .02,7)
    for t in np.linspace(0,1,max(2,int(L/1.7)+2)):q=a+(b-a)*t;B.tube('zb_white',M([(*q,z),(*q,z+h+.03)]),.035,7)
    for t in np.linspace(0,1,int(L/.15)+1)[1:-1]:q=a+(b-a)*t;B.tube('zb_white',M([(*q,z+.13),(*q,z+.22),(*q,z+h-.08),(*q,z+h)]),.010,4)
    solid(tuple(a),tuple(b),z-.4,z+2.2)
def belt(a,b,z=0.):
    """승차문: 붉은 띠와 주황 막대"""
    a,b=np.array(a,float),np.array(b,float);q4('zb_rdl',[(*a,z+.84),(*b,z+.84),(*b,z+.92),(*a,z+.92)],(0,1,0));q4('zb_rdl',[(*a,z+.84),(*b,z+.84),(*b,z+.92),(*a,z+.92)],(0,-1,0))
    for q in(a,b):x,y=C(*q);B.lathe('zb_orl',x,y,[(.045,z),(.045,z+.95),(.001,z+.97)],10);[B.lathe('zb_white',x,y,[(.047,z+k),(.047,z+k+.10)],10) for k in(.35,.62)]
    solid(tuple(a),tuple(b),z-.4,z+2.2)
def totemb(u,v,d,b):
    """정류장 기둥: 색 판, 비스듬한 아랫부분, 시각표 화면"""
    m='zb_'+b[0];F=FR(u,v,d,0);w=.36
    for x0,x1,y0,y1,z0,z1 in((-w,w,-.22,.22,0,.95),(-w,w,-.10,.14,.95,3.7)):F.box(m,x0,x1,y0,y1,z0,z1,'xXyYzZ')
    for s,dd in enumerate((d,{'W':'E','E':'W','N':'S','S':'N'}[d])):G_=FR(u,v,dd,0);ab(G_,'v'+b,0,2.25,.70,asp('v'+b,.70)*.62 if 0 else 1.44,-.145,True,(1,2));G_.box('zb_dk',-.30,.30,-.17,-.10,1.05,2.15,'xXyzZ');ab(G_,'plate',0,1.1,.54,1.0,-.176)
    g=box(u-.38,v-.38,u+.38,v+.38);sol(g);c=np.array(g.exterior.coords);[solid(p,q,0,2.4) for p,q in zip(c,c[1:])]
def bench(a,b,mat='zb_blue',w=.42,z=.43,back=None,lean=1):
    """긴 의자. a->b의 왼쪽이 등"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a))
    with frame(tuple(a),np.degrees(np.arctan2(*(b-a)[::-1]))):
        bx(mat,0,L,-w/2,w/2,z-.05,z,'NSEWTD',None,1.);[bx('zb_dk',s-.03,s+.03,-w/2+.05,w/2-.05,0,z-.05,'NSEW') for s in np.linspace(.2,L-.2,max(2,int(L/1.5)+1))]
        if back:q4(back,[(0,w/2,z),(L,w/2,z),(L,w/2+.12,z+.42),(0,w/2+.12,z+.42)],(0,-1,.2));q4(back,[(0,w/2,z),(L,w/2,z),(L,w/2+.12,z+.42),(0,w/2+.12,z+.42)],(0,1,-.2))
        g=box(0,-w/2-.02,L,w/2+.04);sol(g);[solid(p,q,0,1.7) for p,q in(((0,-w/2),(L,-w/2)),((L,-w/2),(L,w/2)),((L,w/2),(0,w/2)),((0,w/2),(0,-w/2)))]
PROF=[(1.14,.30),(1.235,.55),(1.245,1.5),(1.22,2.6),(1.15,3.05),(1.0,3.33),(.7,3.46),(0,3.50)]
def coach(u,v,deg,k,z):
    """고속버스 한 대(길이 12, 폭 2.49, 높이 3.5m: 공개 제원의 흔한 크기). deg: 앞이 보는 방향(건물 축, 동쪽 0)"""
    m='zb_bus%d'%k;ST=[(-6.,.90,.12),(-5.9,.965,.05),(-5.65,1,0)]+[(s,1,0) for s in np.linspace(-5.2,5.2,11)]+[(5.6,.995,0),(5.86,.955,.06),(6.,.88,.16)];pr=np.array(PROF);n=len(pr);H=597
    with frame((u,v),deg):
        for sd in(1,-1):
            V=np.array([[(s,sd*p[0]*w,z+p[1]-t*(p[1]/3.5)**2) for p in pr] for s,w,t in ST]);dS=np.gradient(V,axis=0);dP=np.gradient(V,axis=1);N=np.cross(dS,dP);N*=np.sign((N*np.array([0,sd,.01])).sum(-1,keepdims=True)+1e-9);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
            a=AJ+np.radians(deg);R=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]);mm=6-V[...,0];uv=np.stack([mm/12. if sd>0 else 1-mm/12.,((0 if sd>0 else 600)+H-pr[None,:,1]/3.5*H*.995)/2048.*np.ones(V.shape[:2])],-1);f=[t for i in range(len(ST)-1) for j in range(n-1) for q in[i*n+j] for t in([q,q+1,q+n+1],[q,q+n+1,q+n])];B.addfix(m,M(V.reshape(-1,3)),N.reshape(-1,3)@R,uv.reshape(-1,2),f)
        for e,(s,w,t),x0 in((1,ST[-1],20),(-1,ST[0],780)):
            P_=np.array([(q,p-t*(p/3.5)**2) for q,p in [(-a*w,b) for a,b in PROF]+[(a*w,b) for a,b in PROF[-2::-1]]]);fc=earcut.triangulate_float64(P_,np.array([len(P_)],'u4')).reshape(-1,3).astype(int);uv=np.c_[(x0+(P_[:,0]*e*1.12+1.3)*700/2.6)/2048.,(1200+820-P_[:,1]*820/3.42)/2048.];B.addfix(m,M(np.c_[np.full(len(P_),s),P_[:,0],z+P_[:,1]]),np.tile(dirv(0,(e,0,0)),(len(P_),1)),uv,fc)
        bx('zb_tyre',-5.8,5.8,-1.12,1.12,z+.29,z+.30,'D')
        for s in(3.45,-2.65):
            for sd in(1,-1):
                t=np.linspace(0,2*np.pi,21);c=np.stack([np.cos(t),np.sin(t)],1)
                for r0,r1,o,mt in((0.,.17,1.262,'zb_dk'),(.17,.31,1.258,'zb_hub'),(.31,.50,1.254,'zb_tyre')):V=np.concatenate([np.c_[s+c[:,0]*r,np.full(21,sd*o),z+.5+c[:,1]*r] for r in(r0,r1)]);B.addfix(mt,M(V),np.tile(dirv(0,(0,sd,0)),(42,1)),V[:,[0,2]],[q for i in range(20) for q in([i,i+1,i+22],[i,i+22,i+21])])
                V=np.concatenate([np.c_[s+c[:,0]*.5,np.full(21,sd*o),z+.5+c[:,1]*.5] for o in(.95,1.254)]);B.addfix('zb_tyre',M(V),np.array([dirv(0,(a,0,b)) for a,b in np.r_[c,c]]),V[:,[0,2]],[q for i in range(20) for q in([i,i+1,i+22],[i,i+22,i+21])])
        for sd in(1,-1):B.tube('zb_dk',M([(5.7,sd*1.05,z+3.1),(6.25,sd*1.25,z+3.05),(6.35,sd*1.3,z+2.75)]),.025,6);bx('zb_dk',6.27,6.40,min(sd*1.18,sd*1.42),max(sd*1.18,sd*1.42),z+2.25,z+2.78,'NSEWTD')
def winwall(a,b,hint,z1,sill=1.15,full=False,step=1.5,dep=.75,mat='zb_white'):
    """바깥쪽 유리벽: 허리 아래는 안으로 기운 흰 판(사진), 위는 창"""
    h=np.array(hint,float)
    if not full:
        a_,b_=np.array(a,float),np.array(b,float)
        for p,q in split(a,b,3.):q4(mat,[(*(p+h*dep),.10),(*(q+h*dep),.10),(*(q+h*.12),sill),(*(p+h*.12),sill)],(*h,.7),.2,None,3.);q4('zb_white',[(*(p+h*.12),sill),(*(q+h*.12),sill),(*q,sill),(*p,sill)],(0,0,1),.3);q4('zb_dk',[(*(p+h*(dep-.05)),0),(*(q+h*(dep-.05)),0),(*(q+h*(dep-.05)),.1),(*(p+h*(dep-.05)),.1)],(*h,0))
        solid(tuple(a_+h*dep),tuple(b_+h*dep),0,2.);g=PG([tuple(a_),tuple(b_),tuple(b_+h*dep),tuple(a_+h*dep)]);sol(orient(g))
    else:sill=.15;wall('zb_white',a,b,0,.15,h,.3,3.,False);solid(a,b,0,2.4)
    zt=z1-.35;wall('zb_white',a,b,zt,z1,h,.3,3.,False)
    for i,(p,q) in enumerate(split(a,b,step)):
        d=(q-p)/np.hypot(*(q-p));c=p;w=.05
        for x0,x1 in((-w,w),):bxl('zb_white',c+d*x0,c+d*x1,h*.10,sill,zt)
        for z in((sill+.04,zt-.04) if not full else (2.4,)):bxl('zb_white',p,q,h*.06,z-.03,z+.03,True)
        for s in(1,-1):q4('kglasst',[(*(p+h*.02*s),sill),(*(q+h*.02*s),sill),(*(q+h*.02*s),zt),(*(p+h*.02*s),zt)],(*(h*s),0))
def bxl(mat,a,b,o,z0,z1,tb=False):
    """벽 선 a-b 앞에 두께 o로 붙인 막대"""
    a,b,o=np.array(a,float),np.array(b,float),np.array(o,float);q4(mat,[(*(a+o),z0),(*(b+o),z0),(*(b+o),z1),(*(a+o),z1)],(*o*10,0));d=b-a
    for p,s in((a,-1),(b,1)):q4(mat,[(*p,z0),(*(p+o),z0),(*(p+o),z1),(*p,z1)],(*(d*s),0))
    if tb:[q4(mat,[(*a,z),(*b,z),(*(b+o),z),(*(a+o),z)],(0,0,s)) for z,s in((z1,1),(z0,-1))]
def liftd(u,v,d,z=0.):
    F=FR(u,v,d,z);F.box('steel',-.72,.72,-.05,0,0,2.3,'xXyZ',res=.2);F.box('zb_hub',-.6,.6,-.06,-.05,0,2.14,'xXyZ',res=.2);F.box('blackm',-.008,.008,-.064,-.06,0,2.14,'xXy');ab(F,'ev',0,2.4,.42,.28,-.03,True)
def dline(m,pts,w=.12,z=.004):[strip(m,a,b,w,cst(z),3.,dz=.0,res=.5) for a,b in zip(pts,pts[1:])]
def tacq(m,a,b,z,w=.15):
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));d=(b-a)/L;h=np.array([-d[1],d[0]])*w
    for p,q in split(a,b,1.2):
        p,q=np.array(p,float),np.array(q,float);k=np.hypot(*(q-p))/.6;q4(m,[(*(p-h),z+.006),(*(q-h),z+.006),(*(q+h),z+.006),(*(p+h),z+.006)],(0,0,1),.6,[(0,0),(0,k),(.5,k),(.5,0)])
def tacb(pts,z=0.,m='zb_tac'):
    for a,b in zip(pts,pts[1:]):
        tacq(m,a,b,z)
def dlw(u,v,z,k=1,r=.11):p=C(u,v);PR.Fr(B,p,(0,-1)).lathe('zu_lampbox',0,0,[(.001,z-.008),(r*.8,z-.008),(r,z-.001)],14);LAMPS.append((*p,z-.08,k))
def fins(a,b,hint,z,L=1.5,step=.72):
    """지붕 끝에서 뻗은 흰 판살(사진)"""
    a,b=np.array(a,float),np.array(b,float);h=np.array(hint,float);d=(b-a)/np.hypot(*(b-a))
    for t in np.arange(.4,np.hypot(*(b-a)),step):
        p=a+d*t;w=d*.15
        for zz,s in((z+.10,1),(z,-1)):q4('zb_white',[(*(p-w),zz),(*(p+w),zz),(*(p+w+h*L),zz+.12),(*(p-w+h*L),zz+.12)],(0,0,s))
        for o,s in((w,1),(-w,-1)):q4('zb_white',[(*(p+o),z),(*(p+o+h*L),z+.12),(*(p+o+h*L),z+.22),(*(p+o),z+.10)],(*(d*s),0))
        q4('zb_white',[(*(p-w+h*L),z+.12),(*(p+w+h*L),z+.12),(*(p+w+h*L),z+.22),(*(p-w+h*L),z+.22)],(*h,0))
def canopy(P_,z0,z1,cm='zb_cpan',um=(3.6,3.6),res=.25):
    for g in polys(P_):
        g=orient(g);flat(cm,g,z0,False,res,um);flat('zt_roof',PG(g.exterior),z1,True,1.,4.)
        for r in[g.exterior]+list(g.interiors):
            c=np.array(r.coords)
            for a,b in zip(c,c[1:]):
                if np.hypot(*(b-a))>.05:wall('zb_white',a,b,z0,z1,nrm_out(a,b),.4,3.,False,step=6.)
def dirof(a,b):return np.degrees(np.arctan2(b[1]-a[1],b[0]-a[0]))
def rngw(P_,fn,res=.2):
    """외곽 벽. fn(가운데 u,v,a,b)이 None이면 트임, (재질, 무늬 크기, z0, z1)이면 벽"""
    ringwalls(P_,0,4.,lambda s,n,a,b:(lambda k:None if k is None else (k[0],k[1],(k[2],k[3])))(fn(s,n,a,b)),res)
def colq(u0,u1,v0,v1,z):R_=M([(u0,v0,z),(u0,v1,z),(u1,v1,z),(u1,v0,z)]);B.col.append(np.array([R_[[0,1,2]],R_[[0,2,3]]]))
