import pickle
# 야스쿠니도리에서 선로 아래 굴다리와 좁은 보행 굴, 오모이데요코초를 지나 서쪽 출구 지상 광장까지의 거리 (2024~2025년 겨울의 모습, 흐린 낮으로 바꿈)
# 근거: 땅 높이와 다리·둑의 높이는 도쿄도 점군, 건물 윤곽과 높이는 PLATEAU, 길 선은 OSM, 앞면 모양은 스트리트뷰를 보고 계산하거나 추정. 자세한 구분은 NOTES.md
import sys;sys.path[:0]=[ZDIR+'/../kabukist',ZDIR]
from zog_plan import *
exec(compile(open(ZDIR+'/../kabukist/zkb_kit.py').read(),'zkb_kit','exec'))
from zog_atlas import AO2
rg=np.random.default_rng(31);cos,sin,rad=np.cos,np.sin,np.radians
def pan_(s,k,u,w,h,z,o=.03,lit=False,frame='zg_steel'):
    """그림 판. 이 구역의 그림(zog_atlas)과 가부키초 구역의 그림을 함께 씀"""
    if frame:s.box(frame,u-w/2-.03,u+w/2+.03,0,o,z-.03,z+h+.03)
    own=k in AO2;s.q(('zog' if own else 'zkb')+('_lit' if lit else '_at'),u-w/2,u+w/2,z,z+h,o+.006,uv=(AO2 if own else AO)[k],sub=(max(1,int(w)),max(1,int(h))))
Face.pan=pan_
exec(compile(open(ZDIR+'/zog_shop.py').read(),'zog_shop','exec'))
for _f in('zoy_kit','zoy_shop','zoy_wire','zoy_pv','zoy_ground','zna_ground'):exec(compile(open(ZDIR+f'/{_f}.py').read(),_f,'exec'))
# ---------- 땅: 어느 자리가 무엇인지
GBX=box(*GB).intersection(MINE).difference(box(-100,200,99,302));WGR=box(-216,124,-100,302)                       # WGR은 서쪽 광장 구역이 땅을 그리는 자리
DEX={'D3':[(-120.55,409.96),(-118.47,410.25),(-119.19,415.40),(-121.27,415.11)],'D4':[(-173.91,428.10),(-167.24,428.65),(-167.52,432.08),(-174.20,431.53)],'D1':[(-104.80,326.30),(-104.40,323.13),(-101.42,323.50),(-101.82,326.68)],'D2':[(-150.18,353.90),(-147.61,353.51),(-147.16,356.47),(-149.73,356.86)]}    # 신주쿠니시구치역 출구(그 구역이 준 좌표)
DP={k:Polygon(v) for k,v in DEX.items()};LIDS=unary_union([DP['D3'],DP['D4']])
BLOCK=Polygon(CE_[1:]+CE2+[CW]+[p for p in BW if p[1]<419][::-1][:-2]+[(-64.2,308.6),(-68.4,308.),(-102.6,305.2),(-101.4,302.),(-104.9,302.)])
WB=Polygon(CW2+[(-190,370)]);SWB=Polygon(CW_[1:]+[(-190,302.),(-126.,302.)])
GAP6=Polygon([(3.83,349.9),(5.3,349.9),(3.83,353.9)]);EB=Polygon([at(TR1,-41.),*CB_[1:],(8.4,303.),(-7.3,303.)]+[p for p in BE if 305<p[1]<409]+[CE]);CSB=Polygon(CS_+[(14.3,350),(3.83,350)]).buffer(0).union(GAP6)
NWS=Polygon([(-190,461.),(-150,462.5),(-122,463.),(-112.6,467.),(-106.,482),(-190,482)]);NES=Polygon([(-47.,469.),(-30,464.5),(-8.,470),(3.83,477.),(3.83,482),(-50,482)])
SOUTHX=Polygon([(8.4,303.),(14.3,303.),(14.3,331.),(9.4,334.4),(4.2,342.),(-10,342),(-4,320.6),(3.,316.6),(8.4,309.)])
side_=unary_union([BLOCK,WB,SWB,EB,CSB,NWS,NES]);banks=unary_union([BANKS,BANKN,MP,NP])
road=GBX.difference(unary_union([WGR,side_,banks,WK,RETW,box(-100,255,-7.3,303)]));rest=road
gv=GBX.difference(WGR).union(GAP6);kerb=lambda P,w=.22:path(P,w*2)
def floor_col():
    """충돌 바닥: 4m 칸(땅 높이 격자와 같음). 출구 구멍은 따로 덮개로 만들고, 높은 보도 자리는 뺌"""
    H=LIDS;A=unary_union([box(*GB).intersection(MINE),box(3.8,430,9.4,447),box(3.8,391,4.4,402.6),box(14.2,321,14.9,331)]).difference(unary_union([WKC]));n=0
    for i in range(int(np.floor((GB[0]+.17)/4)),int(np.ceil((GB[2]+1.17)/4))):
        for j in range(int(np.floor((GB[1]+.17)/4)),int(np.ceil((GB[3]+.17)/4))):
            for a in(0,2):
                for b in(0,2):
                    c=A.intersection(box(i*4-.17+a,j*4-.17+b,i*4+1.83+a,j*4+1.83+b))
                    if c.is_empty:continue
                    for P in(c.difference(H),c.intersection(H)):
                        for q in polys(P):v,f=tri(orient(q));B.col.append(np.c_[v,Fz(v[:,0],v[:,1])][f])
