"""4층: 출발 승차장(A~D), 버스 마당, 대합실, 발권 창구, 편의점, 남쪽 복도. 높이 0은 4층 보도(해발 57.48: 점군에서 계산)"""
ZY=-.30                                                                                   # 마당(해발 57.17: 점군)
HN,HW,HA,HS,HE,HC4=4.45,4.2,4.5,3.45,3.9,3.3                                              # 천장: 지붕 윗면(점군) - 두께(추정). HE, HC4는 추정
YB=PG(PL['4Fl0'][1]).buffer(0);HALL=S('4Sp56');W52,W12=S('4Sp52'),S('4Sp12');GAP58=box(12.3,-75.32,14.4,-70.15)
STORE=PG([(50.45,-131.75),(54.82,-131.75),(54.8,-142.4),(52.3,-144.9),(49.4,-144.9),(48.3,-143.9),(48.3,-136.1),(50.45,-136.1)])
LND4=box(-36.65,-154.6,-34.45,-152.4)
KW=unary_union([box(-48.3,-72.3,-37.4,-70.8),box(-44.6,-73.04,-36.86,-72.3),box(-39.98,-75.03,-38.19,-74.35)]);PLN=S('4Sp52',1);WELL=box(-25.,-148.95,8.,-144.62);DW=[(-94.66,-96.49),(-105.05,-106.92),(-123.6,-125.6),(-133.1,-135.)]
WALKW=unary_union([W52,W12,GAP58,LND4]).buffer(.03,join_style=2).buffer(-.03,join_style=2).difference(KW).difference(PLN).difference(box(-47.,-144.95,-30.9,-143.2))
def cz(u,v):
    if u>31.9 and v>-145.2 and u<54.9 and v<-74.2:return HC4
    if v>-79.5:return HN if u<15.3 else HE
    if u<-49.5:return HW
    if u>15.3:return HE if v>-137 else 3.3
    return HA if v>-145 else HS
# ---------- 바닥
flat('zb_tile',WALKW,0,True,.2,4.,True);hf=HALL.difference(S('4Sp56',1) if 0 else box(0,0,1,1));flat('zb_stone',hf,0,True,.12,3.6,True);flat('zu_dgrey',unary_union([box(32.2,b,32.6,a) for a,b in DW]+[box(36.06,-74.45,40.06,-74.05),box(38.,-141.,40.2,-140.7),box(54.6,-128.4,55.,-126.5)]),.003,True,.3,1.,True)
# ---------- 마당: 바닥, 턱, 경사로 구덩이, 섬, 화단
PIT=box(-37.2,-106.,.4,-99.);RB=U_('4outSp6','4outSp1').buffer(.02);PLT=S('4outSp5');ISL=S('4outSp0')
flat('zb_yard',YB.difference(unary_union([PIT,RB,PLT,ISL])),ZY,True,.35,8.)
c=np.array(YB.exterior.coords);ccw=YB.exterior.is_ccw;EDG=[]
for a,b in zip(c,c[1:]):
    L=np.hypot(*(b-a))
    if L<.02:continue
    o=np.array(nrm_out(a,b) if ccw else nrm_out(b,a));m=(a+b)/2+o*.25
    wall('zu_beige',a,b,ZY,.0,-o,.4,3.,False);EDG.append((a,b,o,L,WALKW.buffer(.1).contains(Point(*m))))
    if EDG[-1][4]:q4('zb_orl',[(*(a-o*.12),ZY+.006),(*(b-o*.12),ZY+.006),(*(b-o*.26),ZY+.006),(*(a-o*.26),ZY+.006)],(0,0,1));q4('zu_beige',[(*a,.004),(*b,.004),(*(b+o*.16),.004),(*(a+o*.16),.004)],(0,0,1),.4,None,3.)
