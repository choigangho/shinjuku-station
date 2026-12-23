# 계단·에스컬레이터, 광장과 통로의 벽, 천장 등, 점자블록, 안내, 걷는 구역
SFC=lambda y:ZUC-ZU+(ZSC-ZUC)*np.clip(y/SE,0,1)                                             # 비스듬한 천장(SF의 높이)
for s0,s1 in((-SW,-.95),(.95,SW)):
    for i in range(NS):
        y=YR[i];q4('mstone',[PS(s1,y,-(i+1)*RS_),PS(s0,y,-(i+1)*RS_),PS(s0,y,-i*RS_),PS(s1,y,-i*RS_)],res=.13,uvm=1.2)
        if i<NS-1:q4('mstone',[PS(s0,y,-(i+1)*RS_),PS(s1,y,-(i+1)*RS_),PS(s1,YR[i+1],-(i+1)*RS_),PS(s0,YR[i+1],-(i+1)*RS_)],res=.13,uvm=1.2)
        q4('kstrip',[PS(s0,y-.05,-i*RS_+.004),PS(s1,y-.05,-i*RS_+.004),PS(s1,y,-i*RS_+.004),PS(s0,y,-i*RS_+.004)],sub=(4,1))
for i in range(2):y=YR[i];q4('mstone',[PS(.95,y,-(i+1)*RS_),PS(-.95,y,-(i+1)*RS_),PS(-.95,y,-i*RS_),PS(.95,y,-i*RS_)],res=.13,uvm=1.2);q4('mstone',[PS(-.95,y,-(i+1)*RS_),PS(.95,y,-(i+1)*RS_),PS(.95,y+TD,-(i+1)*RS_),PS(-.95,y+TD,-(i+1)*RS_)],res=.13,uvm=1.2)
def ramp(y0,y1,z0,z1):a_,b_,c_,d_=PS(-SW-.06,y0,z0),PS(SW+.06,y0,z0),PS(SW+.06,y1,z1),PS(-SW-.06,y1,z1);B.col.append(np.array([[a_,b_,c_],[a_,c_,d_]]))
for i in range(3):ramp(KY[i]-(.02 if i==0 else 0),KY[i+1],KZ[i],KZ[i+1])
ramp(SL-.01,SL+.1,DZ,DZ)
# 가운데 흰 받침과 유리 진열장 둘(사진)
KP=[.55,KY[1],KY[2],SL-.6,SL];tp=lambda y:zz(min(y,SL-.6))+.95-.33*y/SL
for x,s in((-.95,-1),(.95,1)):
    for y0,y1 in zip(KP,KP[1:]):Q=[PS(x,y0,max(zz(y0)-.5,DZ)),PS(x,y1,max(zz(y1)-.5,DZ)),PS(x,y1,tp(y1)),PS(x,y0,tp(y0))];q4('zsn_white',Q if s>0 else Q[::-1],res=.14)
    wcl(PS(x,.55,0)[:2],PS(x,SL+.95,0)[:2],ZS,ZU+2.4)
for y0,y1 in zip(KP,KP[1:]):q4('zsn_white',[PS(-.95,y0,tp(y0)),PS(.95,y0,tp(y0)),PS(.95,y1,tp(y1)),PS(-.95,y1,tp(y1))],res=.14)
q4('zsn_white',[PS(-.95,.55,-1.),PS(-.95,.55,tp(.55)),PS(.95,.55,tp(.55)),PS(.95,.55,-1.)],res=.14)
for y in(.55,SL+.95):wcl(PS(-.95,y,0)[:2],PS(.95,y,0)[:2],ZS,ZU+2.4)
for x,x2 in((-.95,.95),(.95,-.95)):wcl(PS(x,.55,0)[:2],PS(x2,SL+.95,0)[:2],ZS,ZU+2.4)
def case(y0,y1,z,h):
    """유리 진열장: 빛나는 장식 나무"""
    SF.box('zsn_white',-.95,.95,y0,y1,z,z+.85,'xXyYZ',res=.12);F=PR.Fr(B,PS(0,y1,0)[:2],-SF.ey[:2]*-1,ZU+z+.85);D_=y1-y0;[F.quad('kglasst',o,u,(0,0,h)) for o,u in(((-.85,0.06,0),(1.7,0,0)),((-.85,D_-.06,0),(0,.12-D_,0)),((.85,.06,0),(0,D_-.12,0)),((.85,D_-.06,0),(-1.7,0,0)))]
    F.box('zsn_white',-.9,.9,.03,D_-.03,h,h+.10,'xXyYzZ');F.box('zsn_blue',-.85,.85,.07,D_-.07,h-.02,h,'z');c=D_/2
    for t,r in((.15,.42),(.42,.33),(.68,.24),(.9,.14)):F.lathe('zsn_atlit',0,c,[(r,t),(.03,t+.42)],14,uv=ZT['disp'])
    for q in range(8):a=q*.8;F.lathe('zsn_atlit',.62*np.cos(a),c+.4*np.sin(a)*D_/1.4,[(.0,.02),(.09,.10),(.0,.2)],8,uv=ZT['drum'])
    LAMPS.append((*F.p((0,-.5,h*.7)),1))
