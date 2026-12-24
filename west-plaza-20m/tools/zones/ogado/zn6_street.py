# 굴다리 동쪽의 둑, 큰길의 거리 물건, 길 위의 표시, 북쪽 광장, 버스와 열차. zone.py에서 exec로 읽는다(zn6_build.py 다음)
# 물건의 자리와 개수, 담쟁이와 방음벽의 모양은 거리 사진을 보고 어림한 것(추정)
r7=np.random.default_rng(6060)
NESL=[(-47.,469.),(-30.,464.5),(-8.,470.),(3.83,477.)]
for P,S in((CB_,EB),(CS_,CSB),(NESL,NES)):kerbface(P,S)
# ---------- 둑: 붉은 벽돌벽, 콘크리트 갓, 골이 진 가림벽, 담쟁이
IV=('ivy','ivy2','ivy','wil2','dry')
def ivy6(F,u0,u1,zt,drop,n,seed,o=.05):
    """갓에서 늘어진 담쟁이: 몇 갈래로 모여 아래로 갈수록 성긴 잎"""
    g=np.random.default_rng(seed);k=max(1,int((u1-u0)*1.6));c=g.uniform(u0,u1,k);d=drop*g.uniform(.35,1.,k);i=g.integers(k,size=n);t=g.uniform(0,1,n)**1.5;u=c[i]+g.normal(0,.26,n)*(1-.55*t)+.12*np.sin(t*7+i);z=zt+.10-d[i]*t;w=o+g.uniform(0,.13,n)*(1-.5*t)
    q=(u>.02)&(u<F.L-.02);leafs(np.array([F.p(a,b,h) for a,b,h in zip(u[q],w[q],z[q])]),IV,.105,seed)
    for a,b in zip(c[:k],d):pipe([F.p(a,o-.03,zt),F.p(a+.05,o-.03,zt-b*.45),F.p(a-.03,o-.03,zt-b*.9)],.008,3,'dbrn')
def bank6(P,top,op=None,bar=True,ivy=1.,seed=0,mural=None):
    L=0.
    for i,(a,b) in enumerate(zip(P,P[1:])):
        F=Face(a,b);cu=[0,F.L]
        if op:
            x=LineString([F.a,F.b]).intersection(LineString([(-90,TY(-90)),(20,TY(20))]))
            if not x.is_empty and Point(op[0]).distance(x)<6:u=np.hypot(x.x-F.a[0],x.y-F.a[1]);cu=[0,u-op[1],u+op[1],F.L]
        for j,(u0,u1) in enumerate(zip(cu,cu[1:])):
            hole=len(cu)==4 and j==1
            for p,q in seg((u0,0),(u1,0),3.):
                p,q=p[0],q[0];z=lambda u:op[2] if hole else float(Fz(*F.p(u,.05,0)[:2]))-.35
                du,dv,fl=float(r7.random())*8/8,int(r7.integers(0,12))/12,(1 if r7.random()<.5 else -1);du=round(du*8)/8;U_=lambda u:fl*(L+u)/3+du;P4('zn6_rbr',[F.p(p,0,z(p)),F.p(q,0,z(q)),F.p(q,0,top-.72),F.p(p,0,top-.72)],.2,uv=[(U_(p),dv-z(p)/3),(U_(q),dv-z(q)/3),(U_(q),dv-(top-.72)/3),(U_(p),dv-(top-.72)/3)]);fbx(F,'gry',p-.012,p+.012,0,.004,max(z(p),z(p)),top-.72,'f') if not hole else None
        tbx(F,'con',-.02,F.L+.02,-.45,.10,top-.72,top+.36,'fkt',.3);tbx(F,'con',-.02,F.L+.02,0.,.10,top-.72,top-.70,'b')
        for u in np.arange(3.,F.L,3.):fbx(F,'tar',u-.008,u+.008,.10,.103,top-.72,top+.36,'f')
        for u in np.arange(1.4,F.L-.4,2.6):                                         # 물 빼는 구멍과 녹물
            z=float(Fz(*F.p(u,.05,0)[:2]))+.55
            if not any(len(cu)==4 and cu[1]-.4<u<cu[2]+.4 for _ in(0,)) and z<top-1.4:rev(Loc(F.p(u,.0,z),(*F.d,0),(0,0,1),(*F.n,0)),[(.045,0),(.045,.05),(.034,.05),(.001,.01)],'gry',8)
        if bar:                                                                  # 둑 위의 가림벽
            z0=top+.36
            for p,q in seg((0,0),(F.L,0),4.):
                p,q=p[0],q[0]
                for G,s in((F,1),(Face(F.b,F.a),-1)):u0,u1=(p,q) if s>0 else (F.L-q,F.L-p);o=-.30 if s>0 else .36;P4('zn6_bar',[G.p(u0,o,z0),G.p(u1,o,z0),G.p(u1,o,z0+1.96),G.p(u0,o,z0+1.96)],.3,uv=[((L+u0)/2,0),((L+u1)/2,0),((L+u1)/2,-.98),((L+u0)/2,-.98)])
            for u in np.arange(.05,F.L,2.):fbx(F,'crm',u-.05,u+.05,-.42,-.22,z0-.02,z0+2.04,'flrtk')
            fbx(F,'crm',0,F.L,-.40,-.26,z0+1.96,z0+2.0,'ftk')
        if ivy:
            for u in np.arange(0,F.L,3.):
                w=max(0,sin((L+u)*.23+seed)*.8+sin((L+u)*.61)*.5+.25)*ivy
                if w>.12:ivy6(F,u,min(F.L,u+3.),top+.36,min(3.2,.9+2.4*w),int(760*min(1.,w)+60),int(L*7+u*3)+seed,.12)
        L+=F.L
    return L
