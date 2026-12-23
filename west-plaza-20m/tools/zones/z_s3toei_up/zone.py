# 신주쿠산초메역 마루노우치선 개찰층에서 도에이 신주쿠선으로 가는 연결 통로와 도에이 개찰층(바닥 -6.72)
# 연결 통로의 자리와 출구 자리는 OSM(확인). 도에이 개찰층의 벽, 기둥, 개찰기, 표 파는 곳, 에스컬레이터 자리는 2017-03 사진 일곱 곳의 각도로 계산
# 바닥 높이, 연결 통로의 모습, 계단 단 수, 개찰층 서쪽 끝(u 24보다 서쪽)과 동쪽 끝은 추정
exec(open(os.path.join(ZDIR,'../z_s3toei/zsd_util.py')).read())
ZP=ZTU;ZU=-2.10;CH,CK=2.85,2.60;bx=lambda u0,u1,v0,v1:box(u0,v0,u1,v1)
# ---------- 연결 통로(곧은 좌표 S): u 174에서 28단 내려가 도에이 개찰층 서쪽 끝으로
LV0,LV1=1.5,6.2;LS0,LS1=174.3,184.2
FR='S';_l=[wp(u,v) for v in(LV0,LV1) for u in(230.,290.)];FR='T'
def cross(a,b,v):
    """세계 선 a-b가 T 좌표의 v와 만나는 자리"""
    t0,t1=0.,1.;f=lambda t:Winv(*(a+(b-a)*t))[1]-v
    for _ in range(50):
        t=(t0+t1)/2
        if f(t)>0:t0=t
        else:t1=t
    p=a+(b-a)*t0;return p,Winv(*p)
