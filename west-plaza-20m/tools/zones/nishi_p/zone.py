# 오에도선 신주쿠니시구치역 승강장(지하 4층)과 개찰구 층으로 오르는 계단·에스컬레이터 세 곳
# 근거: 승강장 외곽은 OSM(ODbL)의 모양을 실내지도에 맞춰 옮김. 기둥 간격·천장 높이·승강장 문은 공개 사진의 각도로 계산. 바닥 높이와 계단의 정확한 자리는 추정. 구분은 NOTES.md
NDIR=os.path.join(os.path.dirname(ZDIR),'nishi_p');exec(compile(open(NDIR+'/common.py').read(),'nishi_common','exec'));from plan import *
CH=2.85;RISE=ZG-ZP;SA,SB=-7.,8.                                            # 천장, 위층까지의 높이, 터널을 남북으로 더 그리는 길이
def csweep(mat,prof,E,s0,s1,sg=1,res=.14,uvm=(2.,2.),step=5.5,smooth=True,sub=1.4,lm=True):
    """끝선 E를 따라 (x,h) 단면을 민다. x는 끝선에서 선로 쪽. sg=1은 단면 진행 방향의 왼쪽(x를 오른쪽으로 볼 때)을 봄"""
    frame();p=np.array(prof,float)
    if not smooth and len(p)>2:
        for i in range(len(p)-1):csweep(mat,p[i:i+2],E,s0,s1,sg,res,uvm,step,True,sub,lm)
        return
    d=np.diff(p,axis=0);l=np.hypot(*d.T);q=np.r_[0,np.cumsum(l)];sn=np.c_[-d[:,1],d[:,0]]/l[:,None]*sg;vn=np.array([(sn[max(i-1,0)]+sn[min(i,len(sn)-1)]) for i in range(len(p))]);vn/=np.linalg.norm(vn,axis=1)[:,None];m=len(p);n=max(1,int(round((s1-s0)/step)))
    def ev(s,x,h):c,nn=E.c(s),E.n(s);return [*(c+nn*x),h]
    for i in range(n):
        a,b=s0+(s1-s0)*i/n,s0+(s1-s0)*(i+1)/n;k=max(1,int(np.ceil((b-a)/sub)));S=np.linspace(a,b,k+1);ch=None
        if lm:
            w=max(2,int((b-a)/res)+1);h=max(2,int(q[-1]/res)+1);r=np.clip(np.linspace(0,1,h),.012,.988)*q[-1];Qx,Qh=np.interp(r,q,p[:,0]),np.interp(r,q,p[:,1]);Nx,Nh=np.interp(r,q,vn[:,0]),np.interp(r,q,vn[:,1]);T=np.clip(np.linspace(0,1,w),.003,.997)*(b-a)+a;C=np.array([E.c(t) for t in T]);NN=np.array([E.n(t) for t in T])
            L=np.concatenate([C[None]+NN[None]*Qx[:,None,None],np.broadcast_to(Qh[:,None,None],(h,w,1))],-1);NL=np.concatenate([NN[None]*Nx[:,None,None],np.broadcast_to(Nh[:,None,None],(h,w,1))],-1);NL/=np.linalg.norm(NL,axis=-1,keepdims=True);NW=NL@W.R.T;ch=B.chart(L@W.R.T+W.o+NW*.005,NW)
        V=[];Nn=[];U=[];LM=[]
        for j in range(m):
            for e,t in enumerate(S):
                V.append(W.p(ev(t,*p[j])));nn=E.n(t)*vn[j,0];Nn.append(W.d((*nn,vn[j,1])));U.append((t/uvm[0],-q[j]/uvm[1]))
                if lm:LM.append(B.cuv(ch,(t-a)/(b-a),q[j]/q[-1]))
        g=k+1;F=[f for j in range(m-1) for e in range(k) for f in([g*j+e,g*j+e+1,g*(j+1)+e+1],[g*j+e,g*(j+1)+e+1,g*(j+1)+e])]
        P=np.array(V);a_,b_,c_=(P[x] for x in F[0]);F=F if np.cross(b_-a_,c_-a_)@np.array(Nn[F[0][0]])>0 else [f[::-1] for f in F];B.addfix(mat,V,Nn,U,F,np.array(LM) if lm else None)
