# 후쿠토신선 신주쿠산초메역의 지하 2층: 긴 통로, 두 개찰구 안쪽, E9 쪽 갈래 통로, 마루노우치선 개찰층으로 오르는 계단(바닥 -6.40)
# 통로·갈래·출구·계단의 자리는 OSM(확인), 통로 폭·천장 높이·등 간격·유리벽과 기둥의 자리는 2018-06 사진 여섯 곳의 각도로 계산
# 바닥 높이, 개찰구 안쪽 방의 크기와 모습, 계단 단 수, 출구 안쪽은 추정. 통로는 실제로 남쪽(E8)과 서쪽(E10)으로 더 이어지지만 여기서는 막아 둠
exec(open(os.path.join(ZDIR,'../z_s3fuku/zsf_util.py')).read())
ZP=ZF_UP;ZU=ZF_B1;UPH=ZU-ZP;VE_,VW=1.6,6.95;CS,CN,UCH=2.50,2.80,79.5;U0,US=-92.,197.5;STT=206.8;bx=lambda u0,u1,v0,v1:box(u0,v0,u1,v1)
hc=lambda u,v=4.:CS if u<UCH and v<7.2 else CN
f_=lambda x,y:tuple(Winv(x,y))
# ---------- 평면
E9L=[(316.4,23.2),(262.4,15.4),(237.,11.9),(205.,3.2)];E9C=[f_(*p) for p in E9L];HWC=3.05;COR=LineString(E9C).buffer(HWC,cap_style=2,join_style=2)
ALC=Polygon([f_(*p) for p in((256.2,15.),(258.9,15.),(258.9,28.),(256.2,28.))]);AEX=(f_(256.2,24.8),f_(256.2,28.))
PAS=bx(U0,US,VE_,VW);SH=bx(-12.,8.5,-6.,1.5);CC=bx(101.,168.,-8.2,1.5);GS=(-9.5,-4.7);GN=(158.,166.);E5=bx(8.9,11.2,-11.,VE_+.1)
OUT=unary_union([PAS,COR,ALC,SH,CC,E5,bx(*GS,1.4,1.7),bx(*GN,1.4,1.7),bx(-68.4,-64.8,VW-.1,9.6),bx(-74.6,-70.8,-1.2,VE_+.1)]);OUT=max(polys(OUT),key=lambda g:g.area)
WS_,WP=bx(-2.,8.5,-3.2,.2),bx(119.9,130.8,-3.2,.2);EL=bx(139.5,141.9,-2.,.3);RM=bx(108.,117.5,-8.3,-4.6)
OUT=OUT.difference(RM);FL=OUT.difference(EL);FLR=FL.difference(unary_union([WS_,WP]))
print('통로 넓이',round(FLR.area),'조각',len(polys(OUT)))
# ---------- 바닥과 천장
IN_=unary_union([SH,CC,bx(*GS,1.4,1.55),bx(*GN,1.4,1.55)]);dark=FLR.difference(IN_);CSTR=LineString(E9C).buffer(.95,cap_style=2,join_style=2).difference(bx(U0,US,VE_,VW+.4))
rf('zsf_dark',dark.difference(CSTR),0,True,.14,2.4,True);rf('zsf_strip',CSTR.intersection(FLR),0,True,.14,3.,True);rf('zsf_ptile',FLR.intersection(IN_),0,True,.13,3.,True)
CO=unary_union([COR,ALC]).difference(PAS);CR=OUT.difference(EL).difference(CO);rf('zsf_ceil',CR.intersection(bx(-200,UCH,-20,20)),CS,False,.16,2.7);rf('zsf_ceil',CR.intersection(bx(UCH,300,-20,20)),CN,False,.16,2.7);rf('zsf_rib',COR.difference(PAS),CN,False,.16,1.7);rf('zsf_ceil',ALC.difference(COR),CN,False,.16,2.7)
for g_ in polys(unary_union([bx(-12.,8.9,1.46,1.64),bx(101.,166.,1.46,1.64)]).difference(OUT)):h_=hc(g_.centroid.x);rf('zsf_ceil',g_,h_,False,.16,2.7);rf('zsf_metal',g_,.004,True,.16,2.7)          # 유리 칸막이가 선 10cm 틈의 천장과 문틀 바닥(빠져서 밖이 비쳤음)
wq('zsf_metal',[(UCH,VE_,CS),(UCH,VW,CS),(UCH,VW,CN),(UCH,VE_,CN)][::-1],res=.15)
for u in np.arange(U0+1.2,US-.5,2.4):q4('zsf_line',[W3(u-.03,VE_+.02,.004),W3(u+.03,VE_+.02,.004),W3(u+.03,VW-1.5,.004),W3(u-.03,VW-1.5,.004)],res=.2)          # 가로 흰 줄(사진: 2.4m 간격)
# ---------- 벽
PWS=[]
def cream(p,q,h,strip=False):
    bwall(p,q,h,'zsf_wall',2.4,'zsc_dbase',.18)
    if strip:
        F,L=frame_(p,q);F.box('zsf_metal',-L/2,L/2,-.10,0,h-.17,h-.13,'yzZ');F.quad('tube',(-L/2,-.085,h-.128),(L,0,0),(0,.07,.0),sub=(max(1,int(L)),1));F.quad('zsf_white',(-L/2,-.004,h-.12),(L,0,0),(0,0,.12))
        for x in np.arange(-L/2+1.3,L/2,2.6):LAMPS.append((*F.p((x,-.25,h-.10)),1)) if int(x/2.6)%2 else None
