# 골목 남쪽 마당과 높은 상가(1632)의 아래층. zone.py에서 exec로 읽는다(zna_block.py 다음). 모양은 거리 사진을 보고 어림한 추정, 이름과 광고는 지어낸 것
def yard():
    F,cu,d0,d1=PALW;g=lambda u:gf(F,u);zt=9.6;top=18.2;q=.28
    for i,(u0,u1) in enumerate(zip(cu,cu[1:])):                                    # 서쪽: 깊이 있는 옷가게
        if u0<d0+.2<u1:continue
        n=max(1,int(round((u1-u0)/5.)));w=(u1-u0)/n;gg=max(g(u0),g(u1));[store(F,u0+w*j+(1. if u0+w*j<.5 else .2),u0+w*(j+1)-.2,max(g(u0+w*j),g(u0+w*(j+1))),gg+3.6,'show',-.10,2.8,i*3+j) for j in range(n)];[tbx(F,'pan',x-.2,x+.2,-.4,.04,min(g(u0),g(u1))-.6,gg+3.6,'flr',.3) for x in np.linspace(u0+.2,u1-.2,n+1)];tbx(F,'pan',u0,u1,-.3,.04,gg+3.6,zt,'fb',.3);fbx(F,'gry',u0,u1,-.4,0,min(g(u0),g(u1))-.6,gg+.03,'ft')
        for j in range(n):put(F,'pl_suitcases' if j%3==2 else 'wagon_c',u0+w*(j+.5),-1.6,gg+.03);sg(F,'koromo',u0+w*(j+.5),1.5,gg+3.9,.10,True)
    pc=np.array(orient(PAL).exterior.coords)
    for a,b in zip(pc,pc[1:]):
        F=Face(a,b);W_=F.n[0]<-.8;S_s=F.n[1]<-.8
        if S_s:continue
        H=[]
        if W_:
            wall(F,'pan',0,F.L-6.5,zt,top,(),q);tbx(F,'pan',0,F.L-6.5,0,q,zt,zt+.02,'b');curtain(F,zt-.0,top,3.9,1.3,'dgry',F.L-6.5,F.L-.2,q-.1);sg(F,'koromo',F.L-4.,2.6,zt+1.2,q+.16,True);sg(F,'koromo',5.,2.6,zt+1.2,q+.16,True);fbx(F,'lgry',0,F.L,q,q+.10,top-.1,top+.06,'ftb');continue
        wall(F,'pan',0,F.L,8.6,top,(),q);fbx(F,'lgry',0,F.L,0,q+.08,top-.1,top+.08,'ftb');z0=lambda u:gf(F,u)
        # 공사 가림벽: 흰 철판, 붉은 받침, 음식 포스터, 팔 달린 등
        n=int(F.L/1.8);w=F.L/n;hz=8.75
        for i in range(n):
            u0,u1=i*w,(i+1)*w;a0,a1=z0(u0),z0(u1);P4('zna_pan',[F.p(u0,.42,a0+.35),F.p(u1,.42,a1+.35),F.p(u1,.42,hz),F.p(u0,.42,hz)],.3,uv=[(.03,.98),(.22,.98),(.22,.02),(.03,.02)]);P4(AT,[F.p(u0,.46,a0-.4),F.p(u1,.46,a1-.4),F.p(u1,.46,a1+.38),F.p(u0,.46,a0+.38)],None,uv=[uc('dred')]*4);P4(AT,[F.p(u0,.46,a0+.38),F.p(u1,.46,a1+.38),F.p(u1,.40,a1+.38),F.p(u0,.40,a0+.38)],None,uv=[uc('dred')]*4);fbx(F,'gry',u0-.006,u0+.006,.42,.424,a0+.38,hz,'f');[rev(Loc(F.p(u0+.06,.42,z),(*F.d,0),(0,0,1.),(*F.n,0)),[(.012,0),(.012,.006),(.001,.009)],'lgry',6) for z in np.arange(a0+.7,hz,.9)]
        fbx(F,'lgry',0,F.L,.0,.47,hz,hz+.06,'ftb');[tbx(F,'pan',u,u+.02,0,.42,z0(u)-.3,hz,s) for u,s in((0,'l'),(F.L-.02,'r'))]
        ks=['fp0','fp1','mn1','fp5','ps0','fp2','fp4','ps1','fp6','fp3','mn2','fp7','ps2'];x=1.5;i=0
        while x<F.L-1.2:
            k=ks[(i+(0 if F.n[1]>.5 else 5))%len(ks)];pw=1.12 if k[0]=='f' else 1.0;h=pw/AR3(k);z=z0(x)+1.05;fbx(F,('dgry','stl')[i%2],x-pw/2-.05,x+pw/2+.05,.42,.47,z-.05,z+h+.05,'flrtb');P4('zna_lit',[F.p(x-pw/2,.475,z),F.p(x+pw/2,.475,z),F.p(x+pw/2,.475,z+h),F.p(x-pw/2,.475,z+h)],None,uv=A3K[k]);x+=pw+.38+(1.2 if i%6==5 else 0);i+=1
        for u in np.arange(1.6,F.L-1,3.3):gi=z0(u);pipe(bend([F.p(u,.42,hz-.5),F.p(u,.75,hz-.05),F.p(u,1.35,hz-.05)],.25),.018,6,'gry');cube(loc(F,u,1.35,hz-.13).tip(-.5),'lgry',-.26,.26,-.09,.09,0,.12,.015);LAMPS.append((*F.p(u,1.5,0)[:2],hz-.4,1))
        letters(F,'HANAREGUMO','MPLUSRounded1c-Black',F.L*.5-1.6,z0(F.L*.5)+3.0,.34,.425,.03,'blu','navy')
        [flood(F,u,top-1.2,q,.9) for u in np.arange(3.,F.L,7.)]
    # 마당의 물건: 고깔, 접은 상자, 전단판, 자전거
    for n,x,y,a,o in(('st_cone_disc',-103.4,338.4,1.3,.2),('st_bike_city',-79.,331.6,1.3,.4),('st_bike_electric',-78.2,331.4,1.35,.4),('st_bike_folding',-77.3,331.2,1.2,.4),('st_box_grey',-73.2,331.6,.5,.35),('pj_pallet',-88.,334.2,1.33,.3),('st_card_bundle',-89.6,334.4,1.33,.3),('st_trash_net',-94.2,344.0,-1.5,.5),('st_menu_stand',-99.6,342.8,-1.4,.3),('st_chain_posts',-97.,335.6,1.3,.0),('st_recycle',-84.6,342.8,-1.5,.35),('st_scooter',-70.6,336.8,.6,.45),('st_sign_nopark',-104.6,339.4,1.6,.15),('st_cone_blue_bar',-82.6,332.8,1.3,.4)):bput(n,x,y,a,False,o)
    # 큰길 모퉁이: 둥근 무늬 바닥, 말뚝, 흰 난간, 화단
    for x,y in((-107.0,310.6),(-108.2,316.4),(-108.6,322.2),(-108.0,328.0),(-106.2,333.6)):
        for r in(1.55,1.0):c=Point(x,y);ground('zg_kerb',c.buffer(r,quad_segs=9).difference(c.buffer(r-.14,quad_segs=9)).intersection(PLZ).difference(LIDS),1.,.006)
    for x,y in((-109.7,331.8),(-109.0,333.4),(-107.8,334.9),(-106.2,336.1),(-104.4,337.0)):bput('st_bollard_sus',x,y,0,False,.14)
    for p,q_ in along(CE_[1:5],.34*SG(CE_[1:5],BLOCK),1.,21.,2.42):d=(q_-p)/np.hypot(*(q_-p));bput('st_guard_rail',*p,np.arctan2(-d[0],d[1])+3.1416 if 0 else np.arctan2(d[0],-d[1]));obs(LineString([p-d*1.2,p+d*1.2]).buffer(.1))
    for x,y,a in((-108.0,308.8,0),(-109.4,313.6,1),(-110.2,319.2,2),(-110.6,325.,3)):bput('st_planter_brick',x+.55,y,.15);obs(Point(x+.55,y).buffer(.75,quad_segs=2))
def along(P,d,t0,t1,st):
    L=LineString(P);R=L.parallel_offset(abs(d),'left' if d>0 else 'right');s=np.arange(t0,t1,st);return [(np.array(R.interpolate(q).coords[0]),np.array(R.interpolate(min(q+.3,R.length)).coords[0])) for q in s if q<R.length-.5]
def bput(n,x,y,ang,low=False,ob=.0,dz=0.):
    """소품을 세계 각도(정면이 보는 방향, 라디안)로 놓음"""
    if n not in PV.INFO:return False
    PV.place(B,n,x,y,PV.facing(cos(ang),sin(ang)),float((Fr if low else Fz)(x,y))+dz,collide=False);PVN[n]=PVN.get(n,0)+1
    if ob:obs(Point(x,y).buffer(ob,quad_segs=2))
    return True
yard()