# 굴다리 옆의 높은 보도: 양끝 땅 높이를 이은 비탈
u_=lambda x,y:np.clip((np.asarray(x)*E1[0]+np.asarray(y)*E1[1]+178.)/43.4,0,1);T_=lambda x,y:np.asarray(x)*E2[0]+np.asarray(y)*E2[1]
def zw(x,y):
    t,u=T_(x,y),u_(x,y);a=Fz(E1[0]*-178.+E2[0]*t,E1[1]*-178.+E2[1]*t);b=Fz(E1[0]*-134.6+E2[0]*t,E1[1]*-134.6+E2[1]*t);return a*(1-u)+b*u
WKC=WK.buffer(.0);q=np.array([T(s,t) for s in np.linspace(-177.6,-135,40) for t in(TM+.2,TM+1.8,TR0)]);print('높은 보도: 땅과의 차이',(zw(q[:,0],q[:,1])-Fz(q[:,0],q[:,1])).round(2).min(),(zw(q[:,0],q[:,1])-Fz(q[:,0],q[:,1])).round(2).max())
floor_col()
for i in range(22):
    P=[T(-178+43.4*i/22,TM),T(-178+43.4*(i+1)/22,TM),T(-178+43.4*(i+1)/22,TR0+.05),T(-178+43.4*i/22,TR0+.05)];V=np.array([(*p,float(zw(*p))) for p in P]);P4('zog_ild',V,.25,uv=[(a/2.4,-b/2.4) for a,b in((43.4*i/22,0),(43.4*(i+1)/22,0),(43.4*(i+1)/22,3.6),(43.4*i/22,3.6))]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))