def green(p,q,h,poster=0):
    """북쪽 통로의 벽(사진): 흰 아랫벽, 녹색 유리판, 그 위 쇠판"""
    wedge(p,q,0,.45,'zsf_wall',uvm=2.4);wedge(p,q,.45,1.95,'zsc_gglass',uvm=1.8);wedge(p,q,1.95,h,'zsf_metal');wedge(p,q,0,.16,'blackm',res=None,col=False,out=.012);F,L=frame_(p,q)
    n=int(L/7.2)
    for k in range(n):
        x=-L/2+(k+.5)*L/n
        if (k+poster)%2==0:F.box('zsf_white',x-1.7,x+1.7,-.03,0,.45,1.95,'xXyzZ',res=.14);[zs(F,x-.85+1.7*i,.62,1.5 if i else 1.25,1.15,('wide','fare','area','wide2')[(k+i)%4],False,'steel',.03,y=-.03) for i in(0,1)]
        LAMPS.append((*F.p((x,-.45,h-.12)),3));F.box('blackm',x-.05,x+.05,-.10,0,h-.14,h-.02,'xXyz')
def perf(u0,u1,v0=1.3,v1=1.78,h=None):
    h=h or hc(u0);wbox('zsf_perf',u0,u1,v0,v1,.12,h,'uUvV',res=.14,uvm=.6);wbox('blackm',u0-.01,u1+.01,v0-.01,v1+.01,0,.12);c=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)];[wcol(a,b,0,2.4) for a,b in zip(c,c[1:]+c[:1])];SOLIDZ.append(np.array([wp(*k) for k in c]))
SEG_W=[(U0,UCH,'s'),(UCH,113.,'g0'),(113.,150.,'g1'),(150.,US,'g0')]
SEG_E=[(U0,-12.,'c'),(-12.,-9.5,'t'),(-4.7,8.9,'t'),(11.2,27.4,'t'),(27.4,90.,'c'),(90.,101.,'t'),(101.,136.5,'g1'),(136.5,158.,'t'),(166.,US,'c')]
def run(p,q,S,v):
    a,b=sorted((p[0],q[0]));rv=q[0]<p[0]
    for u0,u1,k in S:
        l,r=max(a,u0),min(b,u1)
        if r-l<.05:continue
        P,Q=((r,v),(l,v)) if rv else ((l,v),(r,v));h=hc((l+r)/2)
        if k=='t':glassw(P,Q,h) if r-l>.6 else None
        elif k[0]=='g':green(P,Q,h,int(k[1]))
        else:cream(P,Q,h,k=='s');PWS.append((P,Q))
