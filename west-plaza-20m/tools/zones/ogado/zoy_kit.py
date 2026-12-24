# 오모이데요코초 골목의 만들기 도구와 소품. zone.py에서 exec로 읽는다(P4, Face, B, LAMPS 등은 앞에서 정의)
# 색은 재질을 늘리지 않으려고 z_yokocho_atlas.png의 색 칸(_이름)을 쓴다. 되풀이되는 소품은 자리마다 같은 모양이라 instance.py가 저절로 묶는다
from zoy_atlas import AY,AR
AT,LIT,GL,LAN='zoy_at','zoy_lit','zoy_gl','zoy_lan'
def uc(k):u0,v0,u1,v1=AY['_'+k];return ((u0+u1)/2,(v0+v1)/2)
def mesh(mat,V,N,UV,T):B.addfix(mat,np.asarray(V,float),np.asarray(N,float),np.asarray(UV,float),T)
def cpt(mat,V,N,T,k):mesh(mat,V,N,np.tile(uc(k),(len(V),1)),T)
def frame(F,u,o,z,rot=0.):
    """앞면 F의 (u,o,z)를 원점으로 rot(라디안)만큼 돌린 좌표계: 원점, 옆, 바깥, 위"""
    c,s=np.cos(rot),np.sin(rot);d,n=np.r_[F.d,0.],np.r_[F.n,0.];return F.p(u,o,z),d*c+n*s,n*c-d*s
class Loc:
    """소품 하나의 좌표계. x 옆, y 바깥(앞), z 위"""
    def __init__(s,O_,X_,Y_,Z_=(0,0,1.)):s.O,s.X,s.Y,s.Z=[np.asarray(q,float) for q in(O_,X_,Y_,Z_)]
    def pt(s,P):P=np.asarray(P,float);return s.O+P[...,:1]*s.X+P[...,1:2]*s.Y+P[...,2:3]*s.Z
    def vc(s,P):P=np.asarray(P,float);return P[...,:1]*s.X+P[...,1:2]*s.Y+P[...,2:3]*s.Z
    def at(s,x,y,z,rot=0.):c,q=np.cos(rot),np.sin(rot);return Loc(s.pt([x,y,z]),s.X*c+s.Y*q,s.Y*c-s.X*q,s.Z)
    def tip(s,a):c,q=np.cos(a),np.sin(a);return Loc(s.O,s.X,s.Y*c+s.Z*q,s.Z*c-s.Y*q)
def loc(F,u,o,z,rot=0.):return Loc(*frame(F,u,o,z,rot))
def here(x,y,ang=0.,z=None):z=float(Fz(x,y)) if z is None else z;return Loc((x,y,z),(cos(ang),sin(ang),0),(-sin(ang),cos(ang),0))
def cube(L,k,x0,x1,y0,y1,z0,z1,b=.0,f='xXyYzZ',mat=AT,front=None,uv=None):
    """모서리를 b만큼 깎은 상자. f: x X(좌우) y Y(뒤, 앞) z Z(아래, 위). front={'Y':그림 칸}"""
    lo,hi=np.array([x0,y0,z0]),np.array([x1,y1,z1]);V,N,U,T=[],[],[],[];c=uc(k);b=0 if b<=.004 and (hi-lo).min()<.05 else min(b,(hi-lo).min()*.45)
    def add(P,n,uv=None):i=len(V);V.extend(P);N.extend([n]*len(P));U.extend(uv if uv is not None else [c]*len(P));T.extend([[i,i+j,i+j+1] for j in range(1,len(P)-1)])
    for ax,(q,e) in enumerate((('x','X'),('y','Y'),('z','Z'))):
        a1,a2=[(1,2),(0,2),(0,1)][ax]
        for s,ch in((0,q),(1,e)):
            if ch not in f:continue
            P=[]
            for i,j in((0,0),(1,0),(1,1),(0,1)):p=np.zeros(3);p[ax]=(lo,hi)[s][ax];p[a1]=(lo[a1]+b,hi[a1]-b)[i];p[a2]=(lo[a2]+b,hi[a2]-b)[j];P.append(p)
            n=np.zeros(3);n[ax]=1 if s else -1;g=(front or {}).get(ch);w=None;FL='xY' if np.cross(L.X,L.Y)@L.Z>0 else 'Xy'
            if g:
                u0,v0,u1,v1=AY[g]
                w=[((u0+(u1-u0)*((1-i) if ch in FL else i)),v1+(v0-v1)*j) for i,j in((0,0),(1,0),(1,1),(0,1))]
            add(P,n,w)
    if b>0:
        for ax in range(3):                                                    # 모서리 열둘
            a1,a2=[(1,2),(0,2),(0,1)][ax]
            for s1 in(0,1):
                for s2 in(0,1):
                    P=[]
                    for e,(d1,d2) in((0,(0,b)),(1,(0,b)),(1,(b,0)),(0,(b,0))):p=np.zeros(3);p[ax]=(lo[ax]+b,hi[ax]-b)[e];p[a1]=(lo[a1]+d1,hi[a1]-d1)[s1];p[a2]=(lo[a2]+d2,hi[a2]-d2)[s2];P.append(p)
                    n=np.zeros(3);n[a1]=(2*s1-1)*.707;n[a2]=(2*s2-1)*.707;add(P,n)
        for s in np.ndindex(2,2,2):s=np.array(s);q=np.where(s,hi,lo);d=np.where(s,-b,b);add([q+d*np.array(m) for m in((0,1,1),(1,0,1),(1,1,0))],(2*s-1)*.577)
    mesh(mat,L.pt(V),L.vc(N),U,T)