def isl(P_,z,top,um,side='zb_white'):
    for g in polys(P_):
        flat(top,g,z,True,.4,um);q=np.array(orient(g).exterior.coords)
        for a,b in zip(q,q[1:]):
            if np.hypot(*(b-a))>.02:wall(side,a,b,ZY,z,nrm_out(a,b),.4,3.,False)
isl(ISL,.0,'zu_beige',3.6);isl(RB.difference(PIT),.12,'zu_beige',3.6);isl(PLT,.16,'zt_ivy',1.8);cover(PLT.buffer(-.3),lambda u,v:0*u+.18,'zt_ivy',7.,.2,.12,31)
for i,(u,v) in enumerate(((-33.,-117.),(-26.,-114.),(-19.,-112.5),(-27.,-119.8))):clump(('zt_leaf','zt_leaf2')[i%2],(*C(u,v),.6),.9,.7,260,np.random.default_rng(70+i),.13)
# 3층에서 올라오는 경사로와 지붕(점군: 지붕 18.1, 경사 12.1%)
zr=lambda u,v:ZY-np.clip((np.asarray(u,float)+37.2)*.1205,0,9)
gflat('zb_road',box(-37.2,-106.,.4,-99.),zr,0,.4,8.);wall('zb_wpan',(-37.2,-99.),(.4,-99.),-4.9,.12,(0,-1),.3,3.6,False);wall('zb_wpan',(-37.2,-106.),(.4,-106.),-4.9,.12,(0,1),.3,3.6,False);wall('zb_blk',(.4,-106.),(.4,-99.),-6.,.12,(-1,0),.5,3.,False)
q4('zb_white',[(-37.2,-102.45,ZY+.012),(-24.,-102.45,float(zr(-24.,0))+.012),(-24.,-102.6,float(zr(-24.,0))+.012),(-37.2,-102.6,ZY+.012)],(0,0,1))
canopy(box(-38.2,-109.2,1.5,-98.4),4.2,5.2,'zb_cpan',3.6,.3)
for v,h in((-98.7,1),(-108.7,-1)):wall('zb_wpan',(-29.,v),(.9,v),.1,4.2,(0,h),.3,(3.6,3.6),False);wall('zb_wpan',(-29.,v-.3*h),(.9,v-.3*h),.1,4.2,(0,-h),.3,(3.6,3.6),False);wall('zb_wpan',(-29.,v-.3*h),(-29.,v),.1,4.2,(-1,0),.3,3.6,False)
wall('zb_wpan',(.9,-108.7),(.9,-98.7),.1,4.2,(1,0),.3,(3.6,3.6),False)
for u in(-36.8,):
    for v in(-98.9,-108.4):bx('zb_wpan',u-.5,u+.5,v-.35,v+.35,.1,4.2,'NSEW',.3,3.6)
for u in np.arange(-34,0,4.):dlw(u,-102.5,4.2,1,.14)
bx('zb_dk',-36.,-34.6,-98.42,-98.3,2.2,2.9,'NEWTD');bx('zb_orl',-38.32,-38.2,-105.6,-99.4,4.35,4.6,'WTD')
# 큰길에서 보이는 것처럼: 마당의 글자와 선
def ypaint(k,u,v,deg,w):
    with frame((u,v),deg):
        h=w*.5;a=AB[k];q4('zb_white',[(-.1,-w,ZY+.004),(.0,-w,ZY+.004),(.0,w,ZY+.004),(-.1,w,ZY+.004)],(0,0,1))
for h_ in(1,-1):wall('zb_wpan',(32.32+.02*h_,-92.05),(32.32+.02*h_,-91.15),0,3.2,(h_,0),.3,3.6)
solid((-38.,-143.6),(-36.9,-143.6),-.5,2.)
for a,b,o,L,wk in EDG:
    if wk:solid(a+o*.03,b+o*.03,-.5,1.9)
