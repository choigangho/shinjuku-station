# 모퉁이 건물, 아치, 가로수, 표지, 차. zone.py에서 exec로 읽는다. 가게 이름과 광고는 모두 지어낸 것
FS={};[FS.setdefault(q[0],[]).append(q[1:]) for q in SP if q[0]!='ab']
def fc(k,p):return min(FS[k],key=lambda q:np.hypot(*(q[0].p(q[0].L/2,0,0)[:2]-np.array(p)))-q[0].L*.2)
gz=lambda F,u=None:float(Fz(*F.p(F.L/2 if u is None else u,.5,0)[:2]))
# ---------- 2025년 사진의 새 건물(점군과 PLATEAU에는 빈터): 자리는 확인, 높이와 칸 나누기는 추정
WBP=orient(Polygon([(33.,364.3),(40.4,382.8),(38.9,385.6),(12.4,393.),(8.6,374.4)]));gw=float(Fz(40.,384.));H1=gw+8.2;H2=gw+38.;ROOM=WBP.intersection(box(31.,376.2,45,392));obs(WBP.buffer(.05,join_style=2));wr=np.array(WBP.exterior.coords)
prism('zg_roofd',WBP,H2-1.,H2-.9);sheet('zg_cream',ROOM,H1-.05,2.,True,.3);sheet('zg_hall',ROOM,gw+.03,2.4,False,.3)
for a,b in zip(wr,wr[1:]):
    F=Face(a,b);see=F.n[1]>0 or F.n[0]>.5
    F.q('zkb_fpan' if see else 'zkb_fwhi',0,F.L,H1,H2,0.,uv=[(0,0),(F.L/16,0),(F.L/16,-(H2-H1)/16),(0,-(H2-H1)/16)],res=.45);F.box('zg_steel',0,F.L,-.3,.06,H1-.35,H1,'fb')
    k=[u for u in np.linspace(0,F.L,max(2,int(F.L/.5))) if ROOM.buffer(.05).contains(Point(F.p(u,0,0)[:2]))];e0,e1=(k[0],k[-1]) if len(k)>1 else (0,0)
    if e1-e0>1:                                                              # 유리 모퉁이: 돌 받침, 검은 창살
        F.box('zg_slab' if 0 else 'zg_conc',e0,e1,-.35,.0,gw-1.,gw+1.0,'ft',.2,2.);F.q('kglasst',e0,e1,gw+1.,H1-.35,-.1)
        for z in(gw+1.,gw+4.5):F.box('zkb_blk',e0,e1,-.16,-.03,z,z+.10,'flrtb')
        for u in np.linspace(e0+.05,e1-.05,max(2,int(round((e1-e0)/2.6))+1)):F.box('zkb_blk',u-.05,u+.05,-.16,-.03,gw+1.,H1-.35,'flr')
    for u0,u1 in((0,e0),(e1,F.L)) if e1>e0 else ((0,F.L),):
        if u1-u0<1.5:continue
        n=max(1,int(round((u1-u0)/4.8)));w=(u1-u0)/n
        for i in range(n):
            x0,x1=u0+i*w,u0+(i+1)*w;g=gz(F,(x0+x1)/2);[F.box('zg_conc',v0,v1,-.05,.08,g-.8,g+4.75,'flr',.25,2.) for v0,v1 in((x0,x0+.2),(x1-.2,x1))];bay(F,x0+.2,x1-.2,0.,g,g+4.75,('w','s','e')[i%3] if see else 'd',90+i,'s15' if i%2 else 's17')
            F.q('zkb_fgla' if see else 'zg_conc',x0,x1,g+4.75,H1-.35,0.,uvm=9.)
rr=np.array(orient(ROOM).exterior.coords)
for a,b in zip(rr,rr[1:]):
    if not WBP.exterior.buffer(.05).contains(Point((a+b)/2)):side('zg_cream',b,a,gw,H1-.05,.25,2.)
F=Face(wr[0],wr[1]) if 0 else max((Face(a,b) for a,b in zip(wr,wr[1:])),key=lambda q:q.n[0]);F.pan('g4',5.,3.,3.,H1+1.5,o=.25,lit=True);F.pan('g0',5.,4.2,1.96,H1+8.,o=.25)
es0,es1=np.array([37.6,383.6]),np.array([30.8,385.2]);G=Face(es0,es1)                                           # 유리 안의 에스컬레이터
for o in(.0,1.2):
    P4('zg_glassl',[G.p(0,o,gw+.1),G.p(G.L,o,gw+4.2),G.p(G.L,o,gw+5.1),G.p(0,o,gw+1.)],None);P4('zg_glassl',[G.p(0,o,gw+1.),G.p(G.L,o,gw+5.1),G.p(G.L,o,gw+4.2),G.p(0,o,gw+.1)],None);tube('zg_dark',[G.p(-.5,o,gw+.9),G.p(0,o,gw+1.05),G.p(G.L,o,gw+5.15)],.05,8);P4('zg_white',[G.p(0,o,gw+.0),G.p(G.L,o,gw+3.6),G.p(G.L,o,gw+4.25),G.p(0,o,gw+.15)],None);P4('zg_white',[G.p(0,o,gw+.15),G.p(G.L,o,gw+4.25),G.p(G.L,o,gw+3.6),G.p(0,o,gw+.0)],None)
