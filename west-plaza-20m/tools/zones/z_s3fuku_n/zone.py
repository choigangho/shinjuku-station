# 신주쿠산초메역 마루노우치선 개찰층에서 E1~E4 출구로 가는 북쪽 통로(바닥 -6.40)와 내려가는 계단
# 자리와 출구는 OSM(확인), 폭·천장 높이·등 배치는 2018-06 사진 한 곳(E4 앞)의 각도로 계산. 바닥 높이와 단 수, 계단 옆 에스컬레이터 배치는 사진을 보고 추정. 통로는 실제로 북쪽으로 약 150m 더 이어짐
exec(open(os.path.join(ZDIR,'../z_s3fuku/zsf_util.py')).read())
ZP=ZF_UP;ZU=ZF_B1;UPH=ZU-ZP;CH=2.90;V0_,V1_=3.25,7.85;TOP=249.33;VM=4.58;HW=2.0;bx=lambda u0,u1,v0,v1:box(u0,v0,u1,v1)
RN_=2*13*.3+1.5;UB_=TOP+RN_;U1=345.;PAS=bx(UB_+3.2,U1,V0_,V1_);LOB=bx(UB_,UB_+3.6,VM-HW,V1_);E4=bx(308.3,310.7,1.2,V0_+.1);B2=bx(262.4,265.6,.6,V0_+.1)
OUT=unary_union([PAS,LOB,E4,B2]);rf('zsf_dark',OUT,0,True,.14,2.4,True);rf('zsf_ceil',OUT,CH,False,.16,2.7)
PWS=[]
def ex(p,q,dep,k):exstair(p,q,dep,CH,None,'zsf_wall');F,w=frame_(p,q);zf(F,0,2.42,.52,.34,k,True,'yellowm',.05,y=-.03) if k[0]=='x' and k in ZF else zs(F,0,2.42,.52,.34,k,True,'yellowm',.05,y=-.03)
for a,b in bwalls(OUT):
    p,q=b,a;w=np.hypot(*(q-p));m=(p+q)/2;u,v=m
    if w<.03:continue
    if abs(u-UB_)<.02:
        if min(p[1],q[1])<VM-HW+.02 and max(p[1],q[1])>VM+HW+.1:bwall((UB_,VM+HW),(UB_,V1_),CH,'zsf_wall',2.4) if p[1]<q[1] else bwall((UB_,V1_),(UB_,VM+HW),CH,'zsf_wall',2.4)
        continue
    if abs(u-U1)<.02:shutter(p,q,2.2,None,CH);continue
    if v<1.3 and abs(p[1]-q[1])<.02:ex(p,q,6.,'xE4' if u>300 else 'xB2');continue
    bwall(p,q,CH,'zsf_wall',2.4,'zsc_dbase',.18)
    if w>4:PWS.append((p,q))
SP=lambda x,y,z:W3(TOP+y,VM-x,UPH+z);S=stair2(SP,-HW,.62,13,13);RN=S[-1][0];ZB=S[-1][1];g_=lambda y:2.5+(CH+(-UPH)-2.5)*max(0,y)/RN
slopewalls(SP,-HW,HW,S,g_,'zsf_wall',2.4);q4('zsf_ceil',[SP(-HW,RN,g_(RN)),SP(HW,RN,g_(RN)),SP(HW,0,g_(0)),SP(-HW,0,g_(0))],res=.16,uvm=2.7);escal(SP,1.33,RN,-ZB)
for a,b in zip(np.linspace(0,RN,5),np.linspace(0,RN,5)[1:]):ecol(SP,.62,a,ZB*a/RN,.62,b,ZB*b/RN)
for y,z in((-.04,0),(RN+.04,ZB)):ecol(SP,.62,y,z,HW,y,z,2.2,.1)
q=[SP(-HW,-.7,0),SP(HW,-.7,0),SP(HW,0,0),SP(-HW,0,0)];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
for y in(1.2,3.8,6.4,8.6):
    zc=g_(y)
    for x in(-1.1,1.1):q4('tube',[SP(x-.6,y+.06,zc-.05),SP(x+.6,y+.06,zc-.05),SP(x+.6,y-.06,zc-.02),SP(x-.6,y-.06,zc-.02)],sub=(3,1));LAMPS.append((*SP(x,y,zc-.15),3))
    LAMPS.append((*SP(0,y,zc-1.2),1))
