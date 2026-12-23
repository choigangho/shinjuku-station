# 이 파일은 구역 네 개(nishi_d1~nishi_d4)가 함께 쓴다. zone.json의 exit가 출구 번호
# 신주쿠니시구치역 D1~D4 출구: 지하 1층 통로(z_nishi_b1)에서 지상의 거리(z_ogado)까지 오르는 통로와 계단, 지상으로 나온 지붕
# 근거: D3의 첫 두 줄, D4의 통로와 계단 시작, D2의 지하 통로는 실내지도(확인). 지상 출구 자리는 공개 지도, D4의 유리 지붕은 비공개 참고 사진으로 모양을 봄. 단 수는 땅 높이에서 계산. 나머지는 추정(xplan.py)
NDIR=os.path.join(os.path.dirname(ZDIR),'nishi_p');sys_=__import__('sys');sys_.path.insert(0,os.path.join(os.path.dirname(ZDIR),'nishi_ex'));exec(compile(open(NDIR+'/common.py').read(),'nishi_common','exec'))
import xplan as X
Z=ZJ['floor'];EX=ZJ['exit'];DE=X.DE;OUTS=[];LV=[]                                                    # LV: (높이, 다각형) 평평한 바닥
def ends(s):
    """벽을 비울 선의 양 끝을 0.03m 줄임(ring이 그만큼 더 비우므로)"""
    c=[np.array(q,float) for q in s];a,b=(p+(q-p)/np.hypot(*(q-p))*.03 for p,q in((c[0],c[1]),(c[-1],c[-2])));return LineString([a,*c[1:-1],b])
def room(P,h,top,fm,cm,wm,skip=(),fl=True):
    """평평한 방 하나: 바닥, 천장, 둘레 벽(skip은 트인 곳)"""
    P=Polygon(P) if not hasattr(P,'exterior') else P;P=P.buffer(0)
    if fl:poly(fm,P,h,True,.12,3.6,6.)
    if top:poly(cm,P,h+top,False,.14,2.4,6.,col=False)
    ring(P,(wm if callable(wm) else lambda x,y:wm),h,h+(top or 2.6),skip=[ends(s) for s in skip]);OUTS.append(P);LV.append((h,P));return P
def side(mat,Q,x):
    """계단 옆벽 한 조각. 무늬를 조각마다가 아니라 자리(앞뒤 거리와 높이)로 맞춰 줄눈이 이어지게 함"""
    P=np.array([W.p(q) for q in Q]);q=np.array(Q,float);n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n);a=np.array([0,1,1,0.]);b=np.array([0,0,1,1.])
    lu=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3]));lv=max(np.linalg.norm(P[3]-P[0]),np.linalg.norm(P[2]-P[1]));w,h=max(2,int(lu/.13)+1),max(2,int(lv/.13)+1);A=np.clip(np.linspace(0,1,w),.004,.996)[None,:,None];C=np.clip(np.linspace(0,1,h),.01,.99)[:,None,None]
    ch=B.chart(P[0]*((1-A)*(1-C))+P[1]*(A*(1-C))+P[2]*(A*C)+P[3]*((1-A)*C)+n*.004,np.broadcast_to(n,(h,w,3)));s=np.sign(q[1,1]-q[0,1]);B.addfix(mat,P,np.tile(n,(4,1)),np.c_[s*q[:,1]/2.4,-q[:,2]/2.6],[[0,1,2],[0,2,3]],B.cuv(ch,a,b),False)