case(SL-.45,SL+.95,DZ,1.75);case(KY[1]+.03,KY[2]-.03,KZ[1]+.1,1.35)
for s in(-1,1):                                                                          # 빛나는 손잡이 난간벽과 에스컬레이터
    x0,x1=(SW,ESC[1][0]) if s>0 else (ESC[0][1],-SW);e=ESC[1] if s>0 else ESC[0];o=lambda y:zz(np.clip(y,0,SL));ys=[*KY,SE] if SE>SL+.02 else [*KY[:3],SE]
    for y0,y1 in zip(ys,ys[1:]):
        for x,f in((x0,-1),(x1,1)):Q=[PS(x,y0,min(o(y0),0)-(.0 if y0>=SL else .4)),PS(x,y1,o(y1)),PS(x,y1,o(y1)+.95),PS(x,y0,o(y0)+.95)];q4('zsn_white',Q if f>0 else Q[::-1],res=.14);B.col.append(np.array([[Q[0],Q[1],Q[2]+[0,0,1.2]],[Q[0],Q[2]+[0,0,1.2],Q[3]+[0,0,1.2]]]))
        q4('zsn_white',[PS(x0,y0,o(y0)+.95),PS(x1,y0,o(y0)+.95),PS(x1,y1,o(y1)+.95),PS(x0,y1,o(y1)+.95)],res=.14)
        xs=x0 if s>0 else x1;q4('zsn_spot',[PS(xs-s*.01,y0,o(y0)+.80),PS(xs-s*.01,y1,o(y1)+.80),PS(xs-s*.01,y1,o(y1)+.90),PS(xs-s*.01,y0,o(y0)+.90)][::-s],sub=(4,1))
    q4('zsn_white',[PS(x1,SE,DZ),PS(x0,SE,DZ),PS(x0,SE,DZ+.95),PS(x1,SE,DZ+.95)],res=.14);q4('zsn_white',[PS(x0,0,0),PS(x1,0,0),PS(x1,0,.95),PS(x0,0,.95)],res=.14)
    for y in(0,SE):wcl(PS(x0,y,0)[:2],PS(x1,y,0)[:2],ZS if y else ZU,ZS+2.4 if y else ZU+2.2);wcl(PS(e[0],y,0)[:2],PS(e[1],y,0)[:2],ZS if y else ZU,ZS+2.4 if y else ZU+2.2)
    g0,g1=e[0]+.18,e[1]-.18;Y0,Y1=.6,SE-.7;n=18;ez=lambda y:DZ*np.clip((y-Y0)/(Y1-Y0),0,1)
    for a,b,z in((-.02,Y0,0),(Y1,SE+.0,DZ)):q4('msteel',[PS(g0,a,z),PS(g1,a,z),PS(g1,b,z),PS(g0,b,z)],sub=(1,2))
    for i in range(n):
        a,b=Y0+(Y1-Y0)*i/n,Y0+(Y1-Y0)*(i+1)/n;za,zb=ez(a),ez(b);q4('kstrip',[PS(g1,a,zb),PS(g0,a,zb),PS(g0,a,za),PS(g1,a,za)]);q4('msteel',[PS(g0,a,zb),PS(g1,a,zb),PS(g1,b,zb),PS(g0,b,zb)]);q4('yellowm',[PS(g0,b-.03,zb+.003),PS(g1,b-.03,zb+.003),PS(g1,b,zb+.003),PS(g0,b,zb+.003)])
    for x,f in((g0,1),(g1,-1)):
        for a,b in((0,Y0),(Y0,Y1),(Y1,SE)):
            Q=[PS(x,a,ez(a)-(.05 if b==Y0 else .34)),PS(x,b,ez(b)-(.05 if b==Y0 else .34)),PS(x,b,ez(b)+.9),PS(x,a,ez(a)+.9)];q4('steel',Q if f>0 else Q[::-1],sub=(3,1))
            q4('msteel',[PS(x,a,ez(a)+.9),PS(x-f*.18,a,ez(a)+.9),PS(x-f*.18,b,ez(b)+.9),PS(x,b,ez(b)+.9)] if f<0 else [PS(x-f*.18,a,ez(a)+.9),PS(x,a,ez(a)+.9),PS(x,b,ez(b)+.9),PS(x-f*.18,b,ez(b)+.9)],sub=(1,3))
            Q=[np.array(PS(x-f*.18,v,ez(v)+h_)) for v,h_ in((a,-.34),(b,-.34),(b,.9),(a,.9))];q4('msteel',Q[::-1] if f>0 else Q,sub=(3,1))      # 난간 바깥 면
        for y,z in((0,0),(SE,DZ)):                                                       # 난간 양 끝의 마구리(앞뒤)
            Q=[PS(min(x,x-f*.24),y,z-.02),PS(max(x,x-f*.24),y,z-.02),PS(max(x,x-f*.24),y,z+.9),PS(min(x,x-f*.24),y,z+.9)];q4('msteel',Q);q4('msteel',[Q[1],Q[0],Q[3],Q[2]])
        B.tube('blackm',[PS(x,y,ez(y)+.93) for y in(.02,Y0,Y1,SE-.02)],.035,8)
    for y,z in((.12,0),(SE-.12,DZ)):F=PR.Fr(B,PS((g0+g1)/2,y,0)[:2],-SF.ey[:2] if y<1 else SF.ey[:2],ZU+z);F.box('zsn_navy',-(g1-g0)/2,(g1-g0)/2,-.02,.02,.1,.95,'xXyYzZ')      # 멈춤 표시 판
    X_=XL if s<0 else XR;
    for a,b,za,zb in((0,SE-1.2,-1.,DZ),(SE-1.2,SE,DZ,DZ)):Q=[(a,za),(b,zb),(b,SFC(b)),(a,SFC(a))];Q=Q if s<0 else Q[::-1];q4('zsn_marble',[PS(X_,*q) for q in Q],res=.14,UV=[(q[0]/1.6,-q[1]/1.6) for q in Q])
    0;q4('zsn_marble',([PS(X_,0,-1.0),PS(X_,SE,DZ-.0),PS(X_,0,DZ)] +[PS(X_,0,DZ)])[:4] if s>0 else [PS(X_,0,DZ),PS(X_,0,DZ),PS(X_,SE,DZ),PS(X_,0,-1.)]) if 0 else None
