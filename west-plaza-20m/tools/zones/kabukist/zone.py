# 신주쿠역 동쪽 출구 북쪽의 보행자 거리, 야스쿠니도리 큰 건널목, 가부키초 입구 (2024~2025년 겨울의 모습, 흐린 낮으로 바꿈)
# 근거: 땅 높이는 도쿄도 점군, 건물 윤곽과 높이는 PLATEAU, 길 선은 OSM, 앞면 모양은 2024~2025년 스트리트뷰를 보고 계산하거나 추정. 자세한 구분은 NOTES.md
from zkb_plan import *
exec(compile(open(ZDIR+'/zkb_kit.py').read(),'zkb_kit','exec'))
rg=np.random.default_rng(21);cos,sin,rad=np.cos,np.sin,np.radians;YA=float(np.arctan2(YD[1],YD[0]))
class GE_:
    """동쪽 광장 구역의 땅(y 322 남쪽의 건널목 줄에만 씀)"""
    def __init__(s):q=np.load(ZDIR+'/ground.npz');s.X,s.Y,s.g=q['ex'],q['ey'],q['eg']
    __call__=Ground.__call__;bi=staticmethod(Ground.bi)
GE=GE_()
# ---------- 땅
floor_col()
GBX=box(*GB);SUBS=[((48.6,467.3),tuple(YD),6.4,3.2,'zkb_blue'),((84.5,421.2),tuple(-YD),6.4,3.2,None),((107.7,450.2),tuple(YD),6.4,3.2,None)]
HOLES=unary_union([stairbox(*q) for q in SUBS])
MED=yb(-125,-57.5,M0,M1).union(yb(-22.,60,M0,M1)).intersection(GBX)
ped=unary_union([MOA,CEN,WAL,SID]).intersection(box(-1,322,113,440)).difference(yb(-200,200,V1,900))
lot=Polygon([(80.2,376.6),(95.8,372.6),(98.6,380.),(94.6,389.),(85.8,390.)]).difference(unary_union([FOOT['3246'],FOOT['1756'],SID.buffer(-1.)]))
road=GBX.difference(unary_union([ped,HOLES]))
ich=ICH.intersection(yb(-200,200,V2,900));crd=CRD.intersection(yb(-200,200,V2,900));lnk=LNK.difference(unary_union([ich,crd]))
ns=yb(-200,200,V2,V3+3).intersection(GBX).difference(unary_union([ich,crd]));ss=yb(-200,200,V0-3,V1).intersection(GBX).difference(ped)
allp=unary_union([ped,ich,crd,lnk,ns,ss]).difference(HOLES)
CC=np.array([(83.6,455.),(93.4,490.4),(102.6,524.),(106.5,538.)]);crw=L_(CC,3.3).intersection(crd);IC=np.array([Y(-83.5,459.),(45.6,489.5),(52.4,515.),(58.,536.)])
patch=[]                                                                     # 아스팔트로 때운 자리(사진에서 본 곳 근처, 모양은 지어냄)
def pat(x,y,a,b,t,s):
    g=np.random.default_rng(s);c,q=cos(t),sin(t);P=[(-a,-b),(-a*.3,-b*1.05),(a*.4,-b*.9),(a,-b),(a*1.04,b*.2),(a*.95,b),(-.1*a,b*1.08),(-a*.98,b*.9)];return Polygon([(x+u*c-v*q+g.uniform(-.12,.12),y+u*q+v*c+g.uniform(-.12,.12)) for u,v in P])
