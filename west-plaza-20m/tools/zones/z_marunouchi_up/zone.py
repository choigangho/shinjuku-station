# 메트로 서쪽 개찰구 앞에서 동쪽으로 가는 지하 통로(바닥 -2.10), 동쪽 개찰구, 남쪽으로 꺾어 JR 동쪽 콘코스(바닥 0)로 오르는 계단과 복도
# 평면·기둥·점자블록·개찰구 선은 실내지도 B2·B1(확인). 천장 높이는 서쪽 개찰구에서 이어진 계산값, 재질·등·간판은 사진(2018-05, 2018-09, 2016-12)
exec(open(os.path.join(ZDIR,'../z_marunouchi/zm_util.py')).read())
XW,YN=-50.,305.2                                                                          # 서쪽 끝(기존 모형의 x -50 벽)
EASTL=[(94.68,287.09),(96.26,300.37)]                                                     # 동쪽 끝: 여기서 막음
_h=next(Polygon(r) for r in _big[1:] if Polygon(r).contains(Point(56,296)));SHF=_h.buffer(0).intersection(box(65.72,294.5,69,298));PAIDE=_h.buffer(0).difference(SHF)      # 개찰구 안. 동쪽으로 튀어나온 곳은 승강기
_lim=Polygon([(XW,270),(120,270),EASTL[0],EASTL[1],(96.3,YN),(XW,YN)])
_hall=max(polys(Polygon(_big[0]).buffer(0).intersection(_lim)),key=lambda q:q.area)
B1S=[(33.04,257.25),(38.73,257.95)];B2S=[(32.40,262.72),(38.08,263.42)]                      # 남쪽 계단의 위 끝(실내지도 B1)과 아래 끝(B2)
_oth=unary_union([Polygon(r).buffer(0) for r in _big[1:] if not Polygon(r).contains(Point(56,296))])
_sp=next([Polygon(q) for q in ps] for c,ps in load('Space','B2') if c=='B019' and Polygon(ps[0]).buffer(0).contains(Point(35,275)));SPAS=_sp[0].difference(unary_union(_sp[1:]))      # 남쪽으로 가는 통로와 그 안의 벽 덩어리 둘
PUB=unary_union([_hall,SPAS.buffer(.004,join_style=2)]).buffer(.004,join_style=2).buffer(-.004,join_style=2)
MAIN=unary_union([PUB,_h.buffer(.001)]).difference(SHF).difference(_oth)
B1P=Polygon([(30.5,218.29),(35.06,218.85),(38.04,220.02),(43.95,220.74),(43.2,226.6),(42.7,230.8),(46.95,231.3),(46.8,232.6),(51.05,233.1),(49.75,244.0),(48.95,250.65),(46.1,250.3),(45.0,258.72),(38.73,257.95),(33.04,257.25),(34.28,248.0),(34.75,244.35),(35.95,235.4),(36.7,229.0),(33.6,225.6),(30.3,225.2)])
SF=PR.Fr(B,np.mean(B1S,0),(.1216,-.9926),0.);SWD=np.hypot(*np.subtract(*B1S))/2;SLN=5.5      # 계단 좌표: x 동, y 북(내려감), z
STP=Polygon([SF.p((x,y,0))[:2] for x,y in((-SWD,-.01),(SWD,-.01),(SWD,SLN+.02),(-SWD,SLN+.02))])
MAIN=max(polys(MAIN.difference(STP)),key=lambda q:q.area)
WELL=WELLE.buffer(.0);MFL=MAIN.difference(WELL)
MFL=unary_union([q for q in polys(MFL) if q.area>5])
# ---------- 바닥과 천장. 판의 결은 기둥 두 줄(5.02m 간격)에 맞춤
_e=np.array([np.cos(A0),np.sin(A0)]);_n=np.array([-_e[1],_e[0]])
class ZFlat(Flat):
    """그림 좌표를 통로 방향에 맞춘 넓은 면"""
    def put(s,mat,poly,uvm,collide=False,o=O0,e=_e):
        n=np.array([-e[1],e[0]])
        for p in polys(poly):
            v,f=tri(p);x0,y0,x1,y1=s.b;a=(v[:,0]-x0)/(x1-x0);b=(v[:,1]-y0)/(y1-y0);b=b if s.up else 1-b;u,w=(v-o)@e-U00,(v-o)@n
            V=np.c_[v,np.full(len(v),s.z)];B.addfix(mat,V,np.broadcast_to([0,0,1. if s.up else -1.],V.shape),np.c_[(w+2.51)/uvm,u/uvm] if s.up else np.c_[u/uvm,w/uvm],f,B.cuv(s.ch,a,b),collide)
U00=-1.61;bb=lambda g,d=.1:g.buffer(d).bounds
CEN=Polygon([O0+_e*u+_n*v for u,v in((-20,-2.51),(76,-2.51),(76,2.51),(-20,2.51))])
for x0,x1 in((-51,0),(0,50),(50,98)):
    r_=MFL.intersection(box(x0,250,x1,310));f_=ZFlat(ZU,True,bb(r_),.10);f_.put('zmu_floor',r_.difference(CEN),5.02,True);f_.put('zmu_dia',r_.intersection(CEN),5.02,True)
    f_=ZFlat(ZUC,False,bb(r_),.12);f_.put('zmu_ceil',r_,2.8)
