# 신주쿠니시구치역 지하 1층 통로: 메트로 통로에서 내려오는 계단부터 D3 출구 앞까지, 그리고 개찰구 층으로 내려가는 에스컬레이터 세 줄
# 근거: 평면·기둥·계단 자리는 국교성 실내지도 B2(확인). 마감은 비공개 참고 사진으로 확인. 바닥 높이는 계단과 에스컬레이터의 길이로 계산(에스컬레이터 30도)
NDIR=os.path.join(os.path.dirname(ZDIR),'nishi_p');exec(compile(open(NDIR+'/common.py').read(),'nishi_common','exec'))
Z=ZJ['floor'];CD,CL,CT_=2.90,2.95,4.40;HM=ZM-ZB;HT=HM+2.73
MP=Polygon([(-1.8,-20.0),(-1.9,-21.2),(-3.1,-21.0),(-4.8,-20.9),(-5.2,-22.1),(-8.6,-21.8),(-8.7,-22.3),(-12.8,-21.9),(-12.6,-20.1),(-14.3,-19.9),(-21.0,-19.2),(-20.2,-11.4),(-19.9,-9.2),(-19.4,-9.3),(-19.3,-8.2),(-17.7,-8.3),(-13.0,-8.8),(-13.1,-10.5),(-12.9,-10.5),(-11.8,1.0),(-11.0,4.4),(-10.8,6.1),(-10.3,6.0),(-10.1,6.8),(-9.5,12.0),(-7.5,11.9),(-6.6,18.4),(-6.0,18.5),(-4.5,25.6),(-7.8,26.1),(-6.6,36.5),(-7.5,41.9),(-4.9,41.6),(-4.4,45.9),(-7.4,46.3),(-7.4,47.1),(-7.9,47.2),(-7.7,51.2),(-8.1,51.7),(-8.2,50.7),(-9.8,50.8),(-11.4,50.9),(-13.8,50.7),(-13.7,52.3),(-14.1,53.8),(-13.3,62.1),(-9.1,60.5),(-7.5,77.9),(-12.1,79.6),(-12.1,80.4),(-11.5,81.7),(-11.4,84.0),(-8.2,83.9),(-5.9,83.8),(-5.3,95.),(-5.2,102.6),(9.6,102.5),(9.1,96.2),(9.2,95.6),(8.0,82.6),(13.1,82.1),(12.9,79.6),(8.7,80.0),(7.8,80.0),(3.7,35.6),(3.5,35.0),(2.6,25.4),(2.4,24.8),(-.5,-6.5),(-.9,-10.4),(-1.0,-13.6)])
MP=max(polys(MP.buffer(0)),key=lambda q:q.area);HI=MP.intersection(Polygon([(-20,8.6),(20,5.0),(20,24.6),(-20,27.4)]));HI=max(polys(HI),key=lambda q:q.area)      # 천장이 높은 곳(사진)
LTZ=MP.intersection(Polygon([(-20,42.),(20,36.),(20,110),(-20,110)]))                                                                              # 밝은 돌바닥과 밝은 천장(사진)
AB,AT,BB,BT,CB,CT=(-14.35,11.15),(-16.15,-8.45),(-11.55,31.5),(-9.8,50.75),(-8.85,104.6),(-9.8,83.95);MWB,MWT,MEB,MET,MSB,MST=(-13.45,-20.),(-14.95,-35.5),(-3.95,-20.95),(-5.45,-36.5),(-10.75,-22.1),(-11.8,-33.8)
OUTS=[MP];GAPS=[]
def bankdn(a,b,hb,ht,escs,e0,wx,st,wall,fb,ftop,ctop):
    """아래층으로 내려가는 에스컬레이터 줄. a는 아래 줄 가운데, b는 위 줄 가운데. e0는 디딤판이 시작되는 곳, st는 (x0,x1,시작 y,[(y,단 수)...])"""
    L=fr(a,b);R_=ht-hb;e1=e0+R_/np.tan(np.pi/6);xa,xb=wx;hf=lambda y:float(np.interp(y,(e0,e1),(hb,ht)));c0=st[3][0][0]-.1 if st else e0-.6;c1=c0+e1-e0;hc=lambda y:float(np.interp(y,(c0,c1),(hb+2.65,ht+ctop)))      # 천장은 먼저 오르는 쪽(계단)에 맞춤: 계단 위 2.65m 이상
    parts=[(xa if not st else st[1],xb,0.)]+([(st[0],st[1],st[2])] if st else [])
    lo=min(p[2] for p in parts);OUTS.append(unary_union([tr([(p,y),(q,y),(q,L+.05),(p,L+.05)]) for p,q,y in parts]))
    for p,q,y in parts:
        if y<e0:floor(fb,p,q,y,e0 if p!=(st[0] if st else None) else st[3][0][0],hb)
        patch('zi_ceilw',[(p,y,hb+2.65),(q,y,hb+2.65),(q,y,max(hb+3.2,hc(y)+.02)),(p,y,max(hb+3.2,hc(y)+.02))],.15,(2.4,2.4));K=[k for k in sorted({y,c0,c1,L,*np.linspace(c0+3,c1-3,max(2,int((e1-e0)/4)))}) if k>=y]
        for g,h in zip(K,K[1:]):patch('zi_ceilw',[(p,h,hc(h)),(q,h,hc(h)),(q,g,hc(g)),(p,g,hc(g))],.14,(2.4,2.4))
    x_=parts[0][0] if not st else st[0]                                       # 통로와 만나는 선이 비스듬해 남는 몇 cm 틈을 천장·바닥 조각으로 메우고, 벽 끝을 막음
    gap=tr([(x_-.03,L-.1),(xb+.03,L-.1),(xb+.03,L+.6),(x_-.03,L+.6)]).difference(MP);k=lambda y:tr([(x_,L-1),(xb,L-1),(xb,y),(x_,y)])
    GAPS.append((gap.difference(k(L)).buffer(.02,join_style=2),gap.difference(k(L+.02)).buffer(.02,join_style=2),ht,ctop,ftop))
    for p,q in((x_-.3,x_+.004),(xb-.004,xb+.3)):patch(wall,[(q,L+.03,ht),(p,L+.03,ht),(p,L+.03,ht+ctop),(q,L+.03,ht+ctop)],.13,(2.4,2.6))
    if e1<L:floor(ftop,parts[0][0],xb,e1,L+.02,ht)
    for p,q,g,k,h in [(parts[0][0] if not st else st[0],xb,L-.3,L+.35,ht)]+[(p,q,y-.35,y+.3,hb) for p,q,y in parts]:      # 이음매의 충돌 바닥
        k_=[W.p(z) for z in((p,g,h),(q,g,h),(q,k,h),(p,k,h))];B.col.append(np.array([[k_[0],k_[1],k_[2]],[k_[0],k_[2],k_[3]]]))
    for x,s,y in((parts[0][0] if not st else st[0],-1,lo),(xb,1,0.)):
        K=sorted({y,e0,e1,L,c0,c1,*np.linspace(e0+3,e1-3,max(2,int((e1-e0)/4)))});K=[k for k in K if k>=y];K[-1]=L+.10
        for g,h in zip(K,K[1:]):P_=[(x,g,hf(g)-.6 if g>e0-.01 else hb),(x,h,hf(h)-.6 if h>e0-.01 else hb),(x,h,hc(h)),(x,g,hc(g))];patch(wall,P_[::-1] if s>0 else P_,.13,(2.4,2.6))
        ccol(x,[(k,hf(k)) for k in K]);rail([(x-s*.07,k,hf(k)) for k in K if k>e0-1.2 and k<e1+1.2],.018,.85)
    if st:
        wallt(wall,(st[1],0.),(st[1],st[2]),hb,hb+2.65,(2.4,2.6));patch(wall,[(st[1],0.,hb+2.65),(st[1],c0,hb+2.65),(st[1],c0+.01,hc(c0+.01)),(st[1],0.,hc(0.))],.13,(2.4,2.6))
        S=stairs(st[0],st[1],st[3],hb,R_/sum(n for _,n in st[3]),'zi_step' if ftop!='zi_floorb2' else 'zi_stepg');floor(ftop,st[0],st[1],S[-1][0],L+.02,ht);S=[(st[2]-.12,hb)]+S+[(L,ht)];S=[q for i,q in enumerate(S) if i==0 or q[0]>S[i-1][0]+1e-6 or q[1]!=S[i-1][1]];slabs(st[0],st[1],S)
        hs=lambda y:float(np.interp(y,[q[0] for q in S],[q[1] for q in S]));x=st[1];ya,yb=min(e0-.5,st[3][0][0]-.1),max(e1+.5,S[-2][0]+.1);up=lambda y:.30 if e0-.51<y<e1+.51 else .0;T=sorted({ya,yb,e0-.5,e1+.5,*[q[0] for q in S if ya<q[0]<yb],*np.linspace(ya,yb,14)})      # 계단과 에스컬레이터 사이의 옆판
        for g,h in zip(T,T[1:]):
            lo_=lambda y:min(hs(y),hf(y))-.5
            patch(wall,[(x,g,hf(g)+up(g)),(x,h,hf(h)+up(h)),(x,h,lo_(h)),(x,g,lo_(g))],.13,(2.4,2.6));patch('zo_steel',[(x+.004,g,lo_(g)),(x+.004,h,lo_(h)),(x+.004,h,max(hs(h),hf(h)+up(h))),(x+.004,g,max(hs(g),hf(g)+up(g)))],.2)
        for x in(st[0]+.09,st[1]-.12):W.tube('zo_steel',[(x,y,h+.82) for y,h in S],.02,8);[W.tube('zo_steel',[(x,y,h),(x,y,h+.82)],.013,6) for y,h in S]
        soft(st[1]-.06,escs[0]-.56,e0-.5,e1+.5)
    for i,x in enumerate(escs):
        g=[(escs[i+1]-x)/2-.62 if i+1<len(escs) else xb-x-.62,(x-escs[i-1])/2-.62 if i else x-.62-(parts[0][0])];esc(x,e0,e1,hb,ht,{1:(-.115,g[0]),-1:(-g[1],.115)})
        if i+1<len(escs):soft(x+.56,escs[i+1]-.56,e0-.55,e1+.55)
    soft(escs[-1]+.56,xb+.02,e0-.55,e1+.55);st or soft(xa-.02,escs[0]-.56,e0-.55,e1+.55);slabs(parts[0][0],xb,[(-.12,hb),(e0,hb),(e1,ht),(L,ht)])
    for y in np.arange(e0+1.,e1,2.7):
        for x in np.linspace(xa,xb,3 if xb-xa>4 else 2)[:-1]+(xb-xa)/(4 if xb-xa>4 else 2)*(1 if xb-xa>4 else .5)*1.0:
            q=lambda y_,o,d:(x+o,y_,hc(y_)-d);sl=(ht+ctop-hb-2.65)/(e1-e0) if y+.6<c1 else 0.
            for m,w,d in(('trim',.16,.02),('tube',.09,.05)):quad3(m,[q(y-.6,-w,d),q(y+.6,-w,d),q(y+.6,w,d),q(y-.6,w,d)],(0,sl,-1.))
            LAMPS.extend((*W.p(q(y,0,.09)),k) for k in(8,2,2))
    for y in(L+1.2,):lamp((xa+xb)/2,y,ht+ctop-.15,3)
    lamp((xa+xb)/2,-1.,hb+2.7,3);r_=(lo,L);frame();return r_