for i in range(22):u=G.L*i/22;z=gw+.1+4.1*i/22;G.box('zg_metal',u,u+G.L/22,.0,1.2,z-.05,z+.12,'ltr')
for p in((36.,380.5),(37.,383.6),(33.,384.5)):LAMPS.append((*p,H1-.3,8));B.lathe('zg_glow',*p,[(.001,H1-.12),(.14,H1-.12),(.16,H1-.06)],12)
# ---------- 큰 회색 건물(891): 파란 처마, 세로 살, 야스쿠니도리 쪽 검은 화면 벽
scr=[]
for F,zt,H in FS['891']:
    g=gz(F);n=max(1,int(round(F.L/5.)));w=F.L/n;S=F.n[1]<-.3 or F.n[0]>.6
    for i in range(n):x0,x1=i*w,(i+1)*w;gi=gz(F,(x0+x1)/2);F.box('zg_steel',x0,x0+.12,-.05,.1,gi-.8,zt,'flr');bay(F,x0+.12,x1,0.,gi,zt+.02,'swes'[i%4],100+i,('s8','s16','s2','s13')[i%4])
    if S and F.L>4:
        F.box('zkb_blue',.1,F.L-.1,.0,2.3,g+3.9,g+4.35,'flrt');F.h('zg_white',.1,F.L-.1,.0,2.3,g+3.9,True,.25);[LAMPS.append((*F.p(u,1.2,0)[:2],g+3.8,3)) for u in np.arange(2.,F.L-1,5.)]
        if F.L>14:F.q('zkb_flou',F.L-9.,F.L,zt,min(H,zt+26.),.10,uvm=6.,res=.45);F.box('zg_steel',F.L-9.05,F.L-9.,0,.1,zt,zt+26.,'l')
    if F.n[1]>.15:
        F.q('zkb_fgla',0,F.L,zt+.0,zt+8.,.06,uvm=12.,res=.45);F.q('zkb_fscr',0,F.L,zt+8.,min(H-1.,zt+27.),.10,uvm=9.,res=.45)
        scr.append(F)
scr.sort(key=lambda F:-F.L);print('화면 벽',[(round(F.L,1),np.round(F.p(F.L/2,0,0)[:2]),np.round(F.n,2)) for F in scr[:6]])
if scr:
    F=scr[0]
    if F.L>8:F.pan('g0',F.L*.62,min(13.,F.L*.6),min(13.,F.L*.6)/ar('g0'),21.,o=.4,lit=True);F.pan('g3',F.L*.62,min(13.,F.L*.6),min(13.,F.L*.6)/ar('g3')*.8,13.6,o=.4,lit=True);F.pan('pc',F.L*.62,min(13.,F.L*.6),1.3,12.1,o=.4,lit=True)
F=Face((31.6,391.6),(34.6,390.8));g=float(Fz(33,390.6));prism('zkb_blk',Polygon([F.p(u,o,0)[:2] for u,o in((0,-.15),(F.L,-.15),(F.L,.15),(0,.15))]).buffer(.0),up(.0),g+2.55);F.pan('dir',F.L/2,2.9,2.17,g+.3,o=.17,lit=True,frame=None);obs(F.poly(0,F.L,-.18,.2))
# ---------- 모퉁이 가게들
for F,zt,H in FS.get('1082',[]):                                             # 흰 창고 모양 모퉁이: 마름모 줄무늬 띠, 작은 창, 검은 처마
    n=max(1,int(round(F.L/3.8)));w=F.L/n
    for i in range(n):F.pan('namako',w*(i+.5),w,1.15,zt-.15,o=.05,frame=None);
    F.box('zkb_blk',0,F.L,0,.12,zt+.98,zt+1.08,'ft');F.box('zkb_blk',-.2,F.L+.2,-.2,.45,H-.45,H-.1,'flrbt')
    if F.L>3:F.box('zg_white',F.L*.5-.75,F.L*.5+.75,0,.22,zt+2.6,zt+4.6,'flrtb');F.box('zg_glass',F.L*.5-.5,F.L*.5+.5,.2,.24,zt+2.85,zt+4.3,'f');[F.box('zkb_blk',F.L*.5+e-.03,F.L*.5+e+.03,.2,.28,zt+2.85,zt+4.3,'flr') for e in(-.3,0,.3)]
    if F.L>5:F.pan('a5',F.L*.22,2.,2.8,zt+2.6,o=.08);F.pan('s5',F.L*.3,2.6,.37,zt+.28,o=.1)
