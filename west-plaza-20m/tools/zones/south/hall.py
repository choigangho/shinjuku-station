"""신남쪽 개찰구 쪽(2층): 차양 아래 보도, 고슈카이도 개찰구, 개찰구 안쪽 콩코스, 신남쪽·타워 쪽 개찰구, 승강장으로 내려가는 계단"""
HC=3.75;HCF=4.05;HG=3.90;HCAN=4.05;ZB=-7.05                                               # 나무 천장, 움푹한 천장, 개찰구 앞 천장(사진 각도로 계산), 승강장까지 높이(점군과 계산)
S0=1.2;RUN=12.9;NST,LD=36,1.68;SBT=S0+RUN;END=17.4
def slab(s0,s1,n0,n1,z0,z1,mat,um,res=.16,up=False,col=False):
    for p,q in split((s0,0),(s1,0),3.):
        z=lambda v:z0+(z1-z0)*(v-s0)/(s1-s0);q4(mat,[(p[0],n0,z(p[0])),(q[0],n0,z(q[0])),(q[0],n1,z(q[0])),(p[0],n1,z(p[0]))],(0,0,1 if up else -1),res,None,um,col)
def shaft(name,o,deg,w,lanes,esc,hs=3.0):
    """벽 사이로 내려가는 계단·에스컬레이터. s가 내려가는 방향. 아래 끝은 임시 벽(OPEN=name이면 트임)"""
    h=w/2;BELT[0]='zu_belt';shut=name not in OPEN;end=END if shut else 15.4
    with frame(o,deg):
        flat('zu_dark',box(0,-h,S0,h),0,True,.14,3.6,True);flat('zu_ceilg',box(0,-h,S0,h),hs,False,.2,3.)
        slab(S0,SBT,-h,h,hs,hs+ZB,'zu_ceilg',3.);fb=box(SBT,-h,end,h);flat('zu_dark',fb,ZB,True,.18,3.6,True);flat('zu_ceilg',fb,hs+ZB,False,.2,3.)
        sl=-ZB/RUN;*_,pz,PZ=flight2(S0,RUN,ZB,NST,LD);                                    # 계단은 36단(실제 높이 5.80m를 약 16.1cm로 나눈 계산값)과 참 1.68m(추정)
        lo=lambda s:-.35+min(0,-(s-S0)*sl)-.35;hi=lambda s:hs+min(0,-(s-S0)*sl)
        for n,hd in((-h,1),(h,-1)):
            wall('zu_mint',(0,n),(S0,n),0,hs,(0,hd),.12,(1.8,3.2));slope_wall('zu_mint',S0,SBT,n,hd,lo,hi,um=(1.8,3.2),zr=0,collide=True);wall('zu_mint',(SBT,n),(end,n),ZB,ZB+hs,(0,hd),.14,(1.8,3.2))
        V=M([(S0,-h,-1.),(SBT+.5,-h,ZB-.3),(SBT+.5,h,ZB-.3),(S0,h,-1.)]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))
        V=M([(SBT,-h,ZB-.02),(end+.1,-h,ZB-.02),(end+.1,h,ZB-.02),(SBT,h,ZB-.02)]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))
        if shut:wall('zu_mint',(end,-h),(end,h),ZB,ZB+hs,(-1,0),.16,(1.8,3.2))
        for a,b in lanes:
            stairs2(S0,RUN,a,b,ZB,NST,LD);pt=[(S0-.35,0),*PZ,(SBT+.35,ZB)]
            for n,sd in((a,1),(b,-1)):
                if min(abs(n+h),abs(n-h))<.05:rail(pt,n,sd)
            q4('bdots',[(S0-.42,a+.05,.006),(S0-.12,a+.05,.006),(S0-.12,b-.05,.006),(S0-.42,b-.05,.006)],(0,0,1),um=.3,sub=(1,6));LANES.append((name,[[*C(S0-.7,(a+b)/2),0],[*C(SBT+1.6,(a+b)/2),ZB]]))
        for c in esc:
            L=escal(1.75,1,c,0,ZB);LANES.append((name,[[*C(.1,c),0],[*C(1.75+L+1.2,c),ZB]]));e=1.75+L
            q4('bdots',[(-.45,c-.5,.006),(-.15,c-.5,.006),(-.15,c+.5,.006),(-.45,c+.5,.006)],(0,0,1),um=.3,sub=(1,4))
            for q in(-1,1):solline(.7,e+1.1,c+q*.6325-.13,c+q*.6325+.13)
            for q in(-1,1):
                n=c+q*.765
                if abs(abs(n)-h)>.03:slope_wall('steel',S0-.2,SBT+1.3,n,q,lambda s:max(ZB-.02,-(s-S0)*sl-.95),lambda s:max(ZB+.02,min(0,-(s-1.75)*.5774)-.02),.2)
        if len(esc)==2 and not lanes and abs(esc[1]-esc[0])>1.6:                                 # 두 에스컬레이터 사이의 비탈판
            a,b=min(esc)+.765,max(esc)-.765;q4('steel',[(S0-.45,a,.90),(1.75,a,.90),(1.75,b,.90),(S0-.45,b,.90)],(0,0,1),.2);q4('steel',[(1.75,a,.90),(e,a,ZB+.90),(e,b,ZB+.90),(1.75,b,.90)],(.5,0,1),.2,None,1.,False,0.,(4,1));q4('steel',[(.70,a,0),(.70,b,0),(.70,b,.9),(.70,a,.9)],(-1,0,0),.1);solid((.7,a),(.7,b),0,2.);q4('steel',[(e+1.05,a,ZB),(e+1.05,b,ZB),(e+1.05,b,ZB+.9),(e+1.05,a,ZB+.9)],(1,0,0),.1);q4('steel',[(e,a,ZB+.9),(e+1.05,a,ZB+.9),(e+1.05,b,ZB+.9),(e,b,ZB+.9)],(0,0,1),.2)
        for s in np.arange(2.4,end-1,3.2):
            zc=hi(s+.3);L_=.62
            q4('zu_trough',[(s-.3,-.55,hi(s-.3)-.02),(s+.3,-.55,hi(s+.3)-.02),(s+.3,.55,hi(s+.3)-.02),(s-.3,.55,hi(s-.3)-.02)],(0,0,-1))
            for y in(-.3,.3):LAMPS.append((*C(s,y),hi(s)-.10,3))
        for s in(4.4,8.6):
            for n,d in((-h,'N'),(h,'S')):F=FR(s,n,d,pz(s) if lanes else -(s-S0)*sl);F.box('steel',-.42,.42,-.02,0,1.1,2.2,'xXyzZ');sign(F,'poster%d'%(int(s*3)%4),0,1.13,.72,1.01,-.024)
        out(PG([(-.05,-h+.04),(end,-h+.04),(end,h-.04),(-.05,h-.04)]));rsd(0,True,box(S0,-h-.01,SBT+.35,h+.01));rsd(ZB,False,box(SBT+.35,-h-.01,end+.05,h+.01))
