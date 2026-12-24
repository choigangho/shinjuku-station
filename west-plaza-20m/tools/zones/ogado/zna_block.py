# 서쪽 출구 북쪽 길의 건물. zone.py에서 exec로 읽는다. 윤곽과 높이는 PLATEAU, 앞면의 모양과 층 나눔은 거리 사진을 보고 어림한 것(추정). 가게 이름과 광고는 지어낸 것
gf=lambda F,u,o=.6:float(Fz(*F.p(u,o,0)[:2]))
def faces(P):P=[np.array(p,float) for p in P];return [Face(a,b) for a,b in zip(P,P[1:]+P[:1])]
def bays(F,m,u0,zt,L,h=2.95,o=0.,seed=0):
    """1층을 칸으로 나눔. L: (폭, 종류, 간판, 밝기)"""
    u=u0
    for i,(w,t,k,lit) in enumerate(L):
        a,b=u,u+w;g=max(gf(F,a),gf(F,b)) if w<7 else gf(F,(a+b)/2);zs=min(g+h,zt-.35);lo=min(gf(F,a),gf(F,b))-.5
        if t=='wall':wall(F,m,a,b,lo,zt,(),o)
        else:
            for x0,x1 in((a,a+.16),(b-.16,b)):tbx(F,m,x0,x1,o-.35,o+.02,lo,zs,'flr',.25)
            fbx(F,'gry',a+.16,b-.16,o-.35,o-.02,lo,g+.03,'ft');tbx(F,m,a,b,o-.35,o+.02,zs,zt,'fb',.3)
            if not((t=='shut') and k is None) or 1:store(F,a+.16,b-.16,g,zs,t,o-.10,seed=seed+i)
        if k:
            hh=min(zt-zs-.12,(w-.3)/AR3(k)) if t!='wall' else min(.9,(w-.3)/AR3(k));sg(F,k,(a+b)/2,hh*AR3(k),(zs if t!='wall' else zt-1.2)+.06+max(0,(zt-zs-.12-hh)/2 if t!='wall' else 0),o+.16,lit)
        u=b
    return u
def side_wall(F,m,z0,z1,seed=0,win_=.5):
    """옆 골목과 이웃 건물 쪽 벽: 얼룩진 벽, 작은 창 몇, 실외기와 관"""
    if F.L<3:wall(F,m,0,F.L,z0,z1,(),res=.8);return
    H=[];g=np.random.default_rng(seed)
    for z in np.arange(z0+4.6,z1-2.4,3.4):
        for a,b in grid_(F,.4,F.L-.4,.95,2.3):
            if g.random()<win_:H.append((a,b,z,z+1.0))
    wall(F,m,0,F.L,z0,z1,H,res=.8);[win(F,*h,m,.10,2,0,'stl',True,True,det=False) for h in H];x=g.uniform(.3,F.L-.3);pipe([F.p(x,.09,z0),F.p(x,.09,z1-.3)],.055,6,'lgry')
def acs(F,us,zs):
    for u in us:
        for z in zs:L=loc(F,u,.30,z);acunit(L,feet=False);bracket(L.at(0,-.22,-.02))
def cornice(FS,z,k='lgry',o=.10,h=.18):[fbx(F,k,-.0,F.L,-.02,o,z-h,z,'ftb') for F in FS]
ZNP={}
def B_(k,P,top,skip_roof=False):
    P=[tuple(map(float,p)) for p in P];Q=Polygon(P).buffer(0);ZNP[k]=(Q,top)
    if not skip_roof:roofkit(Q,top,int(k))
    return faces(P),min(float(Fz(*p)) for p in P)-.6,max(float(Fz(*p)) for p in P)
# ===== 904: 둥근 모퉁이의 흰 띠와 짙은 유리, 1층 약국
def b904():
    P=fil([(-156.4,357.2),(-137.0,353.65),(-137.6,367.6),(-146.3,369.),(-147.4,363.2),(-155.1,364.5)],1,4.2,9);FS,lo,hi=B_('904',P,34.4);fl=3.62;zt=hi+4.25;S,arc,E=FS[0],FS[1:10],FS[10]
    front=[S,*arc,E]
    for F in front:ribbon(F,'pan',zt,34.4,fl,.95,2.05,1.25,'dgry',cap='stl')
    for F in FS[11:]:side_wall(F,'con',lo,34.4,int(F.L*10))
    d0,d1=[float((np.array(DEX['D2'][i])-S.a)@S.d) for i in(0,1)];wall(S,'pan',d0-.3,d1+.3,min(gf(S,d0),gf(S,d1))+2.98,zt,())
    e=bays(S,'pan',0.,zt,[(3.0,'shut',None,0),(d0-.3-3.0,'shut','asagiri',0)],2.75)
    # 약국: 모퉁이를 감싸는 유리와 붉은 차양
    u0=d1+.3;PH=[(S,u0,S.L)]+[(F,0,F.L) for F in arc]+[(E,0,5.2)];g=max(gf(F,(a+b)/2) for F,a,b in PH);zs=g+2.95;In=Polygon([F.p(a,-.12,0)[:2] for F,a,b in PH]+[E.p(5.2,-.12,0)[:2],E.p(5.2,-4.6,0)[:2],S.p(u0,-4.6,0)[:2]]).buffer(0)
    sheet('zg_hall',In,g+.03,2.4,False,.3);sheet('zg_white',In,zs,2.,True,.4)
    for F,a,b in((Face(S.p(u0,-4.6,0)[:2],S.p(u0,-.12,0)[:2]),0,0),(Face(E.p(5.2,-.12,0)[:2],E.p(5.2,-4.6,0)[:2]),0,0),(Face(E.p(5.2,-4.6,0)[:2],S.p(u0,-4.6,0)[:2]),0,0)):G=Face(F.b,F.a);G.q('zg_white',0,G.L,g,zs,0.,res=.3,uvm=2.)
    bk=Face(S.p(u0,-4.6,0)[:2],E.p(5.2,-4.6,0)[:2]);bk=bk if bk.n@S.n>0 else Face(bk.b,bk.a)
    for i,x in enumerate(np.arange(1.,bk.L-.9,1.86)):put(bk,('shelf_mix','shelf_drink','shelf_snack')[i%3],x,.32,g+.03)
    for i,x in enumerate(np.arange(1.0,S.L-u0-.4,1.7)):put(S,('gondola','shelf_low','wagon_a')[i%3],u0+x,-1.5-.9*(i%2),g+.03,1.57*(i%2));LAMPS.append((*S.p(u0+x,-2.2,0)[:2],zs-.2,8))
    for x in(1.2,3.4):put(E,'gondola',x,-1.7,g+.03,1.57);LAMPS.append((*E.p(x,-2.,0)[:2],zs-.2,8))
    put(S,'register',S.L-1.2,-2.4,g+.03,.6);[fbx(S,'wht',x-.6,x+.6,-y-.08,-y+.08,zs-.04,zs-.003,'bflr',LIT) for x in np.arange(u0+1.,S.L+1.,1.9) for y in(1.2,2.9)]
    for F,a,b in PH:
        n=max(1,int(round((b-a)/1.3)));glaz(F,a,b,g+.03,zs,n,-.10,'stl',g+2.3,(1,) if F is S else ());fbx(F,'lgry',a,b,-.3,.0,lo,g+.03,'ft');tbx(F,'pan',a,b,-.3,.0,zs,zt,'fb')
        P4('zna_at',[F.p(a,1.05,zs+.12),F.p(b,1.05,zs+.12),F.p(b,1.05,zs+.30),F.p(a,1.05,zs+.30)],None,uv=[((A3K['drug'][0]+.002),A3K['drug'][1]+.002)]*4)
    A=[F.p(a,0,0)[:2] for F,a,b in PH]+[E.p(5.2,0,0)[:2]];N=[]
    for i,p in enumerate(A):n=(PH[max(i-1,0)][0].n+PH[min(i,len(PH)-1)][0].n);N.append(n/np.hypot(*n))
    c=[((A3K['drug'][0]+.002),A3K['drug'][1]+.002)]*4
    for i in range(len(A)-1):
        a,b,na,nb=A[i],A[i+1],N[i],N[i+1];q=lambda p,n,o,z:(*(p+n*o),z);P4('zna_at',[q(a,na,1.05,zs+.30),q(b,nb,1.05,zs+.30),q(b,nb,.30,zs+1.42),q(a,na,.30,zs+1.42)],None,uv=c,sub=(max(1,int(np.hypot(*(b-a)))),1));P4('zna_at',[q(a,na,.02,zs+.12),q(b,nb,.02,zs+.12),q(b,nb,1.05,zs+.12),q(a,na,1.05,zs+.12)][::1],None,uv=c);P4('zna_at',[q(a,na,.30,zs+1.42),q(b,nb,.30,zs+1.42),q(b,nb,0,zs+1.42),q(a,na,0,zs+1.42)],None,uv=c);pipe([q(a,na,1.06,zs+.12),q(b,nb,1.06,zs+.12)],.018,5,'wht')
    def aw(F,a,b,k):                                                          # 기운 차양 위의 글자판
        t=lambda u,e:F.p(u,1.05-.75*e+.012,zs+.30+1.12*e+.012);w=b-a;h=min(.86,w/AR3(k)/1.35);e0=.5-h/2;P4('zna_lit',[t(a,e0),t(b,e0),t(b,e0+h),t(a,e0+h)],None,uv=A3K[k],sub=(4,1))
    aw(S,u0+.15,S.L-.1,'drug');aw(E,.15,5.0,'drug')
    F=arc[4];P4('zna_lit',[F.p(-.35,1.12,zs+.16),F.p(F.L+.35,1.12,zs+.16),F.p(F.L+.35,1.0,zs+1.5),F.p(-.35,1.0,zs+1.5)],None,uv=A3K['drugk'])
    wall(E,'pan',5.2,5.36,lo,zt,());bays(E,'pan',5.36,zt,[(2.0,'lobby','build',0),(E.L-7.36,'cafe','shiori',1)],2.8,seed=4)
    for i,k in enumerate(('vs4','vs2')):bl(S,k,.45+.0*i,zt+.6+7.3*i,1.0,6.0)
    stackv(E,E.L-.35,zt+.5,['tp0','tp1','tp2','tp3','tp4','tp5'],1.15,.70);sg(S,'sora',4.2,7.4,zt+fl+3.05,.14,True) if 0 else sg(S,'harunire',5.,5.2,zt+3.02,.16,True)
    for u in(1.5,6.5,12.):flood(S,u,zt+.75,0.,.6) if 0 else None
    n=0
    for z in(zt+.02,):[fbx(F,'chr',0,F.L,0,.09,z-.1,z+.05,'ftb') for F in front]