def flight(o,d,xa,xb,parts,h0,rise,y0,y1,wall,cy=None,ma='zi_floorb',mb=None,st='zi_stepg',head=2.5,mid=False,cm='zi_ceilw',top=None,r0=None,r1=None):
    """계단 한 줄. parts는 [(시작 y, 단 수)], y0~y1은 앞뒤의 평평한 곳까지. cy부터는 천장이 없음(지상 지붕은 따로). 돌려주는 값은 높이 함수"""
    frame(o,d);S=stairs(xa,xb,parts,h0,rise,st);he=S[-1][1]
    if parts[0][0]-y0>.02:floor(ma,xa,xb,y0,parts[0][0],h0)
    if y1-S[-1][0]>.02:floor(mb or ma,xa,xb,S[-1][0],y1,he)
    P=[(y0,h0)]+[q for q in S if q[0]>y0+1e-6]+[(y1,he)];P=[q for i,q in enumerate(P) if i==0 or q[0]>P[i-1][0]+1e-6];hf=lambda y:float(np.interp(y,[q[0] for q in P],[q[1] for q in P]));hc=lambda y:hf(y+.55)+head
    ye=cy if cy is not None else y1;K=sorted({y0,ye,*[q[0]-e for q in P for e in(0,.55) if y0<q[0]-e<ye]});K=[K[0]]+[b for a,b in zip(K,K[1:]) if b-a>.02]
    for g,h in zip(K,K[1:]):
        patch(cm,[(xa,h,hc(h)),(xb,h,hc(h)),(xb,g,hc(g)),(xa,g,hc(g))],.14,(2.4,2.4))
        for x,s in((xa,-1),(xb,1)):Q=[(x,g,hf(g)-.2),(x,h,hf(h)-.2),(x,h,hc(h)),(x,g,hc(g))];side(wall,Q[::-1] if s>0 else Q,x)
    if cy is not None:
        for g,h in [(a,b) for a,b in zip(sorted({cy,y1,*[q[0] for q in P if cy<q[0]<y1]}),sorted({cy,y1,*[q[0] for q in P if cy<q[0]<y1]})[1:])]:
            for x,s in((xa,-1),(xb,1)):Q=[(x,g,hf(g)-.2),(x,h,hf(h)-.2),(x,h,top),(x,g,top)];side(wall,Q[::-1] if s>0 else Q,x)
        patch(wall,[(xb,cy,hc(cy)),(xa,cy,hc(cy)),(xa,cy,top),(xb,cy,top)],.13,(2.4,2.4)) if hc(cy)<top else None
    for y,h,r,s in((y0,h0,r0,-1),(y1,he,r1,1)):                                    # 앞뒤 방의 천장과 높이가 다를 때의 세로 면(r은 그 방의 천장 높이)
        if r is None:continue
        z0,z1=sorted((hc(y),h+r))
        if z1-z0>.01:k=[(xa,y,z0),(xb,y,z0),(xb,y,z1),(xa,y,z1)];patch(wall,k if (s<0)==(h+r>hc(y)) else [k[1],k[0],k[3],k[2]],.13,(2.4,2.4))
    for x in(xa,xb):ccol(x,P)
    R=[(y,h) for y,h in P if S[0][0]-.01<=y<=S[-1][0]+.01];R=[(R[0][0]-.3,R[0][1])]+R+[(R[-1][0]+.3,R[-1][1])]
    for x in(xa+.08,xb-.08):
        for z in(.85,.65):rail([(x,y,h) for y,h in R],.017,z)
    if mid:
        x=(xa+xb)/2;rail([(x,y,h) for y,h in R],.02,.85)
        for y,h in R[1:-1]:W.tube('zo_steel',[(x,y,h),(x,y,h+.85)],.016,6)
        soft(x-.04,x+.04,R[1][0],R[-2][0])
        for (a,ha),(b,hb) in zip(R[1:-1],R[2:-1]):k=[W.p(z) for z in((x,a,ha-.1),(x,b,hb-.1),(x,b,hb+1.5),(x,a,ha+1.5))];B.col.append(np.array([[k[0],k[1],k[2]],[k[0],k[2],k[3]]]))
    for y in np.arange(y0+1.1,ye-.6,2.7):
        a,b=hc(y-.6),hc(y+.6);n=(0,(b-a)/1.2,-1.);m=(xa+xb)/2
        for mt,w,e in(('trim',.16,.02),('tube',.09,.04)):quad3(mt,[(m-w,y-.6,a-e),(m-w,y+.6,b-e),(m+w,y+.6,b-e),(m+w,y-.6,a-e)],n)
        for k in(8,2,2):lamp(m,y,hc(y)-.10,k)
    slabs(xa,xb,P);OUTS.append(tr([(xa,y0),(xb,y0),(xb,y1),(xa,y1)]));frame();return hf,he