B1F=B1P;_ea=np.array([.9926,.1216]);BR=[LineString([(35.35,257.3),(37.4,240.)]).buffer(.0)]
EDG=B1F.difference(B1F.buffer(-.45,join_style=2)).intersection(box(20,219.5,60,256))           # 가장자리의 갈색 띠(사진)
f_=ZFlat(0.,True,bb(B1F),.10);f_.put('zmu_b1',B1F.difference(EDG),5.02,True,SF.o[:2],_ea);f_.put('zmu_brown',EDG,5.02,True,SF.o[:2],_ea)
# 계단 복도의 흰 천장: 큰 보가 가로지르는 거친 회벽
B1C=2.60;f_=ZFlat(B1C,False,bb(B1F),.12);f_.put('zmu_plaster',B1F,3.,False,SF.o[:2],_ea)
B1w=lambda x,y,z:SF.p((x,y,z))
for y in(-1.2,-7.6,-14.,-20.4,-26.8,-33.2):                                              # 보: 양 끝이 아래로 넓어짐(사진)
    l=LineString([B1w(-30,y,0)[:2],B1w(30,y,0)[:2]]).intersection(B1F);l=max(getattr(l,'geoms',[l]),key=lambda q:q.length)
    a,b=[np.array(c) for c in l.coords];a,b=(a,b) if (b-a)@_ea>0 else (b,a);F=PR.Fr(B,(a+b)/2,(_ea[1],-_ea[0]),0.);L=np.hypot(*(b-a))/2
    F.box('zmu_plaster',-L,L,-.35,.35,B1C-.28,B1C,'yYz',res=.14)
    for s in(-1,1):
        for o in(-1,1):V=np.array([F.p((s*L,o*.35,B1C-.75)),F.p((s*(L-1.3),o*.35,B1C-.28)),F.p((s*L,o*.35,B1C-.28))]);B.addfix('zmu_plaster',V,np.tile(F.d((0,o,0)),(3,1)),V[:,:2],[[0,1,2]])
        P=[F.p((s*L,-.35,B1C-.75)),F.p((s*L,.35,B1C-.75)),F.p((s*(L-1.3),.35,B1C-.28)),F.p((s*(L-1.3),-.35,B1C-.28))];q4('zmu_plaster',P if s<0 else P[::-1],sub=(2,4))
# ---------- 벽
MFLOOR=MAIN;BLKD=MFL.buffer(-.35)                                                          # metro.py의 도구(mlight, wfr, mshop, mhang)가 이 구역을 보게 바꿈
MW=[];OPEN=[LineString([SF.p((-SWD,SLN,0))[:2],SF.p((SWD,SLN,0))[:2]]),LineString([(XW,270),(XW,310)]),LineString([(94.4,285.),(96.5,302.)]),LineString([(38.73,257.95),(45.0,258.72)])]
GATES=[((57.13,299.82),(62.50,299.80)),((57.01,292.45),(62.15,292.39))]
def zwall(p,q,z0,z1,mat='zmu_wall',base='zmu_base',res=.12):
    L=np.hypot(*(q-p));k=max(1,int(L/8))
    for i in range(k):
        a,b=p+(q-p)*i/k,p+(q-p)*(i+1)/k;B.quad(mat,(*a,z0),(*(b-a),0),(0,0,z1-z0),res,1.8,collide=True)
    m=np.array([(q-p)[1],-(q-p)[0]])/L*.012;B.quad(base,(*(p+m),z0),(*(q-p),0),(0,0,.16),None,sub=(max(1,int(L/.8)),1));B.box('zmu_trim' if z0<-1 else 'zmu_plaster',(*((p+q)/2+m),z1-.05),(q-p)/2,m,.05,bottom=True)
def onl(P,Ls,d=.05):return any(l.distance(Point(P))<d for l in Ls)
lowp=lambda m:_h.exterior.distance(Point(m))<.02 and (62.4<m[0]<64.8 or 54.9<m[0]<57.2)          # 개찰구 옆 낮은 벽과 유리
for a,b in bwalls(PUB.difference(_oth).difference(STP).difference(_h.buffer(0))):                                  # 바깥 벽과 북쪽 가게 앞면
    if np.hypot(*(b-a))<.03 or onl((a+b)/2,OPEN,.12) :continue
    if any(LineString(g).buffer(.12).contains(Point((a+b)/2)) for g in GATES) or lowp((a+b)/2):continue
    MW.append((b,a));zwall(b,a,ZU,ZUC)