for i,q in enumerate(((37.6,357.8,1.9,1.2,.3),(31.,349.5,2.6,1.9,.35),(28.8,343.2,1.4,2.2,.4),(39.4,352.6,1.3,.8,.35),(33.6,336.5,1.7,1.,.4),(42.,391.4,1.9,1.3,.4),(46.6,373.4,1.6,2.4,.35),(52.5,391.5,2.4,1.5,.4),(63.,408.6,3.2,1.8,.35),(56.6,405.2,3.4,2.3,.38),(60.5,417.,1.4,1.,.3),(59.4,399.6,1.4,2.,.4),(70.2,370.8,2.4,1.2,1.2),(78.,372.6,1.8,1.4,-.2),(88.,369.,2.6,1.1,-.25),(80.6,385.4,1.,3.,-.42),(98.,366.8,2.,1.,-.25),(30.,389.9,4.6,1.7,-.27),(17.,393.6,5.4,1.8,-.27),(86.8,402.,1.2,2.4,-.4))):patch.append(pat(*q,60+i))
patch=unary_union(patch).intersection(ped);kb=lambda P,w=.22:P.difference(P.buffer(-w,join_style=2))
band=unary_union([path([(23.6,322.),(49.2,381.),(69.2,427.)],.42),path([(17.4,322.),(43.4,384.),(63.,429.)],.42)]).intersection(ped).difference(patch)
ground('zkb_herr',ped.difference(unary_union([patch,band,lot,HOLES])),1.92,rot=1.16);ground('zg_kerb',band.difference(unary_union([lot,HOLES])),1.);ground('zg_asph',patch.difference(lot),6.);ground('zg_asphb',lot,6.);road=road.difference(lot)
kr=unary_union([kb(ns),kb(ss)]).difference(unary_union([ped.buffer(.3),ich.buffer(.3),crd.buffer(.3)])).intersection(yb(-200,200,V2,V2+.5).union(yb(-200,200,V1-.5,V1))).difference(HOLES)
ground('zg_kerb',kr,1.);ground('zkb_pave',unary_union([ns,ss]).difference(unary_union([kr,HOLES])),2.4,rot=YA)
ck=crw.buffer(.2,join_style=2).difference(crw).intersection(crd);ground('zkb_slab',crw,4.4,rot=1.31);ground('zg_kerb',ck,1.);ground('zkb_tile',crd.difference(unary_union([crw,ck])),3.,rot=1.31)
ig=L_(IC,3.6).intersection(ich);ik=ig.buffer(.16,join_style=2).difference(ig).intersection(ich);ground('zkb_slab',ig,3.6,rot=1.29);ground('zg_line',ik,1.);ground('zkb_tile',ich.difference(unary_union([ig,ik])),3.,rot=1.29);ground('zg_asph',lnk,6.)
rest=GBX.difference(unary_union([allp,HOLES,lot]));bus=unary_union([yb(-130,-57.,V1,M0),yb(-130,-57.,M1,V2)]).intersection(rest)
ground('zkb_busl',bus,5.);ground('zg_asph',rest.difference(bus),6.)
def far_():
    o=Point(85,440).buffer(300,quad_segs=16).intersection(Point(-150,200).buffer(488,quad_segs=24)).difference(unary_union([GBX,box(-900,-900,900,322),box(113,322,900,380),box(-900,300,-75,1200)]))
    o=o.union(box(-75,302,14,322)).union(box(-12,292,14,302))
    for x0,x1,y0,y1,s in((-12.17,14.,291.83,322,4),(-75,-12.17,299.83,322,12),(-12.17,0,319.83,540,4),(163.83,175.83,379.83,540,4),(-75,-12.17,322,560,12),(175.83,400,322,560,12),(-75,400,535.83,547.83,4),(-75,400,547.83,700,12)):
        p=o.intersection(box(x0,y0,x1,y1));o=o.difference(box(x0,y0,x1,y1))
        for x in np.arange(x0,x1,s):
            for y in np.arange(y0,y1,s):
                q=p.intersection(box(x,y,x+s,y+s))
                if q.area>1e-4:sheet('zkb_busl' if yb(-300,-107,V1+.5,V2-.5).contains(q.centroid) else 'zg_asphb',q,Fz,6.)
far_()
def L1(P,w=.15,m='zg_line',dash=None,on=None):
    P=[np.array(q,float) for q in P];g=path(P,w) if dash is None else unary_union([path([a+(b-a)*u,a+(b-a)*min(1,u+dash[0]/np.hypot(*(b-a)))],w) for a,b in zip(P,P[1:]) for u in np.arange(0,1,dash[1]/np.hypot(*(b-a)))]);ground(m,g.intersection(on or rest),1.,.006,False)