def cove(p,q):
    """갈래 통로(사진): 크림색 타일 벽 위로 노르스름한 굽은 띠"""
    bwall(p,q,2.35,'zsf_wtile',2.4,'zsc_dbase',.18);p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));n=np.array([(q-p)[1],-(q-p)[0]])/L*1.;C=[(0.,2.35),(.06,2.52),(.20,2.68),(.42,2.795)];k=max(1,int(L/6))
    for i in range(k):
        a,b=p+(q-p)*i/k,p+(q-p)*(i+1)/k
        for (d0,h0),(d1,h1) in zip(C,C[1:]):wq('zsf_cove',[(*(a+n*d0),h0),(*(b+n*d0),h0),(*(b+n*d1),h1),(*(a+n*d1),h1)],res=.15)
    for a in(p,q):
        c=W3(*a,2.80);Q=[W3(*(a+n*d),h) for d,h in C];[two('zsf_metal',[c,Q[j],Q[j+1],Q[j+1]*.999999+c*.000001]) for j in range(3)]
    F,_=frame_(p,q)
    for x in np.arange(-L/2+4,L/2-3,9.):F.box('steel',x-.62,x+.62,-.03,0,.25,2.1,'xXyzZ');F.quad('zsc_atlit',(x-.56,-.034,.31),(1.12,0,0),(0,0,1.73),uv=ZC[('p0','p1','p2','p3')[int(x)%4]],sub=(2,3))
def ex(p,q,dep,k,h,wall='zsf_wall'):exstair(p,q,dep,h,None,wall);F,w=frame_(p,q);zf(F,0,min(2.40,h-.36),.52,.34,'x'+k,True,'yellowm',.05,y=-.03)
near=lambda m,k,t=.15:np.hypot(m[0]-k[0],m[1]-k[1])<t
aex=(np.array(AEX[0])+AEX[1])/2
for a,b in bwalls(OUT):
    p,q=b,a;w=np.hypot(*(q-p));m=(p+q)/2;u,v=m
    if w<.03:continue
    if abs(p[1]-VW)<.02 and abs(q[1]-VW)<.02:run(p,q,SEG_W,VW);continue
    if abs(p[1]-VE_)<.02 and abs(q[1]-VE_)<.02:run(p,q,SEG_E,VE_);continue
    if near(m,(U0,(VE_+VW)/2)):shutter(p,q,2.2,None,CS);continue
    if near(m,(US,(VE_+VW)/2)):continue
    if v>9.5 and -70<u<-60 and abs(p[1]-q[1])<.02:ex(p,q,6.,'E6',CS);continue
    if u<-70 and v<-1.1:ex(p,q,6.,'E7',CS);continue
    if v<-10.9:ex(p,q,6.,'E5',CS);continue
    if SH.buffer(.02).contains(Point(m)) or CC.buffer(.02).contains(Point(m)):
        h=hc(u)
        if abs(v-1.5)<.02:
            if u>100:
                l,r=sorted((p[0],q[0]))
                if l<136.4:bwall((l,1.5),(min(r,136.5),1.5),h,'zsf_wall',2.4)
                if u>160:bwall(p,q,h,'zsf_wall',2.4)
            continue
        if abs(u-101)<.02:                                                                      # 에스컬레이터가 내려가는 빈 칸 쪽
            l,r=sorted((p[1],q[1]));bwall((101.,l),(101.,-4.6),h,'zsf_wall',2.4) if l<-4.7 else None;continue
        bwall(p,q,h,'zsf_wall',2.4)
        if w>3:PWS.append((p,q))
        continue
    if 1.3<v<1.75:continue
    if 8.8<u<11.3 and v<1.7:
        l,r=min(p[1],q[1]),max(p[1],q[1])
        if u<10:                                                                               # 남쪽 개찰구 안쪽 방과 맞닿은 벽
            bwall(p,q,CS,'zsf_wall',2.4)
        else:glassw((11.2,-4.6),(11.2,1.6),CS);bwall((11.2,l),(11.2,-4.6),CS,'zsf_wall',2.4) if p[1]<q[1] else bwall((11.2,-4.6),(11.2,l),CS,'zsf_wall',2.4)
        continue
    if v>7.2:
        W0=W3(u,v,0)
        if COR.boundary.distance(Point(m))<.05 and not near(m,E9C[-1],.3):cove(p,q);continue
        if near(m,E9C[-1],.3):shutter(p,q,2.2,None,CN);continue
        if abs(W0[0]-256.2)<.05:
            A,B_=AEX if (np.array(AEX[1])-AEX[0])@(q-p)>0 else AEX[::-1];bwall(p,A,CN,'zsd_white',2.,'zsc_dbase',.12) if np.hypot(*(np.array(A)-p))>.1 else None;bwall(B_,q,CN,'zsd_white',2.,'zsc_dbase',.12) if np.hypot(*(np.array(B_)-q))>.1 else None;ex(A,B_,6.5,'E9',CN,'zsd_white');continue
        bwall(p,q,CN,'zsd_white',2.,'zsc_dbase',.12);continue
    cream(p,q,hc(u))
