# 큰길의 건물, 가게, 가로등, 나무, 차, 표지. zone.py에서 exec로 읽는다. 가게 이름과 광고는 모두 지어낸 것
FT=dict(pan=(16,16),lou=(6,6),gla=(16.2,27.2),glb=(14.4,23.8),whi=(20,23.8),bei=(18,22),brn=(15,20.4),gry=(12,17),drk=(12,20.4),crm=(13,20.4),old=(11,14),rib=(12,20.4),pnk=(24,23.8),rok=(9,9),hor=(8,3),scr=(9,9),plain=(6,6),pal=(20,14.4));FM_=lambda t:'zog_pal' if t=='pal' else 'zkb_f'+t
ST=('whi','gry','crm','drk','brn','bei','gry','whi','gla','glb','pnk')
CF={'904':('gla','sssr',0,0),'3286':('whi','swrs',.55,2),'2756':('gry','ps',0,0),'420':('drk','rs',.4,1),'1867':('glb','ses',.12,1),'3109':('gry','rsr',.4,1),'192':('bei','rsd',.35,1),'819':('gry','sd',.3,1),'1716':('old','d',0,0),'3524':('old','d',0,0),'902':('old','d',0,0),'3226':('old','rd',.2,0),'908':('brn','ses',0,0),'2742':('gla','esws',0,0),'2085':('whi','srds',.35,1),'1260':('bei','rsd',.45,1),'1632':('pal','',0,0),'510':('pan','',0,0)}
WALK=unary_union([BLOCK,WB.intersection(box(-187,340,-120,434)),SWB.intersection(box(-160,302,-125,360)),LANE.intersection(box(-160,330,-130,360)),EB,CSB,TB,NWS,NES]).intersection(GBX);SEE=WALK.buffer(4.5);STREETS=WALK.buffer(2.);FACES={}
HF={}
for b in BG:
    k=b['id'];i=int(k)
    if k in MASS or k=='1805':continue
    A_=np.concatenate([np.array(R[0]) for t,R in b['P']]);foot=FOOT[k];g0=float(Fz(*foot.centroid.coords[0]));HF[k]=A_[:,2].max()
    if foot.within(banks.buffer(3)) or foot.area<9:continue                         # 둑 위의 작은 창고들은 뺌
    near=k!='1632' and foot.intersects(SEE) and A_[:,2].max()>g0+5.5;t_=CF[k][0] if k in CF else ST[i%len(ST)];m=FM_(t_);um,vm=FT[t_];zmin=z00=min(A_[:,2].min(),g0)-1.
    if near:zmin=z00=g0+4.6;obs(foot.buffer(.18,join_style=2))
    if k=='1632':zmin=z00=9.6
    for t,R in b['P']:
        if t=='W':
            wallpoly(m,R,zmin,um,vm,z00,st=4. if near or k=='1632' else 9.);r=np.array(R[0]);n=np.zeros(3)
            for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
            if near and np.linalg.norm(n)>2 and abs(n[2])<.2*np.linalg.norm(n) and r[:,2].min()<g0+3.:
                n/=np.linalg.norm(n);d=np.array([-n[1],n[0]]);s=r[:,:2]@d;p,q=r[s.argmin(),:2],r[s.argmax(),:2];FACES.setdefault(k,[]).append((p,q,zmin,r[:,2].max(),Polygon(np.c_[(r[:,:2]-p)@((q-p)/np.hypot(*(q-p))),r[:,2]]).buffer(0)))
        else:roofpoly('zg_roofd' if i%3 else 'zg_conc',R,zmin)
def front(F,zt,kinds,seed,mt=None,wid=4.6):
    n=max(1,int(round(F.L/wid)));w=F.L/n;global cnt
    for i in range(n):
        u0,u1=i*w,(i+1)*w;gi=float(Fz(*F.p((u0+u1)/2,.6,0)[:2]));[F.box(mt or ('zg_tilef','zg_granite','zg_white','zkb_blk')[seed%4],x0,x1,-.05,.10,gi-.6,zt,'flr',.25,1.2) for x0,x1 in((u0,u0+.18),(u1-.18,u1))];bay(F,u0+.18,u1-.18,.0,gi,zt+.02,kinds[(i+seed)%len(kinds)] if kinds else 'd',cnt+seed%7);cnt+=1
