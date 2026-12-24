# 서쪽 출구 북쪽 길의 거리 물건과 길 위의 표시, 서쪽으로 이어지는 길. zone.py에서 exec로 읽는다. 놓은 자리와 개수는 거리 사진을 보고 어림한 추정
rs=np.random.default_rng(446)
for P,S in((CW_,SWB),(CW2,WB),(CE2,BLOCK),(CE_,BLOCK)):kerbface(P,S)
def rpatch(c,L,w,ang,m='zna_rda',tone=None,dz=.004,um=6.):
    """찻길을 때운 자리: 다른 결의 네모와 검은 테두리"""
    d=np.array([cos(ang),sin(ang)]);n=np.array([-d[1],d[0]]);c=np.array(c,float);Q=[c+d*a*L/2+n*b*w/2 for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];s,o=rs.random(2)*3;B_n=max(1,int(L/2))
    for i in range(B_n):
        q=[Q[0]+(Q[1]-Q[0])*i/B_n,Q[0]+(Q[1]-Q[0])*(i+1)/B_n,Q[3]+(Q[2]-Q[3])*(i+1)/B_n,Q[3]+(Q[2]-Q[3])*i/B_n];P4(m,[(*p,float(Fr(*p))+dz) for p in q],.25,uv=[(s+a/um,o+b/um) for a,b in((L*i/B_n,0),(L*(i+1)/B_n,0),(L*(i+1)/B_n,w),(L*i/B_n,w))])
        for a,b in((q[0],q[1]),(q[2],q[3])):e=(n if a is q[2] else -n)*.03;P4(AT,[(*p,float(Fr(*p))+dz+.002) for p in(a,a+e*0+(b-a)*0,b,b)][:0] or [(*(a-e),float(Fr(*a))+dz+.002),(*(a+e),float(Fr(*a))+dz+.002),(*(b+e),float(Fr(*b))+dz+.002),(*(b-e),float(Fr(*b))+dz+.002)][::(-1 if np.cross(np.r_[2*e,0],np.r_[b-a,0])[2]>0 else 1)][::-1],None,uv=[uc('tar')]*4)
for c,L,w,a in(((-117.,372.),14.,1.1,1.44),((-126.,398.),9.,1.4,1.42),((-121.5,358.),5.,2.2,1.44),((-123.6,412.),3.,1.6,1.4),((-139.,441.),16.,1.2,.02),((-160.,452.),11.,1.6,.0),((-146.,458.),6.,2.4,.0),((-118.,436.),7.,1.3,.5),((-124.,330.),6.,1.,1.5),((-172.,444.),8.,1.,.02)):rpatch(c,L,w,a)
def lid(x,y,k,r=.33,low=True):
    """맨홀 뚜껑과 빗물받이"""
    z=(Fr if low else Fz)
    if k=='grt':a=rs.uniform(-.1,.1);P4('zna_at',[(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),float(z(x+u,y+v))+.008) for u,v in((-.5,-.2),(.5,-.2),(.5,.2),(-.5,.2))],.2,uv=A3K['grt']);return
    t=np.linspace(0,2*np.pi,25);u0,v0,u1,v1=A3K[k];V=np.c_[x+r*np.cos(t),y+r*np.sin(t)];V=np.r_[V,[[x,y]]];U=np.c_[(u0+u1)/2+np.r_[np.cos(t),0]*(u1-u0)*.475,(v0+v1)/2-np.r_[np.sin(t),0]*(v1-v0)*.475];B.addfix('zna_at',np.c_[V,z(V[:,0],V[:,1])+.008],np.tile([0,0,1.],(26,1)),U,[[i,i+1,25] for i in range(24)])
