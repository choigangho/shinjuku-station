"""소품. 모두 자기 좌표계(x 오른쪽, y 안쪽, z 위, 앞면은 -y)에서 만들고 Fr로 놓는다."""
import numpy as np
from tex import SIGN
from tex2 import A2
class Fr:
    def __init__(s,B,o,front,z=0.):
        """o: 앞면 아래 가운데(2D), front: 앞면이 보는 방향(2D)"""
        s.B=B;f=np.array(front,float);f/=np.hypot(*f);s.o=np.array([*o,z],float);s.ey=np.array([*(-f),0.]);s.ex=np.array([s.ey[1],-s.ey[0],0.]);s.ez=np.array([0,0,1.]);s.R=np.stack([s.ex,s.ey,s.ez],1)
    def p(s,v):return s.o+s.R@np.asarray(v,float)
    def d(s,v):return s.R@np.asarray(v,float)
    def quad(s,mat,o,du,dv,uv=None,res=None,uvm=1.,sub=None,collide=False):s.B.quad(mat,s.p(o),s.d(du),s.d(dv),res,uvm,uv,collide,sub)
    def box(s,mat,x0,x1,y0,y1,z0,z1,faces='xXyYZ',uv=None,mats={},uvm=1.,res=None,collide=False):
        """uv는 앞면(y)에만"""
        X,Y,Z=x1-x0,y1-y0,z1-z0
        F={'y':((x0,y0,z0),(X,0,0),(0,0,Z)),'Y':((x1,y1,z0),(-X,0,0),(0,0,Z)),'x':((x0,y1,z0),(0,-Y,0),(0,0,Z)),'X':((x1,y0,z0),(0,Y,0),(0,0,Z)),'Z':((x0,y0,z1),(X,0,0),(0,Y,0)),'z':((x0,y1,z0),(X,0,0),(0,-Y,0))}
        for k in faces:s.quad(mats.get(k,mat),*F[k],uv=uv if k=='y' else None,res=res,uvm=uvm)
        if collide:
            for k in 'xXyY':
                o,a,b=(np.array(q,float) for q in F[k]);P=[s.p(o),s.p(o+a),s.p(o+a+b),s.p(o+b)];s.B.col.append(np.array([[P[0],P[1],P[2]],[P[0],P[2],P[3]]]))
            for a,b in(((x0,y0),(x1,y1)),((x0,y1),(x1,y0))):P=[s.p((*a,z0)),s.p((*b,z0)),s.p((*b,z1)),s.p((*a,z1))];s.B.col.append(np.array([[P[0],P[1],P[2]],[P[0],P[2],P[3]]]))
    def tube(s,mat,path,r,seg=10):s.B.tube(mat,[s.p(q) for q in path],r,seg)
    def lathe(s,mat,x,y,prof,seg=16,uv=None):
        c=s.p((x,y,0));s.B.lathe(mat,c[0],c[1],[(r,z+s.o[2]) for r,z in prof],seg,uv=uv)
    def prism(s,mat,poly,x0,x1,mats=None,smooth=False):
        """(y,z) 단면을 x로 밀기. poly는 반시계(x+에서 봐서)"""
        P=np.array(poly,float);n=len(P)
        for i in range(n):
            a,b=P[i],P[(i+1)%n];m=mats[i] if mats else mat
            if m:s.quad(m,(x1,a[0],a[1]),(x0-x1,0,0),(0,b[0]-a[0],b[1]-a[1]))
        for x,sg in((x0,-1),(x1,1)):
            V=np.array([s.p((x,*q)) for q in P]);N=np.tile(s.d((sg,0,0)),(n,1))
            import mapbox_earcut as e
            f=e.triangulate_float64(P,np.array([n],'u4')).reshape(-1,3).astype(int);s.B.addfix(mat,V,N,P,f)
rg=np.random.default_rng(11)
def cell(n=1):
    i,j=rg.integers(16),rg.integers(16);e=.0015;return(i/16+e,j/16+e,(i+1)/16-e,(j+1)/16-e)
