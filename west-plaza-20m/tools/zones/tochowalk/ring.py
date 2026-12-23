# 광장 남서쪽 복도: x -175(게이오몰 구역의 북쪽 광장과 이음)에서 보행로 동쪽 끝까지. 벽선과 기둥은 실내지도
CURVE=[(-175.,150.95),(-181.9,150.3),(-184.8,150.1),(-188.1,150.),(-193.6,150.1),(-197.8,150.7),(-200.6,151.7),(-205.1,154.2),(-209.8,157.4),(-214.,161.),(-216.9,163.1),(-218.9,164.3)]
HEXN=[(-175.,134.4),(-178.9,140.8),(-204.6,139.9),(-208.85,127.)]
E0_=LN.p(0.,0.);W0=LN.p(5.76,0.)
WEDGE=[(-218.5,161.3),(-219.9,159.1),(-225.6,159.8+.2),tuple(LN.p(5.76,0.)),tuple(LN.p(5.76,6.)),tuple(LN.p(10.,6.)),(-235.1,169.1),(-233.,168.9),(-223.5,164.5)]
SW=[(-222.6,127.),(-223.9,153.8),tuple(E0_)]
RING=Polygon([*CURVE,(-218.5,161.3),(-219.9,159.1),(-225.6,160.),tuple(W0),*SW[::-1],*HEXN[::-1]]).buffer(0)
LUMP=Polygon([(-219.3,139.6),(-215.5,139.3),(-215.2,132.8),(-217.9,132.7),(-217.9,128.4),(-218.7,128.3),(-219.8,130.1),(-220.2,137.8)])
AD=[Polygon([(-193.55,147.75),(-185.6,148.05),(-185.65,149.15),(-193.6,148.85)]),Polygon([(-179.9,148.5),(-175.25,148.7),(-175.25,149.75),(-179.95,149.55)])]
def shp(mat,poly,z,down=False,res=.14,uvm=2.6,col=False):
    for p in polys(poly):
        v,f=tri(orient(p));x0,y0,x1,y1=p.bounds;s=-1. if down else 1.;w,h=max(2,int((x1-x0)/res)+1),max(2,int((y1-y0)/res)+1);X,Y=np.meshgrid(np.linspace(x0,x1,w),np.linspace(y0,y1,h))
        LM=B.cuv(B.chart(np.stack([X,Y,np.full_like(X,z+s*.004)],-1),np.broadcast_to(np.array([0,0,s]),(h,w,3))),(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0));B.addfix(mat,np.c_[v,np.full(len(v),z)],np.tile([0,0,s],(len(v),1)),np.c_[v[:,0]/uvm,-v[:,1]/uvm],f,LM,col)
def sidew(mat,p,q,z0,z1,res=.13,uvm=(1.,1.),st=5.):
    """p에서 q로 갈 때 오른쪽을 보는 벽"""
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));n=max(1,int(np.ceil(L/st)))
    for i in range(n):
        a,b=p+(q-p)*i/n,p+(q-p)*(i+1)/n;s0,s1=L*i/n,L*(i+1)/n;P4(mat,[(*a,z0),(*b,z0),(*b,z1),(*a,z1)],res,uv=[(s0/uvm[0],-z0/uvm[1]),(s1/uvm[0],-z0/uvm[1]),(s1/uvm[0],-z1/uvm[1]),(s0/uvm[0],-z1/uvm[1])])
def lines(mat,P,z0,z1,res=.13,uvm=(1.,1.)):[sidew(mat,a,b,z0,z1,res,uvm) for a,b in zip(P,P[1:])]
def blockw(mat,poly,z0,z1,res=.12,uvm=(2.,2.),base=True):
    c=np.array(orient(poly).exterior.coords)
    for a,b in zip(c,c[1:]):sidew(mat,a,b,z0,z1,res,uvm);cw(a,b,z0,min(z1,z0+2.4));base and sidew('ztw_base',a+(0,0),b,z0,z0+.12,None)
RC=2.90
for p in polys(unary_union([RING]).intersection(unary_union([box(x,y,x+13,y+13) for x in np.arange(-240,-170,13) for y in np.arange(120,176,13)]))):
    pass
for x in np.arange(-240,-170,13.):
    for y in np.arange(120,176,13.):
        g=RING.intersection(box(x,y,x+13,y+13))
        if g.area>.01:shp('ztw_ring',g.difference(LUMP),0.,uvm=2.6);shp('ztw_rc',g,RC,True,.16,4.)