# 큰 건널목: 길과 나란한 줄이 가운데에서 꺾인 모양(105·96번 사진), 두 거리 어귀의 건널목
zeb=[];uc=-40.
for v in np.arange(V1+1.,V2-.6,.95):
    if M0-.3<v<M1+.0 and 0:continue
    for s in(-1,1):a,b=(Y(uc,v),Y(uc+s*13.2,v+3.0));d=np.array(b)-a;zeb.append(Polygon([a,b,tuple(np.array(b)+YN*.48),tuple(np.array(a)+YN*.48)]))
ZEB=unary_union(zeb).intersection(yb(uc-13.2,uc+13.2,V1+.5,V2-.5)).intersection(rest);ground('zg_line',ZEB,1.,.006,False)
for c,L,w,on in((Y(-51.8,V1+2.6),0,0,None),):pass
for u in np.arange(-63.,-54.4,.9):ground('zg_line',yb(u,u+.45,V1+.5,V1+4.6).intersection(rest),1.,.006,False)                      # 보행자 거리 어귀 서쪽
for u in np.arange(-34.6,-24.8,.9):ground('zg_line',yb(u,u+.45,V2-4.8,V2-.5).difference(ZEB.buffer(.3)).intersection(rest),1.,.006,False)
for v0,v1 in((V1,M0),(M1,V2)):
    for k in range(1,4):L1([Y(-130,v0+(v1-v0)*k/4),Y(-58,v0+(v1-v0)*k/4)],.12,dash=(3,8));L1([Y(-20,v0+(v1-v0)*k/4),Y(60,v0+(v1-v0)*k/4)],.12,dash=(3,8))
    for v in(v0+.45,v1-.45):L1([Y(-130,v),Y(-58,v)],.15);L1([Y(-20,v),Y(70,v)],.15)
L1([Y(-57.,V1+.4),Y(-57.,M0)],.45);L1([Y(-23.,M1),Y(-23.,V2-.4)],.45);L1([Y(-21.5,V1+.5),Y(-21.5,V1+3.4)],.45)
for u,v,s in((-14,V1+4.6,1),(-14,V1+7.8,1),(-14,M1+5.,-1),(-66,M1+4.8,-1),(-66,V1+4.6,1),(8,V1+4.6,1),(8,M1+5.,-1)):                      # 화살표
    q=[Y(u,v-.09),Y(u+3.2*s,v-.09),Y(u+3.2*s,v-.36),Y(u+4.8*s,v),Y(u+3.2*s,v+.36),Y(u+3.2*s,v+.09),Y(u,v+.09)];ground('zg_line',Polygon(q).buffer(0).intersection(rest),1.,.006,False)
def tac(P,w=.3,dz=.02):
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),4.):
            d=(q-p)/np.hypot(*(q-p));n=np.array([-d[1],d[0]])*w/2;L=np.hypot(*(q-p));P4('zg_tac',[(*c,float(Fz(*c))+dz) for c in(p-n,p+n,q+n,q-n)][::-1],None,uv=[(0,0),(L/.3,0),(L/.3,1),(0,1)])
tac([Y(-108,427.6),Y(-66,427.6)]);tac([Y(-22,427.2),Y(18,427.2)]);tac([Y(-114,464.6),Y(-88,464.6)]);tac([Y(-68.6,464.6),Y(-60,464.6)]);tac([Y(-24,464.4),Y(-17,464.4)])
for u in(-52,-46,-40,-34):tac([Y(u-2.4,V1-.9),Y(u+2.4,V1-.9)],.6);tac([Y(u-2.4,V2+.9),Y(u+2.4,V2+.9)],.6,.026)
# 동쪽 광장에서 건너오는 건널목(동쪽 광장 구역의 땅 위에 줄만 놓음)
CX0,CX1=np.array([31.6,304.6]),np.array([22.9,325.6]);dx_=(CX1-CX0)/np.hypot(*(CX1-CX0));nx_=np.array([dx_[1],-dx_[0]])
for s in np.arange(.6,21.6,.95):
    c=CX0+dx_*s
    for p,q in seg(c-nx_*3.2,c+nx_*3.2,3.2):
        Q=[p,q,q+dx_*.46,p+dx_*.46]
        if max(v[1] for v in Q)<321.9:V=[(*v,float(GE(*v))+.016) for v in Q];V=V if crs(Q[1]-Q[0],Q[2]-Q[0])>0 else V[::-1];P4('zg_line',V,None)