q4('zsn_ceilp',[PS(XL,SE,SFC(SE)),PS(XR,SE,SFC(SE)),PS(XR,0,SFC(0)),PS(XL,0,SFC(0))],res=.14)
for x in(-3.3,-1.2,1.2,3.3):
    for y in(.8,3.2,5.6,8.):p=PS(x,y,SFC(y)-.02);k=(ZSC-ZUC)/SE;q4('zsn_spot',[PS(x+a,y+b,SFC(y)+k*b-.008) for a,b in((-.16,.09),(.16,.09),(.16,-.09),(-.16,-.09))]);LAMPS.extend([(*(p-[0,0,.12]),8),(*(p-[0,0,.3]),1)])
for s in(-1,1):
    for x in(s*(SW-.10),s*1.06):
        for h_ in(.86,.64):B.tube('steel',[PS(x,-.3,h_),PS(x,0,h_),*[PS(x,y,zz(y)+h_) for y in KY[1:]],PS(x,SL+.25,DZ+h_)],.018,8) if abs(x)>2 else None
q4('zsn_dark',[PS(-SW-.02,SL-.02,DZ-.001),PS(SW+.02,SL-.02,DZ-.001),PS(SW+.02,SL+.06,DZ-.001),PS(-SW-.02,SL+.06,DZ-.001)],res=.1)      # 계단 아래쪽 끝의 틈
rflat('zsn_ceilp',spoly(XL,XR,-1.6,.02).difference(PL),ZUC,False,(134,297),e_,.15,3.)      # 비스듬한 천장이 시작하는 곳의 빈 천장
for y0_,y1_,z_,u_ in((SL-.05,SE+1.3,ZS-.004,True),(SE-.05,SE+1.3,ZSC+.004,False)):rflat('zsn_dark' if u_ else 'zsn_ceilr',spoly(XL-.1,XR+.1,y0_,y1_),z_,u_,(143.,303.),E3,.16,2.)      # 에스컬레이터 아래쪽 끝 둘레의 빈 바닥과 천장
# ---------- 광장과 통로의 벽
def nbu(m,n):
    P=Point(m-n*.35)
    for c,g,_ in SP:
        if g[0].area<900 and g[0].contains(P):return c,g[0]
    return None,None