for x,y,k,r in((-134.6,347.8,'mh1',.38),(-146.,346.9,'mh0',.33),(-163.,350.4,'mh2',.3),(-181.,355.2,'mh1',.35),(-124.,344.,'mh0',.4),(-121.,379.,'mh2',.33),(-129.,404.,'mh1',.38),(-150.,440.,'mh0',.38),(-171.,449.,'mh1',.38),(-134.,449.,'mh2',.33),(-160.,388.6,'mh0',.3),(-181.,392.6,'mh2',.3)):lid(x,y,k,r,not WB.contains(Point(x,y)))
for x,y,k in((-135.3,360.4,'mh2'),(-138.,378.,'mh0'),(-139.4,400.,'mh1'),(-150.,428.,'mh2'),(-160.,343.6,'mh0'),(-176.,358.4,'mh2')):lid(x,y,k,.28,False)
for P in(CW2,CW_):
    L=LineString(P)
    for q in np.arange(5.,L.length-3,17.):p=L.interpolate(q);lid(p.x+(.35 if P is CW2 and p.y>352 else 0),p.y+(-.35 if P is CW2 and p.x<-142 and p.y<352 else .35 if P is CW_ else 0),'grt')
# ---------- 돌길의 흰 선, 멈춤 줄, 주황 규제봉
for a,b in((CW_[4:],.32),(CW2[:2],-.32)):
    n=np.array([.17,.985]);L1([np.array(p)+n*(b) for p in a if p[0]<-139],.14)
L1([(-141.4,344.4),(-142.6,349.)],.35);[L1([(-150+i*1.1,346.6+.0-i*.19*-1*-1),(-149.3+i*1.1,348.4-i*.19*-1*-1)],.22) for i in range(5)]
def bput(n,x,y,ang,low=False,ob=.0,dz=0.):
    """소품을 세계 각도(정면이 보는 방향, 라디안)로 놓음"""
    if n not in PV.INFO:return False
    PV.place(B,n,x,y,PV.facing(cos(ang),sin(ang)),float((Fr if low else Fz)(x,y))+dz,collide=False);PVN[n]=PVN.get(n,0)+1
    if ob:obs(Point(x,y).buffer(ob,quad_segs=2))
    return True
for x,y,n in((-143.8,347.7,'st_lane_sep'),(-146.5,348.1,'st_lane_sep')):bput(n,x,y,1.396,True,.3)
for x,y in((-143.2,345.4),(-145.4,345.8),(-141.6,346.9)):bput('st_post_orange' if x!=-145.4 else 'st_post_bent',x,y,rs.uniform(0,6),True,.12)
for x,y in((-178.6,357.6),(-181.4,358.1),(-184.4,358.6)):bput('st_post_orange',x,y,0,True,.12)
# ---------- 상가 가로등(흰 띠 간판이 붙은 짙은 기둥)
for x,y,a in((-140.6,351.2,1.4),(-158.6,346.0,1.4),(-161.4,354.1,1.4),(-180.6,350.0,1.4),(-184.6,358.9,1.4),(-162.6,388.0,1.4),(-184.4,392.0,1.4),(-184.8,414.5,.1)):bput('st_lamp_twin',x,y,a,False,.16)
for x,y in((-140.6,351.2),(-158.6,346.),(-161.4,354.1),(-180.6,350.),(-184.6,358.9),(-162.6,388.0)):
    z=float(Fz(x,y))
    for a in(.0,1.571,3.14,4.71):d=np.array([cos(a),sin(a)]);t=np.array([-d[1],d[0]]);c=np.array([x,y])+d*.105;G=Face(c-t*.13,c+t*.13);G=G if G.n@d>0 else Face(G.b,G.a);P4('zna_at',[G.p(0,0,z+2.0),G.p(G.L,0,z+2.),G.p(G.L,0,z+3.55),G.p(0,0,z+3.55)],None,uv=A3K['bann'])
# ---------- 큰길 보도: 벚나무 자리의 가로수, 난간, 신호등, 상자들
CWs=LineString(CW2[2:])
def along(P,d,t0,t1,st):
    L=LineString(P);R=L.parallel_offset(abs(d),'left' if d>0 else 'right');s=np.arange(t0,t1,st);return [(np.array(R.interpolate(q).coords[0]),np.array(R.interpolate(min(q+.3,R.length)).coords[0])) for q in s if q<R.length-.5]
sW=SG(CW2[3:],WB)
for p,q in along(CW2[3:],.42*sW,8.,120.,2.03):
    if XB.distance(Point(p))<.4 or np.hypot(p[0]+140.,p[1]-424.4)<4.2 or LIDS.distance(Point(p))<1.4 or not WB.buffer(.1).contains(Point(p)):continue
    d=(q-p)/np.hypot(*(q-p));bput('st_guard_green',*p,np.arctan2(d[0],-d[1]));obs(LineString([p-d*1.,p+d*1.]).buffer(.07))