F,zt,H=fc('1082',(69.5,414.));blade(F,F.L-.4,zt+1.6,'v5',.8,3.4,lit=False)
for F,zt,H in FS.get('974',[]):                                              # 베이지 돌 건물: 빨간 게임장 앞면
    if F.L<4:continue
    g=gz(F);Yk=F.p(F.L/2,0,0)[1]>409;L=F.L;F.box('zkb_redp',0,L,.10,.34,zt-1.15,zt+.75,'flrtb');F.pan('game',L/2,min(5.6,L-.6),min(5.6,L-.6)/ar('game'),zt-.9,o=.36,lit=True,frame=None)
    for u in(0.,L-1.0):F.box('zkb_redp',u,u+1.,.10,.30,g-.5,zt-1.15,'flr');F.pan('m3',u+.5,.72,1.02,g+1.2,o=.31,lit=True)
    [F.box('zg_steel',0,L,0,.22,z-.12,z+.10,'ftb') for z in np.arange(zt+3.6,H,3.6)]
    if Yk and F.n[1]>.5:
        q=np.linspace(0,np.pi,15);z0=zt+4.4;P=[F.p(L/2-2.,.30,z0-1.6),*[F.p(L/2-2.*cos(v),.30,z0+2.*sin(v)) for v in q],F.p(L/2+2.,.30,z0-1.6)];A_=[L/2-2.*cos(v) for v in q];[P4('zkb_redp',[F.p(x,.30,z0-1.6),F.p(y_,.30,z0-1.6),F.p(y_,.30,z0+2.*sin(w_)),F.p(x,.30,z0+2.*sin(v))],None) for x,y_,v,w_ in zip(A_,A_[1:],q,q[1:])];tube('zg_white',P,.07,6);F.pan('gate',L/2,2.5,2.5,z0-1.1,o=.33,lit=True,frame=None);[F.box('zkb_redp',0,L,0,.26,z,z+.7,'ftb') for z in(zt+9.4,zt+14.)]
for F,zt,H in FS.get('724',[]):
    g=gz(F);awning(F,0,F.L,zt-1.1,.5,('zkb_redp',),.12);F.box('zkb_redp',0,.22,.1,.2,g-.4,zt-1.,'flr');w=min(F.L-.4,7.);F.pan('drug' if F.n[0]>.3 else 's6',F.L/2,w,w/ar('drug') if F.n[0]>.3 else w/7.05,zt+.5,o=.2,lit=True)
    if F.L>6:F.pan('g4',F.L*.75,3.2,3.2,zt+5.,o=.25,lit=True);F.pan('s15',F.L*.4,min(6.,F.L-.5),.85,zt+9.2,o=.2,lit=True);F.pan('g5',F.L*.35,3.4,3.4,zt+11.,o=.25,lit=True);blade(F,F.L-.6,zt+4.5,'v4',1.,4.4)
for F,zt,H in FS.get('1040',[]):                                             # 파란 신발 가게: 줄무늬 처마, 대매출 띠
    if F.L<3:continue
    awning(F,0,F.L,zt+.55,.9,('zkb_blue','zg_white'),.02);w=min(F.L-.3,6.6);F.pan('sale',F.L/2,w,w/ar('sale'),zt-1.15,o=.3,lit=True);F.pan('shoe',F.L/2,min(F.L-.2,12.),min(F.L-.2,12.)/6,zt+.8,o=.2,lit=True);F.pan('shoe',F.L*.6,min(F.L*.7,8.),min(F.L*.7,8.)/6,zt+5.6,o=.2);F.box('zkb_blue',0,.7,0,.15,zt,H,'flrt');F.box('zkb_blue',F.L-.7,F.L,0,.15,zt,H,'flrt')
    if F.n[0]<-.5:blade(F,.4,zt+1.,'v10',.9,3.8);blade(F,.4,zt+5.,'b8');blade(F,.4,zt+6.5,'b17')
for F,zt,H in FS.get('3063',[]):                                             # 두 층 나지막한 술집: 붉은 등롱 줄
    if F.L<2:continue
    F.box('zkb_redp',0,F.L,0,.10,zt+.3,zt+1.35,'ftb');awning(F,0,F.L,min(H-.2,zt+3.6),1.,('zkb_redp','zg_cream'),.02)
    for z in(zt-.55,min(H-1.1,zt+2.6)):[lantern(F.p(u,.55,0),z) for u in np.arange(.4,F.L-.2,.75)];tube('zg_dark',[F.p(0,.55,z+.56),F.p(F.L,.55,z+.56)],.015,4)
    for i,u in enumerate(np.arange(2.2,F.L-1.5,4.6)):F.pan(('s0','s12','s16')[i%3],u,3.8,.6,zt+.52,o=.14,lit=True)