NV=8.35;(mA,tA),(mB,tB)=cross(_l[0],_l[1],NV),cross(_l[2],_l[3],NV);M0,M1=sorted((tA[0],tB[0]));print('통로가 닿는 자리',np.round(tA,2),np.round(tB,2))
FR='S';sA,sB=Winv(*mA),Winv(*mB);FR='T';print('S',sA,sB)
HW0=min(14.5,M0-1.5)
OUT=Polygon([(HW0,-.4),(HW0,NV),(M0,NV),(M1,NV),(28.2,NV),(31.8,NV),(48.5,NV),(55.3,NV),(65.1,NV),(65.1,-.7),(67.5,-.7),(67.5,-3.3),(77,-3.3),(77,-2.9),(76.5,-2.9),(76.5,2.5),(77,2.5),(77,NV),(109,NV),(109,9.3),(126.3,9.3),(126.3,6.5),(131,6.5),(131,-4.4),(142,-4.4),(142,-9.4),(132.6,-9.4),(132.6,-17),(128.1,-17),(128.1,-9.4),(66.,-9.4),(62.,-9.4),(53.5,-9.4),(53.5,-.4)])
M2=Polygon([(101,-4.2),(113,-4.2),(113,-.2),(124,-.2),(124,4.2),(109.5,4.2),(109.5,-2.9),(101,-2.9)]);EL=bx(82.4,84.7,-1.4,1.1)
WE_=bx(97.5,109.5,-2.9,2.5);FL=OUT.difference(unary_union([M2,EL]));FLR=FL.difference(WE_);LK=Polygon([(LS1,LV0),(LS1,LV1),(sB[0],LV1),(sA[0],LV0)])
rf('zsd_floor',FLR,0,True,.13,2.,True);rf('zsd_slat',FL,CH,False,.15,2.)
FR='S';rf('zsc_ctile',LK,0,True,.13,4.5,True);rf('zsc_cpanel',LK,CK,False,.15,2.7)
for v0,v1,f in((LV0-.02,LV0,'V'),(LV1,LV1+.02,'v')):pass
up_=ZU-ZP
def SP(x,y,z):return W3(LS0+y,3.85-x,up_+z)
w2=(LV1-LV0)/2;q4('zsc_ctile',[SP(-w2,-.3,0),SP(w2,-.3,0),SP(w2,0,0),SP(-w2,0,0)][::1],res=.13,uvm=4.5);scol(SP,-w2,w2,-1.2,0,0,0)
flight(lambda x,y,z:SP(x,y,z),14,SR,ST,-w2,w2,'mstone');q4('mstone',[SP(-w2,4.2,-2.31),SP(w2,4.2,-2.31),SP(w2,5.7,-2.31),SP(-w2,5.7,-2.31)],res=.13,uvm=2.5);flight(lambda x,y,z:SP(x,y+5.7,z-2.31),14,SR,ST,-w2,w2,'mstone')
for y0,z0,y1,z1 in((0,0,4.2,-2.31),(4.2,-2.31,5.7,-2.31),(5.7,-2.31,9.9,-4.62)):scol(SP,-w2,w2,y0,z0,y1,z1)
for x in(-w2+.09,0.,w2-.09):grips(SP,x,((-.35,0),(0,0),(4.2,-2.31),(5.7,-2.31),(9.9,-4.62),(10.25,-4.62)));[B.tube('steel',[SP(x,y,z-.02),SP(x,y,z+.86)],.017,6) for y,z in((.1,0),(2.1,-1.15),(4.2,-2.31),(5.7,-2.31),(7.8,-3.46),(9.8,-4.6))]
for x,s in((-w2,1),(w2,-1)):
    for k in range(3):
        a,b=-.3+10.2*k/3,-.3+10.2*(k+1)/3;g=lambda y:CK-4.62*(y+.3)/10.2;fl=lambda y:-4.62;Q=[SP(x,a,-4.62),SP(x,b,-4.62),SP(x,b,g(b)),SP(x,a,g(a))];U=[(a/1.8,0),(b/1.8,0),(b/1.8,-(g(b)+4.62)/1.8),(a/1.8,-(g(a)+4.62)/1.8)]
        if s<0:Q=[Q[1],Q[0],Q[3],Q[2]];U=[U[1],U[0],U[3],U[2]]
        q4('zsc_wpanel',Q,res=.14,UV=U)
    p,q=SP(x,-.3,0)[:2],SP(x,9.9,0)[:2];B.col.append(np.array([[[*p,ZP-.2],[*q,ZP-.2],[*q,ZP+7.3]],[[*p,ZP-.2],[*q,ZP+7.3],[*p,ZP+7.3]]]))
q4('zsc_white',[SP(-w2,9.9,-4.62+CK),SP(w2,9.9,-4.62+CK),SP(w2,-.3,CK),SP(-w2,-.3,CK)],res=.15)
def Sdown(u,v):disc_('zsc_down',u,v,CK-.006,.10);disc_('msteel',u,v,CK-.003,.125);p=W3(u,v,0);LAMPS.append((*p[:2],ZP+CK-.05,8));LAMPS.append((*p[:2],ZP+.5,9)) if int(u/2.7)%2 else None
for y in(1.2,3.6,6.,8.4):
    zc=CK-4.62*(y+.3)/10.2
    for x in(-1.1,1.1):q4('tube',[SP(x-.5,y+.06,zc-.06),SP(x+.5,y+.06,zc-.06),SP(x+.5,y-.06,zc-.01),SP(x-.5,y-.06,zc-.01)],sub=(3,1));LAMPS.append((*SP(x,y,zc-.12),3))
    LAMPS.append((*SP(0,y,zc-1.2),1))
for u in np.arange(LS1+1.2,sA[0]-1,2.7):
    for v in(2.75,4.95):Sdown(u,v)