_v,_f=tri(orient(RING));B.col.append(np.c_[_v,np.zeros(len(_v))][_f][:,:,:]);_a=B.col[-1];_n=np.cross(_a[:,1]-_a[:,0],_a[:,2]-_a[:,0])[:,2]<0;B.col[-1][_n]=B.col[-1][_n][:,::-1]
lines('ztw_conc',HEXN,0,RC,.13,(2.,2.));[cw(a,b,0,2.6) for a,b in zip(HEXN,HEXN[1:])];lines('ztw_conc',SW,0,RC,.13,(2.,2.));[cw(a,b,0,2.6) for a,b in zip(SW,SW[1:])]
sidew('ztw_shut',HEXN[-1],SW[0],0,RC,.13);cw(HEXN[-1],SW[0],0,2.6)                 # 남쪽으로 이어지는 복도는 셔터로 막음(다음 구역)
blockw('ztw_conc',LUMP,0,RC);SOLIDZ.append(soft(LUMP));SOLIDZ.append(soft(Polygon(WEDGE).buffer(0)));solid2(5.7,10.,-.3,6.05)
# 계단 나가는 곳 덩어리(찻길과 보행로 사이): 흰 판
WG=Polygon(WEDGE).buffer(0);c=np.array(orient(WG).exterior.coords)
for a,b in zip(c,c[1:]):
    if np.hypot(*(b-a))>.02:sidew('ztw_wall',a,b,.12,HC,.12,W34);sidew('ztw_base',a,b,0,.12,None);cw(a,b,0,2.6)
m_=(np.array(WEDGE[0])+np.array(WEDGE[1]))/2
# 찻길 쪽: 광고 벽, 차막이, 난간
for g,ks in((AD[0],('a3','a7','a1')),(AD[1],('a5','a0'))):
    blockw('ztw_pil',g,0,2.5,.10,(1.,1.));shp('ztw_pil',g,2.5);SOLIDZ.append(np.array(orient(g).exterior.coords));q=np.array(orient(g).exterior.coords)[:4]
    s=q[np.argsort(q[:,1])][:2];s=s[np.argsort(s[:,0])];s2=q[np.argsort(q[:,1])][2:];s2=s2[np.argsort(-s2[:,0])]
    for e0,e1 in((s[0],s[1]),(s2[0],s2[1])):
        d=(e1-e0)/np.hypot(*(e1-e0));n=np.array([d[1],-d[0]])
        for i,k in enumerate(ks):F=PR.Fr(B,e0+(e1-e0)*(i+.5)/len(ks),n,0.);pan(F,k,1.35,1.72,.48,lit=True,frm='ztw_post',th=.05)
cl=LineString(CURVE)
for s in np.arange(.8,cl.length-20.,1.8):
    p=np.array(cl.interpolate(s).coords[0])+(0,-.35)
    if all(Point(*p).distance(g)>.9 for g in AD):PP.place(B,'bollard',p[0],p[1],0,0.,False)
[cw(a,b,0,2.4) for a,b in zip(CURVE,CURVE[1:])];cw(CURVE[-1],WEDGE[0],0,2.4)
i0=7                                                                       # 남서쪽 굽은 곳은 허리 높이 콘크리트 난간
for a,b in zip(CURVE[i0:],CURVE[i0+1:]):sidew('ztw_conc',b,a,-.05,1.0,.12,(2.,2.),2.);sidew('ztw_conc',a,b,-.05,1.0,.12,(2.,2.),2.);g=LineString([a,b]).buffer(.10,cap_style=2);shp('ztw_conc',g,1.0)
sidew('ztw_conc',WEDGE[0],CURVE[-1],0,RC,.13,(2.,2.));
# 둥근 기둥(실내지도의 자리와 지름)
for x,y,r in((-205.0,150.3,.75),(-219.3,149.7,.75),(-211.8,129.0,.65),(-214.7,154.2,.75),(-212.7,150.0,.75),(-211.9,139.6,.65),(-197.6,143.6,.60)):
    B.lathe('ztw_pil',x,y,[(r,.12),(r,RC)],40,res=.12);B.lathe('mstone',x,y,[(r+.03,0),(r+.03,.12),(r,.12)],40);KCOLS.append((x,y,r,0.));a_=np.linspace(0,2*np.pi,25);c_=np.c_[x+(r+.02)*np.cos(a_),y+(r+.02)*np.sin(a_)];[cw(p,q,0,2.4) for p,q in zip(c_,c_[1:])]