b904()
# ===== 192: 남쪽은 나무 앞면의 술집과 주황 띠의 발코니, 북쪽은 둥근 창의 짙은 타일 벽
def b192():
    P=[(-171.4,359.15),(-157.75,356.55),(-155.4,368.),(-158.,368.6),(-157.9,369.1),(-162.1,369.5),(-159.3,384.),(-168.3,385.7),(-169.4,379.8),(-167.6,379.4)];FS,lo,hi=B_('192',P,31.2);S,N=FS[0],FS[6];zt=hi+3.9
    for i,F in enumerate(FS):
        if i in(0,6):continue
        side_wall(F,'con',lo,31.2,192+i)
    bays(S,'gtl',0,zt,[(4.3,'wood','roku',1),(1.9,'lobby',None,0),(7.6,'wood','kitsune',0),(S.L-13.8,'steel',None,0)],2.9,seed=2)
    nf=7;fl=(31.2-zt-.6)/nf;H=[(.5,S.L-.5,zt+j*fl+.95,zt+j*fl+3.0) for j in range(nf)];wall(S,'con',0,S.L,zt,31.2,H)
    for j,(a,b,c,e) in enumerate(H):
        win(S,a,b,c,e,'con',1.0,9,0,'dgry',False);fbx(S,'org' if j%2==0 or j>2 else 'lgry',.2,S.L-.2,-.02,.16,c-1.02,c-.08,'flrtb');fbx(S,'stl',.2,S.L-.2,.02,.07,c+.05,c+.10,'ftb')
        [fbx(S,'stl',x-.015,x+.015,.03,.06,c-.1,c+.06,'flr') for x in np.arange(.4,S.L,1.1)];h=[None,'gosen','kamome',None,'koromo',None,None][j]
        if h:sg(S,h,S.L*.42,{'gosen':6.4,'kamome':6.2,'koromo':1.6}[h],c-1.05,.26,True)
    bl(S,'vs8',.4,zt+.3,1.05,6.2);bl(S,'vs0',S.L-.4,zt+.3,.95,5.6);stackv(S,S.L-.4,zt+6.3,['tp6','tp0','tp4','tp5'],1.05,.66);[flood(S,x,zt-.05,.05,.45) for x in(8.,10.,12.)]
    # 북쪽: 모서리가 둥근 창
    g=gf(N,N.L/2);H=[];zt=g+3.9;R=[(.6,3.4),(3.8,6.6)] if N.L>8 else [(.6,3.2)];HH=[(a,b,g+.95,g+2.55) for a,b in R]+[(a+.15,b-.15,z,z+1.55) for z in(g+4.3,g+7.7,g+11.1,g+14.5,g+17.9,g+21.3,g+24.7) for a,b in R+[(7.0,8.6)]]
    wall(N,'dtl',0,N.L,lo,31.2,[(6.95,8.35,g-.2,g+2.35)]+HH)
    for h in HH:
        win(N,*h,'dtl',.30,3,0,'dgrn' if h[2]<g+3 else 'dgry',True);r=.42;a,b,c,e=h
        for x,sx in((a,1),(b,-1)):                                                # 모서리를 채워 둥글게
            t=np.linspace(0,np.pi/2,6);Q=[(x,e)]+[(x+sx*r*(1-np.cos(v)),e-r*(1-np.sin(v))) for v in t];V=np.array([N.p(u,.0,z) for u,z in Q]);B.addfix('zna_dtl',V,np.tile(np.r_[N.n,0],(len(V),1)),np.array([(u/2,-z/1.95) for u,z in Q]),[[0,i,i+1] if sx<0 else [0,i+1,i] for i in range(1,6)])
    store(N,6.95,8.35,g,g+2.35,'steel',-.4);[fbx(N,'dbrn',0,N.L,0,.10,z,z+.14,'ftb') for z in(g+.55,g+3.3,g+6.7)];pipe(bend([N.p(8.75,.1,g),N.p(8.75,.1,g+3.1),N.p(8.2,.1,g+3.3),N.p(8.2,.1,29.)],.2),.06,8,'crm')