def lockers(B,o,front,cols,z=0.,big=False):
    """코인로커: 문마다 틈, 손잡이, 열쇠, 번호판. 한 칸 0.36 x 0.32(큰 칸 0.62)"""
    F=Fr(B,o,front,z);w=.36;W=cols*w;D=.62;F.box('locker',-W/2,W/2,.022,D,0,2.0,res=.12,collide=True);F.box('blackm',-W/2,W/2,.01,.03,0,.08,'y')
    F.box('at2',-W/2,W/2,.0,.025,1.80,2.0,'yZz',uv=A2['lockh'] if W<2.2 else None,mats={'y':'locker'} if W>=2.2 else {})
    if W>=2.2:F.quad('at2',(-.8,-.002,1.81),(1.6,0,0),(0,0,.17),uv=A2['lockh'])
    n=0
    for c in range(cols):
        hs=[.62,.36,.36,.36] if c%3 else [.86,.84]
        zz=.085;x=-W/2+c*w
        for h in hs:
            g=.006;F.box('lockdoor',x+g,x+w-g,.004,.024,zz+g,zz+h-g,'xXyZz')
            hx=x+w-.055;k=zz+h*.5
            used=rg.random()<.45
            F.box('steel',hx-.022,hx+.022,-.006,.004,k-.055,k+.055,'xXyZz')
            F.lathe if 0 else None
            F.box('orange' if not used else 'blackm',hx-.009,hx+.009,-.022,-.006,k-.02,k+.012,'xXyZz')
            if not used:F.box('orange',hx-.013,hx+.013,-.018,-.013,k-.06,k-.018,'xXyZz')
            F.box('blackm',x+.03,x+.085,.001,.004,zz+h-.055,zz+h-.03,'y');n+=1;zz+=h
    return n
def vending(B,o,front,k='vend'):
    F=Fr(B,o,front);m='redm' if k=='vend' else 'plastic';F.box(m,-.5,.5,.02,.74,.06,1.83,res=.12,collide=True);F.box('blackm',-.47,.47,.05,.7,0,.06,'xXy')
    u=A2[k];F.box(m,-.5,.5,0,.02,.06,1.83,'xXZz');h=1.77
    f=lambda a,b,c,d:(u[0]+(u[2]-u[0])*a,u[1]+(u[3]-u[1])*b,u[0]+(u[2]-u[0])*c,u[1]+(u[3]-u[1])*d)
    z=lambda t:.06+h*(1-t)
    F.quad('at2lit',(-.44,-.002,z(.585)),(.88,0,0),(0,0,h*.545),uv=f(.06,.04,.94,.585),sub=(4,4));F.quad('at2',(-.5,-.001,z(1)),(1,0,0),(0,0,h*.41),uv=f(0,.59,1,1),sub=(3,2));F.quad(m,(-.5,-.001,z(.59)),(1,0,0),(0,0,h*.59))
    F.box('steel',-.47,-.44,-.018,0,z(.585),z(.04),'xXyZz');F.box('steel',.44,.47,-.018,0,z(.585),z(.04),'xXyZz');F.box('steel',-.47,.47,-.018,0,z(.04),z(.04)+.03,'xXyZz');F.box('steel',-.47,.47,-.018,0,z(.585)-.03,z(.585),'xXyZz')
    F.box('blackm',-.4,.4,-.03,0,.22,.42,'xXyZz');F.box('steel',-.42,.42,-.035,-.0,.42,.44,'xXyZz')
def bottle(F,x,y,z,s=1.):
    c=cell();r=.031*s;F.lathe('goods',x,y,[(r,z),(r,z+.15*s)],8,uv=c);F.lathe('bottle' if rg.random()<.6 else 'plastic',x,y,[(r,z+.15*s),(.012*s,z+.195*s),(.012*s,z+.215*s),(.001,z+.215*s)],8)
