# ---------- 걷는 구역
WEST=[(_l(24.),24.),(_l(-5.),-5.)]                                            # x=110.4 가운데 막는 쪽(y>284.6). 남쪽은 동쪽 출구 광장과 이어짐
REG=bx(-160,203,-26,26).union(bx(-150,-128,-40,0)).intersection(EASTX.buffer(.06));ST=unary_union([unary_union(e.zones()) for e in EX_]);SEAL=unary_union([bx(e.uc+e.w0-.3,e.uc+e.w2-.0,e.vf-.06,e.vf+.06) for e in EX_ if e.k!='B7']+[bx(EX_[4].uc+EX_[4].w1,EX_[4].uc+EX_[4].w2,EX_[4].vf-.06,EX_[4].vf+5.26),bx(EX_[4].uc+EX_[4].w0-.3,EX_[4].uc+EX_[4].w1+.1,EX_[4].vf+5.14,EX_[4].vf+5.26)])   # B7의 아래 계단은 책방 앞 트인 자리 밑을 지나므로 그 자리의 옆과 뒤만 막음
FENCE=[[(-160.,24.),(-120.,24.)],[(-79.5,24.),(-70.,24.)],[(9.,24.),(16.,24.)],[(43.5,24.),(56.,24.)],[(153.,24.),(181.,24.)],[(-66.,-24.),(-52.,-24.)],[(32.,-24.),(43.,-24.)],[(153.,-24.),(179.,-24.)],[(202.6,-13.),(202.6,14.)],[(-106.5,-18.),(-101.5,-18.)],WEST]
OPENL=LineString([(_l(-5.),-5.),(_l(-45.),-45.)])
FL_=unary_union([path(f,.12) for f in FENCE]);BLKA=unary_union([BLK,*[FOOT[b['id']] for b in BG],INS.buffer(.02),KB,*[l.buffer(20.,single_sided=True,join_style=2) for l in OWN if l.length<17]]).difference(R6.buffer(.06,join_style=2))
# 동쪽 출구 광장 구역(z_eastground)이 광장 쪽에 지은 가게 앞면. 걷는 구역이 가게 안으로 들어가지 않게 뺌
SHOPW=Polygon((np.array([(100.,250.),(106.2,262.6),(111.3,273.15),(119.05,275.05),(120.3,274.2),(118.2,269.5),(107.9,248.)])-O0)@np.stack([DU,DV]).T).buffer(.12,join_style=2);BLKA=BLKA.union(SHOPW)
free=REG.difference(unary_union([BLKA,FL_])).difference(unary_union(OBS).buffer(.02,join_style=2)).buffer(-.40,join_style=2).buffer(.40,join_style=2)
gs_=sorted(polys(free),key=lambda p:-p.area);print('나뉜 구역',[(round(p.area),[round(v) for v in p.representative_point().coords[0]]) for p in gs_[:10]]);AREA=gs_[0]
for f in FENCE:
    q=path(f,.1).intersection(AREA.buffer(.9)).difference(unary_union([BLKA,unary_union(OBS)]));L_=LineString(f).intersection(q)
    for l in getattr(L_,'geoms',[L_]):
        if l.length<.5:continue
        P_=[np.array(c) for c in l.coords];railing(P_,1.05,2.4,3,'zg_metal')
        for a,b in seg(P_[0],P_[-1],2.4)[::2]:
            if np.hypot(*(b-a))<2.:continue
            g=float(Fz(*(a+b)/2));[H_.box('zg_orgp',.3,H_.L-.3,.03,.06,g+.52,g+.86,'flrtb') for H_ in(Face(a,b),Face(b,a))]
LOB=unary_union([e.rect(e.sf-.1,e.sf+.4,e.w2,e.w3) for e in EX_]);AREA=unary_union([AREA.difference(SEAL),ST.difference(SEAL),LOB]).buffer(.005,join_style=2);gs_=sorted(polys(AREA),key=lambda p:-p.area);AREA=gs_[0];print('이은 뒤',[round(p.area) for p in gs_])
OUTZ=Polygon(AREA.exterior,[r for r in AREA.interiors if Polygon(r).area>.03]).simplify(.02);END0=unary_union([LineString([e.P(max(0.,e.sf),e.w0)[:2],e.P(max(0.,e.sf),e.w1)[:2]]).buffer(.12) for e in EX_])
def soft(r):
    """지하 통로로 열린 계단 아래 끝의 변은 잘게 나눔: 벽이 아니라 이어진 자리라 밀기 검사 대상이 아님"""
    c=np.array(r.coords);o=[c[0]]
    for a,b in zip(c,c[1:]):k=int(np.hypot(*(b-a))/.4)+1 if END0.contains(LineString([a,b])) else 1;o+=[a+(b-a)*i/k for i in range(1,k+1)]
    return o
OUTZ=Polygon(soft(OUTZ.exterior),[soft(r) for r in OUTZ.interiors]);STB=unary_union([ST.buffer(.05),LOB.buffer(.05)]).difference(SEAL.buffer(.03))
for r in [OUTZ.exterior,*OUTZ.interiors]:
    c=np.array(r.coords)
    for a,b in zip(c,c[1:]):
        for p,q in seg(a,b,3.):
            if STB.contains(Point((p+q)/2)) or OPENL.distance(Point((p+q)/2))<.1:continue
            cw(p,q,lambda x,y:Fz(x,y)-.5,8.6)
# ---------- 세계 좌표로 돌림
RM=np.stack([DU,DV]);tw=lambda P:np.concatenate([np.asarray(P)[...,:2]@RM+O0,np.asarray(P)[...,2:]],-1);tn=lambda N:np.concatenate([np.asarray(N)[...,:2]@RM,np.asarray(N)[...,2:]],-1)
for k in B.v:B.v[k]=[tw(v) for v in B.v[k]];B.n[k]=[tn(v) for v in B.n[k]]
B.charts=[(x,y,w,h,tw(P).astype('f4'),tn(N).astype('f4')) for x,y,w,h,P,N in B.charts];B.col=[tw(c) for c in B.col];LAMPS=[(*(np.array(l[:2])@RM+O0),*l[2:]) for l in LAMPS];KCOLS=[(*(np.array(l[:2])@RM+O0),*l[2:]) for l in KCOLS]
OUTZ=Polygon(tw(np.array(OUTZ.exterior.coords)),[tw(np.array(r.coords)) for r in OUTZ.interiors]);print('걷는 구역',round(OUTZ.area),'m2, 구멍',len(OUTZ.interiors))
RAISEDZ=[(5.7,True,OUTZ)]
# ---------- 하늘: 서쪽 광장 구역과 같은 그림의 돔(최종판에서는 뺌)
nu,nv=64,16;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-.10,np.pi/2,nv+1);T_h,P_h=np.meshgrid(th,ph);D_=np.stack([cos(P_h)*cos(T_h),cos(P_h)*sin(T_h),sin(P_h)],-1).reshape(-1,3)
B.addfix('zg_sky',np.array([140.,210.,0.])+D_*700,-D_,np.c_[T_h.ravel()/(2*np.pi)*2,np.clip(1-P_h.ravel()/(np.pi/2),.002,.998)],[f for j in range(nv) for i in range(nu) for q in[j*(nu+1)+i] for f in([q,q+1,q+nu+2],[q,q+nu+2,q+nu+1])])
if os.environ.get('WG_OUT'):json.dump([np.array(OUTZ.exterior.coords).tolist(),[np.array(r.coords).tolist() for r in OUTZ.interiors]],open(os.environ['WG_OUT'],'w'))    # mkjson.py가 걷기 경로를 찾을 때 씀
