# 굴다리 동쪽 큰길의 건물. zone.py에서 exec로 읽는다(zna_block.py 다음)
# 윤곽과 높이는 PLATEAU, 층 나눔과 앞면의 모양은 거리 사진을 보고 어림한 것(추정). 가게 이름과 광고는 지어낸 것
def bl6(F,k,u,z,w,h=None,o=.15,t=.22,lit=True,edge='lgry'):
    """튀어나온 세로 간판(zn6 그림)"""
    h=h or w/AR6(k);A=F.p(u,o,z);C=F.p(u,o+w,z)
    for s in(1,-1):
        a,b=(A,C) if s>0 else (C,A);G=Face(a[:2],b[:2]);e=G.n*t/2;G=Face(G.a+e,G.b+e);at6(G,k,.03,G.L-.03,.004,z+.03,z+h-.03,lit,(1,max(1,int(h/1.5))));fbx(G,edge,0,G.L,-t/2,0,z,z+h,'ftblr')
    for q in(z+h*.15,z+h*.85):pipe([F.p(u,0,q),F.p(u,o+.05,q)],.03,5,'dgry')
def awn6(F,u0,u1,z,d,k):
    """차양"""
    P4(AT,[F.p(u0,d,z),F.p(u1,d,z),F.p(u1,.02,z+d*.55),F.p(u0,.02,z+d*.55)],None,uv=[uc(k)]*4,sub=(4,1));P4(AT,[F.p(u0,.02,z+d*.55-.01),F.p(u1,.02,z+d*.55-.01),F.p(u1,d,z-.01),F.p(u0,d,z-.01)],None,uv=[uc(k)]*4);fbx(F,k,u0,u1,d-.01,d+.01,z-.16,z+.01,'fk')
def cctv6(F,u,z):pipe([F.p(u,0,z),F.p(u,.18,z),F.p(u,.20,z-.05)],.018,6,'lgry');L=loc(F,u,.26,z-.10).tip(-.35);cube(L,'wht',-.05,.05,-.12,.14,-.045,.045,.01)
def drop6(F,u,z0,z1,k='lgry',r=.055):
    pipe([F.p(u,.09,z0),F.p(u,.09,z1)],r,8,k);[fbx(F,'gry',u-.09,u+.09,0,.15,z,z+.04,'flrtb') for z in np.arange(z0+1.2,z1,3.2)]
def fire6(F,u0,u1,z0,z1,fl):
    """바깥 비상계단: 쇠 발판, 난간, 엇갈린 계단"""
    n=int((z1-z0)/fl);d=1.15
    for j in range(n):
        z=z0+j*fl;fbx(F,'gry',u0,u1,0,d,z-.08,z,'flrtb');[pipe([F.p(u0,d,z+h),F.p(u1,d,z+h)],.022,5,'gry') for h in(.55,1.1)];[pipe([F.p(x,d,z),F.p(x,d,z+1.1)],.018,4,'gry') for x in np.linspace(u0,u1,7)]
        a,b=(u0+.5,u1-.5) if j%2 else (u1-.5,u0+.5)
        if j<n-1:
            for o in(.3,.9):pipe([F.p(a,o,z),F.p(b,o,z+fl)],.035,4,'gry')
            for t in np.linspace(.06,.94,12):x=a+(b-a)*t;fbx(F,'gry',x-.12,x+.12,.3,.9,z+fl*t-.02,z+fl*t+.01,'ftb')
    [pipe([F.p(x,d,z0-3.),F.p(x,d,z0+n*fl)],.05,6,'gry') for x in(u0,u1)]