for k,L in FACES.items():
    cf=CF.get(k,(None,'rsdsr',.35,1))
    for j,(a,b,zt,H,WP) in enumerate(L):
        F=Face(a,b);F.W=WP;c=F.p(F.L/2,1.,0)[:2];see=STREETS.contains(Point(c));g=float(Fz(*c))
        if F.L<1.9 or not see:F.q('zg_tilef' if see else 'zkb_side',0,F.L,g-1.,zt+.02,0.,res=.3,uvm=1.2 if see else 6.);continue
        if k=='2756':                                                          # 회색 돌벽: 띠와 문 하나
            F.q('zkb_rock' if 0 else 'zg_slab',0,F.L,g-1.2,zt+.02,0.,res=.35,uvm=2.4);[F.box('zg_kerb',0,F.L,0,.06,g+z,g+z+.16,'ftb') for z in(1.6,3.6)]
            if F.n[0]>.5:front(F,zt+.02,'se',11,'zg_granite',6.)
            continue
        front(F,zt+.02,cf[1] or 'd',int(k)%50+j)
        if k=='904':                                                            # 붉은 차양을 두른 모퉁이 약국
            F.box('zg_red',-.05,F.L+.05,.0,1.1,g+3.2,g+4.3,'flrtb',.3);F.pan('drugw',F.L/2,min(F.L-.3,7.),min(F.L-.3,7.)*.122,g+3.32,o=1.12,lit=True,frame=None)
        upper(k,F,zt,H,cf[2],cf[3],int(k)*3+j)
OVL=[]
for a0,a1,b0,b1,z in json.load(open(ZDIR+'/side.json')):                          # 가부키초 구역 건물의 서쪽 앞면
    F=Face((a0,a1),(b0,b1));c=F.p(F.L/2,1.2,0)[:2]
    if not MINE.contains(Point(c)) or not STREETS.contains(Point(c)):continue
    OVL.append([a0,a1,b0,b1]);g=float(Fz(*c));big=c[1]>401.5
    if F.L<1.6:F.q('zg_tilef',0,F.L,g-1.,z+.02,0.,res=.3,uvm=1.2);continue
    front(F,z+.02,'eswe' if big else 'rsds',int(abs(a1))%50,'zg_steel' if big else None,3.2 if big else 4.2)
json.dump(OVL,open(ZDIR+'/overlay.json','w'))                                    # open_ogado.py가 같은 자리의 옛 벽을 뺄 때 씀
# 가부키초 구역에 남는 배경 건물 둘(1055, 2139): 1층이 없이 창이 땅에 잘려 있어, 길 쪽 벽에 얇은 1층 앞면을 덧붙임(추정. 위 끝은 창 사이의 층 높이에 맞춤)
for k,top,mt in(('1055',6.7,'zg_granite'),('2139',7.75,'zg_slab')):
    c_=np.array(orient(polys(KEEPK[k].buffer(-.01).simplify(.1))[0]).exterior.coords)
    for j,(a,b) in enumerate(zip(c_,c_[1:])):
        F=Face(a,b);c=F.p(F.L/2,1.2,0)[:2]
        if F.L<1.2 or not STREETS.buffer(1.5).contains(Point(c)) or any(KEEPK[q].contains(Point(c)) for q in KEEPK):continue
        n=max(1,int(round(F.L/4.2)));w=F.L/n;z1=top;zs=min(z1-1.15,float(Fz(*c))+3.3);F.box(mt,0,F.L,-.05,.22,zs,z1,'flrtb',.3,2.4);print('1층 앞면',k,F.a.round(1),F.b.round(1),round(z1,2))
        for i in range(n):
            u0,u1=i*w,(i+1)*w;m=(u0+u1)/2;g=float(Fz(*F.p(m,.6,0)[:2]));[F.box(mt,x0,x1,-.05,.18,g-.8,zs,'flr',.25,2.4) for x0,x1 in((u0,u0+.3),(u1-.3,u1))];F.box(mt,u0+.3,u1-.3,-.05,.15,g-.8,g+.45,'ft',.25,2.4)
            if w>2.2 and (i+j)%3!=2:
                F.pan('win%d'%((i+j)%2),m,w-.6,zs-g-.45,g+.45,o=.05,lit=True,frame=None);F.q('kglasst',u0+.3,u1-.3,g+.45,zs,.11);[F.box('zg_metal',v-.03,v+.03,.05,.14,g+.45,zs,'flr') for v in np.linspace(u0+.33,u1-.33,3)]
                key=S_[(i*5+j*3+int(k))%18];q=min(w-.5,4.6);F.pan(key,m,q,q/7.05,zs+.10+(.9-q/7.05)/2,o=.24,lit=True,frame=None)
            else:F.q('zg_shut',u0+.3,u1-.3,g+.4,zs,.08,res=.3,uvm=1.9)