bank6(ES_,TOP,((-9,TY(-9)),1.25,tz(-9.)),True,1.,3)
NBW=[(-91.2,NB(-91.2)),*[p for p in BW if p[1]>466]][::-1];NBE=[(-50.,NB(-50.)),*[p for p in BE if p[1]>469]]
bank6(NBW,TOP,None,False,.0,5);bank6(NBE,TOP,None,True,.6,9)
# 북쪽 모퉁이: 콘크리트 벽의 큰 그림과 보행자 표지
F=Face((-33.6,392.4),(-36.,404.)) ;F=Face(ES_[-3],ES_[-2]) if 0 else F
G=Face(ES_[-3],ES_[-2]) if 0 else None
for a,b,k,u0,u1 in((ES_[-3],ES_[-2],'mw',None,None),):
    F=Face(a,b);w=min(F.L-.6,11.);z=max(gf(F,F.L/2-w/2),gf(F,F.L/2+w/2))+.75;h=w/AR6('mw');tbx(F,'con',F.L/2-w/2-.25,F.L/2+w/2+.25,0,.07,z-.95,z+h+.2,'flrt',.3);at6(F,'mw',F.L/2-w/2,F.L/2+w/2,.075,z,z+h)
F=Face(ES_[-2],ES_[-1]);g=gf(F,F.L/2);tbx(F,'con',0,F.L,0,.07,g-.5,TOP-.72,'flrt',.3);bd6(F,'blu',F.L*.4,.62,g+1.6,.12);bd6(F,'dmg',F.L*.4+1.1,.6,g+1.7,.10)
# 발치의 생울타리: 걷는 자리를 빼고 한 줄
EL_=LineString([p for p in BE if 316<p[1]<404])
for i,s in enumerate(np.arange(2.,EL_.length-2.,1.72)):
    p=np.array(EL_.interpolate(s).coords[0]);q=np.array(EL_.interpolate(s+.2).coords[0]);d=(q-p)/np.hypot(*(q-p));n=np.array([d[1],-d[0]]);c=p+n*.62
    if abs(sin(s*.11+1.))<.10:continue
    bput(('st_hedge','st_hedge_thin','st_hedge')[i%3],*c,np.arctan2(n[1],n[0])+(3.14159 if i%2 else 0))
    for u,v in zip(p[None]+n*.15,p[None]+n*1.05):pass
kb=[p for p in np.array(EL_.parallel_offset(1.12,'right').simplify(.05).coords)];kb=kb if kb[0][1]<kb[-1][1] else kb[::-1]
for a,b in zip(kb,kb[1:]):
    for p,q in seg(a,b,3.):F=Face(p,q);z0,z1=float(Fz(*p)),float(Fz(*q));[P4('zna_con',Q,.25,(3.6,3.6)) for Q in([F.p(0,.0,z0-.1),F.p(F.L,0,z1-.1),F.p(F.L,0,z1+.20),F.p(0,0,z0+.20)],[F.p(0,0,z0+.20),F.p(F.L,0,z1+.20),F.p(F.L,-.12,z1+.20),F.p(0,-.12,z0+.20)],[F.p(F.L,-.12,z1-.1),F.p(0,-.12,z0-.1),F.p(0,-.12,z0+.20),F.p(F.L,-.12,z1+.20)])]
soil=unary_union([Polygon([*np.array(EL_.coords),*kb[::-1]]).buffer(0)]);ground2('zg_trunk' if 0 else 'zna_con',soil,3.6,lambda x,y:Fz(x,y)+.05) if 0 else None;obs(soil.buffer(.03));
for a,b in zip(kb,kb[1:]):
    for p,q in seg(a,b,2.):
        F=Face(p,q);P4(AT,[F.p(0,-.12,float(Fz(*p))+.12),F.p(F.L,-.12,float(Fz(*q))+.12),F.p(F.L,-1.12,float(Fz(*q))+.12),F.p(0,-1.12,float(Fz(*p))+.12)],None,uv=[uc('dbrn')]*4,sub=(2,1));leafs(np.array([[*F.p(u,-o,0)[:2],float(Fz(*p))+.14] for u,o in zip(r7.uniform(0,F.L,14),r7.uniform(.15,1.,14))]),('dry','brn','dry','ivy2'),.07,int(p[1]*31)%9973)
# ---------- 가로수, 말뚝과 사슬, 가로등
def tree6(x,y,s,S):
    bput(('st_ginkgo_tall','st_ginkgo_slim')[s%2],x,y,s*1.7);bput('st_tree_pit',x,y,1.57+.3,dz=-.13);obs(Point(x,y).buffer(.34,quad_segs=2));g=np.random.default_rng(s)
    for _ in range(4):
        u,v=x+g.normal(0,1.3),y+g.normal(0,1.6)
        if S.buffer(-.35).contains(Point(u,v)):bput('st_leaves_patch',u,v,g.uniform(0,6.28),dz=.012)
def chain6(p,d,l=2.5):
    """돌빛 말뚝과 늘어진 쇠사슬 두 줄"""
    a,b=p-d*l/2,p+d*l/2;z0,z1=float(Fz(*a)),float(Fz(*b));L=Loc((*a,z0),(*d,0),(-d[1],d[0],0));cube(L,'con',-.075,.075,-.075,.075,-.1,.80,.018,f='xXyYZ');cube(L,'lgry',-.078,.078,-.078,.078,.66,.70,0,f='xXyY')
    for h,s in((.62,.10),(.36,.10)):pipe([(*(a+(b-a)*t),z0+(z1-z0)*t+h-s*4*t*(1-t)) for t in np.linspace(.03,.97,7)],.011,5,'gry')
def row6(P,S,o,t0,t1,st):
    s_=SG(P,S);return [(p,(q-p)/np.hypot(*(q-p))) for p,q in along(P,o*s_,t0,t1,st)]