VN=-89.2
#        이름    가운데(u,v)    방향  폭   계단        에스컬레이터 (자리: OSM 방을 실내지도에 맞춘 것)
NS=[('p1516',(-54.85,VN),90,3.1,[],[-.77,.77]),('p1314',(-40.45,VN),90,3.1,[],[-.77,.77]),('p1112',(-27.80,VN),90,3.1,[],[-.77,.77]),('p910',(-15.85,VN),90,3.1,[],[-.77,.77]),('p78',(2.35,VN),90,3.1,[],[-.77,.77]),('p34',(34.6,VN),90,3.1,[],[-.77,.77]),('p12',(50.3,VN),90,3.1,[],[-.77,.77])]
SO=[('p56',(15.65,-105.2),-90,3.1,[(-1.55,1.55)],[]),('p34s',(34.2,-105.2),-90,3.0,[(-1.5,1.5)],[])]
for a in NS+SO:shaft(*a)
# ==================== 콩코스 외곽(실내지도 2층과 OSM 방). 벽은 모두 이 선을 따른다
GH=(-13.9,.4);WC=-97.6;G1=((-10.3,-79.05),(-2.3,-79.05));G2=((-8.6,-125.6),(-.8,-125.6));G3=((48.3,-100.3),(48.3,-106.1))
ring=[(-57,VN)]
for nm,o,_,w,*_x in NS[:4]:ring+=[(o[0]-w/2,VN),(o[0]+w/2,VN)]
ring+=[(GH[0],VN),(GH[0],-84.2),(-11.9,-84.2),(-11.9,-80.8),(-10.3,-80.8),(-10.3,-79.05),(-2.3,-79.05),(.4,-79.4),(GH[1],VN),(.8,VN),(3.9,VN),(16.8,VN),(16.8,-90.3),(33.,-90.3),(33.,VN),(33.05,VN),(36.15,VN),(48.75,VN),(51.85,VN),(53.5,VN),(53.5,-99.),(48.3,-99.),(48.3,-106.1),(44.5,-106.1),(42.8,-107.6),(42.8,-123.3),(53.4,-123.3),(53.4,-128.6),(24.7,-128.6),(24.7,-128.),(-.8,-128.) if 0 else (.6,-128.6),(-.8,-127.4),(-.8,-125.6),(-8.6,-125.6),(-8.6,-117.2),(-14.4,-117.2),(-18.6,-117.2),(-18.6,-99.3),(-21.1,WC),(-57,WC)]
CON=PG(ring);assert CON.is_valid,CON
MID=PG([(-3.,-105.2),(14.1,-105.2),(17.2,-105.2),(32.7,-105.2),(35.7,-105.2),(35.7,-119.4),(-1.6,-119.4),(-3.,-118.)])
EVS=[(13.7,-101.6,3.8,4.3),(32.8,-100.7,3.9,4.3),(48.6,-99.,0,0)];EV=[box(a,b,a+w,b+h) for a,b,w,h in EVS[:2]]
PIL=[(-10.9,-83.4),(-6.9,-93.6+2.),(-13.4,-99.6),(-6.9,-99.6),(5.6,-98.6),(24.4,-98.6),(41.6,-98.6),(-14.6,-107.6),(-6.9,-107.6),(-14.6,-114.4),(-6.9,-114.4),(8.,-124.),(20.5,-124.),(33.,-124.),(39.2,-107.2)]
PIL[1]=(-7.2,-92.3);PR2=.62;PB=[box(u-PR2,v-PR2,u+PR2,v+PR2) for u,v in PIL]
BLK=unary_union([MID]+EV+PB);FL=CON.difference(BLK)
# 바닥: 짙은 돌과 밝은 돌길
LP=unary_union([box(-57,-95.9,-13.,-92.6),box(-13.,-97.6,48.3,-94.3),box(-11.6,-125.6,-8.4,-80.8).union(box(-6.0+1.2,-125.6,-3.4,-89.2)) if 0 else box(-11.4,-125.6,-7.9,-84.),box(-7.9,-123.4,53.,-120.6),box(37.6,-123.4,41.,-94.3),box(-13.,-97.6,-9.,-92.6)]).buffer(.01).buffer(-.01).intersection(CON)
flat('zu_dark',CON.difference(LP).difference(MID),0,True,.12,3.6);flat('zu_light',LP.difference(MID),0,True,.12,3.6)
for _g1 in polys(CON.difference(MID)):v,f=tri(_g1);B.col.append(np.c_[C(v[:,0],v[:,1]),np.zeros(len(v))][f])
# 천장: 나무널과 움푹한 회색 판, 가장자리의 밝은 띠. 자리는 사진을 위에서 본 그림으로 펴서 계산(일부 추정)
HGP=box(GH[0]-.1,-89.9,GH[1]+.1,-79.).intersection(CON)
CF=[(-55.4,-47.6,-93.6,-90.2),(-45.4,-38.,-93.6,-90.2),(-35.6,-31.6,-93.6,-90.2),(-29.9,-26.2,-94.,-90.2),(-24.2,-17.1,-93.9,-90.2),(-55.4,-41.,-97.,-94.8),(-39.4,-32.4,-97.,-94.8),(-30.4,-19.4,-97.,-94.8),(-14.6,-9.2,-98.1,-93.4),(-4.9,3.4,-97.4,-93.4),(-4.9,8.4,-92.,-90.2) if 0 else (4.8,11.8,-93.4,-90.2),(7.6,12.4,-97.2,-94.6),(18.2,23.,-97.6,-91.4),(25.6,31.6,-94.4,-91.2),(26.,31.6,-104.4,-96.2),(-1.6,11.6,-104.2,-101.),(18.8,23.4,-104.4,-99.4),(37.6,47.2,-93.2,-90.2),(43.4,47.4,-104.8,-95.6) if 0 else (38.4,47.2,-105.,-100.6),(43.4,52.2,-97.,-94.6),(-17.4,-9.4,-105.2,-101.),(-17.4,-9.4,-112.8,-109.),(-17.4,-9.4,-116.4,-115.2),(-5.4,-3.6,-116.,-102.),(-7.4,2.6,-124.6,-120.6),(4.6,17.8,-123.,-120.2),(19.8,31.8,-123.,-120.2),(4.6,17.8,-127.8,-125.2),(19.8,31.8,-127.8,-125.2),(36.4,42.2,-112.6,-108.4),(36.4,42.2,-119.6,-114.6),(36.6,52.4,-127.8,-124.8)]
CFP=[]
for u0,u1,v0,v1 in CF:
    g=box(u0,v0,u1,v1)
    if CON.difference(MID.union(unary_union(EV))).buffer(-.25).contains(g) and not any(g.intersects(p.buffer(.12)) for p in PB) and not any(g.buffer(.3).intersects(k) for k in CFP) and not g.intersects(HGP):CFP.append(g)
    else:
        q=g.intersection(CON.buffer(-.4)).difference(unary_union([MID.buffer(.4)]+[p.buffer(.3) for p in PB+EV]+[HGP.buffer(.4)]+[k.buffer(.6) for k in CFP]));q=max(polys(q),key=lambda p:p.area,default=None)
        if q is not None and q.area>4 and len(q.exterior.coords)<=5:CFP.append(q)
        else:print('천장 칸 뺌',(u0,u1,v0,v1),None if q is None else round(q.area,1))