ST22=[];EN_=LineString([EA-_d*.5,EB+_d*.5]);_NB,NB=NB,[(c,p[0]) for c,p,_ in SP if p[0].area>.8 and p[0].area<900 and not p[0].buffer(-.2).intersects(PL.buffer(-.6))];_tr=STRtree([p for _,p in NB]);PRUN=[r for r in runs(PL)]
ENDL=LineString([(150.9,275.),(152.2,277.4)])
MFLOOR=PL.buffer(0);BLKD=PRO.buffer(-.35)
for p,q,n,i,kl,kr in PRUN:
    w=np.hypot(*(q-p));m=(p+q)/2;M_=Point(m);c=NB[i][0] if i>=0 else None;F=PR.Fr(B,m,n,ZU);pro=PLA.distance(M_)>.05
    if w<.02 or EN_.distance(M_)<.12 or STP.distance(M_)<.05:continue
    if m[0]>150 and w>6:                                                               # 동쪽 끝: 신주쿠산초메 통로(z_sanchome_up)로 이어짐. 겹치는 충돌 바닥만 둠
        P_=[np.array([*v,ZU]) for v in(p,q,q-n*.7,p-n*.7)];B.col.append(np.array([[P_[0],P_[1],P_[2]],[P_[0],P_[2],P_[3]]]));print('동쪽 끝 틈',np.round(p,2),np.round(q,2));continue
    if STRIP.distance(M_)<.05:
        if sfc(m)[1]>.05 and w>.3:plainw(p,q,n,ZU,ZUC-ZU,'zsn_marble')                      # 길어진 계단의 위쪽 옆벽(광장에서 보이는 바깥 면)
        continue
    if any(f.exterior.distance(M_)<.03 for f in COLQ):
        plainw(p,q,n,ZU,ZUC-ZU,'zsn_slat' if not pro else 'zmu_col')
        if w>.7 and not pro:F.box('zsn_navy',-w*.32,w*.32,-.02,0,1.0,2.2,'xXyzZ');F.quad('zsn_atlit',(-w*.3,-.024,1.35),(w*.6,0,0),(0,0,.8),uv=ZT['p%d'%(int(m[0])%4)])
        continue
    if c=='B021' and w>2.4 and not pro:
        wcl(p,q,ZU,ZU+2.6);exitst(F,w,ZU,6.2,ZUC-ZU,'zsn_green',False);zsign(F,-w/2+.35,.6,.42,.42,'ex',True,'zsn_navy') if 0 else None;ST22.append(m);continue
    plainw(p,q,n,ZU,ZUC-ZU,'zmu_wall' if pro else 'zsn_marble','zmu_base' if pro else 'zsn_base')
    if m[0]>150.5 and w>6 or ENDL.distance(M_)<.8 and w>2:F.quad('zsn_atlit',(-1.6,-.03,1.2),(3.2,0,0),(0,0,.34),uv=ZT['ink'],sub=(4,1))
    if w>3:
        for j,s in enumerate(np.arange(-w/2+1.5,w/2-1.2,3.4)):zsign(F,s,.7,1.0 if j%2 else 2.2,1.3,'p%d'%(j%4) if j%2 else 'wide',True,'blackm')
    elif w>1.4 and c:F.box('zsn_white',-.47,.47,-.02,0,0,2.12,'xXyZ',res=.12)