b192()
# ===== 819: 베이지 벽돌의 둥근 건물, 조약돌 입구
def b819():
    P=[(-182.05,378.),(-184.1,365.4),(-184.05,363.9),(-183.2,362.65),(-182.,361.85),(-180.6,361.45),(-179.,361.3),(-177.3,361.38),(-172.55,360.6),(-170.,376.)];FS,lo,hi=B_('819',P,22.6);W,arc,S=FS[0],FS[1:7],FS[7]
    for F in(FS[8],FS[9]):side_wall(F,'con',lo,22.6,int(F.L))
    H=[(a,b,z,z+1.7) for z in(hi+4.4,hi+8.3,hi+12.2) for a,b in((1.6,3.0),(5.4,6.8),(9.2,10.6))];g=gf(W,6.);wall(W,'brk',0,W.L,lo,18.6,H+[(8.7,10.1,g-.1,g+2.3)])
    for h in H:win(W,*h,'brk',.25,4,5,'lgry','crm')
    store(W,8.7,10.1,g,g+2.3,'steel',-.25)
    for i,F in enumerate(arc):
        hs=[(.1,F.L-.1,z,z+1.75) for z in(hi+4.4,hi+8.3,hi+12.2)] if i in(2,4) else [];gd=gf(F,F.L/2);wall(F,'brk',0,F.L,lo,18.6,hs+([(.05,F.L-.05,gd-.05,gd+2.45)] if i==1 else []))
        for h in hs:win(F,*h,'brk',.22,3,5,'lgry','crm')
        if i==1:                                                                 # 나무 문
            cube(loc(F,F.L/2,-.16,gd),'wood',-F.L/2+.05,F.L/2-.05,-.04,.04,0,2.45,.0);[cube(loc(F,F.L/2,-.11,gd),'brn',x-.27,x+.27,0,.03,z,z+h,.01) for x in(-.33,.33) for z,h in((.15,.7),(.95,.55),(1.6,.7))];fbx(F,'brn',-.05,F.L+.05,0,.12,gd+2.45,gd+2.62,'flrtb')
    for F in(W,*arc,S):                                                            # 맨 위층: 굽은 짙은 유리와 처마
        ribbon(F,'brk',18.6,22.6,3.2,.4,2.1,.9,'blk');fbx(F,'crm',0,F.L,0,.14,18.5,18.72,'ftb');fbx(F,'dgry',0,F.L,-.1,.22,22.45,22.68,'ftb')
    # 조약돌 입구: 앞으로 나온 상자
    F=S;g=gf(F,.6);zc=g+3.05;G=Face(arc[5].p(.15,.55,0)[:2],S.p(1.25,.55,0)[:2])
    wall(G,'cob',0,G.L,g-.5,zc,[(G.L/2-.5,G.L/2+.5,g-.5,g+2.2)],res=.2);[tbx(G,'cob',x0,x1,-1.2,0,g-.5,zc,'lr',.25) for x0,x1 in((0,G.L),)];sheet('zna_cob',Polygon([G.p(0,0,0)[:2],G.p(G.L,0,0)[:2],G.p(G.L,-1.2,0)[:2],G.p(0,-1.2,0)[:2]]),zc,1.6)
    for x,s in((G.L/2-.5,1),(G.L/2+.5,-1)):P4('zna_cob',[G.p(x,0,g-.5),G.p(x,-.35,g-.5),G.p(x,-.35,g+2.2),G.p(x,0,g+2.2)][::s],.2,(1.6,1.6))
    P4('zna_cob',[G.p(G.L/2-.5,-.35,g+2.2),G.p(G.L/2+.5,-.35,g+2.2),G.p(G.L/2+.5,0,g+2.2),G.p(G.L/2-.5,0,g+2.2)],None,(1.6,1.6));fbx(G,'dbrn',G.L/2-.5,G.L/2+.5,-.36,-.34,g-.3,g+2.2,'f');[fbx(G,'brn',G.L/2+x-.02,G.L/2+x+.02,-.34,-.32,g,g+2.15,'f') for x in(-.3,-.1,.1,.3)];pipe([G.p(G.L/2+.36,-.28,g+.9),G.p(G.L/2+.36,-.28,g+1.3)],.015,6,'bra')
    sg(G,'oak',G.L/2,min(2.4,G.L-.2),g+2.42,.08,True);[lantern_y(loc(G,x,.22,g+2.35),5,.10,.26,cord=.03) for x in(G.L/2-.85,G.L/2+.85) if .2<x<G.L-.2]
    zt=hi+3.8;wall(S,'gtl',0,S.L,zt,18.6,[(a,b,z,z+1.8) for z in(zt+.8,zt+4.3,zt+7.8) for a,b in((.7,2.3),(2.6,4.2))]);[win(S,a,b,z,z+1.8,'gtl',.14,2,0,'stl') for z in(zt+.8,zt+4.3,zt+7.8) for a,b in((.7,2.3),(2.6,4.2))]
    bays(S,'gtl',1.3,zt,[(S.L-1.3,'ramen','sakyu',1)],2.8,seed=5);wall(S,'gtl',0,1.3,zc-.2,zt,());bl(S,'vs6',S.L-.3,zt+.2,1.0,5.8);stackv(S,S.L-.3,zt+6.2,['tp9','tp10','tp11'],1.,.62);flood(arc[1],.6,hi+3.4);flood(arc[4],.5,hi+4.1);awn(S,1.4,S.L-.1,zt+.05,.9,('red','wht'),3) if 0 else None
b819()
# ===== 902, 3226: 뒷길의 낮은 집
def b902():
    P=[(-182.3,378.2),(-177.5,377.4),(-170.8,376.2),(-169.1,386.),(-175.8,387.2),(-177.4,387.4),(-181.1,384.9)];FS,lo,hi=B_('902',P,10.);[side_wall(F,'con',lo,10.,3) for F in FS[:3]]
    N1,N2,C,W=FS[3],FS[4],FS[5],FS[6];z2=hi+3.3
    for F in(N2,C,W):
        g=gf(F,F.L/2);hs=[(.3,F.L-.3,g+4.2,g+5.7)] if F.L>2 else []
        if F is C:hs=[(.4,F.L-.4,g+4.1,g+5.7)]
        d=[(F.L*.30,F.L*.92,g-.1,g+2.5)] if F is C else [(1.2,3.,g+1.,g+2.2)] if F is W else [];wall(F,'brk',0,F.L,lo,10.,hs+d);[win(F,*h,'brk',.2,max(2,int((h[1]-h[0])/.9)),0,'dbrn','brn') for h in hs+([] if F is C else d)]
        if F is C:store(F,d[0][0],d[0][1],g,g+2.5,'pub',-.18,2.2,7);sg(F,'oak',F.L*.58,3.3,g+2.75,.16,True)
        fbx(F,'brn',0,F.L,0,.12,z2-.1,z2+.05,'ftb')
    g=gf(C,.6);[pv(loc(C,x,.45,gf(C,x)),'st_barrels',block=False) for x in(.75,)] if 'st_barrels' in PV.INFO else None;acs(W,[4.6,5.7],[hi+3.6]);wallpipes(W,6.1,lo+.6,9.6)
    g=gf(N1,N1.L/2);zt=g+3.5;bays(N1,'con',0,zt,[(3.4,'shut','kamome',0),(N1.L-3.4,'steel',None,0)],2.6);punched(N1,'con',zt,10.,3.2,1.6,1.3,.9,ac=.6)