CU=unary_union(CFP);CEIL=CON.difference(HGP).difference(MID).difference(unary_union(EV))
flat('zu_wood',CEIL.difference(CU),HC,False,.16,2.4)
for g in CFP:
    a,b,c,e=g.bounds;flat('zu_coff',box(a,b,c,e),HCF,False,.16,2.)
    for p,q,h in(((a,b),(c,b),(0,1)),((a,e),(c,e),(0,-1)),((a,b),(a,e),(1,0)),((c,b),(c,e),(-1,0))):wall('zu_grey',p,q,HC,HCF-.10,h,.2,1.,False);wall('zu_cove',p,q,HCF-.10,HCF,h,None,1.,False)
    w=.20
    for x0,x1,y0,y1 in((a,c,b,b+w),(a,c,e-w,e),(a,a+w,b+w,e-w),(c-w,c,b+w,e-w)):q4('zu_cove',[(x0,y0,HCF-.004),(x1,y0,HCF-.004),(x1,y1,HCF-.004),(x0,y1,HCF-.004)],(0,0,-1))
    for p,q in(((a+.3,b+.3),(c-.3,b+.3)),((a+.3,e-.3),(c-.3,e-.3)),((a+.3,b+.3),(a+.3,e-.3)),((c-.3,b+.3),(c-.3,e-.3))):
        L=np.hypot(q[0]-p[0],q[1]-p[1]);n=max(1,int(round(L/1.5)))
        for i in range(n):LAMPS.append((*C(p[0]+(q[0]-p[0])*(i+.5)/n,p[1]+(q[1]-p[1])*(i+.5)/n),HC-.02,8))
def dl(u,v,z,k=0):
    p=C(u,v);PR.Fr(B,p,(0,-1)).lathe('zu_lampbox',0,0,[(.001,z-.006),(.075,z-.006),(.095,z-.001)],16)
    if k is not None:LAMPS.append((*p,z-.08,k))
flat('zu_ceilg',HGP,HG,False,.14,2.4)
for v in(-80.6,-82.4,-84.6,-86.6,-88.8):
    for u in np.arange(-12.9,.2,1.5):
        if HGP.buffer(-.3).contains(Point(u,v)) and not any(p.buffer(.1).contains(Point(u,v)) for p in PB):dl(u,v,HG,8)
wall('zu_grey',(GH[0],-89.9),(GH[1],-89.9),HC,HG,(0,1),None,1.,False)
WI=CEIL.difference(CU).buffer(-.4)
for u in np.arange(-56,53,2.9):
    for v in np.arange(-128,-89,2.45):
        if WI.contains(Point(u,v)) and not any(p.buffer(.2).contains(Point(u,v)) for p in PB):dl(u,v,HC,1)
for i,(u,v) in enumerate(((-26,-94.4),(-44,-94.4),(-8,-93),(14,-94.),(24.6,-94),(40,-94.3),(-8.3,-104),(-8.3,-118),(12,-124.4),(35,-122.),(46,-94))):
    if WI.contains(Point(u,v)):p=C(u,v);(PR.smoke,PR.speaker,PR.cctv)[i%3](B,p[0],p[1],HC)
# ---------- 벽
NOP=[(o[0]-w/2,o[0]+w/2) for _,o,_,w,*_ in NS]
def wc(s,n,a,b):
    if abs(n-VN)<.02 or abs(n+90.3)<.02:
        if any(p-.02<s<q+.02 for p,q in NOP):return ('zu_panel',(1.8,1.6),(3.0,HC))
        if n>-90. and .4<s<.8:return ('zu_panel',(1.8,1.6))
    if abs(n+79.05)<.02 and -10.3<s<-2.3:return ('zu_panel',(1.8,1.6),(3.5,HG))
    if abs(n+125.6)<.02 and -8.6<s<-.8:return ('zu_panel',(1.8,1.6),(3.2,HC))
    if abs(s-48.3)<.02 and -106.1<n<-99.:return ('zu_panel',(1.8,1.6),(3.2,HC)) if n<-100.3 else ('zu_panel',(1.8,1.6))
    z1=HG if n>-89. else HC
    return ('zu_panel',(1.8,1.6),(0,z1))
r_=list(CON.exterior.coords);i_=[k for k,p in enumerate(r_) if abs(p[0]-48.3)<.01]
CONw=PG([q for p,qn in zip(r_[:-1],r_[1:]) for q in([p,(48.3,-100.3)] if abs(p[0]-48.3)<.01 and abs(p[1]+99.)<.01 else [p])])
ringwalls(CONw,0,HC,wc,.12)
def wm(s,n,h,L):
    if abs(n+105.2)<.02 and (14.1<s<17.2 or 32.7<s<35.7):return None
    return ('zu_panel',(1.8,1.6))