DG_,DL_=ZG-ZB,ZL-ZB
bankdn(AB,AT,DG_,0.,[-2.36,-.79,.79,2.36],2.05,(-3.15,3.15),None,'zi_grey','zi_floorg','zi_floorb',CD)
bankdn(BB,BT,DG_,0.,[-.8,.8],1.85,(-4.05,1.6),(-4.05,-1.6,-2.75,[(-2.6,18),(5.1,19),(13.1,19)]),'zi_grey','zi_floorg','zi_floorb2',CL)
bankdn(CB,CT,DL_,0.,[-.8,.8],4.4,(-3.75,1.65),(-3.75,-1.6,-1.95,[(3.6,16),(9.4,17),(15.5,17)]),'zi_orange','zi_floorl','zi_floorb2',CL)      # 위로 D4 통로(바닥 -7.0, y 429 북쪽)가 지나가므로 천장이 그 밑에 있도록 늦게 오른다
for g1,g2,h_,c_,m_ in GAPS:poly('zi_ceild' if c_==CD else 'zi_ceil',g1,h_+c_,False,.14,2.4,6.,col=False);poly(m_,g2,h_,True,.12,3.6,6.,col=False)      # 비스듬한 이음매의 틈
# ---------- 바닥, 천장
NI=Polygon([(-9.45,12.02),(-7.45,11.95),(-6.6,18.4),(-6.5,20.),(-8.7,20.2)])                       # D2 출구 계단이 들어가는 오목한 곳
EL=Polygon([(-5.5,-25.4),(-8.9,-25.1),(-8.6,-21.8),(-5.2,-22.1)])
poly('zi_floorb',MP.difference(LTZ),0.,True,.12,3.6,6.);poly('zi_floorb2',LTZ,0.,True,.12,3.6,6.)
LOWC=MP.difference(HI).difference(LTZ);poly('zi_ceild',LOWC,CD,False,.14,2.4,6.,col=False);poly('zi_ceil',LTZ,CL,False,.14,2.4,6.,col=False);poly('zi_ceilw',HI,CT_,False,.14,3.6,6.,col=False)
def cut(P,l,h0,h1,m):
    """천장 높이가 바뀌는 선의 세로 면. l은 (점, 점). 진행 방향의 왼쪽을 봄"""
    g=LineString(l).intersection(P)
    for q in getattr(g,'geoms',[g]):
        if q.length>.05:c=np.array(q.coords);wallt(m,c[0],c[-1],h0,h1,base=False,col=False)