TREES=[(-134.6,364.,7.6,3),(-135.8,381.,7.9,4),(-137.9,398.,7.4,5),(-157.,431.,8.2,14),(-177.6,432.,8.4,16),(-187.,432.2,8.,17)]
def ginkgo(x,y,h,s):
    """노란 은행나무와 발치의 흙, 낙엽(소품)"""
    bput(('st_ginkgo_tall','st_ginkgo_slim')[s%2],x,y,s*1.7);bput('st_tree_pit',x,y,1.57,dz=-.13);obs(Point(x,y).buffer(.3,quad_segs=2));g=np.random.default_rng(s)
    for _ in range(3):
        u,v=x+g.normal(0,1.5),y+g.normal(0,.9)
        if WB.buffer(-.6).contains(Point(u,v)) and LIDS.distance(Point(u,v))>1.:bput('st_leaves_patch',u,v,g.uniform(0,6.28),dz=.012)
for x,y,h,s in TREES:
    ginkgo(x,y,h,s)
for i,x in enumerate((-164.2,-162.5,-160.8,-181.6,-179.9,-184.6)):bput(('st_hedge','st_hedge_thin')[i%4==2],x,432.1-(.35 if x>-170 else 0),-1.57 if i%2 else 1.57);obs(box(x-.85,431.4,x+.85,432.5))
# 신호등, 도로등, 표지
for x,y,a in((-132.8,351.6,.1),(-130.2,340.6,1.75),(-140.4,425.2,.35)):bput('st_signal_car',x,y,a+0.,False,.2)
for x,y,a in((-134.6,352.4,-.6),(-131.2,338.4,.0),(-139.2,426.2,.0),(-133.4,343.2,1.4)):bput('st_signal_ped',x,y,a,False,.2)
for x,y,a in((-134.2,373.,0.),(-139.8,416.4,.1),(-152.4,431.,1.5),(-176.,432.8,1.5)):lamp_road(x,y,a,9.8)
def psign(x,y,ks,ang,h=2.3,k='lgry'):
    z=float(Fz(x,y));pipe([(x,y,z-.05),(x,y,z+h+.65*len(ks)+.05)],.032,8,k);d=np.array([cos(ang),sin(ang)]);t=np.array([-d[1],d[0]])
    for i,q in enumerate(ks):
        w=.56 if AR3(q)<1.3 else .9 if q=='t_ow' else 1.5;hh=w/AR3(q);c=np.array([x,y])+d*.045;G=Face(c-t*w/2,c+t*w/2);G=G if G.n@d>0 else Face(G.b,G.a);zz=z+h+i*.64
        if q in('t_np','t_ne','t_30'):V=[G.p(w/2+w/2*np.cos(a),.0,zz+w/2+w/2*np.sin(a)) for a in np.linspace(0,2*np.pi,21)]+[G.p(w/2,0,zz+w/2)];u0,v0,u1,v1=A3K[q];U=[((u0+u1)/2+(u1-u0)*.49*np.cos(a),(v0+v1)/2-(v1-v0)*.49*np.sin(a)) for a in np.linspace(0,2*np.pi,21)]+[((u0+u1)/2,(v0+v1)/2)];T=[[j,j+1,21] for j in range(20)];n=np.tile(np.r_[G.n,0],(22,1));mesh('zna_at',V,n,U,T);cpt(AT,np.array(V)-np.r_[G.n,0]*.012,-n,[t_[::-1] for t_ in T],'lgry')
        elif q=='t_stop':V=[G.p(-.05,0,zz+.55),G.p(w+.05,0,zz+.55),G.p(w/2,0,zz)];u0,v0,u1,v1=A3K[q];n=np.tile(np.r_[G.n,0],(3,1));mesh('zna_at',V,n,[(u0,v0+.0002),(u1,v0+.0002),((u0+u1)/2,v1)],[[2,1,0]]);cpt(AT,np.array(V)-np.r_[G.n,0]*.012,-n,[[0,1,2]],'lgry')
        else:P4('zna_at',[G.p(0,0,zz),G.p(w,0,zz),G.p(w,0,zz+hh),G.p(0,0,zz+hh)],None,uv=A3K[q]);fbx(G,'lgry',0,w,-.015,0,zz,zz+hh,'klrtb')
    obs(Point(x,y).buffer(.12,quad_segs=2))