def rocks(F,z0,z1,seed,st=.32):
    """바위 돋을새김 벽: 격자를 바깥으로 울퉁불퉁하게"""
    g=np.random.default_rng(seed);nu,nv=max(2,int(F.L/st)),max(2,int((z1-z0)/st));p=g.uniform((0,0),(F.L,z1-z0),(int(F.L*(z1-z0)/1.1)+3,2));U,Z=np.meshgrid(np.linspace(0,F.L,nu+1),np.linspace(0,z1-z0,nv+1));d=np.sort(np.hypot(U[...,None]-p[:,0],Z[...,None]-p[:,1]),-1);o=.08+np.clip((d[...,1]-d[...,0])*.75,0,.42);o[:,0]=o[:,-1]=.02;P=np.stack([F.a[0]+F.d[0]*U+F.n[0]*o,F.a[1]+F.d[1]*U+F.n[1]*o,z0+Z],-1);du=np.gradient(P,axis=1);dv=np.gradient(P,axis=0);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=-1,keepdims=True);w=nu+1
    B.addfix('zkb_rock',P.reshape(-1,3),n.reshape(-1,3),np.c_[U.ravel()/6,-Z.ravel()/6],[f for j in range(nv) for i in range(nu) for q in[j*w+i] for f in([q,q+1,q+w+1],[q,q+w+1,q+w])])
for i,(F,zt,H) in enumerate(FS.get('736',[])):
    if F.L<2:continue
    rocks(F,zt+.3,zt+8.2,5+i);F.box('zg_cream',0,F.L,0,.5,zt-.05,zt+.3,'flrtb')
    if F.L>5:F.pan('s1',F.L*.45,min(6.,F.L-1.),.9,zt+1.1,o=.62,lit=True);F.pan('v11',F.L-1.1,1.1,4.7,zt+2.4,o=.62,lit=True);F.pan('g3',F.L*.4,min(8.,F.L-1.),min(8.,F.L-1.)/ar('g3'),zt+9.,o=.3,lit=True)
    upper('736',F,zt+13.,H,.5,1,77+i)
for F,zt,H in FS.get('504',[]):                                              # 둥근 모퉁이의 잡화점: 붉은 처마와 등롱, 분홍 광고, 노란 큰 간판
    g=gz(F);cr=F.p(F.L/2,0,0)[0]<101.5 and F.L<7
    awning(F,0,F.L,zt+.35,1.3,('zkb_redp',),.02,1);[lantern(F.p(u,1.15,0),zt-1.05) for u in np.arange(.4,F.L,.8)]
    F.box('zg_steel',0,F.L,0,.5,zt+4.4,zt+4.9,'ftb')
    if F.L>5:w=min(F.L-.6,11.);F.pan('g2',F.L/2,w,3.3,zt+.75,o=.2,lit=True)
    w=min(F.L*.96,9.);F.pan('yen',F.L/2,w,w/ar('yen') if w>4 else w/ar('yen')*1.25,zt+5.4,o=.35,lit=True)
    if F.L>8:F.pan('s2',F.L*.7,6.,.85,zt+8.6,o=.2,lit=True)
for F,zt,H in FS.get('118',[]):
    if F.L<6:continue
    F.pan('g5',F.L*.24,min(5.,F.L*.4),min(5.,F.L*.4),zt+.5,o=.2,lit=True);F.pan('s9',F.L*.68,F.L*.55,F.L*.55/7.05,zt+.6,o=.2,lit=True);F.pan('s0',F.L*.68,F.L*.55,F.L*.55/7.05,zt+2.4,o=.2,lit=True);upper('118',F,zt+6.,H,.35,1,55)