for f in COLR:                                                                            # 통로의 둥근 기둥(앞 구역과 같은 모양)
    m=np.array(f.centroid.coords[0]);r=np.sqrt(f.area/np.pi);B.lathe('zmu_col',*m,[(r,ZU+.12),(r,ZUC)],36,res=.10);B.lathe('zmu_base',*m,[(r+.01,ZU),(r+.01,ZU+.12)],36);t=np.linspace(0,2*np.pi,17)
    for a,b in zip(t,t[1:]):wcl(m+r*np.array([np.cos(a),np.sin(a)]),m+r*np.array([np.cos(b),np.sin(b)]),ZU,ZUC)
    if all(PL.buffer(-.1).contains(Point(m[0]+(r+.8)*c_,m[1]+(r+.8)*s_)) for c_,s_ in((1,0),(-1,0),(0,1),(0,-1))):KCOLS.append((*m,r,ZU))
    else:[wcl(m-r*np.array(v),m+r*np.array(v),ZU,ZUC) for v in((1,0),(0,1))]
MMC=globals().get('MC');MC=ZUC
for o in(3.,-3.):                                                                         # 통로의 긴 등: 기둥 줄 양옆
    L_=[np.array(v,float)+[0,o] for v in((95.2,293.5),(110,289.6),(122,286.0),(134,281.6),(150.5,274.8))]
    for a,b in zip(L_,L_[1:]):mlight(a,b)
for v in np.arange(0,40,3.):
    p=np.array([104.6,303.])+np.array([.425,.905])*v+[1.5,1.];
    if PL.buffer(-.4).contains(Point(p)):B.box('white',(*p,ZUC-.05),np.array([.425,.905])*.6,np.array([-.905,.425])*.09,.05,bottom=True);B.box('tube',(*p,ZUC-.08),np.array([.425,.905])*.58,np.array([-.905,.425])*.03,.03,bottom=True);LAMPS.extend([(*p,ZUC-.1,3),(*p,ZUC-.3,1)])
for x in np.arange(-13,14,2.5):
    for y in np.arange(-13,0,2.5):
        p=PS(x,y,0)[:2]
        if PLA.buffer(-.5).contains(Point(p)):B.box('tube',(*p,ZUC-.02),SF.ex[:2]*.6,SF.ey[:2]*.07,.02,bottom=True);LAMPS.append((*p,ZUC-.06,3))
# ---------- 상가 천장: 가운데 줄은 가게 덩어리에서 3.1m 떨어진 선
TR0=[p for p in ISL if p.area>120 or p.area>60 and p.centroid.x>240];TRN=unary_union(TR0).buffer(7.4,join_style=2).buffer(-7.4,join_style=2);TRN=max(polys(TRN),key=lambda g:g.area).simplify(.3)
IN_=WALKS.buffer(-1.0);AXR=TRN.buffer(3.1,join_style=2).exterior;PAX=LineString([(143.6,303.6),(182.5,385.5),(186.5,398.)]);GAP=[]
for i,a in enumerate(TR0):
    for b in TR0[i+1:]:
        if a.distance(b)<15 and a.distance(b)>2:
            from shapely.ops import nearest_points
            q=a.buffer(8).intersection(b.buffer(8)).intersection(TRN)
            if q.is_empty:print('틈 없음',a.centroid,b.centroid);continue
            m=np.array(q.centroid.coords[0]);e=E2 if m[0]>225 else E1;n=np.array([-e[1],e[0]]);GAP.append((m,n))