pt=lambda o,d,Q:[tuple(X.pt(o,d,*q)) for q in Q]
def lights(P,h,st=2.8,L=1.2,ax=D1):
    """평평한 천장의 줄등"""
    P=P.buffer(-.55);x0,y0,x1,y1=P.bounds
    if P.is_empty:return
    for x in np.arange((x0+x1)/2-st*int((x1-x0)/2/st),x1+.01,st):
        for y in np.arange((y0+y1)/2-st*int((y1-y0)/2/st),y1+.01,st):
            if P.contains(Point(x,y)):frame((x,y),ax);flat(0,0,h,L,.20);frame();lamp(x,y,h-.1,8)
def mouth(L,F):
    """지하 1층 통로 쪽에서 들어오는 빛(빛 계산에만 쓰는 등). 진행 방향의 왼쪽이 통로"""
    for a,b in zip(L,L[1:]):
        a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]])
        for f in F:q=a+(b-a)*f;[lamp(*(q+n*o),2.5,8) for o in(.7,2.2)]
def outdoors(o,d,x0,x1,y0,y1,h,hole=None,front=False):
    """빛 계산에만 쓰는 흐린 하늘과 땅(다른 지상 구역과 같은 밝기). strip.py가 저장 전에 뺀다"""
    frame(o,d);H=h+9.;Q=lambda m,a:patch(m,a,3.)
    for g in polys(box(x0,y0,x1,y1).difference(hole) if hole is not None else box(x0,y0,x1,y1)):poly('zi_dayg',g,h-.03,True,1.,3.6,4.,col=False)
    quad3('zi_day',[(x0,y0,H),(x0,y1,H),(x1,y1,H),(x1,y0,H)],(0,0,-1.));quad3('zi_day',[(x0,y0,h-.03),(x0,y1,h-.03),(x0,y1,H),(x0,y0,H)],(1.,0,0));quad3('zi_day',[(x1,y1,h-.03),(x1,y0,h-.03),(x1,y0,H),(x1,y1,H)],(-1.,0,0));quad3('zi_day',[(x0,y1,h-.03),(x1,y1,h-.03),(x1,y1,H),(x0,y1,H)],(0,-1.,0))
    if not front:quad3('zi_day',[(x1,y0,h-.03),(x0,y0,h-.03),(x0,y0,H),(x1,y0,H)],(0,1.,0))
    frame()
def sill(o,d,xa,xb,y,h,mat='zi_floorb2',w=.3):
    """문턱 바깥 0.3m. 바깥 변은 거리 구역의 땅 높이에 맞춤"""
    frame(o,d);n=4
    for i in range(n):
        a,b=xa+(xb-xa)*i/n,xa+(xb-xa)*(i+1)/n;q=[X.g(X.pt(o,d,x,y+w)) for x in(a,b)];patch(mat,[(a,y,h),(b,y,h),(b,y+w,q[1]+.004),(a,y+w,q[0]+.004)],.1,(3.6,3.6),col=True)
    P=tr([(xa,y),(xb,y),(xb,y+w),(xa,y+w)]);OUTS.append(P);LV.append((h,P));frame()
def sgn(o,d,x,y,k,w,h,z,face='N',mt=True):frame(o,d);panel(x,y,z,w,h,k,face,mt,fr='zo_steel',th=.04);frame()
def sh(o,d,x,y,k,w,h,z,c,faces='S'):frame(o,d);hang(x,y,k,w,h,z,faces,c=c);frame()
def shutterbox(o,d,x,y,h,s):
    """문 위의 셔터 상자와 양쪽 홈"""
    frame(o,d);W.box('zo_steel',-x,x,y-.30,y-.04,h+2.38,h+2.6,'xXyYz',res=.12);[W.box('zo_steel',q-.05,q+.05,y-.25,y-.09,h,h+2.4,'xXyY',res=.1) for q in(-x+.05,x-.05)];frame()