b902()
# ===== 3286: 동쪽 큰길은 흰 판과 간판 줄, 북쪽 골목은 굽은 발코니와 쇠 문
def b3286():
    P=[(-160.8,370.9),(-154.7,368.9),(-155.4,365.5),(-148.1,364.),(-146.9,369.7),(-137.0,367.8),(-138.7,380.2),(-158.3,384.)];FS,lo,hi=B_('3286',P,37.4);E,N=FS[5],FS[6];top=37.4
    [side_wall(F,'con',lo,top,i) for i,F in enumerate(FS) if i not in(5,6)];zt=max(gf(E,0),gf(E,E.L))+4.1
    bays(E,'wtl',0,zt,[(3.9,'mini','hoshi',1),(3.9,'mini',None,1),(1.9,'lobby',None,0),(E.L-9.7,'ramen','taiko',1)],2.95,seed=1);nf,fl=punched(E,'wtl',zt,top,3.5,2.6,2.0,.35,.75,3,'blk',2.6,E.L)
    curtain(E,zt,top,fl,1.3,'dgry',0,2.6,.05)
    for j,k in enumerate(('gosen','roku','kake','harunire','sora')):sg(E,k,E.L*.60,{'gosen':7.2,'roku':8.,'kake':7.8,'harunire':7.,'sora':5.6}[k],zt+j*fl+(-.1 if j else .02) if k!='sora' else zt+j*fl-.4,.22,True) if j<5 else None
    bl(E,'vs2',.25,zt+.4,1.25,7.6);bl(E,'vs11',.25,zt+8.4,1.25,7.4);stackv(E,E.L-.3,zt+.3,['tp7','tp1','tp2','tp3','tp12','tp0'],1.3,.80);bl(E,'vs1',E.L-.3,zt+6.,1.2,7.0)
    g=gf(N,N.L*.6);zt=max(gf(N,0),gf(N,N.L))+3.7
    u=bays(N,'con',0,zt,[(3.2,'shut','cin',0) if 0 else (3.2,'shut',None,0),(1.8,'steel',None,0),(3.6,'wood','kitsune',0),(1.6,'steel',None,0)],2.6,seed=9)
    # 쇠 문 여러 장(기계실)
    gg=min(gf(N,u),gf(N,N.L));tbx(N,'con',u,N.L,-.3,0,gg+2.35,zt,'fb');n=6
    for i in range(n):a,b=u+(N.L-u)*i/n,u+(N.L-u)*(i+1)/n;fbx(N,'stl',a+.02,b-.02,.02,.09,gg-.3,gg+2.2,'flrtb');fbx(N,'dgry',b-.14,b-.09,.09,.12,gg+1.,gg+1.2,'flrtb');fbx(N,'dgry',a,b,-.1,.0,gg-.4,gg+2.35,'f')
    H=[];nf=8;fl=(top-zt-.6)/nf
    for j in range(nf):z=zt+j*fl;H+=[(a,b,z+.1,z+2.35) for a,b in((.6,4.2),(5.,8.6))]+[(a,b,z+.95,z+2.35) for a,b in((10.6,12.4),(13.6,15.4),(16.6,18.4))]
    wall(N,'con',0,N.L,zt,top,H)
    for h in H:win(N,*h,'con',.9 if h[0]<9 else .14,3 if h[0]<9 else 2,0,'stl',h[0]>9)
    for j in range(nf):                                                          # 굽은 발코니
        z=zt+j*fl;U=np.linspace(.3,9.3,11);O=.95*np.sin(np.linspace(.35,np.pi-.35,11))+.05
        for u0,u1,o0,o1 in zip(U,U[1:],O,O[1:]):
            k='dred' if j%2==0 else 'lgry';P4('zna_con',[N.p(u0,o0,z-.35),N.p(u1,o1,z-.35),N.p(u1,o1,z+.35),N.p(u0,o0,z+.35)],None,(3.6,3.6));P4('zna_con',[N.p(u0,0,z-.35),N.p(u1,0,z-.35),N.p(u1,o1,z-.35),N.p(u0,o0,z-.35)],None,(3.6,3.6));P4('zna_con',[N.p(u0,o0,z+.1),N.p(u1,o1,z+.1),N.p(u1,0,z+.1),N.p(u0,0,z+.1)],None,(3.6,3.6));pipe([N.p(u0,o0-.05,z+1.05),N.p(u1,o1-.05,z+1.05)],.025,5,k);[pipe([N.p(u0+(u1-u0)*t,o0+(o1-o0)*t-.05,z+.33),N.p(u0+(u1-u0)*t,o0+(o1-o0)*t-.05,z+1.05)],.010,3,k) for t in(0,.25,.5,.75)]
    acs(N,[11.5,14.5],[zt+fl*j+.1 for j in range(0,5)]);bl(N,'vs9',9.7,zt+.4,.85,4.8);wallpipes(N,12.9,gg,top-1);pipe(bend([N.p(N.L-.5,.12,gg),N.p(N.L-.5,.12,zt-.4),N.p(N.L-1.4,.12,zt-.1),N.p(N.L-1.4,.12,top-1)],.25),.08,8,'lgry')
b3286()
# ===== 2756: 회색 화강석. 골목 쪽은 창 없는 벽과 가는 띠, 큰길 쪽은 1층 가게
def b2756():
    P=[(-176.8,405.),(-175.35,393.4),(-139.2,386.7),(-141.4,404.8),(-154.9,403.9),(-154.,409.1),(-159.7,410.1),(-163.,412.2),(-174.4,413.),(-174.4,408.3),(-176.8,407.9)];FS,lo,hi=B_('2756',P,33.);W,S,E,NE=FS[0],FS[1],FS[2],FS[3];[side_wall(F,'con',lo,33.,i) for i,F in enumerate(FS) if i>2]
    g1=max(gf(S,0),gf(S,S.L));H=[(a,b,z,z+1.5) for z in np.arange(g1+8.2,30.,3.7) for a,b in grid_(S,1.,S.L-1.,2.6,.9)];DR=[(S.L-9.,S.L-7.7,gf(S,S.L-8.3)-.1,gf(S,S.L-8.3)+2.2)];wall(S,'grn',0,S.L,lo,33.,H+DR);[win(S,*h,'grn',.2,2,0,'dgry','gry',det=h[2]<18) for h in H];store(S,*DR[0][:2],DR[0][2]+.1,DR[0][3],'steel',-.2)
    HW=[(a,b,z,z+1.5) for z in np.arange(g1+8.2,30.,3.7) for a,b in grid_(W,.6,W.L-.6,2.2,.9)];wall(W,'grn',0,W.L,lo,33.,HW);[win(W,*h,'grn',.2,2,0,'dgry','gry',det=False) for h in HW]
    for F in(S,W):
        for z,h,k in((g1+2.25,.10,'mapr') if 0 else (g1+2.25,.09,'bei'),(g1+2.55,.09,'bei'),(g1+4.3,.30,'lgry'),(g1+4.75,.12,'bei')):fbx(F,k,0,F.L,-.01,.05 if h<.2 else .14,z,z+h,'ftb')
        tbx(F,'grn',0,F.L,0,.12,lo,g1+.02,'flrt',.3)
    [cube(loc(S,x,.01,gf(S,x)+.35),'crm',-.09,.09,0,.08,0,.16,.01) for x in(12.,24.)];[louver(loc(S,x,.02,g1+3.4),.5,.35) for x in(5.,17.,29.)];pipe([S.p(33.,.12,lo),S.p(33.,.12,32.)],.05,6,'gry')
    zt=max(gf(E,0),gf(E,E.L))+4.6;bays(E,'grn',0,zt,[(4.6,'show','koromo',1),(4.6,'show',None,1),(2.2,'lobby','build',0),(E.L-11.4,'cafe','shiori',1)],3.3,seed=3);ribbon(E,'grn',zt,33.,3.75,1.1,1.9,1.3,'dgry',cap='lgry')
    sg(E,'bb0',4.5,6.4,zt+2.9,.35,True,4.4);sg(E,'bb2',13.,6.4,zt+10.2,.35,True,4.4);[flood(E,x,z,0,1.) for x,z in((2.8,zt+7.7),(6.2,zt+7.7),(11.3,zt+15.),(14.7,zt+15.))];stackv(E,.3,zt+.4,['tp8','tp4','tp13','tp5'],1.2,.75)