AXL=[AXR,PAX]+[LineString([m-n*9.5,m+n*9.5]) for m,n in GAP]
def along(L,st,o=0.,s0=.5):
    for t in np.arange(st*s0,L.length,st):
        p=np.array(L.interpolate(t).coords[0]);q=np.array(L.interpolate(min(t+.2,L.length)).coords[0])-np.array(L.interpolate(max(t-.2,0)).coords[0]);e=q/np.hypot(*q);yield t,p+np.array([-e[1],e[0]])*o,e
def lamp(p,k=(8,9)):
    disc('zsn_spot',*p,ZSC-.006,.085,n=10);[LAMPS.append((*p,{8:ZSC-.05,9:ZS+.5,1:ZSC-1.2}[j],j)) for j in k]
SEEN=[]
def ok(p,d):
    if not IN_.contains(Point(p)) or STRIP.contains(Point(p)) or any(np.hypot(*(p-q))<d for q in SEEN):return False
    SEEN.append(np.array(p));return True
for L in AXL:
    for t,p,e in along(L,2.9):
        for o in(-1.45,1.45):
            c=p+np.array([-e[1],e[0]])*o
            if ok(c,1.7):lamp(c,(8,9) if int(t/2.9)%2==(o>0) else (8,1) if int(t/2.9)%4<2 else (8,))
for x,y in((-24,496),(-9,492),(-9,486),(-14,470),(-17,462),(-21,449),(-24,441),(-4,434),(0,437),(-22,480),(49,465),(31,437),(48,432),(72,425),(87,419),(122,409),(68,458),(190,387),(213,382),(248,374),(256,404),(189,377),(168,388),(158,398),(256,412),(155,342),(161,341),(138,305),(146,302),(140,304.5)):
    if ok(np.array([x,y],float),1.7):lamp((x,y))
g_=np.stack(np.meshgrid(np.arange(-50,280,2.9),np.arange(296,505,2.9)),-1).reshape(-1,2)
for p in g_:                                                                             # 빈 곳을 채우는 등
    if WALKS.buffer(-.5).contains(Point(p)) and not STRIP.contains(Point(p)) and all(np.hypot(*(p-q))>2.9 for q in SEEN):SEEN.append(p);lamp(p)