# 천장 등
for x in np.arange(-177.,-232,-3.6):
    for y in np.arange(128.8,170,3.6):
        if RING.buffer(-.7).contains(Point(x,y)) and not LUMP.buffer(.3).contains(Point(x,y)):
            B.lathe('trim',x,y,[(.20,RC),(.20,RC-.012),(.17,RC-.012)],20);a_=np.linspace(0,2*np.pi,17)[:-1];B.addfix('ztw_disc',np.r_[np.c_[x+.17*np.cos(a_),y+.17*np.sin(a_),np.full(16,RC-.01)],[[x,y,RC-.01]]],np.tile([0,0,-1.],(17,1)),np.zeros((17,2)),[[i,(i+1)%16,16] for i in range(16)]);LAMPS.append((x,y,RC-.04,5));LAMPS.append((x-1.8,y+1.8,.5,9))
for y in(136.,139.6,143.2,146.8):LAMPS.append((-172.4,y,RC-.04,5))                  # 옆 구역의 등(보이지 않음)
# 점자블록
for a,b in(((-175.,142.6),(-221.4,146.2)),((-221.4,146.2),(-221.9,153.2)),((-221.9,153.2),tuple(LN.p(1.55,-3.)))):
    a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]])*.15;L=np.hypot(*(b-a));P4('zd_tacl',[(*(a-n),.0045),(*(b-n),.0045),(*(b+n),.0045),(*(a+n),.0045)],None,uv=[(0,0),(0,L/.3),(1,L/.3),(1,0)])
for p in((-221.4,146.2),(-221.9,153.2)):shp('zd_tacd',box(p[0]-.3,p[1]-.3,p[0]+.3,p[1]+.3),.006,uvm=.3)
def bsign(p,ang,k,w,h,z,two=None):
    """천장에 매단 표지. ang은 보는 방향"""
    for s,kk in((1,k),(-1,two or k)):
        F=PR.Fr(B,p,np.array([np.cos(ang),np.sin(ang)])*s,0.);F.box('ztw_post',-w/2-.02,w/2+.02,-.06,0,z-.02,z+h+.02,'xXyzZ');pan(F,kk,w,h,z,lit=True,frm=None,th=.06)
    F=PR.Fr(B,p,(np.cos(ang),np.sin(ang)),0.);[F.tube('mbase',[(x,0,z+h),(x,0,RC)],.012,6) for x in(-w*.35,w*.35)]
bsign((-186.,144.6),0.,'tocho',2.6,.31,2.32,'eki');bsign((-210.,146.),0.,'tocho2',2.6,.31,2.32,'eki');bsign((-221.6,157.6),-.95,'tocho',2.6,.31,2.32,'eki')
# 찻길 터널 쪽(보이기만 함): 바닥, 북쪽 벽, 천장, 등
RD=Polygon([(-206.5,155.2),(-209.8,157.4),(-214.,161.),(-218.9,164.3),(-223.5,164.6),(-233.,168.95),tuple(LN.p(10.,6.)),tuple(LN.p(10.,30.)),tuple(LN.p(17.5,30.)),tuple(LN.p(17.5,6.)),(-228.,177.5),(-214.,175.),(-206.5,168.)]).buffer(0)
shp('zg_asph',RD,-.03,res=.25,uvm=3.);shp('ztw_dconc',RD,4.0,True,.3,3.)
lines('ztw_dconc',[tuple(LN.p(10.,30.)),tuple(LN.p(17.5,30.)),tuple(LN.p(17.5,6.)),(-228.,177.5),(-214.,175.),(-206.5,168.)],-.05,4.0,.2,(3.,3.));lines('ztw_dconc',[tuple(LN.p(10.05,6.)),tuple(LN.p(10.05,30.))][::-1],-.05,4.0,.2,(3.,3.))
for p in((-212.,167.),(-222.,171.),(-232.,173.),tuple(LN.p(14.,16.))):LAMPS.append((*p,3.9,5));PP.place(B,'tube_light',p[0],p[1],90,3.95,False)
shp('zg_asph',Polygon([*CURVE[:8],(-206.,158.),(-199.,155.),(-190.,153.5),(-175.,154.2)]),-.03,res=.25,uvm=3.)
sidew('ztw_conc',(-206.5,155.2),(-175.,151.4),RC,4.6,.2,(2.,2.))