cut(MP.buffer(.01),((-20,8.6),(20,5.0)),CD,CT_,'zi_grey');cut(MP.buffer(.01),((20,24.6),(-20,27.4)),CD,CT_,'zi_grey');cut(MP.buffer(.01),((20,36.),(-20,42.)),CD,CL,'zi_white')
# ---------- 벽
OP=[LineString([(-19.4,-8.2),(-17.7,-8.3),(-13.0,-8.8)]),LineString([(-13.8,50.7),(-11.4,50.9),(-8.2,50.7)]),LineString([(-11.4,84.),(-5.9,83.8)]),LineString([(-12.85,-21.9),(-8.7,-22.3)]),LineString([(-14.3,-19.9),(-12.6,-20.1)]),LineString([(-4.8,-20.9),(-3.1,-21.0)]),
    LineString([(-9.5,12.0),(-7.5,11.9)]),LineString([(-5.348,94.03),(-5.3,95.),(-5.2,102.57)]),LineString([(13.098,82.07),(12.902,79.63)]),LineString([(-.897,-10.37),(-.503,-6.53)])]      # 둘째 줄: D2, D4, D3, D1 출구(z_nishi_ex 구역)로 트인 곳
EAST=[(-1.8,-20.),(-1.,-13.6),(-.5,-6.5),(2.4,24.8),(3.7,35.6),(7.8,80.)]
def wm(x,t):
    e=np.interp(t,[q[1] for q in EAST],[q[0] for q in EAST]) if t<80 else 7.9
    if x>e-.35 and x<e+1.8:return 'zi_beige' if t<37.5 else 'zi_ltstone'
    if t>77 and x<-4.6:return 'zi_orange'
    if t>101:return 'zi_white'
    if x>7:return 'zi_ltstone'
    return 'zi_grey' if t<30 else 'zi_white' if t>45 else 'zi_grey'