for a,b in bwalls(orient(EL)):bwall(a,b,CN,'zsf_perf',.6,'zsc_dbase',.12)
liftdoor((139.5,.3),(139.5,-2.)) if 0 else liftdoor((141.9,-2.),(141.9,.3))
for u0,u1 in((8.2,8.88),(11.22,11.9),(19.3,20.),(27.4,28.1),(89.6,90.3),(100.7,101.4),(135.9,136.6),(147.,147.7),(157.3,157.95),(166.05,166.7),(-12.3,-11.6),(-10.2,-9.55),(-4.65,-4.)):perf(u0,u1)
F,_=frame_((60.,VE_),(80.,VE_)) if 0 else frame_((80.,VE_),(60.,VE_));[door_(F,x,w) for x,w in((-6.,1.),(-3.6,1.7),(4.,1.))]
F=wfrm(144.5,VE_+.02,'V');[F.box('zsf_white',x-.06,x+.06,-.05,.05,0,2.2,'xXyYZ',res=.15) for x in(-.62,.62)];F.box('zsf_white',-.62,.62,-.05,.05,2.08,2.2,'yYzZ',res=.15);F.box('zsf_white',-.62,.62,-.05,.05,0,.2,'yYZ',res=.15);zs(F,0,1.2,.6,.42,'bp0',False,None,y=-.05)   # 유리문(사진)
# ---------- 계단 구멍 둘레 난간, 에스컬레이터 빈 칸 쪽
for g,op in((WS_,-2.),(WP,130.8)):
    u0,v0,u1,v1=g.bounds
    for a,b in(((u0,v0-.03),(u1,v0-.03)),((u1,v1+.03),(u0,v1+.03))):fence(a,b)
    fence((u1+.03,v0),(u1+.03,v1)) if op==u0 else fence((u0-.03,v1),(u0-.03,v0))
fence((101.05,1.5),(101.05,.7));fence((101.05,-3.7),(101.05,-4.6));wcol((101.,-4.6),(101.,1.5),0,2.4)
# ---------- 개찰구
MZ=ZP
def tg(a,b,n,blue):A,B_=wp(*a),wp(*b);mgates(A,B_,n,tuple(FN),blue)
tg((GS[0],1.55),(GS[1],1.55),5,(1,3));tg((GN[0],1.55),(161.75,1.55),5,(1,3));tg((162.25,1.55),(GN[1],1.55),5,(0,2))
for (a,b),k,h in((GS,'gateS',CS),(GN,'gate',CN)):
    F,L=frame_((b,1.62),(a,1.62));F.box('mnavy',-L/2,L/2,0,.12,2.10,h,'yYz');t=ZF[k];r=(t[2]-t[0])*4/(t[3]-t[1]);q=min(h-2.14,(L-.2)/r)
    F.quad('zsf_atlit',(-q*r/2,-.004,2.12),(q*r,0,0),(0,0,q),uv=t,sub=(6,1));t=ZC['yE'];F.quad('zsc_atlit',(1.2,.124,2.12),(-2.4,0,0),(0,0,.28),uv=t,sub=(4,1))