def shelf(B,o,front,W=1.8,H=1.75,D=.42,levels=5,z=0.,back=True,bottles=(4,),col=True):
    """상품 진열대. 상자·봉지·병을 칸마다 채운다"""
    F=Fr(B,o,front,z)
    for x in(-W/2,W/2-.025):F.box('plastic',x,x+.025,0,D,0,H)
    if back:F.quad('plastic',(-W/2,D-.005,0),(W,0,0),(0,0,H),res=.12)
    if col:B.col and F.box('plastic',-W/2,W/2,D-.004,D,0,.01,'Y',collide=False);F0=F;P=[F.p((-W/2,0,0)),F.p((W/2,0,0)),F.p((W/2,0,H)),F.p((-W/2,0,H))];B.col.append(np.array([[P[0],P[1],P[2]],[P[0],P[2],P[3]]]))
    lh=(H-.12)/levels
    for l in range(levels):
        z0=.10+l*lh;F.box('plastic',-W/2+.025,W/2-.025,.0,D,z0-.022,z0,'yZz');F.quad('pricetag',(-W/2+.03,-.002,z0-.024),(W-.06,0,0),(0,0,.026));x=-W/2+.05
        if l in bottles:
            while x<W/2-.07:
                for r in range(3):bottle(F,x+.03,.06+r*.09,z0,min(1.15,(lh-.03)/.215))
                x+=.078
            continue
        while x<W/2-.12:
            w=rg.uniform(.09,.19);h=min(lh-.05,rg.uniform(.10,.27));d=rg.uniform(.07,.13);c=cell()
            if x+w>W/2-.03:break
            for r in range(2 if rg.random()<.8 else 1):
                j=rg.uniform(-.006,.006);F.box('goods',x+j,x+w-.008+j,.02+r*(d+.012),.02+r*(d+.012)+d,z0,z0+h,'xXyZ',uv=c)
                if rg.random()<.35 and h*2<lh-.03:F.box('goods',x+j,x+w-.008+j,.02+r*(d+.012),.02+r*(d+.012)+d,z0+h,z0+2*h,'xXyZ',uv=c)
            x+=w
def wagon(B,o,front,W=1.1):
    """바퀴 달린 특가 매대"""
    F=Fr(B,o,front);D=.65
    for x in(-W/2+.05,W/2-.05):
        for y in(.05,D-.05):F.tube('steel',[(x,y,.07),(x,y,.80)],.014,8);F.lathe('blackm',x,y,[(.0,.0),(.03,.012),(.03,.05),(.0,.07)],8)
    F.box('plastic',-W/2,W/2,0,D,.55,.58,'xXyYZz')
    for a in((-W/2,W/2,0,.02),(-W/2,W/2,D-.02,D),(-W/2,-W/2+.02,0,D),(W/2-.02,W/2,0,D)):F.box('redm',*a,.55,.80)
    for i in range(int(W/.115)-1):
        for j in range(4):
            for k in range(rg.integers(1,3)):
                x=-W/2+.05+i*.115;y=.05+j*.14;F.box('goods',x,x+.1,y,y+.125,.58+k*.14,.58+(k+1)*.14-.005,'xXyYZ',uv=cell())
    F.tube('steel',[(0,D-.02,.8),(0,D-.02,1.35)],.008,8);F.quad('at2',(-.22,D-.03,1.2),(.44,0,0),(0,0,.44),uv=A2['kiosk'],sub=(2,2));F.quad('white',(.22,D-.02,1.2),(-.44,0,0),(0,0,.44))
    F.box('steel',-W/2,W/2,0,D,0,.9,'',collide=True)
def info(B,o,front):
    """사진의 회색 안내대: 스테인리스 몸통에 기울어진 윗판"""
    F=Fr(B,o,front);F.prism('steel',[(0,.0),(.42,0),(.42,1.06),(0,.94)],-.34,.34,mats=None);F.box('steel',-.36,.36,-.02,.44,0,.05);F.quad('at2',(-.33,.012,.955),(.66,0,0),(0,.39,.112),uv=A2['map2'],sub=(3,3));F.quad('at2',(-.11,-.003,.42),(.22,0,0),(0,0,.22),uv=A2['info'])
    F.box('steel',-.34,.34,0,.42,0,1.,'',collide=True)
def bins(B,o,front,n=3):
    F=Fr(B,o,front)
    for i in range(n):
        x=(i-(n-1)/2)*.46;F.box('steel',x-.22,x+.22,0,.45,.03,.98,collide=True);F.box('blackm',x-.2,x+.2,.02,.43,0,.03,'xXy');F.lathe if 0 else None
        F.box(['bluem','redm','green'][i%3],x-.2,x+.2,-.004,0,.78,.93,'y');F.box('blackm',x-.12,x+.12,-.006,0,.60,.72,'y')
def frame(B,o,front,w,h,z,uv,lit=False,at='at2'):
    F=Fr(B,o,front,z);t=.045
    F.quad(at+('lit' if lit else ''),(-w/2,-.031,0),(w,0,0),(0,0,h),uv=uv,sub=(max(1,int(w/.4)),max(1,int(h/.4))))
    for a in((-w/2-t,w/2+t,-t,0),(-w/2-t,w/2+t,h,h+t),(-w/2-t,-w/2,0,h),(w/2,w/2+t,0,h)):F.box('steel',a[0],a[1],-.035,0,a[2],a[3],'xXyZz')