# 1280번 건물(서쪽 광장 구역에 남는 큰 백화점 별관)의 아랫부분: 북쪽과 동쪽 앞면을 덧붙임
hc=np.array(orient(polys(HALC.simplify(.2))[0]).exterior.coords)
for a,b in zip(hc,hc[1:]):
    F=Face(a,b);c=F.p(F.L/2,1.,0)[:2]
    if F.L<3 or c[1]<303 and F.n[1]<.3 or F.n[0]<-.3:continue
    n=max(1,int(round(F.L/6.)));w=F.L/n
    for i in range(n):
        u0,u1=i*w,(i+1)*w;p=F.p((u0+u1)/2,.6,0)[:2]
        if p[1]<302.3 or p[0]<-176:continue
        g=float(Fz(*p));E_=F.n[0]>.5;F.box('zg_white',u0,u1,-.05,.14,g+4.4,g+7.6,'flrtb',.4,1.8);F.box('zg_kerb',u0,u1,-.05,.16,g-.8,g+.5,'flrt',.3,2.4)
        if E_:F.box('zg_white',u0,u0+.4,-.05,.15,g+.5,g+4.4,'flr',.3,1.8);F.q('win1' if 0 else 'zg_cream',u0+.4,u1,g+.5,g+4.4,.035,res=.4);F.pan('win%d'%(i%2),(u0+u1)/2+.2,w-.5,3.,g+.7,o=.05,lit=True,frame=None);F.q('kglasst',u0+.4,u1,g+.5,g+4.4,.10);[F.box('zg_metal',v-.03,v+.03,.04,.13,g+.5,g+4.4,'flr') for v in np.linspace(u0+.5,u1-.05,4)]
        else:F.q('zg_white',u0,u1,g+.5,g+4.4,.05,res=.4,uvm=1.8);F.box('zg_steel',u0+.02,u0+.05,.04,.07,g+.5,g+7.6,'f')
    if F.L>20:F.pan('hal',F.L*.5 if F.n[0]>.5 else 6.,8.,1.42,float(Fz(*c))+5.2,o=.18,lit=True,frame=None)