ring(MP.difference(HI),wm,0.,CL,skip=OP+[HI.boundary.intersection(MP.buffer(-.01))])
ring(HI,wm,0.,CT_,skip=[LineString([(-20,8.6),(20,5.0)]),LineString([(20,24.6),(-20,27.4)]),LineString([(-9.46,12.0),(-7.5,11.9),(-6.6,18.4)])])
for a,b in zip(EAST,EAST[1:]):                                                                     # 동쪽 돌벽 위에 숨은 등
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));frame(tuple(a),(b-a)/L);n=max(1,int(L/3.));W.box('trim',-.006,0,0,3.2 if a[1]==-13.6 else L,.0,.16,'x')
    for i in range(n):
        y=(i+.5)*L/n;q=W.p((0,y,0))[:2]-C0
        if 5.5<q@NA<26:continue
        W.box('zo_steel',-.42,-.40,y-L/n/2,y+L/n/2,CD-.14,CD,'xX');W.box('tube',-.16,-.10,y-L/n/2,y+L/n/2,CD-.05,CD-.012,'xXz');lamp(-.24,y,CD-.12,3)
for a,b in(((-123.57,290.58),(-106.69,292.57)),((-123.65,294.9),(-107.2,296.84))):              # 메트로 통로 북서쪽 끝의 천장 등(metro.py의 mlight와 같은 모양, 천장 높이 0.63). 빛은 본체에 옮겨 넣음(relight_metro.py)
    a,b=np.array(a),np.array(b);L_=np.hypot(*(b-a));d=(b-a)/L_;m=np.array([-d[1],d[0]]);k=int(L_/2.5)+1;MC_=.63;B.quad('mrefl',(*(a-m*.15),MC_-.012),(*(m*.30),0),(*(d*L_),0),sub=(1,k*2))
    for s_ in(-.065,.065):B.quad('tube',(*(a+m*(s_-.018)),MC_-.030),(*(m*.036),0),(*(d*L_),0),sub=(1,k))
    for s_ in(-1,1):B.box('msteel',(*(a+m*s_*.162+d*L_/2),MC_-.022),d*L_/2,m*.012,.022,bottom=True)
    LAMPS.extend((*(a+d*(i+.5)*L_/14),MC_-.05,7) for i in range(14))
for u,t,ax in((-4.1,99.,'t'),(-4.2,94.6,'t'),(11.3,81.,'x'),(-1.7,-8.6,'t')):h=CL if t>0 else CD;frame((u,t),D1);flat(0,0,h,1.5,.28,ax);lamp(0,0,h-.12,8);frame()      # 출구 앞의 등
frame()
for m,h0,h1,L_ in(('zi_beige',2.7,CD,[(-.9,-10.4),(-.5,-6.5)]),('zi_ltstone',2.735,CL,[(12.9,79.6),(13.1,82.1)]),('zi_white',2.75,CL,[(-5.2,102.6),(-5.3,95.),(-5.35,94.)])):      # 출구 쪽 천장이 낮은 만큼의 세로 면(D1, D3, D4)
    for a,b in zip(L_,L_[1:]):wallt(m,a,b,h0,h1,base=False,col=False)