SS=lambda E:np.linspace(0,E.L,112)
edge=lambda E,x:[tuple(E.p(s,x)) for s in SS(E)]
PLAT=Polygon(edge(EW,0)+edge(EE,0)[::-1]).buffer(0)
def loc(k):a,d,hw=bank(k);frame(a,d);return hw
def tr(P):
    """지금 좌표계의 점들을 처음 좌표계 다각형으로"""
    Q=[W.p((*p,0)) for p in P];return Polygon([((q[:2]-C0)@EA,(q[:2]-C0)@NA) for q in Q])
HOLE=[];BODY=[]
for k in BANK:
    hw=loc(k);xi=hw-.15;HOLE.append(tr([(-xi,1.),(xi,1.),(xi,DEP),(-xi,DEP)]));BODY.append(tr([(-hw,1.97),(hw,1.97),(hw,DEP),(-hw,DEP)]))
frame();EB=Polygon([(mid(ELV[0])-ELV[2],ELV[0]),(mid(ELV[0])+ELV[2],ELV[0]),(mid(ELV[1])+ELV[2],ELV[1]),(mid(ELV[1])-ELV[2],ELV[1])]);EB=orient(EB)
# ---------- 바닥과 천장
poly('zi_floorp',PLAT.difference(unary_union(BODY+[EB])),0.,True,.11,3.6,6.)
CE=Polygon(edge(EW,-.45)+edge(EE,-.45)[::-1]).buffer(0);poly('zi_ceil',CE.difference(unary_union(HOLE+[EB])),CH,False,.13,2.4,6.,col=False)
for E in(EW,EE):
    csweep('bdots',[(-1.39,.004),(-1.09,.004)],E,0,E.L,1,.12,(.3,.3));csweep('edgerib',[(-.85,.003),(-.43,.003)],E,0,E.L,1,.12,(.6,.6));csweep('trim',[(-.45,CH),(-.45,CH+.25)],E,0,E.L,1,.3);csweep('zo_cave',[(-.45,CH+.25),(-.45,3.75)],E,SA,E.L+SB,1,.4)
    for s in np.arange(.1,E.L,.305*4):
        frame(E.c(s),E.d(s))
        for q in range(4):W.quad('zo_psd',(-E.side*.927-.022,q*.305,.004),(.045,0,0),(0,.2,0))
    # 끝선을 따라 이어지는 형광등
    n=int(E.L/2.5)
    for i in range(n):
        s=(i+.5)*E.L/n;frame(E.c(s),E.d(s));L=E.L/n/2;c=-E.side*.95;W.box('trim',c-.22,c+.22,-L,L,CH-.03,CH,'xXyYz');W.box('tube',c-.16,c+.16,-L+.015,L-.015,CH-.036,CH-.03,'xXyYz');[lamp(c,o,CH-.12,k_) for o,k_ in((-.62,1),(0,8),(.62,1))]
        if i%2==0:lamp(-E.side*3.3,0,.35,9)
        if i%4==1:lamp(E.side*2.5,0,2.4,9)