# ---------- 서쪽의 높은 상가(1632)와 흰 가림벽, 지하철 출구 문
pc=np.array(orient(PAL).exterior.coords)
for a,b in zip(pc,pc[1:]):
    F=Face(a,b);W_=F.n[0]<-.8;N_=F.n[1]>.8;S_s=F.n[1]<-.8;g=lambda u:float(Fz(*F.p(u,.6,0)[:2]));zt=9.6
    if S_s:F.q('zg_white',0,F.L,3.,zt,0.,res=.5,uvm=1.8);continue
    if W_:
        pr=lambda q:float((np.array(q)-F.a)@F.d);d0,d1=sorted((pr(DEX['D1'][0]),pr(DEX['D1'][1])));D1F=[F.p(d0,0,0)[:2],F.p(d1,0,0)[:2]];print('D1 앞면',np.round(D1F,2).tolist())
        cu=[0,*np.linspace(0,d0-.25,3)[1:],d1+.25,*np.linspace(d1+.25,F.L,5)[1:]]
        for i,(u0,u1) in enumerate(zip(cu,cu[1:])):
            m=(u0+u1)/2;gi=g(m)
            if abs(m-(d0+d1)/2)<.3:
                gi=min(g(d0),g(d1));F.q('zg_white',u0,u1,gi+2.62,zt,0.,res=.4,uvm=1.8);[F.box('zg_steel',x,x+.25,-.3,.06,gi-.6,gi+2.62,'flr',.25) for x in(u0,u1-.25)];F.h('zg_white',d0,d1,-.3,.0,gi+2.62,True);F.box('zg_steel',u0,u1,0,.8,gi+2.75,gi+2.9,'flrtb',.3)
                F.q('zog_lid3',d0,d1,gi-.3,gi+2.62,-.02,res=.3,uvm=1.9)                       # 닫아 둔 문(출구 구역이 합쳐지면 뺌)
                continue
            F.box('zg_white',u0,u0+.5,-.05,.1,gi-.6,gi+4.4,'flr',.3,1.8);F.q('zg_cream',u0+.5,u1,gi-.2,gi+4.3,-1.,res=.35);F.h('zg_hall',u0+.5,u1,-1.,0,gi+.02,res=.3,uvm=2.4);F.h('zg_white',u0+.5,u1,-1.,0,gi+4.3,True,.3);F.pan('win%d'%(i%2),(u0+u1)/2+.25,u1-u0-.9,3.4,gi+.3,o=-.97,frame=None);F.q('kglasst',u0+.5,u1,gi+.02,gi+4.3,-.03);[F.box('zg_metal',v-.03,v+.03,-.08,.0,gi,gi+4.3,'flr') for v in np.linspace(u0+.55,u1-.03,4)];F.box('zg_glow',u0+.9,u1-.4,-.6,-.45,gi+4.25,gi+4.29,'b');LAMPS.append((*F.p((u0+u1)/2,-.5,0)[:2],gi+4.1,8));F.q('zg_white',u0,u1,gi+4.4,zt,0.,res=.4,uvm=1.8);F.box('zg_steel',u0,u1,0,.05,gi+4.35,gi+4.5,'ftb')
        F.pan('min',F.L-3.4,2.2,2.2,7.0,o=.14,lit=True);F.pan('min',4.,2.4,2.4,6.6,o=.14,lit=True)
    else:                                                                       # 흰 가림벽과 포스터
        n=max(1,int(F.L/6));w=F.L/n
        for i in range(n):gi=g((i+.5)*w);F.q('zg_white',i*w,(i+1)*w,gi+.4,zt,0.,res=.4,uvm=1.8);F.box('zg_red',i*w,(i+1)*w,-.05,.07,gi-.6,gi+.42,'ft',.3);F.box('zg_steel',i*w-.02,i*w+.02,0,.02,gi+.4,zt,'f')
        for j,u in enumerate(np.arange(1.2,F.L-1,1.45)):gi=g(u);F.pan(('a%d'%(j%6),'m%d'%(j%4))[j%2],u,1.15,1.6,gi+1.1,o=.06)
        for u in np.arange(2.,F.L-1,4.4):gi=g(u);F.box('zg_metal',u-.03,u+.03,0,.7,gi+4.6,gi+4.66,'flrtb');F.box('zg_steel',u-.25,u+.25,.6,.85,gi+4.5,gi+4.7,'flrtb')
# D2 출구: 904번 건물 앞에 붙은 작은 상자. 안은 신주쿠니시구치역 구역이 만듦
DB=DP['D2'].buffer(.16,join_style=2);c=np.array(orient(DB).exterior.coords);gd=float(Fz(-148.9,353.7));N2=np.array(DEX['D2'])
E_=[(a,b) for a,b in zip(np.array(orient(DP['D2']).exterior.coords),np.array(orient(DP['D2']).exterior.coords)[1:])]
for a,b in E_:
    F=Face(a,b);op=F.n[1]<-.8
    if op:F.box('zg_steel',-.16,0,-.1,.16,gd-.5,gd+2.62,'flrk',.25);F.box('zg_steel',F.L,F.L+.16,-.1,.16,gd-.5,gd+2.62,'flrk',.25);F.box('zg_steel',-.16,F.L+.16,-.1,.16,gd+2.62,gd+2.95,'flrbk',.25);F.q('zog_lid3',0,F.L,gd-.3,gd+2.62,.05,res=.3,uvm=1.9)
    else:F.box('zg_white',-.16,F.L+.16,0.,.16,gd-.8,gd+2.95,'flrk',.3,1.8)
sheet('zg_steel',DB,gd+2.95,2.);sheet('zg_white',DP['D2'],gd+2.7,2.,True,.3);BIGP.append(DB)
# D3, D4 둘레는 그 구역이 벽과 난간을 세움. 여기서는 걷는 구역에서만 뺌
for k in('D3','D4'):obs(DP[k].buffer(.14,join_style=2))
# ---------- 가로등, 나무, 난간, 신호등, 표지, 차
def gguard(P,h=.85):
    """보도 가장자리의 짙은 초록 난간"""
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),2.):
            f=lambda t,e:(*(p+(q-p)*t),float(Fz(*(p+(q-p)*t)))+e);tube('zog_grn',[f(.03,-.05),f(.03,h-.05),f(.07,h),f(.93,h),f(.97,h-.05),f(.97,-.05)],.028,6);tube('zog_grn',[f(.03,h*.2),f(.97,h*.2)],.02,5);[tube('zog_grn',[f(t,h*.2),f(t,h)],.012,4) for t in np.linspace(.2,.8,5)]
    obs(path(P,.12))