# 표 파는 기계(개찰구 옆 바깥, 자리는 추정)
def tickets(p,q,n):
    F,w=frame_(p,q);F.box('mnavy',-w/2,w/2,-.10,0,.75,1.72,'xXyz',res=.14);F.box('steel',-w/2,w/2,-.42,0,.70,.78,'xXyzZ',res=.14);F.box('zsf_wall',-w/2,w/2,-.34,0,0,.70,'xXy',res=.16)
    for i in range(n):x=-w/2+.7+i*1.;F.box('zsc_wpanel',x-.34,x+.34,-.34,-.1,.78,1.62,'xXyZ',res=.12);F.quad('zsc_atlit',(x-.32,-.344,.80),(.64,0,0),(0,0,.79),uv=ZC['mach'],sub=(2,2))
    q4('zsc_atlit',[F.p((-w/2+.1,-.08,1.76)),F.p((w/2-.1,-.08,1.76)),F.p((w/2-.1,-.30,2.34)),F.p((-w/2+.1,-.30,2.34))],uv=ZC['fare'],sub=(4,2));SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-w/2,-.45),(w/2,-.45),(w/2,0),(-w/2,0))]));F.box('steel',-w/2,w/2,-.44,0,0,2.,'',collide=True)
tickets((171.6,VE_),(167.,VE_),4)
def prop(nm,u,v,f):
    F=wfrm(u,v,f);I=PP.INFO[nm];x0,x1=I['min'][0],I['max'][0];d=I['max'][1]-I['min'][1];PP.place(B,nm,*F.p((0,-d/2-.02,0))[:2],PP.facing(*(-F.ey[:2])),ZP);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((x0,-d),(x1,-d),(x1,0),(x0,0))]));F.box('steel',x0+.02,x1-.02,-d+.02,0,0,1.8,'',collide=True)
for u,n in((82.4,'vending_white'),(81.2,'vending_red'),(176.,'locker_8'),(179.,'locker_8'),(-20.,'vending_white')):prop(n,u,VE_,'V')
for u,n in((112.,'vending_white'),(113.2,'vending_red'),(114.6,'bins_2')):prop(n,u,-4.6,'V')
# ---------- 안쪽 방의 기둥
for u in(105.,113.1,121.2,129.3,137.4,146.,154.,162.):pcol(u,-5.6 if not 107<u<118 else -3.9,.42,CN,'zsf_white','zsf_metal') if not 107<u<118 else None
for u in(146.,154.,162.):pcol(u,-1.6,.42,CN,'zsf_white','zsf_metal')
pcol(-8.,-3.6,.42,CS,'zsf_white','zsf_metal')
# ---------- 지하 1층으로 오르는 계단(26단)
VM=(VE_+VW)/2;HW=(VW-VE_)/2;SP=lambda x,y,z:W3(STT-y,VM+x,UPH+z);S=stair2(SP,-HW,HW,13,13);RN=S[-1][0];ZB=S[-1][1];g_=lambda y:2.5+(CN-ZB*0-UPH*1+0)*0 if y<0 else 2.5+(-UPH+CN-2.5)*y/RN
slopewalls(SP,-HW,HW,S,g_,'zsf_wall',2.4);q4('zsf_ceil',[SP(-HW,RN,g_(RN)),SP(HW,RN,g_(RN)),SP(HW,0,g_(0)),SP(-HW,0,g_(0))],res=.16,uvm=2.7);grips(SP,0.,[(-.3,0)]+S+[(RN+.3,ZB)])
LND=Polygon([(STT,VE_),(209.28,1.59),(209.32,6.89),(209.32,VW),(STT,VW)]);ZP=ZU;rf('zsc_ctile',LND,0,True,.13,4.5,True);rf('zsf_ceil',LND,2.5,False,.16,2.7)
for v,a,b in((VE_,209.3,STT),(VW,STT,209.3)):bwall((a,v),(b,v),2.5,'zsf_wall',2.4)
q=[W3(*k,0) for k in((STT,VE_),(209.95,VE_),(209.95,VW),(STT,VW))];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
ZP=ZF_UP;print('계단 끝',RN,ZB,US-(STT-RN))
for y in(1.2,3.8,6.4,8.6):
    zc=g_(y)
    for x in(-1.3,1.3):q4('tube',[SP(x-.6,y+.06,zc-.05),SP(x+.6,y+.06,zc-.05),SP(x+.6,y-.06,zc-.02),SP(x-.6,y-.06,zc-.02)],sub=(3,1));LAMPS.append((*SP(x,y,zc-.15),3))
    LAMPS.append((*SP(0,y,zc-1.2),1))