# ---------- 승강장 문: 흰 상자 3.4m와 문 두 짝 2.1m가 5.5m마다
for E in(EW,EE):
    s=E.side;f,g=('x','X') if s>0 else ('X','x');wf='W' if s>0 else 'E';M=E.L/25.;q=lambda a,b:sorted((s*a,s*b))
    for i in range(26):
        c=i*M;frame(E.c(c),E.d(c));a,b=(-1.7 if i else 0),(1.7 if i<25 else 0);x=q(-.42,-.07);W.box('zo_psd',*x,a,b,0,1.33,'yY'+f,res=.14);W.box('dback',*x,a,b,0,1.33,g,res=.3);W.box('zo_psd',x[0]-.012,x[1]+.012,a-.01,b+.01,1.33,1.37,'xXyYZz');W.box('zo_red',*q(-.424,-.42),a,b,1.10,1.25,f,res=.3);W.box('zo_red',*q(-.424,-.42),a,b,1.275,1.30,f)
        for k in(-.57,.57):
            if a<k<b:W.box('mbase',*q(-.425,-.42),k-.004,k+.004,.02,1.33,f)
        if 0<i<25:
            panel(-s*.42,-1.35,.80,.46,.26,'decal',wf,fr=None,th=.002);W.box('blackm',*q(-.426,-.42),-.35,.35,.93,1.01,f)
            if i%3==0:panel(-s*.42,1.3,.45,.34,.20,'ban',wf,fr=None,th=.002)
            if i%2==0:panel(-s*.42,.9,.42,.40,.52,('ad1','ad3','note','ad4')[i//2%4],wf,fr=None,th=.002)
            panel(-s*.42,1.45,.92,.24,.144,'cardoor',wf,fr=None,th=.003)
        if i<25:
            c=(i+.5)*M;frame(E.c(c),E.d(c));h=M/2-1.7
            for k in(0,1):W.box('zo_leaf',*q(-.29,-.23),-h+k*h+.006,k*h-.006,.05,1.22,'xXyYZz',res=.2,mats={g:'dback'})
            for k in range(7):W.quad('bdots',(q(-.85,-.45)[0],-1.05+k*.3,.006),(.40,0,0),(0,.294,0),uvm=.3)
    frame()
    for a,b in zip(np.linspace(0,E.L,51),np.linspace(0,E.L,51)[1:]):p,r=E.p(a,-.42),E.p(b,-.42);wallc(*p,*r,0,2.5)
# ---------- 선로와 터널
RW=[(3.23,-.02),(3.40,.6),(3.45,1.2),(3.35,1.85),(3.11,2.45),(2.68,3.05)]
for E in(EW,EE):
    s=E.side;s0,s1=SA,E.L+SB;f='x' if s>0 else 'X';wf='W' if s>0 else 'E';o=dict(lm=True)
    csweep('bwall',[(0,-1.1),(0,-.001)],E,s0,s1,-1,.25);csweep('zo_psd',[(.002,-.1),(.002,-.001)],E,0,E.L,-1,.3);csweep('bcave2',[(0,-1.1),(2.9,-1.1)],E,s0,s1,1,.25);csweep('bwall',[(2.9,-1.1),(2.9,-.06)],E,s0,s1,1,.2);csweep('bwall',[(2.9,-.06),(3.25,-.06)],E,s0,s1,1,.25)
    csweep('zi_lap' if s>0 else 'zi_rib',RW,E,s0,s1,1,.13,(4.4,2.4) if s>0 else (2.2,3.2));csweep('zo_cave',[(2.68,3.05),(1.5,3.65),(-.45,3.75)],E,s0,s1,1,.35)
    for c in np.arange(s0+1,s1,4.4):frame(E.c(c),E.d(c));W.box('zo_cave',*sorted((s*2.68,s*2.88)),-.13,.13,-1.1,-.06,'yY'+f)
    frame();c0=1.33
    for o_ in(-.7175,.7175):csweep('rail',[(c0+o_-.032,-.97),(c0+o_-.032,-.82),(c0+o_+.032,-.82),(c0+o_+.032,-.97)],E,s0,s1,1,.3,smooth=False,lm=False);csweep('msteel',[(c0+o_-.030,-.818),(c0+o_+.030,-.818)],E,s0,s1,1,lm=False)
    csweep('zo_steel',[(c0-.18,-.875),(c0+.18,-.875)],E,s0,s1,1,.3)
    for c in np.arange(s0+1,s1,1.25):frame(E.c(c),E.d(c));W.box('bwall',s*c0-1.0,s*c0+1.0,-.12,.12,-1.1,-.97,'yYZ')
    frame()
    for h,x in((2.90,2.72),(2.80,2.80),(3.5,1.4)):W.tube('zo_cave',[(*E.p(c,x),h) for c in np.linspace(s0,s1,30)],.035,6)
    for c in np.arange(2,E.L,5.5):frame(E.c(c),E.d(c));W.box('mbase',*sorted((s*.5,s*1.5)),-.05,.05,3.42,3.5,'xXyYz');W.box('mbase',*sorted((s*1.1,s*1.3)),-.12,.12,3.24,3.42,'xXyYz')
    def fin(o,k=1):                                                                 # 벽에서 나온 초록 세로 판. 가운데가 부르고 위아래가 얇다
        for j in range(k):
            y=o+j*.30;Z=np.linspace(.62,2.42,9);X=np.interp(Z,[h for _,h in RW],[a for a,_ in RW]);D=.05+.10*np.sin((Z-.62)/1.8*np.pi)
            for (z0,x0,d0),(z1,x1,d1) in zip(zip(Z,X,D),list(zip(Z,X,D))[1:]):
                for y_,g in((y-.03,-1),(y+.03,1)):quad3('zi_fin',[(s*x0,y_,z0),(s*(x0-d0),y_,z0),(s*(x1-d1),y_,z1),(s*x1,y_,z1)][::(1 if g*s>0 else -1)],(0,g,0))
                quad3('zi_fin',[(s*(x0-d0),y+.03,z0),(s*(x0-d0),y-.03,z0),(s*(x1-d1),y-.03,z1),(s*(x1-d1),y+.03,z1)][::s],(-s,0,0))
    nm='name1' if s>0 else 'name2'
    for j,c in enumerate(np.arange(3.2,E.L-1,5.5)):
        frame(E.c(c),E.d(c));u=j%4
        if u in(0,2):W.box('zo_steel',*sorted((s*3.30,s*3.5)),-1.05,1.05,1.36,2.10,'yYzZ'+f);panel(s*3.30,0,1.40,1.98,.627,nm,wf,True,fr='mbase',th=.02)
        elif u==1:panel(s*3.38,0,.95,1.55 if j%8==1 else 1.9,1.08,('ad1','ad4','ad2')[j//4%3],wf,j%8==1,fr='zo_steel',th=.05)
        else:W.box('zo_steel',*sorted((s*3.36,s*3.5)),-.9,.9,1.0,2.0,'yYzZ'+f,res=.12)
        if s>0:fin(2.2,3) if u==0 else (fin(1.7),fin(-1.7)) if u!=1 else fin(1.9)
        if j%8==2:panel(s*3.42,1.7,.35,.42,.45,'sos',wf,th=.03)
    for c,sg in((s0,-1),(s1,1)):
        frame(E.c(c),E.d(c));x=sorted((-s*.6,s*3.6));P_=[(x[0],0,-1.1),(x[1],0,-1.1),(x[1],0,3.8),(x[0],0,3.8)];patch('blackm',P_ if sg>0 else P_[::-1],.6)
frame()
# ---------- 승강장 양 끝의 벽
for t,f,g in((TN,'S',1),(TS,'N',-1)):
    a,b=np.array([fW(t)-.2,t]),np.array([fE(t)+.2,t]);p,q=(b,a) if g>0 else (a,b)
    p,q=(a,b) if g<0 else (b,a);wallt('zi_wstone',p,q,0,3.6,(3.6,3.0));m=mid(t);W.box('zo_steel',m-.5,m+.5,*sorted((t,t-g*.03)),0,2.1,'xXZ'+('y' if g>0 else 'Y'),res=.1);W.box('mbase',m+.36,m+.40,*sorted((t-g*.03,t-g*.08)),.95,1.08,'xXyYzZ');panel(m,t-g*.03,1.5,.30,.14,'door',f,fr=None,th=.003)
# ---------- 기둥
GT=[t for k in BANK for t in(BANK[k][0],)]
for E in(EW,EE):
    for i,s in enumerate(np.arange(5.4,E.L-2,5.0)):
        c=E.p(s,-2.45);p=Point(c)
        if any(q.buffer(.75).contains(p) for q in BODY+[EB]) or any(q.buffer(.5).contains(p) for q in HOLE):continue
        g=min(abs(c[1]-t) for t in GT);gr=g<10.;C_=column(*c,.40,CH,'zi_green' if gr else 'zi_colw');a=-E.side*22
        if g<3.6:wrap(C_,.40,0 if any(abs(c[1]-t)<4 and d<0 for t,d,_ in BANK.values()) else 180,.62,1.98,.30,'pilx')
        elif gr and i%2:wrap(C_,.40,90 if E.side>0 else -90,.42,.52,1.45,'nameC')
        elif not gr:
            if i%3==0:wrap(C_,.40,90 if E.side>0 else -90,.42,.52,1.45,'nameC')
            elif i%3==1:wrap(C_,.40,180+a,.44,1.05,.75,'line1' if E.side>0 else 'line2');wrap(C_,.40,a,.44,1.05,.75,'line1' if E.side>0 else 'line2')
            else:wrap(C_,.40,180+a,.32,.5,1.3,'note');wrap(C_,.40,a,.3,.38,1.4,'ad3')
# ---------- 계단과 에스컬레이터 덩어리 셋
Z=ZJ['floor'];JOINS=[]
for k in BANK:
    hw=loc(k);xi=hw-.15;ue=-xi+.75;xs=-xi+1.5
    for s in(-1,1):
        p,q=(s*hw,0.),(s*hw,DEP);wallt('zi_wstone',*((p,q) if s<0 else (q,p)),0,CH,(3.6,3.0))      # 바깥 옆벽
        rail([(s*(hw+.07),.4,0),(s*(hw+.07),DEP-.4,0)],.019,.82);[W.tube('zo_steel',[(s*hw,y,.74),(s*(hw+.07),y,.80)],.01,6) for y in np.arange(.8,DEP-.4,1.6)]
        patch('zi_wstone',[(min(s*xi,s*hw),0,0),(max(s*xi,s*hw),0,0),(max(s*xi,s*hw),0,CH),(min(s*xi,s*hw),0,CH)],.10,(3.6,3.0));wallc(s*xi,0,s*hw,0)
        K=[0.,1.,1.95,4.,6.,8.,10.61,TOPY];hf=lambda y:float(np.interp(y,(1.2,10.9),(0,RISE)))
        for a,b in zip(K,K[1:]):
            tp=CH if b<=1. else RISE;P_=[(s*xi,a,hf(a)-.6),(s*xi,b,hf(b)-.6),(s*xi,b,tp),(s*xi,a,tp)]
            if a==0:P_[0]=(s*xi,a,0);P_[1]=(s*xi,b,0)
            patch('zi_white',P_[::-1] if s>0 else P_,.12,(2.4,2.4));w_=[W.p(z) for z in((s*xi,a,max(hf(a)-.6,0)),(s*xi,b,max(hf(b)-.6,0)),(s*xi,b,hf(b)+2.4),(s*xi,a,hf(a)+2.4))];B.col.append(np.array([[w_[0],w_[1],w_[2]],[w_[0],w_[2],w_[3]]]))
    wallt('zi_wstone',(-hw,DEP),(hw,DEP),0,CH,(3.6,3.0))                                             # 뒷면
    patch('zi_ceilw',[(xi,1.,CH),(-xi,1.,CH),(-xi,1.,RISE),(xi,1.,RISE)],.12,(2.4,2.4));W.box('zo_steel',-xi,xi,.985,1.015,CH-.04,CH+.02,'yYz')
    K=stairs(xs,xi,[(.9,16),(6.9,15)],0.,RISE/31);floor('zi_floorg',xs,xi,11.1,TOPY,RISE);floor('zi_floorg',-xi,xs,10.61,TOPY,RISE);esc(ue,1.95,10.61,0.,RISE,{1:(-.115,xs-ue-.62),-1:(-(ue+xi-.62),.115)})
    for x in(xs+.10,xi-.09):W.tube('zo_steel',[(x,.55,.82),(x,.9,.82+.16),*[(x,a,b+.82) for a,b in K[1:]],(x,11.45,RISE+.82)],.02,8);[W.tube('zo_steel',[(x,a,np.interp(a,[q[0] for q in K],[q[1] for q in K])),(x,a,np.interp(a,[q[0] for q in K],[q[1] for q in K])+.82)],.013,6) for a in(.95,2.4,3.9,5.4,6.9,8.3,9.7,11.1)]
    for y in(3.,6.,9.,11.2):lamp(0,y,RISE+2.7,3)
    for y in(2.2,5.,8.):lamp(xs+1.,y,hf(y)+.5,9)
    hang(0,-.25,'exitup',2.0,.283,2.42,'S',c=CH);hang(-.62,-1.7,'led1',.92,.172,2.46,'NS',c=CH);hang(.62,-1.7,'led2',.92,.172,2.46,'NS',c=CH);hang(0,-3.4,'track',2.6,.277,2.36,'NS',c=CH)
    floor('tactile2',-hw-.6,hw+.6,-1.0,-.7,.005,.5,.3,6,False);floor('tactile2',xs,xi,.45,.75,.005,.5,.3,5,False)
    for s in(-1,1):n_=('num1' if (W.p((s,0,0))-W.p((0,0,0)))[:2]@EA>0 else 'num2');panel(s*(hw+.012),.5,2.2,.22,.352,n_,'E' if s>0 else 'W',fr='trim',th=.02);[panel(s*(hw+.012),y,.9,.86,1.02,('ad2','ad3')[i%2],'E' if s>0 else 'W',fr='zo_steel',th=.02) for i,y in enumerate((4.,9.5))]
    D3=(10.61-1.95)/6;RZ=[(Z+RISE*(i+1)/6,True,R2(-xi,xs,1.95+D3*i,1.95+D3*(i+1))) for i in range(6)]+[(Z+RISE,False,R2(-xi,xs,10.61,TOPY))]
    r16=RISE/31*16;RZ+=[(Z+r16*(i+1)/3,True,R2(xs,xi,.9+1.5*i,2.4+1.5*i)) for i in range(3)]+[(Z+r16,False,R2(xs,xi,5.4,6.9))]+[(Z+r16+(RISE-r16)*(i+1)/3,True,R2(xs,xi,6.9+1.4*i,8.3+1.4*i)) for i in range(3)]+[(Z+RISE,False,R2(xs,xi,11.1,TOPY))];RAISEDZ+=RZ
    soft(-hw,-ue*0-xi-.0,0,DEP,'W');soft(xi,hw,0,DEP,'E');soft(-xi,xi,TOPY,DEP,'N');soft(ue+.56,xs+.02,1.4,11.2);soft(-xi,ue-.56,1.4,11.2)
# ---------- 엘리베이터
frame();a,b,r=ELV;c=np.array(EB.exterior.coords)[::-1]
for p,q in zip(c,c[1:]):wallt('zi_wstone',p,q,0,CH,(3.6,3.0))
m=mid(b);W.box('zo_steel',m-.85,m+.85,b,b+.05,0,2.35,'xXYZ',res=.1);W.box('msteel',m-.55,m+.55,b+.05,b+.06,0,2.1,'Y',res=.1);W.box('mbase',m-.004,m+.004,b+.06,b+.066,0,2.1,'Y');panel(m-1.25,b,1.35,.30,.36,'ev','N',True);W.box('zo_steel',m+.98,m+1.10,b,b+.03,.95,1.2,'xXYzZ');SOLIDZ.append(np.array([W.p((*p,0))[:2] for p in c]));panel(m-.9,a,1.0,.9,.78,'map','S',True,fr='zo_boardg');panel(m+.4,a,1.0,.8,.94,'ad4','S',fr='zo_steel');floor('tactile2',m-.15,m+.15,b+.5,b+3.2,.005,.5,.3,5,False)
# ---------- 가운데 줄: 안내판, 의자, 자판기, 등
def board(t0,sg=1):
    """안내판 두 짝: 흰 기둥, 빨간 띠의 역명, 초록 틀. t0에서 sg 방향으로"""
    d=np.array([mid(t0+1)-mid(t0-1),2.]);d/=np.hypot(*d);frame((mid(t0),t0),d*sg)
    for y,h in((0,2.36),(2.0,2.2),(2.18,2.2),(4.1,2.2)):W.box('zo_psd',-.06 if y else -.085,.06 if y else .085,y-.06,y+.06,.02,h,'xXyYZ',res=.1)
    panel(0,-.06,1.9,.09,.09,'info','S',fr=None,th=.002)
    for p,q,ks in((.06,1.94,(('h',1.84,.297),('map',.66,1.12),('info',.66,1.12),('guidef',.44,.18))),(2.24,4.04,(('h',1.84,.285),('fare',1.16,.6),('map',.5,.6)))):
        W.box('zo_boardg',-.045,.045,p,q,.40,2.16,'xXyYzZ',res=.12)
        for f,s in(('E',1),('W',-1)):
            for k,h0,h in ks:
                w=q-p-.06;c=(p+q)/2;east=(W.p((s,0,0))-W.p((0,0,0)))[:2]@EA>0
                if k=='map' and len(ks)==4:w=(q-p)*.56;c=(p+w/2+.04) if s>0 else (q-w/2-.04)
                if k=='info':w=(q-p)*.36;c=(q-w/2-.04) if s>0 else (p+w/2+.04)
                kk=('nhead1' if east else 'nhead2') if k=='h' else k;panel(s*.045,c,h0,w,h,kk,f,k not in('guidef',),fr=None,th=.004)
    boxc(-.09,.09,-.06,4.16);SOLIDZ.append(np.array(R2(-.09,.09,-.06,4.16).exterior.coords));frame()
def bench(t0,n=4):
    """등을 맞댄 갈색 의자"""
    d=np.array([mid(t0+1)-mid(t0-1),2.]);d/=np.hypot(*d);frame((mid(t0),t0),d);L=n*.52
    for s in(-1,1):
        P_=[(.07,.84),(.11,.70),(.14,.54),(.19,.45),(.30,.415),(.45,.43),(.53,.44),(.555,.41)]
        for i in range(n):
            y=i*.52
            for g in(-1,1):sweep('zi_seat',[(s*(a-.012*g*0),h+(.012 if g*s<0 else 0)) for a,h in P_],y+.03,y+.49,g,.1,step=1.)
            for y_,g in((y+.03,-1),(y+.49,1)):quad3('zi_seat',[(s*P_[0][0],y_,.80),(s*P_[2][0],y_,.54),(s*P_[4][0],y_,.40),(s*.09,y_,.50)][::(1 if g*s<0 else -1)],(0,g,0))
    W.tube('zo_steel',[(0,-.12,.44),(0,L+.12,.44)],.04,10);[W.tube('zo_steel',[(0,y,.0),(0,y,.44)],.035,10) for y in(.3,L-.3)];boxc(-.5,.5,0,L);SOLIDZ.append(np.array(R2(-.55,.55,-.05,L+.05).exterior.coords));frame()
def mach(t0,face):
    c=mid(t0);[put(n,c+o,t0,face) for n,o in(('vending_white',-.55),('vending_red',.55))];put('bins_2',c+1.6,t0,face);panel(c,t0-(.0 if face=='N' else 0),0,.01,.01,'note','S' if face=='N' else 'N',fr=None)
board(43.5,-1);bench(35.);bench(30.);board(91.5,1);board(128.8,1);bench(136.);bench(141.);board(150.,-1);bench(152.5)
for t,f in((74.5,'S'),(66.6,'N'),(111.5,'S')):
    c=mid(t);put('vending_white',c-.7,t,f);put('vending_red',c+.45,t,f);put('bins_2',c+1.5,t,f)
for t in[*np.arange(26.5,47,4.6),70.5,*np.arange(91.8,98,3.),106.5,109.3,*np.arange(130.,160,4.6)]:
    d=np.array([mid(t+1)-mid(t-1),2.]);d/=np.hypot(*d);frame((mid(t),t),d);flat(0,0,CH,1.5,.28);lamp(0,0,.35,9)
frame()
for t in(29.,39.,95.,133.,145.,157.):
    for n_,o in(('smoke',.9),('speaker',-.9),('diffuser',1.4)):p=W.p((mid(t)+o,t+1.3*o,CH));PP.place(B,n_,p[0],p[1],0,p[2])
for t in(32.,60.,82.,101.,118.,148.):
    for E in(EW,EE):s=E.at(t);p=W.p((*E.p(s,-1.7),CH));PP.place(B,'cctv',p[0],p[1],0,p[2])
hang(mid(108.),108.,'metro',1.7,.252,2.35,'S',c=CH);hang(mid(40.),39.,'track',2.6,.277,2.36,'NS',c=CH);hang(mid(147.),146.,'track',2.6,.277,2.36,'NS',c=CH)
IN=Polygon([tuple(E_.p(s,-.44)) for E_ in(EW,) for s in SS(E_)]+[tuple(EE.p(s,-.44)) for s in SS(EE)[::-1]]).buffer(0).intersection(box(-30,TS+.1,30,TN-.1));OUTZ=Polygon([W.p((*p,0))[:2] for p in orient(IN).exterior.coords]);RAISEDZ=[(Z,False,OUTZ)]+RAISEDZ