block(MID.difference(unary_union([box(14.1,-119,17.2,-105.1)])) if 0 else MID,HC,wm,None)
SOL.pop();[sol(g) for g in polys(MID.difference(unary_union([box(14.1,-124,17.2,-105.),box(32.7,-124,35.75,-105.)])))]
for a,b in((14.1,17.2),(32.7,35.7)):wall('zu_panel',(a,-105.2),(b,-105.2),3.0,HC,(0,1),.12,(1.8,1.6),False)
# 걸레받이(스테인리스)
for p in(CONw,MID):
    r=orient(p).exterior if p is CONw else orient(p,-1.).exterior;c=np.array(r.coords)
    for a,b in zip(c,c[1:]):
        L=np.hypot(*(b-a))
        if L<.3:continue
        m=(a+b)/2;d=(b-a)/L;h=(-d[1],d[0]);k=wc(m[0],m[1],a,b) if p is CONw else wm(m[0],m[1],h,L)
        if k and (len(k)<3 or k[2][0]==0):q=np.array(h)*.012;wall('steel',a+q,b+q,0,.14,h,None,1.,False)
for i,(u,v) in enumerate(PIL):
    z1=HG if v>-89 else HC;r=PR2;bx('zu_panel',u-r,u+r,v-r,v+r,.14,z1,'NSEW',.10,(1.24,1.6),True);bx('steel',u-r-.012,u+r+.012,v-r-.012,v+r+.012,0,.14,'NSEWT');sol(PB[i])
    for a in(-1,1):
        for b in(-1,1):x,y=sorted((u+a*(r+.006),u+a*(r-.05))),sorted((v+b*(r+.006),v+b*(r-.05)));bx('steel',*x,*y,.14,z1,'NSEW')
    for d,(p,q) in dict(E=(u+r,v),W=(u-r,v),N=(u,v+r),S=(u,v-r)).items():
        j=(i*3+ord(d))%4
        if i in(1,4,6):F=FR(p,q,d,0);F.box('zu_black',-r+.05,r-.05,-.05,0,.14,3.,'xXyZ');F.quad('zu_atlit',(-.52,-.055,2.25),(1.04,0,0),(0,0,.67),uv=AZ['infop'],sub=(2,2));F.quad('zu_atlit',(-.46,-.055,.35),(.92,0,0),(0,0,1.85),uv=AZ['info'],sub=(2,3))
        elif j<2:F=FR(p,q,d,0);F.box('zu_black',-.36,.36,-.03,0,.85,2.25,'xXyzZ',res=.12)
        else:onwall(p,q,d,'poster%d'%((i+j)%4),.95,.72,1.01,True,th=.015)
# 유리 승강기
for (a,b,w,h),g in zip(EVS[:2],EV):
    c,e=a+w,b+h;bx('steel',a-.03,c+.03,b-.03,e+.03,0,.14,'NSEWT');bx('zu_glassd',a,c,b,e,.14,2.6,'NSEW',.12,2.4,True);bx('zu_grey',a-.02,c+.02,b-.02,e+.02,2.6,HC,'NSEWD',.15);sol(g)
    for x in np.arange(a,c+.01,w/3):[bx('steel',x-.03,x+.03,y-.03,y+.03,.14,2.6,'NSEW') for y in(b,e)]
    for y in np.linspace(b,e,4)[1:-1]:[bx('steel',x-.03,x+.03,y-.03,y+.03,.14,2.6,'NSEW') for x in(a,c)]
    F=FR((a+c)/2,e,'N',0);F.box('steel',-.62,.62,-.05,0,0,2.25,'xXyZ',res=.12);F.box('doorg',-.46,-.01,-.07,-.05,.02,2.1,'xXyZ',res=.12);F.box('doorg',.01,.46,-.07,-.05,.02,2.1,'xXyZ',res=.12);sign(F,'ev',0,2.72,1.2,.62,-.03,True)
# ---------- 가게(이름은 지어낸 것): 벽을 파낸 진열 칸 대신 앞으로 조금 나온 유리장과 불 켜진 선반
SHM={'shop1':1,'shop5':1,'shop3':2,'shop4':2}
def shop(a,b,k,z1=2.75,case=True,t0=0.,t1=1.,front=False):
    a,b=np.array(a,float),np.array(b,float);a,b=a+(b-a)*t0,a+(b-a)*t1;L=np.hypot(*(b-a));F=face(a,b,None,0,.1,.1,fr=None);n=max(1,int(round(L/2.6)));w=L/n
    F.box('zu_black',-L/2,L/2,-.10,0,z1,z1+.55,'xXyzZ',res=.14);ww=min(L-.6,3.6);F.quad('zu_atlit',(-ww/2,-.105,z1+.05),(ww,0,0),(0,0,ww*.125),uv=AZ[k],sub=(4,1))
    F.quad('zu_show' if front else 'zu_shelf%d'%SHM.get(k,0),(-L/2,-.02,.12),(L,0,0),(0,0,z1-.12),uv=(0,.02,L/5.2,1),sub=(max(2,int(L/1.2)),3));F.box('steel',-L/2,L/2,-.03,0,0,.12,'yZ')
    for i in range(n+1):x=-L/2+i*w;F.box('zu_grey',x-.05,x+.05,-.10,0,0,z1,'xXy')
    if case:
        for i in range(n):x=-L/2+(i+.5)*w;q=w/2-.12;F.box(('zu_cwood','zu_drawn','zu_cwood')[SHM.get(k,0)],x-q,x+q,-.62,-.12,0,.82,'xXyZ',res=.12,uvm=1.6);F.box('zu_shelf%d'%SHM.get(k,0),x-q+.03,x+q-.03,-.58,-.14,.82,1.18,'xXy',uv=(0,.55,.9,.72));F.box('glass',x-q+.02,x+q-.02,-.60,-.12,1.18,1.21,'xXyZ')
        d=(b-a)/L;h=np.array([d[1],-d[0]]);sol(PG([tuple(a+d*.05),tuple(b-d*.05),tuple(b-d*.05+h*.66),tuple(a+d*.05+h*.66)]));solid(tuple(a+h*.62),tuple(b+h*.62),0,1.6);solid(tuple(a+h*.62),tuple(a),0,1.6);solid(tuple(b+h*.62),tuple(b),0,1.6)
    for x in np.arange(-L/2+.6,L/2,1.5):p=F.p((x,-.45,z1-.1));LAMPS.append((*p,1))