LS=LineString(CS_).length;TS=[8.,17.,38.,47.,56.,66.,75.,84.,93.,102.];XK=[(-13.2,406.4),(11.6,331.6),(-7.9,427.)]
for i,s in enumerate(TS):
    for p,d in row6(CS_,CSB,.85,s,s+.5,1.):
        if min(np.hypot(p[0]-a,p[1]-b) for a,b in XK)>(3.6 if i else 3.):tree6(*p,60+i,CSB)
for i,(p,d) in enumerate(row6(CS_,CSB,.34,3.,LS-6.,2.62)):
    if min(np.hypot(p[0]-a,p[1]-b) for a,b in XK[:2])<3.6:continue
    chain6(p,d,2.62) if p[1]<398 else bput('st_guard_green',*p,np.arctan2(d[0],-d[1]));obs(LineString([p-d*1.25,p+d*1.25]).buffer(.07))
for i,(p,d) in enumerate(row6(CB_[2:],EB,.34,3.,92.,2.62)):
    if min(np.hypot(p[0]-a,p[1]-b) for a,b in((-32.4,406.),(5.6,313.6)))<3.4:continue
    chain6(p,d,2.62);obs(LineString([p-d*1.25,p+d*1.25]).buffer(.07))
for x,y,a in((-12.9,404.,3.1),(-7.4,374.6,3.3),(.2,351.6,3.5),(-22.6,364.,.25),(-12.6,331.8,.4),(-7.4,436.,2.4),(-29.,389.6,.25)):lamp_road(x,y,a,9.8)
for x,y,a in((-33.2,408.4,-.1),(-12.8,408.9,3.05),(-9.2,431.6,2.5),(3.9,315.4,.9),(10.6,335.2,-2.2)):bput('st_signal_car',x,y,a,False,.2)
for x,y,a in((-32.6,403.4,.0),(-13.2,403.6,3.14),(12.6,332.8,-1.9),(6.8,312.4,1.23)):bput('st_signal_ped',x,y,a,False,.2)
for n,x,y,a,o in(('st_box_green',-12.3,414.4,.0,.5),('st_box_grey',-11.9,395.8,.1,.35),('st_cabinets',-26.6,383.6,3.3,.0),('st_box_green',-19.9,360.2,3.4,.5),('st_box_grey',-3.7,362.6,.3,.35),('st_parking_sign',-10.6,392.6,3.2,.3),('st_sign_nopark',-8.9,381.8,3.3,.15),('st_sign_street',-.3,353.6,3.5,.15),('st_sign_oneway',-3.4,374.2,3.2,.15),('st_postbox',6.1,339.8,-2.2,.35),('st_notice_tall',-12.8,411.6,3.1,.3),('st_bike_city',-6.,376.2,.9,.45),('pv_bike_black',-5.5,376.9,1.,.45),('st_bike_electric',-2.8,366.2,.4,.45),('st_dumpster',-4.3,370.9,-2.2,.7),('st_card_bundle',-4.9,372.2,.3,.3),('st_cone_disc',-3.6,372.4,0,.2),('st_trash_net',-8.6,397.4,2.6,.5),('pl_bus_stop',-17.4,352.6,.3,.25),('pl_bench_four',-18.9,351.4,.3,.0),('st_ashtray',-5.8,402.4,-1.8,.2),('st_bollard_sus',-10.6,400.6,0,.14),('st_bollard_sus',-10.9,402.4,0,.14),('st_scooter',-1.8,401.6,1.2,.6),('st_bike_folding',-3.4,402.2,1.3,.45),('st_planter_brick',-9.4,403.4,2.8,.0),('st_sign_spin',-9.,393.4,3.1,.3),('st_flower_stand',10.2,337.,-2.2,.0),('st_mirror',8.1,341.0,-2.4,.15)):bput(n,x,y,a,False,o)
obs(box(-9.9,403.0,-8.8,403.9))
for i,(x,y) in enumerate(((4.4,402.9),(2.7,403.4),(1.0,403.9),(-.7,404.4))):bput('st_hedge',x-1.6,y-1.45,-1.86) if 0 else None
for x,y,a,k in((-14.0,426.6,2.4,'p150'),):                                       # 파란 주차장 표지
    z=float(Fz(x,y));pipe([(x,y,z-.05),(x,y,z+4.4)],.05,8,'lgry');d=np.array([cos(a),sin(a)]);t=np.array([-d[1],d[0]]);G=Face(np.array([x,y])+d*.07-t*.5,np.array([x,y])+d*.07+t*.5);G=G if G.n@d>0 else Face(G.b,G.a);bd6(G,k,.5,.96,z+2.85,.05,back=0.);obs(Point(x,y).buffer(.15,quad_segs=2))
for x,y,a,k in((-13.0,420.4,3.0,'yel0'),(-24.7,378.,.25,'yel1'),(-1.9,358.,3.4,'yel1')):
    z=float(Fz(x,y));d=np.array([cos(a),sin(a)]);t=np.array([-d[1],d[0]])
    for s in(1,-1):c=np.array([x,y])+d*.03*s;G=Face(c-t*s*.15,c+t*s*.15);at6(G,k,0,.30,.0,z+.55,z+1.95);
    fbx(Face(np.array([x,y])-t*.16,np.array([x,y])+t*.16),'yel',0,.32,-.028,.028,z+.0,z+1.97,'lrt');obs(Point(x,y).buffer(.2,quad_segs=2))