LX=dict(n=[(204.6,208.2,'A-E'),(231.7,235.3,'A-E')],s=[(246.6,250.,'C1')])                 # C2 쪽 두 갈래(북쪽), C1 갈래(남쪽)
def lwall(v,E,u1,north):
    e=LS1;seq=[]
    for a,b,k in E:seq+=[(e,a,None),(a,b,k)];e=b
    seq.append((e,u1,None))
    for a,b,k in seq:
        p,q=((a,v),(b,v)) if north else ((b,v),(a,v))
        if k:
            exstair(p,q,6.,CK,None);F,w=frame_(p,q);z=2.37;t=('C2' if north else 'C1');zs(F,0,2.24,.5,.32,'xC1-C8',True,'yellowm',.05,y=-.03)
        else:
            bwall(p,q,CK,'zsc_wpanel',1.8,'zsc_dbase',.16);F,w=frame_(p,q)
            for i,x in enumerate(np.arange(-w/2+3.,w/2-2,6.4)):k_=('wide','p0','wide2','p2','bp0')[(i+(2 if north else 0))%5];wd=2. if 'wide' in k_ else .95;zs(F,x,.72,wd,1.1 if 'wide' in k_ else 1.3,k_,k_[0]!='b',('steel','blackm')[i%2])
lwall(LV1,LX['n'],sB[0],True);lwall(LV0,LX['s'],sA[0],False)
zh(188.,3.85,'u',2.2,'nvF','nvM',2.18,CK);zh(218.,3.85,'u',2.2,'nvF','nvM',2.18,CK);F=wfrm(LS0-.1,3.85,'U',up_);F=wfrm(243.,3.85,'u');zth(243.,3.85,'u',2.2,'tv','tM',2.16,CK)
TS=LK.buffer(-.2);tline([(LS1+.35,3.85),(sA[0]+1.5,3.85)],LK.buffer(.0));
for i,u in enumerate(np.arange(190,sA[0]-2,9.)):p=wp(u,3.2);PP.place(B,('cctv','speaker','smoke','diffuser')[i%4],*p,0.,ZP+CK)
SLK=wmap(LK);STW=Polygon([SP(*k,0)[:2] for k in((-w2,-.3),(w2,-.3),(w2,9.9),(-w2,9.9))]);SRT=[[*wp(u,v).round(3).tolist(),round(ZP+h,3)] for u,v,h in((174.2,3.2,4.62),(176.2,3.2,3.6),(179.2,3.2,2.31),(181.9,3.2,1.2),(185.,3.2,0),(206.,4.6,0),(228.,3.2,0),(248.,4.4,0),(sA[0]-1.,3.6,0))]
FR='T'
# ---------- 개찰층의 벽
PWS=[];EXA={(30.,NV):'C3',(51.9,NV):'C4',(64.,-9.4):'C1',(130.35,-17):'C5',(142,-6.9):'C6-C8'}
def exT(p,q,dep,key,wall='zsd_white'):
    exstair(p,q,dep,CH,None,wall);F,w=frame_(p,q);zt(F,0,2.40,.62,.40,'x'+key,True,'yellowm',.05,y=-.03)
for a,b in bwalls(OUT):
    p,q=b,a;w=np.hypot(*(q-p));m=(p+q)/2
    if w<.02 or abs(m[1]-NV)<.02 and M0-.01<m[0]<M1+.01 and w<8:continue
    if abs(m[0]-76.5)<.02:continue
    ex=next((k for k in EXA if np.hypot(k[0]-m[0],k[1]-m[1])<.2),None)
    if ex:exT(p,q,7. if ex[1]!=-17 else 9.,EXA[ex]);continue
    white=m[1]<-9.6;tick=abs(m[0]-65.1)<.02
    if tick:bwall(p,q,CH,'zsd_brick');continue
    if abs(m[1]+3.3)<.02:                                                                       # 역무실 창
        bwall(p,q,CH,'zsc_wpanel',1.8,'blackm',.9);F,L=frame_(p,q)
        for i in range(4):x=-L/2+L*(i+.5)/4;F.box('zsd_dark',x-1.05,x+1.05,-.03,0,1.0,2.1,'xXyzZ');F.quad('zsc_shop',(x-1.,-.034,1.05),(2.,0,0),(0,0,1.0),res=.14)
        zt(F,-1.6,2.24,3.4,.34,'gate',True,'msteel',.06);continue
    bwall(p,q,CH,'zsd_white' if white else 'zsd_brick',2. if white else 1.)
    if w>3 and not white:PWS.append((p,q))