# ---------- 건물
FT=dict(pan=(16,16),lou=(6,6),gla=(16.2,27.2),glb=(14.4,23.8),whi=(20,23.8),bei=(18,22),brn=(15,20.4),gry=(12,17),drk=(12,20.4),crm=(13,20.4),old=(11,14),rib=(12,20.4),pnk=(24,23.8),rok=(9,9),hor=(8,3),scr=(9,9),plain=(6,6))
ST=('whi','gry','crm','drk','brn','bei','gry','whi','gla','glb','pnk')
# 사진에서 본 것에 맞춘 앞면 종류: 그림, 1층 칸 종류, 층마다 간판(0~1), 세로 간판 줄 수
CF={'891':('pan','swsw',0,0),'2139':('whi','swds',.2,0),'2814':('gry','dsds',.3,1),'516':('gla','rsr',.3,1),'1792':('drk','ds',.4,1),'1345':('gla','es',0,0),'3063':('drk','r',0,0),'19':('crm','rs',.5,1),'1040':('glb','ds',0,0),'3142':('gry','sr',.6,2),'382':('brn','sr',.6,2),'3364':('crm','ds',.6,2),'2863':('drk','rs',.7,2),'3581':('bei','sds',.5,2),
 '2193':('gry','dsr',.4,1),'1536':('drk','srs',.4,1),'2022':('bei','dsd',.5,1),'2322':('crm','ssd',.5,1),'2036':('gry','ds',.4,2),'974':('bei','ddd',.12,0),'1082':('plain','ddd',0,0),'1831':('gry','rsd',.4,2),'724':('gla','dddd',.3,2),'1238':('whi','ds',.4,2),'1756':('old','dr',0,0),'1121':('brn','rd',.2,1),'1284':('old','d',0,0),'1739':('gla','sed',.3,1),'972':('glb','eses',.15,0),'3246':('old','ddp',0,0),'444':('old','d',0,0),
 '788':('whi','sr',.25,2),'1836':('gry','rs',.4,2),'2259':('drk','esr',.2,1),'161':('brn','rrsr',.3,1),'2571':('whi','rs',.6,2),'2533':('brn','rr',.6,2),'3613':('crm','sr',.7,2),'2427':('drk','r',.7,2),'736':('bei','grsr',.25,1),'386':('brn','rs',.5,2),'2862':('gry','rrs',.5,2),'481':('crm','rs',.6,2),'1801':('drk','sr',.6,2),'1100':('gry','rs',.6,2),'2678':('gry','rsr',.5,2),'2011':('brn','rsrs',.45,2),'2394':('glb','rs',.5,2),'2585':('gla','srsr',.4,2),'504':('rib','ggss',.0,0),'118':('gry','csrs',.0,1),'828':('pnk','rsrs',.2,1),'1723':('rib','srs',.4,1),'107':('whi','rsr',.4,2),'1250':('whi','',0,0)}
WALK=unary_union([ped,ich,crd,lnk,yb(-112,16,V2,V3+3),yb(-112,16,V0-3,V1)]).intersection(GBX);SEE=WALK.buffer(4.5);HF={};FACES={};MID=Point(75,440)
for b in BG:
    k=b['id'];i=int(k) if k.isdigit() else 0;A_=np.concatenate([np.array(R[0]) for t,R in b['P']]);foot=FOOT[k];g0=A_[:,2].min();near=foot.intersects(SEE) and A_[:,2].max()>g0+5.5;HF[k]=A_[:,2].max()
    t_=CF[k][0] if k in CF else ST[i%len(ST)];m='zkb_f'+t_;um,vm=FT[t_];zmin=z00=g0-1.
    if near:zmin=z00=g0+4.6;obs(foot.buffer(.18,join_style=2))
    for t,R in b['P']:
        if t=='W':
            wallpoly(m,R,zmin,um,vm,z00,st=4. if near else 9.);r=np.array(R[0]);n=np.zeros(3)
            for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
            if near and np.linalg.norm(n)>2 and abs(n[2])<.2*np.linalg.norm(n) and r[:,2].min()<g0+3.:
                n/=np.linalg.norm(n);d=np.array([-n[1],n[0]]);s=r[:,:2]@d;p,q=r[s.argmin(),:2],r[s.argmax(),:2];FACES.setdefault(k,[]).append((p,q,zmin,r[:,2].max(),Polygon(np.c_[(r[:,:2]-p)@((q-p)/np.hypot(*(q-p))),r[:,2]]).buffer(0)))
        else:roofpoly('zg_roofd' if i%3 else 'zg_conc',R,zmin)