b2756()
# ===== 420: 좁고 높은 흰 타일 건물
def b420():
    P=[(-152.4,413.8),(-151.6,405.3),(-142.8,406.2),(-143.7,414.7)];FS,lo,hi=B_('420',P,49.);W,S,E,N=FS;zt=max(gf(E,0),gf(E,E.L))+4.2;[side_wall(F,'wtl',lo,49.,i) for i,F in enumerate((W,S,N))]
    bays(E,'wtl',0,zt,[(2.,'lobby',None,0),(E.L-2.,'wood','kamome',1)],2.9,seed=6);nf,fl=punched(E,'wtl',zt,49.,3.55,5.6,2.1,.5,.7,4,'dgry',1.5,E.L-.2)
    wall(E,'wtl',0,1.5,zt,49.,());stackv(E,.55,zt+.3,['tp0','tp1','tp2','tp3','tp4','tp5','tp9','tp10'],1.35,.85);bl(E,'vs5',E.L-.25,zt+.4,1.3,8.);bl(E,'vs3',E.L-.25,zt+9.,1.3,7.6)
    for j,k in((1,'gosen'),(2,'roku'),(4,'kake')):sg(E,k,E.L*.58,5.7,zt+j*fl-.35,.18,True)
    F=Face(E.p(0,-.5,0)[:2],E.p(E.L,-.5,0)[:2]);[pipe([F.p(x,-1.2,49.),F.p(x,0,55.6)],.05,5,'gry') for x in np.linspace(.3,F.L-.3,5)];sg(F,'bb2',F.L/2,8.,49.6,.12,True,5.6);pc=49.6
b420()
# ===== 1867: 큰길 모퉁이의 유리 커튼월과 골이 진 둥근 기둥
def b1867():
    P=[(-166.1,425.2),(-165.3,414.6),(-159.4,415.),(-159.,411.),(-153.9,411.4),(-154.1,415.4),(-146.2,416.),(-157.9,425.9)];FS,lo,hi=B_('1867',P,36.6);W,D,N=FS[0],FS[6],FS[7];top=36.6;[side_wall(F,'con',lo,top,i) for i,F in enumerate(FS) if i in(1,2,3,4,5)]
    zt=hi+4.6
    for F,L in((D,[(4.4,'drug','drug',1),(2.,'lobby',None,0),(4.4,'cafe','shiori',1),(D.L-10.8,'ramen','taiko',1)]),(N,[(N.L,'pub','roku',1)]),(W,[(3.4,'steel',None,0),(3.6,'shut',None,0),(W.L-7.,'shut',None,0)])):bays(F,'pan',0,zt,L,3.1,seed=8)
    curtain(D,zt,top,3.75,1.35,'stl',1.6,D.L-1.2);curtain(N,zt,top,3.75,1.25,'stl',1.2,N.L-1.2);punched(W,'pan',zt,top,3.75,1.6,1.5,1.4)
    for p in(D.p(.75,.1,0)[:2],D.p(D.L-.1,-.35,0)[:2],N.p(N.L-.2,-.0,0)[:2]):                                                   # 골이 진 둥근 기둥
        q=Loc((*p,0.),(1,0,0),(0,1,0));pr=[(1.02,zt)]
        for z in np.arange(zt,top,.42):pr+=[(1.02,z),(1.10,z+.05),(1.10,z+.30),(1.02,z+.35)]
        rev(q,pr+[(1.02,top+.6),(.001,top+.7)],'gry',18,soft=.95)
    sg(N,'nama',N.L/2-.2,6.2,zt+.35,.9,True);fbx(N,'red',N.L/2-3.4,N.L/2+3.,.0,.88,zt+.25,zt+1.85,'flrtb');[flood(N,x,zt+1.9,.3,.9) for x in(1.8,4.,6.2)];sg(D,'bb1',5.2,6.6,zt+4.6,.3,True,4.4);sg(D,'cin',11.2,4.2,zt+9.2,.3,True);bl(N,'vs4',.25,zt+2.6,1.4,9.)
b1867()
# ===== 3109: 회색 비늘살 벽, 파란 세로 간판, 유리 1층
def b3109():
    P=[(-184.5,423.8),(-182.85,410.),(-178.2,410.6),(-177.9,409.1),(-174.7,409.5),(-175.6,416.8),(-173.7,417.1),(-173.8,418.),(-167.7,418.8),(-168.6,425.7)];FS,lo,hi=B_('3109',P,39.);W,E,N=FS[0],FS[8],FS[9];top=39.;[side_wall(F,'con',lo,top,i) for i,F in enumerate(FS) if i not in(0,8,9)];side_wall(E,'pan',lo,top,5)
    zt=hi+4.8;bays(N,'pan',0,zt,[(3.9,'mini','hoshi',1),(3.9,'mini',None,1),(2.4,'lobby','hanare',0),(N.L-10.2,'cafe','oak',1)],3.2,seed=11);louv(N,zt,top,0,5.2,'lgry',.24);curtain(N,zt,top,3.75,1.4,'stl',7.2,N.L)
    fbx(N,'gry',5.2,7.2,-.02,.02,zt,top,'f');[P4('zna_lit',[N.p(5.35,.5,z),N.p(7.05,.5,z),N.p(7.05,.5,z+9.8),N.p(5.35,.5,z+9.8)],None,uv=A3K[k],sub=(1,6)) for z,k in((zt+1.,'vs7'),(zt+11.4,'vs4'),(zt+21.8,'vs1'))];fbx(N,'stl',5.25,7.15,.02,.49,zt+.8,zt+31.8,'flrtb')
    g=gf(W,7.);H=[(4.6,11.4,g-.3,g+2.75)];z2=g+4.2;wall(W,'pan',0,W.L,lo,z2,H+[(.8,3.8,g+.4,g+3.2)]);win(W,.8,3.8,g+.4,g+3.2,'pan',.12,3,1,'stl',False,False)      # 서쪽: 쓰레기를 모아 두는 우묵한 자리
    a,b=4.6,11.4;c=[uc('lgry')]*4;q=lambda k,Q,s=(2,2):P4(AT,[W.p(*p) for p in Q],None,uv=[uc(k)]*4,sub=s);d=-4.2;gg=g+.02;P4('zg_conc',[W.p(a,0,gg),W.p(b,0,gg),W.p(b,d,gg),W.p(a,d,gg)],.3,(2.,2.));q('crm',[(a,d,gg),(b,d,gg),(b,d,g+2.75),(a,d,g+2.75)],(4,2));q('wht',[(a,d,g+2.75),(b,d,g+2.75),(b,0,g+2.75),(a,0,g+2.75)],(4,3));q('crm',[(a,0,gg),(a,d,gg),(a,d,g+2.75),(a,0,g+2.75)]);q('crm',[(b,d,gg),(b,0,gg),(b,0,g+2.75),(b,d,g+2.75)]);[fbx(W,'wht',x-.6,x+.6,-2.1,-1.95,g+2.70,g+2.74,'bflr',LIT) for x in(6.4,9.6)];LAMPS.extend([(*W.p(x,-2.,0)[:2],g+2.5,8) for x in(6.4,9.6)])
    for n,u,o,r in(('st_dumpster',5.8,-1.,0),('st_rollcage',7.3,-3.2,0),('st_recycle',8.4,-3.5,0),('st_trash_cage',9.6,-1.,0),('container_blue' if 0 else 'boxes',10.6,-3.4,0),('st_cone_stack',11.,-.6,0)):put(W,n,u,o,gg,r) if n in PV.INFO else None
    pipe(bend([W.p(a+.1,.3,g+.62),W.p((a+b)/2,.3,g+.45),W.p(b-.1,.3,g+.62)],.6,5),.012,5,'yel');curtain(W,z2,z2+7.6,3.8,1.5,'stl',0,9.4,.0);wall(W,'pan',9.4,W.L,z2,z2+7.6,());punched(W,'pan',z2+7.6,top,3.75,1.5,1.5,1.5)
