# 걸을 수 없는 배경: 옆 승강장, 하늘, 먼 건물. 옆 구역과 함께 쓸 때(NB=1)는 빛 계산에만 쓰고 저장하지 않는다
def farp(a,b,y0,y1,rooms,ce=3.5):
    R=RS(a,b,y0,y1,Z0,Z0,True,.45);bands(R,a,b,y0,y1,None,None,flo='zr_tile');edge(a,b,y0,y1,.5,False);rib('zr_white',sh(a,-.3),sh(b,.3),y0,y1,Z0+ce,Z0+ce,.5,n=(0,0,-1))
    for e,s in((a,-1),(b,1)):f=sh(e,s*.3);rib('zr_white',f,f,y0,y1,Z0+ce-.05,Z0+ce+.5,.5,n=(s,0,0))
    tubes(a,b,y0,y1,5.);m=mid(a,b)
    for y in np.arange(y0+4,y1-2,9.7):
        for s in(-1,1):x=float(m(y))+s*(half(a,b,y)-2.2);B.lathe('zr_slate',x,y,[(.22,Z0),(.22,Z0+1.8),(.22,Z0+ce)],14)
    for p,q in rooms:x=float(m((p+q)/2));g=float(m(q)-m(p))/(q-p);B.box('zr_white',(x,(p+q)/2,Z0),(1.4,0),(g*(q-p)/2,(q-p)/2),2.8,res=.4)
def bld(x0,x1,y0,y1,h,m='zr_bldg',u=24):B.box(m,((x0+x1)/2,(y0+y1)/2,ZB),((x1-x0)/2,0),(0,(y1-y0)/2),h,uvm=u)
bg(1)
farp(off('6',1.5),off('5',-1.5),-284.,-56.,[(-106.,-102.),(-124.,-110.),(-202.5,-193.6),(-212.,-205.7),(-264.,-249.)])
farp(off('2',1.5),off('1',-1.5),-234.,70.,[(-84.,-72.),(-30.,-18.),(10.,24.),(44.,54.)])
farp(off('8',1.5),off('7',-1.5),24.,100.,[(36.,49.),(60.,63.),(84.,90.)])
rib('zr_conc',off('1',6.),off('1',6.),*TE,ZB,Z0+2.2,.6,n=(-1,0,0),uvm=2.4)
bld(128,150,-330,-190,34,'zr_louv',14);bld(112,150,-180,-20,40,'zr_bldg',22);bld(88,150,0,120,36,'zr_louv',14);bld(-50,-30,-190,-120,36);bld(-58,-34,-300,-215,30,'zr_louv',14);bld(20,58,-352,-338,14);bld(64,100,-356,-342,26,'zr_bldg',26)
XA,XB_,YA,YB_=-62.,151.,-361.,128.;w=XB_-XA;l=YB_-YA
B.quad('zr_sky',(XA,YB_,72),(w,0,0),(0,-l,0));B.quad('zr_sky',(XA,YA,-5),(0,l,0),(0,0,78));B.quad('zr_sky',(XB_,YB_,-5),(0,-l,0),(0,0,78));B.quad('zr_sky',(XB_,YA,-5),(-w,0,0),(0,0,78));B.quad('zr_sky',(XA,YB_,-5),(w,0,0),(0,0,78))
B.quad('zr_ballast',(XA,YA,ZB-.05),(w,0,0),(0,l,0),uvm=1.5,sub=(30,60)) if 0 else None
for a,b,c,d in((XA,YA,XB_,PY0-1.5),(XA,PY0-1.5,20.,PY1),(XA,PY1+.5,XB_,YB_),(66.,PY0-1.5,XB_,-20.) ):B.quad('zr_ballast',(a,b,ZB-.05),(c-a,0,0),(0,d-b,0),uvm=1.5,sub=(20,30))
bg(0)