S_=[f's{i}' for i in range(18)];B_=[f'b{i}' for i in range(24)];V_=[f'v{i}' for i in range(12)];ar=lambda k:(AO[k][2]-AO[k][0])*4096/((AO[k][3]-AO[k][1])*2432)
def awning(F,a,b,z,d,mats,o=0.,n=None):
    n=n or max(3,int((b-a)/.3))
    for i in range(n):u0,u1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;m=mats[i%len(mats)];F.q(m,u0,u1,z-d*.45,z,o+d,o,res=None);F.q(m,u0,u1,z-d*.45-.2,z-d*.45,o+d);P4(m,[F.p(u1,o+d-.005,z-d*.45),F.p(u0,o+d-.005,z-d*.45),F.p(u0,o-.005,z-.01),F.p(u1,o-.005,z-.01)],None)
def bay(F,a,b,o,g,zt,t,i,sg=None):
    """가게 한 칸. o는 앞면 자리, t: s 가게, w 진열창, d 셔터, e 유리문, p 벽과 포스터, r 식당, g 물건을 쌓은 가게, c 편의점"""
    m=(a+b)/2;zs=min(g+(2.75 if t=='r' else 3.05),zt-.5);sg=S_[(i*5+3)%18] if sg is None else sg;c=np.random.default_rng(i*7+3)
    def side_(dp,mt):
        for s,v in((1,a),(-1,b)):Q=[F.p(v,o,g),F.p(v,o-dp,g),F.p(v,o-dp,zs),F.p(v,o,zs)];P4(mt,Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],.25,(1.6,1.6))
    if t in 'swec':
        dp=1.1 if t!='e' else .9;F.q('zg_cream',a,b,g,zs,o-dp,res=.25);F.pan('win%d'%(i%2) if t!='c' else 'win1',m,b-a-.1,zs-g-.3,g+.1,o=o-dp+.02,lit=t=='c',frame=None);F.h('zg_hall' if t!='w' else 'zg_cream',a,b,o-dp,o,g+(.35 if t=='w' else .015),res=.2,uvm=2.4);F.h('zg_cream',a,b,o-dp,o,zs,True,res=.25);side_(dp,'zg_cream')
        F.box('zg_glow',a+.3,b-.3,o-dp*.55,o-dp*.45,zs-.05,zs-.01,'b');LAMPS.append((*F.p(m,o-dp*.5,0)[:2],zs-.12,8));gb=g+(.35 if t=='w' else 0)
        if t=='w':F.q('zg_granite',a,b,g-.4,g+.35,o,res=.2,uvm=2.4)
        F.q('kglasst',a,b,gb,zs,o);n=max(2,int((b-a)/1.5));[F.box('zg_metal' if t!='s' or i%3 else 'zkb_blk',v-.03,v+.03,o-.05,o+.03,gb,zs,'flr') for v in np.linspace(a+.03,b-.03,n+1)];F.box('zg_metal',a,b,o-.05,o+.03,zs-.06,zs,'fb')
        for v in np.arange(a+.6,b-.5,.95):h=c.uniform(.5,1.5) if t!='w' else c.uniform(.3,.7);h=min(h,1.0);F.box(('zg_white','zkb_wood','zg_steel','zg_cream','zg_metal','zkb_blk')[c.integers(6)],v-.40,v+.40,o-dp+.05,o-dp+.45,gb+.015,gb+.015+h,'flrt');F.pan('goods',v,.78,.16,gb+.02+h,o=o-dp+.34,frame=None)
    elif t=='r':                                                              # 나무 칸막이 식당: 안은 누런 불빛, 등롱과 차림표
        dp=1.;F.q('zkb_wood',a,b,g,zs,o-dp,res=.25,uvm=1.6);F.h('zg_step',a,b,o-dp,o,g+.015,res=.2,uvm=1.2);F.h('zkb_wood',a,b,o-dp,o,zs,True,res=.25);side_(dp,'zkb_wood');F.box('zkb_warm',a+.4,b-.4,o-dp*.6,o-dp*.4,zs-.06,zs-.01,'b');LAMPS.append((*F.p(m,o-dp*.5,0)[:2],zs-.12,1));k=int(c.integers(2,4));w=(b-a)/k
        F.pan('menu2',m,min(2.2,b-a-.6),min(1.25,(b-a-.6)/1.75),g+1.05,o=o-dp+.03,lit=True,frame=None)
        for j in range(k):
            u0,u1=a+w*j,a+w*(j+1)
            if j==i%k:F.box('zkb_wood',u0+.05,u0+.13,o-.08,o+.02,g,zs,'flr');[F.q(('zg_navy','zkb_redp','zg_cream')[i%3],u0+.2+(w-.4)*q/4+.01,u0+.2+(w-.4)*(q+1)/4-.01,zs-.75,zs-.08,o-.03) for q in range(4)]
            else:
                F.box('zkb_wood',u0,u1,o-.12,o,g-.3,g+.85,'ft',.2,1.6);F.q('kglasst',u0,u1,g+.85,zs,o-.05);[F.box('zkb_wood',v-.025,v+.025,o-.08,o,g+.85,zs,'flr') for v in np.linspace(u0+.03,u1-.03,5)];F.box('zkb_wood',u0,u1,o-.08,o,g+1.7,g+1.76,'fbt')
        [lantern(F.p(v,o+.32,0),zs-.52) for v in np.arange(a+.35,b-.2,.62)] if i%2 else awning(F,a+.1,b-.1,zs+.12,.8,(('zkb_redp',),('zg_navy',),('zkb_grn',),('zg_cream',))[i%4],o)
        F.pan('m%d'%(i%4),b-.33,.5,.71,g+1.05,o=o+.03,lit=True)
    elif t=='g':
        F.pan('goods',m,b-a-.06,zs-g-.35,g+.25,o=o-.55,lit=True,frame=None);F.box('zkb_redp',a,b,o-.9,o-.1,g-.2,g+.42,'ft');F.h('zg_white',a,b,o-.6,o,zs,True);side_(.6,'zg_white');F.box('zg_glow',a+.2,b-.2,o-.3,o-.2,zs-.05,zs-.01,'b');LAMPS.append((*F.p(m,o-.2,0)[:2],zs-.12,8));F.pan('goods',m,b-a-.1,.5,g-.06,o=o-.08,frame=None)
    elif t=='d':F.q('zg_shut',a,b,g-.05,zs,o-.03,res=.2,uvm=1.9);F.box('zg_steel',m-.02,m+.02,o-.03,o+.01,g-.05,zs,'flr')
    else:F.q('zg_white',a,b,g-.4,zs,o,res=.2,uvm=1.8);F.pan('a%d'%(i%6),m,1.2,1.7,g+.75,o=o+.05,lit=True)
    F.box(('zg_white','zg_cream','zkb_blk','zkb_wood')[i%4] if t not in 'cg' else 'zg_white',a,b,o-.02,o+.10,zs,zt,'fb',.2,1.8);w=min(b-a-.2,(zt-zs-.10)*7.05)
    if sg and t not in 'pcg' and w>1.2:F.pan(sg,(a+b)/2,w,w/7.05,zs+(zt-zs-w/7.05)/2,o=o+.12,lit=t!='d',frame=None)
    if t=='c':[F.box(q,a-.1,b+.1,o,o+.16,zs+e,zs+e+.28,'flrbt') for q,e in(('zkb_grn',.1),('zg_white',.38),('zkb_blue',.66))]