def extinguisher(B,o,front):
    F=Fr(B,o,front);F.lathe('redm',0,.11,[(.0,.03),(.075,.03),(.078,.06),(.078,.42),(.06,.48),(.025,.50),(.025,.53)],20);F.box('blackm',-.012,.06,.09,.13,.53,.58);F.tube('blackm',[(.02,.05,.52),(.1,.03,.45),(.1,.03,.2)],.009,8);F.box('redm',-.14,.14,0,.22,0,.03,'xXyYZ')
def cone(B,x,y):
    F=Fr(B,(x,y),(0,-1));F.box('redm',-.18,.18,-.18,.18,0,.03,'xXyYZ');F.lathe('redm',0,0,[(.13,.03),(.095,.28)],20);F.lathe('white',0,0,[(.095,.28),(.07,.45)],20);F.lathe('redm',0,0,[(.07,.45),(.028,.70),(.001,.70)],20)
def bollard(B,x,y):B.lathe('steel',x,y,[(.13,0),(.13,.04),(.11,.05),(.11,.72),(.10,.79),(.07,.84),(.001,.86)],28)
def car(B,o,front,paint='caryellow',taxi=True):
    """세단. 단면을 밀고 유리·바퀴·등을 붙인 단순 모형. x가 길이방향이 되도록 옆면이 앞"""
    F=Fr(B,o,front);L=4.6;w=1.7
    # 옆에서 본 단면을 폭 방향으로 밀기: Fr의 prism은 (y,z)이므로 90도 돌린 틀 사용
    G=Fr(B,F.p((0,w/2,0))[:2],F.ex[:2]);y=lambda t:t-L/2
    body=[(y(.05),.30),(y(L-.05),.30),(y(L),.62),(y(L-.05),.86),(y(L-1.05),.93),(y(1.15),.95),(y(.1),.84),(y(0),.55)]
    G.prism(paint,body,-w/2,w/2)
    cab=[(y(1.15),.94),(y(L-1.05),.92),(y(L-1.75),1.44),(y(1.75),1.46)]
    G.prism('carglass',cab,-w/2+.09,w/2-.09,mats=['',"carglass",paint,"carglass"])
    G.box(paint,-w/2+.1,w/2-.1,y(1.72),y(L-1.72),1.44,1.48)
    for s in(-1,1):
        for t in(2.35,):G.box(paint,s*(w/2-.07)-.02,s*(w/2-.07)+.02,y(t)-.05,y(t)+.05,.94,1.45,'xXyY')
        for t in(.85,L-.9):
            c=G.p((s*(w/2-.10),y(t),.32));a=np.linspace(0,2*np.pi,25);ax=G.ex*s
            for r,mm,dd in((.32,'tire',.105),(.19,'steel',.112)):
                V=[c+ax*dd+r*(np.cos(q)*G.ey+np.sin(q)*G.ez) for q in a[:-1]]+[c+ax*dd];B.addfix(mm,V,np.tile(ax,(25,1)),np.zeros((25,2)),[[i,(i+1)%24,24] for i in range(24)])
        G.box('lampw',s*.62-.17,s*.62+.17,y(-.012),y(.05),.60,.74,'xXyZz');G.box('lampr',s*.64-.15,s*.64+.15,y(L-.06),y(L)+.012,.62,.78,'xXYZz')
    if taxi:G.box('at2lit',-.2,.2,y(1.95),y(2.1),1.48,1.62,'xXyYZ',uv=A2['taxi'])
    G.quad('at2',(-.17,y(.0)-.012,.42),(.34,0,0),(0,0,.13),uv=A2['plate']);F.box('steel',-L/2,L/2,0,w,0,1.4,'',collide=True)
def screenbox(B,x,y,front,s=.62,h=2.75):
    """유리로 감싼 각기둥과 세로 화면(사진: 오다큐 앞 기둥)"""
    F=Fr(B,(x,y),front);F.box('glass',-s,s,-s,s,.12,h,res=.1);F.box('granite',-s-.02,s+.02,-s-.02,s+.02,0,.12,res=.1);F.box('steel',-s-.02,s+.02,-s-.02,s+.02,h-.04,h,'xXyYz')
    for a in(-s,s):
        for b in(-s,s):F.box('steel',a-.03,a+.03,b-.03,b+.03,.12,h-.04,'xXyY')
    for k in range(4):
        f=[F.ey,-F.ey,F.ex,-F.ex][k][:2];q=np.array([x,y])+f*(s+.005);G=Fr(B,q,f)
        if k in(0,1):G.box('blackm',-.40,.40,-.09,0,.14,2.35);G.quad('signlit',(-.35,-.094,.75),(.7,0,0),(0,0,1.45),uv=SIGN['screen'],sub=(3,5))
    F.box('steel',-s,s,-s,s,0,h,'',collide=True)