# ---------- 정류장: 톱니 모양 가장자리
BAYS=[];m0=lambda a,b:(a[1]+b[1])/2
for a,b,o,L,wk in EDG:
    if not wk or L<9. or (o[1]>.5 and m0(a,b)<-100):
        if wk:bfence(a+o*.10,b+o*.10)
        continue
    m=(a+b)/2
    if o[0]>.8:continue
    k=('C',) if o[1]>.5 else ('A',) if o[1]<-.5 else ('D',)
    if k[0]=='C' and m[0]>12 or k[0]=='A' and m[1]<-137 :
        bfence(a+o*.10,b+o*.10);continue
    nose=dict(C=b if b[0]>a[0] else a,A=a if a[0]<b[0] else b,D=a if a[1]>b[1] else b)[k[0]];tail=b if nose is a else a;BAYS.append((k[0],nose,tail,o,m))
nm={}
for t,ks,key in(('C',('C9','C8','C7'),lambda q:q[4][0]),('A',('A1','A2','A3'),lambda q:q[4][0]),('D',('D10','D11','D12'),lambda q:-q[4][1])):
    r=sorted([q for q in BAYS if q[0]==t],key=key);print(t,len(r),[tuple(np.round(q[4],1)) for q in r])
    for n_,q in zip(ks,r[:3]):nm[n_]=q
def baysign(b,p,d,o):
    """울타리의 큰 번호판(안팎)"""
    q=p+o*.06
    for s,hh in((1,o),(-1,-o)):
        r=q+hh*.03;u0=r-d*.72;u1=r+d*.72;P_=[(*u0,.30),(*u1,.30),(*u1,.82),(*u0,.82)]
        N_=np.array([-d[1],d[0]]);fl_=N_@hh<0;a=AB[b];uv=[(a[0],a[3]),(a[2],a[3]),(a[2],a[1]),(a[0],a[1])] if fl_ else [(a[2],a[3]),(a[0],a[3]),(a[0],a[1]),(a[2],a[1])];q4('zb_at',P_,(*hh,0),None,uv)
for b,(t,nose,tail,o,m) in nm.items():
    d=(tail-nose);L=np.hypot(*d);d/=L;e=o*.10;P_=lambda s:nose+d*s+e
    bfence(P_(.0),P_(1.0));belt(P_(1.05),P_(2.75));bfence(P_(2.8),P_(L));baysign(b,P_(4.2),d,o);h=np.array(o)
    dd={(0,1):'N',(0,-1):'S',(-1,0):'W'}[tuple(int(round(x)) for x in o)];tp=P_(3.4)+h*.55;totemb(tp[0],tp[1],{'N':'W','S':'E','W':'N'}[dd] if 1 else dd,b);dm={'N':'E','S':'W','W':'N'}[dd]
    q=P_(2.0)+h*1.7;hb(q[0],q[1],dm,'b'+b,1.5,2.55,cz(*q));q=P_(1.9)+h*.75;fl('f'+b,q[0],q[1],{'N':'S','S':'N','W':'E'}[dd],.9);q=P_(5.5)+h*2.0;fl('f'+b,q[0],q[1],dm,.75)
    strip('zb_tac',tuple(P_(1.95)+h*.3),tuple(P_(1.95)+h*1.35),.6,cst(0),.6,dz=.006,res=.6)
    w=P_(L*.5)-h*2.;g=np.degrees(np.arctan2(-d[1],-d[0]))
    if b in('C8','D11','A1','A3','C7'):
        c_=nose+d*6.7-h*1.52;coach(c_[0],c_[1],g,('C8','D11','A1','A3','C7').index(b)%4 if b!='C7' else 1,ZY)