# ---------- 바닥
ARCW=Polygon([*CE2[1:],CW,(-83.,415.),(-88.2,399.5),(-89.2,405.8),(-91.6,413.5),(-93.2,422.4),(-101.8,423.4),(-104.2,419.),*[p for p in WF_[::-1]],(-107.,345.)]).buffer(0).intersection(BLOCK)
kr=unary_union([kerb(CE_[1:]),kerb(CE2),kerb(CW_),kerb(CW2),kerb(CB_),kerb(CS_)]).intersection(unary_union([BLOCK,WB,SWB,EB,CSB])).difference(LIDS)
ftile=ARCW.union(BLOCK.intersection(Polygon([(-104.6,408),(-93.,408),(-93.6,422.),(-88.6,423.),(-88.6,432),(-104.6,432)])).difference(QALL)).difference(kr);ftile=ftile.difference(Polygon([(-93.4,421.6),(-80,421.6),(-80,380),(-89.4,380)]));PLZ=BLOCK.intersection(box(-140,302,-60,345.5)).difference(unary_union([ftile,kr]));ALY=BLOCK.difference(unary_union([ftile,PLZ,kr]))
W_=ALY.intersection(box(-125,345,-104.6,360));ftile=ftile.union(W_);ALY=ALY.difference(W_)          # 아케이드 남쪽 끝의 좁은 조각도 타일
CALY=QALL.buffer(2.6,join_style=2).buffer(-2.6,join_style=2).difference(QALL).intersection(BLOCK)          # 가게 사이의 좁은 골목
HOL6=Polygon([(-7.9+a*.55+b*.835,427.+a*.835-b*.55) for a,b in((-2.9,-1.05),(2.9,-1.05),(2.9,1.05),(-2.9,1.05))])      # 지하상가 출구 계단의 구멍
cut_=unary_union([LIDS,PAL.buffer(-.5),QALL.buffer(-.10,join_style=2)]);ground('zg_kerb',kr.intersection(gv),1.);ground('zoy_tfl',ftile.difference(cut_).difference(CALY),2.4,rot=.08);ground('zog_mix',PLZ.intersection(gv).difference(cut_),3.,rot=.3);ground('zoy_ilb',ALY.difference(cut_).difference(CALY),2.4,rot=.15);ground('zoy_asp',CALY.difference(unary_union([cut_,kr])),3.,rot=.15)
inn=unary_union([f.buffer(-.8) for k,f in FOOT.items() if k not in MASS and k!='1805']);ground('zkb_pave',unary_union([WB,EB.difference(BANKS),SWB.difference(HALC.buffer(-.6)),CSB]).difference(unary_union([kr,LIDS,HOL6,inn])).intersection(gv),2.4,rot=.12);ground('zkb_pave',NWS.difference(unary_union([inn,banks])),2.4);ground('n6brk',NES.difference(unary_union([inn,banks])),2.4,rot=.25)
TB=unary_union([road.intersection(Polygon([at(TR1,-95),at(TR1,-36),at(TR1+3.3,-36),at(TR1+3.3,-95)])),road.intersection(LineString(CS_).buffer(3.1)),road.intersection(LineString(CW2[-5:]).buffer(3.1))]);LANE=road.intersection(Polygon([(-190,350),(-141.6,341),(-139.,352),(-190,362)]))
road6=road;RED6=unary_union([lane6([T(-181.,TR1),T(-120.,TR1)],.02,3.2),lane6(CS_,-.02,3.1)]);ground('zkb_busl',TB.difference(box(-92.,302.,14.3,482.)).buffer(0),5.);TB=unary_union([TB.difference(box(-92.,302.,14.3,482.)),RED6]);ground('zkb_slab',LANE,4.4,rot=-.17);ground('zg_asph',road.difference(unary_union([TB,LANE])),6.);ground('zg_conc',TUN.difference(BANKS.buffer(-99)),2.,rot=0) if 0 else None
ground('zog_tfl',TUNB,2.4)
# 서쪽 바깥(x -260까지)으로 이어지는 돌길, 보도, 큰길. 그리는 것은 zna_street.py
_ws=Polygon([(-190,352.4),(-259.9,364.6),(-259.9,358.2),(-190,345.9)]);_wn=Polygon([(-190,358.6),(-259.9,370.8),(-259.9,377.),(-190,366.)]);_wr=box(-259.9,433.6,-190,461.)
WX=dict(lane=Polygon([(-190,352.4),(-259.9,364.6),(-259.9,370.8),(-190,358.6)]),walk=unary_union([_ws,_wn,box(-259.9,421.,-190,433.38),box(-259.9,461.,-190,470.),Polygon([(-190,362.),(-187.,362.),(-187.,433.),(-201.,433.),(-198.,395.),(-198.,362.)]).intersection(box(-260,362,-190,433))]).difference(box(-259.9,433.38,-190,461)),road=box(-259.9,436.7,-190,461.),bus=box(-259.9,433.6,-190,436.7),kerb=box(-259.9,433.38,-190,433.6));WXK=[([(-190,433.6),(-259.9,433.6)],0),([(-190,352.4),(-259.9,364.6)],0),([(-190,358.6),(-259.9,370.8)],0)]
WX['walk']=WX['walk'].difference(WX['lane'])
def far_():
    o=Point(-150,200).buffer(488,quad_segs=24).intersection(box(-260,302,3.83,620)).difference(unary_union([box(*GB),*WX.values()]));o=o.difference(banks)
    for x0,x1,y0,y1,s in((-260,-190.17,302,563.83,8),(-190.17,3.83,481.83,563.83,8),(-260,3.83,563.83,620,30)):
        for x in np.arange(x0,x1,s):
            for y in np.arange(y0,y1,s):
                q=o.intersection(box(x,y,min(x+s,x1),min(y+s,y1)))
                if q.area>1e-4:sheet('zg_asphb',q,Fz,6.)