F=wfrm(UB_+.02,VM,'U');F.box('mnavy',-HW,HW,-.10,0,2.38,CH,'xXyz');zf(F,0,2.44,2.6,.40,'nMS',True,None,y=-.104)
j=0
for p,q in PWS:
    F,w=frame_(p,q);p,q=np.array(p,float),np.array(q,float)
    for s in np.arange(-w/2+4.,w/2-3,9.6):
        x=p+(q-p)*((s+w/2)/w);j+=1
        if abs(x[0]-309.5)<3 or abs(x[0]-264)<3:continue
        k=('wide','p0','bp1','wide2','p1','p2','bp0')[j%7];wd=1.9 if 'wide' in k else .95;zs(F,s,.75,wd,1.05 if 'wide' in k else 1.3,k,k[0]!='b' and j%2==0,('steel','blackm')[j%2])
F=wfrm(313.,V0_,'V');F.box('yellowm',-.45,.45,-.05,0,.55,2.15,'xXyzZ');zf(F,0,1.60,.72,.48,'xE4',True,None,y=-.054);zs(F,0,.62,.72,.9,'bp0',True,None,y=-.054)
F,_=frame_((292.,V0_),(290.,V0_));door_(F,0.)
for u,f,w,a,b,d in((306.,'U',2.6,'nMS','y14','mnavy'),(275.,'U',2.6,'nMS','y14','mnavy'),(334.,'U',2.6,'nMS','y14','mnavy')):zfh(u,5.5,f,w,a,b,2.26,CH,d)
# 등: 짧은 등 둘씩(사진)
FREEA=OUT.buffer(-.12);BLKD=wmap(FREEA);MC=ZP+CH
for u in np.arange(UB_+1.2,U1-.6,2.5):
    for v in(4.55,6.45):mlight(wp(u,v-.65),wp(u,v+.65))
for u in(309.5,264.):mlight(wp(u,1.6),wp(u,3.1))
fill(np.arange(UB_+1.2,U1-1,3.),(4.2,6.8),FREEA,3)
TA=OUT.buffer(-.2)
for L in([(UB_+1.,VM+.7),(UB_+1.,6.3),(U1-1,6.3)],[(309.5,6.1),(309.5,1.6)],[(264.,6.1),(264.,1.)]):tline(L,TA)
for i,u in enumerate(np.arange(266,342,9.)):PP.place(B,('cctv','speaker','smoke','diffuser')[i%4],*wp(u,5.5),0.,ZP+CH)
# ---------- 걷는 구역
edgefloor(OUT);OT=wmap(OUT.buffer(.01,join_style=2));STW=Polygon([SP(*k,0)[:2] for k in((-HW,-.3),(.62,-.3),(.62,RN),(-HW,RN))]);OUTZ=max(polys(unary_union([OT,STW.buffer(.02,join_style=2)]).buffer(.03,join_style=2).buffer(-.03,join_style=2)),key=lambda q:q.area);print('걷는 넓이',round(OUTZ.area),'구멍',len(OUTZ.interiors))
RAISEDZ+=[(ZP,False,OT.buffer(.0713,join_style=2)),(ZP,False,OT.buffer(.0457,join_style=2)),(ZP,False,OT.segmentize(1.37).buffer(.0619,join_style=2)),(ZU,True,STW)]
FREE=OUT.buffer(-.55);A_=lambda V:autoroute(FREE,V,.4)
v=VM+.7;SR_=[(TOP+y,v,UPH+z) for y,z in((0.,0.),(2.,-1.1),(3.9,-2.145),(5.4,-2.145),(7.4,-3.245),(RN+.3,ZB))]
RT=split([(*r,0.) for r in A_([(UB_+1.,v),(264.,1.3),(270.,6.),(309.5,6.),(309.5,2.),(330.,4.),(344.,7.),(344.,4.),(320.,5.),(290.,4.),(UB_+1.,v)])])
ZJ['route']=[[*wp(u,v).round(3).tolist(),round(ZP+h,3)] for u,v,h in SR_+RT+SR_[::-1]];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(ZJ['route']),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(ZJ['route'],ZJ['route'][1:]))),'m 등',len(LAMPS))