# ---------- 메트로 통로로 오르는 계단과 에스컬레이터, 엘리베이터로 가는 다리
YL=lambda u:-40.56-.2219*u                                                                         # 메트로 구역과 만나는 선(지도 좌표 y=300.4)
UPM=Polygon([(-15.985,YL(-15.985)),(-15.8,-35.4),(-14.1,-35.6),(-13.9,-33.6),(-9.7,-34.0),(-8.8,-25.1),(-5.5,-25.4),(-6.3,-36.4),(-4.6,-36.6),(-5.08,YL(-5.08))]);poly('zi_floorm',UPM,HM,True,.12,3.6,6.);OUTS.append(UPM)
SHX=Polygon([(-15.985,YL(-15.985)),(-15.8,-35.4),(-14.3,-19.9),(-12.6,-20.1),(-12.7,-21.4),(-3.15,-22.3),(-4.6,-36.6),(-5.08,YL(-5.08))]);TOPC=SHX.union(Polygon([(-14.3,-19.95),(-1.85,-21.1),(-2.0,-22.),(-14.5,-21.5)])).buffer(0)
poly('zi_ceild',max(polys(SHX.buffer(.02)),key=lambda q:q.area),HT,False,.14,2.4,6.,col=False)
patch('zi_white',[(-14.3,-19.93,CD),(-3.1,-20.98,CD),(-3.1,-20.98,HT),(-14.3,-19.93,HT)],.13,(2.4,2.4))
poly('zi_ceild',Polygon([(-14.3,-19.9),(-3.1,-20.96),(-3.15,-22.35),(-12.7,-21.4),(-12.6,-20.05)]).buffer(0),HT,False,.2,2.4,6.,col=False)
def bankup(a,b,xa,xb,e0,step=None):
    L=fr(a,b);OUTS.append(tr([(xa,-.05),(xb,-.05),(xb,L+.05),(xa,L+.05)]))
    if step is None:
        e1=e0+HM/np.tan(np.pi/6);floor('zi_floorb',xa,xb,0,e0,0.);floor('zi_floorm',xa,xb,e1,L+.05,HM);esc(0,e0,e1,0.,HM,{1:(-.115,xb-.62),-1:(xa+.62,.115)});soft(.56,xb+.02,e0-.55,e1+.55);soft(xa-.02,-.56,e0-.55,e1+.55);P=[(0.,0.),(e0,0.),(e1,HM),(L,HM)]
    else:
        S=stairs(xa,xb,step,0.,HM/31,'zi_step');floor('zi_floorm',xa,xb,S[-1][0],L+.05,HM);floor('zi_floorb',xa,xb,-.05,step[0][0],0.);P=[(0.,0.)]+S+[(L,HM)]
        for x in(xa+.10,xb-.10,(xa+xb)/2):W.tube('zo_steel',[(x,y,h+.82) for y,h in P[1:]],.02,8);[W.tube('zo_steel',[(x,y,h),(x,y,h+.82)],.013,6) for y,h in P[1:]]
        soft((xa+xb)/2-.04,(xa+xb)/2+.04,step[0][0],S[-1][0]);wallm=[W.p(((xa+xb)/2,y,h)) for y,h in P[1:]];[B.col.append(np.array([[p,q,q+[0,0,1.6]],[p,q+[0,0,1.6],p+[0,0,1.6]]])) for p,q in zip(wallm,wallm[1:])]
    slabs(xa,xb,P);[ccol(x,P) for x in(xa,xb)];frame();return P
bankup(MWB,MWT,-.85,.85,3.3);bankup(MEB,MET,-.85,.85,3.4);bankup(MSB,MST,-2.05,2.05,0,[(.15,16),(6.9,15)])
wallt('zi_grey',(-14.3,-19.9),(-15.8,-35.4),0.,HT,col=False);wallt('zi_beige',(-4.6,-36.6),(-3.1,-21.),0.,HT,col=False);wallt('zi_grey',(-15.8,-35.4),(-15.985,YL(-15.985)),HM,HT);wallt('zi_beige',(-5.08,YL(-5.08)),(-4.6,-36.6),HM,HT)
wallt('zi_grey',(-3.1,-21.),(-1.9,-21.2),0.,CL)
for p,q in(((-9.7,-34.),(-8.8,-25.1)),((-5.5,-25.4),(-6.3,-36.4))):                                  # 다리 옆: 청록 유리 난간과 그 아래 벽
    p,q=np.array(p),np.array(q);o=(q-p)/np.hypot(*(q-p));n=np.array([-o[1],o[0]])
    for s in(-1,1):P_=[(*(p+n*.03*s),0. if s>0 else 0.),(*(q+n*.03*s),0.),(*(q+n*.03*s),HM),(*(p+n*.03*s),HM)];patch('zi_white',P_ if s<0 else P_[::-1],.13,(2.4,2.4))
    for s in(-1,1):quad3('zi_teal',[(*(p+n*.02*s),HM+.002),(*(q+n*.02*s),HM+.002),(*(q+n*.02*s),HM+1.02),(*(p+n*.02*s),HM+1.02)][::(1 if s<0 else -1)],(*(n*s),0))
    rail([(*p,HM),(*q,HM)],.03,1.08,True,1.5);m=p*.5+q*.5;pp,qq=p-n*.10,q-n*.10;rail([(*(p+n*.10),HM),(*(q+n*.10),HM)],.018,.75);wallc(*p,*q,HM,HM+2.4)