# ---------- D1: 통로 동쪽의 작은 홀, 큰 건물 지하의 계단 네 줄, 서쪽 앞면의 문
if EX==1:
    HL,HU=36*X.R1,X.H1;f=lambda *Q:pt(X.A1,DE,Q)
    B1=[(-.9,-10.4),(.4,-10.5),(3.6,-11.7),*f((1.6,0),(-1.6,0)),(4.0,-7.3),(.7,-6.6),(-.5,-6.5)]
    q=room(B1,0.,2.7,'zi_floorb','zi_ceild','zi_beige',skip=[((-.9,-10.4),(-.5,-6.5)),f((1.6,0),(-1.6,0))]);lights(q,2.7)
    mouth([(-.9,-10.4),(-.5,-6.5)],(.25,.75))
    for i in(0,1):
        o=X.A1 if i==0 else X.A2;d=DE if i==0 else -DE
        flight(o,d,-1.6,1.6,[(.3,18),(6.9,18)],i*HL,X.R1,0.,X.L1,'zi_beige',mid=True,mb='zi_floorb',r0=2.7,r1=2.7-i*.1)
    T=f((-1.6,X.L1),(X.X2+1.6,X.L1),(X.X2+1.6,X.L1+2.6),(-1.6,X.L1+2.6));q=room(T,HL,2.7,'zi_floorb','zi_ceild','zi_beige',skip=[f((-1.6,X.L1),(1.6,X.L1)),f((X.X2-1.6,X.L1),(X.X2+1.6,X.L1))]);lights(q,HL+2.7)
    g_=lambda *Q:pt(X.A2,-DE,Q);T=g_((-1.6,X.L1),(1.6,X.L1),(1.6,X.L1+X.OUT1),(-1.6,X.L1+X.OUT1));q=room(T,HU,2.6,'zi_floorb','zi_ceild','zi_beige',skip=[g_((-1.6,X.L1),(1.6,X.L1)),g_((1.6,X.L1+X.OUT1),(-1.6,X.L1+X.OUT1))]);lights(q,HU+2.6)
    outdoors(X.A2,-DE,-7,7,X.L1+X.OUT1+.3,X.L1+X.OUT1+12,HU,front=True);sill(X.A2,-DE,-1.6,1.6,X.L1+X.OUT1,HU)
    shutterbox(X.A2,-DE,1.6,X.L1+X.OUT1,HU,1)
    sgn(X.A2,-DE,0,X.L1+X.OUT1-.0,'stn',.6,.222,HU+2.39,'N');sh(X.A1,DE,0,.12,'d1',1.7,.315,2.2,2.7)
# ---------- D2: 첫 계단 위의 지하 통로(실내지도), 건물 안에서 서쪽으로 오르는 계단, 남쪽 앞면의 문
if EX==2:
    frame();a,b=np.array((-8.45,12.)),np.array((-7.6,20.1));d2=(b-a)/np.hypot(*(b-a));m0,m1=(tuple(X.pt(a,d2,x,8.14)) for x in(-1.02,1.0))
    C2=[m0,m1,(-5.62,20.05),(-4.5,25.6),(-7.8,26.1),(-8.8,26.3),(-20.7,28.1),(-26.5,29.0),(-26.9,26.6),(-21.0,25.6),(-16.7,24.9),(-16.8,23.7),(-17.1,21.1),(-12.8,20.8),(-12.6,23.3),(-11.5,23.2),(-8.3,22.9)]
    E2=Polygon([(-16.4,23.72),(-14.4,23.52),(-14.6,21.1),(-16.6,21.3)])               # 지하 1층에서 올라오는 엘리베이터
    dw=X.DW;A3=X.A3;v0,v1=(X.pt(A3,dw,x,0.) for x in(-1.2,1.2))                          # 계단 아래 끝의 남쪽, 북쪽
    C2=Polygon(C2).difference(E2.buffer(.02,join_style=2)).buffer(0);C2=max(polys(C2),key=lambda q:q.area);V2=Polygon([(-16.65,24.9),tuple(v1+np.array([0,.03])),tuple(v1),tuple(v0),(-17.0,22.4)]).buffer(0)
    q=unary_union([C2,V2.buffer(.01,join_style=2)]).buffer(.02,join_style=2).buffer(-.02,join_style=2);C2=max(polys(q),key=lambda q:q.area);mo=[(m0,m1),(tuple(v0),tuple(v1))]
    q=room(C2,X.H20,2.5,'zi_floorb','zi_ceild','zi_grey',skip=mo);lights(q,X.H20+2.5)
    flight(A3,dw,-1.2,1.2,[(.3,22),(7.8,22)],X.H20,X.R2_,0.,X.L3,'zi_grey',r0=2.5,r1=2.6)
    e0,e1=(X.pt(A3,dw,x,X.L3) for x in(1.2,-1.2));O2,F2,S2=X.O2,X.F2,X.S2;j=lambda x,y:tuple(X.pt(O2,S2,x,y))
    q0,q1=j(-1.3,0.),j(1.3,0.);q0,q1=(q0,q1) if q0[0]>q1[0] else (q1,q0)
    H=Polygon([tuple(e1),tuple(e0),j(1.3,-6.3),j(1.3,0.),j(-1.3,0.),j(-1.3,-3.75)]).buffer(0);assert H.is_valid
    q=room(H,X.H2,2.6,'zi_floorb','zi_ceild','zi_ltstone',skip=[(tuple(e0),tuple(e1)),(q0,q1)]);lights(q,X.H2+2.6)
    outdoors(O2,S2,-7,7,.3,12.,X.H2,front=True);sill(O2,S2,-1.3,1.3,0.,X.H2);shutterbox(O2,S2,1.3,0.,X.H2,1)
    fr((-26.9,26.6),(-26.5,29.0));W.box('zo_steel',0,.05,.35,2.05,X.H20,X.H20+2.3,'XyYZ',res=.1);W.box('msteel',0,.06,.6,1.8,X.H20,X.H20+2.1,'XyY',res=.1);W.box('mbase',0,.066,1.196,1.204,X.H20,X.H20+2.1,'X');panel(.0,2.2,X.H20+1.3,.24,.29,'ev','E',True);frame()     # 지상으로 가는 엘리베이터 문
    frame((-13.55,21.9),(0,1));flat(0,0,X.H20+2.5,1.2,.20);lamp(0,0,X.H20+2.4,8);frame();fr((-14.6,21.1),(-14.4,23.52));W.box('zo_steel',0,.05,.25,1.75,X.H20,X.H20+2.3,'XyYZ',res=.1);W.box('msteel',0,.06,.45,1.55,X.H20,X.H20+2.1,'XyY',res=.1);W.box('mbase',0,.066,.996,1.004,X.H20,X.H20+2.1,'X');frame()
    sh(A3,dw,0,.0,'d2',1.7,.315,X.H20+2.05,X.H20+2.5)
