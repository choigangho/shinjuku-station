# 골목 벽에 엉겨 붙은 것: 전선 다발, 계량기 벽, 홈통, 대나무 발. zone.py에서 exec로 읽는다(zoy_shop.py 다음)
# 무엇이 어떻게 얽히는지는 스트리트뷰를 보고, 자리와 수는 추정
def curve(P,r,k,n=6,m=5):
    """점들을 부드럽게 지나는 전선"""
    P=np.asarray(P,float);Q=np.r_[P[:1]*2-P[1:2],P,P[-1:]*2-P[-2:-1]];O=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for t in np.linspace(0,1,m,endpoint=False):O.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    pipe(O+[P[-1]],r,n,k)
def coil(F,u,o,z,seed=0,R=.10):
    """감아 걸어 둔 남는 전선"""
    g=np.random.default_rng(seed);k=('blk','gry','lgry','org')[int(g.integers(4))]
    for j in range(int(g.integers(3,6))):r=R*g.uniform(.8,1.15);t=np.linspace(0,2*np.pi,15);pipe([F.p(u+r*np.sin(a)*.75+.008*j,o+.012*j+.01*np.sin(3*a),z-r+r*np.cos(a)*1.1) for a in t],.0055,4,k)
def bigmeter(L,k=0):
    """검은 전력량계: 두 단으로 나뉜 몸통, 비치는 창, 아래로 나오는 전선 자리"""
    cube(L,'ntt',-.17,.17,0,.018,-.30,.24,.004);cube(L,'dgry',-.125,.125,.018,.125,-.02,.20,.022);cube(L,'tar',-.115,.115,.018,.095,-.215,-.02,.012);cube(L,'gry' if k else 'dbrn',-.10,.10,.125,.132,.06,.17,.004,front=dict(Y='mtr'));[rev(Loc(L.pt((x,.018,z)),L.X,L.Z,L.Y),[(.008,0),(.008,.004),(.001,.006)],'rust',6) for x in(-.15,.15) for z in(-.28,.22)]
def meterwall(F,A,Z,o,g,zt,i):
    """사진의 크림색 모퉁이 벽: 꺼진 차림표 상자, 딱지 투성이 배전판, 계량기 둘, 늘어진 전선 고리, 철망 환기구, 홈통"""
    w=Z-A;S=min(1.,w/2.1);U=lambda u:A+u*S;c=np.random.default_rng(i+5);L=loc(F,0,o,0);W=lambda u,q,z:F.p(U(u),o+q,g+z)
    cube(L,'lgry',U(.14),U(.50),0,.16,g+1.42,g+1.98,.010);cube(L,'stl',U(.12),U(.52),.16,.185,g+1.40,g+2.0,.006);cube(L,'tar',U(.15),U(.49),.185,.188,g+1.44,g+1.96,0,f='Y');cube(L,'dgry',U(.22),U(.42),.03,.13,g+1.98,g+2.03,.01)
    for j in range(9):q=c.uniform(.20,.44);curve([W(q,.05,1.42),W(q+c.normal(0,.05),.07+c.uniform(0,.05),1.42-c.uniform(.08,.2)),W(q+c.normal(0,.08),.06,1.42-c.uniform(.15,.34)),W(q+c.normal(0,.10),.02,1.42-c.uniform(.05,.3))],c.uniform(.004,.011),('blk','dbrn','dgry','ntt')[j%4],5,4)
    curve([W(.46,.03,1.30),W(.58,.03,1.05),W(.62,.02,1.28),W(.60,.02,1.75),W(.52,.02,2.05)],.004,'dgry',4)
    cube(L,'crm',U(.66),U(1.12),0,.055,g+1.50,g+1.80,.006);[pic(F,'sk%d'%c.integers(14),U(.69)+x*.072*S,U(.69)+x*.072*S+.078,g+1.52+y*.088,g+1.598+y*.088,o+.0565+.0004*(x+y),tilt=c.normal(0,.3)) for x in range(6) for y in range(3) if c.random()<.86]
    for u in(1.36,1.74):bigmeter(loc(F,U(u),o,g+1.62),int(u*10)%2)
    lo=[]
    for m_,u in enumerate((.72,.80,.88,1.00,1.06,1.30,1.35,1.40,1.68,1.74,1.80)):   # 아래로 나와 왼쪽으로 휘감는 고리들
        top=1.50 if u<1.2 else 1.41;d_=c.uniform(.13,.26);v=u-c.uniform(.16,.34);lo.append(v);curve([W(u,.05,top),W(u-.01,.055,top-d_*.6),W(u-.07,.045,top-d_),W(v,.03,top-d_*.92),W(v-.05,.022,top-d_*.35),W(v-.055,.02,top+.12)],c.uniform(.006,.011),('dgry','dbrn','blk','ntt')[m_%4],6,5)
    for q,(k,r) in enumerate((('blk',.016),('dbrn',.013),('dgry',.012))):curve([W(.60,.03,1.44-q*.02),W(.68,.03,1.27-q*.025),W(1.0,.035,1.20-q*.03),W(1.40,.035,1.17-q*.025),W(1.88,.03,1.30-q*.03),W(1.98,.03,1.6)],r,k,6,5)
    for u,v,k,r in((.60,.76,'dbrn',.022),(1.10,1.10,'rust',.018),(1.18,1.42,'dbrn',.024),(1.54,1.86,'brn',.024)):pipe(bend([W(u,.03,1.42),W(u,.03,2.05),W(v,.03,2.30),W(v,.03,zt-g+.02)],.12,5),r,8,k);[cube(loc(F,U(u),o,g+z),'rust',-r-.02,r+.02,0,2*r+.018,-.012,.012,.003) for z in(1.55,1.95)]
    cube(L,'gry',U(.44),U(.76),0,.03,g+.62,g+.98,.004,front=dict(Y='mesh'));cube(L,'gry',U(.42),U(.78),0,.14,g+.985,g+1.0,.003)
    for u,r,k in((2.0,.038,'dbrn'),(2.09,.043,'gry')):pipe([W(u,.05,-.05),W(u,.05,zt-g-.32)],r,10,k);[cube(loc(F,U(u),o,g+z),'gry',-r-.016,r+.016,0,.10,-.012,.012,.003) for z in(.5,1.3,2.0)]
    H=loc(F,U(2.0),o+.06,zt-.34);rev(H,[(.040,0),(.085,.13),(.092,.25),(.098,.255),(.098,.27),(.001,.27)],'dbrn',12)
    if w>1.7 and o<-.3:pv(loc(F,U(1.70),o,g+.012),'crate',3,.56,.5,.9,back=True);can18(loc(F,U(1.32),o+.18,g+.012,.1),0);can18(loc(F,U(1.33),o+.18,g+.365,-.08),1)
