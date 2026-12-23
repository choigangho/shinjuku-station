OWNB=unary_union(OWN)
def wallpoly(mat,R,um,vm,z00,flat_=.35,zmin=-99):
    r=np.array(R[0]);n=np.zeros(3)
    for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
    l=np.linalg.norm(n)
    if l<.4:return
    n/=l
    if abs(n[2])>flat_:return roofpoly('zg_roofd',R)
    d=np.array([-n[1],n[0]])/np.hypot(n[0],n[1]);o=r[0,:2];K=[np.c_[(np.array(q)[:,:2]-o)@d,np.array(q)[:,2]] for q in R]
    for p in polys(Polygon(K[0],K[1:]).buffer(0).intersection(box(-999,zmin,999,999))):
        v,f=tri(orient(p));V=np.c_[o+v[:,:1]*d,v[:,1]];nn=np.r_[n[:2]/np.hypot(*n[:2]),0]
        if abs(n[2])>.02:nn=n;V[:,:2]=o+v[:,:1]*d-(v[:,1:2]-r[0,2])*n[2]/np.hypot(*n[:2])*n[:2]/np.hypot(*n[:2])
        B.addfix(mat,V,np.tile(nn,(len(V),1)),np.c_[v[:,0]/um,-(v[:,1]-z00)/vm],f)
def roofpoly(mat,R):
    r=np.array(R[0])
    for p in polys(Polygon(r[:,:2],[np.array(q)[:,:2] for q in R[1:]]).buffer(0)):
        A_=np.c_[r[:,:2]-r[0,:2],np.ones(len(r))];k=np.linalg.lstsq(A_,r[:,2],rcond=None)[0];v,f=tri(orient(p));B.addfix(mat,np.c_[v,(v-r[0,:2])@k[:2]+k[2]],np.tile([0,0,1.],(len(v),1)),v/8.,f)
TXB=[('zdo_f0',18,21),('zdo_f1',18,20),('zdo_f2',20,21),('zdo_f3',24,21),('zg_b0',24,22),('zg_b1',22,21),('zg_b3',24,22),('zg_b4',24,22)];SEE=ROAD.buffer(9.).intersection(bx(-150,200,-46,46));cnt=0
for b in BG:
    k=b['id'];i=int(k);m,um,vm=TXB[i%8];A_=np.concatenate([np.array(R[0]) for t,R in b['P']]);g0=A_[:,2].min()
    if k in('1317','2771'):m,um,vm='zdo_f0',20,21
    if k in('318','1781','613'):m,um,vm='zdo_f3',24,21
    for t,R in b['P']:
        if t!='W':roofpoly('zg_roofd' if i%3 else 'zg_conc',R);continue
        r=np.array(R[0]);e=r[:,:2]-r[0,:2];j=np.hypot(*e.T).argmax();L=np.hypot(*e[j]);mid=(r[0,:2]+r[j,:2])/2
        if L>.3 and b['f']:
            ts=[r[0,:2]+(r[j,:2]-r[0,:2])*q for q in(.2,.5,.8)]
            if all(OWNB.distance(Point(q))<(1.0 if k!='1317' else 1.4) for q in ts):
                dd=(r[j,:2]-r[0,:2])/L;q0=OWNB.interpolate(OWNB.project(Point(mid)))
                if r[:,2].min()<(24 if k=='751' else 12) or k in('1398','1464','3086','1475'):continue
        n=np.zeros(3)
        for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
        lo=r[:,2].min()<g0+2.;near=lo and np.linalg.norm(n)>6 and abs(n[2])<.2*np.linalg.norm(n) and SEE.contains(Point(mid+n[:2]/np.hypot(*n[:2])*1.))
        wallpoly(m,R,um,vm,g0,zmin=g0+4.4 if near else -99)
        if near:                                                               # 옆길에 닿은 벽의 1층: 셔터와 문, 작은 간판
            n/=np.linalg.norm(n);d=np.array([-n[1],n[0]]);s=r[:,:2]@d;p,q=r[s.argmin(),:2],r[s.argmax(),:2];F=Face(p,q)
            if F.n@n[:2]<0:F=Face(q,p)
            nn=max(1,int(round(F.L/5.)));w=F.L/nn
            for a in range(nn):
                u0,u1=a*w,(a+1)*w;gi=gz(F,(u0+u1)/2);F.q('zg_tilef',u0,u1,gi-.5,g0+4.42,0.,res=.35,uvm=1.2)
                if w<2.4:continue
                t_=(cnt*7+cnt//3)%5;x0,x1=u0+.4,u1-.4;cnt+=1
                if t_ in(0,3):F.box('zg_shut',x0,x1,0,.05,gi,gi+2.7,'flrt',.25,1.9)
                else:F.box('zdo_dkm',x0,x1,0,.05,gi,gi+2.8,'flrt');[F.q('zdo_in' if t_<3 else 'zdo_gl1',x0+(x1-x0)*h/3+.05,x0+(x1-x0)*(h+1)/3-.05,gi+.1,gi+2.7,.056,uv=AO['g%d'%((cnt+h)%8)] if t_<3 else None,sub=(1,1)) for h in range(3)]
                if t_!=3:fascia(F,x0,x1,gi+2.95,gi+3.75,'s%d'%((cnt*5)%24),'zdo_white' if cnt%2 else 'zdo_dkm')
