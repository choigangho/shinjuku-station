# 걸을 수 없는 배경: 옆 승강장, 하늘, 먼 건물. 옆 구역과 함께 쓸 때(NB=1)는 빛 계산에만 쓰고 저장하지 않는다
def farp(a,b,y0,y1,rooms,ce=3.5):
    R=RS(a,b,y0,y1,Z0,Z0,True,.45);bands(R,a,b,y0,y1,None,None,flo='zv_tile');edge(a,b,y0,y1,.5,False);rib('zv_white',sh(a,-.3),sh(b,.3),y0,y1,Z0+ce,Z0+ce,.5,n=(0,0,-1))
    for e,s in((a,-1),(b,1)):f=sh(e,s*.3);rib('zv_white',f,f,y0,y1,Z0+ce-.05,Z0+ce+.5,.5,n=(s,0,0))
    tubes(a,b,y0,y1,5.);m=mid(a,b)
    for y in np.arange(y0+4,y1-2,9.7):
        for s in(-1,1):x=float(m(y))+s*(half(a,b,y)-2.2);B.lathe('zv_slate',x,y,[(.22,Z0),(.22,Z0+1.8),(.22,Z0+ce)],14)
    for p,q in rooms:x=float(m((p+q)/2));g=float(m(q)-m(p))/(q-p);B.box('zv_white',(x,(p+q)/2,Z0),(1.4,0),(g*(q-p)/2,(q-p)/2),2.8,res=.4)
def bld(x0,x1,y0,y1,h,m='zv_bldg',u=24):B.box(m,((x0+x1)/2,(y0+y1)/2,ZB),((x1-x0)/2,0),(0,(y1-y0)/2),h,uvm=u)
# 1번선 동쪽 건물 벽은 이 구역 몫이다. 옆 구역의 건물이 있으면 NB=1에서 빠진다
bg(1)
farp(off('4',1.5),off('3',-1.5),-256.,56.,[(-99.,-95.),(-88.,-75.),(-120.,-107.),(-203.,-187.),(-17.,-3.),(10.,23.),(32.,42.)])
farp(off('6',1.5),off('5',-1.5),-284.,-56.,[(-124.,-110.),(-202.5,-193.6),(-264.,-249.)])
farp(off('8',1.5),off('7',-1.5),24.,120.,[(36.,49.),(84.,90.)])
bld(116,150,-330,-190,34,'zv_bldg',24);bld(104,150,-180,-60,40,'zv_bldg',22);bld(84,150,-50,40,34,'zv_louv',14);bld(66,150,50,125,38,'zv_bldg',26);bld(-50,-30,-190,-120,36);bld(-58,-34,-300,-215,30,'zv_louv',14);bld(20,58,-352,-338,14);bld(64,100,-356,-342,26,'zv_bldg',26)
XA,XB_,YA,YB_=-62.,151.,-361.,132.;w=XB_-XA;l=YB_-YA
B.quad('zv_sky',(XA,YB_,72),(w,0,0),(0,-l,0));B.quad('zv_sky',(XA,YA,-5),(0,l,0),(0,0,78));B.quad('zv_sky',(XB_,YB_,-5),(0,-l,0),(0,0,78));B.quad('zv_sky',(XB_,YA,-5),(-w,0,0),(0,0,78));B.quad('zv_sky',(XA,YB_,-5),(w,0,0),(0,0,78))
for a,b_,c,d in((XA,YA,XB_,PY0-1.5),(XA,PY0-1.5,20.,YB_),(20.,PY1+.8,XB_,YB_)):B.quad('zv_ballast',(a,b_,ZB-.05),(c-a,0,0),(0,d-b_,0),uvm=1.5,sub=(20,30))
rib('zv_ballast',off('1',5.9),off('1',62.),PY0-1.5,PY1+1.,ZB-.03,ZB-.03,None,uvm=1.5)
bg(0)