STREETS=WALK.buffer(2.);cnt=0;SP=[]
CUSTOM={'1082','504','736','974','891','724','1040','3063','118'}
has=lambda F,u0,u1,z0,z1:getattr(F,'W',None) is None or F.W.buffer(.12).contains(box(max(u0,0.),z0,min(u1,F.L),z1))
def upper(k,F,zt,H,rate,nb,seed):
    """층마다 붙은 간판과 벽에서 튀어나온 세로 간판 줄"""
    c=np.random.default_rng(seed);fl=3.4;nf=int((H-zt-1.)/fl);top=min(nf,8)
    for j in range(nf+1):
        if c.random()<.75 and has(F,.1,F.L-.1,zt+j*fl-.05,zt+j*fl+.05):F.box('zg_fin' if seed%3 else 'zg_finl',.02,F.L-.02,0,.10,zt+j*fl-.08,zt+j*fl+.06,'ftb')
    if seed%2:[F.box('zg_finl',u,u+.28,0,.14,zt,H-.3,'flr') for u in(0.,F.L-.28) if has(F,u,u+.28,zt+.1,H-.5)]
    us=[.5,F.L-.5][:nb] if F.L>4.4 else [.5][:min(nb,1)]
    for q,u in enumerate(us):
        if c.random()<.35 and top>=3 and has(F,u-.2,u+.2,zt+.5,min(H-.1,zt+5.7)):k_=V_[c.integers(12)];blade(F,u,zt+.5,k_,.95,3.9 if top<5 else 5.2);z=zt+(4.6 if top<5 else 5.9)
        else:z=zt+.4
        zmax=min(H,zt+top*fl)*1.-(H-zt)*c.uniform(0,.45);w_=c.uniform(.72,1.05);h_=w_*c.uniform(1.2,1.5)
        while z+h_<zmax and has(F,u-.2,u+.2,z,z+h_):blade(F,u,z,B_[c.integers(24)],w_,h_);z+=h_+(.10 if c.random()<.72 else c.uniform(1.,3.4))
    lo=1.1 if len(us) else .3;hi=F.L-(1.1 if len(us)>1 else .3)
    for j in range(top):
        if not has(F,lo,hi,zt+j*fl+.1,min(H-.1,zt+j*fl+3.2)):continue
        if c.random()<rate and hi-lo>1.6:
            e=c.random()
            if e<.25 and hi-lo>3.:key=('g2','g3','g4','g5')[c.integers(4)];w=min(hi-lo,2.5*ar(key));F.pan(key,(lo+hi)/2,w,w/ar(key),zt+j*fl+.35,o=.16,lit=True)
            else:key=S_[c.integers(18)];w=min(hi-lo,5.2);F.pan(key,(lo+hi)/2,w,min(1.,w/7.05*1.25),zt+j*fl+.1+(0 if e<.7 else 2.2),o=.16,lit=True)
        elif c.random()<.18 and hi-lo>2:u=c.uniform(lo+.5,hi-.5);F.box('zg_steel',u-.4,u+.4,.05,.40,zt+j*fl+.12,zt+j*fl+.72,'flrtb')       # 실외기