# ---------- 지하상가 출구: 스테인리스 처마와 낮은 벽, 아래로 내려가는 계단
def exit6(c,d,l=5.8,w=2.1):
    d=np.array(d)/np.hypot(*d);n=np.array([-d[1],d[0]]);c=np.array(c,float);a=c-d*l/2;g=float(Fz(*(a-d*.3)))+.02;Q=lambda s,t:c+d*s+n*t;H=2.72;m=11
    for i in range(m):                                                            # 계단
        s0,s1=-l/2+.25+i*.30,-l/2+.25+(i+1)*.30;z=g-.165*(i+1);L=Loc((*Q(s0,0),0),(*n,0),(*d,0));P4('zg_step',[(*Q(s0,-w/2),z),(*Q(s1,-w/2),z),(*Q(s1,w/2),z),(*Q(s0,w/2),z)],.15,(1.2,1.2));P4('zg_step',[(*Q(s0,-w/2),z),(*Q(s0,w/2),z),(*Q(s0,w/2),z+.165),(*Q(s0,-w/2),z+.165)],.15,(1.2,1.2));P4(AT,[(*Q(s0,-w/2),z+.168),(*Q(s0+.04,-w/2),z+.168),(*Q(s0+.04,w/2),z+.168),(*Q(s0,w/2),z+.168)],None,uv=[uc('yel')]*4) if i%1==0 else None
    P4('zna_slb',[(*Q(-l/2,-w/2),g),(*Q(-l/2+.25,-w/2),g),(*Q(-l/2+.25,w/2),g),(*Q(-l/2,w/2),g)],.2,(2.4,2.4));zb=g-.165*m;s1=-l/2+.25+m*.30;P4('zg_step',[(*Q(s1,-w/2),zb),(*Q(l/2,-w/2),zb),(*Q(l/2,w/2),zb),(*Q(s1,w/2),zb)],.2,(1.2,1.2))
    for t,s in((w/2,-1),(-w/2,1)):                                                # 안쪽 벽(타일)과 바깥 벽
        F=Face(Q(-l/2,t),Q(l/2,t));F=F if F.n@(n*s)>0 else Face(F.b,F.a);wall(F,'wtl',0,F.L,zb-.1,g+1.05,(),res=.2);O=Face(F.b-n*s*.16,F.a-n*s*.16);[P4('zg_steel',[O.p(p[0],0,float(Fz(*O.p(p[0],0,0)[:2]))-.3),O.p(q[0],0,float(Fz(*O.p(q[0],0,0)[:2]))-.3),O.p(q[0],0,g+1.05),O.p(p[0],0,g+1.05)],.2,(1.5,1.5)) for p,q in seg((0,0),(O.L,0),1.5)];P4('zg_steel',[(*Q(-l/2,t),g+1.05),(*Q(l/2,t),g+1.05),(*(Q(l/2,t)-n*s*.16),g+1.05),(*(Q(-l/2,t)-n*s*.16),g+1.05)][::s],.2,(1.5,1.5));pipe([(*(Q(-l/2+.1,t)+n*s*.09),g+.86),(*(Q(-l/2+.4,t)+n*s*.09),g+.80),(*(Q(s1,t)+n*s*.09),zb+.86)],.022,8,'stl');E=Face(Q(-l/2,t),Q(-l/2,t)-n*s*.16);E=E if E.n@d<0 else Face(E.b,E.a);E.q('zg_steel',0,E.L,g-.4,g+1.05,0.,res=None)
    F=Face(Q(l/2,-w/2),Q(l/2,w/2));F=F if F.n@d<0 else Face(F.b,F.a);wall(F,'wtl',0,F.L,zb-.1,g+H,[(.35,w-.35,zb-.1,zb+2.2)],res=.2);fbx(F,'blk',.35,w-.35,-1.2,-1.15,zb-.1,zb+2.2,'f');P4('zg_step',[F.p(.35,0,zb),F.p(w-.35,0,zb),F.p(w-.35,-1.2,zb),F.p(.35,-1.2,zb)],None);[P4('zna_wtl',[F.p(x,-1.2 if x<1 else 0,zb),F.p(x,0 if x<1 else -1.2,zb),F.p(x,0 if x<1 else -1.2,zb+2.2),F.p(x,-1.2 if x<1 else 0,zb+2.2)],None,(2.,2.)) for x in(.35,w-.35)];K_b=Face(F.b-d*-.16,F.a-d*-.16);K_b.q('zg_steel',0,K_b.L,g-.8,g+H,0.,res=.2,uvm=1.5)
    bd6(F,'sub4',w/2,1.8,zb+2.32,.06,lit=True);bd6(F,'sub',w/2,1.9,zb+3.0,.06,lit=True)
    R=[Q(-l/2-.5,-w/2-.35),Q(l/2+.2,-w/2-.35),Q(l/2+.2,w/2+.35),Q(-l/2-.5,w/2+.35)];zt=lambda p:g+H+.18+.05*((np.array(p)-c)@d)/l   # 처마
    P4('zg_steel',[(*p,zt(p)+.30) for p in R],.3,(1.5,1.5));P4('zg_steel',[(*p,zt(p)) for p in R[::-1]],.2,(1.5,1.5),sub=(1,5));[fbx(Face(a_,b_),'stl',0,np.hypot(*(b_-a_)),0,.005,g+H+.13,g+H+.52,'f') for a_,b_ in zip(R,R[1:]+R[:1])]
    for s in np.arange(-l/2-.2,l/2,.42):p,q=Q(s,-w/2-.3),Q(s,w/2+.3);G=Face(p,q);fbx(G,'gry',0,G.L,-.01,.01,g+H+.10,g+H+.17,'fkb')
    for s,t in((-l/2-.05,w/2+.08),(-l/2-.05,-w/2-.08),(.6,w/2+.08),(.6,-w/2-.08)):cube(Loc((*Q(s,t),0),(*n,0),(*d,0)),'stl',-.07,.07,-.07,.07,g-.3,g+H+.2,.01,f='xXyY')
    G=Face(R[3],R[0]);G=G if G.n@d<0 else Face(R[0],R[3]);bd6(G,'sub4',G.L/2,2.2,g+H+.02,.10,h=.62,lit=True)
    for s in(-1.6,.6):L=Loc((*Q(s,0),g+H+.05),(*n,0),(*d,0));cube(L,'wht',-.6,.6,-.08,.08,0,.05,0,f='xXyYz',mat=LIT);LAMPS.append((*Q(s,0),g+H-.1,8))
    LAMPS.append((*Q(l/2-.6,0),zb+2.,8));E=Face(Q(-l/2-.02,-w/2-.10),Q(-l/2-.02,-w/2-.72));E=E if E.n@d<0 else Face(E.b,E.a);bd6(E,'subm',.31,.6,g+1.0,.06,lit=True);[fbx(E,'stl',x-.03,x+.03,-.02,.03,g-.2,g+2.0,'flrtk') for x in(-.02,.64)]
    obs(Polygon([Q(s,t) for s,t in((-l/2-.1,-w/2-.75),(l/2+.25,-w/2-.4),(l/2+.25,w/2+.4),(-l/2-.1,w/2+.4))]))