# ===== 891: 둥근 유리 건물. 1층은 둘러싼 진열창, 위는 유리 격자, 그 위는 짙은 화면 띠
A891=[(15.94,431.73),(12.87,431.83),(10.82,431.62),(7.83,430.98),(5.04,430.06),(2.54,428.71),(.43,427.39),(-3.,424.42),(-4.52,422.65),(-6.17,420.45),(-7.38,418.29),(-8.25,416.18),(-8.93,413.66),(-9.42,411.08),(-9.64,407.93),(-9.41,405.24),(5.85,400.73)]
def b891():
    A=[np.array(p) for p in A891];FS=[Face(a,b) for a,b in zip(A,A[1:])];arc,S=FS[:15],FS[15];zt=5.25;zg_=13.25;zs_=32.25;top=45.7
    Ls=np.cumsum([0]+[F.L for F in arc])
    for i,F in enumerate(arc):
        n=max(1,int(round(F.L/1.35)));curtain(F,zt+.45,zg_,(zg_-zt-.45)/2,F.L/n,'stl',o=.04,fin=.09);fbx(F,'lgry',0,F.L,-.05,.16,zt,zt+.45,'ftb')
        fbx(F,'blk',0,F.L,0,.10,zg_,zs_,'f');[fbx(F,'dgry',F.L*j/n-.02,F.L*j/n+.02,.10,.16,zg_,zs_,'flr') for j in range(n+1)];[fbx(F,'dgry',0,F.L,.10,.14,z-.02,z+.02,'ftb') for z in np.arange(zg_+1.6,zs_,1.6)];fbx(F,'stl',0,F.L,-.02,.34,zg_-.12,zg_+.16,'ftb');fbx(F,'stl',0,F.L,-.02,.34,zs_-.10,zs_+.14,'ftb')
        ribbon(F,'pan',zs_+.14,top,3.6,.8,1.9,F.L/n,'dgry',cap='stl');fbx(F,'lgry',0,F.L,-.3,.22,top-.12,top+.14,'flrtb')
    def wrap(k,s0,w,z,o=.42):                                                   # 굽은 벽을 따라 휘는 큰 화면
        h=w/AR6(k);u0,v0,u1,v1=K6[k]
        for F,a,b in zip(arc,Ls,Ls[1:]):
            p,q=max(a,s0),min(b,s0+w)
            if q-p<.02:continue
            U=lambda s:u0+(u1-u0)*(s-s0)/w;e=lambda s,O:F.p(s-a,O,0)[:2];r=lambda s,O,z_:(*e(s,O),z_)
            P4('zn6_lit',[r(p,o,z),r(q,o,z),r(q,o,z+h),r(p,o,z+h)],None,uv=[(U(p),v1),(U(q),v1),(U(q),v0),(U(p),v0)],sub=(2,3));fbx(F,'blk',p-a-.03,q-a+.03,.10,o-.005,z-.22,z+h+.22,'flrtb')
        for F,a,b in zip(arc,Ls,Ls[1:]):
            if a>s0-1 and b<s0+w+1 and rf.random()<.6:LAMPS.append((*F.p(F.L/2,2.2,0)[:2],z+h/2,8))
    wrap('scr',14.8,19.6,16.4);wrap('scr2',3.2,9.6,17.2)
    # 1층: 둥글게 이어진 진열창과 하나로 트인 가게
    G1=arc[4:13];g=max(gf(F,u) for F in G1 for u in(0,F.L))+.03;zs=g+3.35;lo=min(gf(F,u) for F in G1 for u in(0,F.L))-.6;P=[F.p(0,-.12,0)[:2] for F in G1]+[G1[-1].p(G1[-1].L,-.12,0)[:2]];c=np.array([6.5,414.]);I=[p+(c-p)/np.hypot(*(c-p))*5.2 for p in P]
    for a,b,q,r in zip(P,P[1:],I[1:],I):
        P4('zg_hall',[(*a,g),(*b,g),(*q,g),(*r,g)][::-1] if np.cross(np.r_[b-a,0],np.r_[r-a,0])[2]<0 else [(*a,g),(*b,g),(*q,g),(*r,g)],.3,(2.4,2.4));P4(AT,[(*r,zs),(*q,zs),(*b,zs),(*a,zs)][::-1] if np.cross(np.r_[b-a,0],np.r_[r-a,0])[2]>0 else [(*r,zs),(*q,zs),(*b,zs),(*a,zs)],None,uv=[uc('lgry')]*4,sub=(2,3))
        B_K=Face(r,q);B_K=B_K if B_K.n@(a-r)>0 else Face(q,r);P4('zna_wtl',[B_K.p(0,0,g),B_K.p(B_K.L,0,g),B_K.p(B_K.L,0,zs),B_K.p(0,0,zs)],.3,(2.,2.),sub=(1,3));k=int(B_K.a[1]*7)%3
        put(B_K,('shelf_low','rack_mag','shelf_low')[k],B_K.L/2,.42,g) if B_K.L>1.2 else None;m=(a+b)/2+((q+r)/2-(a+b)/2)*.5;LAMPS.append((*m,zs-.25,8));LAMPS.append((*((a+b)/2+((q+r)/2-(a+b)/2)*.15),zs-.35,1))
        for t in(.25,.62):x=(a+b)/2+((q+r)/2-(a+b)/2)*t;L=Loc((*x,zs-.03),(*((b-a)/np.hypot(*(b-a))),0),(0,0,1));cube(Loc((*x,zs-.05),(*((b-a)/np.hypot(*(b-a))),0),(-(b-a)[1]/np.hypot(*(b-a)),(b-a)[0]/np.hypot(*(b-a)),0)),'wht',-.6,.6,-.07,.07,0,.04,0,f='xXyYz',mat=LIT)
    for a,b in((P[0],I[0]),(P[-1],I[-1])):
        F=Face(a,b);F=F if F.n@((P[4]+I[4])/2-a)>0 else Face(b,a);P4(AT,[F.p(0,0,g),F.p(F.L,0,g),F.p(F.L,0,zs),F.p(0,0,zs)],None,uv=[uc('lgry')]*4,sub=(3,3))
    for i,F in enumerate(G1):
        n=max(2,int(round(F.L/1.35)));glaz(F,0,F.L,g,zs,n,-.10,'dgry',g+2.6);tbx(F,'dtl',0,F.L,-.35,.03,lo,g+.02,'ft',.25);fbx(F,'blk',0,F.L,-.10,.05,zs,zs+.16,'fb');tbx(F,'pan',0,F.L,-.10,.04,zs+.16,zt,'f',.3);fbx(F,'stl',-.02,.05,-.05,.10,lo,zt,'flr')
        if i in(1,4,7):put(F,('jw_spin_rack','wagon_a','pl_flowers')[i//3],F.L/2,-1.5,g)
        if i in(0,2,3,5,6,8):put(F,('wagon_b','shelf_low','wagon_c')[i%3],F.L*.5,-1.9,g,.4*(i%3))
        if i in(2,5):bd6(F,'hako' if 0 else ('w1','w5')[i==5],F.L*.3,.85,g+.95,-.02,lit=True)
    # 남서쪽 어귀: 흰 테두리를 두른 깊은 입구
    for i,F in enumerate(arc[13:15]):
        gi=max(gf(F,0),gf(F,F.L));store(F,.25 if i==0 else .05,F.L-(.05 if i==0 else .3),gi,gi+3.3,'lobby',-1.6,seed=i);tbx(F,'pan',0,F.L,-1.7,.30,gi+3.3,zt,'fb',.3);[fbx(F,'wht',x-.5,x+.5,-.9,-.78,gi+3.25,gi+3.29,'bflr',LIT) for x in(F.L*.3,F.L*.7)];LAMPS.append((*F.p(F.L/2,-.6,0)[:2],gi+3.05,8))
        P4('zna_slb',[F.p(0,.0,gi+.02),F.p(F.L,0,gi+.02),F.p(F.L,-1.7,gi+.02),F.p(0,-1.7,gi+.02)][::1],.25,(2.4,2.4));fbx(F,'gry',0,F.L,-.02,.0,gi-.5,gi+.02,'f')
        x=0. if i==0 else F.L;tbx(F,'pan',min(x,x+(.4 if i==0 else -.4)),max(x,x+(.4 if i==0 else -.4)),-1.7,.42,gi-.6,zt+.1,'flr',.25)
    F=arc[13];bd6(F,'sora',F.L*.5+1.2,5.2,zt-.93,.46,lit=True);bd6(arc[7],'sora',arc[7].L/2-.4,5.4,zt+.75,.36,lit=True) if 0 else None;put(arc[13],'pl_banner_x',.75,-.9,gf(arc[13],.8)+.03);put(arc[14],'pl_poster_stand',2.,-.8,gf(arc[14],2.)+.03)
    # 남쪽 면: 잿빛 판, 기계실 살창, 작은 가게와 쇠 문
    zt2=5.6;u=bays(S,'pan',0,zt2,[(4.6,'cafe',None,1),(3.4,'shut',None,0),(2.2,'steel',None,0),(S.L-10.2,'show',None,1)],3.0,seed=21);g=gf(S,2.3);bd6(S,'cafe',2.3,3.9,g+3.25,.20,lit=True);awn6(S,4.7,7.9,gf(S,6)+3.0,.9,'dgrn')
    wall(S,'pan',0,S.L,zt2,top,[],res=1.);[louv(S,z,z+5.2,1.2,4.6,'lgry',.24) for z in np.arange(9.,40.,9.4)];[louv(S,z,z+3.2,7.6,14.,'lgry',.24) for z in(8.,20.,32.)];[fbx(S,'gry',0,S.L,0,.012,z,z+.03,'f') for z in np.arange(zt2+2.4,top,2.4)];drop6(S,15.4,.8,top-1.);[cctv6(S,u,4.9) for u in(.4,9.4)];fbx(S,'lgry',0,S.L,-.3,.2,top-.12,top+.14,'flrtb')
    obs(Polygon([*A891[4:],(5.85,430.4)]).buffer(.12,join_style=2))
b891()
# ===== 2197: 흰 타일 건물(이발소와 여행사)
def b2197():
    P=[(-7.4,395.5),(-6.2,390.),(.3,388.),(2.9,396.1),(-4.6,398.4)];FS,lo,hi=B_('2197',P,25.7);W,S,E,N,NW=FS;zt=hi+4.1;obs(Polygon(P).buffer(.12,join_style=2));[side_wall(F,'wtl',lo,25.7,i,.4) for i,F in enumerate((S,E))]
    bays(W,'gtl',0,zt,[(W.L-1.7,'mini',None,1),(1.7,'steel',None,0)],2.85,seed=41);bays(NW,'gtl',0,zt,[(NW.L,'show',None,1)],2.85,seed=42);bays(N,'gtl',0,zt,[(3.4,'shut',None,0),(2.2,'lobby',None,0),(N.L-5.6,'cafe',None,1)],2.85,seed=43)
    for F,k,w in((W,'clinic',3.6),(NW,'cafe',3.5)):bd6(F,k,(F.L-(1.7 if F is W else 0))/2,w,zt-.80,.20,lit=True)
    for F,nx in((W,2),(NW,2),(N,2)):punched(F,'wtl',zt,25.7,3.45,1.75,1.65,.45,.95,nx,'stl',ac=.12,band='lgry')
    bl6(W,'tabiv',W.L-.25,zt+.5,1.05,4.8);stackv(W,.25,zt+.6,['tp3','tp5','tp8'],1.05,.66);drop6(N,.3,lo+.5,25.);bd6(NW,'w2',1.1,1.5,zt+1.2,.10);bd6(NW,'w6',2.95,1.5,zt+4.7,.10);cornice(FS,25.7,'wht')
b2197()
# ===== 1055: 흰 벽에 창 광고, 짙은 1층의 국수집과 술집
def b1055():
    P=[(-6.2,389.8),(-3.9,378.5),(.4,376.6),(4.7,386.3)];FS,lo,hi=B_('1055',P,22.6);W,S,E,N=FS;zt=hi+4.0;obs(Polygon(P).buffer(.12,join_style=2));side_wall(N,'con',lo,22.6,3)
    bays(W,'dtl',0,zt,[(2.6,'shut',None,0),(3.2,'pub',None,1),(1.6,'steel',None,0),(W.L-7.4,'ramen',None,1)],2.75,seed=51);bays(S,'dtl',0,zt,[(S.L,'ramen',None,1)],2.75,seed=52);bays(E,'dtl',0,zt,[(3.6,'wood',None,1),(1.6,'steel',None,0),(E.L-5.2,'shut',None,0)],2.7,seed=53)
    bd6(W,'bar',4.2,2.5,zt-.93,.20,lit=True);bd6(W,'ramen',W.L-2.15,3.7,zt-1.02,.20,lit=True);bd6(S,'ramen',S.L/2,4.0,zt-1.08,.20,lit=True)
    for F in(W,S,E):nf,fl=punched(F,'pan',zt,22.6,3.4,2.0,1.55,.55,.95,2,'stl',ac=.15);[fbx(F,'lgry',0,F.L,0,.07,zt+j*fl-.05,zt+j*fl+.10,'ftb') for j in range(nf+1)]
    for F,k,u,j in((W,'w0',.30,0),(W,'w1',.55,1),(W,'w3',.80,0),(W,'w5',.80,2),(S,'w4',.28,1),(S,'w7',.72,2),(E,'w2',.4,1)):bd6(F,k,F.L*u,1.7,zt+3.45*j+1.05,.06)
    bl6(S,'yel0' if 0 else 'hakov',.3,zt+.5,.95,3.9);drop6(E,.35,lo+.5,22.);cornice(FS,22.6,'lgry');[flood(W,u,zt+.35,.0,.55) for u in(3.,9.)];put(S,'st_menu_stand',.9,.55,gf(S,.9));put(S,'pv_sign_nobori_a',S.L-.3,.5,gf(S,S.L-.3))
b1055()
# ===== 2139: 붉은 벽돌과 푸른 유리의 세모난 건물
def b2139():
    P=[(-2.2,369.1),(7.6,342.5),(17.,364.7),(1.2,371.4)];FS,lo,hi=B_('2139',P,34.2);W,E,N,NW=FS;top=34.2;obs(Polygon(P).buffer(.12,join_style=2));gW=[gf(W,u) for u in np.linspace(0,W.L,9)];zt=max(gW)+4.3
    # 서쪽: 벽돌, 여행사와 흰 가게, 가운데 유리벽
    a,b=6.4,21.6;H=[(1.0,2.3,z,z+1.35) for z in np.arange(zt+1.2,top-2,3.55)]+[(3.6,4.9,z,z+1.35) for z in np.arange(zt+1.2,top-2,3.55)];wall(W,'rbk',0,a,zt,top,H);[win(W,*h,'rbk',.22,2,0,'dbrn','brn') for h in H]
    wall(W,'rbk',b,W.L,zt,top,[(23.,24.4,z,z+1.5) for z in np.arange(zt+1.1,top-2,3.55)]);[win(W,23.,24.4,z,z+1.5,'rbk',.22,2,0,'dbrn','brn') for z in np.arange(zt+1.1,top-2,3.55)];curtain(W,zt+.2,top-.8,3.55,1.38,'navy',a+.45,b-.45,.02,sp=.7);tbx(W,'rbk',a,b,-.1,.12,top-.8,top,'fb');[tbx(W,'rbk',x,x+.45,-.1,.28,zt,top,'flr') for x in(a,b-.45)];fbx(W,'dbrn',0,W.L,0,.10,zt-.05,zt+.2,'ftb');fbx(W,'dbrn',0,W.L,-.2,.14,top-.10,top+.06,'ftb')
    bays(W,'rbk',0,zt,[(3.,'steel',None,0),(3.2,'pub',None,1)],2.75,seed=61);bays(W,'pan',6.2,zt,[(3.9,'show',None,1),(3.9,'show',None,1)],3.0,seed=62);bays(W,'wtl',14.,zt,[(2.0,'lobby',None,0),(3.8,'show',None,1),(3.8,'cafe',None,1)],3.0,seed=63);u=23.6
    g_=gf(W,u+1.4);wall(W,'rbk',u,W.L,lo,zt,[(u+.7,u+2.1,g_-.2,g_+2.35)],res=.3);store(W,u+.7,u+2.1,g_,g_+2.35,'steel',-.25);t=np.linspace(0,np.pi,9);[P4(AT,[W.p(u+1.4-.78*cos(x),.03,g_+2.35+.42*sin(x)),W.p(u+1.4-.78*cos(y),.03,g_+2.35+.42*sin(y)),W.p(u+1.4-.95*cos(y),.03,g_+2.35+.60*sin(y)),W.p(u+1.4-.95*cos(x),.03,g_+2.35+.60*sin(x))][::-1],None,uv=[uc('bei')]*4) for x,y in zip(t,t[1:])]
    fbx(W,'blu',6.2,14.,0,.20,zt-1.2,zt-.12,'flrtb');at6(W,'tabi',7.1,12.6,.205,zt-1.16,zt-.16,True);bd6(W,'bar',4.7,2.6,zt-1.05,.20,lit=True)
    for a_,b_ in((16.,19.8),(19.8,23.6)):                                           # 흰 가게의 아치 창틀: 칸마다 위쪽 두 귀를 둥글게 메움
        zs=min(max(gf(W,a_),gf(W,b_))+3.,zt-.35);c=(a_+b_)/2;R_=(b_-a_)/2-.16;t=np.linspace(0,np.pi,17);[P4(AT,[W.p(c-R_*cos(x),.0,zs-.5+.5*sin(x)),W.p(c-R_*cos(y),.0,zs-.5+.5*sin(y)),W.p(c-R_*cos(y),.0,zs+.01),W.p(c-R_*cos(x),.0,zs+.01)],None,uv=[uc('wht')]*4) for x,y in zip(t,t[1:])]
    bd6(W,'kutsu',19.6,3.2,zt-1.12,.18,lit=True);bl6(W,'tabiv',6.3,zt+.5,1.15,5.2);bl6(W,'hakov',22.,zt+.6,1.2,4.9);[flood(W,x,zt+.45,.1,.6) for x in(8.,12.)];cctv6(W,.4,3.9+min(gW));sg(W,'bb3',3.2,3.4,zt+11.6,.16,True) if 0 else None;bd6(W,'bbA',14.,9.6,top+.7,.1,lit=True);[pipe([W.p(x,-1.8,top),W.p(x,.02,top+5.)],.05,5,'gry') for x in np.linspace(9.6,18.4,5)]
    # 북서 모서리와 북쪽 골목: 굽은 벽돌 문 두 개, 배전함을 가둔 붉은 쇠그물
    g=gf(NW,NW.L/2);wall(NW,'rbk',0,NW.L,lo,top,[(1.1,3.,g-.1,g+2.3)]+[(1.3,2.8,z,z+1.4) for z in np.arange(zt+1.2,top-2,3.55)]);[win(NW,1.3,2.8,z,z+1.4,'rbk',.22,2,0,'dbrn','brn') for z in np.arange(zt+1.2,top-2,3.55)];store(NW,1.1,3.,g,g+2.3,'pub',-.1,2.4,64);bd6(NW,'bar',2.05,2.2,g+2.6,.14,lit=True)
    gN=lambda u:gf(N,u);zN=max(gN(1),gN(N.L-1))+3.6;D=[(N.L-6.6,N.L-3.2,2.55),(N.L-9.6,N.L-8.,2.2)];H=[(p,q,gN((p+q)/2)-.2,gN((p+q)/2)+h) for p,q,h in D]+[(p,p+1.2,z,z+1.2) for z in np.arange(zN+1.4,top-2,3.55) for p in(2.2,8.2,13.)]
    wall(N,'rbk',0,N.L,lo,top,H,res=.35);[win(N,*h,'rbk',.2,2,0,'dbrn','brn',det=h[2]<14) for h in H[2:]]
    p,q,z0,z1=H[0];fbx(N,'dgry',p,q,-.75,-.7,z0,z1,'f');[P4(AT,[N.p(p,-.75,z0),N.p(p,0,z0),N.p(p,0,z1),N.p(p,-.75,z1)][::1],None,uv=[uc('dbrn')]*4),P4(AT,[N.p(q,0,z0),N.p(q,-.75,z0),N.p(q,-.75,z1),N.p(q,0,z1)],None,uv=[uc('dbrn')]*4)];at6(N,'box1',(p+q)/2-.62,(p+q)/2+.62,-.35,z0+.3,z0+2.0);fbx(N,'gry',(p+q)/2-.62,(p+q)/2+.62,-.7,-.352,z0+.3,z0+2.0,'lrt');[fbx(N,'rust',x-.03,x+.03,-.06,.0,z0,z1,'flrk') for x in(p+.03,p+1.0,q-1.0,q-.03)];[fbx(N,'rust',p,q,-.06,0,z-.03,z+.03,'ftbk') for z in(z0+.25,z0+2.05,z1-.03)];[pipe([N.p(x,-.03,z0+.2),N.p(x,-.03,z1)],.005,3,'dred') for x in np.arange(p+.1,q,.13)];[pipe([N.p(p,-.03,z),N.p(q,-.03,z)],.005,3,'dred') for z in np.arange(z0+.35,z1,.13)]
    p,q,z0,z1=H[1];shutter(N,p,q,z0,z1,-.2);[tbx(N,'rbk',a_,b_,0,.10,z,z+.24,'flrtb') for a_,b_,z in((H[0][0]-.2,H[0][1]+.2,H[0][3]),(p-.2,q+.2,z1))];pipe([N.p(7.,.09,zN-.4),N.p(N.L-7.2,.09,zN-.4),N.p(N.L-7.2,.09,gN(N.L-7.2)+.1)],.05,8,'dred');[cctv6(N,x,zN) for x in(5.,N.L-2.8)];drop6(N,N.L-2.6,lo+.5,top-1,'blk');acs(N,[4.2,5.6],[zN+.4])
    side_wall(E,'rbk',lo,top,7,.35);cornice((N,NW,E),top,'dbrn',.12,.14)
    c=N.p(N.L-1.1,.5,0)[:2];z=float(Fz(*c));pipe(bend([(*c,z),(*c,z+.85),(*(c+N.d*.7),z+.85),(*(c+N.d*.7),z)],.25),.045,8,'yel');obs(LineString([c,c+N.d*.7]).buffer(.08))
b2139()
# ===== 2814, 516의 남서쪽 앞면(뒤쪽은 가부키초 구역에 그대로 있음)
def bsw():
    F=Face((8.5,342.),(12.1,337.7));top=31.4;g=max(gf(F,0),gf(F,F.L));lo=min(gf(F,0),gf(F,F.L))-.6;zt=g+4.;bays(F,'con',0,zt,[(2.6,'cafe',None,1),(F.L-2.6,'shut',None,0)],2.8,seed=71);bd6(F,'cafe',1.5,2.3,zt-.75,.16,lit=True);nf=7;fl=(top-zt-1.)/nf
    H=[(.45,F.L-.45,zt+j*fl+.9,zt+j*fl+2.9) for j in range(nf)];wall(F,'con',0,F.L,zt,top,H)
    for j,(a,b,c,d) in enumerate(H):win(F,a,b,c,d,'con',1.0,4,0,'dgry',False);fbx(F,'bei',a-.1,b+.1,-.02,.14,c-.95,c,'flrtb');[fbx(F,'dbrn',x-.02,x+.02,.0,.05,c,c+.32,'flr') for x in np.arange(a+.1,b,.28)];fbx(F,'dbrn',a,b,.0,.06,c+.30,c+.36,'ftb')
    bl(F,'vs9',.3,zt+.3,.8,4.4);drop6(F,F.L-.2,lo+.5,top-1);put(F,'pv_plants_poor',3.4,.35,gf(F,3.4));fbx(F,'lgry',0,F.L,-.3,.12,top-.1,top+.1,'flrtb')
    G=Face((12.1,337.1),(15.5,335.));top=23.9;g=max(gf(G,0),gf(G,G.L));zt=g+4.;bays(G,'pan',0,zt,[(1.2,'steel',None,0),(G.L-1.2,'mini',None,1)],2.85,seed=72);bd6(G,'hako',G.L/2+.1,G.L-.35,zt-.68,.18,lit=True);curtain(G,zt+.1,top-.6,3.5,1.25,'stl',.45,G.L-.45,.0);[tbx(G,'pan',x,x+.45,-.1,.12,zt,top,'flr') for x in(0,G.L-.45)];tbx(G,'pan',0,G.L,-.1,.1,top-.6,top,'fb');bd6(G,'bbC',G.L/2,3.0,zt+.5,.16,lit=True);bl(G,'vs5',.2,zt+2.9,.95,5.8);fbx(G,'lgry',0,G.L,-.3,.12,top-.1,top+.1,'flrtb')
    for A in(F,G):obs(A.poly(0,A.L,-1.2,.12))
    obs(Polygon([(8.6,342.),(12.1,337.8),(12.6,336.9),(14.5,337.),(14.5,350.2),(9.,350.2),(7.7,342.6)]).buffer(0));obs(box(-2.8,402.1,-2.,402.9))              # 건물 속과 화단 뒤의 갈 수 없는 빈자리
bsw()