far_()
def L1(P,w=.15,m='zg_line',dash=None,on=None):
    P=[np.array(q,float) for q in P];g=path(P,w) if dash is None else unary_union([path([a+(b-a)*u,a+(b-a)*min(1,u+dash[0]/np.hypot(*(b-a)))],w) for a,b in zip(P,P[1:]) for u in np.arange(0,1,dash[1]/np.hypot(*(b-a)))]);ground(m,g.intersection(on or rest),1.,.006,False)
ZB=[];cross_=cross
def cross(c,L,w,ang,gap=.9):
    cross_(c,L,w,ang,gap)
    if w:d,n=np.array([cos(ang),sin(ang)]),np.array([-sin(ang),cos(ang)]);ZB.append(Polygon([np.array(c)+d*a+n*b for a,b in((-L/2,-w/2),(L/2,-w/2),(L/2,w/2),(-L/2,w/2))]).buffer(.5))
cross((-119.8,346.6),19.5,5.,.06,.92);cross((-119.4,335.2),17.,4.2,.0,.92);cross((-136.8,346.6),6.6,4.,1.45,.9);cross((-108.6,340.4),5.6,3.6,1.45,.9);road_=road;road=road.difference(unary_union(ZB))      # 오모이데요코초 앞 큰 건널목
for a in(.42,-.42):cross((-119.8,340.8),9.4,2.2,a,.92)
road=road_;cross((-129.8,425.6),19.5,4.6,.12,.92);road=road_.difference(unary_union(ZB[-1:]));cross((-111.,446.6),33.,13.5,1.5,.95);road=road_;cross((-22.7,406.2),18.6,4.4,.02,.92);cross((8.6,322.4),14.6,4.6,1.23,.92);cross((-23.,466.),0,0,0)              # 굴다리 서쪽 큰 건널목, 신주쿠도리 건널목
rest=road.difference(unary_union(ZB))
for d in(-5.8,-2.9,.0,2.9,5.8):
    L1([(-118.4+d*1.05,350.6),(-120.6+d*1.05,366.),(-124.6+d*1.05,392.),(-128.6+d*1.05,421.)],.13 if d else .22,dash=(3,8) if d else None);L1([(-117.8+d*.9,303.),(-118.6+d*.9,331.)],.13 if d else .22,dash=(3,8) if d else None)
for d in(4.4,8.,11.6):L1([T(-225,TR1+d),T(-190,TR1+d),T(-134,TR1+d-.2*(d>8))],.13,dash=(5,9))
L1([T(-190,TR1+3.4),T(-134,TR1+3.4)],.15,'zg_yline',dash=(4,8));L1([(-85.8,442.),(-48.,435.4)],.13,dash=(5,9));L1([(-86.,446.6),(-48.,442.)],.2,'zg_yline');L1([(-88,461.),(-51,463.5)],.13)
for d in(-13,-9.5,-6.,.0,6.,9.5,13.):L1([(-190,447.6+d),(-150,447.4+d),(-122,447.+d)],.13 if d else .22,'zg_line' if d else 'zg_yline',dash=(5,9) if d else None)
for d in(-6.6,-3.4,.0,3.4,6.4):L1([(-25.+d,403),(-19.5+d,375.),(-12.+d,352.),(-3.6+d,335.)],.13 if d else .2,'zg_line' if d else 'zg_yline',dash=(5,9) if d else None);L1([(-26.5+d*1.1,410.),(-30.+d*1.4,440.)],.13,dash=(5,9))
def tac(P,w=.3,dz=.02,z=None):
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),4.):
            d=(q-p)/np.hypot(*(q-p));n=np.array([-d[1],d[0]])*w/2;L=np.hypot(*(q-p));P4('zn6_tac',[(*c,float((z or Fz)(*c))+dz) for c in(p-n,q-n,q+n,p+n)],.3,uv=[(0,.25),(L/1.2,.25),(L/1.2,0),(0,0)])