# 가운데 블록: 북쪽·남쪽·서쪽 면
shop((12.4,-105.2),(-1.8,-105.2),'shop0');shop((31.6,-105.2),(18.8,-105.2),'shop3',t1=1.);shop((0.,-119.4),(13.,-119.4),'shop1');shop((15.,-119.4),(33.5,-119.4),'shop5');shop((-3.,-106.4),(-3.,-116.8),'shop4')
# 북쪽 벽, 서쪽 블록, 남쪽 벽, 동쪽 블록
shop((5.6,VN),(15.8,VN),'shop2',case=False);shop((17.8,-90.3),(32.,-90.3),'shop0',case=False);shop((37.6,VN),(47.4,VN),'shop5');shop((-25.8,VN),(-19.2,VN),'shop3')
shop((-22.4,WC),(-34.,WC),'shop4');shop((-44.,WC),(-55.,WC),'shop1',case=False);shop((-18.6,-108.),(-18.6,-100.4),'shop2',case=False)
shop((22.5,-128.6),(2.4,-128.6),'shop1');shop((46.,-128.6),(26.6,-128.6),'shop4');shop((42.8,-109.),(42.8,-121.6),'shop0')
# 안내소(유리벽)와 창구
F=face((-14.2,-117.2),(-8.8,-117.2),None,0,.1,.1,fr=None);F=face((-8.6,-125.4),(-8.6,-117.4),None,0,.1,.1,fr=None);F.box('zu_beige',-3.9,3.9,-.02,0,.1,2.9,'y',res=.14,uvm=1.6);F.box('zu_black',-3.9,3.9,-.10,0,2.9,3.4,'xXyzZ');F.quad('zu_atlit',(-2.,-.105,2.93),(1.4,0,0),(0,0,.44),uv=(AZ['infop'][0],AZ['infop'][1]+.036,AZ['infop'][2],AZ['infop'][3]),sub=(2,1))
for x in np.arange(-3.9,4.,1.3):F.box('steel',x-.03,x+.03,-.05,0,0,2.9,'xXy')
# 화장실, 문, 포스터, 물품
F=face((-46.6,VN),(-43.4,VN),'wc',1.5,.8,.8,True);[F.box('zu_dgrey',x-.55,x+.55,-.01,0,0,2.2,'y') for x in(-1.7+.4,1.7-.4)] if 0 else None
for a,b,t in(((-52.8,VN),(-43.5,VN),.2),((-39.5,VN),(-31.,VN),.3),((-39.5,VN),(-31.,VN),.8),((-57,WC),(-57,VN),.5),((-34.8,WC),(-43.4,WC),.3),((-34.8,WC),(-43.4,WC),.75)):
    F=face(a,b,None,0,.1,.1,t=t,fr=None);F.box('steel',-.52,.52,-.03,0,0,2.14,'xXyZ');F.box('jdoor',-.46,.46,-.04,-.03,.02,2.09,'xXyZ',res=.12);F.box('steel',.34,.38,-.08,-.04,.95,1.15,'xXyzZ')
for a,b,t,k in(((-52.8,VN),(-43.5,VN),.55,'wide0'),((-52.8,VN),(-43.5,VN),.85,'wc'),((-39.5,VN),(-31.,VN),.55,'map'),((-57,WC),(-57,VN),.2,'poster0'),((-57,WC),(-57,VN),.8,'poster1'),((-34.8,WC),(-43.4,WC),.5,'map2'),((-18.6,-99.3),(-21.1,WC),.5,'poster2'),((-18.6,-116.8),(-18.6,-109.),.3,'wide1'),((-18.6,-116.8),(-18.6,-109.),.75,'map'),((53.5,-90.),(53.5,-98.4),.3,'wide0'),((53.5,-90.),(53.5,-98.4),.7,'poster3'),((53.4,-124.),(53.4,-128.),.5,'map2'),((44.8,-123.3),(52.,-123.3),.5,'wide1')):
    w,h={'w':(2.4,.87),'m':(1.5,1.2),'p':(.86,1.21),'n':(.45,.6)}[k[0] if k!='wc' else 'n'] if k!='wc' else (.7,.7);face(a,b,k,1.0 if k!='wc' else 1.5,w,h,k!='note',t)
# 승강장 안내: 어귀 위의 색 띠, 옆의 검은 세로판, 매단 검은 판
for nm,o,dg,w,*_ in NS+SO:
    k={'p34s':'p34'}.get(nm,nm);d='S' if dg>0 else 'N';hang(o[0],o[1]+(-.35 if dg>0 else .35),d,k,w-.3,(w-.3)*.108,2.62,HC,lit=True)
    for sx in(-1,1):
        x=o[0]+sx*(w/2+.42)
        if nm in('p910',) and sx>0 or nm=='p78' and sx<0:continue
        F=FR(x,o[1],d,0);F.box('zu_black',-.36,.36,-.03,0,0,3.0,'xXyZ',res=.14);F.quad('zu_atlit',(-.34,-.034,.55),(.68,0,0),(0,0,2.25),uv=AZ['v'+k[1:]],sub=(2,5))
def plat(u,v,d,k):hang(u,v,d,k,2.3,.673,2.55,HC,mat='blackm')
for u,v,k in((-33.4,-92.4,'b1112'),(-25.,-92.4,'b1112'),(-20.4,-92.4,'b910'),(-12.6,-91.6,'b910'),(6.6,-92.,'b78'),(-1.8,-92.6,'b78'),(12.,-103.,'b56'),(19.4,-103.,'b56')):plat(u,v,'E',k)
for u,v,d,k,k2 in((-24.6,-96.2,'E','dirw','dire'),(-12.,-98.8,'E','dirw','dire'),(3.4,-100.2,'E','dirw','dire'),(25.,-96.,'E','dirw','dire'),(38.6,-99.4,'E','dirw','dire'),(-9.6,-101.4,'S','dirw','dire'),(-9.6,-114.,'S','dirw','dire'),(14.,-122.,'E','dirw','dire'),(34.4,-122.,'E','dirw','dire'),(-44.,-95.6,'E','dirw','dire')):hang(u,v,d,k,5.2 if d=='E' else 6.2,.63 if d=='E' else .75,2.75,HC,k2,mat='blackm')
# 노란 개찰구 간판(사진: 아랫변 2.75m)
def ysign(u,v,d,k1,k2,z=2.72,w=4.4,H_=HC,g=.35):
    F=FR(u,v,d)
    for i,k in enumerate((k1,k2)):x=(-1 if i==0 else 1)*(w/2+g/2);F.box('zu_dgrey',x-w/2-.02,x+w/2+.02,.0,.09,z-.02,z+w*.26+.02,'xXyYzZ');F.quad('zu_atlit',(x-w/2,-.004,z),(w,0,0),(0,0,w*.26),uv=AZ[k],sub=(8,2));[F.box('blackm',x+q-.02,x+q+.02,.03,.07,z+w*.26,H_,'xXyY') for q in(-w*.36,w*.36)]