psign(-139.2,342.9,['t_np','t_30'],1.4);psign(-183.8,360.0,['t_stop'],-1.7);psign(-135.,356.6,['t_ow'],-.2);psign(-141.,388.,['t_np'],.0,2.2) if 0 else None;psign(-186.6,430.6,['t_np'],1.57);psign(-133.6,390.4,['t_np'],.1);psign(-172.,433.,['t_road2'],1.57,3.);psign(-186.,389.,['t_ne'],.1)
# 보도 위의 상자와 물건
for n,x,y,a,o in(('st_box_green',-147.2,344.2,1.396,.5),('st_box_grey',-138.6,357.4,.0,.35),('st_cabinets',-139.9,392.4,.05,.0),('st_postbox',-142.3,408.6,.08,.35),('st_pay_machine',-164.6,428.6,1.57,.35),('st_recycle',-139.4,371.4,.0,.4),('st_notice_tall',-133.4,349.6,.4,.3),('st_chain_posts',-187.4,417.,.1,0),('st_cone_blue',-187.8,419.6,.2,.2),('st_cone_blue',-188.2,421.4,.4,.2),('st_cone_blue',-187.6,412.6,1.,.2),('st_scooter_box',-179.4,390.6,-1.2,.45),('st_trash_net',-168.6,357.3,-1.75,.5),('st_card_bundle',-173.4,358.6,-1.75,.3),('st_food_ramen',-174.9,358.7,-1.75,.25),('st_food_kushi',-165.9,357.1,-1.75,.25),('st_food_grid',-160.6,426.9,1.57 if 0 else .8,.25),('st_trash_net',-176.4,392.2,1.39,.5),('st_cone_stack',-184.2,351.6,1.4,.25),('st_cone_disc',-176.,349.9,1.4,.2),('st_cone_disc',-181.,350.6,1.4,.2),('st_food_grid',-144.6,414.4,.1,.25),('st_mirror',-177.6,389.6,2.6,.2),('st_menu_stand',-164.2,357.,-1.75,.3),('pv_sign_chalk_a',-170.3,357.9,-1.75,.3),('st_flower_stand',-143.9,391.4,.0,.0),('st_ashtray',-157.8,389.4,-1.7,.2),('st_sign_spin',-141.4,395.8,.1,.3),('st_parking_sign',-179.4,349.6,1.396,.4),('st_box_grey',-185.2,402.6,.1,.35),('st_dumpster',-171.6,391.8,1.39 if 0 else -1.75,.0)):
    if n=='st_dumpster':bput(n,-170.6,393.1,-1.75,False,.6);continue
    bput(n,x,y,a,False,o)