for k,L in FACES.items():
    cf=CF.get(k,(None,'rsdsr',.35,1))
    for j,(a,b,zt,H,WP) in enumerate(L):
        F=Face(a,b);F.W=WP;c=F.p(F.L/2,1.,0)[:2];see=STREETS.contains(Point(c));g=float(Fz(*c))
        if F.L<1.9 or not see:F.q('zg_tilef' if see else 'zkb_side',0,F.L,g-1.,zt+.02,0.,res=.3,uvm=1.2 if see else 6.);continue
        if k=='891':SP.append((k,F,zt,H));continue
        n=max(1,int(round(F.L/4.6)));w=F.L/n;pm=('zg_tilef','zg_granite','zg_white','zkb_blk')[int(k)%4]
        for i in range(n):
            u0,u1=i*w,(i+1)*w;gi=float(Fz(*F.p((u0+u1)/2,.6,0)[:2]));[F.box(pm,x0,x1,-.05,.10,gi-.6,zt,'flr',.25,1.2) for x0,x1 in((u0,u0+.18),(u1-.18,u1))];t=cf[1][(i+j)%len(cf[1])] if cf[1] else 'd';sg={'724':'s6','1040':'','1082':'','974':'','504':'s2'}.get(k);bay(F,u0+.18,u1-.18,.0,gi,zt+.02,t,cnt+int(k)%7,sg);cnt+=1
            if t in 'rs' and rg.random()<.42 and F.L>3:q=F.p(u0+.5 if rg.random()<.5 else u1-.5,.75,0);SP.append(('ab',q,F))
        SP.append((k,F,zt,H))
        if k not in CUSTOM:upper(k,F,zt,H,cf[2],cf[3],int(k)*3+j)