ysign(-6.7,-80.75,'S','gk1','gk2',H_=HG,w=3.9);ysign(-6.7,-124.6,'N','gs2','gs1',w=3.9) if 0 else ysign(-4.7,-124.3,'N','gs1','gs2',w=3.6);
F=FR(46.9,-103.2,'W');w=4.6;F.box('zu_dgrey',-w/2,w/2,0,.09,2.6,2.6+w*.26,'xXyYzZ');F.quad('zu_atlit',(-w/2,-.004,2.6),(w,0,0),(0,0,w*.26),uv=AZ['gm1'],sub=(8,2))
F=FR(-6.3,-78.3,'N');w=4.4;F.quad('zu_atlit',(-w/2,-.7,2.85),(w,0,0),(0,0,w*.26),uv=AZ['gk1'],sub=(8,2));F.box('zu_dgrey',-w/2-.03,w/2+.03,-.69,-.6,2.82,2.88+w*.26,'xXYzZ')
for u,v,d in((-6.7,-80.9,'S'),(-4.7,-124.1,'N'),(20.,-97.8,'E'),(-40,-94.4,'E')):hang(u,v,d,'exitg',.9,.35,3.05 if v>-85 or v<-120 else 3.0,HG if v>-89 else HC)
hang(-1.6,-87.6,'W','dep',1.8,.76,2.45,HG,'dep2',mat='blackm');hang(-15.4,-100.6,'E','dep',1.8,.76,2.5,HC,'dep2',mat='blackm')
# 개찰구 앞 홀의 벽: 정산기, 안내도, 불 켜진 노선도
for v in(-82.2,-83.3,-84.4):F=FR(GH[1],v,'W',0);F.box('steel',-.52,.52,-.30,0,0,1.75,'xXyZ',res=.12);F.quad('zu_atlit',(-.42,-.305,.72),(.84,0,0),(0,0,.96),uv=AZ['mach'],sub=(2,2))
sol(box(.05,-84.95,.42,-81.65));solid((.08,-84.9),(.08,-81.7),0,1.9)
for v,k,w,h in((-85.9,'map',1.2,.96),(-87.3,'map2',1.1,1.0),(-88.4,'info',.6,1.26),(-80.6,'poster1',.8,1.13)):onwall(GH[1],v,'W',k,.95,w,h,True)
for v,k in((-85.4,'poster2'),(-86.6,'poster3'),(-87.9,'note')):onwall(GH[0],v,'E',k,1.0,.8 if k!='note' else .5,1.13 if k!='note' else .66,k!='note')
F=face((-11.9,-80.9),(-11.9,-84.1),'staff',2.35,1.4,.5,True);F.quad('zu_glassd',(-1.4,-.012,.9),(2.8,0,0),(0,0,1.3),uv=(0,0,1,.45));F.box('steel',-1.45,1.45,-.2,0,.84,.90,'xXyzZ')
gates(*G1,[(.55+.95*i,i in(3,4,5)) for i in range(7)],(0,-1));rail2((-3.75,-79.6),(-2.3,-79.6));sol(box(-3.8,-79.63,-2.3,-79.57));gates(G2[1],G2[0],[(2.6+.95*i,i in(1,2)) for i in range(5)],(0,1));rail2((-.8,-125.6),(-3.3,-125.6));sol(box(-3.35,-125.63,-.8,-125.57));rail2((-7.5,-125.6),(-8.6,-125.6));sol(box(-8.6,-125.63,-7.45,-125.57))
gates(G3[1],G3[0],[(.6+.95*i,i in(0,3)) for i in range(5)],(-1,0));rail2((48.3,-101.55),(48.3,-100.3));sol(box(48.27,-101.6,48.33,-100.3))
for a,b in((G1),(G2),(G3)):
    p,q=np.array(a),np.array(b);n=np.array([-(q-p)[1],(q-p)[0]])/np.hypot(*(q-p))*1.6;g=PG([tuple(p-n),tuple(q-n),tuple(q+n),tuple(p+n)]);flat('zu_strip' if 0 else 'zu_grey',g.buffer(-.02),.002,True,.14,1.)
# 노란 유도 블록
tc=lambda *p:tac(list(p),0)
tc((-4.6,-81.4),(-4.6,-90.9));tc((-54.8,-90.9),(50.3,-90.9)) if 0 else None;tc((-54.85,-91.1),(-4.75,-91.1));tc((-4.45,-91.1),(50.3,-91.1));tc((-4.6,-91.3),(-4.6,-122.9));tc((-4.45,-102.2),(46.4,-102.2))
for nm,o,dg,w,*_ in NS:tc((o[0],-90.95),(o[0],-89.75))
for u in(15.65,34.2):tc((u,-102.35),(u,-104.7))
# 물건
putp('bins_3',44.,-128.55,'N') if 0 else None
for nm,u,v,d in(('vending_white',-12.6,-89.,'E'),):pass
putp('bins_3',-17.4+.0,-117.15,'N');putp('extinguisher',-12.9,-84.3,'S') if 0 else None
# ==================== 신남쪽 개찰구 바깥(셔터까지), 타워 쪽 바깥 통로
SX=PG([(-8.6,-125.6),(-8.6,-131.4),(-.8,-131.4),(-.8,-125.6)]);flat('zu_light',SX,0,True,.12,3.6,True);flat('zu_wood',SX,HC,False,.16,2.4)
if TERR:tmp(lambda:wall('zu_tmp',(-8.6,-131.4),(-.8,-131.4),0,HC,(0,1),.12,(1.8,1.6)))
else:wall('shutterw',(-8.6,-131.4),(-.8,-131.4),0,3.1,(0,1),.12,1.92);wall('zu_panel',(-8.6,-131.4),(-.8,-131.4),3.1,HC,(0,1),.12,(1.8,1.6),False);onwall(-4.7,-131.38,'N','exitg',2.55,1.3,.5,True)
wall('zu_panel',(-8.6,-125.6),(-8.6,-131.4),0,HC,(1,0),.12,(1.8,1.6));wall('zu_panel',(-.8,-125.6),(-.8,-131.4),0,HC,(-1,0),.12,(1.8,1.6));
for u in(-7,-4.7,-2.4):
    for v in(-127.4,-129.8):dl(u,v,HC,1);LAMPS.append((*C(u+.6,v),HC-.1,8))