def inset(P,d,t0,t1):
    L=LineString(P);R_=L.parallel_offset(abs(d),'left' if d>0 else 'right');Q=np.array(R_.coords);Q=Q if np.hypot(*(Q[0]-P[0]))<np.hypot(*(Q[-1]-P[0])) else Q[::-1];L=LineString(Q);n=max(1,int((t1-t0)*L.length/6));return [L.interpolate(t0+(t1-t0)*i/n,True).coords[0] for i in range(n+1)]
SG=lambda P,S:1 if S.contains(Point(np.array(P[len(P)//2])*.5+np.array(P[len(P)//2+1])*.5+np.array([-(P[len(P)//2+1][1]-P[len(P)//2][1]),P[len(P)//2+1][0]-P[len(P)//2][0]])*.03)) else -1
XB=unary_union([cz_ for cz_ in(box(-131,421,-117,431),box(-137,340,-104,352),box(-120,424,-103,432),box(-36,402,-9,411))])
for P,S,rs in((CE_[1:5],BLOCK,((0.,.72),)),(CE2,BLOCK,((.07,.60),(.88,.98))),(CW2[3:],WB,((.14,.46),(.62,.72))),(CB_,EB,((.06,.12),(.2,.62))),(CS_,CSB,((.04,.22),(.42,.9)))):
    s=SG(P,S)
    for t0,t1 in rs:
        Q=inset(P,.35*s,t0,t1)
        for a,b in zip(Q,Q[1:]):
            if not LineString([a,b]).intersects(XB) and not LineString([a,b]).intersects(LIDS.buffer(1.2)):gguard([a,b])
for x,y,s in((-110.4,322,1),(-108.8,311.,2)):conifer(x,y,2.6,s)
for x,y,h,s in((-134.4,364.,7.,3),(-134.8,380.,7.4,4),(-137.2,397.,7.,5),(-139.,409.,6.6,6),(-5.6,379,8.,8),(-9.6,396.5,8.4,9),(-10.6,418.,7.6,10),(1.2,352.,7.,11),(-25.6,370.,6.4,12),(-31.6,394.,6.6,13),(-157.,430.6,7.,14),(-181.,431.2,7.2,15)):bare_tree(x,y,h,s,1.)
for x,y,a in((-109.4,314.,3.14),(-119.,404.6,3.2),(-116.8,384.,3.2),(-134.2,372.,0.),(-139.6,417.,.1),(-151.,429.4,1.5),(-19.4,348.,.3),(-29.6,384.,.3),(-9.6,384.,3.3),(-2.4,363.,3.3),(-92.,428.,1.4)):lamp_road(x,y,a,9.8)
for x,y,a in((-108.2,344.4,3.1),(-110.4,333.4,2.8),(-132.2,350.8,.2),(-130.4,339.4,.3),(-117.6,425.2,2.4),(-139.8,424.8,.5),(-34.6,408.9,.1),(-14.6,405.6,3.0),(-12.4,424.,2.4)):signal(x,y,a,4.6)
stairbox((-7.9,427.),(.55,.835),6.,2.5,'zkb_blue')
for x,y,ang,L,m in((-131.8+6,392.,1.45,4.6,'zkb_truck'),(-127.4,360.,1.45,4.4,'zg_navy'),(-153.,455.,3.1,5.2,'zkb_truck'),(-70.,436.4+9,-.12+3.14,4.8,'zg_steel'),(-22.,372.,1.32,4.6,'zkb_truck'),(*T(-139,398.8),-.23+3.14,4.6,'zkb_grn')):truck(x,y,ang,L,1.9,2.6 if m!='zkb_truck' else 2.9,m)
for x,y,k,a in((-90.8,427.4,'dirn',1.5),(-18.4,322.4+18,'dirs',-1.2)):pole_sign(x,y,k,1.2,.6,2.6,a)
for x,y,a,k in((-108.8,358.,3.2,'m0'),(-110.6,372.,3.2,'m1'),(-113.6,397.,3.2,'m2')):aboard(x-.5,y,a,k)
for i in range(16):x,y=-163.+i*.62*1.,427.3+.0*i;bike(x,y,1.45,('zkb_blk','zg_navy','zkb_blue','zg_steel')[i%4])
obs(box(-163.6,426.3,-153,428.3));gguard([(-163.8,428.8),(-153.,428.8)])
pole_sign(-152.4,428.2,'ban2',.4,1.12,.7,1.5)