b3109()
# ===== 1716: 뒷길 모퉁이의 노래방(낮은 집)
def b1716():
    P=fil([(-182.1,408.1),(-180.6,394.2),(-175.7,393.9),(-177.3,408.6)],1,2.6,5);FS,lo,hi=B_('1716',P,12.4);g=hi;zt=g+3.2
    vis=[F for F in FS if F.n[0]<.3 and F.n[1]<.5]
    for fi,F in enumerate(FS):
        if F.n[0]>.6:side_wall(F,'con',lo,12.4,2);continue
        if F.n[1]>.6:wall(F,'pan',0,F.L,lo,12.4,(),res=.8);continue
        gd=gf(F,F.L/2);n=max(1,int(round(F.L/2.7)))
        for i in range(n):
            a,b=F.L*i/n,F.L*(i+1)/n
            if F.L>2.:tbx(F,'pan',a,a+.4,-.4,.03,lo,g+2.7,'flr',.3)
            P4('zna_at',[F.p(a+(.4 if F.L>2 else 0),-.25,gd+.25),F.p(b,-.25,gd+.25),F.p(b,-.25,g+2.1),F.p(a+(.4 if F.L>2 else 0),-.25,g+2.1)],None,uv=A3K['gosenp'] if F.L>2 else [(A3K['gosenp'][0]+(A3K['gosenp'][2]-A3K['gosenp'][0])*t,A3K['gosenp'][1]+(A3K['gosenp'][3]-A3K['gosenp'][1])*s) for t,s in((.02+.19*(fi-1),1),(.02+.19*fi,1),(.02+.19*fi,0),(.02+.19*(fi-1),0))]);louv(F,g+2.1,g+2.7,a,b,'gry',.11,-.24,.08);fbx(F,'gry',a,b,-.4,0,lo,gd+.25,'ft')
        P4('zna_lit',[F.p(0,.10,g+2.7),F.p(F.L,.10,g+2.7),F.p(F.L,.25,g+4.1),F.p(0,.25,g+4.1)],None,uv=[(A3K['gosen'][0]+(A3K['gosen'][2]-A3K['gosen'][0])*t,A3K['gosen'][1]+(A3K['gosen'][3]-A3K['gosen'][1])*s) for t,s in(((0,1),(1,1),(1,0),(0,0)) if F.L>5 else ((.005+.03*(fi-1),1),(.005+.03*fi,1),(.005+.03*fi,0),(.005+.03*(fi-1),0)))],sub=(max(1,int(F.L/2)),1));fbx(F,'wht',0,F.L,0,.09,g+2.66,g+2.72,'fb');fbx(F,'wht',0,F.L,0,.24,g+4.1,g+4.15,'ft')
        wall(F,'pan',0,F.L,g+2.7,12.4,[(a,b,g+z,g+z+1.5) for z in(5.1,) for a,b in(grid_(F,.5,F.L-.5,2.,.8) if F.L>3 else [])])
        if F.L>3:[win(F,a,b,g+5.1,g+6.6,'pan',.15,2) for a,b in grid_(F,.5,F.L-.5,2.,.8)];[flood(F,x,g+4.6,0,.55) for x in np.arange(1.5,F.L,3.2)];acs(F,[F.L-1.4],[g+7.2])
    F=min(FS[1:6],key=lambda F:abs(F.n[0]+.7)+abs(F.n[1]+.7));p=F.p(F.L/2,.25,0)[:2];d=F.d;G=Face(p-d*1.6,p+d*1.6);[pipe([G.p(x,-1.2,g+4.6),G.p(x,0,g+5.)],.03,5,'dgry') for x in(.4,2.8)];sg(G,'gosenp',1.6,3.2,g+4.7,.18,True,2.2)