OUTS.append(EL)
c=np.array(orient(EL).exterior.coords)[::-1]
for p,q in zip(c,c[1:]):wallt('zi_grey',p,q,0.,HT,col=False);wallc(*p,*q,0,2.4);wallc(*p,*q,HM,HM+2.4)
SOLIDZ.append(np.array([W.p((*p,0))[:2] for p in c]))
for (u,t),f,h in(((-6.9,-21.95),'N',0.),((-7.2,-25.25),'S',HM)):
    s=1 if f=='N' else -1;y=lambda d:sorted((t+s*.15,t+s*(.15+d)));W.box('zo_steel',u-.95,u+.95,*y(.05),h,h+2.4,'xXyYZ',res=.1);W.box('msteel',u-.55,u+.55,*y(.07),h,h+2.1,'xXyY',res=.1);W.box('mbase',u-.004,u+.004,*y(.075),h,h+2.1,'yY');panel(u+1.2 if f=='N' else u-1.2,t+s*.16,h+1.35,.28,.34,'ev',f,True)
hang(-7.2,-28.,'floorev',.9,.64,HM+1.88,'S',c=HT);hang(-11.6,-35.2,'gate',3.4,.255,HM+2.2,'S',c=HT);hang(-4.6,-18.9,'metro',2.6,.386,2.35,'N',c=CD)
SOLIDZ.append(np.array([W.p((*p,0))[:2] for p in((-5.45,-25.5),(-5.15,-22.1),(-4.83,-20.95),(-6.3,-36.3))]))
floor('tactile2',-7.3,-7.0,-35.,-26.,HM+.005,.5,.3,5,False)
# ---------- 기둥
RC=[(-4.25,10.45),(-3.2,56.2),(-.4,86.3),(6.7,101.35),(-1.6,71.2),(-7.1,61.6),(-.7,30.4),(6.55,96.45),(.3,101.4),(-.05,91.3),(-6.05,-4.6),(-2.6,61.2),(-6.6,71.5),(-6.15,81.5),(-7.3,56.6),(-5.2,101.4),(-1.2,76.2),(-1.6,25.4),(.1,96.35),(-6.4,76.5),(-5.6,.4),(-6.8,66.6),(-5.3,41.3),(-3.4,15.4),(-5.4,96.45),(-3.9,51.2),(-7.,-14.7),(.15,35.25),(-4.6,46.25),(-2.1,66.2),(-6.5,-9.7),(-5.15,5.45),(-2.5,20.4),(-.7,81.3)]
for i,(u,t) in enumerate(RC):
    g=8<t<27;h=CT_ if HI.contains(Point(u,t)) else CL if LTZ.contains(Point(u,t)) else CD;C_=column(u,t,.31,h,'zi_green' if g else 'zi_colw')
    if g:
        for a in(20,140,260):
            for z in(2.15,):wrap(C_,.315,a,.16,.62,z,'lbox',4)
        wrap(C_,.31,185,.34,.5,1.25,'wdir')
    elif i%4==0:wrap(C_,.31,190,.40,.55,1.3,'head')
    elif i%7==3:wrap(C_,.31,190,.50,1.4,.5,'pil')
for u,t in((-11.75,-3.55),(-11.15,1.45)):
    a=.55;W.box('zi_grey',u-a-.12,u+a,t-a,t+a,0,CD,'xXyY',res=.1);W.box('mbase',u-a-.005,u+a+.005,t-a-.005,t+a+.005,0,.1,'xXyY')
    boxc(u-a-.12,u+a,t-a,t+a);SOLIDZ.append(np.array(R2(u-a-.12,u+a,t-a,t+a).exterior.coords))
frame((-7.3,-19.05),D1);W.box('zi_grey',-.5,.5,-.95,.95,0,CD,'xXyY',res=.1);boxc(-.5,.5,-.95,.95);SOLIDZ.append(np.array(R2(-.5,.5,-.95,.95).exterior.coords));frame()
# ---------- D2 출구의 첫 계단(그 위는 z_nishi_ex 구역), D1·D3·D4 출구의 표지, D5 출구의 문
fr((-8.45,12.),(-7.6,20.1));S=stairs(-1.,.95,[(.1,24)],0.,.162,'zi_stepg');H2=24*.162;K=[(0.,0.)]+S+[(8.14,H2)];floor('zi_stepg',-1.,.95,S[-1][0],8.16,H2);slabs(-1.06,1.04,[(-.4,0.)]+K);OUTS.append(tr([(-1.045,-.12),(1.0,-.12),(1.0,8.14),(-1.045,8.14)]));hc=lambda y:float(np.interp(y,(1.4,7.),(CT_,H2+2.5)));ccol(-1.045,K);ccol(1.0,K)
T_=(-.12,1.4,4.2,7.,8.2)
for g,h in zip(T_,T_[1:]):
    patch('zi_ceilw',[(-1.045,h,hc(h)+.005),(1.0,h,hc(h)+.005),(1.0,g,hc(g)+.005),(-1.045,g,hc(g)+.005)],.14,(2.4,2.4));patch('zi_white',[(-1.045,g,-.02),(-1.045,h,-.02),(-1.045,h,hc(h)),(-1.045,g,hc(g))],.12,(2.4,2.4))
    if h>1.5:patch('zi_white',[(1.0,h,CT_),(1.0,g,CT_),(1.0,g,hc(g)),(1.0,h,hc(h))],.12,(2.4,2.4));patch('zi_white',[(1.0,g,CT_),(1.0,h,CT_),(1.0,h,hc(h)),(1.0,g,hc(g))],.12,(2.4,2.4))