PW_=[]
for a,b in bwalls(PAIDE.buffer(-.0)):                                                      # 개찰구 안팎을 나누는 벽: 서쪽은 벽, 동쪽은 낮은 벽과 유리
    if np.hypot(*(b-a))<.03 or any(LineString(g).buffer(.10).contains(Point((a+b)/2)) for g in GATES):continue
    a,b=np.array(a),np.array(b);PW_.append((a,b));low=lowp((a+b)/2);m=np.array([(b-a)[1],-(b-a)[0]]);m=m/np.hypot(*m)*.05
    ins_=not (LineString([a,b]).distance(WELL)<.35 and max(a[0],b[0])<53.2)
    if low:
        for p,q in((a+m,b+m),(b-m,a-m)):zwall(p,q,ZU,ZU+1.0);B.quad('kglasst',(*p,ZU+1.0),(*(q-p),0),(0,0,1.0))
        for z in(1.0,1.98):B.box('steel',(*(a+b)/2,ZU+z),(b-a)/2,m*.7,.035,bottom=True)
        B.col.append(np.array([[[*a,ZU],[*b,ZU],[*b,ZU+2.2]],[[*a,ZU],[*b,ZU+2.2],[*a,ZU+2.2]]]))
    elif ins_:zwall(b-m,a-m,ZU,ZUC);MW.append((b-m,a-m))
MWL=[LineString(w) for w in MW]
def b1wall():
    top=LineString(B1S);sth=LineString([(38.04,220.02),(43.95,220.74)]);sth2=LineString([(30.5,218.29),(35.06,218.85)]);out=[]
    for a,b in bwalls(B1F):
        a,b=np.array(a),np.array(b);m=(a+b)/2
        if top.distance(Point(m))<.05 or sth.distance(Point(m))<.05 or sth2.distance(Point(m))<.05:continue
        if LineString([(38.73,257.95),(45.0,258.72)]).distance(Point(m))<.05:                    # 지상으로 오르는 계단(z_eastground)으로 트인 곳: 천장 단차만 막고 빛을 흉내 냄
            out.append((b,a));B.quad('zmu_plaster',(*b,2.48),(*(a-b),0),(0,0,B1C-2.48),.12,3.);LAMPS.extend([(x_-.119*y_,258.35+y_,2.2+y_*.35,3) for x_ in(40.4,42.,43.6) for y_ in(.5,2.2)])
            u_=(a-b)/np.hypot(*(a-b));A_,Z_=np.array([39.06,257.997]),np.array([44.90,258.71]);p0,p1=(A_,Z_) if (Z_-A_)@u_>0 else (Z_,A_)
            for s_,e_ in((b,p0),(p1,a)):B.quad('zmu_brick',(*s_,0),(*(e_-s_),0),(0,0,2.5),.12,3.) if (e_-s_)@u_>.01 else None      # 계단 양옆에 남는 좁은 벽
            continue
        out.append((b,a));zwall(b,a,0.,B1C,'zmu_brick' if m[1]>251.5 else 'zmu_wall')
    return out
MW1=b1wall()
def b1fr(x,y,off=0.):
    P=Point(x,y);b,a=min(MW1,key=lambda w:LineString(w).distance(P));d=(a-b)/np.hypot(*(a-b));t=np.clip((np.array([x,y])-b)@d,0,np.hypot(*(a-b)));n=np.array([d[1],-d[0]]);return PR.Fr(B,b+d*t+n*off,n,0.),n
# ---------- 남쪽 계단: 22단, 참 없음(추정). 실제 높이차 3.5m(PLATEAU)와 실내지도의 길이 5.5m에 맞춘 단 수. 지은 높이 2.10은 tools/lift.py의 표가 3.5m로 늘린다
SN_=22;RS=2.10/22;TR=SLN/21;LD=TR;y=0.;z=0.;PTS=[(-.35,0),(0,0)]
PS=lambda x,y,z:SF.p((x,y,z))
def sflight(y0,z0,n):
    P=lambda x,y,z:PS(x,y0+y,z0+z)
    for i in range(n):
        yy=i*TR;q4('zmu_brown',[P(SWD,yy,-(i+1)*RS),P(-SWD,yy,-(i+1)*RS),P(-SWD,yy,-i*RS),P(SWD,yy,-i*RS)],res=.12,uvm=2.) if 0 else q4('zm_step',[P(SWD,yy,-(i+1)*RS),P(-SWD,yy,-(i+1)*RS),P(-SWD,yy,-i*RS),P(SWD,yy,-i*RS)],res=.12,uvm=2.5)
        if i<n-1:q4('zm_step',[P(-SWD,yy,-(i+1)*RS),P(SWD,yy,-(i+1)*RS),P(SWD,yy+TR,-(i+1)*RS),P(-SWD,yy+TR,-(i+1)*RS)],res=.12,uvm=2.5)
        q4('kstrip',[P(-SWD,yy-.05,-i*RS+.004),P(SWD,yy-.05,-i*RS+.004),P(SWD,yy,-i*RS+.004),P(-SWD,yy,-i*RS+.004)],sub=(8,1))
    return y0+(n-1)*TR,z0-n*RS