# ---------- 동쪽 광장 구역에 남는 두 건물의 북쪽 아래: 공사 가림벽과 가게
def backwall(F,g,seed):
    """골목 쪽 건물 뒷벽(추정): 콘크리트 벽, 아래 띠, 철문, 환기구, 실외기, 빗물관"""
    c=np.random.default_rng(seed);L=F.L;F.q('zkb_side',-.03,L+.03,g-.8,g+7.,.03,res=.4,uvm=6.);F.box('zg_finl',-.03,L+.03,.03,.06,g-.8,g+.35,'ft',.4);F.box('zg_finl',-.03,L+.03,.03,.08,g+3.5,g+3.62,'ftb',.4)
    n=max(1,int(L/4.2));w=L/n
    for i in range(n):
        u=(i+.5)*w;k=(i+seed)%3
        if L<2.2:continue
        if k==0:F.box('zg_steel',u-.5,u+.5,.03,.07,g,g+2.12,'flrt',.3);F.q('zg_shut' if seed%2 else 'zg_metal',u-.44,u+.44,g+.02,g+2.06,.085,res=.25,uvm=1.9);F.box('zg_steel',u+.30,u+.36,.09,.14,g+.95,g+1.12,'flrtb');F.box('zg_finl',u-.7,u+.7,.03,.55,g+2.35,g+2.43,'flrtb');F.box('zg_glow',u-.12,u+.12,.03,.14,g+2.2,g+2.3,'flrb')
        elif k==1:
            for j in range(1+int(c.integers(2))):e=u-.5+j*1.05;F.box('zg_white',e-.4,e+.4,.12,.44,g+.12,g+.76,'flrtb',.3);F.q('zkb_flou',e-.33,e+.10,g+.19,g+.69,.446,uvm=1.2);tube('zg_finl',[F.p(e+.36,.2,g+.76),F.p(e+.36,.12,g+1.2),F.p(e+.36,.12,g+3.4)],.03,6)
        else:F.box('zg_steel',u-.45,u+.45,.03,.12,g+2.4,g+2.95,'flrtb');F.q('zkb_flou',u-.4,u+.4,g+2.45,g+2.9,.125,uvm=1.4)
    if L>3:[tube('zg_finl',[F.p(u,.12,g+.02),F.p(u,.12,g+2.4),F.p(u,.12,g+4.6),F.p(u,.12,g+6.95)],.05,8) for u in(.35,L-.35)[:1+int(L>9)]]
for q,(P,hor) in enumerate(((KEEP[0],True),(KEEP[1],False))):
    r=np.array(orient(P).exterior.coords);obs(P.buffer(.15,join_style=2).intersection(box(0,322,200,400)))
    for a,b in zip(r,r[1:]):
        F=Face(a,b);c=F.p(F.L/2,.8,0)[:2];g=gz(F);see=WALK.buffer(2.).contains(Point(c))
        if max(a[1],b[1])<330 or F.L<1:continue
        if hor or not see:
            if see or hor:F.q('zkb_fhor' if see else 'zkb_side',-.03,F.L+.03,g-.8,g+6.4,.03,res=.3 if see else .4,uv=[(0,0),(F.L/8,0),(F.L/8,-.95),(0,-.95)])
            else:backwall(F,g,q*100+int(abs(a[0])*7))
            if see:F.box('zg_metal',0,F.L,.0,.08,g+6.4,g+6.5,'ft');F.pan('map',F.L*.3,1.,.76,g+1.1,o=.05)
        else:
            n=max(1,int(round(F.L/4.6)));w=F.L/n
            for i in range(n):gi=gz(F,(i+.5)*w);F.box('zg_tilef',i*w,i*w+.2,-.05,.1,gi-.6,gi+6.,'flr',.25,1.2);bay(F,i*w+.2,(i+1)*w,0.,gi,gi+4.6,'sred'[(i+q)%4],130+i);F.q('zg_tilef',i*w,(i+1)*w,gi+4.6,g+7.,0.,res=.25,uvm=1.2)
# ---------- 빈터의 초록 울타리
lr=np.array(orient(lot).exterior.coords) if lot.geom_type=='Polygon' else np.array(orient(max(polys(lot),key=lambda p:p.area)).exterior.coords)
for a,b in zip(lr,lr[1:]):
    if not ped.difference(lot).buffer(.15).contains(Point((a+b)/2)) or np.hypot(*(b-a))<.8:continue
    for p,q in seg(a,b,1.8):
        f=lambda t,e:(*(p+(q-p)*t),float(Fz(*(p+(q-p)*t)))+e);tube('zkb_grn',[f(.02,.05),f(.02,1.1),f(.98,1.1),f(.98,.05),f(.02,.05)],.022,5);[tube('zkb_grn',[f(t,.05),f(t,1.1)],.008,4) for t in np.linspace(.1,.9,8)];[tube('zkb_grn',[f(.02,e),f(.98,e)],.008,4) for e in(.3,.55,.8)]
    obs(path([a,b],.12))
for i in range(0,len(lr)-1):
    c=(lr[i]+lr[i+1])/2;v=lr[i+1]-lr[i];n=np.array([v[1],-v[0]])/max(np.hypot(*v),1e-6);p=c+n*.4
    if np.hypot(*v)>2.5 and ped.difference(lot.buffer(.2)).contains(Point(p)):PP.place(B,'cone',*p,0,float(Fz(*p)),True);obs(Point(p).buffer(.25,quad_segs=2))