for a,b in bwalls(orient(M2)):
    w=np.hypot(*(b-a));m=(a+b)/2
    if abs(m[1]+4.2)<.02:                                                                        # 가게 덧문
        bwall(a,b,CH,'zsc_white',2.,None,0);F,L=frame_(a,b)
        for i in range(4):x=-L/2+L*i/4;F.quad('shutterw',(x+.06,-.012,.02),(L/4-.12,0,0),(0,0,2.2),res=.13,uvm=1.92);F.box('msteel',x-.04,x+.04,-.05,.02,0,2.3,'xXy')
        F.box('zsd_dark',-L/2,L/2,-.10,0,2.22,2.62,'xXyzZ',res=.14);continue
    bwall(a,b,CH,'zsd_brick')
    if abs(m[1]+.2)<.02:pass
    elif w>3:PWS.append((a,b))
F,w=frame_((109.5,2.5),(109.5,-2.9));zt(F,0,1.3,3.4,.38,'line',True,'blackm',.08);zt(F,0,1.95,2.2,.34,'tvd',True,'blackm',.08)
for a,b in bwalls(orient(EL)):
    w=np.hypot(*(b-a));bwall(a,b,CH,'zsc_wpanel',1.8,'blackm',.12)
    if abs((a+b)[1]/2+1.4)<.01 or abs((a+b)[1]/2-1.1)<.01:F,_=frame_(a,b);F.box('steel',-.62,.62,-.04,0,0,2.2,'xXyZ',res=.1);F.quad('kglasst',(-.45,-.044,.08),(.9,0,0),(0,0,1.95));F.box('blackm',-.006,.006,-.05,-.04,0,2.05,'y');zs(F,.82,1.35,.22,.22,'ev')
# 서쪽 계단 칸으로 들어가는 문턱 위
F,w=frame_((77,-2.9),(77,2.5)) if 0 else frame_((77.,2.5),(77.,-2.9));F.box('zsd_dark',-w/2,w/2,-.10,0,2.2,CH,'xXyz');t=ZD['tvd'];F.quad('zsd_atlit',(-1.6,-.104,2.26),(3.2,0,0),(0,0,.5),uv=t,sub=(6,1))
for v in(-2.9,2.5):
    p,q=((76.5,v),(77.,v)) if v>0 else ((77.,v),(76.5,v))
# ---------- 난간과 개찰구
fence((97.6,2.56),(109.4,2.56));fence((109.4,2.44),(97.6,2.44)) if 0 else None;fence((101.,-2.94),(97.6,-2.94))
for a,b in(((77.05,-3.5),(83.0,-3.5)),((93.25,-3.5),(97.,-3.5)),((98.25,-3.5),(100.95,-3.5)),((108.,8.3),(108.,7.3)),((108.,3.1),(108.,2.6))):fence(a,b)
MZ=ZP
def tg(a,b,out,n,blue,sgn,back):
    A,B_=wp(*a),wp(*b);u=(a[0]+b[0])/2;al=ctr(u)[1];e=np.array([np.cos(al),np.sin(al)]);w=e*out[0]+np.array([-e[1],e[0]])*out[1];mgates(A,B_,n,tuple(w),blue)