y1_,z1_=sflight(0.,0.,11);q4('zm_step',[PS(-SWD,y1_,z1_),PS(SWD,y1_,z1_),PS(SWD,y1_+LD,z1_),PS(-SWD,y1_+LD,z1_)],res=.12,uvm=2.5);y2_,z2_=sflight(y1_+LD,z1_,11)
q4('zm_step',[PS(-SWD,y2_,ZU),PS(SWD,y2_,ZU),PS(SWD,SLN+.03,ZU),PS(-SWD,SLN+.03,ZU)],res=.12,uvm=2.5) if y2_<SLN+.02 else None
for y0,z0,y1,z1 in((-.02,.02*RS/TR,y1_,z1_),(y1_,z1_,y1_+LD,z1_),(y1_+LD,z1_,y2_,ZU),(y2_,ZU,SLN+.1,ZU)):scol(PS,-SWD,SWD,y0,z0,y1,z1)
for x,f in((-SWD,1),(SWD,-1)):
    P=[PS(x,0,ZU),PS(x,SLN,ZU),PS(x,SLN,ZUC),PS(x,0,B1C)];P=P if f<0 else [P[1],P[0],P[3],P[2]];P=P[::-1] if 0 else P
    q4('zmu_brick',P[::-1] if np.cross(P[1]-P[0],P[3]-P[0])@SF.d((f,0,0))<0 else P,res=.12,UV=[(k[1]/2.,-k[2]/2.) for k in (P[::-1] if np.cross(P[1]-P[0],P[3]-P[0])@SF.d((f,0,0))<0 else P)]);p,q=PS(x,-.05,0),PS(x,SLN+.05,0);B.col.append(np.array([[[*p[:2],ZU-.2],[*q[:2],ZU-.2],[*q[:2],2.2]],[[*p[:2],ZU-.2],[*q[:2],2.2],[*p[:2],2.2]]]))
q4('zmu_plaster',[PS(-SWD,SLN,ZUC),PS(SWD,SLN,ZUC),PS(SWD,0,B1C),PS(-SWD,0,B1C)],res=.14)
for x in(-SWD+.09,-SWD/3,SWD/3,SWD-.09):
    grips(PS,x,((-.35,0),(0,0),(y1_,z1_),(y1_+LD,z1_),(y2_,ZU),(y2_+.35,ZU)))
    for y,z in((.05,-.03),(y1_,z1_),(y1_+LD,z1_),(y2_-.05,ZU+.03)):B.tube('steel',[PS(x,y,z-.05),PS(x,y,z+.86)],.017,6)
for x in(-1.6,1.6):
    for y in(1.3,4.):
        z=B1C+(ZUC-B1C)*y/SLN-.05;k=(ZUC-B1C)/SLN;P=[PS(x-.62,y+.06,z+.06*k),PS(x+.62,y+.06,z+.06*k),PS(x+.62,y-.06,z-.06*k),PS(x-.62,y-.06,z-.06*k)];q4('tube',P,sub=(4,1));LAMPS.extend([(*PS(x,y,z-.06),3),(*PS(x,y,z-.3),1)])
# 계단 입구 위의 안내
F=PR.Fr(B,PS(0,SLN+.12,0)[:2],-SF.ey[:2]*-1,ZU);F.box('mnavy',-2.9,2.9,-.05,.05,2.32,2.73,'xXyYz');[F.quad('zm_atlit',(x-1.0,-.054,2.36),(2.0,0,0),(0,0,.34),uv=ZA['nvE'],sub=(5,1)) for x in(-1.4,1.4)]
# ---------- 기둥: 실내지도 B2
COLP=[]
for c,ps in load('Fixture','B2'):
    p=ps[0];m=(p.max(0)+p.min(0))/2;d=(p.max(0)-p.min(0))[0]
    if not MFL.buffer(-.15).contains(Point(m)) or WELL.distance(Point(m))<.2:continue
    if len(p)<9:continue
    r=d/2;w=m[0]<8;COLP.append((m,r))
    B.lathe('zmu_colw' if w else 'zmu_col',*m,[(r,ZU+.12),(r,ZUC)],36,res=.10);B.lathe('zmu_base',*m,[(r+.01,ZU),(r+.01,ZU+.12)],36);B.lathe('blackm',*m,[(r+.03,ZUC-.025),(r+.03,ZUC)],36)
    t=np.linspace(0,2*np.pi,17)
    for a,b in zip(t,t[1:]):p0,p1=[m[0]+r*np.cos(a),m[1]+r*np.sin(a)],[m[0]+r*np.cos(b),m[1]+r*np.sin(b)];B.col.append(np.array([[[*p0,ZU],[*p1,ZU],[*p1,ZUC]],[[*p0,ZU],[*p1,ZUC],[*p0,ZUC]]]))
    if all(MFL.buffer(-.1).contains(Point(m[0]+(r+.8)*c_,m[1]+(r+.8)*s_)) for c_,s_ in((1,0),(-1,0),(0,1),(0,-1))):KCOLS.append((*m,r,ZU))
    else:                                                                                # 벽이나 모형 끝에 붙은 기둥: 밀기 검사의 출발점이 구역 밖이라 빼고 속을 막음
        for c_,s_ in((1,0),(0,1)):p0,p1=[m[0]-r*c_,m[1]-r*s_],[m[0]+r*c_,m[1]+r*s_];B.col.append(np.array([[[*p0,ZU],[*p1,ZU],[*p1,ZUC]],[[*p0,ZU],[*p1,ZUC],[*p0,ZUC]]]))
for i,(m,r) in enumerate(sorted(COLP,key=lambda k:k[0][0])):
    if i%4==1:F=PR.Fr(B,m-_n*(r+.012),-_n,ZU);zsign(F,0,1.25,.34,.40,'ev' if m[0]>40 else 'note',True,'mnavy',.03)
    if i%4==3:F=PR.Fr(B,m+_n*(r+.012),_n,ZU);zsign(F,0,1.15,.34,.74,'ylw',True,'yellowm',.03)