# ---------- 이치반가이 붉은 아치(지어낸 단순한 모양)
ac=np.array([41.9,478.2]);ad=np.array([.297,.955]);an=np.array([ad[1],-ad[0]]);ga=float(Fz(*ac));aw=4.55
for s in(-1,1):
    for e in(-.28,.28):p=ac+an*s*aw+ad*e;tube('zkb_redp',[(*p,ga-.3),(*p,ga+4.4),(*p,ga+8.6)],.09,10)
    [tube('zkb_redp',[(*(ac+an*s*aw-ad*.28*(-1)**j),ga+.6+j*.8),(*(ac+an*s*aw+ad*.28*(-1)**j),ga+1.4+j*.8)],.04,6) for j in range(9)];q=Polygon([ac+an*s*aw+an*u+ad*v for u,v in((-.24,-.42),(.24,-.42),(.24,.42),(-.24,.42))]);prism('zg_granite',q,up(-.1),up(.55),None,.15);obs(q.buffer(.04))
for e in(-.28,.28):
    pt=lambda t,z:(*(ac+an*aw*t+ad*e),ga+z);top=lambda t:9.5-1.3*t*t;K=np.linspace(-1,1,19);tube('zkb_redp',[pt(t,top(t)) for t in K],.08,8);tube('zkb_redp',[pt(t,6.1) for t in(-1,-.33,.33,1)],.08,8);[tube('zkb_redp',[pt(t,6.1),pt(t,top(t))],.03,5) for t in K[1:-1:2]]
    S=1 if e<0 else -1;F=Face((ac-an*aw*.94*S+ad*(e-.09*S))[:2],(ac+an*aw*.94*S+ad*(e-.09*S))[:2]);F=F if F.n@ad*S<0 else Face(F.b,F.a);F.box('zkb_redp',0,F.L,-.06,0,ga+6.3,ga+7.75,'ftblr');F.pan('arch',F.L/2,F.L-.1,1.33,ga+6.36,o=.01,lit=True,frame=None)
    for t in np.linspace(-.96,.96,27):c=ac+an*aw*t+ad*(e-.1*S);B.lathe('zkb_warm',*c,[(.001,ga+top(t)-.06),(.05,ga+top(t)),(.001,ga+top(t)+.06)],6)
# ---------- 가로수와 거리 가구
for i,(x,y,h) in enumerate(((25.4,334.6,9.),(29.4,343.4,8.),(38.6,361.6,9.5),(42.4,374.4,9.),(51.,388.8,10.),(53.8,398.2,9.),(58.2,406.4,10.),(63.8,418.2,10.5))):bare_tree(x,y,h,31+i)
for x,y in((33.6,346.4),(45.4,369.4),(48.8,383.6),(60.8,411.4),(56.,393.8)):lamp_black(x,y,1.98)
for x,y in((66.2,416.6),(63.6,411.),(41.2,369.8),(36.4,355.2),(49.8,379.6),(55.,391.2),(20.6,330.4),(28.4,327.2),(24.6,328.8)):post(x,y,.22,1.0)
for x,y,a in((82.2,384.2,1.98),(90.2,402.4,1.98),(65.4,379.4,-.26),(94.,372.4,-.26)):lamp_black(x,y,a,4.6)
cl=LineString(CC)
def cp(s,o):p=np.array(cl.interpolate(s).coords[0]);q=np.array(cl.interpolate(s+.5).coords[0]);d=(q-p)/np.hypot(*(q-p));return p+np.array([d[1],-d[0]])*o,d
for s in np.arange(9.,78,3.4):
    for o in(-3.95,3.95):p,d=cp(s,o);bollard(*p) if crd.buffer(-.5).contains(Point(p)) else None
for i,s in enumerate(np.arange(12.,76,10.5)):p,d=cp(s,5.1*(1 if i%2 else -1));conifer(*p,3.6+.5*(i%3),i)
for i,s in enumerate((22.,43.,64.)):
    for o in(-5.2,5.2):p,d=cp(s+(3 if o>0 else 0),o);lamp_black(*p,float(np.arctan2(d[1],d[0]))+1.57,5.2)
for p,a in((cp(8.2,4.7)[0],-1.6),(cp(9.4,-5.0)[0],-1.6)):                               # 어귀의 검은 기둥 표지
    z=float(Fz(*p));q=Point(p).buffer(.36,quad_segs=1).minimum_rotated_rectangle;q=Polygon([p+np.array(v) for v in((-.3,-.18),(.3,-.18),(.3,.18),(-.3,.18))]);prism('zkb_blk',q,up(-.1),z+5.4);F=Face(p+(-.3,-.18),p+(.3,-.18));F.pan('road',.3,.5,2.9,z+2.1,o=.01,frame=None);F.pan('map',.3,.5,.38,z+1.2,o=.01,frame=None);G=Face(p+(.3,.18),p+(-.3,.18));G.pan('road',.3,.5,2.9,z+2.1,o=.01,frame=None);obs(q.buffer(.05))