b1716()
# ===== 백화점 별관(1280): 서쪽 광장 구역의 벽 앞에 흰 법랑판을 덧댐
def bhal():
    E,N=Face((-129.75,302.6),(-137.35,339.85)),Face((-137.35,339.85),(-196.1,351.6));E=Face(E.p(0,.0,0)[:2],E.b);o=.34;top=55.3
    ze=max(gf(E,3.),gf(E,E.L-1));lo=ze-1.2;gn=[gf(N,u) for u in np.linspace(0,N.L,9)];BY=41.8;zn=max(gn)
    # 북쪽 벽: 돌 받침, 비스듬한 금속 치마, 판 이음, 투광등
    lown=lambda u:gf(N,u)-.6;wall(N,'pan',-.0,BY,lambda u:min(gn)-.4,zn+12.,(),o);wall(N,'pan',0,N.L,zn+12.,top,[(a,b,z,z+1.6) for z in np.arange(zn+20.,top-3,7.) for a,b in((8.,10.),(20.,22.),(32.,34.),(46.,48.))],o)
    [win(N,a,b,z,z+1.6,'pan',.2,2,0,'gry',o=o,det=False) for z in np.arange(zn+20.,top-3,7.) for a,b in((8.,10.),(20.,22.),(32.,34.),(46.,48.))]
    for u in np.arange(0,BY-.01,BY/14):
        u1=u+BY/14;z0,z1=gf(N,u),gf(N,u1);P4('zna_grn',[N.p(u,o+.06,z0-.5),N.p(u1,o+.06,z1-.5),N.p(u1,o+.06,z1+.42),N.p(u,o+.06,z0+.42)],.3,(3.6,3.6));P4('zg_steel',[N.p(u,o+.30,z0+.42),N.p(u1,o+.30,z1+.42),N.p(u1,o+.02,z1+.98),N.p(u,o+.02,z0+.98)],.3,(2.,2.));P4('zna_grn',[N.p(u,o+.06,z0+.42),N.p(u1,o+.06,z1+.42),N.p(u1,o+.30,z1+.42),N.p(u,o+.30,z0+.42)][::-1],None);fbx(N,'gry',u-.008,u+.008,o+.30,o+.31,z0+.42,z0+.5,'f')
    for z in np.arange(zn+3.2,top,4.8):[fbx(F,'lgry',0,F.L if F is E else (F.L if z>zn+12 else BY),o-.0,o+.05,z,z+.07,'ftb') for F in(E,N)]
    for u in np.arange(4.,BY,8.6):flood(N,u,zn+4.6,o,1.05)
    letters(N,'百葉館','MPLUSRounded1c-Black',2.2,gn[0]+4.3,1.5,o+.02,.22,'red','dred');letters(N,'HYAKUYO','MPLUSRounded1c-Black',2.4,gn[0]+3.0,.86,o+.02,.18,'blu','navy');[pv(loc(N,u,o+.03,gf(N,u)+1.25),'board_case' if 0 else 'pv_board_case') for u in(13.,16.4)]
    # 서쪽 끝: 짐 부리는 곳. 타일 기둥, 노란 보호대, 반쯤 내린 셔터
    zb=zn+4.1;us=[BY,BY+9.1,N.L];ribbon(N,'pan',zb,zb+4.4,3.8,1.3,1.9,1.2,'stl',BY,N.L,o);wall(N,'pan',BY,N.L,zb+4.4,zn+12.,(),o)
    for i,u in enumerate(us):
        a,b=(u,u+.5) if i==0 else (u-.5,u) if i==2 else (u-.35,u+.35);g=gf(N,min(max(u,0),N.L));tbx(N,'gtl',a,b,-.0,o+.12,g-.5,zb,'flr',.25);fbx(N,'yel',a-.02,b+.02,o,o+.15,g+.1,g+1.5,'flrt');[fbx(N,'blk',a-.022,b+.022,o,o+.153,g+z,g+z+.13,'flr') for z in(.3,.7,1.1)]
    tbx(N,'pan',BY,N.L,0,o+.05,zb-.75,zb,'fbk',.3)
    # 안이 들여다보이는 짐 싣는 칸: 콘크리트 바닥과 벽, 보, 형광등, 배관, 코를 밖으로 두고 선 트럭과 승합차(칸 깊이와 차는 추정). 뒤의 옛 벽은 open_west.py가 뚫음
    zc=zb-.45;dp=8.6;out_=np.arctan2(N.n[1],N.n[0])
    for i,(a,b,cars) in enumerate(((us[0]+.5,us[1]-.35,(('st_car_truck',1.7,-3.9),('st_car_van_white',4.05,-3.0),('st_car_truck',6.5,-3.6))),(us[1]+.35,us[2]-.5,(('st_car_van_white',1.6,-3.3),('st_car_truck',6.2,-4.2))))):
        g=min(gf(N,a),gf(N,b));gz=lambda u,o_:gf(N,u)+(.02 if o_>-1 else .02);n=6;us_=np.linspace(a,b,n+1)
        for u0,u1 in zip(us_,us_[1:]):
            for o0,o1 in((o,-2.),(-2.,-5.),(-5.,-dp)):P4('zna_con',[N.p(u0,o0,gz(u0,o0)),N.p(u1,o0,gz(u1,o0)),N.p(u1,o1,gz(u1,o1)),N.p(u0,o1,gz(u0,o1))],.3,(3.6,3.6));P4('zna_con',[N.p(u0,o1,zc),N.p(u1,o1,zc),N.p(u1,o0,zc),N.p(u0,o0,zc)],.3,(3.6,3.6))
            P4('zna_con',[N.p(u0,-dp,g-.3),N.p(u1,-dp,g-.3),N.p(u1,-dp,zc),N.p(u0,-dp,zc)],.3,(3.6,3.6))
        for o0,o1 in((o,-2.),(-2.,-5.),(-5.,-dp)):P4('zna_con',[N.p(a,o0,g-.4),N.p(a,o1,g-.4),N.p(a,o1,zc),N.p(a,o0,zc)],.3,(3.6,3.6));P4('zna_con',[N.p(b,o1,g-.4),N.p(b,o0,g-.4),N.p(b,o0,zc),N.p(b,o1,zc)],.3,(3.6,3.6))
        for q_ in(-1.9,-4.9,-7.4):tbx(N,'con',a,b,q_-.16,q_+.16,zc-.34,zc,'fkb',.3)
        for q_ in(-.9,-3.4,-6.2):
            for u in np.linspace(a+1.3,b-1.3,3):fbx(N,'wht',u-.62,u+.62,q_-.06,q_+.06,zc-.42,zc-.36,'bflr',LIT);LAMPS.append((*N.p(u,q_,0)[:2],zc-.48,8))
        for k,(q_,r_,c_) in enumerate(((-1.2,.05,'gry'),(-1.36,.03,'red'),(-5.6,.09,'stl'),(-5.85,.04,'lgry'))):pipe([N.p(a,q_,zc-.24),N.p(b,q_,zc-.24)],r_,8,c_)
        for u in(a,b):s_=.012 if u==a else -.012;[P4(AT,[N.p(u+s_,q0,gf(N,u)+.05),N.p(u+s_,q1,gf(N,u)+.05),N.p(u+s_,q1,gf(N,u)+1.),N.p(u+s_,q0,gf(N,u)+1.)][::1 if u==a else -1],None,uv=[uc('yel' if k%2 else 'blk')]*4) for k,(q0,q1) in enumerate(zip(np.linspace(o,-1.6,7),np.linspace(o,-1.6,7)[1:]))]
        for nm,du,q_ in cars:
            x,y=N.p(a+du,q_,0)[:2];PV.place(B,nm,x,y,np.degrees(out_)+180.,gf(N,a+du)+.04,collide=False);PVN[nm]=PVN.get(nm,0)+1
        for nm,du,q_,an in(('pj_pallet',b-a-1.,-1.2 if i else -7.6,.2),('st_box_grey',.6,-7.9,0),('st_card_bundle',b-a-.6,-6.8,.4),('st_cone_disc',b-a-.35,.1,0),('st_cone_disc',.35,.1,0),('st_cone_stack',2.9,-8.,0)):
            if nm in PV.INFO:x,y=N.p(a+du,q_,0)[:2];PV.place(B,nm,x,y,PV.facing(*N.n[:2]),gf(N,a+du)+.03,collide=False);PVN[nm]=PVN.get(nm,0)+1
        sg(N,'park',a-.1 if i else a+.9,.42,gf(N,a)+2.55,o+.16);sg(N,'lab1',b-.7,.6,zb-.55,o+.07)
    tbx(N,'yel',us[0]+.5,us[2]-.5,o+.05,o+.09,zb-.74,zb-.62,'fb') if 0 else None
    # 동쪽 벽: 진열창 줄과 흰 차양, 위는 큰 현수막
    zt=ze+4.5;n=8;w=E.L/n
    for i in range(n):
        a,b=i*w,(i+1)*w;g=gf(E,(a+b)/2,1.);tbx(E,'pan',a,a+.45,0,o+.05,g-.7,zt,'flr',.3);tbx(E,'grn',a+.45,b,0,o,g-.7,g+.35,'ft',.3);z1=g+3.35
        if i in(2,5):[fbx(E,'dgry',a+.45,b,.02,.04,g,z1,'f')];room(E,a+.45,b,g+.05,z1,.05,False);glaz(E,a+.45,b,g+.05,z1,4,o-.05,'stl',g+2.4,(1,2))
        else:room(E,a+.45,b,g+.35,z1,.05,False);[cards(E,a+.45+(b-a-.45)*q,.08,g+.75,('bb0','ps0','ps3','bb3')[(i+j)%4],1.6 if (i+j)%4 in(0,3) else .9) for j,q in enumerate((.28,.74))];glaz(E,a+.45,b,g+.35,z1,3,o-.05,'stl')
        tbx(E,'pan',a,b,0,o+.05,z1,zt,'fb',.3)
    fbx(E,'wht',0,E.L,o,1.7,zt-.55,zt-.25,'flrtb');fbx(E,'red',0,E.L,1.70,1.72,zt-.50,zt-.30,'f');[fbx(E,'wht',x-.7,x+.7,.9,1.05,zt-.58,zt-.555,'bflr',LIT) for x in np.arange(2.,E.L,3.4)];LAMPS.extend([(*E.p(x,1.,0)[:2],zt-.8,8) for x in np.arange(2.,E.L,6.8)]);[sg(E,k,x,ww,zt+.05,o+.5,True,.95) for k,x,ww in(('hyaku',7.,5.5),('koromo',12.5,1.),('hyaku',30.,5.5))]
    wall(E,'pan',0,E.L,zt,top,(),o);letters(E,'百葉館','MPLUSRounded1c-Black',E.L-9.5,ze+8.2,2.,o+.02,.25,'red','dred');letters(E,'HYAKUYO','MPLUSRounded1c-Black',E.L-9.,ze+6.7,1.05,o+.02,.2,'blu','navy')
    for i,k in enumerate(('vs3','vs7','vs2','vs4')):sg(E,k,4.+i*2.5,2.1,ze+12.,o+.12,False,12.7)
    [flood(E,x,zt+1.2,o,1.) for x in np.arange(3.,E.L,8.)];[fbx(F,'stl',0,F.L,o-.35,o+.03,top-.0,top+.12,'ftk') for F in(E,N)]
    cE=Face(E.p(E.L,o,0)[:2],N.p(0,o,0)[:2]);wall(cE,'pan',0,cE.L,lo,top,())