# ---------- D3: 실내지도의 두 줄, 남쪽으로 꺾는 통로, 모퉁이의 작은 출입구
if EX==3:
    hA,hB=14*X.R3,29*X.R3
    flight(X.A4,DE,-1.255,1.255,[(.1,14)],0.,X.R3,-.05,4.05,'zi_ltstone',r1=2.6);mouth([(12.9,79.6),(13.1,82.1)],(.3,.7))
    c3=X.pt(X.A4,DE,1.255,4.05);c4=X.pt(X.A4,DE,-1.255,4.05);s0,s1=(X.pt(X.A5,-DE,x,-.0) for x in(-1.25,1.25))
    P3=Polygon([tuple(c4),tuple(X.pt(X.A4,DE,-1.255,7.6)),tuple(X.pt(X.A5,-DE,-1.25,-3.4)),tuple(s0),tuple(s1),tuple(c3)]).buffer(0);P3=max(polys(P3),key=lambda q:q.area)
    q=room(P3,hA,2.6,'zi_floorb2','zi_ceil','zi_ltstone',skip=[(tuple(c3),tuple(c4)),(tuple(s0),tuple(s1))]);lights(q,hA+2.6)
    flight(X.A5,-DE,-1.25,1.25,[(.1,15)],hA,X.R3,0.,4.5,'zi_ltstone',r0=2.6,r1=2.5)
    u3=-X.U3;n3=lambda x,y:tuple(X.pt(X.A6,u3,x,y));k0,k1=(X.pt(X.A5,-DE,x,4.5) for x in(-1.25,1.25))
    wq=X.pt(X.A5,-DE,-1.25,13.2),X.pt(X.A5,-DE,1.25,13.2)
    P4=Polygon([tuple(k0),n3(-.85,0.),n3(.85,0.),n3(.85,-1.2),tuple(wq[1]),tuple(k1)]).buffer(0);P4=max(polys(P4),key=lambda q:q.area)
    q=room(P4,hB,2.5,'zi_floorb2','zi_ceil','zi_ltstone',skip=[(tuple(k0),tuple(k1)),(n3(-.85,0.),n3(.85,0.))]);lights(q,hB+2.5)
    cy3=1.7;TOP=X.H3+2.7;hf,he=flight(X.A6,u3,-.85,.85,[(.1,21)],hB,X.R3,0.,6.6,'zi_ltstone',cy=cy3,top=TOP-.12,r0=2.5)
    frame(X.A6,u3);a,b=-1.05,1.05;y0,y1=cy3-.05,6.62                                        # 지상에 선 작은 건물
    poly('zi_ceilw',box(-.85,cy3,.85,y1),TOP-.12,False,.12,2.4,6.,col=False)
    for x,s in((a,'x'),(b,'X')):seg('zi_ltstone',min(x,x*.81),max(x,x*.81),y0,y1,X.H3-.35,TOP,s+'Y',2.6,.13);wallc(x,y0,x,y1,X.H3-.3,X.H3+2.4)
    W.box('zi_ltstone',a,b,y0,y0+.05,X.H3-.35,TOP,'y',res=.13);wallc(a,y0,b,y0,X.H3-.3,X.H3+2.4);W.box('zo_steel',a-.06,b+.06,y0-.06,y1+.35,TOP,TOP+.12,'xXyYzZ',res=.15);W.box('zo_steel',-.85,.85,y1-.26,y1-.02,X.H3+2.32,TOP-.0,'yYz',res=.12)
    flat(0,3.0,TOP-.12,1.2,.18);flat(0,5.2,TOP-.12,1.2,.18);[lamp(0,y,TOP-.3,k) for y in(2.4,3.6,5.4) for k in(8,2,2)];frame()
    sill(X.A6,u3,-.85,.85,6.6,X.H3);outdoors(X.A6,u3,-7,7,-4.,15.,X.H3,box(a,y0,b,6.9))
    sgn(X.A6,u3,0,6.62,'stn',.95,.352,X.H3+2.33,'N');sh(X.A4,DE,0,.02,'d3',1.8,.333,2.15,2.6)