def pic(F,k,u0,u1,z0,z1,o,mat=AT,tilt=0.,sub=1):
    """벽에 붙인 그림. tilt는 기운 각"""
    m,h=(u0+u1)/2,(z0+z1)/2;c,s=np.cos(tilt),np.sin(tilt);q=lambda u,z:F.p(m+(u-m)*c-(z-h)*s,o,h+(u-m)*s+(z-h)*c);P4(mat,[q(u0,z0),q(u1,z0),q(u1,z1),q(u0,z1)],None,uv=AY[k],sub=(max(1,sub),max(1,int(sub*(z1-z0)/(u1-u0)+.5))))
def pipe(P,r=.012,n=6,k='dgry',mat=AT):
    """부드러운 이음의 관. 법선은 앞뒤 방향의 평균"""
    P=np.asarray(P,float);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12;a=np.cross(t,np.where(np.abs(t[:,2:])<.95,[[0,0,1.]],[[1.,0,0]]));a/=np.linalg.norm(a,axis=1,keepdims=True)
    for i in range(1,len(a)):q=a[i-1]-t[i]*(a[i-1]@t[i]);a[i]=q/(np.linalg.norm(q)+1e-12)       # 비틀리지 않게 이어 감
    b=np.cross(t,a);q=np.arange(n)*2*np.pi/n;N=(a[:,None]*np.cos(q)[None,:,None]+b[:,None]*np.sin(q)[None,:,None]).reshape(-1,3);V=np.repeat(P,n,0)+N*r;T=[f for i in range(len(P)-1) for j in range(n) for A,C in[(i*n+j,i*n+(j+1)%n)] for f in([A,A+n,C+n],[A,C+n,C])];cpt(mat,V,N,T,k)
def bend(P,r=.05,m=3):
    """꺾인 관의 모서리를 둥글게"""
    P=[np.asarray(p,float) for p in P];O=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,v=a-b,c-b;lu,lv=np.linalg.norm(u),np.linalg.norm(v);q=min(r,lu*.45,lv*.45);s,e=b+u/lu*q,b+v/lv*q;O+=[(1-t)**2*s+2*t*(1-t)*b+t*t*e for t in np.linspace(0,1,m+1)]
    return O+[P[-1]]
def wire(a,b,sag=.2,r=.006,n=9,k='blk',s=4):a,b=np.asarray(a,float),np.asarray(b,float);P=[a+(b-a)*t-np.array([0,0,4*sag*t*(1-t)]) for t in np.linspace(0,1,n)];pipe(P,r,s,k);return P
def rev(L,prof,k='gry',n=14,mat=AT,cell=None,cells=(0,99),soft=.75,turn=0.):
    """돌려 깎은 모양. prof [(r,z)] 아래에서 위로. cell이면 cells 구간의 마디에 그림을 두름"""
    P=np.asarray(prof,float);d=np.diff(P,axis=0);nn=np.c_[d[:,1],-d[:,0]];nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12;q=np.linspace(0,2*np.pi,n+1)+turn;C=np.c_[np.cos(q),np.sin(q)];i0,i1=cells;i1=min(i1,len(P)-1);h=np.r_[0,np.cumsum(np.linalg.norm(d[i0:i1],axis=1))] if cell else None
    for i in range(len(d)):
        a=nn[i]+nn[i-1] if i and nn[i]@nn[i-1]>soft else nn[i];b=nn[i]+nn[i+1] if i+1<len(d) and nn[i]@nn[i+1]>soft else nn[i];a,b=a/np.linalg.norm(a),b/np.linalg.norm(b);V=np.r_[np.c_[C*P[i,0],np.full(n+1,P[i,1])],np.c_[C*P[i+1,0],np.full(n+1,P[i+1,1])]];N=np.r_[np.c_[C*a[0],np.full(n+1,a[1])],np.c_[C*b[0],np.full(n+1,b[1])]];T=[f for j in range(n) for f in([j,j+1,j+n+2],[j,j+n+2,j+n+1])]
        if P[i,0]<1e-4:T=T[1::2]
        elif P[i+1,0]<1e-4:T=T[0::2]
        if cell and i0<=i<i1:u0,v0,u1,v1=AY[cell];u0,u1=(u0,u1) if np.cross(L.X,L.Y)@L.Z>0 else (u1,u0);t=np.linspace(u0,u1,n+1);e=h/h[-1];U=np.r_[np.c_[t,np.full(n+1,v1+(v0-v1)*e[i-i0])],np.c_[t,np.full(n+1,v1+(v0-v1)*e[i-i0+1])]];mesh(mat,L.pt(V),L.vc(N),U,T)
        else:cpt(mat,L.pt(V),L.vc(N),T,k)