GA=((83.2,-3.5),(87.1,-3.5));GB=((88.1,-3.5),(92.1,-3.5));GC=((108.,3.2),(108.,7.2))
tg(*GA,(0,-1),5,(1,3),0,0);tg(*GB,(0,-1),5,(0,2),0,0);tg(*GC,(1,0),5,(1,2),0,0)
for u,v,f,w in((87.6,-3.9,'v',4.2),(108.2,5.2,'U',3.4)):zth(u,v,f,w,'gate','yP',2.22,CH)
# ---------- 표 파는 곳 둘(사진): 짙은 녹색 판, 기울어진 노선도
def tickets(p,q,n):
    F,w=frame_(p,q);F.box('zsd_teal',-w/2+.1,w/2-.1,-.10,0,.80,1.75,'xXyz',res=.14);F.box('steel',-w/2+.1,w/2-.1,-.42,0,.72,.80,'xXyzZ',res=.14);F.box('blackm',-w/2+.1,w/2-.1,-.34,0,.0,.72,'xXy',res=.16)
    for i in range(n):x=-w/2+1.1+i*1.05;F.box('zsc_wpanel',x-.32,x+.32,-.34,-.1,.80,1.55,'xXyZ',res=.12);F.quad('zsd_atlit',(x-.30,-.344,.82),(.60,0,0),(0,0,.71),uv=ZD['mach'],sub=(2,2))
    for i,x in enumerate(np.arange(-w/2+1.1,w/2-.9,1.9)):k=('pine','fare','pine')[i%3];q4('zsc_atlit',[F.p((x-.9,-.08,1.80)),F.p((x+.9,-.08,1.80)),F.p((x+.9,-.32,2.42)),F.p((x-.9,-.32,2.42))],uv=ZC[k],sub=(3,2))
    F.box('blackm',-w/2+.05,w/2-.05,-.36,0,2.43,2.48,'xXyzZ');SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-w/2+.1,-.45),(w/2-.1,-.45),(w/2-.1,0),(-w/2+.1,0))]));F.box('steel',-w/2+.1,w/2-.1,-.44,0,0,2.,'',collide=True)
tickets((65.1,6.9),(65.1,-.6),4);tickets((113.6,-.2),(119.6,-.2),4)
zth(63.2,6.6,'u',1.9,'tick','tick',2.25,CH,dark='msteel');zth(115.6,-2.6,'u',1.9,'tick','tick',2.25,CH,dark='msteel')
# ---------- 기둥(돌 무늬)
for u in(27.6,32.6,37.6,42.6,47.6,52.6,57.6,62.6,82.6,87.6,92.6):pcol(u,2.9,.38,CH)
for u in(57.6,62.6,87.6,117.6,122.6,127.6):pcol(u,-3.75 if u<95 else -3.4,.38,CH,key=u!=87.6)
for v in(3.3,-3.65):pcol(97.65,v,.58,CH,sq=True)
for c in((57.6,-3.75),(82.6,2.9),(92.6,2.9)):F=wfrm(c[0],c[1]+.385,'V');F.box('yellowm',-.17,.17,-.02,.05,1.05,1.95,'xXyzZ');zt(F,0,1.5,.32,.21,'xC5',True,None,y=-.024);zt(F,0,1.2,.32,.21,'xC1',True,None,y=-.024)
# ---------- 사물함, 자판기
def prop(nm,u,v,f):
    F=wfrm(u,v,f);I=PP.INFO[nm];x0,x1=I['min'][0],I['max'][0];d=I['max'][1]-I['min'][1];PP.place(B,nm,*F.p((0,-d/2-.02,0))[:2],PP.facing(*(-F.ey[:2])),ZP);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((x0,-d),(x1,-d),(x1,0),(x0,0))]));F.box('steel',x0+.02,x1-.02,-d+.02,0,0,1.8,'',collide=True)