# ---------- 야스쿠니도리: 가운데 화단, 난간, 신호등, 가로등, 차
for m,(M,u0,u1) in enumerate(((yb(-125,-57.5,M0,M1),-122,-59),(yb(-22,60,M0,M1),-20,58))):
    M=M.intersection(GBX.buffer(-.1));prism('zkb_wb',M,up(-.1),up(.30),'zg_kerb',.25,1.6);prism('zg_leaf',M.buffer(-.45,join_style=2),up(.2),up(.95),'zg_leaf2')
    for i,u in enumerate(np.arange(u0,u1,1.15)):
        x,y=Y(u,(M0+M1)/2+rg.uniform(-.35,.35))
        if M.contains(Point(x,y)):blob('zg_leaf2' if i%3 else 'zg_leaf',(x,y,float(Fz(x,y))+.85),.8*rg.uniform(.85,1.15),.62,900+m*100+i,.18)
    e=[Y(u0+1 if m else u1+.9,(M0+M1)/2-.9),Y(u0+1 if m else u1+.9,(M0+M1)/2+.9)];e=[Y(-22.3,M0+.3),Y(-22.3,M1-.3)] if m else [Y(-57.2,M0+.3),Y(-57.2,M1-.3)];railing(e,.8,1.2,2,'zg_metal');F=Face(*e);F=F if (F.n@YD>0)==(m==0) else Face(F.b,F.a);F.pan('ban',F.L/2,2.,.72,float(Fz(*e[0]))+.2,o=.05)
for i,u in enumerate((-8.,14.,36.)):x,y=Y(u,(M0+M1)/2);tree(x,y,float(Fz(x,y)),8.5-i*.5,2.6,40+i,('zkb_ginkgo','zkb_ginkgo'))
guard([Y(-110,V2+.4),Y(-86.,V2+.4)]);guard([Y(-76.6,V2+.4),Y(-66,V2+.4)]);guard([Y(-20.,V2+.4),Y(13,V2+.4)]);guard([Y(-105,V1-.4),Y(-68,V1-.4)]);guard([Y(-19.5,V1-.4),Y(14,V1-.4)])
for u,v,a in((-64.6,V1-.9,YA+1.57),(-25.,V1-.9,YA+1.57),(-57.5,V2+.9,YA-1.57),(-22.5,V2+.9,YA-1.57)):signal(*Y(u,v),a,4.4)
for u,v,a in((-100,V1-1.1,YA+1.57),(-72,V1-1.1,YA+1.57),(-14,V1-1.1,YA+1.57),(10,V1-1.1,YA+1.57),(-104,V2+1.1,YA-1.57),(-66,V2+1.1,YA-1.57),(-18,V2+1.1,YA-1.57),(8,V2+1.1,YA-1.57)):lamp_road(*Y(u,v),a)
for i in range(13):x,y=Y(-68.6+i*.62-.0,V2+1.55);bike(x,y,YA+1.57+rg.uniform(-.12,.12),('zkb_blk','zg_navy','zg_steel','zkb_redp')[i%4])
obs(yb(-69.2,-60.6,V2+.5,V2+2.5))
CARS=((-66,V1+2.4,0,'taxi_black'),(-76,V1+5.8,0,'van_white'),(-92,V1+2.4,0,'taxi_yellow'),(-64,M1+2.4,180,'van_white'),(-73,M1+6.4,180,'taxi_black'),(-88,M1+9.8,180,'taxi_green'),(-16,M1+2.6,180,'taxi_black'),(-9,M1+6.2,180,'van_white'),(-2,M1+2.6,180,'taxi_black'),(12,M1+9.8,180,'van_white'),(-12,V1+9.6,0,'taxi_green'),(2,V1+6.2,0,'taxi_black'),(16,V1+2.6,0,'van_white'),(34,V1+6.2,0,'taxi_yellow'),(26,M1+6.,180,'taxi_black'),(-112,M1+4,180,'taxi_black'),(-118,V1+5.8,0,'van_white'))
for u,v,a,k in CARS:x,y=Y(u,v);PP.place(B,k,x,y,a+float(np.degrees(YA)),float(Fz(x,y)),False)
truck(*Y(4,M1+9.8),YA+np.pi,5.4,1.95,3.1);truck(*Y(-103,V1+2.6),YA,5.0,1.95,3.0)
def parked(s,o,k,rev=False):
    p,d=cp(s,o);a=float(np.arctan2(d[1],d[0]))+(np.pi if rev else 0)
    if k=='truck':truck(*p,a,5.2,1.95,3.0)
    else:PP.place(B,k,*p,float(np.degrees(a)),float(Fz(*p)),False);obs(path([p-d*2.4,p+d*2.4],1.95))