# ---------- 소품
def bottle(L,i=0,big=False,near=True):
    """술병. near=False는 선반에 늘어놓는 성긴 모양"""
    c=('btlb','btlg','btlc','sake')[i%4];s=1.32 if big else 1.;k=('yel','red','bra','lgry')[i%4];lb='lb%d'%(i*3%8)
    if near:rev(L,[(.034*s,0),(.036*s,.010),(.036*s,.15*s),(.030*s,.175*s),(.014*s,.205*s),(.013*s,.255*s)],c,10,GL);rev(L,[(.0368*s,.045*s),(.0368*s,.125*s)],'wht',10,AT,cell=lb,turn=i*1.3);rev(L,[(.0155*s,.248*s),(.0155*s,.268*s),(.001,.271*s)],k,8)
    else:rev(L,[(.036*s,0),(.036*s,.045*s)],c,5,GL);rev(L,[(.036*s,.045*s),(.036*s,.13*s)],'wht',5,AT,cell=lb,turn=i*1.3);rev(L,[(.036*s,.13*s),(.0145*s,.205*s)],c,5,GL);rev(L,[(.0145*s,.205*s),(.0145*s,.268*s)],k if big else c,4,GL)
def mug(L,full=True):
    rev(L,[(.038,0),(.040,.012),(.038,.10)],'yel' if full else 'btlc',10,GL);rev(L,[(.040,.098),(.041,.114),(.001,.128)],'wht',10);pipe(L.pt([(.038,0,.09),(.066,0,.085),(.070,0,.05),(.064,0,.026),(.039,0,.022)]),.006,5,'btlc',GL)
def dish(L,i=0,r=.075):
    rev(L,[(r*.58,0),(r*.97,.022),(r,.024)],('wht','navy','bmb','wht')[i%4],14);q=np.linspace(0,2*np.pi,15);u0,v0,u1,v1=AY['dish%d'%(i%4)];V=np.r_[np.c_[np.cos(q)*r*.95,np.sin(q)*r*.95,np.full(15,.021)],[[0,0,.012]]];mesh(AT,L.pt(V),np.tile(L.Z,(16,1)),np.c_[(u0+u1)/2+V[:,0]/r*(u1-u0)*.42,(v0+v1)/2+V[:,1]/r*(v1-v0)*.42],[[j,j+1,15] for j in range(14)])
def sticks(L):
    rev(L,[(.001,0),(.030,.001),(.032,.09),(.028,.091),(.027,.02)],'dbrn',12)
    for i in range(8):a=i*2.4;r=.006+.0024*i;x,y=r*np.cos(a),r*np.sin(a);pipe(L.pt([(x,y,.02),(x*1.8,y*1.8,.19+.01*(i%3))]),.0028,3,'lwood')
def sauce(L,i=0):rev(L,[(.001,0),(.024,.001),(.026,.02),(.022,.07),(.012,.088),(.014,.092),(.001,.10)],('tar','red','lyel')[i%3],10,GL);rev(L.at(.062,0,0),[(.001,0),(.02,.001),(.02,.05),(.001,.052)],'btlc',8,GL);rev(L.at(.062,0,.05),[(.021,0),(.021,.014),(.001,.016)],'red',8)
def tray(L):cube(L,'dbrn',-.12,.12,-.07,.07,0,.012,.004);sticks(L.at(-.07,0,.012));sauce(L.at(.01,.02,.012));cube(L,'wht',.02,.10,-.055,-.01,.012,.05,.006)
def skewer(L,i=0):
    pipe(L.pt([(0,-.10,0),(0,.085,0)]),.0016,4,'lwood')
    for j in range(4):cube(L,('meat','leek','meat','char')[(j+i)%4] if i%3 else 'meat',-.012,.012,.076-j*.03-.024,.076-j*.03,-.009,.010,0,f='xXyYZ')
def grill(L,w=.8):
    """숯불 화덕과 꼬치"""
    cube(L,'gry',0,w,-.14,.14,0,.17,.008,f='xXyYz');cube(L,'char',.012,w-.012,-.125,.125,.10,.125,f='Z');[cube(L.at(.03+j*.045,((j*7)%5-2)*.035,.12,j),('org','tar','red')[j%3],-.018,.018,-.012,.012,0,.018,0,f='xXyYZ',mat=LIT if j%3!=1 else AT) for j in range(int((w-.05)/.045))];[pipe(L.pt([(0,y,.178),(w,y,.178)]),.004,5,'stl') for y in(-.075,.07)];[skewer(L.at(.035+j*.036,.01+.006*(j%3),.190),j) for j in range(int((w-.06)/.036))]