EX=PG([(48.3,-99.) if 0 else (48.3,-100.3),(53.6,-100.3),(53.6,-75.8),(67.7,-75.8),(67.7,-109.3),(52.4,-109.3),(52.4,-106.1),(48.3,-106.1)]);flat('zu_beige',EX,0,True,.16,3.6,True);flat('zu_wood',EX,HC+.25,False,.2,2.4)
def we(s,n,a,b):
    if TERR and abs(n+109.3)<.02:return None
    if abs(n+75.8)<.02 or abs(s-48.3)<.02:return None
    if s>67.6:return ('zu_glassd',(4.,4.4),(0,HC+.25))
    return ('zu_panel',(1.8,1.6),(0,HC+.25))
ringwalls(EX,0,HC+.25,we,.14)
if TERR:tmp(lambda:wall('zu_tmp',(52.4,-109.3),(67.7,-109.3),0,HC+.25,(0,1),.14,(1.8,1.6)))
else:face((67.7,-109.3),(52.4,-109.3),'gm1',2.4,3.6,.94,True,.5);F=face((67.7,-109.3),(52.4,-109.3),None,0,.1,.1,fr=None,t=.5);F.box('shutterw',-5.,5.,-.03,0,.02,2.3,'xXyZ',res=.14,uvm=1.92)
for u in(57.6,63.4):
    for v in np.arange(-107,-77,3.2):dl(u,v,HC+.25,8);LAMPS.append((*C(u+.5,v),HC+.1,8))
for u in(50.4,):
    for v in(-101.8,-104.6):dl(u,v,HC+.25,8);LAMPS.append((*C(u+.5,v),HC+.1,8))
for v in(-82.,-91.,-100.):bx('zu_panel',60.,61.1,v-.55,v+.55,.0,HC+.25,'NSEW',.12,(1.24,1.6),True);sol(box(59.98,v-.57,61.12,v+.57));onwall(60.,v,'W','poster%d'%(int(-v)%4),.95,.72,1.01,True)
shop((53.6,-98.),(53.6,-90.5),'shop3',case=False) if 0 else None;face((53.6,-88.),(53.6,-79.),'wide1',.9,3.6,1.3,True,.3);face((53.6,-88.),(53.6,-79.),'map2',.9,1.6,1.45,True,.8);face((53.6,-99.),(53.6,-90.),'wide0',.9,3.6,1.3,True,.5);tc((49.4,-102.7),(56.5,-102.7),(56.5,-77.))
# ==================== 차양 아래 보도(고슈카이도 쪽)
S26=PG([(67.7,-75.8),(53.,-75.8),(53.,-77.3),(49.9,-77.3),(49.9,-75.8),(41.3,-75.75),(41.3,-77.4),(36.2,-77.4),(36.2,-75.7),(16.7,-75.6),(-2.2,-75.6),(-2.3,-79.05),(-10.3,-79.05),(-10.3,-77.5),(-13.3,-77.5),(-13.3,-75.9),(-23.,-75.8),(-23.,-74.1),(-40.2,-74.),(-40.2,-75.2),(-50.,-75.2),(-50.,-78.4),(-52.2,-78.4),(-52.2,-74.),(-53.6,-74.),(-53.6,-75.3),(-57.5,-75.2),(-57.5,-78.4),(-61.5,-78.4),(-61.5,-70.2),(68.,-70.2),(68.,-75.8)])
assert S26.is_valid
BP=unary_union([box(-61.5,-73.2,68,-72.2),box(-61.5,-79.1,-57.5,-74.),box(-10.3,-79.1,-2.3,-75.6)]).intersection(S26);flat('zu_beige',S26.difference(BP),0,True,.14,3.6);flat('zu_dark',BP,0,True,.14,3.6);v,f=tri(S26);B.col.append(np.c_[C(v[:,0],v[:,1]),np.zeros(len(v))][f])
CC=S26.intersection(box(-57.5,-80,68,-73.7));flat('zu_ceilg',CC,HCAN,False,.18,2.4)
wall('zu_grey',(-57.5,-73.7),(68,-73.7),HCAN,HCAN+.75,(0,1),.3,1.,False,step=8.);wall('zu_white',(-61.5,FV+.0),(68,FV+.0),Z(4.75),Z(5.0),(0,1),.3,1.,False,step=8.);wall('zu_white',(-61.5,FV-.12),(68,FV-.12),Z(4.75),Z(5.),(0,-1),None,1.,False,step=8.)
q4('zu_dgrey',[(-61.5,-73.7,HCAN+.7),(68,-73.7,HCAN+.7),(68,FV,HCAN+.7),(-61.5,FV,HCAN+.7)],(0,0,-1),.5,None,1.,sub=(20,1))
for u in np.arange(-61.2,68,.62):bx('zu_slat',u-.035,u+.035,-73.68,FV-.13,HCAN+.18,HCAN+.45,'EWD',None,1.)
for u in np.arange(-60,68,1.86):bx('zu_lampbox',u-.06,u+.06,-72.3,-72.1,HCAN+.44,HCAN+.46,'D');LAMPS.append((*C(u,-72.2),HCAN+.1,1))
def cs(s,n,a,b):
    if s<-57.6 or s>67.6 or n>-73.9 and (s<-57.4 or abs(a[1]-b[1])<.01 and n>-70.3):return None
    if os.environ.get('BUS')=='1' and abs(s+50.)<.05 and -78.3<n<-75.3:return None                       # 위층 버스터미널로 오르는 에스컬레이터 입구
    if abs(n+79.05)<.02:return ('zu_panel',(1.8,1.6),(3.45,HCAN))
    if abs(n+75.8)<.02 and s>53.5:return ('zu_panel',(1.8,1.6),(HC+.2,HCAN))
    if abs(n+77.4)<.02 and 36<s<41.4:return ('zu_glassd',(5.1,HCAN))
    return ('zu_panel',(1.8,1.6),(0,HCAN))
