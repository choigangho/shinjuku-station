# 걸을 수 없는 배경: 옆 승강장, 하늘, 먼 건물
bg(1)
def farp(a,b,y0,y1,rooms,ce=3.5):
    R=RS(a,b,y0,y1,Z0,Z0,True,.45);bands(R,a,b,y0,y1,None,None,flo='zq_tile');edge(a,b,y0,y1,.5,False);rib('zq_white',sh(a,-.3),sh(b,.3),y0,y1,Z0+ce,Z0+ce,.5,n=(0,0,-1))
    for e,s in((a,-1),(b,1)):f=sh(e,s*.3);rib('zq_white',f,f,y0,y1,Z0+ce-.05,Z0+ce+.5,.5,n=(s,0,0))
    tubes(a,b,y0,y1,5.);m=mid(a,b)
    for y in np.arange(y0+4,y1-2,9.7):
        for s in(-1,1):x=float(m(y))+s*(half(a,b,y)-2.2);B.lathe('zq_slate',x,y,[(.22,Z0),(.22,Z0+1.8),(.22,Z0+ce)],14)
    for p,q in rooms:x=float(m((p+q)/2));g=float(m(q)-m(p))/(q-p);B.box('zq_white',(x,(p+q)/2,Z0),(1.7,0),(g*(q-p)/2,(q-p)/2),2.8,res=.4)
A3_,B3_=off('4',1.5),off('3',-1.5);farp(A3_,B3_,-262.,-40.,[(-90.,-84.),(-150.,-138.),(-206.,-196.),(-236.,-226.)])
A7_,B7_=off('8',1.5),off('7',-1.5);bg(SOUTH);farp(A7_,B7_,-104.,-40.,[(-80.,-70.)]);bg(1)          # 7·8번선 승강장의 남쪽은 만든 구역이 없어 NB=1에서도 남긴다
rib('zq_conc',off('1',6.),off('1',6.),*TE,ZB,Z0+2.2,.6,n=(-1,0,0),uvm=2.4)
def bld(x0,x1,y0,y1,h,m='zq_bldg',u=24):B.box(m,((x0+x1)/2,(y0+y1)/2,ZB),((x1-x0)/2,0),(0,(y1-y0)/2),h,uvm=u)
bld(128,150,-330,-190,34,'zq_louv',14);bld(112,150,-180,-20,40,'zq_bldg',22);bld(-50,-30,-190,-120,36);bld(-58,-34,-300,-215,30,'zq_louv',14);bld(20,58,-352,-338,14);bld(64,100,-356,-342,26,'zq_bldg',26)
B.quad('zq_conc',(-62,-2.2,ZB),(212,0,0),(0,0,SLB-ZB),res=2.,uvm=2.4) if 0 else B.quad('zq_dark',(150,-2.5,ZB),(-212,0,0),(0,0,SLB-ZB))
B.quad('zq_sky',(-62,-1,72),(214,0,0),(0,-360,0))
B.quad('zq_sky',(-61,-361,-5),(0,360,0),(0,0,78));B.quad('zq_sky',(151,-1,-5),(0,-360,0),(0,0,78));B.quad('zq_sky',(152,-360,-5),(-214,0,0),(0,0,78));B.quad('zq_sky',(-62,-1,SLB),(214,0,0),(0,0,62))
for x0,x1,y0,y1 in((-62,152,-360,-59.),(-62,152,-49.,0),(-62,33.6,-59.,-49.),(37.6,152,-59.,-49.)):B.quad('zq_ballast',(x0,y0,ZB-.05),(x1-x0,0,0),(0,y1-y0,0),uvm=1.5,sub=(max(1,int((x1-x0)/7)),max(1,int((y1-y0)/7))))      # 북쪽 계단 구멍은 비운다(덮으면 계단 아래쪽이 검게 구워진다)
bg(0)