prop('locker_8',121.9,-.22,'v');prop('vending_white',16.2,-.38,'V');prop('vending_red',17.4,-.38,'V');prop('vending_white',103.,NV-.02,'v');prop('vending_red',104.2,NV-.02,'v');prop('bins_2',105.6,NV-.02,'v');prop('rack_mag',66.6,-.72,'v') if 0 else None
# ---------- 벽의 그림과 큰 안내 지도
F=wfrm(97.4,-9.38,'V');F.box('yellowm',-2.4,2.4,-.08,0,.55,2.35,'xXyzZ');zs(F,.9,.70,2.2,1.32,'area',True,None,y=-.084);zs(F,-1.35,.70,1.2,1.25,'bp0',True,None,y=-.084)
for i,k in enumerate(('C1','C3','C4','C5','C6-C8')):zt(F,-1.9+i*.62,2.06,.40,.26,'x'+k,True,None,y=-.084)
j=0
for p,q in PWS:
    F,w=frame_(p,q);k0=(np.array(p)+q)/2
    for s in np.arange(-w/2+1.8,w/2-1.3,3.6):
        x=np.array(p)+(np.array(q)-p)*((s+w/2)/w);j+=1
        if x[1]<-9 and 93.5<x[0]<101.5 or 102<x[0]<107 and x[1]>8 or 95<x[0]<110 and x[1]<3 and x[1]>-3 or x[0]<19 and x[1]<0:continue
        k=('wide','p0','bp1','wide2','p1','p2','bp0','wide','p3')[j%9];wd=1.9 if 'wide' in k else .95;zs(F,s,.75,wd,1.05 if 'wide' in k else 1.3,k,k[0]!='b' and j%2==0,('steel','blackm')[j%2])