tac([(-108.4,309),(-109.,330.)]);tac([(-111.6,349),(-114.8,376.),(-118.2,407.)]);tac([(-116.8,419),(-110.,426.9),(-96,427.4),(-87.6,423.6)]);tac([(-135.6,354),(-136.,370.),(-141.6,411.),(-144.4,422.)]);tac([T(-178,391.6),T(-134.6,391.6)],z=zw,dz=.015)
tac([(-37.4,407),(-32.6,389.),(-25.,358.),(-20.,340.)],dz=.02);tac([(-11.6,408),(-8.8,388.),(-2.,360.),(6.4,344)])
# ---------- 철길 둑
def wallrun(mat,P,z0,z1,op=None,uvm=2.,res=.4,o=0.,flip=False):
    """꺾은선 벽. op=(가운데 점, 반폭, 문 위 높이)이면 그 자리를 비움"""
    P=P[::-1] if flip else P;L=0.
    for a,b in zip(P,P[1:]):
        a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));cu=[0,l]
        if op:
            x=LineString([a,b]).intersection(LineString([(-90,TY(-90)),(20,TY(20))]))
            if not x.is_empty and Point(op[0]).distance(x)<6:u=np.hypot(x.x-a[0],x.y-a[1]);cu=[0,u-op[1],u+op[1],l]
        F=Face(a,b)
        for i,(u0,u1) in enumerate(zip(cu,cu[1:])):
            g=(lambda x,y:np.full(np.shape(x),op[2])) if len(cu)==4 and i==1 else z0
            for p,q in seg(F.p(u0,o,0)[:2],F.p(u1,o,0)[:2],5.):side(mat,p,q,g,z1,res,uvm)
TOP=5.1;WS_=[p for p in BW if 308<p[1]<419];WS_=[(-64.2,308.6)]+WS_+[CW];ES_=[p for p in BE if 306<p[1]<409]+[CE];tz=lambda x:float(Fz(x,TY(x)))+2.15
eastwall(WS_,tz(-64.5));sheet('zog_ball',unary_union([BANKS,BANKN,DECK]).intersection(box(-300,300,20,900)),TOP,3.);sheet('zog_ball',box(-63.6,297.9,-1.4,300.),TOP-.02,3.)      # 남쪽 끝의 띠는 JR 승강장 구역의 자갈(y 298까지)과 잇는 것
# 동쪽 둑의 벽과 가림벽, 굴다리 북쪽 둑은 zn6_street.py
side('zg_white',(-64.2,308.6),(-68.4,308.),2.,9.6,.3,1.8);side('zg_white',(-102.6,305.2),(-101.2,300.),4.,9.4,.3,1.8)                                               # 건물과 둑 사이를 막은 흰 가림벽
# 굴다리의 벽과 들보, 좁은 보행 굴은 zn6_bridge.py. 같은 이름을 다른 파일이 덮어쓰므로 여기서 챙겨 둠
K6V={k:globals()[k] for k in 'MP NP DECK CW CE BW BE NB TY tz TUNB TR0 TR1 RETW E1 E2 T TOP zw Fz'.split()}
# ---------- 철길과 전차선 기둥
RW,RE=LineString([p for p in BW]),LineString([p for p in BE])
def tk(f,y):return (xw(y)*(1-f)+xe(y)*f,y)
for i in range(8):
    f=.07+.86*(i+.5)/8
    for o in(-.53,.53):
        P=[(tk(f,y)[0]+o,y,TOP+.16) for y in np.r_[298.,np.arange(302,561,18.)]]
        for a,b in zip(P,P[1:]):G=Face(a[:2],b[:2]);G.box('zog_rail',0,G.L,-.03,.03,TOP,TOP+.17,'flrtk'[0:1]+'kt')
    P=[(tk(f,y)[0],y) for y in np.r_[298.,np.arange(302,561,18.)]];sheet('zg_conc',path(P,2.4),TOP+.03,3.)
    for y0,y1 in zip(np.arange(308,540,32.),np.arange(340,572,32.)):a,b=tk(f,y0),tk(f,y1);tube('zg_dark',[(*a,TOP+5.1),(*b,TOP+5.1)],.015,4);m=tk(f,(y0+y1)/2);tube('zg_dark',[(*a,TOP+6.2),(*m,TOP+5.4),(*b,TOP+6.2)],.015,4)