ringwalls(PG([(53.6,-75.8) if False else p for p in list(S26.exterior.coords)[:1]]+[(53.6,-75.8)]+list(S26.exterior.coords)[1:-1]) if 0 else S26,0,HCAN,lambda s,n,a,b:None if (abs(n+75.8)<.02 and s>53.0) else cs(s,n,a,b),.13)
wall('zu_panel',(53.0,-75.8),(53.6,-75.8),0,HCAN,(0,1),.13,(1.8,1.6));wall('zu_panel',(53.6,-75.8),(68,-75.8),HC+.2,HCAN,(0,1),.13,(1.8,1.6),False)
for u in np.arange(-56.,67,2.4):
    for v in(-74.8,):
        if CC.buffer(-.2).contains(Point(u,v)):dl(u,v,HCAN,8)
for u in np.arange(-9.4,-2.4,1.7):
    for v in(-76.4,-78.):dl(u,v,HCAN,8)
bx('zu_panel',-1.95,-.55,-74.6,-73.4,0,HCAN,'NSEW',.1,(1.4,1.6),True);sol(box(-1.97,-74.62,-.53,-73.38));F=FR(-1.95,-74.,'W',0);F.box('zu_green',-.5,.5,-.02,0,1.2,2.3,'xXyzZ');F=FR(-1.25,-73.4,'N',0);sign(F,'map2',0,1.0,1.1,1.0,-.03,True);bx('zu_panel',-12.2,-11.,-74.6,-73.4,0,HCAN,'NSEW',.1,(1.2,1.6),True);sol(box(-12.22,-74.62,-10.98,-73.38));sign(FR(-11.6,-73.4,'N',0),'info',0,.8,.55,1.15,-.02,True)
# 매표기(초록 벽, 불 켜진 운임표)
F=FR(-18.2,-75.85,'N',0);F.box('zu_green',-3.2,3.2,-.10,0,0,2.35,'xXyzZ',res=.12)
for i in range(5):x=-2.5+i*1.12;F.box('steel',x-.5,x+.5,-.28,-.1,.55,1.75,'xXyzZ');F.quad('zu_atlit',(x-.44,-.285,.70),(.88,0,0),(0,0,.98),uv=AZ['mach'],sub=(2,2))
F.box('zu_dgrey',-3.2,3.2,-.14,0,2.5,3.6,'xXyzZ');[F.quad('zu_atlit',(x-1.5,-.145,2.54),(3.,0,0),(0,0,1.0),uv=AZ['fare'],sub=(3,2)) for x in(-1.62,1.62)];F.quad('zu_atlit',(-1.4,-.105,1.86),(2.8,0,0),(0,0,.45),uv=AZ['green'],sub=(3,1)) if 0 else None;sol(box(-21.45,-75.9,-14.95,-75.5));solid((-21.4,-75.55),(-15.,-75.55),0,1.9)
hang(-18.2,-74.3,'N','green',2.8,.49,2.7,HCAN);F=face((-10.3,-77.5),(-13.3,-77.5),None,0,.1,.1,fr=None);F.box('steel',-.52,.52,-.03,0,0,2.2,'xXyZ');F.quad('zu_glassd',(-.46,-.034,.05),(.92,0,0),(0,0,2.1),uv=(0,0,.3,.6));sign(F,'map2',-1.0,1.,.8,.7,-.02,True);face((-10.3,-77.5),(-13.3,-77.5),'staff',2.4,1.4,.5,True)
# 가게 유리창과 벽의 큰 화면, 문
def front(u0,u1,v,k):
    F=FR((u0+u1)/2,v,'N',0);L=u1-u0;F.box('zu_black',-L/2,L/2,-.12,0,2.95,3.5,'xXyzZ');F.quad('zu_atlit',(-1.8,-.125,2.99),(3.6,0,0),(0,0,.47),uv=AZ[k],sub=(4,1));F.quad('zu_shelf%d'%SHM.get(k,0),(-L/2,-.015,.12),(L,0,0),(0,0,2.83),uv=(0,0,L/5.4,1),sub=(int(L),3));[F.box('steel',x-.03,x+.03,-.06,0,0,2.95,'xXy') for x in np.linspace(-L/2,L/2,int(L/1.5)+1)];[LAMPS.append((*C(u,v+.5),2.9,1)) for u in np.arange(u0+.7,u1,1.6)]
front(-.4,14.,-75.6,'shop2');front(17.4,31.,-75.65,'shop3');F=FR(38.75,-77.4,'N',0);sign(F,'taxi',0,3.,2.8,.67,-.04,True);[F.box('steel',x-.03,x+.03,-.05,0,0,HCAN,'xXy') for x in np.linspace(-2.5,2.5,5)]
onwall(-31.4,-74.05,'N','wide0',1.0,4.2,1.52,True);onwall(-26.2,-74.1,'N','poster1',.9,1.0,1.41,True);onwall(-37.4,-74.05,'N','map2',.9,1.6,1.45,True);onwall(33.8,-75.7,'N','poster0',.9,1.,1.41,True);onwall(45.6,-75.8,'N','ev',2.4,1.2,.62,True)
for u in(44.6,46.8):F=FR(u,-75.8,'N',0);F.box('steel',-.72,.72,-.05,0,0,2.25,'xXyZ',res=.12);F.box('doorg',-.56,-.01,-.07,-.05,.02,2.1,'xXyZ',res=.12);F.box('doorg',.01,.56,-.07,-.05,.02,2.1,'xXyZ',res=.12)
F=FR(51.4,-77.3,'N',0);F.box('shutterw',-1.4,1.4,-.03,0,.02,2.6,'xXyZ',res=.14,uvm=1.92);sign(F,'warn' if 0 else 'taxi',0,2.75,2.,.48,-.05,True);F=FR(-45.1,-75.2,'N',0);F.box('shutterw',-4.6,4.6,-.03,0,.02,2.6,'xXyZ',res=.14,uvm=1.92);sign(F,'bus',0,2.75,4.,1.12,-.05,True);F=FR(-55.5,-75.3,'N',0);F.box('steel',-.72,.72,-.05,0,0,2.25,'xXyZ',res=.12);F.box('doorg',-.56,.56,-.07,-.05,.02,2.1,'xXyZ',res=.12);sign(F,'ev',0,2.5,1.2,.62,-.04,True)
tc((-61.,-71.5),(67.6,-71.5));tc((-6.3,-71.65),(-6.3,-77.9));tc((-18.2,-71.65),(-18.2,-74.9));tc((56.5,-71.65),(56.5,-76.8))
putp('bins_3',34.6+1.,-75.72,'N') if 0 else None