patch('zi_white',[(1.0,8.2,-.02),(1.0,6.45,-.02),(1.0,6.45,CT_),(1.0,8.2,CT_)],.12,(2.4,2.4));floor('zi_floorb',-1.02,1.0,-.12,.11,-.004);patch('zi_white',[(1.0,6.45,-.02),(1.0,8.2,-.02),(1.0,8.2,CT_),(1.0,6.45,CT_)],.12,(2.4,2.4))
patch('zi_white',[(.97,0,-.02),(.97,8.1,-.02),(.97,8.1,H2),(.97,7.0,H2)],.12,(2.4,2.4));rail([(.92,.1,0.),(.92,7.0,H2)],.022,1.0,True,1.2);rail([(.92,.1,-.3),(.92,7.0,H2-.3)],.014,1.0);rail([(-.9,.1,0.),(-.9,7.0,H2)],.022,.85)
panel(-1.045,2.0,3.0,1.7,1.33,'art','E',True,fr='zo_steel',th=.05);[(quad3('tube',[(-.05,y-.5,hc(y-.5)-.03),(-.05,y+.5,hc(y+.5)-.03),(.05,y+.5,hc(y+.5)-.03),(.05,y-.5,hc(y-.5)-.03)],(0,.35,-1.)),lamp(0,y,hc(y)-.12,8)) for y in(3.4,6.2)];frame()
hang(-6.6,10.6,'d2',2.0,.37,2.5,'S',c=CT_);hangx(-5.62,98.5,'d4u',2.1,.389,2.35,'E',c=CL);hangx(-1.25,-8.45,'d1',1.9,.352,2.35,'W',c=CD)
a,b=np.array((-11.5,81.7)),np.array((-11.4,84.));L=fr(a,b);W.box('zo_steel',0,.07,.2,2.1,0,2.45,'XyYZ',res=.1);W.box('zi_glow',0,.075,.3,2.0,.05,2.3,'X')
for y in(.3,1.12,1.18,2.0):W.box('zo_steel',.07,.10,y-.03,y+.03,0,2.35,'XyYZ')
for y in(1.0,1.3):W.tube('zo_steel',[(.13,y,.8),(.13,y,1.4)],.014,6)
panel(.07,1.15,2.5,1.7,.315,'d5','E',True);wallc(.1,.15,.1,2.15);frame()
hangx(5.,81.,'d3',1.9,.352,2.3,'EW',c=CL);hang(2.,77.,'d3',1.9,.352,2.35,'S',c=CL);hang(-3.,94.5,'d4',1.9,.352,2.35,'S',c=CL)
hang(-8.4,80.8,'dirg',3.4,.34,2.3,'S',c=CL);hang(-10.6,54.6,'dirg',3.4,.34,2.3,'N',c=CL);hang(-16.,-11.6,'dirg',3.4,.34,2.3,'S',c=CD);hang(-3.4,-15.8,'dirg',3.4,.34,2.3,'S',c=CD);hang(-.6,33.,'metro',2.6,.386,2.3,'N',c=CD);hang(1.2,45.,'dirg',3.4,.34,2.3,'S',c=CL);hang(2.4,62.,'metro',2.6,.386,2.3,'N',c=CL)
# ---------- 벽의 물건
fr((-6.6,36.5),(-7.5,41.9));[W.box('zo_steel',.0,.5,.4+i*1.15,1.5+i*1.15,0,1.75,'XyYZ',res=.12) or panel(.5,.95+i*1.15,.12,1.08,1.55,'locker','E',fr=None,th=.004) for i in range(4)];wallc(.5,.4,.5,4.95);wallc(0,.4,.5,.4);wallc(0,4.95,.5,4.95);SOLIDZ.append(np.array(R2(-.05,.5,.4,4.95).exterior.coords));frame()
for (a,b),ks in((((-7.8,26.1),(-6.6,36.5)),('ad1','ad3','info','ad2','ad4','poster')),(((-9.1,60.5),(-7.5,77.9)),('ad4','ad2','note','ad1','ad3','ad2','ad4','poster')),(((-12.9,-10.),(-11.8,1.)),('map','info','ad2','ad3'))):
    L=fr(a,b)
    for i,k in enumerate(ks):panel(0,1.6+i*1.9,.85,.95,1.15,k,'E',k in('map','info'),fr='zo_steel',th=.04)
    frame()