exit6((-7.9,427.),(.55,.835))
# ---------- 길 위의 표시: 가장자리 선, 화살표, 빗금과 주황 규제봉, 짐 부리는 칸
def paint(V,m='zna_lin',dz=.009):
    """길 위의 흰(노란) 모양 하나. V는 꼭짓점"""
    p=Polygon(V).buffer(0).intersection(road_);ground2(m,p,2.,Fr,0.,dz) if not p.is_empty else None
def arrow(x,y,a,k='s',s=1.):
    d=np.array([cos(a),sin(a)]);n=np.array([-d[1],d[0]]);c=np.array([x,y]);q=lambda *P:paint([c+d*u*s+n*v*s for u,v in P])
    q((-2.3,-.08),(1.,-.08),(1.,.08),(-2.3,.08));q((.9,-.42),(2.3,0),(.9,.42)) if 's' in k else None
    for t,h in(('l',1),('r',-1)):
        if t in k:q((-.5,.08*h),(.6,.55*h),(.85,.42*h),(-.1,-.02*h));q((.15,.78*h),(1.5,.95*h),(1.0,.18*h))
def hatch(P,w=.42,st=1.15,a=.6):
    """안전지대: 흰 테두리와 빗금"""
    p=Polygon(P).buffer(0).intersection(road_).difference(unary_union(ZB));e=p.difference(p.buffer(-.14));x0,y0,x1,y1=p.bounds;R=np.hypot(x1-x0,y1-y0);c=np.array([(x0+x1)/2,(y0+y1)/2]);d=np.array([cos(a),sin(a)]);n=np.array([-d[1],d[0]]);S=[Polygon([c+n*t-d*R,c+n*t+d*R,c+n*(t+w)+d*R,c+n*(t+w)-d*R]) for t in np.arange(-R,R,st)];ground2('zna_lin',unary_union([e,*[s.intersection(p) for s in S]]).buffer(0),2.,Fr,0.,.009)
hatch([(-85.6,436.6),(-108.,440.4),(-86.4,441.)],a=1.2);hatch([(-43.4,426.2),(-28.,420.),(-43.4,429.2)],a=.5);hatch([(-47.6,449.4),(-34.,449.),(-48.2,455.8)],a=1.2)
for x,y in((-39.6,425.8),(-36.,424.2),(-32.4,422.4),(-42.,450.6),(-38.4,450.),(-90.4,439.8),(-94.6,440.2),(-99.4,440.4)):bput('st_post_orange',x,y,0,True)
for q,a,k in(((-70.,425.5),-.23,'s'),((-58.,426.4),2.91,'s'),((-66.,444.8),-.14,'s'),((-78.,446.4),-.14,'sr'),((-62.,459.4),3.0,'s'),((-23.6,396.),1.75,'s'),((-20.4,396.6),1.75,'sr'),((-14.,372.),-1.3,'s'),((-11.,362.),-1.3,'sl'),((-26.,440.),.3,'s'),((-20.,452.),3.1,'s'),((-14.,456.),3.1,'sl'),((-30.,430.),1.2,'l')):arrow(*q,a,k)
for P in([T(-134.,TR1+3.32),(-37.6,413.6)],[T(-176.,TN-.55),T(-133.,TN-.55)],[(-85.,441.2),(-45.,430.6)],[(-88.4,452.6),(-49.,449.2)],[(-88.6,454.9),(-50.,457.2)],[(-89.,466.6),(-51.,466.6)]):L1(P,.13)
off_=lambda P,o:[tuple(p) for p in np.array(LineString(P).parallel_offset(abs(o),'left' if o>0 else 'right').coords)]
sE=-SG(CB_[1:],EB);LB=off_(CB_[1:],.42*sE);L1(LB,.13);sC=-SG(CS_,CSB);L1(off_(CS_,3.2*sC),.14)
for t0,t1 in((22.,30.),(34.,42.),(52.,60.)):                                       # 짐 부리는 칸
    A=[np.array(p) for p,_ in along(CB_[1:],.45*sE,t0,t1+.1,8.)];C_=[np.array(p) for p,_ in along(CB_[1:],2.75*sE,t0,t1+.1,8.)]
    if len(A)>1 and len(C_)>1:L1([A[0],C_[0],C_[1],A[1]],.13)