for y in np.arange(308,540,32.):
    a,b=np.array(tk(.015,y)),np.array(tk(.985,y));zt=TOP+6.9
    for p in(a,b):
        for dx,dy in((-.2,-.2),(.2,-.2),(.2,.2),(-.2,.2)):tube('zg_metal',[(p[0]+dx,p[1]+dy,TOP-.1),(p[0]+dx,p[1]+dy,zt+.6)],.035,5)
        for z in np.arange(TOP,zt,.8):tube('zg_metal',[(p[0]-.2,p[1]-.2,z),(p[0]+.2,p[1]-.2,z+.8)],.02,4);tube('zg_metal',[(p[0]-.2,p[1]+.2,z+.8),(p[0]+.2,p[1]+.2,z)],.02,4)
    n=int(np.hypot(*(b-a))/1.2)
    for z in(zt-.25,zt+.45):tube('zg_metal',[(*a,z),(*b,z)],.04,6)
    for i in range(n):p,q=a+(b-a)*i/n,a+(b-a)*(i+1)/n;tube('zg_metal',[(*p,zt-.25 if i%2 else zt+.45),(*q,zt+.45 if i%2 else zt-.25)],.022,4)
    for i in range(8):p=tk(.07+.86*(i+.5)/8,y);tube('zg_dark',[(*p,zt-.25),(*p,TOP+5.1)],.03,5)