def shutterfront(B,o,front,w,h,sign,sh=.42,at='at2lit'):
    F=Fr(B,o,front);F.quad('shutter',(-w/2,-.0,0),(w,0,0),(0,0,h),res=.08,uvm=1.92);F.box('steel',-w/2,w/2,-.02,.0,0,.06,'yZ')
    for x in(-w/2-.05,w/2):F.box('steel',x,x+.05,-.05,0,0,h,'xXy')
    F.box('blackm',-w/2-.05,w/2+.05,-.10,0,h,h+sh,'xXyZz');F.quad(at,(-w/2-.05,-.104,h),(w+.1,0,0),(0,0,sh),uv=A2[sign],sub=(5,2))
def rack(B,o,front):
    F=Fr(B,o,front);W=.62
    for x in(-W/2,W/2-.03):F.prism('wood',[(.0,0),(.42,0),(.42,1.35),(.30,1.35)],x,x+.03)
    F.quad('at2',(-W/2+.03,.05,.35),(W-.06,0,0),(0,.24,.95),uv=A2['flyer'],sub=(2,3));F.box('plastic',-W/2+.03,W/2-.03,.02,.40,.25,.28)
    F.box('steel',-W/2,W/2,0,.42,0,1.3,'',collide=True)
def gate(B,o,front,L=1.75):
    """개찰기 한 대"""
    F=Fr(B,o,front);w=.11;F.box('plastic',-w,w,.12,L-.12,0,1.0,res=None);F.prism('plastic',[(0,0),(.12,0),(.12,1.0),(.03,.93),(0,.8)],-w,w);F.prism('plastic',[(L-.12,0),(L,0),(L,.8),(L-.03,.93),(L-.12,1.)],-w,w)
    F.box('green',-w-.003,w+.003,.05,L-.05,.72,.80,'xX');F.quad('blackm',(-.08,.14,1.003),(.16,0,0),(0,.30,0));F.quad('ledblue',(-.07,.17,1.006),(.14,0,0),(0,.12,0));F.quad('ledgreen',(-.06,-.003,.55),(.12,0,0),(0,0,.12))
    F.box('blackm',w,w+.30,L*.5-.02,L*.5+.02,.62,.86);F.box('steel',-w,w,0,L,0,1.,'',collide=True)
def speaker(B,x,y,z,r=.12):
    B.lathe('trim',x,y,[(r,z),(r,z-.012),(r-.02,z-.02)],24)
    for q in np.linspace(r-.025,.02,5):B.lathe('coneoff',x,y,[(q,z-.018),(q-.009,z-.018)],20);B.lathe('trim',x,y,[(q-.009,z-.02),(q-.02,z-.02)],20) if q>.03 else None
def smoke(B,x,y,z):B.lathe('plastic',x,y,[(.055,z),(.055,z-.018),(.035,z-.04),(.001,z-.043)],20)
def sprinkler(B,x,y,z):B.lathe('steel',x,y,[(.03,z),(.028,z-.006),(.008,z-.008),(.008,z-.035),(.018,z-.036),(.001,z-.038)],12)
def cctv(B,x,y,z):B.lathe('trim',x,y,[(.07,z),(.075,z-.03),(.07,z-.05)],28);B.lathe('gloss2',x,y,[(.062,z-.05),(.055,z-.085),(.035,z-.108),(.001,z-.115)],28)
def exitlamp(B,x,y,z,front):
    F=Fr(B,(x,y),front,z-.33);F.box('plastic',-.3,.3,-.03,.03,0,.27);F.quad('at2lit',(-.29,-.033,.01),(.58,0,0),(0,0,.25),uv=A2['exitg'],sub=(2,1));F.quad('at2lit',(.29,.033,.01),(-.58,0,0),(0,0,.25),uv=A2['exitg'],sub=(2,1));F.tube('steel',[(0,0,.27),(0,0,.33)],.012,8)