for u,v,g,k in((-12.4,-116.2,58.,0),(-.4,-117.4,58.,1),(-3.6,-90.4,1.,3),(9.6,-90.6,1.,1)):coach(u,v,g,k,ZY)                      # 점군에 찍힌 버스 자리
# 마당의 흰 선
for q in(((-46.,-88.),(-46.,-128.)),((-34.,-86.5),(12.,-86.8)),((-30.,-125.6),(14.,-125.9)),((23.5,-84.),(23.5,-126.))):dline('zb_white',q,.14,ZY+.006)
for u,v,d in((-46.8,-104.,90),(-8.,-85.4,0),(24.6,-104.,-90),(-6.,-126.8,180)):
    with frame((u,v),d):q4('zb_white',[(-2.4,-.08,ZY+.006),(1.,-.08,ZY+.006),(1.,.08,ZY+.006),(-2.4,.08,ZY+.006)],(0,0,1));q4('zb_white',[(1.,-.45,ZY+.006),(2.3,-.02,ZY+.006),(2.3,.02,ZY+.006),(1.,.45,ZY+.006)],(0,0,1))
# ---------- 동쪽 B 승차장: 대합실 문 앞
EB=29.5
for b,(a_,b_) in zip(('B6','B5','B4'),DW[:3]):
    v=(a_+b_)/2;belt((EB+.1,v+.95),(EB+.1,v-.95));baysign(b,np.array([EB+.0,v-2.9]),np.array([0.,1.]),np.array([1.,0.]));totemb(EB+.62,v+1.7,'N',b);F=FR(32.12,v,'W',0);ab(F,b,0,2.72,1.7,.61,-.06,True);F.box('zb_B',-1.3,1.3,-.05,0,2.62,3.42,'xXyzZ');G_=FR(32.52,v,'E',0);G_.box('zb_B',-1.3,1.3,-.05,0,2.45,3.05,'xXyzZ');ab(G_,b,0,2.5,1.4,.50,-.06,True);hb(37.,v,'E','b'+b,1.4,2.2,HC4) if b!='B5' else None;fl('f'+b,31.,v,'E',.9)
ve=[-80.4]
for a_,b_ in DW[:3]:v=(a_+b_)/2;ve+=[v+1.,v-1.]
ve+=[-131.6]
for a,b in zip(ve[::2],ve[1::2]):bfence((EB+.12,a),(EB+.12,b))
for v in(-116.,-85.):coach(26.9,v,-90.,2 if v<-100 else 0,ZY)
# ---------- 기둥(실내지도)과 섬의 네모 기둥
AR=box(-62,-160,62,-69);cols=[]
for k in PL:
    if not k.startswith(('4Fi','4outFi')):continue
    q=np.array(PL[k][0]);u,v=(q.min(0)+q.max(0))/2;w=np.ptp(q[:,0]);cols.append((u,v,w,len(q)))
seen=[]
for u,v,w,n in cols:
    if any(np.hypot(u-a,v-b)<.3 for a,b in seen):continue
    seen.append((u,v));z1=cz(u,v)
    if n<=6:                                                                              # 네모 기둥
        inh=HALL.buffer(.3).contains(Point(u,v)) and u>40;a=w/2+.06;yd=YB.contains(Point(u,v));z0=ZY if yd else 0;z1=HE+.6 if yd else z1
        if not(yd or WALKW.buffer(.7).contains(Point(u,v)) or HALL.buffer(.7).contains(Point(u,v))):continue
        bx('zb_wood' if inh else 'zb_wpan',u-a,u+a,v-a,v+a,z0,z1,'NSEW',.2,(2.4,2.4) if inh else (3.6,3.6),True);bx('steel',u-a-.01,u+a+.01,v-a-.01,v+a+.01,z0,z0+.12,'NSEWT');sol(box(u-a-.02,v-a-.02,u+a+.02,v+a+.02)) if not yd else None
    elif WALKW.contains(Point(u,v)):
        C_='C' if v>-76.5 and v<-73.5 else 'D' if u>-55.4 and v>-140 and u<-50 else 'A' if v>-136 and v<-134 and u>-39 else None
        rcol(u,v,z1,.20 if C_ else .17,'zb_'+C_ if C_ else 'zb_white')