for (a,b),ks in((((3.75,36.),(7.8,80.)),(('map',4.),('ad1',8.),('ad4',9.2),('ad2',17.),('ad3',18.2),('ad1',30.),('ad2',31.2),('ad4',32.4))),(((-.5,-6.5),(2.4,24.8)),(('sos',5.),('sos',24.)))):
    L=fr(a,b);[panel(0,y,.85 if k!='sos' else .3,.95 if k!='sos' else .4,1.15 if k!='sos' else .4,k,'W',k=='map',fr='zo_steel',th=.04) for k,y in ks];frame()
def tact(P,h=.005):
    for a,b in zip(P,P[1:]):L=fr(a,b);floor('tactile2',-.15,.15,-.15,L+.15,h,.5,.3,5,False)
    frame()
tact([(-4.0,-19.6),(-3.4,-13.7),(.4,24.7),(3.2,54.4),(5.6,79.5)]);tact([(-14.4,-18.6),(-14.,-12.6),(-3.4,-13.7)],.006);tact([(-13.2,51.8),(-12.9,55.9),(3.2,54.4)],.006);tact([(5.7,81.7),(12.6,81.1)],.006);tact([(5.6,79.5),(1.9,79.9),(-4.7,80.2),(-7.4,80.3),(-7.3,83.2)],.006);tact([(-4.7,80.2),(-3.9,97.6)],.007)
# ---------- 등: 길게 이어진 줄등과 사이의 작은 등, 높은 천장의 둥근 등
def far(u,t,r):return all(np.hypot(u-a,t-b)>.32+r for a,b in RC)
for x0,s0,s1,L in((-2.,-18.,6.,1.5),(-2.,27.,101.,2.4),(-7.2,53.,80.,1.5),(-5.4,-16.,6.,2.4),(5.,84.,101.,1.5),(-9.,-17.,2.,1.5),(-15.,-17.5,-10.,1.5),(-6.6,27.5,40.,1.5),(-4.6,82.,101.,1.5),(-11.5,53.,60.,1.5)):
    for s in np.arange(s0,s1,3.1):
        c=(x0*D1[1]+s*D1[0],-x0*D1[0]+s*D1[1]);p=Point(c)
        if not MP.buffer(-.5).contains(p) or HI.buffer(.3).contains(p) or not far(*c,.15):continue
        h=CL if LTZ.contains(p) else CD;frame(c,D1);flat(0,0,h,L,.16 if L>2 else .28);lamp(0,0,.35,9);frame()
for u in(-7.,-4.6,-1.,1.0):
    for t in np.arange(9.5,25.5,3.6):
        c=(u+t*.09-.6,t)
        if HI.buffer(-.4).contains(Point(c)) and far(*c,.1):down(*c,CT_,.14,(3,3));lamp(*c,.4,9)
for u,t in((-8.4,14.),(-7.8,17.5)):down(u,t,CT_,.12,(3,))
for u,t in((-14.4,-24.),(-14.8,-31.),(-11.,-25.5),(-11.6,-30.5),(-7.2,-28.5),(-7.6,-33.),(-4.4,-24.),(-5.2,-31.),(-13.,-37.),(-9.5,-37.4),(-6.5,-38.2),(-11.,-22.6)):frame((u,t),D1);flat(0,0,HT,1.5,.28);lamp(0,0,HT-.12,8);frame()
for t in(-36.,-32.,-28.5):lamp(-7.6,t,HT-.5,9);lamp(-12.,t-.5,HT-.5,9)
for u,t in((-2.,-6.),(-.6,28.),(0.,44.),(1.,60.),(2.,75.),(3.,92.),(-9.,-15.),(-8.,58.)):
    h=CL if LTZ.contains(Point(u,t)) else CD
    for n_,o in(('smoke',0),('speaker',1.5),('diffuser',2.6)):
        if far(u+.6,t+o,.3):p=W.p((u+.6,t+o,h));PP.place(B,n_,p[0],p[1],0,p[2])
put('vending_white',-8.45,63.,'E');put('vending_red',-8.4,64.2,'E');put('bins_3',-8.35,65.6,'E')
# ---------- 걷는 구역
AL=UU(OUTS);AL=max(polys(AL),key=lambda q:q.area);AL=Polygon(AL.exterior,[r for r in AL.interiors if Polygon(r).area>.35 or Polygon(r).centroid.y<-19]);OUTZ=TX(AL)
RAISEDZ=[(Z,False,Polygon(OUTZ.exterior)),(Z+HM,False,TX(UPM))]+RAISEDZ
SLP=unary_union([r[2] for r in RAISEDZ if r[1]]).buffer(.6)
SOLIDZ[:]=[fine(np.vstack([q,q[:1]]) if np.hypot(*(np.array(q[0])-np.array(q[-1])))>1e-6 else q) for q in SOLIDZ]
OUTZ=Polygon(fine(OUTZ.exterior.coords),[fine(r.coords) for r in OUTZ.interiors]);RAISEDZ[0]=(Z,False,Polygon(OUTZ.exterior))