# ---------- 천장의 등: 통로를 따라 이어지는 두 줄, 사이의 짧은 등
ow=lambda u,v:O0+_e*u+_n*v
wl=lambda u,v:W3(u,v,0)[:2]
def zcurve(u0,u1,v):
    e=np.linspace(u0,u1,max(1,round((u1-u0)/5.02))+1)
    for a,b in zip(e,e[1:]):mlight(wl(a+.03,v),wl(b-.03,v))
zcurve(-6.5,139,5.35);zcurve(-6.5,139,-5.3)
def zshort(c,d=_n,L=1.25):
    c=np.array(c,float)
    if not BLKD.contains(Point(c)):return
    m=np.array([-d[1],d[0]]);B.box('white',(*c,ZUC-.05),d*L/2,m*.12,.05,bottom=True);B.box('tube',(*(c+m*.05),ZUC-.08),d*(L/2-.04),m*.02,.03,bottom=True);B.box('tube',(*(c-m*.05),ZUC-.08),d*(L/2-.04),m*.02,.03,bottom=True);LAMPS.append((*c,ZUC-.11,3))
for i in range(26):
    zshort(wl(-4+5.02*i,0.),_e)
for p in((30.5,281.),(33.2,276.),(35.,270.),(36.,265.5),(40.6,274.5),(41.5,281.5),(58.5,296.2),(62.5,296.2),(59.,294.2),(59.,298.2),(54.6,294.4),(54.6,298.1),(34.,281.),(37.2,276.2),(31.8,270.4),(33.6,267.2),(37.,268.2),(33.6,284.),(38.5,283.2)):zshort(p,_e)
for x,y in((36.5,254.8),(41.8,255.4),(37.2,247.),(43.5,248.),(37.8,240.8),(44.8,241.6),(38.6,234.6),(44.6,235.4),(39.6,228.4),(37.6,222.8),(41.6,223.3),(33.2,222.2)):     # 회벽 천장의 형광등
    B.box('white',(x,y,B1C-.07),_ea*.65,np.array([-_ea[1],_ea[0]])*.09,.07,bottom=True);B.box('tube',(x,y,B1C-.11),_ea*.61,np.array([-_ea[1],_ea[0]])*.03,.04,bottom=True);LAMPS.extend([(x,y,B1C-.14,3)]*2+[(x,y,B1C-.35,1)])
# ---------- 북쪽 가게: 불 켜진 진열창과 덧문. 업종만 적음
def zshop(x,y,w,sg,win):
    F,n=wfr(x,y)
    if win:
        for i in range(3):F.box('gloss2',-w/2+i*w/3+.03,-w/2+(i+1)*w/3-.03,-.03,0,.35,2.12,'xXyzZ');F.quad('zm_atlit',(-w/2+i*w/3+.07,-.034,.39),(w/3-.14,0,0),(0,0,1.69),uv=ZA[win],sub=(3,3))
        F.box('zmu_base',-w/2,w/2,-.04,0,0,.35,'xXyZ')
    else:F.quad('shutterw',(-w/2,-.02,.02),(w,0,0),(0,0,2.1),res=.12,uvm=1.92)
    for s in(-w/2,w/2):F.box('msteel',s-.05,s+.05,-.07,0,0,2.12,'xXy')
    F.box('white',-w/2-.05,w/2+.05,-.22,0,2.12,2.60,'xXyzZ',res=.14);l=min(w-.3,2.7);F.quad('zm_atlit',(-l/2,-.224,2.14),(l,0,0),(0,0,.45),uv=ZA[sg],sub=(6,2))
    if win:p=F.p((0,-.5,2.05));LAMPS.append((*p,1))
for x,y,s,w in((-45.2,294.2,'s1','win1'),(-39.6,294.9,'s2','win2'),(-8.6,298.6,'s0','win0'),(-2.7,299.2,'s3',None),(3.1,299.9,'s2','win2'),(8.8,300.6,'s4',None)):zshop(x,y,5.0,s,w)
F,n=wfr(-24.,298.7)
for i,k in enumerate(('wide','p2','wide2','p0','p1','wide','p3','wide2')):                    # 가게 사이 북쪽 벽의 큰 그림들
    F,n=wfr(-34.+i*3.0,297.5+i*.355);zsign(F,0,.70,1.9 if 'wide' in k else .95,1.3,k,True,'blackm')
for i in range(20):                                                                        # 남쪽 가림벽: 붉은 걸레받이와 그림, 덧문
    x=-47.5+i*3.4;F,n=wfr(x,277.9+(x+50)*.1187);F.box('dred',-1.7,1.7,-.02,0,0,.30,'yZ')
    if i%3!=2:zsign(F,0,.65,(1.9,.95,1.9)[i%2],1.35,('wide','p1','wide2','p3','p0')[i%5],True,'blackm')
    else:F.quad('shutterw',(-1.3,-.025,.02),(2.6,0,0),(0,0,2.15),res=.12,uvm=1.92)