FA=[]
for L in AXL[:2]:
    for j,(t,p,e) in enumerate(along(L,7.5)):
        if not WALKS.buffer(-1.9).contains(Point(p)) or STRIP.buffer(1).contains(Point(p)):continue
        n=np.array([-e[1],e[0]])
        if j%4==1:                                                                       # 등이 숨은 타원 홈
            for o in(-.55,.55):c=p+n*o+e*o*.8;disc('zsn_blue',*c,ZSC-.002,.62,.30,e);band('zsn_white',*c,ZSC-.03,ZSC,.66,.34,e);band('zsn_white',*c,ZSC-.03,ZSC,.62,.30,e,inward=True);disc('zsn_ceil',*c,ZSC-.02,.50,.20,e)
        elif j%4==3 or j%4==0:B.box('zsn_white',(*p,ZSC-.03),e*.6,n*.11,.03,bottom=True);[B.quad('blackm',(*(p-e*.55+n*(o-.012)),ZSC-.033),(*(n*.024),0),(*(e*1.1),0)) for o in(-.05,.05)]
        else:PP.place(B,('speaker','smoke','sprinkler','cctv')[j//4%4],*p,0.,ZSC)
        FA.append(p)
DR=[((151.8,321.),'drum'),((178.,379.6),'drum'),((190.,406.),'drumb'),((72.,447.),'drumb'),((129.5,424.),'drum'),((2.5,461.5),'drumb'),((251.,391.),'drum')]
for c,k in DR:                                                                           # 색 띠를 두른 둥근 등(사진)
    if not WALKS.buffer(-1.4).contains(Point(c)):continue
    r=.70;band('zsn_blue',*c,ZSC-.10,ZSC-.004,r+.18,inward=True);band('zsn_white',*c,ZSC-.10,ZSC-.004,r+.20);band('zsn_atlit',*c,ZSC-.40,ZSC-.06,r,uv=ZT[k],n=30);disc('zsn_spot',*c,ZSC-.40,r-.05,n=28);disc('zsn_white',*c,ZSC-.398,r+.02,n=28);LAMPS.extend([(*c,ZSC-.45,3),(*c,ZSC-.6,1)])
# ---------- 점자블록과 가운데의 짙은 판(자리는 사진을 보고 추정)
SEEN2=[]
def tacl(L):
    for t,p,e in along(L,.3):
        if not WALKS.buffer(-.4).contains(Point(p)) or STRIP.contains(Point(p)) or any(abs(p[0]-q[0])<.5 and np.hypot(*(p-q))<.27 for q in SEEN2):continue
        SEEN2.append(p);m=np.array([-e[1],e[0]])
        if 1:
            for q in range(4):B.quad('zsn_tac',(*(p+m*(-.1125+.075*q)-e*.145-m*.014),ZS+.006),(*(e*.29),0),(*(m*.028),0),uvm=.6)
tacl(TRN.buffer(2.55,join_style=2).exterior);tacl(LineString([(144.1,302.4),(182.9,384.6),(186.2,391.),(187.4,403.5)]))
for m,n in GAP:tacl(LineString([m-n*8.5,m+n*8.5]))
for L in(TRN.buffer(3.55,join_style=2).exterior,LineString([(143.4,304.6),(181.6,385.)])):
    for t,p,e in along(L,1.5):
        if WALKS.buffer(-1.1).contains(Point(p)) and int(t/1.5)%9<5 and not STRIP.contains(Point(p)):m=np.array([-e[1],e[0]]);B.quad('zsn_dark',(*(p-e*.25-m*.16),ZS+.003),(*(e*.5),0),(*(m*.32),0),uvm=1.5)
# ---------- 매단 안내
for (x,y),e,a,b in(((147.4,311.5),E3,'navA','navB'),((179.8,379.9),E3,'navA','navB'),((184.5,392.),E3,'exits','navA'),((129.3,429.5),E1,'exits','navB'),((71.5,446.5),E1,'exits','navB'),((190.,411.6),E1,'exits','navB'),((49.4,458.),E1,'navA','navB'),((-14.5,459.),E1,'navA','navB'),((160.,402.6),E1,'exits','navA'),((235.,401.2),E2,'navA','exits'),((-9.,489.),(.26,.965),'navA','navB')):
    if WALKS.buffer(-1.3).contains(Point(x,y)):zhang(PR.Fr(B,(x,y),e,ZS),2.45,.35,2.40,b,a,HC)
F=PR.Fr(B,PS(0,-6,0)[:2],-SF.ey[:2],ZU);zhang(F,2.6,.35,2.15,'navB','exits',ZUC-ZU)
for nm,(x,y),f in(('vending_white',(-15.6,493.),(1,-.2)),):pass
# ---------- 걷는 구역
OUTZ=unary_union([PL.buffer(.01,join_style=2),STW.buffer(.013,join_style=2),WALKS.buffer(.01,join_style=2)]).buffer(.02,join_style=2).buffer(-.031,join_style=2);OUTZ=max(polys(OUTZ),key=lambda g:g.area)
for r_ in bwalls(WALKS):                                                             # 벽 아래 가는 틈을 막는 충돌 바닥
    a,b=r_;n=np.array([(b-a)[1],-(b-a)[0]])/np.hypot(*(b-a))*.05;P=[np.array([*p,ZS]) for p in(a-n,b-n,b+n,a+n)];B.col.append(np.array([[P[0],P[1],P[2]],[P[0],P[2],P[3]]]))
# 상가 바닥은 두 번 적음: 점이 꼭짓점과 줄이 맞으면 안팎 판정이 틀리는 때가 있어 조금 다른 외곽을 함께 둔다
RAISEDZ+=[(ZU,False,PL.buffer(.06,join_style=2)),*[(z,False,WALKS.buffer(d,join_style=2).intersection(g)) for d in(.0713,.0457) for z,g in LEVELS()],(ZU,True,STP.buffer(.05,join_style=2))];RAISEDZ=[(z,s,g) for z,s,q in RAISEDZ for g in polys(q)]
# ---------- 걷기 검사 길: 격자에서 가장 짧은 길로 들를 곳을 잇고, 곧게 보이는 만큼 줄인다
import heapq
from shapely.prepared import prep
FREE=unary_union([PL,STW,WALKS]).buffer(.03,join_style=2).buffer(-.03,join_style=2).buffer(-.62)
for c in KCOLS:FREE=FREE.difference(Point(c[:2]).buffer(c[2]+.6))
FREE=max(polys(FREE),key=lambda g:g.area);PF=prep(FREE);gs=.5;cell_=lambda p:(int(round(p[0]/gs)),int(round(p[1]/gs)));_fc={}
def fr(c):
    if c not in _fc:_fc[c]=PF.contains(Point(c[0]*gs,c[1]*gs))
    return _fc[c]
def snap(p):
    c=cell_(p);return min(((c[0]+i,c[1]+j) for i in range(-6,7) for j in range(-6,7) if fr((c[0]+i,c[1]+j))),key=lambda k:np.hypot(k[0]*gs-p[0],k[1]*gs-p[1]),default=None)
def path(a,b):
    Q=[(0,a)];D={a:0};P_={};
    while Q:
        f,u=heapq.heappop(Q)
        if u==b:break
        for i,j in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
            v=(u[0]+i,u[1]+j);g=D[u]+np.hypot(i,j)
            if fr(v) and g<D.get(v,1e9):D[v]=g;P_[v]=u;heapq.heappush(Q,(g+np.hypot(v[0]-b[0],v[1]-b[1]),v))
    r=[b]
    while r[-1]!=a:r.append(P_[r[-1]])
    return r[::-1]
VIS=[(98.5,288.5),(100.5,297.5),(116.8,336.),(106,298),(122,290.2),(127,297.2),(147.6,277.6),(145.4,287.5),(139.,291.5),PS(-2.4,-1.,0)[:2],PS(-2.4,SL+1.2,0)[:2],(136.8,305.6),(147.6,302.),(152.,322.),(154.8,342.3),(167.5,341.),(166.,350.),(184.,374.5),(178.,382.),(168.8,389.),(160,394.),(187.5,384.),(190.,392.),(212.,386.5),(216.5,384.5),(248.,374.),(246.,381.5),(269.,373.5),(270.5,391.),(252.5,389.),(253.,399.),(254.,404.),(222.,406.),(202.,418.6),(190.,425.),(186.,421.),(172.,424.5),(131.,437.),(129.5,425.),(121.,410.),(88.,418.),(71.,424.),(70.,446.5),(71.,458.5),(50.,463.),(31.,433.5),(47.,429.5),(6.,450.),(2.,436.5),(-6.,431.),(-24.,441.),(-14.,455.),(4.,457.5),(12.,467.),(4.,475.),(-9.,495.),(-24.,481.),(-30.,484.),(-12.,473.),(70.,446.5),(129.5,425.),(187.,405.),(178.,382.),(147.6,309.),PS(2.4,SL+1.2,0)[:2],PS(2.4,-1.,0)[:2],(98.5,288.5)]
def zat(p):
    if WALKS.buffer(.1).contains(Point(p)):return round(float(ZS+DEEP(np.array([p],float))[0]),2)
    if STP.buffer(.02).contains(Point(p)):return round(float(ZU+zz(sfc(p)[1])),2)
    return ZU
S_=[snap(v) for v in VIS];S_=[s for s in S_ if s];RT=[S_[0]]
for a,b in zip(S_,S_[1:]):
    if a==b:continue
    r=path(a,b);i=0
    while i<len(r)-1:
        j=i+1;
        for k in range(len(r)-1,i,-1):
            if (k-i)*gs<22 and PF.contains(LineString([np.array(r[i])*gs,np.array(r[k])*gs])):j=k;break
        RT.append(r[j]);i=j
ZJ['route']=[[round(c[0]*gs,2),round(c[1]*gs,2),zat((c[0]*gs,c[1]*gs))] for c in RT];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(RT),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(RT,RT[1:]))*gs),'m 구멍',len(OUTZ.interiors),'빠진 넓이',round(OUTZ.area-FREE.area))