bhal()
# ===== 서쪽 건너편(x -188 서쪽)과 큰길 북쪽: 같은 도구로 조금 성기게
def far_b(k,P,top,m,kind,shops,vis,seed=0,**kw):
    FS,lo,hi=B_(k,P,top)
    for i,F in enumerate(FS):
        if i not in vis:wall(F,'con',0,F.L,lo,top,(),res=1.4);continue
        zt=max(gf(F,0),gf(F,F.L))+4.0
        if zt>top-2:zt=top-.6
        L=shops.get(i) if isinstance(shops,dict) else None
        if L:s=sum(w for w,*_ in L);bays(F,m,0,zt,[(w*F.L/s,*r) for w,*r in L],2.9,seed=seed+i)
        else:wall(F,m,0,F.L,lo,zt,(),res=.5)
        if top-zt<2:continue
        if F.L<2.5:wall(F,m,0,F.L,zt,top,(),res=.8)
        elif kind=='rib':ribbon(F,m,zt,top,**kw)
        elif kind=='cur':curtain(F,zt,top,**kw)
        else:punched(F,m,zt,top,**kw)
    return FS,hi
FS,h=far_b('740',fil([(-200.3,364.2),(-194.8,363.4),(-190.6,362.9),(-190.,375.5),(-197.9,376.9)],2,3.4,5),29.,'gtl','rib',{0:[(1,'steel',None,0)],1:[(1,'cafe',None,1)],7:[(3,'ramen','taiko',1),(2,'lobby',None,0),(3,'shut','asagiri',0)]},range(0,9),5,fl=3.5,sh=1.,h=1.9,mw=1.2);sg(FS[7] if FS[7].L>5 else FS[8],'gosen',4.,5.6,h+4.2,.2,True)
FS,h=far_b('111',[(-197.9,378.),(-189.6,376.7),(-188.6,383.7),(-196.8,385.)],7.6,'brk','pun',{0:[(1,'shut',None,0)],1:[(3,'pub','oak',1),(2,'shut',None,0)]},(0,1,2),6)
FS,h=far_b('2769',[(-195.8,386.7),(-188.3,385.5),(-188.1,386.6),(-190.6,389.5),(-195.2,390.3)],9.5,'brk','pun',{0:[(1,'shut',None,0)],2:[(1,'shut','shiori',0)]},(0,1,2,3),7,w=1.4,h=1.2,gap=1.)
F2769=FS
FS,h=far_b('2897',[(-200.3,398.4),(-192.2,396.9),(-188.5,400.7),(-189.4,406.9),(-199.6,407.4)],14.2,'brk','pun',{0:[(2,'wood','kamome',1),(2,'shut',None,0)],1:[(1,'show','harunire',1)],2:[(1,'lobby','dir' if 0 else None,0),(2,'cafe',None,1)]},(0,1,2,3),8,w=2.2,h=1.7,gap=.5,fk='dbrn')
FS,h=far_b('3510',[(-199.4,408.6),(-191.,408.6),(-190.1,410.7),(-192.2,424.),(-199.5,423.3)],33.,'pan','rib',{0:[(1,'steel',None,0)],2:[(3,'show','kake',1),(1.6,'steel',None,0),(3,'show',None,1),(3,'shut',None,0)],3:[(3,'show','kake',1),(3,'show',None,1)]},(0,1,2,3),9,fl=3.7,sh=.9,h=2.2,mw=1.4);awn(FS[2],4.2,6.4,h+2.9,.7,'blu',2)
FS,h=far_b('1691',[(-219.1,402.),(-201.2,398.9),(-200.2,415.5),(-200.5,423.),(-216.6,421.8)],41.2,'grn','cur',{0:[(3,'steel',None,0),(4,'show',None,1),(4,'show',None,1),(3,'shut',None,0)],3:[(4,'cafe','shiori',1),(4,'cafe',None,1),(3,'lobby',None,0),(4,'show','sora',1)]},(0,3),10,fl=3.8)
FS,h=far_b('199',[(-208.4,366.5),(-200.9,365.1),(-198.7,376.2),(-205.9,377.8)],25.,'con','pun',{0:[(3,'shut','sora',0),(1.6,'lobby',None,0),(3,'shut',None,0)]},(0,),11,w=2.4,h=1.7,gap=.4)
FS,h=far_b('2494',[(-217.6,367.8),(-209.,366.),(-206.3,379.6),(-214.9,381.4)],21.4,'rbk','pun',{0:[(3,'wood','kamome',1),(2,'lobby',None,0),(3,'ramen','sakyu',1)]},(0,),12,w=1.6,h=1.7,gap=.8)
FS,h=far_b('1743',[(-239.8,371.8),(-218.2,367.9),(-215.8,381.3),(-237.3,398.4)],29.5,'pan','cur',{0:[(4,'show',None,1)]*5},(0,),13)
FS,h=far_b('2582',[(-206.4,377.9),(-199.3,376.3),(-196.1,390.7),(-203.2,392.2)],16.,'con','pun',{},(0,1,2),14,w=1.2,h=1.3,gap=1.2,ac=.5)
FS,h=far_b('3090',[(-220.4,382.3),(-210.2,380.6),(-208.,393.2),(-218.2,393.7)],22.,'gtl','pun',{2:[(1,'shut',None,0),(1,'shut',None,0)]},(1,2),15,w=1.3,h=1.4,gap=1.)