LAMPS.append((*SP(0,-1.2,2.3),3));LAMPS.append((*SP(0,-1.2,1.4),1));q4('tube',[SP(-1.2,-1.15,2.48),SP(1.2,-1.15,2.48),SP(1.2,-1.25,2.48),SP(-1.2,-1.25,2.48)],sub=(3,1))
F=wfrm(US+.02,VM,'u');F.box('mnavy',-HW,HW,-.10,0,2.32,CN,'xXyz');zf(F,-.9,2.36,2.4,.38,'nMS',True,None,y=-.104);zs(F,1.5,2.36,1.9,.34,'yE',True,None,y=-.104)
liftdoor((190.2,VW),(193.,VW))
# ---------- 벽의 그림
j=0
for p,q in PWS:
    F,w=frame_(p,q);p,q=np.array(p,float),np.array(q,float)
    for s in np.arange(-w/2+2.4,w/2-1.6,6.6):
        x=p+(q-p)*((s+w/2)/w);j+=1
        if any(np.hypot(*(x-k))<r for k,r in(((82.,1.6),2.4),((177.,1.6),3.6),((169.,1.6),3.6),((-20.,1.6),1.8),((66.,1.6),2.4),((73.,1.6),3.2),((76.,1.6),2.),((112.5,-4.6),3.))) or x[1]>1.7 and j%2:continue
        k=('wide','p0','bp1','wide2','p1','p2','bp0','wide','p3')[j%9];wd=1.9 if 'wide' in k else .95;zs(F,s,.75,wd,1.05 if 'wide' in k else 1.3,k,k[0]!='b' and j%2==0,('steel','blackm')[j%2])
# ---------- 매단 안내
for u,v,f,w,a,b in((-56.,4.3,'u',2.6,'nF','nJ'),(-15.,4.3,'u',2.6,'nF','nJ'),(24.,4.3,'u',2.6,'nF','nJ'),(150.,4.3,'u',2.6,'nMS','nF'),(182.,4.3,'u',2.6,'nMS','nF'),(104.,4.3,'U',2.6,'nF','nMS')):zfh(u,v,f,w,a,b,2.02 if u<UCH else 2.2,hc(u))
zfh(92.6,4.0,'U',2.6,'y58','nMS',2.2,CN,'yellowm');zfh(91.8,5.75,'U',1.6,'y9','y9',2.24,CN,'yellowm') if 0 else None;zfh(5.,4.3,'U',2.4,'y58','nF',2.02,CS,'yellowm')
F=wfrm(136.,-1.4,'U');zfh(133.5,-1.5,'U',2.4,'n3','n4',2.2,CN);zfh(-3.6,-1.5,'u',2.4,'n4','n3',2.02,CS)
# ---------- 등: 통로를 가로지르는 세 개짜리 줄(사진: 2.7m 간격)
FREEA=FL.buffer(-.12);BLKD=wmap(FREEA)
for u in np.arange(U0+1.4,US-.6,2.7):
    if abs(u-UCH)>.3:MC=ZP+hc(u);mlight(wp(u,2.25),wp(u,6.25))