def cables(F,u0,u1,z,o,k):
    """처마 밑으로 지나가는 전선 다발과 매단 고리"""
    g=np.random.default_rng(k*31+1);n=int(g.integers(3,6));zf_=lambda u:float(Fz(*F.p(u,.4,0)[:2]))+z
    for j in range(n):
        h=-.028*j;m=3+int((u1-u0)/.8);u=np.linspace(u0,u1,m);sg=g.uniform(.0,.07,m);sg[[0,-1]]=0;curve([F.p(a,o+.012+.010*(j%2)+.01*q,zf_(a)+h-sg[q]) for q,a in enumerate(u)],(.0045,.006,.009,.012)[int(g.integers(4))],('blk','blk','dgry','gry','crm','dbrn')[int(g.integers(6))],5,3)
    if g.random()<.35:coil(F,g.uniform(u0+.2,u1-.2),o+.02,zf_(u0)-.04,k)
    if g.random()<.55:u=g.uniform(u0+.15,u1-.15);cube(loc(F,u,o,zf_(u)-.10),('ntt','gry','lgry')[k%3],-.05,.05,0,.05,-.06,.06,.008);curve([F.p(u,o+.03,zf_(u)-.16),F.p(u+.05,o+.035,zf_(u)-.30),F.p(u+g.uniform(-.2,.2),o+.02,zf_(u)-.42)],.006,'blk',5,4)
def drop(F,u,g,zt,k,o=.045):
    """기둥을 타고 내려오는 관과 스위치함"""
    c=np.random.default_rng(k*7+2);x=u
    for j in range(int(c.integers(1,4))):
        r=(.011,.015,.021)[int(c.integers(3))];z1=g+c.choice([-.02,.9,1.35]);pipe([F.p(x,o+r,z1),F.p(x,o+r,zt+.02)],r,6,('gry','dgry','dbrn','ntt','crm')[int(c.integers(5))]);[cube(loc(F,x,o,z),'rust',-r-.012,r+.012,0,2*r+.01,-.008,.008,0,f='xXYzZ') for z in np.arange(z1+.25,zt,.7)]
        if z1>g+.5:cube(loc(F,x,o,z1),('lgry','ntt','dgry')[j],-.045,.045,0,.055,-.12,.0,.006)
        x+=r+.028
def bamboo(F,u0,u1,z,seed=0,d=.72,rise=.20):
    """골목 위로 내민 대나무 발: 가는 대를 성글게 묶고 가로 살을 댐"""
    g=np.random.default_rng(seed);P=lambda u,t:F.p(u,.05+d*t,z+rise*t)
    for u in np.arange(u0+.12,u1,.85):pipe([P(u,-.05),P(u,1.04)],.018,6,'brn');cube(Loc(P(u,.5)-np.r_[0,0,.035],(*F.d,0),np.r_[F.n*d,rise]/np.hypot(d,rise)),'dbrn',-.028,.028,-d*.5,d*.5,-.012,.012,.003)
    for t in np.arange(.02,1.,.034):
        if g.random()<.17:continue
        a,b=u0-g.uniform(0,.09),u1+g.uniform(0,.09);s=g.normal(0,.010,4);pipe([P(a+(b-a)*q,t+s[j])+np.r_[0,0,g.normal(0,.006)] for j,q in enumerate((0,.33,.67,1))],g.uniform(.006,.012),5,('bmb','bmb','lwood','dry','brn')[int(g.integers(5))])