def zclose(x,y,w,k=None,z=2.25,F=None):
    """막아 둔 출입구: 덧문과 안내"""
    F=F or wfr(x,y)[0];n=max(1,round(w/2.8))
    for i in range(n):F.quad('shutterw',(-w/2+w*i/n+.04,-.02,.02),(w/n-.08,0,0),(0,0,z),res=.12,uvm=1.92);F.box('msteel',-w/2+w*i/n-.04,-w/2+w*i/n+.04,-.05,0,0,z,'xXy')
    F.box('msteel',w/2-.04,w/2+.04,-.05,0,0,z,'xXy');F.box('white',-w/2-.05,w/2+.05,-.10,0,z,z+.30,'xXyzZ')
    if k:F.quad('zm_atlit' if k!='ink' else 'zm_at',(-1.2,-.104,z+.02),(2.4,0,0),(0,0,.26),uv=ZA[k],sub=(5,1))
zclose(23.2,303.7,5.6);zclose(35.2,304.2,4.0,'yex');zclose(44.,305.1,6.6,'yex');zclose(59.3,304.4,8.4);zclose(88.3,302.,5.2,'yex');zclose(84.1,287.8,6.5);zclose(91.5,285.6,4.2,'yex')
zsign(wfr(29.4,303.9)[0],0,.7,2.6,1.2,'board');zsign(wfr(73.,303.9)[0],0,.7,2.6,1.2,'wide');zsign(wfr(78.4,303.4)[0],0,.7,1.0,1.4,'p2');zsign(wfr(82.,303.)[0],0,.7,1.0,1.4,'p3')
for x,s,w in((57.4,'s5','win0'),(62.4,'s3','win2'),(69.8,'s0','win0'),(75.2,'s4','win2')):zshop(x,288.,4.2,s,w)      # 남쪽의 작은 가게(사진: 유리 진열창)
zsign(wfr(46.5,285.)[0],0,.7,2.6,1.2,'lmap');zsign(wfr(51.,285.2)[0],0,.7,2.2,1.2,'wide2')
# ---------- 개찰구: 북쪽과 남쪽 줄. 분홍·은색 개찰기, 남색 안내 띠
def zg(a,b,out,n,blue):
    a,b=np.array(a),np.array(b);mgates(a+(b-a)*.02,b-(b-a)*.02,n,out,blue);L=np.hypot(*(b-a));c=(a+b)/2
    for s in(-1,1):
        F=PR.Fr(B,c+np.array(out)*s*.16,np.array(out)*s,ZU);F.box('mnavy',-L/2-.1,L/2+.1,0,.16,2.20,2.60,'xXyzZ');l=L/2-.15
        for x,k in((-L/4,'nvM' if s>0 else 'yex'),(L/4,'nv2' if s>0 else 'nvE')):F.quad('zm_atlit',(x-l/2,-.004,2.23),(l,0,0),(0,0,.34),uv=ZA[k],sub=(5,1))
    for q in(a,b):B.box('zmu_col',(*q,ZU),_ea*.16,np.array([-_ea[1],_ea[0]])*.16,ZUC-ZU,.12,1.8,True)
zg(*GATES[0],(.01,1.),6,(0,5));zg(*GATES[1],(-.01,-1.),6,(0,4,5))
F=PR.Fr(B,(54.95,296.3),(1,0),ZU) if 0 else None
F=PR.Fr(B,(65.655,296.2),(-1.,0.),ZU);ZPL.lift(F,.96,2.08);zsign(F,.95,1.45,.36,.38,'ev')
# 역무원 창구와 파란 기계(사진)
for (x,y),f in(((64.6,293.2),(-1,0)),):F=PR.Fr(B,(x-1.0,y),f,ZU)
for x in(63.4,64.2):
    F=PR.Fr(B,(x,298.9),(0,-1),ZU);F.box('zmu_blue',-.36,.36,0,.6,0,1.75,'xXyYZ',res=.1,collide=True);F.box('gloss2',-.27,.27,-.01,0,.95,1.5,'y');F.box('steel',-.30,.30,-.05,0,.80,.86,'xXyzZ');F.box('blackm',.10,.26,-.006,0,.62,.72,'y');F.box('steel',-.26,.02,-.012,0,.52,.70,'xXyzZ');F.box('blackm',-.23,-.01,-.014,-.012,.55,.67,'y');F.quad('white',(-.33,-.004,1.56),(.66,0,0),(0,0,.13));F.box('mbase',-.36,.36,-.004,0,0,.08,'y')      # 앞: 받침, 지폐·동전 칸, 흰 띠
    G_=PR.Fr(B,F.p((0,.6,0))[:2],F.ey[:2],ZU);[G_.quad('blackm',(-.24,-.003,1.30+i*.035),(.48,0,0),(0,0,.012)) for i in range(8)];[G_.quad('blackm',q,(a,0,0),(0,0,b)) for q,a,b in(((-.31,-.003,.12),.62,.004),((-.31,-.003,1.68),.62,.004),((-.31,-.003,.12),.004,1.564),((.306,-.003,.12),.004,1.564))];G_.box('mbase',-.36,.36,-.004,0,0,.08,'y');ZPL.pdisc(G_,'steel',.24,.95,.018,-.004,12)      # 뒤: 점검문과 바람구멍
    SOLIDZ.append(np.array([F.p((x_,y_,0))[:2] for x_,y_ in((-.36,0),(.36,0),(.36,.6),(-.36,.6))]))