for u,v,f in((40.,5.5,'u'),(58.5,-6.5,'u'),(104.,-6.6,'u'),(128.,-1.5,'v')):zth(u,v,f,2.2,'yC','yP',2.22,CH,dark='yellowm')
for u,v,f in((34.,5.4,'u'),(70.5,-6.4,'u'),(120.,-6.4,'U')):zth(u,v,f,2.4,'tv','tM',2.22,CH)
# ---------- 등: 천장의 긴 형광등(사진)
FREEA=FL.buffer(-.35);BLKD=wmap(FREEA);MC=ZP+CH
for v in(5.7,1.2):tubesT(15.,64.8,v)
for v in(-6.3,):tubesT(54.,141.,v)
tubesT(54.,64.5,-2.2);tubesT(77.4,108.6,5.7);tubesT(77.4,97.,-.2,4.9,4.);tubesT(110.,126.,6.7);tubesT(114.,130.6,-1.9);tubesT(98.2,109.,-.2,5.6,4.2)
mlight(wp(127.8,-2.),wp(127.8,6.));mlight(wp(130.3,-10.),wp(130.3,-16.5))
fill(np.arange(16.,141.5,2.9),(-7.8,-5.,-1.8,1.,3.9,7.),FREEA,3)
fill((130.3,),(-11.,-14.,),FREEA,1)
# ---------- 점자블록
TA=FLR.buffer(-.25)
for c in CL:TA=TA.difference(Point(c[:2]).buffer(c[2]+.18))
for L in([(18.8,7.7),(18.8,6.9),(60.6,6.9),(63.2,6.6),(63.2,-6.2),(82.,-6.2),(84.,-6.9),(127.2,-6.9),(127.2,5.2),(123.,5.2),(112.,5.2)],[(51.9,7.2),(51.9,7.9)],[(85.1,-6.6),(85.1,1.7),(97.,1.7)],[(130.3,-7.2),(130.3,-16.)],[(127.5,-6.9),(140.5,-6.9)],[(81.8,.1),(77.6,.1)],[(116.6,-1.),(116.6,-6.6)]):tline(L,TA)
for i,(u,v) in enumerate(((22,4),(35,1),(45,6),(56,-7),(61,5),(80,5),(90,1),(95,-8),(104,6),(112,-8),(118,7),(126,1),(136,-6))):p=wp(u,v);PP.place(B,('cctv','speaker','smoke','diffuser')[i%4],*p,0.,ZP+CH)
# ---------- 걷는 구역
OT=wmap(FL.buffer(.01,join_style=2));LKW=SLK.buffer(.02,join_style=2);OZ=unary_union([OT,LKW,STW.buffer(.02,join_style=2)]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
w_=wmap(WE_);OZ=OZ.difference(w_);c=np.array(w_.centroid.coords[0]);far=wp(103.5,2.) ;n_=wp(103.5,9.9);OZ=OZ.difference(LineString([wp(103.5,0.),wp(103.5,60.)]).buffer(.0015))
OUTZ=max(polys(OZ),key=lambda q:q.area);print('걷는 넓이',round(OUTZ.area),'구멍',len(OUTZ.interiors))
full=unary_union([OT,LKW]);RAISEDZ+=[(ZP,False,full.buffer(.0713,join_style=2)),(ZP,False,full.buffer(.0457,join_style=2)),(ZP,False,full.segmentize(1.37).buffer(.0619,join_style=2)),(ZU,True,STW)]
for c in polys(wmap(FLR.buffer(.06,join_style=2).difference(unary_union([WE_,bx(60.,76.5,-2.9,2.5)])))):v,f=tri(c);V=np.c_[v[:,:2],np.full(len(v),ZP)];B.col.append(V[np.array(f)])       # 가장자리에서 발밑이 비지 않게 조금 넓힌 충돌 바닥
FREE=FLR.buffer(-.55)
for c in CL:FREE=FREE.difference(Point(c[:2]).buffer(c[2]+.6))
for s in SOLIDZ:FREE=FREE.difference(Polygon([Winv(*p) for p in s]).buffer(.6))
for a,b in(((76.5,-3.5),(101.,-3.5)),((108.,2.5),(108.,8.4))):FREE=FREE.difference(LineString([a,b]).buffer(1.3,cap_style=2))
GAP=lambda G,k,n=5:np.array(G[0])+(np.array(G[1])-G[0])/np.hypot(*np.subtract(G[1],G[0]))*(.12+(k+.5)*(np.hypot(*np.subtract(G[1],G[0]))-.24)/(n-1))
g1,g2=GAP(GA,1),GAP(GC,2);FREE=unary_union([FREE,LineString([(g1[0],-5.6),(g1[0],-1.)]).buffer(.05),LineString([(106.,g2[1]),(110.2,g2[1])]).buffer(.05)]);FREE=unary_union([g for g in polys(FREE) if g.area>.5])
seg=lambda V:autoroute(FREE,V,.4)
R1=seg([(20.,6.6),(16.,3.),(30.,1.),(35.,6.5),(45.,1.),(52.,7.),(60.,.4),(56.,-7.8),(64.,-8.),(72.,-5.),(g1[0],-5.4)])+[(g1[0],-5.4),(g1[0],-1.6)]+seg([(g1[0],-1.6),(78.,0.),(79.,6.8),(95.,6.8),(95.8,0.),(100.,4.),(106.,g2[1])])+[(106.,g2[1]),(110.2,g2[1])]+seg([(110.2,g2[1]),(124.,7.5),(129.5,4.),(126.,-1.4),(116.,-1.8),(114.8,-7.),(130.3,-11.),(130.3,-15.6),(134.,-7.),(140.8,-7.),(120.,-8.2),(103.,-5.6),(90.,-8.4),(75.,-7.),(56.,-3.),(60.,5.6),(40.,1.),(20.,6.6)])
RT=[]
for r in R1:
    if not RT:RT=[r];continue
    a=RT[-1];k=int(np.ceil(np.hypot(r[0]-a[0],r[1]-a[1])/14));RT+=[(a[0]+(r[0]-a[0])*i/k,a[1]+(r[1]-a[1])*i/k) for i in range(1,k+1)] if k else []
g3=lambda p:[*p[:2],p[2]]
ZJ['seeds']=[wp(*k).round(2).tolist() for k in((80.,0.),(100.,5.))];TT=[[*wp(*r).round(2).tolist(),ZP] for r in RT];ZJ['route']=SRT+TT+SRT[::-1];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(ZJ['route']),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(ZJ['route'],ZJ['route'][1:]))),'m 등',len(LAMPS),'기둥',len(CL))