parked(50.,-1.9,'truck');parked(58.,-1.9,'van_white');parked(66.,1.9,'truck',True)
q=np.array([48.4,506.]);PP.place(B,'van_white',*q,74.,float(Fz(*q)),False);obs(path([q-np.array([.27,.96])*2.4,q+np.array([.27,.96])*2.4],1.95))
for x,y,a in((66.6,421.4,.4),(56.6,424.2,.2)):PP.place(B,'cone_bar',x,y,float(np.degrees(a)),float(Fz(x,y)),True);obs(Point(x,y).buffer(.95))
for u,v,k,a in((-58.5,V1-1.,'one',YA),(-20.4,V1-1.,'park',YA+3.14),(-88.,V2+1.,'one',YA)):pole_sign(*Y(u,v),k,.6,.6,2.3,a)
x,y=Y(-60.,V2+5.6);PP.place(B,'map_board',x,y,PP.facing(*-YN),float(Fz(x,y)),True);obs(Point(x,y).buffer(.75))
# 가게 앞 세움 간판: 다니는 길 가장자리에만
na=0
for q in SP:
    if q[0]=='ab' and WALK.buffer(-.3).contains(Point(q[1][:2])) and not any(o.distance(Point(q[1][:2]))<.34 for o in OBS if o.area<40):aboard(*q[1][:2],float(np.arctan2(q[2].d[1],q[2].d[0])),('m0','m1','m2','m3','a3','a2')[na%6]);na+=1
print('세움 간판',na)
# ---------- 서쪽 철길 둑과 야스쿠니도리 위의 다리(가장자리와 높이는 점군, 모양은 단순하게. 배경)
RE=[(-6.,292.),(-8.,305.),(-12.,320.),(-20.,342.),(-27.,368.),(-33.,390.),(-38.,410.),(-40.,424.)];RN=[(-46.,476.),(-54.,508.),(-62.,545.)];RT=5.2
def bank(E,y0,y1):
    q=Polygon([(-75,y0),*E,(-75,y1)]);ring('zg_conc',q,-3.,RT,uvm=3.);sheet('zkb_earth',q,RT-.02,6.);P_=[np.array(v) for v in E]
    for a,b in zip(P_,P_[1:]):F=Face(b,a);F=F if F.n[0]>0 else Face(a,b);F.box('zg_conc',0,F.L,-.3,.06,RT-.02,RT+.35,'fkt',None,3.);[tube('zg_metal',[F.p(u,-.1,RT+.3),F.p(u,-.1,RT+1.6)],.03,5) for u in np.arange(.5,F.L,2.5)];[tube('zg_metal',[F.p(0,-.1,RT+e),F.p(F.L,-.1,RT+e)],.02,4) for e in(.8,1.2,1.58)]
bank(RE,292.,424.);bank(RN,476.,545.);br=Polygon([(-75,424),(-40,424),(-46,476),(-75,476)]);prism('zg_nb' if 0 else 'zg_finl',br,3.6,RT+.9,'zg_roofd',None,3.,'zg_roofd')
for t in(.36,.64):c=np.array([-40-6*t,424+52*t]);prism('zg_conc',box(-75,c[1]-.9,c[0]-1.,c[1]+.9),-3.,3.7,None,None,3.)
for y in np.arange(300,424,31):x=np.interp(y,[v[1] for v in RE],[v[0] for v in RE])-5;bar('zg_metal',(x,y,RT),(x,y,RT+7.4),.13,8);bar('zg_metal',(x-16,y,RT),(x-16,y,RT+7.4),.13,8);bar('zg_metal',(x-16,y,RT+6.6),(x,y,RT+6.6),.10,6)
F=Face((-6.,292.),(14.,292.));F=F if F.n[1]>0 else Face(F.b,F.a);F.q('zkb_fhor',0,F.L,3.,7.4,0.,uv=[(0,0),(F.L/8,0),(F.L/8,-.95),(0,-.95)])
# 큰길을 마주 보는 옛 방송 건물 아래층(위층은 동쪽 광장 구역에 있음)
F=Face((41.,327.3),(61.4,322.));n=4;w=F.L/n
for i in range(n):
    g=float(Fz(*F.p((i+.5)*w,.5,0)[:2]));F.box('zg_tilef',i*w,i*w+.25,.02,.2,g-.6,g+4.9,'flr',.25,1.2)
    F.q('zg_white',i*w+.25,(i+1)*w,g-.4,g+4.7,.05,res=.25,uvm=1.8);F.box('zg_steel',i*w+.5,(i+1)*w-.25,.05,.10,g,g+2.9,'flrt');F.q('zg_glass' if i in(1,2) else 'zg_shut',i*w+.6,(i+1)*w-.35,g+.05,g+2.8,.12,uvm=1.9);F.pan(('s17','s15','s5','s6')[i],(i+.5)*w+.1,min(w-.8,4.2),.6,g+3.35,o=.14,lit=True);F.box('zg_finl',i*w,(i+1)*w,.0,.35,g+4.7,g+4.95,'ftb')