# 동쪽 계단 위 끝(승강장으로): 난간은 승강장 쪽 파일에 있다. 위 끝 바닥의 점자블록
for v in np.arange(-2.6,2.7,.3):p=W3(UE1+.45,v,0)[:2];B.box('bdots',(*p,ZU),_ea*.148,np.array([-_ea[1],_ea[0]])*.148,.008,uvm=.3)
# 발매기: 남쪽 벽 B005 앞
for k in range(4):F,n=wfr(47.6+k*.9-.0,285.);
# ---------- 매단 안내(기존 도구 zhang)
def zh(u,v,k1,k2,w=2.7,dark='mnavy'):
    p=wl(u,v)
    if BLKD.contains(Point(p)):a=ctr(u)[1];F=PR.Fr(B,p,(-np.cos(a),-np.sin(a)),ZU);zhang(F,w,.31,2.12,k1,k2,2.73,dark)
for u,v,a,b in((8.,-3.6,'nvM','yex'),(34.,3.4,'nvE','yex'),(58.,-3.4,'nvM','yex'),(73.,-7.,'nvE','nvM'),(110.,-5.,'yex','nvM'),(126.,4.2,'yex','nvM'),(80.,6.6,'nvM','yex')):zh(u,v,a,b)
F=PR.Fr(B,(36.4,279.5),(-.1216,.9926),ZU);zhang(F,2.7,.31,2.12,'nvE','nvM',2.73)
F=PR.Fr(B,(40.2,231.2),(.1216,-.9926),0.);zhang(F,2.7,.31,2.10,'nvM','nvE',B1C)
# ---------- 계단 복도: 사물함, 덧문, 광고판
F,n=b1fr(48.,257.);zf=lambda x,y:b1fr(x,y)[0]
F=zf(41.9,258.4);F.box('white',-2.9,2.9,-.10,0,2.02,2.62,'xXyYzZ');F.quad('zm_atlit',(-1.4,-.104,2.17),(2.8,0,0),(0,0,.30),uv=ZA['yex'],sub=(5,1))      # 땅 위로 오르는 계단(지상 광장 구역 z_eastground가 이어받음)
F=zf(33.6,253.5);zsign(F,0,.75,3.4,1.3,'wide2');F=zf(45.6,254.5);zsign(F,0,.75,3.4,1.3,'wide')
F=zf(49.4,247.4);F.quad('shutterw',(-3.1,-.02,.02),(6.2,0,0),(0,0,2.3),res=.12,uvm=1.92);F.box('white',-3.2,3.2,-.10,0,2.3,2.58,'xXyzZ');F=zf(34.5,246.2);F.quad('shutterw',(-1.6,-.02,.02),(3.2,0,0),(0,0,2.2),res=.12,uvm=1.92);F.box('white',-1.7,1.7,-.10,0,2.2,2.55,'xXyzZ')
F=zf(35.4,239.6)
for i,(nm) in enumerate(('locker_8','locker_8')):F=zf(35.6-i*.0+ (.35 if i else -.35)*0+.0,241.6-i*3.3);I=PP.INFO[nm];PP.place(B,nm,*F.p((0,-(I['max'][1]-I['min'][1])*0-.02,0))[:2],PP.facing(*(-F.ey[:2])),0.)
F=zf(50.4,238.5);F.quad('shutterw',(-4.6,-.02,.02),(9.2,0,0),(0,0,2.3),res=.12,uvm=1.92);F.box('white',-4.7,4.7,-.12,0,2.3,2.58,'xXyzZ');[F.box('msteel',x-.04,x+.04,-.05,0,0,2.3,'xXy') for x in(-4.6,-1.53,1.53,4.6)]
F=zf(36.4,232.);F.quad('shutterw',(-2.6,-.02,.02),(5.2,0,0),(0,0,2.3),res=.12,uvm=1.92);F.box('white',-2.7,2.7,-.12,0,2.3,2.58,'xXyzZ');F=zf(35.2,227.3);zsign(F,0,.7,1.0,1.4,'p1')
F=zf(43.0,228.7);zsign(F,0,.7,1.0,1.4,'p2');F=zf(43.6,223.6);zsign(F,0,.7,2.6,1.3,'board')
# ---------- 점자블록: 실내지도
def ztac(PL,z,area):
    """실내지도의 선. 구역 안의 부분만 남기고, 만나는 곳은 점형 블록으로 잇는다"""
    S=[]
    for L in PL:
        for a,b in zip(L,L[1:]):
            l=LineString([a,b]).intersection(area);S+=[(np.array(g.coords[0]),np.array(g.coords[-1])) for g in getattr(l,'geoms',[l]) if not g.is_empty and g.length>=.35]
    ZPL.tactile(B,S,z,lambda c:area.buffer(.05).contains(Point(c)) and not(z<-1 and any(np.hypot(*(c-q[0]))<q[1]+.2 for q in COLP)))