L1([(-31.4,402.8),(-22.4,402.6)],.42);L1([(-22.6,409.9),(-14.6,410.)],.42)
for c,L,w,a in(((-21.,383.),12.,1.2,1.79),((-13.,358.),9.,1.5,1.86),((-27.,418.),7.,1.3,.9),((-15.,447.),12.,1.3,.1),((-60.,424.5),11.,1.2,-.23),((-70.,460.),9.,1.4,.02),((-4.,336.),7.,1.6,2.2)):rpatch(c,L,w,a)
for x,y,k,r in((-18.,379.,'mh1',.38),(-24.6,398.,'mh0',.33),(-12.6,352.,'mh2',.33),(-19.,425.,'mh1',.42),(-16.4,421.,'mh0',.38),(-31.,452.,'mh1',.38),(-58.,428.6,'mh2',.33),(-73.,448.,'mh0',.38),(-3.,326.,'mh1',.38)):lid(x,y,k,r)
for x,y,k in((-10.2,386.,'mh2'),(-6.4,412.,'mh0') if 0 else (-10.8,409.4,'mh0'),(-23.2,358.,'mh1'),(-5.4,434.2,'mh2'),(2.,343.,'mh0')):lid(x,y,k,.3,False)
for P in(CB_[1:],CS_):[lid(p[0],p[1],'grt') for p,_ in along(P,.22*(-SG(P,EB if P is not CS_ else CSB)),6.,95.,17.)]
# ---------- 차, 버스, 열차
for x,y,h,ks in((-17.8,384.4,-1.32,('pz_taxi_k',)),(-11.6,356.6,-1.27,('st_car_minivan',)),(-24.4,391.,1.78,('st_car_van_white',)),(-16.6,352.4,1.87,('st_car_truck',)),(-20.8,370.6,1.82,('st_car_hatch',)),(-7.0,348.6,-1.18,('pz_taxi_b',)),(-68.,422.8,-.23,('st_car_van_black',)),(-54.,421.6,2.91,('st_car_kei',)),(-74.,443.6,-.14,('st_car_van_white',)),(-61.,441.6,-.14,('pz_taxi_k',)),(-66.,461.4,3.05,('st_car_truck',)),(-19.6,444.6,.35,('st_car_minivan',)),(-27.,455.,3.1,('pz_taxi_b',)),(-12.,452.6,3.1,('st_car_van_white',)),(-4.,460.,3.14,('st_car_hatch',))):car(x,y,h,ks)
def bus6(x,y,h,l=10.4,w=2.48):
    d=np.array([cos(h),sin(h)]);n=np.array([-d[1],d[0]]);g=float(Fr(x,y));P=lambda s,t:np.array([x,y])+d*s+n*t;zs=[g+.32,g+.62,g+1.05,g+2.30,g+2.92]
    body=[(-l/2,-w/2+.12),(-l/2+.12,-w/2),(l/2-.22,-w/2),(l/2,-w/2+.28),(l/2,w/2-.28),(l/2-.22,w/2),(-l/2+.12,w/2),(-l/2,w/2-.12)];FS=[Face(P(*a),P(*b)) for a,b in zip(body,body[1:]+body[:1])]
    for i,F in enumerate(FS):
        side_=i in(1,5);fr=i in(2,3,4);rear=i in(6,7,0)
        fbx(F,'dgry',0,F.L,-.02,.0,zs[0],zs[0]+.10,'fb');fbx(F,'wht' if 0 else 'crm',0,F.L,-.02,0,zs[0]+.1,zs[2],'f');fbx(F,'grn',0,F.L,-.02,.004,zs[1]+.16,zs[2]-.03,'f');fbx(F,'org',0,F.L,-.02,.006,zs[1]+.08,zs[1]+.16,'f');fbx(F,'grn',0,F.L,-.02,0,zs[3],zs[4]-.10,'f');fbx(F,'crm',0,F.L,-.02,0,zs[4]-.10,zs[4],'f')
        if side_:
            fbx(F,'grn',0,F.L,-.02,0,zs[2],zs[3],'f');K=8;u0,u1=(.5,F.L-1.35) if i==5 else (1.35 if 0 else .35,F.L-.3)
            for j in range(K):a,b=u0+(u1-u0)*j/K+.05,u0+(u1-u0)*(j+1)/K-.05;F.q('zna_win' if 0 else 'kglasst',a,b,zs[2]+.05,zs[3]-.05,.010);fbx(F,'blk',a,b,-.02,.006,zs[2]+.05,zs[3]-.05,'f');fbx(F,'dgry',a,b,.006,.016,zs[3]-.42,zs[3]-.39,'f')
            at6(F,'bus',F.L*.28,F.L*.28+2.3,.012,zs[0]+.12,zs[0]+.12+2.3/AR6('bus'))
            if (i==1)==True:                                                          # 문 두 짝
                for a in(F.L-1.55,F.L*.44):fbx(F,'dgry',a,a+1.1,0,.018,zs[0]+.02,zs[3]-.02,'flrt');fbx(F,'blk',a+.07,a+.52,.018,.022,zs[0]+.18,zs[3]-.10,'f');fbx(F,'blk',a+.58,a+1.03,.018,.022,zs[0]+.18,zs[3]-.10,'f')
            else:fbx(F,'blk',F.L-1.25 if 0 else .02,.45,0,.008,zs[2],zs[3]-.1,'f')
            at6(F,'busl',F.L*.62,F.L*.62+.95,.014,zs[3]+.06,zs[4]-.14,True)
            for a in(2.35,F.L-2.5) if i==1 else (2.5,F.L-2.35):
                L=loc(F,a,0,g);rev(Loc(F.p(a,-.24,g+.47),(*F.d,0),(0,0,1),(*F.n,0)),[(.47,0),(.47,.22),(.44,.25),(.27,.25),(.26,.19),(.10,.20),(.08,.26),(.001,.26)],'blk',20);rev(Loc(F.p(a,-.24,g+.47),(*F.d,0),(0,0,1),(*F.n,0)),[(.255,.215),(.12,.225),(.10,.265),(.001,.268)],'stl',16);t=np.linspace(0,np.pi,13);[P4(AT,[F.p(a+.60*cos(p),.007,g+.47+.60*sin(p)),F.p(a+.60*cos(q),.007,g+.47+.60*sin(q)),F.p(a+.52*cos(q),.007,g+.47+.52*sin(q)),F.p(a+.52*cos(p),.007,g+.47+.52*sin(p))][::-1],None,uv=[uc('dgry')]*4) for p,q in zip(t,t[1:])];[P4(AT,[F.p(a+.52*cos(p),.008,max(zs[0],g+.47+.52*sin(p))),F.p(a+.52*cos(q),.008,max(zs[0],g+.47+.52*sin(q))),F.p(a+.52*cos(q),.008,zs[0]),F.p(a+.52*cos(p),.008,zs[0])][::1],None,uv=[uc('blk')]*4) for p,q in zip(t,t[1:])]
        elif fr:fbx(F,'blk',.02,F.L-.02,-.02,.008,zs[2]-.12,zs[3]+(.0),'f');F.q('kglasst',.02,F.L-.02,zs[2]-.12,zs[3],.012)
        else:fbx(F,'grn',0,F.L,-.02,0,zs[2],zs[3],'f')
        if i==3:at6(F,'busl',F.L*.5-.75,F.L*.5+.75,.012,zs[3]+.05,zs[4]-.12,True);[fbx(F,'wht',a-.14,a+.14,0,.03,zs[0]+.22,zs[0]+.40,'flrtb',LIT) for a in(.10,F.L-.10)];fbx(F,'wht',F.L*.5-.22,F.L*.5+.22,0,.02,zs[0]+.10,zs[0]+.31,'f');[pipe([F.p(a,0,zs[3]+.2),F.p(a+s*.12,.32,zs[3]+.12),F.p(a+s*.14,.34,zs[3]-.1)],.018,5,'blk') or fbx(F,'blk',a+s*.14-.10,a+s*.14+.10,.28,.36,zs[3]-.48,zs[3]-.1,'flrtbk') for a,s in((.02,-1),(F.L-.02,1))]
        if i==7:F.q('kglasst',.25,F.L-.25,zs[2]+.1,zs[3]-.1,.012);fbx(F,'blk',.25,F.L-.25,-.02,.008,zs[2]+.1,zs[3]-.1,'f');[fbx(F,'red',a-.07,a+.07,0,.02,zs[1]+.2,zs[2]-.05,'flrtb') for a in(.12,F.L-.12)];at6(F,'busl',F.L*.5-.55,F.L*.5+.55,.012,zs[3]+.05,zs[4]-.14,True)
    R=Polygon([P(*p) for p in body]);sheet('zg_white',R,zs[4],3.);sheet('zg_steel',R.buffer(-.02),zs[0],2.,True);[cube(Loc((*P(s,0),zs[4]),(*n,0),(*d,0)),'lgry',-.8,.8,-.9,.9,0,.22,.05) for s in(-2.4,1.6)]