# ---------- 외곽 벽과 창
def wfn(s,n,a,b):
    if YB.buffer(.2).contains(Point(s,n)) or GAP58.buffer(.05).contains(Point(s,n)):return None
    L=np.hypot(*(b-a));z=cz(s,n);d=(b-a)/L;hv=(-d[1],d[0])
    if HALL.buffer(.25).contains(Point(s,n)) or STORE.buffer(.1).contains(Point(s,n)) and s<54.9:
        if s<33:return None
        if abs(n+74.2)<.4 and 35.9<s<41.4 and L>3 or abs(n+140.8)<.3 and 36<s<44 :return None
        return ('zb_wpan',(3.6,3.6),0,z)
    if KW.buffer(.1).contains(Point(s,n)) or abs(s-30.67)<.1 and -150.1<n<-145.2 or abs(n+119.)<.12 and 56.2<s<59.8:return None                # 에스컬레이터 꼭대기
    if abs(n+144.95)<.05 and -47.1<s<-30.8:return ('zb_wpan',(3.6,3.6),0,1.15)
    if PLN.buffer(.1).contains(Point(s,n)):return None
    if WELL.buffer(.15).contains(Point(s,n)):return None
    if LND4.buffer(.06).contains(Point(s,n)) and s<-36.5:return None
    if n>-70.7 and L>5:winwall(a,b,hv,z,full=s<-24 or s>14.5) if s>14.5 or 1 else None;return None
    if s<-57.2 and n<-90.6 and L>3 and hv[0]>.6:winwall(a,b,hv,z);return None
    if -160<n<-141. and s<-52 and L>3:winwall(a,b,hv,z);return None
    if n<-152.2 and n>-152.8 and L>4 and s<17:winwall(a,b,hv,z,sill=1.1,dep=.35);return None
    return ('zb_wpan',(3.6,3.6),0,z)
rngw(WALKW,wfn)
# 동쪽 에스컬레이터 통로: 3층 천장 위로 벽과 천장이 없어 하늘이 보이던 곳을 둘러 막음(높이는 옆 천장과 같게, 추정)
for a,b,h in(((55.9,-119.2),(55.9,-109.),(1,0)),((60.2,-119.2),(60.2,-109.),(-1,0)),((55.9,-109.),(60.2,-109.),(0,-1))):wall('zb_wpan',a,b,-.02,3.3,h,.3,3.6,False)
for a,b,h in(((55.8,-119.2),(55.8,-108.9),(-1,0)),((60.3,-119.2),(60.3,-108.9),(1,0)),((55.8,-108.9),(60.3,-108.9),(0,1))):wall('zb_wpan',a,b,-2.23,3.9,h,.4,3.6,False)
flat('zb_cpan',box(55.9,-119.25,60.2,-109.),3.3,False,.25,3.6);flat('zt_roof',box(55.8,-119.2,60.3,-108.9),3.9,True,1.,4.);[dlw(58.05,v,3.3,8) for v in(-117.,-113.,-110.4)]
# 화단과 버스 마당 사이: 마당 쪽에서 벽 뒤가 비쳐 보이던 것을 양쪽 면이 있는 낮은 담으로 바꿈(높이는 옆 화단과 같게, 추정)
wall('zb_wpan',(-46.9,-144.7),(-31.,-144.7),-1.,1.15,(0,1),.3,3.6,False);flat('zb_white',box(-47.,-144.95,-30.9,-144.7),1.15,True,.3,3.)
# 대합실 북쪽·남쪽 문 둘레의 바깥 벽
for a,b,n,h in((35.6,36.06,-74.1,1),(40.06,41.3,-74.1,1),(36.,38.,-141.,-1),(40.2,43.8,-141.,-1)):wall('zb_wpan',(a,n),(b,n),0,3.3 if n<-100 else HE,(0,h),.2,3.6)
# 대합실의 유리벽(서쪽)
def glz(a,b,z1,doors=()):
    """유리벽. a->b는 남북 방향. doors: (북, 남)"""
    u=a[0];cu=[a[1]]+[x for d in doors for x in d]+[b[1]]
    for p,q in zip(cu[::2],cu[1::2]):
        for r,t in split((u,p),(u,q),1.35):
            for s in(1,-1):q4('kglasst',[(u+.012*s,r[1],.1),(u+.012*s,t[1],.1),(u+.012*s,t[1],z1),(u+.012*s,r[1],z1)],(s,0,0))
            bx('zb_hub',u-.05,u+.05,r[1]-.03,r[1]+.03,0,z1,'NSEW')
        for z in(.05,2.35):bx('zb_hub',u-.045,u+.045,q,p,z-.05,z+.05,'EWTD')
        solid((u,p),(u,q),0,3.);sol(box(u-.05,q,u+.05,p))
    for n,s in doors:
        bx('zb_hub',u-.09,u+.09,s,n,2.3,2.5,'EWDT')
        for r,t in((n,n-.5),(s+.5,s)):
            for k in(1,-1):q4('kglasst',[(u+.07+.01*k,r,.05),(u+.07+.01*k,t,.05),(u+.07+.01*k,t,2.3),(u+.07+.01*k,r,2.3)],(k,0,0))
            bx('zb_hub',u+.05,u+.09,t-.0,t+.04,.0,2.3,'NSEW')
        for k in(1,-1):q4('kglasst',[(u+.012*k,n,2.5),(u+.012*k,s,2.5),(u+.012*k,s,z1),(u+.012*k,n,z1)],(k,0,0))