for lv,z,ar in(('B2',ZU,MFL.buffer(-.25).difference(STP.buffer(.30,join_style=2))),('B1',0.,B1F.buffer(-.25).difference(STP.buffer(.35,join_style=2)))):ztac([p for _,ps in load('TWSILine',lv) for p in ps],z,ar)
for x in np.arange(-SWD+.25,SWD-.1,.3):
    for y,z in((-.5,0.),(SLN+.45,ZU)):p=PS(x,y,0)[:2];B.box('bdots',(*p,z),SF.ex[:2]*.148,SF.ey[:2]*.148,.008,uvm=.3)
for i,(x,y) in enumerate(((-40,284.),(-20,290.2),(0,287.),(12,297.),(27,289.),(48,290.),(70,291.),(82,299.),(34,274.))):
    if BLKD.contains(Point(x,y)):PP.place(B,('cctv','speaker','smoke','diffuser')[i%4],x,y,0.,ZUC)
_ov=[np.array([*p,ZU]) for p in((94.6,287.0),(95.2,286.9),(96.8,300.4),(96.2,300.5))];B.col.append(np.array([[_ov[0],_ov[1],_ov[2]],[_ov[0],_ov[2],_ov[3]]]))      # 동쪽 구역과 겹치는 충돌 바닥
# ---------- 걷는 구역: 승강장 계단 구멍은 외곽에서 가는 틈으로 도려낸다(구멍 안은 승강장 구역)
OUTZ=unary_union([MAIN.buffer(.01,join_style=2),STP.buffer(.012,join_style=2),B1F.buffer(.01,join_style=2)]).buffer(.02,join_style=2).buffer(-.02,join_style=2)
wc_=np.array(WELL.centroid.coords[0]);CUTW=unary_union([_h.intersection(box(40,280,53.0,310)).buffer(.02),WELL]);OUTZ=OUTZ.difference(CUTW).difference(LineString([wc_,(48.03,310)]).buffer(.0015))
OUTZ=max(polys(OUTZ),key=lambda q:q.area)
RAISEDZ+=[(ZU,False,OUTZ.intersection(box(-60,260,100,310)).buffer(0) if 0 else MAIN),(0.,False,B1F),(0.,True,STP)]
S=lambda *p:[[a,b,c] for a,b,c in p];U_=-2.1
up=S((36.2,266.,U_),(35.6,262.0,-1.7),(35.75,260.3,-1.),(36.0,257.0,0.),(37.6,247.,0.),(38.9,235.,0.),(39.9,227.,0.),(40.6,221.6,0.))
ZJ['route']=S((-46,286,U_),(-46,279.5,U_),(-48.5,284,U_),(-46,292.5,U_),(-30,289.,U_),(-26,296.6,U_),(-8,296.6,U_),(-10,283.4,U_),(10,286.2,U_),(8,299.4,U_),(26,301.6,U_),(44,303.,U_),(52,302.,U_),(59.81,302.,U_),(59.81,297.4,U_),(56.2,296.4,U_),(54.6,297.5,U_),(54.6,294.6,U_),(63.6,295.4,U_),(59.58,295.,U_),(59.58,290.,U_),(78,290.,U_),(92,289.5,U_),(93,298.5,U_),(80,300.6,U_),(66,302.4,U_),(80,300.6,U_),(83,295.2,U_),(83,289.8,U_),(60,289.8,U_),(46,288.4,U_),(33,288.,U_),(34,279.,U_))+up+S((40.6,221.6,0.),(33.,221.6,0.),(39.6,227.,0.),(45.5,234.4,0.),(47.6,241.,0.),(47.2,249.,0.),(43.,255.8,0.),(37.6,247.,0.))+up[:4][::-1]+S((36.2,266.,U_),(41.,275.,U_),(33.5,276.,U_),(30.,279.,U_),(33.,288.,U_),(10,291.6,U_),(-10,289.6,U_),(-30,287.,U_),(-46,286,U_))
json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('통로 넓이',round(MFL.area),'기둥',len(COLP),'구멍',len(OUTZ.interiors))

# 틈 메우기: 계단 옆 벽 모서리, 둥근 벽 앞 천장
for p,q in(((32.362,262.68),(32.35,262.80)),((32.35,262.80),(32.362,262.68))):B.quad('zmu_wall',(*p,-1.4),(q[0]-p[0],q[1]-p[1],0),(0,0,2.03))
P_=np.array([(43.15,293.98,.628),(45.4,294.0,.628),(45.4,293.2,.628),(43.15,293.1,.628)]);B.addfix('zmu_ceil',P_,np.tile([0,0,-1.],(4,1)),P_[:,:2],[[0,1,2],[0,2,3]])

P_=np.array([(32.2,262.70,.629),(38.05,263.43,.629),(38.0,263.05,.629),(32.25,262.62,.629)])      # 계단 위 비스듬한 천장이 시작하는 2cm 틈
P_=P_ if np.cross(P_[1]-P_[0],P_[3]-P_[0])[2]<0 else P_[::-1];B.addfix('zmu_ceil',P_,np.tile([0,0,-1.],(4,1)),P_[:,:2],[[0,1,2],[0,2,3]])
for q_ in(((38.074,263.33),(38.078,263.50)),((38.078,263.50),(38.074,263.33))):B.quad('zmu_wall',(*q_[0],-2.12),(q_[1][0]-q_[0][0],q_[1][1]-q_[0][1],0),(0,0,2.76),.12)      # 계단 벽돌과 벽 사이의 세로 틈