bus6(-14.2,338.6+18.,1.87) if 0 else bus6(-19.2,362.4+10.6,1.83) if 0 else bus6(-27.6,404.+25.,.9) if 0 else bus6(-15.6,429.6,1.02+3.1416) if 0 else bus6(-22.9,381.2,1.80)
def train6(f,y0,n,l=19.6,w=2.9):
    """고가 위에 선 열차(지어낸 색 띠, 노선 표시는 없음)"""
    for c in range(n):
        ya=y0+c*(l+.5)*.972;yb_=ya+l*.972;a,b=np.array(tk(f,ya)),np.array(tk(f,yb_));d=(b-a)/np.hypot(*(b-a));b=a+d*l;m=np.array([-d[1],d[0]]);zb=TOP+.17+.95;zr=zb+2.55
        for F in(Face(a-m*w/2,b-m*w/2),Face(b+m*w/2,a+m*w/2)):
            fbx(F,'stl',0,l,-.02,0,zb,zr,'f');fbx(F,'org',0,l,0,.006,zb+.62,zb+.80,'f');fbx(F,'org',0,l,0,.006,zr-.22,zr-.10,'f');P4(AT,[F.p(0,-.02,zr),F.p(l,-.02,zr),F.p(l,-.45,zr+.38),F.p(0,-.45,zr+.38)],None,uv=[uc('lgry')]*4);P4(AT,[F.p(0,-.45,zr+.38),F.p(l,-.45,zr+.38),F.p(l,-w/2,zr+.48),F.p(0,-w/2,zr+.48)],None,uv=[uc('lgry')]*4);fbx(F,'dgry',.6,l-.6,-.35,-.3,zb-.55,zb,'f')
            D=[l*(j+.5)/4 for j in range(4)]
            for x in D:fbx(F,'lgry',x-.68,x+.68,0,.02,zb+.04,zr-.28,'flrt');[fbx(F,'blk',x+s*.33-.24,x+s*.33+.24,.02,.026,zb+.95,zb+1.95,'f') for s in(-1,1)];fbx(F,'dgry',x-.008,x+.008,.02,.028,zb+.04,zr-.3,'f')
            for x0,x1 in zip([-.1]+[x+.68 for x in D],[x-.68 for x in D]+[l+.1]):
                if x1-x0>1.2:fbx(F,'blk',max(.35,x0+.2),min(l-.35,x1-.2),0,.012,zb+.92,zb+1.95,'f');F.q('kglasst',max(.35,x0+.2),min(l-.35,x1-.2),zb+.92,zb+1.95,.02)
            for x in(2.6,l-2.6):
                for e in(-1.05,1.05):rev(Loc(F.p(x+e,-.62,TOP+.17+.43),(*F.d,0),(0,0,1),(*F.n,0)),[(.43,0),(.43,.12),(.36,.13),(.001,.13)],'dbrn',16)
                fbx(F,'dgry',x-1.4,x+1.4,-.46,-.40,TOP+.45,TOP+.85,'flrtb')
        for p,s in((a,-1),(b,1)):F=Face(p-m*s*-w/2*-1,p+m*s*w/2) if 0 else Face(p+m*w/2,p-m*w/2);F=F if F.n@(d*s)>0 else Face(F.b,F.a);fbx(F,'stl',0,w,-.02,0,zb,zr,'f');fbx(F,'lgry',.3,w-.3,-.02,0,zr,zr+.45,'f');fbx(F,'dgry',w/2-.45,w/2+.45,0,.24,zb+.02,zb+2.1,'flrt') if 0<c+(s>0)<n else (fbx(F,'blk',.25,w-.25,0,.012,zb+.85,zr-.15,'f'),F.q('kglasst',.25,w-.25,zb+.85,zr-.15,.02),fbx(F,'org',0,w,0,.008,zb+.5,zb+.72,'f'),[fbx(F,'wht' if s>0 else 'red',x-.14,x+.14,0,.03,zb+.28,zb+.42,'flrtb',LIT) for x in(.42,w-.42)])
        for t in(.25,.75):q=a+d*l*t;cube(Loc((*q,zr+.46),(*m,0),(*d,0)),'gry',-.85,.85,-1.3,1.3,0,.24,.04)
        q=a+d*l*.5;[pipe([(*(q+m*s*.55),zr+.48),(*(q+d*.75+m*s*.4),zr+.92),(*(q+m*s*.45),TOP+5.02)],.022,5,'gry') for s in(1,-1)];pipe([(*(q-m*.8),TOP+5.05),(*(q+m*.8),TOP+5.05)],.025,5,'dgry')