MC=ZP+CN
for u in np.arange(103.,167.5,3.4):
    for a,b in((-7.4,-3.9),(-2.6,1.)):mlight(wp(u,a),wp(u,b))
MC=ZP+CS
for u in np.arange(-10.,8.,4.4):mlight(wp(u,-5.2),wp(u,.9))
for v in(-8.6,-5.4,-2.2):mlight(wp(9.2,v),wp(10.9,v))
for u in(-66.6,):mlight(wp(u,7.4),wp(u,9.2))
mlight(wp(-72.7,-.8),wp(-72.7,1.2))
def dl(p,h,k9=True):
    t=np.linspace(0,2*np.pi,13)[:-1];
    for m_,r,z in(('zsc_down',.10,h-.006),('msteel',.125,h-.003)):c=np.array([*p,ZP+z]);V=np.vstack([c,c+np.c_[np.cos(t)*r,np.sin(t)*r,0*t]]);B.addfix(m_,V,np.tile([0,0,-1.],(13,1)),V[:,:2],[[0,i+1,(i+1)%12+1] for i in range(12)])
    LAMPS.append((*p,ZP+h-.05,8));LAMPS.append((*p,ZP+.5,9)) if k9 else None
CLN=LineString(E9L)
for i,s in enumerate(np.arange(5.6,CLN.length-1,3.4)):
    p=np.array(CLN.interpolate(s).coords[0]);e=np.array(CLN.interpolate(min(s+.5,CLN.length)).coords[0])-CLN.interpolate(s-.5).coords[0];n=np.array([-e[1],e[0]])/np.hypot(*e);dl(p,CN)
    for k in(-2.05,2.05):dl(p+n*k+e*1.7,CN,False) if s+1.7<CLN.length-.5 else None
    if i%2:LAMPS.append((*p,ZP+1.6,1))