def showcase(L,w=1.1):
    """계산대 위의 재료 진열장"""
    cube(L,'stl',0,w,-.13,.13,0,.05,.006);cube(L,'stl',0,w,-.13,.13,.25,.265,.005);[pipe(L.pt([(x,y,.05),(x,y,.25)]),.005,5,'chr') for x in(.006,w-.006) for y in(-.124,.124)];P4('kglasst',L.pt([(w,.128,.05),(0,.128,.05),(0,.128,.25),(w,.128,.25)]),None)
    for j in range(int((w-.06)/.17)):
        q=L.at(.10+j*.17,0,.052);cube(q,'chr',-.075,.075,-.115,.115,0,.02,.003,f='xXyYZ');[skewer(q.at(-.050+.032*e,0,.03),j+e) for e in range(4)] if j%3!=2 else [cube(q.at(-.04+.04*(e%3),-.05+.05*(e//3),.02,e),('grn','lem','meat')[(j+e)%3],-.018,.018,-.02,.02,0,.022,0,f='xXyYZ') for e in range(9)]
def stool(L,i=0,h=.47):
    k=('blu','red','teal','blu')[i%4];rev(L,[(.12,h-.014),(.155,h-.006),(.163,h+.012),(.160,h+.032),(.146,h+.043),(.001,h+.047)],k,14,GL if i%2 else AT);rev(L,[(.158,h-.004),(.167,h+.005),(.158,h+.014)],'chr',14,GL)
    for a in np.arange(4)*np.pi/2+.785:c,s=np.cos(a),np.sin(a);pipe(L.pt([(c*.11,s*.11,h-.012),(c*.135,s*.135,h*.55),(c*.165,s*.165,.004)]),.010,5,'stl',GL)
    q=np.linspace(0,2*np.pi,11);pipe(L.pt(np.c_[np.cos(q)*.142,np.sin(q)*.142,np.full(11,.17)]),.007,3,'stl',GL)
def crate(L,i=0,full=True):
    """맥주 상자: 옆은 그림 칸, 위는 칸막이와 병"""
    c='cr%d'%(i%5);k=('yel','red','blu','yel','grn')[i%5];cube(L,k,-.22,.22,-.165,.165,0,.30,.0,f='xXyYz',front=dict(x=c,X=c,y=c,Y=c));[cube(L,k,*q,.0 if e else .28,.018 if e else .312,.006) for e in(1,) for q in((-.228,.228,.150,.172),(-.228,.228,-.172,-.150),(-.228,-.206,-.15,.15),(.206,.228,-.15,.15))];[cube(L,k,sx*.224-.010,sx*.224+.010,sy*.168-.010,sy*.168+.010,0,.30,.004) for sx in(-1,1) for sy in(-1,1)];cube(L,'tar',-.206,.206,-.15,.15,.20,.205,f='Z')
    if full:
        for a in range(5):
            for b in range(4):
                if (a*5+b*3+i)%7:rev(L.at(-.164+a*.082,-.111+b*.074,.18),[(.028,.02),(.013,.06),(.013,.10),(.001,.102)],'btlb' if (a+b+i)%5 else 'btlg',5,GL)
def tubs(L,n=6,k='crm'):
    """겹쳐 쌓은 플라스틱 상자"""
    for j in range(n):z=j*.062;q=L.at(.012*((j*3)%3-1),.01*((j*5)%3-1),z,(j%3-1)*.02);cube(q,k,-.29,.29,-.20,.20,0,.075,.012 if j==0 else 0,f='xXyY');[cube(q,k,*e,.062,.082,0,f='xXyYZ') for e in((-.31,.31,.19,.215),(-.31,.31,-.215,-.19),(-.31,-.285,-.19,.19),(.285,.31,-.19,.19))]
    cube(L,k,-.28,.28,-.19,.19,(n-1)*.062+.01,(n-1)*.062+.016,f='Z')
def styro(L,w=.5,d=.34,h=.26):cube(L,'wht',-w/2,w/2,-d/2,d/2,0,h-.05,.012);cube(L,'lgry',-w/2-.012,w/2+.012,-d/2-.012,d/2+.012,h-.05,h,.014);cube(L,'tape',-.03,.03,-d/2-.0135,d/2+.0135,.0,h+.0015,f='yYZ')
def keg(L,i=0):rev(L,[(.17,0),(.185,.006),(.185,.03),(.176,.05),(.190,.12),(.190,.13),(.186,.15),(.186,.26),(.190,.28),(.190,.29),(.176,.36),(.185,.38),(.185,.42),(.176,.425),(.172,.38),(.10,.37),(.04,.375),(.04,.41),(.001,.412)],'chr',13,GL,cell='kegl',cells=(6,8))
def pail(L,i=0,bag=False):
    """뚜껑 있는 큰 플라스틱 쓰레기통"""
    k=('pail','pail2','pail','lgry')[i%4];rev(L,[(.215,0),(.220,.035),(.246,.20),(.253,.206),(.249,.226),(.268,.44),(.276,.446),(.271,.466),(.285,.60),(.306,.606),(.306,.632),(.300,.638)],k,15);[cube(L.at(sx*.287,0,.52),k,-.03,.03,-.06,.06,0,.05,.012) for sx in(-1,1)]
    if bag:rev(L,[(.300,.60),(.316,.63),(.306,.66),(.27,.655),(.20,.63),(.11,.645),(.001,.66)],'lgry',18)
    else:rev(L,[(.309,.626),(.316,.632),(.316,.652),(.300,.668),(.22,.690),(.215,.684),(.12,.700),(.001,.706)],'lid' if i%3 else k,15);cube(L,'lid' if i%3 else k,-.07,.07,-.016,.016,.70,.732,.012)
def lantern_y(L,c=0,r=.13,h=.36,lit=LAN,cord=.12,tas=False):
    """종이 등롱. 원점은 매다는 자리(등은 그 아래)"""
    q=L.at(0,0,-cord-h);t=np.linspace(0,1,7);R_=r*(1-np.abs(2*t-1)**(2.6 if h/r<3.2 else 4.5)*(.50 if h/r<3.2 else .42));rev(q,np.c_[R_,t*h],'yel',12,lit,cell='ln%d'%c,cells=(0,99),soft=.2,turn=.785);[rev(q.at(0,0,z),[(R_[0]*1.05,0),(R_[0]*1.05,.026)],'blk',12) for z in(-.018,h-.008)];rev(q,[(.001,-.018),(R_[0]*1.05,-.018)],'blk',12);rev(q,[(R_[0]*1.05,h+.018),(.001,h+.018)],'blk',12);pipe(L.pt([(0,0,-cord),(0,0,0)]),.004,4,'blk')
    if tas:pipe(q.pt([(0,0,-.018),(0,0,-.08)]),.004,4,'red');rev(q.at(0,0,-.18),[(.016,0),(.012,.08),(.004,.10)],'red',7)
def acunit(L,w=.78,h=.56,d=.28,feet=True):
    """실외기: 앞은 그림 칸, 팬 테두리는 모양으로. 원점은 뒤 아래 가운데"""
    cube(L,'bei',-w/2,w/2,0,d,.05 if feet else 0,h,.012,front=dict(Y='ac',X='acs',x='acs'));z0=.05 if feet else 0;c=np.array([w*(.5-110/300)*(1. if np.cross(L.X,L.Y)@L.Z>0 else -1.),d+.004,z0+(h-z0)*.5]);R_=(h-z0)*.43;q=np.linspace(0,2*np.pi,15)
    pipe(L.pt(np.c_[c[0]+np.cos(q)*R_,np.full(15,c[1]),c[2]+np.sin(q)*R_]),.011,4,'crm')
    for s in(.5,) if feet else ():pipe(L.pt(np.c_[c[0]+np.cos(q)*R_*s,np.full(15,c[1]+.006),c[2]+np.sin(q)*R_*s]),.0035,3,'lgry')
    [pipe(L.pt([(c[0]+np.cos(a)*.03,c[1]+.009,c[2]+np.sin(a)*.03),(c[0]+np.cos(a)*R_,c[1]+.002,c[2]+np.sin(a)*R_)]),.003,3,'lgry') for a in np.arange(0,6.28,.785 if feet else 1.571)]
    if feet:[cube(L,'gry',x-.03,x+.03,.02,d-.0,0,.05,.004) for x in(-w*.32,w*.32)]
def bracket(L,w=.8,d=.34):
    """벽에 단 실외기 받침"""
    for x in(-w*.34,w*.34):cube(L,'rust',x-.018,x+.018,0,d,-.035,0,f='xXYzZ');pipe(L.pt([(x,.01,-.28),(x,d-.03,-.03)]),.011,6,'rust');cube(L,'rust',x-.018,x+.018,0,.03,-.32,0,f='xXYz')
def meter(L):cube(L,'dgry',-.075,.075,0,.10,0,.20,.010,front=dict(Y='mtr'));cube(L,'lgry',-.02,.02,.10,.106,.02,.035,.002)
def louver(L,w=.30,h=.24):
    cube(L,'bei',-w/2,w/2,0,.03,0,h,.006,front=dict(Y='louv'));[P4(AT,L.pt([(w*.44,.032,z+.018),(-w*.44,.032,z+.018),(-w*.44,.052,z),(w*.44,.052,z)][::-1]),None,uv=(*uc('con'),*uc('con'))) for z in np.linspace(.03,h-.05,6)]
def duct(L,h=1.2,s=.22):
    """주방 배기: 벽에서 나와 위로 꺾인 네모 관과 갓. 녹슬고 기름때"""
    cube(L,'gry',-s/2,s/2,0,s*1.1,0,s,.008,front=dict(Y='hood',X='hood',x='hood'));cube(L,'gry',-s/2,s/2,s*.1,s*1.1,s,h,.008,front=dict(Y='hood',X='hood',x='hood'));[cube(L,'rust',-s/2-.012,s/2+.012,s*.1-.01,s*1.1+.012,z,z+.025,.003) for z in np.arange(s,h,.42)];cube(L,'gry',-s*.75,s*.75,-.0,s*1.4,h+.05,h+.09,.006);[cube(L,'gry',x-.008,x+.008,s*.5,s*.6,h,h+.05) for x in(-s*.4,s*.4)];pipe(L.pt([(s*.3,s*1.11,s*.9),(s*.31,s*1.115,-.35)]),.004,4,'tar')
def gooseneck(L,r=.5):
    """간판을 비추는 갓등"""
    pipe(L.pt([(0,0,0),(0,r*.35,.16),(0,r*.8,.17),(0,r,.05)]),.009,6,'blk');rev(L.at(0,r,-.04),[(.075,0),(.070,.02),(.030,.075),(.018,.10),(.001,.10)],'blk',14);rev(L.at(0,r,-.04),[(.001,.004),(.050,.006)],'lyel',12,LIT)
def spot(L):cube(L,'lgry',-.015,.015,0,.16,-.01,.01,.002);q=L.at(0,.17,0).tip(-.7);rev(q,[(.03,-.10),(.034,-.09),(.028,.05),(.001,.055)],'lgry',12);rev(q,[(.001,-.092),(.028,-.092)],'lyel',10,LIT)
def leafs(P,k,s,seed,m=1):
    """잎 조각들. P 자리들, k 색 이름들, s 크기"""
    g=np.random.default_rng(seed);P=np.asarray(P,float);n=len(P);d=g.normal(0,1,(n,3));d[:,2]-=.9;d/=np.linalg.norm(d,axis=1,keepdims=True);e=np.cross(d,g.normal(0,1,(n,3)));e/=np.linalg.norm(e,axis=1,keepdims=True);w=s*g.uniform(.7,1.25,n)[:,None];N=np.cross(e,d);V=np.stack([P,P+d*w*.55+e*w*.30,P+d*w,P+d*w*.55-e*w*.30],1).reshape(-1,3);U=np.repeat(np.array([uc(q) for q in k])[g.integers(len(k),size=n)],4,0);T=np.array([[0,1,2],[0,2,3]])[None]+np.arange(n)[:,None,None]*4
    for q in(1,-1):mesh(AT,V+np.repeat(N*q*.0004,4,0),np.repeat(N*q,4,0),U,T.reshape(-1,3))
def maple(P,k,s,seed):
    """갈래진 단풍잎(장식)"""
    g=np.random.default_rng(seed);a_=np.array([0,24,46,72,100,135]);q=np.radians(np.r_[a_,180,360-a_[::-1]]);r=np.r_[1.,.40,.92,.34,.66,.24];r=np.r_[r,.16,r[::-1]];V,N,U,T=[],[],[],[]
    for p in np.asarray(P,float):
        n=g.normal(0,1,3);n/=np.linalg.norm(n);a=np.cross(n,g.normal(0,1,3));a/=np.linalg.norm(a);b=np.cross(n,a);w=s*g.uniform(.7,1.2);C=p+(a[None]*np.cos(q)[:,None]+b[None]*np.sin(q)[:,None])*r[:,None]*w;c=uc(k[g.integers(len(k))])
        for sg in(1,-1):i=len(V);V+=[*(C+n*sg*.0004),p+n*sg*.004];N+=[n*sg]*14;U+=[c]*14;T+=[[i+j,i+j+1,i+13] for j in range(12)]
    mesh(AT,V,N,U,T)
def noren(F,c,u0,u1,z1,h=.42,o=.0,n=4,seed=0):
    """갈라진 천 가리개와 대나무 장대"""
    g=np.random.default_rng(seed);w=(u1-u0)/n;a0,b0,a1,b1=AY['nr%d'%c];pipe([F.p(u0-.06,o,z1+.012),F.p(u1+.06,o,z1+.012)],.012,8,'bmb')
    for i in range(n):
        x,y=np.meshgrid(np.linspace(0,1,6),np.linspace(0,1,5));ph=g.uniform(0,6.28);sw=g.uniform(-.05,.05);d=.016*np.sin(x*9+ph)*(.3+y)+sw*y*y;U0=u0+w*(i+.012+.976*x)+.01*np.sin(ph)*y;Z=z1-h*y*(1+.01*np.sin(x*7+ph));V=np.stack([F.a[0]+F.d[0]*U0+F.n[0]*(o+d),F.a[1]+F.d[1]*U0+F.n[1]*(o+d),Z],-1).reshape(-1,3);dx=.016*9*np.cos(x*9+ph)*(.3+y)/w;N=np.stack([F.n[0]-F.d[0]*dx,F.n[1]-F.d[1]*dx,np.zeros_like(x)],-1).reshape(-1,3);N/=np.linalg.norm(N,axis=1,keepdims=True);UV=np.stack([a0+(a1-a0)*(i+.01+.98*x)/n,b0+(b1-b0)*y],-1).reshape(-1,2);T=[f for r in range(4) for q in range(5) for k in[r*6+q] for f in([k,k+1,k+7],[k,k+7,k+6])]
        mesh(AT,V,N,UV,T);mesh(AT,V-np.r_[F.n,0]*.002,-N,UV,T)
def strips(F,u0,u1,z,o,seed=0,h=.40):
    """벽에 나란히 붙인 차림표 종이"""
    g=np.random.default_rng(seed);u=u0;w=h*AR('st0')
    while u+w<u1:pic(F,'st%d'%g.integers(28),u,u+w,z-h+g.uniform(-.012,.012),z+g.uniform(-.004,.004),o+.002*g.random(),tilt=g.normal(0,.014),sub=0);u+=w+g.uniform(.008,.03)
SLAT=24                                                                      # shutter.png 한 장에 든 마디 수
def slats(F,u0,u1,z0,z1,o,mat='zoy_shut',col=None,p=.075):
    """셔터의 골: 얇은 마디마다 볼록하게"""
    n=max(1,int(round((z1-z0)/p)));E=[(0,0),(.5,.017),(1,0)];m=3;U=[u0,u0+.14,u1-.14,u1];V,N,W,T=[],[],[],[];Q=[(z0+(z1-z0)*(i+a)/n,o+b,a,i+a) for i in range(n) for a,b in E[:-1]]+[(z1,o,1.,n)]
    for z,oo,a,v in Q:
        nz=(a-.5)*.8
        for u in U:V.append(F.p(u,oo,z));N.append(np.r_[F.n,nz]/np.hypot(1,nz));W.append(((u+shift(F)*1.7)/3.75,(int(shift(F)*9)-v)/50))
    T=[f for r in range(len(Q)-1) for c in range(m) for k in[r*(m+1)+c] for f in([k,k+1,k+m+2],[k,k+m+2,k+m+1])];mesh(mat,V,N,np.tile(uc(col),(len(V),1)) if col else np.array(W),T)
def corr(P,Q,over,k='zoy_tin',amp=.012,wl=.08,uvm=3.2):
    """골함석 차양: 벽 쪽 모서리 P-Q에서 over(바깥으로, 아래로)만큼 내려온 판. 올려다보이는 아랫면만 물결, 윗면은 평평하게"""
    P,Q=np.asarray(P,float),np.asarray(Q,float);L=np.linalg.norm(Q-P);d=(Q-P)/L;m=max(4,int(L/wl*5));t=np.linspace(0,1,m+1);e=np.asarray(over,float);n=np.cross(d,e);n/=np.linalg.norm(n);n=n if n[2]>0 else -n;ph=t*L/wl*2*np.pi;w=amp*np.sin(ph)[:,None]*n;R0=P+(Q-P)*t[:,None]+w;l=np.linalg.norm(e);V=np.r_[R0,R0+e*.5,R0+e];dn=-amp*2*np.pi/wl*np.cos(ph)[:,None]*d+n;dn/=np.linalg.norm(dn,axis=1,keepdims=True);U=np.r_[[np.c_[t*L/uvm,np.full(m+1,-q*l/uvm)] for q in(0,.5,1)]].reshape(-1,2);T=[f for r in(0,1) for j in range(m) for a in[r*(m+1)+j] for f in([a,a+1,a+m+2],[a,a+m+2,a+m+1])]
    mesh(k,V-n*.0015,-np.r_[dn,dn,dn],U,T);P4(k,[P+e+n*amp,Q+e+n*amp,Q+n*amp,P+n*amp] if np.cross(Q-P,-e)@n>0 else [Q+e+n*amp,P+e+n*amp,P+n*amp,Q+n*amp],None,(uvm,uvm))
def awn(F,u0,u1,z,d,k,seed=0,drop=.20):
    """천 차양: 살과 늘어진 천, 물결 자락"""
    n=max(3,int((u1-u0)/.34));m=n*3;t=np.linspace(0,1,m+1);sg=.022*(1-np.cos(t*n*2*np.pi))/2;V,N,T=[],[],[];S_y=np.array([0,.35,.7,1.])
    for s in S_y:
        for q,g in zip(t,sg):V.append(F.p(u0+(u1-u0)*q,.02+d*s,z-d*.48*s-g*np.sin(s*np.pi)*1.2));N.append(np.r_[F.n*.43,.9])
    w=m+1;T=[f for r in range(3) for j in range(m) for a in[r*w+j] for f in([a,a+1,a+w+1],[a,a+w+1,a+w])];N=np.array(N)/np.linalg.norm(N[0]);V=np.array(V);cpt(AT,V,N,T,k);cpt(AT,V-N*.002,-N,T,k);zb=z-d*.48
    q=np.linspace(0,1,n*6+1);b=np.abs(np.sin(q*n*np.pi*1.5))*.045;E0=np.array([F.p(u0+(u1-u0)*x,.02+d,zb) for x in q]);E1_=E0-np.c_[np.zeros((len(q),2)),drop-.045+b];G=np.r_[E0,E1_];w=len(q);T=[f for j in range(w-1) for f in([j,j+1,j+w+1],[j,j+w+1,j+w])];nn=np.r_[F.n,0];cpt(AT,G,np.tile(nn,(2*w,1)),T,k);cpt(AT,G-nn*.002,np.tile(-nn,(2*w,1)),T,k)
    for u in(u0,u1):pipe([F.p(u,.02,z-.01),F.p(u,.02+d,zb-.008)],.010,6,'stl');pipe([F.p(u,.02,z-d*.6),F.p(u,.02+d,zb-.01)],.008,6,'stl')
    pipe([F.p(u0,.02+d,zb-.008),F.p(u1,.02+d,zb-.008)],.010,6,'stl')
def board(F,k,u0,u1,z0,z1,o0,o1,edge='dbrn',lit=False,b=.012):
    """두께와 테두리가 있는 간판"""
    L=loc(F,(u0+u1)/2,o0,z0);w,h,t=(u1-u0)/2,z1-z0,o1-o0;cube(L,edge,-w,w,0,t,0,h,b);pic(F,k,u0+b*1.4,u1-b*1.4,z0+b*1.4,z1-b*1.4,o1+.002,LIT if lit else AT,sub=2)
def vsign(F,u,z,k,w=.42,h=1.5,o=.12,lit=True):
    """벽에서 튀어나온 세로 간판"""
    L=loc(F,u,0,z);cube(L,'lgry',-.07,.07,o,o+w,0,h,.012)
    for s in(1,-1):
        a,b=F.p(u+.0715*s,o+.02,0)[:2],F.p(u+.0715*s,o+w-.02,0)[:2];G=Face(a,b) if s<0 else Face(b,a)
        if G.n@(F.d*s)<0:G=Face(G.b,G.a)
        pic(G,k,0,G.L,z+.02,z+h-.02,0.,LIT if lit else AT,sub=2)
    for q in(h*.16,h*.84):cube(L,'dgry',-.02,.02,0,o,q-.02,q+.02,.003)
def window(F,u,z,w,h,seed=0,o=0.,far=False):
    """위층의 알루미늄 창: 틀, 미닫이 두 짝, 물받이, 때로 창살이나 커튼"""
    g=np.random.default_rng(seed);L=loc(F,u,o,z);k=('stl','dbrn','lgry','stl')[seed%4];cube(L,k,-w/2-.04,w/2+.04,-.0,.035,-.04,0,f='xXYZz');cube(L,k,-w/2-.04,w/2+.04,0,.045,h,h+.04,f='xXYZz');[cube(L,k,s*(w/2+.02)-.02,s*(w/2+.02)+.02,0,.035,0,h,f='xXY') for s in(-1,1)];F.q('zg_win',u-w/2,u+w/2,z,z+h,o+.006)
    r=g.random()
    if r<.42:P4(AT,L.pt([(w/2*(1 if seed%2 else -.05),.009,0),(-w/2*(-.05 if seed%2 else 1),.009,0),(-w/2*(-.05 if seed%2 else 1),.009,h),(w/2*(1 if seed%2 else -.05),.009,h)]),None,uv=(*uc(('crm','bei','sky','wht')[seed%4]),)*2)
    if far:[cube(L,k,x-.03,x+.03,.006,.03,0,h,f='xXY') for x in(-w/2+.03,0,w/2-.03)]
    for a,b,oo in ((-w/2,.02,.022),(-.02,w/2,.012)) if not far else ():[cube(L,k,x0,x1,oo-.008,oo+.010,z0,z1,f='xXYZ') for x0,x1,z0,z1 in((a,a+.03,0,h),(b-.03,b,0,h),(a,b,0,.035),(a,b,h-.03,h))]
    if r>.62:
        [cube(L,'gry',-w/2-.05,w/2+.05,0.2,.215,q,q+.02,f='yYZz') for q in(-.02,h*.42)];[cube(L,'gry',x-.006,x+.006,.202,.213,-.02,h*.42,f='xXY') for x in np.arange(-w/2,w/2+.01,.11)];[cube(L,'gry',s*(w/2+.045)-.008,s*(w/2+.045)+.008,0,.21,q,q+.02) for s in(-1,1) for q in(-.02,h*.42)]
def wallpipes(F,u,z0,z1,seed=0):
    g=np.random.default_rng(seed);x=u
    for i in range(int(g.integers(1,3))):r=(.028,.014,.019,.036)[int(g.integers(4))];k=('con','gry','dgry','brn')[int(g.integers(4))];j=g.uniform(-.12,.12);m=z0+(z1-z0)*g.uniform(.35,.7);pipe(bend([F.p(x,r+.012,z0),F.p(x,r+.012,m),F.p(x+j,r+.012,m+.12),F.p(x+j,r+.012,z1)],.05,2),r,5 if r<.03 else 7,k);[cube(loc(F,x+(j if q>m else 0),0,q),'gry',-r-.012,r+.012,0,2*r+.016,-.012,.012,f='xXYZz') for q in np.arange(z0+.4,z1,2.2)];x+=r*2+.05
def can18(L,i=0):
    """네모난 기름 깡통"""
    k=('blu','lgry','red','bra')[i%4];cube(L,k,-.118,.118,-.118,.118,0,.35,.010);cube(L,'stl',-.121,.121,-.121,.121,.342,.352,.004);cube(L,'stl',-.121,.121,-.121,.121,0,.008,.004);cube(L,('wht','yel','wht','red')[i%4],-.10,.10,-.1195,.1195,.09,.25,0,f='yY');rev(L.at(.07,.07,.352),[(.024,0),(.024,.018),(.001,.02)],'stl',10)