exec(compile(open(ZDIR+'/zkb_special.py').read(),'zkb_special','exec'))
# ---------- 하늘: 서쪽 광장 구역과 같은 돔(빛 계산에만 쓰고 strip.py가 뺌)
nu,nv=64,16;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-.10,np.pi/2,nv+1);T_h,P_h=np.meshgrid(th,ph);D_=np.stack([cos(P_h)*cos(T_h),cos(P_h)*sin(T_h),sin(P_h)],-1).reshape(-1,3)
B.addfix('zg_sky',np.array([-150.,200.,0.])+D_*500,-D_,np.c_[T_h.ravel()/(2*np.pi)*2,np.clip(1-P_h.ravel()/(np.pi/2),.002,.998)],[f for j in range(nv) for i in range(nu) for q in[j*(nu+1)+i] for f in([q,q+1,q+nu+2],[q,q+nu+2,q+nu+1])])
# ---------- 걷는 구역. 남쪽은 동쪽 광장으로 건너는 건널목까지(y 322 남쪽의 바닥 충돌면은 동쪽 광장 구역의 것)
XING=yb(uc-13.4,uc+13.4,V1-.5,V2+.5).union(yb(-63.4,-27.,V1-.5,V1+4.6))
REG=unary_union([ped.intersection(box(2.5,322,104.,440)),ich.intersection(yb(-200,99,V2-.1,519.)),crd.intersection(yb(-200,99,V2-.1,528.)),lnk,yb(-111,14,V2+.45,V3+3),yb(-106,14,V0-3,V1-.45),XING]).intersection(box(1.5,322.,160,530))
AREA=REG.difference(unary_union([HOLES,lot])).buffer(.02);OBX=unary_union([o.buffer(.02,join_style=2) for o in OBS]);AREA=AREA.difference(OBX).buffer(-.52,join_style=2).buffer(.52,join_style=2)
gs_=sorted(polys(AREA),key=lambda p:-p.area);print('나뉜 구역',[(round(p.area),[round(v) for v in p.representative_point().coords[0]]) for p in gs_[:8]]);AREA=gs_[0]
OUTZ=Polygon(AREA.exterior,[r for r in AREA.interiors if Polygon(r).area>.03]).simplify(.02);print('걷는 구역',round(OUTZ.area),'m2, 구멍',len(OUTZ.interiors),'가게 칸',cnt)
SOUTH=os.environ.get('OPEN_S','0')=='1'                                         # 1이면 남쪽 끝을 트고 건널목 양옆에 충돌벽을 세움(동쪽 광장 구역의 고친 판과 함께 쓸 때)
for r in [OUTZ.exterior,*OUTZ.interiors]:
    c=np.array(r.coords)
    for a,b in zip(c,c[1:]):
        if SOUTH and max(a[1],b[1])<322.2:continue
        for p,q in seg(a,b,4.):z=float(Fz(*(p+q)/2))-.6;cw(p,q,z,8.6)
if SOUTH:
    s_=[p for p in OUTZ.exterior.coords if p[1]<322.2];xa,xb=min(p[0] for p in s_),max(p[0] for p in s_);[cw(p,q,3.2,8.6) for p,q in(((xa,322.),(27.3,306.14)),((36.3,303.52),(xb,322.)))]
RAISEDZ=[(6.7,True,OUTZ)]
if os.environ.get('WG_OUT'):json.dump([np.array(OUTZ.exterior.coords).tolist(),[np.array(r.coords).tolist() for r in OUTZ.interiors]],open(os.environ['WG_OUT'],'w'))    # mkjson.py가 걷기 경로를 찾을 때 씀