exec(compile(open(ZDIR+'/zog_alley.py').read(),'zog_alley','exec'))
exec(compile(open(ZDIR+'/zog_ave.py').read(),'zog_ave','exec'))
for _f in('zna_face','zn6_bridge','zna_block','zna_yard','zna_street','zn6_build','zn6_street'):exec(compile(open(ZDIR+f'/{_f}.py').read(),_f,'exec'))
# ---------- 빛 계산용 가림판: 옆 구역의 건물과 다리(strip.py가 뺌)
from shapely.geometry import MultiPolygon
for P,z0,z1 in((Polygon([(-105.7,231.3),(-97.3,272.8),(-100.9,303.),(-68,303),(-68,231)]),3.,44.),(HALC.buffer(-.4).difference(Polygon([(-176.9,349.3),(-197.,353.3),(-199.4,341.2),(-179.3,337.2)])),3.,45.),(Polygon([(-114.,258),(-104,258),(-99,275),(-98.3,299.8),(-125,299.8),(-150,299.8),(-150,290),(-125,288.4),(-113.6,287)]),10.45,11.3),*[(KEEPK[k].buffer(-.3),0.,h) for k,h in(('891',36.),('2139',30.),('1055',28.),('2197',30.))]):prism('zog_pv',P,z0,z1)
for x,y,a,b,h in((40,470,30,20,30.),(45,500,24,30,34.),(48,360,30,60,32.),(40,420,20,24,30.)):prism('zog_pv',box(x-a/2,y-b/2,x+a/2,y+b/2),-1.,h)
nu,nv=64,16;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-.10,np.pi/2,nv+1);T_h,P_h=np.meshgrid(th,ph);D_=np.stack([cos(P_h)*cos(T_h),cos(P_h)*sin(T_h),sin(P_h)],-1).reshape(-1,3)
B.addfix('zg_sky',np.array([-150.,200.,0.])+D_*500,-D_,np.c_[T_h.ravel()/(2*np.pi)*2,np.clip(1-P_h.ravel()/(np.pi/2),.002,.998)],[f for j in range(nv) for i in range(nu) for q in[j*(nu+1)+i] for f in([q,q+1,q+nu+2],[q,q+nu+2,q+nu+1])])
sheet('zog_pv',Point(-60,400).buffer(330,quad_segs=8).difference(unary_union([box(-216,255,14.3,482),box(-260,302,3.83,620)])),-1.)
# ---------- 걷는 구역
SS=Polygon([(-107.62,257.),(-111.2,268.),(-109.3,280),(-104.9,300.),(-104.9,302.2),(-101.4,302.2),(-101.6,300),(-99.2,290),(-98.3,272.8),(-101.,257.)]);SS=Polygon([(-107.62,257.),(-109.4,258.2),(-111.4,262.),(-110.6,268),(-108.6,280),(-104.6,300),(-104.9,302.2),(-101.4,302.2),(-101.3,299.),(-99.4,286),(-98.4,272.8),(-100.55,257.)]).difference(unary_union([Point(p).buffer(.52,quad_segs=5) for p in((-112.6,268.5),(-106.5,268.5),(-111,282),(-104,284))]))
cz=lambda c,L,w,a:Polygon([np.array(c)+np.array([cos(a),sin(a)])*u+np.array([-sin(a),cos(a)])*v for u,v in((-L/2,-w/2),(L/2,-w/2),(L/2,w/2),(-L/2,w/2))])
XING=unary_union([cz((-119.8,346.6),24,5.,.06),cz((-119.4,335.2),21.,4.2,0),cz((-119.6,341.),20,7,0),cz((-136.8,346.6),11,4.,1.45),cz((-108.6,340.4),9,3.6,1.45),cz((-129.8,425.6),26,4.6,.12),cz((-22.7,406.2),25,4.4,.02)])
WALLB=unary_union([PAL,QALL,banks.difference(TUNB),HALC,*[f for k,f in FOOT.items() if k not in MASS and k!="1805"],*KEEPK.values(),*BIGP]).buffer(.12,join_style=2)
REG=unary_union([SS,BLOCK.buffer(.05),XING,WB.intersection(box(-186,340,-120,433.6)),SWB.intersection(box(-158,302,-125,345)),TUN.buffer(.0),EB,CSB,WK,SOUTHX.intersection(box(9.5,321.8,14.4,335)),cz(T(-178.4,391.2),1.6,3.4,-.2328),cz(T(-134.2,391.2),1.6,3.4,-.2328),box(2.,391,4.2,402).difference(KEEPK['1055']).difference(KEEPK['891'])]).intersection(GBX.buffer(.3)).difference(WALLB.difference(TUN.buffer(.02)))
SEAMS=[box(14.1,321.5,14.8,330.5),box(3.4,391,4.2,402.5),Polygon([(5.7,432.8),(6.7,432.8),(9.6,444.3),(8.6,444.3)]),box(-107.75,256.5,-100,257.4)]                                                       # 옆 구역과 이어지는 곳: 충돌벽을 세우지 않음
OBX=unary_union([o.buffer(.02,join_style=2) for o in OBS]);NLINK=Polygon([(3.4,431.),(6.2,433.1),(9.2,444.1),(3.4,446.1)]).difference(KEEPK['891'].buffer(.12));CORNER=[box(-166.2,356.9,-164.6,358.4),box(-157.4,429.6,-154.7,431.4),box(-108.5,344.2,-107.2,345.6),box(-170.1,368.8,-169.1,369.8),box(-176,412.9,-172.4,417.9),box(-155,427.8,-146.3,431.8),box(-117.7,425,-116.5,426.2),box(-10.5,426.6,-8.8,428.6)]     # 가로등과 난간 뒤라 들어갈 수 없는 구석
AREA=unary_union([REG,NLINK]).difference(OBX).difference(unary_union(CORNER)).buffer(-.5,join_style=2).buffer(.5,join_style=2)
gs_=sorted(polys(AREA),key=lambda p:-p.area);print('나뉜 구역',[(round(p.area),[round(v) for v in p.representative_point().coords[0]]) for p in gs_[:8]]);AREA=gs_[0]
OUTZ=Polygon(AREA.exterior,[r for r in AREA.interiors if Polygon(r).area>.03]).simplify(.02).difference(LIDS);OUTZ=max(polys(OUTZ),key=lambda p:p.area);print('걷는 구역',round(OUTZ.area),'m2, 구멍',len(OUTZ.interiors),'가게 칸',cnt)
sm=unary_union(SEAMS);pickle.dump(OUTZ,open(os.environ['WORK']+'/outz.pkl','wb')) if os.environ.get('WORK') else None      # 걷는 길을 고칠 때 봄(fix_route.py)
def cz0(p):return float(zw(*p)) if WK.buffer(.1).contains(Point(p)) else float(Fz(*p))
for r in [OUTZ.exterior,*OUTZ.interiors]:
    c=np.array(r.coords)
    for a,b in zip(c,c[1:]):
        for p,q in seg(a,b,4.):
            if sm.contains(Point((p+q)/2)):continue
            z=min(cz0(p),cz0(q),cz0((p+q)/2))-.7;cw(p,q,z,10.4)