for y in(20.6,23.6,26.6):dl((257.5,y),CN);LAMPS.append((257.5,y,ZP+1.7,1)) if y!=23.6 else None
fill(np.arange(U0+1.5,US-1,3.),(2.7,5.8),FREEA,5);fill(np.arange(103.,167.,3.2),(-7.,-4.2,-1.4,.6),FREEA,9);fill(np.arange(-10.5,8.,3.2),(-4.6,-1.2),FREEA.difference(WS_),3);fill((10.05,),(-9.,-6.,-3.,0.),FREEA,2)
# ---------- 점자블록(사진: 서쪽 벽에서 1.2m)
TA=FLR.buffer(-.2)
for c in CL:TA=TA.difference(Point(c[:2]).buffer(c[2]+.18))
off=CLN.parallel_offset(1.9,'right') if 0 else None;e9=[f_(*p) for p in CLN.parallel_offset(1.9,'right' if E9L[0][0]>E9L[-1][0] else 'left',join_style=2).coords];e9=e9 if e9[0][1]<e9[-1][1] else e9[::-1]
for L in([(U0+.8,5.7),(US-.5,5.7)],e9,[(e9[0][0],5.4),e9[0]] if 0 else [(e9[0][0],5.85),e9[0]],[(-66.6,6.),(-66.6,9.2)],[(-72.7,5.4),(-72.7,-.8)],[(10.05,5.4),(10.05,-10.5)],[(-7.1,5.4),(-7.1,-1.5),(-2.5,-1.5)],[(161.,5.4),(161.,-1.),(143.,-1.),(135.,-1.),(135.,-2.2),(131.3,-2.2)]):tline(L,TA)
for i,(u,v) in enumerate(((-80,4),(-60,3),(-35,5),(-8,-4),(15,3),(40,5),(65,3),(95,5),(105,-3),(118,0.8),(125,5),(135,-6),(150,-3),(163,-5),(175,3),(190,4))):p=wp(u,v);PP.place(B,('cctv','speaker','smoke','diffuser')[i%4],*p,0.,ZP+hc(u))
# ---------- 걷는 구역
edgefloor(FLR,.06,unary_union([WS_,WP]));STW=Polygon([SP(*k,0)[:2] for k in((-HW,-2.5),(HW,-2.5),(HW,RN),(-HW,RN))]);OT=wmap(FL.buffer(.01,join_style=2))
OZ=unary_union([OT,STW.buffer(.02,join_style=2)]).buffer(.03,join_style=2).buffer(-.03,join_style=2).difference(wmap(unary_union([WS_,WP])))
for a,b in(((3.,-1.5),(3.,-20.)),((125.,-1.5),(125.,-20.))):OZ=OZ.difference(LineString([wp(*a),wp(*b)]).buffer(.0015))
OUTZ=max(polys(OZ),key=lambda q:q.area);print('걷는 넓이',round(OUTZ.area),'구멍',len(OUTZ.interiors))
RAISEDZ+=[(ZP,False,OT.buffer(.0713,join_style=2)),(ZP,False,OT.buffer(.0457,join_style=2)),(ZP,False,OT.segmentize(1.37).buffer(.0619,join_style=2)),(ZU,True,STW)]
FREE=FLR.buffer(-.55)
for c in CL:FREE=FREE.difference(Point(c[:2]).buffer(c[2]+.6))
for s in SOLIDZ:FREE=FREE.difference(Polygon([Winv(*p) for p in s]).buffer(.55))
for g in(WS_,WP):FREE=FREE.difference(g.buffer(.6))
for a,b in(GS,GN):FREE=FREE.difference(bx(a-.5,b+.5,.2,2.9))
GAP=lambda a,b,k,n=5:a+.12+(k+.5)*(b-a-.24)/(n-1)
g1,g2=GAP(*GS,2),GAP(GN[0],161.75,1);FREE=unary_union([FREE,*[LineString([(g,-.6),(g,3.4)]).buffer(.05) for g in(g1,g2)]]);FREE=unary_union([g for g in polys(FREE) if g.area>.5])
seg=lambda V:autoroute(FREE,V,.4)
C1=[f_(*p) for p in((280.,17.),(258.,15.),(257.5,24.),(258.,14.),(236.,12.),(207.,4.5))]
R1=seg([(196.8,4.3),(180.,5.),(163.,4.6),(g2,3.4)])+[(g2,3.4),(g2,-.6)]+seg([(g2,-.6),(156.,-4.),(166.5,-7.),(140.,-7.),(132.,-1.5),(134.,-5.),(119.,.8),(102.4,-1.),(106.,-7.6),(119.,-7.),(136.,-7.2),(g2,-.6)])+[(g2,-.6),(g2,3.4)]
R2=seg([(g2,3.4),(120.,4.),(90.,4.5),*C1,*C1[:4:-1],C1[3],C1[1],C1[0],(80.,4.),(50.,3.),(10.,4.),(10.05,-10.),(10.05,3.),(g1,3.4)])+[(g1,3.4),(g1,-.6)]+seg([(g1,-.6),(-3.2,-1.5),(-4.,-4.6),(6.,-4.6),(-11.,-5.2),(g1,-.6)])+[(g1,-.6),(g1,3.4)]
R3=seg([(g1,3.4),(-40.,3.),(-66.6,8.9),(-72.7,-.5),(-91.,4.),(-40.,5.5),(0.,5.),(60.,4.6),(130.,4.6),(196.8,4.3)])
RT=split([(*r,0.) for r in R1+R2+R3]);SR_=[(STT-y,4.3,z) for y,z in((-1.6,UPH),(.2,UPH-.1),(2.,UPH-1.1),(3.9,UPH-2.145),(5.4,UPH-2.145),(7.4,UPH-3.245),(RN+.3,0.))]
ZJ['seeds']=[wp(*k).round(2).tolist() for k in((g2,-3.2),(g1,-2.8))];ZJ['route']=[[*wp(u,v).round(3).tolist(),round(ZP+h,3)] for u,v,h in SR_+RT+SR_[::-1]];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(ZJ['route']),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(ZJ['route'],ZJ['route'][1:]))),'m 등',len(LAMPS),'기둥',len(CL))