train6(.07+.86*7.5/8,374.,3)
# ---------- 북쪽 광장: 살창으로 두른 상자, 화단, 나무, 자전거
def louvbox(c,d,l,w,h):
    d=np.array(d)/np.hypot(*d);n=np.array([-d[1],d[0]]);c=np.array(c);Q=[c+d*a*l/2+n*b*w/2 for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];g=float(Fz(*c))
    for a,b in zip(Q,Q[1:]+Q[:1]):F=Face(a,b);fbx(F,'con',-.05,F.L+.05,-.1,.08,g-.5,g+.35,'flrt');louv(F,g+.35,g+h,0,F.L,'dgry',.13,0.,.07);fbx(F,'dgry',-.06,F.L+.06,-.15,.12,g+h,g+h+.14,'flrtb')
    P=Polygon(Q);sheet('zg_steel',P,g+h+.13,2.);obs(P.buffer(.15,join_style=2))
louvbox((-43.6,475.4),(.17,-.98),5.6,2.6,2.5);louvbox((-36.4,478.4),(.97,.2),3.2,1.8,2.1)
for i,(x,y,l,w,a) in enumerate(((-24.,472.4,7.6,2.2,.02),(-11.6,475.6,6.4,2.2,.28))):   # 돌 테를 두른 화단
    d=np.array([cos(a),sin(a)]);n=np.array([-d[1],d[0]]);Q=[np.array([x,y])+d*p*l/2+n*q*w/2 for p,q in((-1,-1),(1,-1),(1,1),(-1,1))];z=float(Fz(x,y));P=Polygon(Q);ring('zna_grn',P,z-.4,z+.46,False,.2,3.6);sheet('zna_grn',P.difference(P.buffer(-.26,join_style=2)),z+.46,3.6,False,.2);sheet(AT,P.buffer(-.26,join_style=2),z+.38,uv=lambda v:np.tile(uc('dbrn'),(len(v),1)));obs(P.buffer(.05))
    for j in range(int(l/1.75)):[bput(('st_hedge','st_hedge_thin')[(j+q)%2],*(np.array([x,y])+d*(-l/2+1.2+j*1.75)+n*o),a+1.57,dz=.36) for q,o in((0,.42),(1,-.42))]
    bput(('st_ginkgo_tall','st_ginkgo_slim')[i],x+.2,y,.7+i,dz=.3)
for i in range(13):x,y=-20.6+i*.62,476.6+i*.10;bput(BK[(i*3+1)%len(BK)],x,y,1.75+r7.uniform(-.1,.1)+(0 if i%2 else 3.14))
obs(Polygon([(-21.2,475.7),(-12.6,477.),(-12.6,478.8),(-21.2,477.6)]))
for n,x,y,a,o in(('pl_bench_four',-31.4,470.4,-1.4,.0),('pl_bench_four',-28.6,469.6,-1.4,.0),('st_lamp_twin',-33.6,471.2,.2,.16),('st_lamp_twin',-16.8,470.6,.2,.16),('st_lamp_twin',-3.4,475.4,.2,.16),('st_notice_tall',-38.2,471.4,-1.2,.3),('st_recycle',-34.6,476.4,-1.3,.4),('st_cone_stack',-41.2,472.0,0,.25)):bput(n,x,y,a,False,o)
for x in np.arange(-44.6,2.,2.9):
    y=float(np.interp(x,[p[0] for p in NESL],[p[1] for p in NESL]))+.5
    if -26.<x<-18.:continue
    bput('st_bollard_sus',x,y,0,False,.14)
for x,y in((-31.4,470.4),(-28.6,469.6)):obs(Point(x,y).buffer(.7,quad_segs=2))
# 굴 동쪽 입구 앞: 자전거와 안내
for n,x,y,a,o in(('st_bike_city',-5.6,307.4,1.4,.45),('pv_bike_fold',-5.0,307.2,1.5,.45),('st_sign_noentry',-6.6,315.2,.3,.15),('st_bollard_lock',-4.6,311.,0,.14),('st_poster_fence',-6.,305.6,.2,.0)):bput(n,x,y,a,False,o)