# 서쪽 광장 지붕 밑, 바닥이 가게 벽까지 닿지 않던 좁은 틈(x -100 동쪽)을 메움
WGY,WGZ=np.arange(252,305,4.),np.array([6.85,6.75,6.62,6.61,6.6,6.42,6.27,6.21,6.15,6.11,6.1,6.04,5.98,5.95])
GAP=Polygon([(-101.9,252.2),(-100.35,259.5),(-100.35,295.6),(-101.1,302),(-99.3,300.5),(-98.4,293),(-97.3,285),(-96.6,276),(-97.1,271),(-99.3,259.6),(-100.6,252.6)])
for y in np.arange(252,303,1.):sheet('zg_granite',GAP.intersection(box(-103,y,-95,y+1)),lambda x,y:np.interp(y,WGY,WGZ)-.03,2.)
for k,m in(('D3','zog_lid'),('D4','zog_lid2')):sheet(m,DP[k],up(.004),2.4,False,.3)
RAISEDZ=[(7.7,True,OUTZ)]
if os.environ.get('WG_OUT'):json.dump([np.array(OUTZ.exterior.coords).tolist(),[np.array(r.coords).tolist() for r in OUTZ.interiors]],open(os.environ['WG_OUT'],'w'))    # mkjson.py가 걷기 경로를 찾을 때 씀
# ---------- 재질 가짓수 줄이기: 오모이데요코초 작업 구역(N5) 안에서만 무늬 없는 재질을 그림 한 장의 색 칸으로 옮김(이웃 구역은 그대로)
def fold_mats(x0,x1,to):
    for m,(n,k) in to.items():
        if m not in B.v:continue
        v,nn,uv,lm,f=[np.concatenate(q[m]) for q in(B.v,B.n,B.uv,B.lm,B.f)];c=v[f].mean(1)[:,0];ok=(c>x0)&(c<x1)
        if not ok.any():continue
        for q in(B.v,B.n,B.uv,B.lm,B.f,B.cnt):q.pop(m)
        for e,w in((~ok,None),(ok,(n,k))):
            if not e.any():continue
            i,j=np.unique(f[e],return_inverse=True);B.add(w[0] if w else m,v[i],nn[i],np.tile(uc(w[1]),(len(i),1)) if w and w[1] else uv[i],lm[i],j.reshape(-1,3))
fold_mats(-127.,-60.,dict(zg_dark=(AT,'blk'),zkb_blk=(AT,'blk'),zg_metal=(AT,'stl'),zg_navy=(AT,'navy'),zkb_grn=(AT,'grn'),zg_cream=(AT,'crm'),zkb_redp=(AT,'red'),zg_fin=(AT,'gry'),zg_finl=(AT,'stl'),zkb_truck=(AT,'lgry'),zog_rail=(AT,'brn'),zkb_bark=(AT,'dbrn'),zkb_warm=(LIT,'lyel'),lampr=(LIT,'red'),zg_glass=('zg_win',None),zkb_side=('zg_conc',None),zog_grn=(AT,'dgrn'),zog_tce=(AT,'crm'),zog_lid3=('zoy_shut',None),zkb_busl=('zg_asph',None),zog_ball=('zg_conc',None),zg_glow=(LIT,'wht'),zg_yline=(AT,'yel')))