glz((32.32,-92.),(32.32,-136.1),HC4,DW)
bx('zb_white',32.1,32.5,-136.1,-92.,HC4-.02,HE+.6,'W',.3,3.)
# ---------- 천장과 지붕
COR=lambda *b:box(*b)
canopy(PG([(-59.6,-69.85),(15.5,-70.1),(15.5,-78.7),(-49.6,-78.7),(-49.6,-79.3),(-57.8,-79.3),(-57.6,-75.1)]).difference(KW if 0 else box(0,0,1,1)),HN,HN+.5)
canopy(PG([(-57.8,-79.3),(-49.6,-79.3),(-49.6,-143.5),(-46.,-145.),(-31.,-145.),(-31.,-152.6),(-53.2,-152.6),(-57.8,-141.3)]).difference(PLN),HW,HW+.42)
flat('zb_cpan',WALKW.intersection(box(-70,-152.7,-49.6,-79.3)).buffer(.12,join_style=2).difference(PG([(-57.8,-79.3),(-49.6,-79.3),(-49.6,-152.6),(-53.2,-152.6),(-57.8,-141.3)])).difference(PLN),HW,False,.25,3.6)      # 휜 벽과 곧은 천장 사이에 남던 틈
canopy(box(-38.4,-144.95,15.5,-130.9).difference(box(-46,-150,-31,-143.6)),HA,HA+.45);canopy(box(-31.,-152.7,15.5,-144.95).difference(WELL.buffer(.2)),HS,HS+.45);canopy(box(-37.,-157.5,-27.6,-152.6),HS,HS+.9,um=3.6)
fins((-49.6,-78.7),(15.4,-78.7),(0,-1),HN+.2);fins((-49.6,-79.6),(-49.6,-143.),(1,0),HW+.2);fins((-38.,-130.9),(15.4,-130.9),(0,1),HA+.2)
flat('zb_cpan',box(15.5,-137.2,32.2,-74.05),HE+.6 if 0 else HE,False,.25,3.6);flat('zb_cpan',box(15.5,-74.05,61.,-70.),HE,False,.25,3.6);flat('zb_cpan',box(32.2,-74.3,61.,-74.05),HE,False,.25,3.6);flat('zb_cpan',W12.intersection(box(15.4,-157,62,-136.)).difference(box(28,-137.2,32.4,-136)),3.3,False,.25,3.6);flat('zb_cpan',W12.intersection(box(54.8,-136.,62,-110)),3.3,False,.25,3.6);wall('zb_wpan',(15.5,-137.2),(32.2,-137.2),3.3,HE,(0,1),.3,3.6,False)
flat('zb_cpan',box(15.4,-150.1,30.8,-145.2),3.3,False,.25,3.6);flat('zt_roof',box(15.4,-150.1,30.8,-145.2),3.9,True,1.,4.);[dlw(u,v,3.3,8) for u in(20.,24.,28.) for v in(-146.6,-148.8)]
CS=[g for g in((43.9,-143.8,48.1,-131.8),)];flat('zb_grid',HALL.difference(box(43.7,-144.,48.2,-131.7)),HC4,False,.14,2.4)
wall('zb_slat',(15.5,-75.),(15.5,-157.),HE,13.4,(-1,0),.5,(2.4,2.4),False,step=8.);flat('zt_roof',box(15.5,-157,59.5,-70.7),13.4,True,1.5,4.) if 0 else None
# 등
for u in np.arange(-56,15,3.6):
    for v in(-72.4,-76.8):dlw(u,v,HN,1)