for x,y,a in((-134.2,354.4,.3),(-133.0,356.4,.2),(-132.7,358.6,.1),(-133.,360.8,.0)):bput('st_bollard_sus',x,y,a,False,.14)
# 자전거 세우는 곳(북쪽 모퉁이): 두 줄, 짙은 난간과 화단
BK=['st_bike_city','pv_bike_black','st_bike_electric','pv_bike_sport','st_bike_folding','pv_bike_rust','st_bike_city','pv_bike_fold']
for i in range(24):
    x=-164.2+i*.50;y=428.55+.10*sin(i*2.1);bput(BK[(i*5+i//4)%len(BK)],x+.0,y-.75,rs.uniform(-.12,.12)+(0 if i%2 else 3.14))
obs(box(-164.8,426.6,-152.2,429.2))
for i in range(9):x=-165.6-i*.0;1
for i,(x,y,a) in enumerate(((-139.7,384.6,.0),(-139.9,385.3,.1),(-143.4,417.2,.1),(-143.5,418.,.0),(-186.6,396.4,.2),(-186.7,397.2,.1))):bput(BK[(i*3+1)%len(BK)],x,y,1.57+a);obs(Point(x,y).buffer(.45,quad_segs=2))
[bput('st_guard_green',x,429.75,1.57) for x in np.arange(-163.6,-152.,2.03)];obs(box(-164.8,429.6,-152.,429.9))
# ---------- 차. 이름이 있는 새 소품이 오면 먼저 쓰고, 없으면 있는 것을 씀
CAR=[k for k in PV.INFO if k.startswith('st_car')]
def car(x,y,h,ks,ob=False):
    """h는 차 앞이 향하는 각도. 소품의 앞은 -x쪽 끝이 아니라 옆면이 정면이므로 90도 돌려 놓음"""
    n=next((k for k in ks if k in PV.INFO),None)
    if n is None:return
    PV.place(B,n,x,y,np.degrees(h)+180.,float(Fr(x,y))+.03,collide=False);PVN[n]=PVN.get(n,0)+1
    if ob:d=np.array([cos(h),sin(h)]);obs(LineString([np.array([x,y])-d*2.3,np.array([x,y])+d*2.3]).buffer(1.,cap_style=2))
LA=np.arctan2(CW_[4][1]-CW_[5][1],CW_[4][0]-CW_[5][0])                       # 돌길의 방향(동쪽으로)
for x,y,h,ks,ob in((-158.8,348.6,LA+3.1416,('st_car_hatch',),1),(-166.6,349.9,LA+3.1416,('st_car_minivan',),1),(-172.6,351.0,LA+3.1416,('st_car_kei',),1),(-187.6,353.7,LA+3.1416,('st_car_van_white',),1),
    (-122.6,372.,1.72,('pz_taxi_b',),0),(-125.2,392.,1.72,('st_car_van_white',),0),(-117.6,384.,-1.42,('pz_taxi_k',),0),(-116.2,366.,-1.42,('st_car_hatch',),0),(-129.,411.,1.72,('st_car_truck',),0),(-121.6,357.,1.72,('st_car_minivan',),0),
    (-154.,436.0,.0,('st_car_truck',),0),(-177.5,441.2,.0,('pz_taxi_k',),0),(-183.,437.6,.0,('st_car_van_black',),0),(-146.,453.6,3.1416,('st_car_van_black',),0),(-160.,457.,3.1416,('pz_taxi_b',),0),(-177.,453.4,3.1416,('st_car_minivan',),0),(-133.,456.6,3.1416,('pz_taxi_k',),0),(-140.,444.2,.0,('st_car_kei',),0)):
    car(x,y,h,ks,ob)
# ---------- 걷는 곳 서쪽 바깥(x -190 너머): 돌길, 보도, 큰길이 그대로 이어짐
def ground2(mat,poly,uvm,z=Fz,rot=0.,dz=0.):
    c,s=cos(rot),sin(rot);a,b,e,d=poly.bounds
    for i in range(int(np.floor((a+.17)/4)),int(np.ceil((e+.17)/4))):
        for j in range(int(np.floor((b+.17)/4)),int(np.ceil((d+.17)/4))):
            for q in polys(poly.intersection(box(i*4-.17,j*4-.17,i*4+3.83,j*4+3.83))):v,f=tri(orient(q));B.addfix(mat,np.c_[v,z(v[:,0],v[:,1])+dz],np.tile([0,0,1.],(len(v),1)),np.c_[(v[:,0]*c+v[:,1]*s)/uvm,-(v[:,1]*c-v[:,0]*s)/uvm],f)
Fw=lambda x,y:Fz(x,y)+dzr(np.maximum(x,-259.),y)
for n,P in WX.items():
    m,um,low,rot=dict(lane=('zna_slb',4.8,1,-.17),walk=('zna_pav',2.4,0,.12),kerb=('zna_krb',3.6,0,0),road=('zna_rda',6.,1,0),bus=('zna_rdr',6.,1,0))[n];ground2(m,P,um,Fw if low else Fz,rot)
for P,S in WXK:
    L=LineString(P);n=int(L.length/2);Q=[np.array(L.interpolate(i/n,True).coords[0]) for i in range(n+1)]
    for a,b in zip(Q,Q[1:]):
        d=(b-a);k=np.array([d[1],-d[0]])/np.hypot(*d);a,b=(b,a) if WX['walk'].contains(Point((a+b)/2+k*.4)) else (a,b);P4('zna_krb',[(*a,float(Fw(*a))-.02),(*b,float(Fw(*b))-.02),(*b,float(Fz(*b))),(*a,float(Fz(*a)))],None,(3.6,3.6))
for y in(438.,441.4,444.6,450.4,454.,457.4):[ground2('zna_lin',box(x,y-.07,x+5,y+.07),2.,Fw,0.,.008) for x in np.arange(-258.,-191.,9.)]
ground2('zna_liy',box(-259.,447.5,-190.2,447.7),2.,Fw,0.,.008)
for x,y,h,s in((-200.,432.,8.,21),(-211.,432.2,8.6,22),(-223.,432.4,8.2,23),(-236.,432.6,8.6,24)):ginkgo(x,y,h,s)
for i in range(11):bput('st_hedge' if i%3 else 'st_hedge_thin',-204.-i*2.9+(i%3)*1.1,432.3,1.57)
for x,y in((-203.,361.3),(-222.,364.8),(-243.,368.4),(-204.,353.4),(-226.,357.6)):bput('st_lamp_twin',x,y,1.4)
for x,y,h,ks in((-205.,357.2,LA+3.1416,('st_car_kei',)),(-229.,361.4,LA+3.1416,('st_car_hatch',)),(-198.,440.,0.,('taxi_yellow',)),(-214.,436.6,0.,('st_car_van_white',)),(-221.,452.6,3.1416,('pz_taxi_b',)),(-240.,456.,3.1416,('st_car_truck',))):car(x,y,h,ks)
# 백화점 별관 서쪽의 낮은 유리 건물(PLATEAU 윤곽에 빠져 있어 사진을 보고 어림한 추정)
FS=faces([(-229.,346.6),(-198.6,340.8),(-196.9,350.6),(-199.4,352.6),(-227.4,357.4)])
P_=Polygon([(-229.,346.6),(-198.6,340.8),(-196.9,350.6),(-199.4,352.6),(-227.4,357.4)]);roofkit(P_,24.,77)
for i,F in enumerate(FS):
    lo=min(float(Fz(*F.a)),float(Fz(*F.b)))-.5;g=max(gf(F,0),gf(F,F.L))
    if i in(0,):wall(F,'pan',0,F.L,lo,24.,(),res=1.2);continue
    if i==3:bays(F,'pan',0,g+4.6,[(9.,'show',None,1),(3.,'lobby',None,0),(F.L-12.,'show','sora',1)],3.4,seed=31);curtain(F,g+4.6,24.,3.8,1.5,'stl')
    else:wall(F,'pan',0,F.L,lo,g+4.6,(),res=.5);ribbon(F,'pan',g+4.6,24.,3.8,.9,2.2,1.4,'dgry')

# 멀리 보이는 니시신주쿠의 높은 건물(PLATEAU의 윤곽과 높이). 벽은 흔한 유리벽과 세로 줄 그림
for i,b in enumerate(json.load(open(ZDIR+'/tower.json'))):
    A_=np.concatenate([np.array(R_[0]) for t,R_ in b['P']]);z0,z1=A_[:,2].min(),A_[:,2].max();t_={'2117':'rib','1804':'gla','21':'whi','1531':'glb','897':'glb'}.get(b['id'],('whi','bei','gry','glb')[i%4]);um,vm=FT[t_]
    for t,R_ in b['P']:
        if t=='W':wallpoly(FM_(t_),R_,z0,um,vm,z0,st=60.)
        else:roofpoly('zg_conc',R_,z0)
_f=Point(-150,200).buffer(486,quad_segs=24).intersection(box(-640,215,-260,620))
for q_ in cells(_f,40.):sheet('zg_asphb',q_,lambda x,y:np.interp(np.asarray(y,float),YG,[float(Fz(-258.,v)) for v in YG])*0+np.minimum(np.asarray([float(Fz(-258.,min(max(v,302.),560.))) for v in np.atleast_1d(np.asarray(y,float))]),9.),8.)
