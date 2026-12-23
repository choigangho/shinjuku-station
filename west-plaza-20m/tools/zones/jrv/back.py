# 걸을 수 없는 배경: 옆 승강장, 하늘, 먼 건물. 옆 구역과 함께 쓸 때(NB=1)는 빛 계산에만 쓰고 저장하지 않는다
use('p78')
def farp(a,b,y0,y1,rooms,ce=3.5):
    R=RS(a,b,y0,y1,Z0,Z0,True,.45);bands(R,a,b,y0,y1,None,None,flo='zw_tile');edge(a,b,y0,y1,.5,False);rib('zw_white',sh(a,-.3),sh(b,.3),y0,y1,Z0+ce,Z0+ce,.5,n=(0,0,-1))
    tubes(a,b,y0,y1,5.);m=mid(a,b)
    for y in np.arange(y0+4,y1-2,9.7):
        for s in(-1,1):x=float(m(y))+s*((float(b(y))-float(a(y)))/2-2.2);B.lathe('zw_slate',x,y,[(.22,Z0),(.22,Z0+1.8),(.22,Z0+ce)],14)
    for p,q in rooms:x=float(m((p+q)/2));g=float(m(q)-m(p))/(q-p);B.box('zw_white',(x,(p+q)/2,Z0),(1.4,0),(g*(q-p)/2,(q-p)/2),2.8,res=.4)
bg(1)
farp(off('6',1.5),off('5',-1.5),-186.,-56.,[(-106.,-102.),(-124.,-110.)]);farp(off('4',1.5),off('3',-1.5),-186.,YJ,[(-72.,-60.),(-20.,-4.)])
rib('zw_conc',off('1',6.),off('1',6.),*TE,ZB,Z0+5.,.8,n=(-1,0,0),uvm=2.4)
xa,xb=-62.,130.;B.quad('zw_dark',(xb,YJ+.4,ZB),(xa-xb,0,0),(0,0,SLB-ZB)) if not NB else None      # 북쪽 끝의 어두운 막
if NB:
    for k in PL:use(k);tubes(WE,EE,YJ,YJ+22.)                             # 북쪽 승강장의 등과 바닥(빛 계산에만)
    B.quad('zw_wall',(xb,YJ+24.,ZB),(xa-xb,0,0),(0,0,SLB+3-ZB),res=1.);B.quad('zw_tile',(xa,YJ,Z0),(xb-xa,0,0),(0,24,0),res=1.,uvm=1.6);B.quad('zw_wall',(xa,YJ+24,SLB),(xb-xa,0,0),(0,-24,0),res=1.)
def bld(x0,x1,y0,y1,h,m='zw_bldg',u=24):B.box(m,((x0+x1)/2,(y0+y1)/2,ZB),((x1-x0)/2,0),(0,(y1-y0)/2),h,uvm=u)
XA,XB_,YA,YB_=-90.,151.,-330.,60.;w=XB_-XA;l=YB_-YA
bld(-58,-34,-300,-215,30,'zw_louv',14);bld(20,58,-326,-310,14)
B.quad('zw_ballast',(XA,YA,ZB-.05),(w,0,0),(0,TE[0]-YA,0),uvm=1.5,sub=(30,20))
B.quad('zw_sky',(XA,YB_,72),(w,0,0),(0,-l,0));B.quad('zw_sky',(XA,YA,-5),(0,l,0),(0,0,78));B.quad('zw_sky',(XB_,YB_,-5),(0,-l,0),(0,0,78));B.quad('zw_sky',(XB_,YA,-5),(-w,0,0),(0,0,78));B.quad('zw_sky',(XA,YB_,SLB),(w,0,0),(0,0,62))
bg(0)