for v in np.arange(-82,-150,-3.6):
    for u in(-56.,-52.2):dlw(u,v,HW,1)
for u in np.arange(-36,15,3.6):dlw(u,-134.8,HA,1);dlw(u,-150.8,HS,8 if u>-30 else 1)
for v in np.arange(-82,-135,-3.6):dlw(30.8,v,HE,8);dlw(24.,v,HE,1);dlw(18.4,v,HE,1)
for u in np.arange(18,60,3.4):dlw(u,-72.2,HE,8);dlw(u,-150.8 if u<47 else -147.4,3.3,8) if u>16 else None
for v in np.arange(-119,-146,-3.4):dlw(58.,v,3.3,8)
for u in(20.,20.2):dlw(u,-141.,3.3,8)
hb_=HALL.buffer(-.5)
for u in np.arange(33.7,57,2.4):
    for v in np.arange(-75.9,-144,-3.6):
        if hb_.contains(Point(u,v)) and not box(43.6,-144,48.3,-131.6).buffer(.4).contains(Point(u,v)):q4('zb_lamp',[(u-.29,v-.29,HC4-.006),(u+.29,v-.29,HC4-.006),(u+.29,v+.29,HC4-.006),(u-.29,v+.29,HC4-.006)],(0,0,-1));LAMPS.append((*C(u,v),HC4-.1,8))
        elif hb_.contains(Point(u,v+.6)):pass