# ---------- D4: 서쪽으로 난 통로(실내지도), 큰길 남쪽 보도로 오르는 긴 계단, 유리 지붕
if EX==4:
    d4=X.D4;A7=X.A7;i4=lambda x,y:tuple(X.pt(A7,d4,x,y));r0,r1=i4(-1.5,.12),i4(1.5,.12);w5=lambda x,y:'zi_orange' if x>-7.5 and y<95 else 'zi_white'
    P5=[(-5.35,94.0),(-11.0,94.3),(-10.9,95.6),(-12.3,95.8),r0,r1,(-11.1,98.9),(-11.0,102.0),(-6.9,101.9),(-6.8,102.6),(-5.2,102.6),(-5.3,95.)]
    q=room(P5,0.,2.75,'zi_floorb2','zi_ceil',w5,skip=[((-5.35,94.),(-5.3,95.),(-5.2,102.6)),(r0,r1)])
    mouth([(-5.2,102.6),(-5.3,95.),(-5.35,94.)],(.3,.7))
    for s in np.arange(1.2,14.,2.8):p=(-24.8+s+ .0,99.05-.136*(s));frame(p,(-.9908,.1354));flat(0,0,2.75,1.5,.22);lamp(0,0,2.6,8);frame()
    for u,t in((-9.6,96.),(-8.2,99.2),(-7.,100.8)):frame((u,t),(-.9908,.1354));flat(0,0,2.75,1.5,.22);lamp(0,0,2.6,8);frame()
    cy4=11.95;G4=X.H4;hf,he=flight(A7,d4,-1.5,1.5,[(.4,17),(6.7,17),(13.0,17)],0.,X.R4,.10,X.L4,'zi_white',cy=cy4,top=G4+1.0,mid=True,ma='zi_floorb2',r0=2.75)
    frame(A7,d4);ye=X.L4;zt=lambda y:G4+2.25+(y-cy4)/(ye+.9-cy4)*.80                          # 지붕은 입구 쪽이 높음(사진)
    for s in(-1,1):
        x0,x1=sorted((s*1.5,s*1.72));f_='x' if s<0 else 'X'
        seg('zi_wstone',x0,x1,cy4-.05,ye,G4-.35,G4+1.0,f_+'ZyY',2.4,.13);wallc(s*1.72,cy4-.05,s*1.72,ye,G4-.3,G4+2.4);x=s*1.6
        for s2 in(-1,1):quad3('kglasst',[(x+s2*.01,cy4,G4+1.),(x+s2*.01,ye,G4+1.),(x+s2*.01,ye,zt(ye)-.08),(x+s2*.01,cy4,zt(cy4)-.08)][::(1 if s2>0 else -1)],(s2,0,0))
        Y=np.linspace(cy4+.05,ye-.05,5)
        for y in Y:W.box('zo_steel',x-.04,x+.04,y-.04,y+.04,G4+1.,zt(y)-.02,'xXyY',res=.15)
        for g,h in zip(Y,Y[1:]):W.tube('zo_steel',[(x,g,G4+1.02),(x,h,zt(h)-.1)],.025,8)
        W.tube('zo_steel',[(x,cy4,zt(cy4)-.06),(x,ye+.9,zt(ye+.9)-.06)],.06,8)
    for x in(-1.6,1.6):                                                          # 입구 쪽 지붕 끝을 받치는 세모난 판(사진)
        for s2 in(-1,1):Q=[(x+s2*.02,ye,G4+1.0),(x+s2*.02,ye+.86,zt(ye+.86)-.08),(x+s2*.02,ye+.43,zt(ye+.43)-.08),(x+s2*.02,ye,zt(ye)-.08)];quad3('zo_steel',Q[::s2],(s2,0,0))
    seg('zi_wstone',-1.72,1.72,cy4-.25,cy4-.03,G4-.35,G4+1.0,'yYZ',2.4,.13);wallc(-1.72,cy4-.25,1.72,cy4-.25,G4-.3,G4+2.4)
    for s2 in(-1,1):quad3('kglasst',[(-1.6,cy4-.1+s2*.01,G4+1.),(1.6,cy4-.1+s2*.01,G4+1.),(1.6,cy4-.1+s2*.01,zt(cy4)-.08),(-1.6,cy4-.1+s2*.01,zt(cy4)-.08)][::(1 if s2<0 else -1)],(0,s2,0))
    Q=[(-1.75,cy4-.2),(1.75,cy4-.2),(1.75,ye+.9),(-1.75,ye+.9)];quad3('kglasst',[(*q,zt(q[1])) for q in Q],(0,-.1,1));quad3('kglasst',[(*q,zt(q[1])-.02) for q in Q[::-1]],(0,.1,-1))
    for y in np.linspace(cy4-.15,ye+.85,6):W.box('zo_steel',-1.75,1.75,y-.035,y+.035,zt(y)-.10,zt(y)-.02,'xXyYz',res=.15)
    W.box('zo_steel',-1.62,1.62,ye-.10,ye+.0,G4+2.42,G4+2.80,'xXyYzZ',res=.12)
    frame()
    sill(A7,d4,-1.5,1.5,ye,G4);outdoors(A7,d4,-8,8,cy4-7.,ye+9.,G4,box(-1.72,cy4-.25,1.72,ye+.3))
    sgn(A7,d4,-.2,ye,'stn',1.0,.37,G4+2.425,'N');sgn(A7,d4,.55,ye,'d4p',.37,.37,G4+2.425,'N');sh(A7,d4,0,.02,'d4u',1.8,.333,2.28,2.75)
    fr((-24.8,97.5),(-12.3,95.8));[panel(0,y,.85,.95,1.15,k,'E',k=='map',fr='zo_steel',th=.04) for y,k in((2.,'ad1'),(3.2,'ad3'),(6.,'map'),(9.,'ad2'),(10.2,'ad4'))];frame()
# ---------- 걷는 구역
RAISEDZ=[(Z+h,False,TX(P.buffer(.15,join_style=2))) for h,P in LV]+RAISEDZ+[(Z+h,False,TX(P)) for h,P in LV]      # 넓힌 판은 이음매의 빈 칸을 막는 것
SLP=unary_union([r[2] for r in RAISEDZ if r[1]]).buffer(.6);AL=polys(UU(OUTS));print('조각',[round(q.area,1) for q in AL]);assert len(AL)==1
U=TX(AL[0]);OUTZ=Polygon(fine(U.exterior.coords),[fine(r.coords) for r in U.interiors if Polygon(r).area>.05])
SOLIDZ[:]=[fine(np.vstack([q,q[:1]]) if np.hypot(*(np.array(q[0])-np.array(q[-1])))>1e-6 else q) for q in SOLIDZ];RAISEDZ=[(Z,False,Polygon(OUTZ.exterior))]+RAISEDZ