for i,(u,v) in enumerate(((35.5,-79.),(39.,-88.8),(35.1,-101.),(41.5,-108.6),(38.3,-119.),(46.,-126.),(52.5,-122.))):q4('zb_dk',[(u-.29,v-.29,HC4-.005),(u+.29,v-.29,HC4-.005),(u+.29,v+.29,HC4-.005),(u-.29,v+.29,HC4-.005)],(0,0,-1));p=C(u+1.2,v+1.2);(PR.smoke,PR.speaker,PR.cctv)[i%3](B,p[0],p[1],HC4)
exec(compile(open(TD+'/hall4.py').read(),'hall4.py','exec'),globals())
# ---------- 유도 블록과 의자(승차장)
tacb([(-55.2,-79.),(-55.2,-141.),(-50.,-150.8),(30.,-150.8)]);tacb([(-49.,-74.),(-46.,-73.4),(-26.,-73.4),(11.,-73.4),(37.6,-72.4),(37.6,-74.4)]);tacb([(-49.,-74.),(-55.2,-79.)]);tacb([(-34.,-136.3),(14.,-136.3),(24.,-136.),(30.8,-134.4),(30.8,-82.)]);tacb([(30.8,-134.1),(32.2,-134.1)])
for u in(-33.5,-27.,-20.5,-12.,-5.,2.,9.):bench((u+1.6,-71.75) if 0 else (u,-71.45),(u+4.4,-71.45),'zt_cumaru',.44,.43,'zt_cumaru')
for v in(-94.,-101.5,-109.5,-120.,-128.):bench((-56.55,v-3.),(-56.55,v),'zb_blue')
for u in(-24.,-14.,-2.,10.):bench((u,-151.75),(u+3.,-151.75),'zb_blue')
for u,v,d,k in((-46.,-72.6,'E','wait'),(-36.,-73.2,'W','dn3'),(-10.,-73.,'E','wait'),(16.8,-73.,'E','wait'),(-55.,-118.5,'S','dn3'),(-55.,-88.,'N','wait'),(-40.,-150.6,'E','dn2'),(-20.,-150.6,'E','dn3'),(12.5,-150.2,'W','dn3'),(20.5,-150.4,'W','wait'),(31.,-88.,'N','wait'),(26.5,-135.4,'E','wait')):hb(u,v,d,k,2.7 if k!='wait' else 2.6,2.55,cz(u,v))
# 우물(3층이 내려다보이는 곳)과 에스컬레이터 둘레
grail([(-24.95,-144.7),(-24.95,-148.95),(7.95,-148.95)],cst(0),1.15,step=1.6);sol(box(-25.05,-148.98,8.,-148.88));sol(box(-25.02,-148.9,-24.9,-144.6));grail([(8.05,-148.95),(8.05,-148.15)],cst(0),1.15);grail([(8.05,-144.95),(8.05,-144.62)],cst(0),1.15)
for a,b in(((-31.,-143.95),(17.7,-143.95)),((-31.,-144.6),(17.7,-144.6))):wall('zb_wpan',a,b,-6.2 if 0 else -.3,1.15,(0,1 if a[1]>-144 else -1),.3,3.6,True)
q4('zb_white',[(-31.,-143.95,1.15),(17.7,-143.95,1.15),(17.7,-144.6,1.15),(-31.,-144.6,1.15)],(0,0,1),.3)
bed(PLN,.5,'zb_white',3.,'zt_ivy',cov=10.,seed=44,zmin=0.,zg=lambda u,v:0.);[thin(u,-146.6 if u>-38 else -146.4,2.6,.8,410+int(-u),'zt_leaf2',.45,170,4) for u in(-48.,-44.,-40.,-35.5)]
kb=box(-48.4,-72.3,-37.4,-70.75);grail([(-47.9,-72.35),(-37.35,-72.35),(-37.35,-70.7)],cst(0),1.15);sol(box(-48.0,-72.4,-37.4,-72.3));sol(box(-37.4,-72.35,-37.3,-70.0))
# 실내지도의 네모(u -40..-38.2)는 길을 막아, 남쪽 0.7m만 두고 지나가게 했다(추정)
for g in(box(-44.6,-73.04,-36.86,-72.4),box(-39.98,-75.03,-38.19,-74.35)):bx('zb_wpan',*[g.bounds[i] for i in(0,2,1,3)],0,2.4,'NSEWT',.3,3.6,True);sol(g)
exec(compile(open(TD+'/route4.py').read(),'route4.py','exec'),globals())

NR=[box(30.,-150.,30.7,-145.2),box(7.9,-148.4,8.1,-144.6),box(-48.4,-72.3,-48.2,-70.8),box(56.3,-119.1,59.7,-118.9)]
WALKA=unary_union([WALKW,HALL,STORE,box(32.2,-135.1,32.6,-133.),*[box(32.1,b,32.7,a) for a,b in DW],box(36.06,-74.5,40.06,-74.),box(38.,-141.2,40.2,-140.6),box(50.5,-132.,54.8,-131.5)]).difference(box(-25.,-148.9,8.,-144.62)).buffer(.02,join_style=2).buffer(-.02,join_style=2)
WALKA=max(polys(WALKA),key=lambda p:p.area);ENV=(37.,-112.) if os.environ.get("ENVY")!="1" else (-54.6,-112.)
