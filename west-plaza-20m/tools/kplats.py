# 게이오 승강장 남쪽(t -42~-165)과 위층의 남쪽 개찰구 홀. 벽·기둥·계단 자리는 사진 열세 곳(2017-01)으로 계산, 위층 홀 평면은 국교성 실내지도 B1.
# 추정: 직원용 경사로의 높이, 계단의 단 나누기, 개찰구 바깥 통로의 끝, 3번선 맨 남쪽 끝
from tex13 import A13
A8.update(A13);HS=wh(CH,-60.);RAISED2S=[]                                          # HS: 남쪽 천장 높이 2.87m
def uW(u,t):
    """휘어진 자리 u를 곧은 좌표로"""
    a,b=-40.,40.
    for _ in range(40):m=(a+b)/2;a,b=(m,b) if wu(m,t)<u else (a,m)
    return a
def onT(u,t,f,x,h0,w,h,uv,at='at13',fr='steel',th=.02):onw(uW(u,t),t,f,x,h0,w,h,uv,at,fr,th)
def onS(p,q,s,h0,w,h,uv,at='at13',fr='steel',th=.025,sub=None):
    """남쪽으로 이어지는 벽 조각 p-q의 s(0~1) 자리에 붙은 판. 동쪽을 본다"""
    p,q=np.array(p,float),np.array(q,float);c=p+(q-p)*s;e=T.d((*(q-p),0))[:2];F=PR.Fr(B,T.p((*c,0))[:2],np.array([-e[1],e[0]]),PF)
    if fr:F.box(fr,-w/2-.03,w/2+.03,-th,0,h0-.03,h0+h+.03,'xXyzZ')
    if uv:F.quad(at,(-w/2,-th-.004,h0),(w,0,0),(0,0,h),uv=A8[uv],sub=(max(2,int(w*1.5)),max(2,int(h*1.5))))
    return F
def upright(mat,P,res=.12):
    """곧게 선 네모(윗변이 비스듬해도 됨)에 라이트맵. P: 아래 두 점, 위 두 점(보는 쪽에서 반시계)"""
    P=np.asarray(P,float);e=P[1]-P[0];e[2]=0;L=np.hypot(*e[:2]);z0,z1=P[:,2].min(),P[:,2].max();o=np.array([*P[0][:2],z0]);ch=B.plane_chart(o,e,(0,0,z1-z0),res);a=((P-o)@e)/L**2;b=(P[:,2]-z0)/(z1-z0);n=np.cross(e,[0,0,1.]);n/=np.linalg.norm(n);B.addfix(mat,P,np.tile(n,(4,1)),np.c_[a*L/2,b*(z1-z0)/2],[[0,1,2],[0,2,3]],B.cuv(ch,a,b))
def sdoor(p,q,s,w=.9,h=2.05,n=1):
    F=onS(p,q,s,0,w,h,None,fr=None);door(F,-w/2-.055,w/2+.055,0,h+.055,'panelw',pair=n==2,plate=False)
    return F
# ---------- 3번선 서쪽 벽 앞
V3=lambda i:(W3[i],W3[i+1])
onS(*V3(1),.40,.70,3.4,1.75,'vend','at8lit','dgreen');onS((S2_,-46.6),(S2_,-50.),.46,.70,2.9,1.75,'info','at13lit','dred')
sdoor(*V3(2),.5);sdoor(*V3(3),.5);sdoor(*V3(4),.5,.8);onS(*V3(4),.12,1.35,.35,.6,'cau')
# 직원용 경사로: 낮은 흰 턱과 난간, 남쪽 문으로 올라감(높이 추정)
RA,RB=(-11.9,-64.3),(-13.45,-70.4);n_=6;P_=[np.array(RA)+(np.array(RB)-RA)*i/n_ for i in range(n_+1)];hz=lambda k:.12+.60*k/n_
T_=lambda q,h:T.p((q[0],q[1],h))
for i in range(n_):
    a,b=P_[i],P_[i+1];o=np.array([-.13,-.03]);upright('panelw',[T_(b,0),T_(a,0),T_(a,hz(i)+.10),T_(b,hz(i+1)+.10)]);face('panelw',[T_(a+o,0),T_(b+o,0),T_(b+o,hz(i+1)+.10),T_(a+o,hz(i)+.10)],2,1,np.array([*-KE,0]));face('panelw',[T_(a,hz(i)+.10),T_(b,hz(i+1)+.10),T_(b+o,hz(i+1)+.10),T_(a+o,hz(i)+.10)],2,1,np.array([0,0,1.]))
    face('bfloor',[T_(a+o,hz(i)),T_((-16.4,a[1]),hz(i)),T_((-16.4,b[1]),hz(i+1)),T_(b+o,hz(i+1))],5,2,np.array([0,0,1.]))
    if i%2==0:T.tube('steel',[(*(a+o/2),hz(i)+.1),(*(a+o/2),hz(i)+.92)],.02,8)
for h in(.92,.62):T.tube('steel',[(*(P_[0]+[-.06,0]),hz(0)+h-.3),(*(P_[0]+[-.06,0]),hz(0)+h),(*(P_[-1]+[-.06,0]),hz(n_)+h)],.02,8)
solidq(T.p((*RA,0))[:2],T.p((*RB,0))[:2],PF,PF+1.9);solidq(T.p((*RB,0))[:2],T.p((-13.57,-70.6,0))[:2],PF,PF+1.9);solidq(T.p((*RA,0))[:2],T.p((-13.55,-64.3,0))[:2],PF,PF+1.9)
T.tube('orange',[(-12.0,-64.3,.55),(-12.7,-64.3,.48),(-13.5,-64.3,.55)],.014,6);T.box('panelw',-11.95,-11.80,-64.36,-64.22,0,.75,'xXyYZ')
SOLID2.append(np.array([T.p((*q,0))[:2] for q in(RA,(-16.4,-64.3),(-16.4,-70.6),(-13.5,-70.6))]))
sdoor((-16.4,-64.3),(-16.4,-70.6),.75);onS((-16.4,-64.3),(-16.4,-70.6),.45,1.6,.6,.8,'info')
sdoor(*V3(8),.42,1.0);onS(*V3(8),.78,1.1,.30,1.0,'emg');onS(*V3(8),.14,1.2,.4,.55,'cau')
F=onS(*V3(9),.42,0,3.2,1.9,None,fr=None);F.box('panelw',-1.65,1.65,-.05,0,0,1.92,'xXyZ',res=.12);F.quad('slats',(-1.65,-.012,1.95),(3.3,0,0),(0,0,.85),res=.12,uvm=.35);[F.box('mbase',x-.005,x+.005,-.054,-.05,.02,1.9,'y') for x in(-.8,0,.8)]
[onS(*V3(i),q,.72+k*.79,2.1,.75,'art','at13lit','dblue') for i,q in((11,.52),(12,.42)) for k in(0,1)];onS(*V3(10),.45,.35,.22,.30,'note','at8');sdoor(*V3(10),.2,.85)
F=onS(*V3(12),.94,.95,.55,.75,None,fr=None);F.box('dwhite',-.2,.2,-.02,0,1.0,1.7,'xXyzZ');F.box('dred',-.12,.12,-.05,-.02,1.2,1.44,'xXyzZ')
onS(*V3(13),.43,.65,1.5,1.55,'tt','at13lit','dred') if 0 else None
sg=((-7.1,-85.3),(-7.2,-92.8));onS(*sg,.38,.70,1.5,1.45,'tt','at13lit','dred');F=onS(*sg,.38,2.24,1.5,.26,'name','at8lit');onS(*sg,.74,.85,2.3,1.35,'icons','at13lit');onS(*sg,.14,.80,1.0,1.5,'info','at13lit')
sg=((-6.9,-93.),(-6.9,-104.7));sdoor(*sg,.12,1.7,2.1,2);onS(*sg,.12,2.25,.5,.16,'p0' if 'p0' in A8 else 'cau','at8lit');onS(*sg,.50,.65,3.1,1.45,'pale','at13lit','dblue');onS(*sg,.83,.65,3.3,1.45,'red','at13lit');onS(*sg,.67,.30,.3,.24,'note','at8')
sg=((-6.7,-105.9),(-7.1,-111.8));sdoor(*sg,.25,.95);onS(*sg,.42,1.5,.3,.8,'emg');onS(*sg,.73,.65,2.4,1.5,'red','at13lit')
sg=((-7.1,-111.8),(-4.1,-118.1));sdoor(*sg,.45,1.6,2.05,2);sg=((-2.85,-118.7),(-2.3,-124.8))
for s_ in(.05,.11,.95):F=onS(*sg,s_,0,.1,HS,None,fr=None);F.box('steel',-.05,.05,-.035,0,0,HS,'xXy')
sdoor(*sg,.45,1.0);onS((-2.3,-124.8),(-.77,-126.2),.5,.95,.75,1.1,'n45','at13lit')
sg=((-.77,-126.2),(-.77,T3S));onS(*sg,.22,.65,3.2,1.45,'pale','at13lit','dblue');onS(*sg,.50,.65,3.2,1.45,'red','at13lit');onS(*sg,.78,.65,2.0,1.65,'art','at13lit','dblue');sdoor(*sg,.64,.9)
# 벽 위의 이음 줄
for (a,b),(c,d) in zip(W3[1:],W3[2:]):
    L_=np.hypot(c-a,d-b)
    F=onS((a,b),(c,d),.5,0,.1,.1,None,fr=None);h_=CH if b>THI else HS
    [F.box('doorg',x-.004,x+.004,-.002,0,.02,h_,'y') for x in np.arange(-L_/2+1.2,L_/2-.3,1.2)] if L_>1.5 else None;F.box('doorg',-L_/2+.02,L_/2-.02,-.002,0,.90,.906,'y')
for p_ in np.arange(-46.,-160.,-1.8):
    W.box('dback',UW-.045,UW-.0,p_-1.79,p_-.01,.35,2.75,'xYyzZ',res=.2);W.box('dback',UW-.03,UW-.0,p_-1.79,p_-.01,2.77,3.74,'xz',res=.25)
# ---------- 천장이 낮아지는 턱, 선로 위의 밝은 보
for a,b in((uW(-14.5,THI),E3),(E0W,E0E),(E2,E1)):p,q=T.p((wu(b,THI),THI,HS)),T.p((wu(a,THI),THI,HS));B.quad('panelw',p,q-p,(0,0,CH-HS),.12)
for a,b in((E3,E0W),(E0E,E2),(E1,UW)):T.box('panelw',wu(a,THI)-.4,wu(b,THI)+.4,THI-1.2,THI,3.0,3.75,'yYz',res=.14)
# ---------- 기둥(번호는 북쪽 끝에서 센 것)
PIL=[(-8.8,TC(7)),(-7.2,TC(8)),(-5.95,TC(9)),(-5.85,-91.5),(-4.0,-98.4),(-2.25,-105.4),(-.6,-112.4),
 (.2,TC(7)),(.1,TC(8)),(-.35,TC(9)-.2),(3.75,-71.0),(4.5,-78.),(4.1,-84.9),(4.85,-91.8),(5.75,-98.8),
 (10.2,TC(7)),(10.1,TC(8)),(10.65,-64.2),(10.8,-71.0),(16.2,-70.6),(14.8,-78.9),(14.6,-91.6),(14.4,-98.4),(15.1,-105.9),(15.2,-112.0),(17.55,-128.2),(15.0,-137.9),(16.0,-155.7)]
for i,(u,t) in enumerate(PIL):
    bcol(0,0,u,t);h1=HS if t<THI else CH;q=(i*5+int(-t))%7
    if t<TC(8)-1:
        for f,dx,dy in(('y',0,-.61),('Y',0,.61)):T.box('panelw',u-.07,u+.07,t+dy*1.02-.01,t+dy*1.02+.01,2.42,2.58,'xXyYzZ')
    onw_=lambda f,h0,w,h,uv,at='at13':(lambda d:[PR.Fr.box(d,'steel',-w/2-.02,w/2+.02,-.02,0,h0-.02,h0+h+.02,'xXyzZ'),PR.Fr.quad(d,at,(-w/2,-.024,h0),(w,0,0),(0,0,h),uv=A8[uv],sub=(3,3))])(PR.Fr(B,T.p((u+{'x':-.51,'X':.51}.get(f,0),t+{'y':-.61,'Y':.61}.get(f,0),0))[:2],{'x':-KE,'X':KE,'y':KS,'Y':KN_}[f],PF))
    onw_('Y',.95,.62,.86,'line') if q in(0,3) else onw_('Y',1.2,.56,.66,'guide','at8lit') if q in(1,5) else onw_('Y',1.0,.17,.80,'emg') if q!=6 else onw_('Y',1.25,.42,.42,'run')
    onw_('y',.95,.62,.86,'line') if q in(2,6) else onw_('y',1.15,.40,.90,'hom') if q in(1,4) else onw_('y',1.2,.56,.66,'guide2','at8lit')
    if q in(0,2,5):onw_('x',.95,.18,.85,'fire');onw_('X',1.3,.42,.42,'run')
    if q in(1,3):onw_('X',1.15,.62,.72,'note' if q==1 else 'guide','at8');onw_('x',1.0,.17,.80,'emg')
# 기둥 27: 계단 옆의 네모 기둥
T.box('panelw',15.75,16.75,-145.6,-144.2,0,HS,'xXyY',res=.09,collide=True);PIL.append((16.25,-144.9));KCOLS.append((*T.p((16.25,-144.9,0))[:2],.55,PF));[T.box('steel',16.25+a-.03,16.25+a+.03,-144.9+b-.03,-144.9+b+.03,0,HS,'xXyY') for a in(-.5,.5) for b in(-.7,.7)]
F=PR.Fr(B,T.p((16.25,-144.19,0))[:2],KN_,PF);F.quad('at13',(-.10,-.01,1.35),(.17,0,0),(0,0,.85),uv=A8['fire'],sub=(1,3));F.quad('at13',(-.10,-.01,.75),(.15,0,0),(0,0,.55),uv=A8['emg'],sub=(1,3))
F=PR.Fr(B,T.p((15.74,-144.9,0))[:2],-KE,PF);F.quad('at13',(-.45,-.01,1.0),(.42,0,0),(0,0,.95),uv=A8['hom'],sub=(2,3))
# 의자가 붙은 기둥(2·1번선)
T.box('panelw',14.5,15.5,-85.9,-83.1,0,HS,'xXyY',res=.09,collide=True);[T.box('steel',14.49,14.5,x-.03,x+.03,0,HS,'x') for x in(-85.87,-84.95,-84.05,-83.13)]
SOLID2.append(np.array([T.p((a,b,0))[:2] for a,b in((14.0,-85.9),(15.5,-85.9),(15.5,-83.1),(14.0,-83.1))]))
_W=W;W=T;bench(14.47,-84.5);W=_W
for u,t in((10.4,-67.6),(14.9,-88.2),(14.9,-95.2),(15.1,-109.2)):
    W=T;bench(u,t);W=_W
# 내리는 승강장 서쪽의 흰 칸, 강판을 두른 칸
T.box('panelw',.95,1.62,-77.,-68.2,0,HS,'xXyY',res=.10,collide=True);[T.box('steel',1.62,1.625,x-.03,x+.03,0,HS,'X') for x in np.arange(-77,-68,1.75)]
for a0,a1,b0,b1 in((.95,1.62,-77.,-68.2),(4.98,5.95,-112.,-105.2)):
    T.box('blackm',a0-.012,a1+.012,b0-.012,b1+.012,0,.10,'xXyYZ');T.box('blackm',a0-.012,a1+.012,b0-.012,b1+.012,HS-.09,HS,'xXyYz');[T.box('steel',a-.03,a+.03,b-.03,b+.03,.10,HS-.09,'xXyY') for a in(a0,a1) for b in(b0,b1)]
SOLID2.append(np.array([T.p((a,b,0))[:2] for a,b in((.9,-77.),(1.65,-77.),(1.65,-68.2),(.9,-68.2))]))
T.box('msteel',4.98,5.95,-112.,-105.2,0,HS,'xXyY',res=.10,collide=True);SOLID2.append(np.array([T.p((a,b,0))[:2] for a,b in((4.9,-112.05),(6.,-112.05),(6.,-105.15),(4.9,-105.15))]))
F=PR.Fr(B,T.p((5.45,-112.0,0))[:2],KS,PF);F.quad('at13',(-.36,-.012,1.05),(.52,0,0),(0,0,1.15),uv=A8['hom'],sub=(2,3));F.tube('steel',[(.36,-.05,0),(.36,-.05,HS)],.03,8);F.box('dblue',.12,.42,-.16,0,.72,1.05,'xXyzZ')
# 강판·유리 칸막이(3번선)
T.box('steel',-4.55,-3.15,-99.45,-98.95,0,HS,'',collide=True)
for x in(-4.5,-3.85,-3.2):T.box('steel',x-.04,x+.04,-99.42,-99.0,0,HS,'xXyY',res=.12)
for a in(-4.46,-3.81):T.box('frost',a,a+.57,-99.24,-99.18,.15,HS-.1,'yY')
pt_=lambda name,u,t,f,z=0.:pl(name,T.p((u,t,0))[:2]+{'x':-KE,'X':KE,'y':KS,'Y':KN_}[f]*(PP.INFO[name]['max'][1]-PP.INFO[name]['min'][1]+.02),{'x':-KE,'X':KE,'y':KS,'Y':KN_}[f],PF+z)
pt_('bins_3',14.8,-79.55,'y');pt_('vending_white',10.65,-63.58,'Y');pt_('bins_2',-5.95,-64.75,'y')
for u,t in((-1.85,-119.6),(-1.7,-122.6),(-1.2,-125.4),(.9,-128.4),(.9,-131.9),(.9,-135.3),(.9,-138.8),(1.2,-142.3),(1.3,-145.8),(1.3,-149.2),(-5.2,-113.),(-3.6,-116.),(1.75,-121.),(1.9,-124.5),(-15.0,-66.),(-15.0,-69.),(13.3,-117.5),(13.3,-121.),(13.4,-124.5),(16.9,-118.),(17.,-124.6)):bdisc(uW(u,t),t)
# ---------- 표지
def hT(u,t,*a,**k):hang(uW(u,t),t,*a,**k)
h2=2.40
hT(-5.3,-83.4,3.6,.40,HS-.44,'ex');hT(-4.6,-103.2,2.5,.40,HS-.44,'tr');hT(-8.8,-60.5,3.6,.40,HS-.44,'ex');hT(1.3,-117.2,1.9,.34,h2,'tr') if 0 else hT(-3.9,-116.4,2.3,.36,HS-.40,'tr')
for u,t in((-3.2,-95.),(-8.2,-67.5)):hT(u,t,2.1,.62,HS-.68,'dep3',mat='blackm')
for u,t in((13.4,-67.),(14.,-101.8),(15.6,-150.5)):hT(u,t,2.1,.62,HS-.68,'dep12',mat='blackm')
for u,t in((-7.4,-73.5),(-1.5,-109.)):hT(u,t,1.9,.34,HS-.38,'p3')
for t in(-60.5,-75.,-103.,-131.,-149.):e_=uW(0,t);hT(wu(E1,t)-1.9,t,1.9,.34,HS-.38,'p1');hT(wu(E2,t)+1.9,t-.6,1.9,.34,HS-.38,'p2')
hT(3.1,-76.2,2.6,.36,HS-.40,'ex');hT(10.6,-72.8,2.9,.38,HS-.42,'ex');hT(13.2,-108.8,2.9,.38,HS-.42,'ex')
for u,t in((14.4,-95.0),(4.9,-88.),(5.1,-101.9),(15.6,-133.2),(3.0,-63.),(10.2,-82.)):hT(u,t,2.4,.44,HS-.50,'name','u')
for u,t in((-5.0,-78.2),(12.4,-88.),(2.9,-81.)):
    c=T.p((u,t,0));zc=2.42
    for s in(1,-1):G_=PR.Fr(B,c[:2],KS*s,PF);k=np.linspace(0,2*np.pi,25)[:-1];V=np.array([G_.p((.22*np.cos(a),-.05,zc+.22*np.sin(a))) for a in k]+[G_.p((0,-.05,zc))]);B.addfix('prop_glow',V,np.tile(G_.d((0,-1,0)),(25,1)),np.zeros((25,2)),[[i,(i+1)%24,24] for i in range(24)]);G_.box('blackm',-.008,.008,-.056,-.052,zc,zc+.16,'xXyzZ');G_.box('blackm',0,.11,-.056,-.052,zc-.008,zc+.008,'xXyzZ')
    PR.Fr(B,c[:2],KS,PF).box('blackm',-.02,.02,-.02,.02,zc+.2,HS,'xXyY')
# 바닥의 환승 안내 띠: 서쪽 벽을 따라
for (a,b),k in(((-14.9,-58.5),-.5),((-12.0,-72.6),.55),((-8.4,-79.),.15),((-6.2,-87.),0.),((-5.9,-96.5),0.),((-5.7,-104.),0.),((-5.1,-112.6),.3),((-2.05,-120.2),.05),((-1.1,-124.9),.7)):
    f=KS+KE*k;F=PR.Fr(B,T.p((a,b,0))[:2],f,PF);F.quad('at8',(-.24,-.41,.0045),(.48,0,0),(0,.82,0),uv=A8['nori'],sub=(1,2))
# 천장 환기구
for u,t in((-8.,-62.4),(-7.2,-75.3),(-3.3,-88.6),(11.6,-61.7),(12.6,-75.5),(12.4,-90.2),(12.9,-97.2),(2.5,-60.9),(3.2,-74.),(6.5,-116.5),(16.8,-140.2)):
    T.box('kstrip',u-.55,u+.55,t-.24,t+.24,HS-.012,HS-.004,'xXyYz');[T.box('panelw',u-.52,u+.52,t-.2+i*.08,t-.17+i*.08,HS-.02,HS-.012,'xXyYz') for i in range(6)]
# ---------- 위층 홀(남쪽 개찰구)
SOLIDH=[]                                                                          # 홀에서 걷지 못하는 자리(보행 검사용)
HU2=[(17.03,-129.43),(17.03,-129.17),(15.86,-129.19),(15.76,-123.41),(14.39,-123.43),(14.45,-127.14),(1.06,-127.36),(1.0,-123.66),(-.78,-123.69),(-.53,-138.05),(1.19,-138.02),(1.1,-132.44),(8.2,-132.32),(12.2,-137.73),(14.23,-137.69),(14.33,-143.83),(16.87,-143.79),(16.74,-136.23),(17.38,-134.95),(18.27,-134.93),(18.2,-129.41)]
HH=2.42;ZH=2*DZ;PH=Polygon(HU2);STW=[(17.38,-134.94),(18.80,-134.94),(18.80,-143.8),(16.87,-143.8),(16.74,-136.23)];OUTG=tb(18.2,22.42,-136.6,-126.2);tp=lambda pg:Polygon([T.p((*q,0))[:2] for q in pg.exterior.coords])
HOLES=unary_union([tb(-.80,1.02,-126.1,-123.),tb(14.37,15.80,-126.1,-123.)]);LAND=tp(Polygon([(17.38,-134.94),(18.80,-134.94),(18.80,-136.3),(16.74,-136.3),(16.74,-136.23)]))
HF_=P2z([tp(PH),LAND,OUTG]).difference(HOLES);HC_=P2z([tp(PH),tp(Polygon(STW)),OUTG])
f_=Flat(KZ,True,bb(HF_),.13);f_.put('hfloor',HF_,3.6,True);f_=Flat(KZ+HH,False,bb(HC_),.16);f_.put('hceil',HC_,1.2)
def hwall(p,q,h0,h1,mat='panelw',res=.12,col=True):
    """p에서 q로 갈 때 왼쪽을 보는 벽(위층)"""
    a,b=T.p((*p,h0)),T.p((*q,h0));L_=np.hypot(*(b-a)[:2])
    if L_<.03:return
    k=max(1,int(round(L_/6)));d=(b-a)/k
    for i in range(k):B.quad(mat,a+d*(i+1),-d,(0,0,h1-h0),res,2.)
    if col:solidq(a[:2],b[:2],PF+h0,PF+min(h1,h0+2.3))
rg_=[*HU2,HU2[0]];OPENS={((15.76,-123.41),(14.39,-123.43)),((1.0,-123.66),(-.78,-123.69)),((17.38,-134.95),(18.27,-134.93)),((18.27,-134.93),(18.2,-129.41)),((16.87,-143.79),(16.74,-136.23)),((16.74,-136.23),(17.38,-134.95)),((14.33,-143.83),(16.87,-143.79))}
for p,q in zip(rg_,rg_[1:]):
    if (p,q) in OPENS or np.hypot(p[0]-q[0],p[1]-q[1])<.02:continue
    hwall(p,q,ZH,ZH+HH);F=PR.Fr(B,(T.p((*p,0))[:2]+T.p((*q,0))[:2])/2,(lambda e:np.array([e[1],-e[0]]) if 0 else np.array([-e[1],e[0]]))(T.d((q[0]-p[0],q[1]-p[1],0))[:2]),KZ);L_=np.hypot(p[0]-q[0],p[1]-q[1]);F.box('mbase',-L_/2,L_/2,-.012,0,0,.09,'yZ')
    for x in np.arange(-L_/2+.9,L_/2-.2,.9) if L_>1.5 else []:F.box('mbase',x-.003,x+.003,-.003,0,.09,HH,'y')
hwall((14.33,-143.83),(16.87,-143.79),ZH,ZH+HH)
# 계단으로 내려가는 구멍의 벽
hwall((16.74,-136.23),(16.87,-143.8),ZH+.0,ZH+HH);hwall((16.74,-136.3),(16.87,-143.8),HS,ZH,col=False);hwall((17.38,-134.94),(16.74,-136.23),ZH,ZH+HH);hwall((18.80,-134.94),(18.80,-143.8),HS,ZH+HH) if 0 else [hwall((18.80,-143.8),(18.80,-136.3),HS,ZH+HH),hwall((18.80,-136.3),(18.80,-134.94),ZH,ZH+HH)]
hwall((16.87,-143.8),(18.80,-143.8),HS+.55,ZH+HH);hwall((18.80,-136.3),(16.74,-136.3),HS-.01,ZH,col=False);hwall((16.74,-136.29),(18.80,-136.29),HS-.01,ZH,col=False);hwall((16.87,-144.7),(18.80,-144.7),HS-.01,HS+.55,col=False);T.quad('hceil',(16.87,-143.8,HS+.55),(1.93,0,0),(0,-.9,0),res=.12,uvm=1.2);hwall((16.87,-143.8),(16.87,-144.7),HS-.01,HS+.55,col=False);hwall((18.80,-144.7),(18.80,-143.8),HS-.01,HS+.55,col=False);hwall((18.27,-134.94),(18.80,-134.94),ZH,ZH+HH) if 0 else None
F=fl_(17.84,-136.3,KN_,KZ);w=.94
def flightS(F,x0,x1,mat='speck'):
    n0=len(B.v['panelw|1']);flight(F,x0,x1);V=B.v['panelw|1'].pop();k=len(V)             # 밑면만 거친 콘크리트로 바꾼다
    for d_,nm in((B.n,'n'),(B.uv,'uv'),(B.lm,'lm'),(B.f,'f')):globals()['_'+nm]=d_['panelw|1'].pop()
    B.cnt['panelw|1']-=k;B.add(mat,V,_n,_uv,_lm,_f-B.cnt['panelw|1'])
flightS(F,-w,w);F.quad('step',(-w,RUN,-DZ),(2*w,0,0),(0,1.3,0),res=.12,uvm=1.2,collide=True);F.quad('speck',(-w,RUN+1.32,-DZ-.34),(2*w,0,0),(0,-1.34,0),res=.12,uvm=1.5);G_=PR.Fr(B,F.p((0,RUN+1.3,0))[:2],KN_,KZ-DZ);flightS(G_,-w,w)
yl=2*RUN+1.3;pr_=[(0,0),(RUN,-DZ),(RUN+1.3,-DZ),(yl,-2*DZ)]
for x,s in((-w,-1),(w,1)):
    for (a,za),(b,zb) in zip(pr_,pr_[1:]):
        for s2,m_ in((-s,'panelw'),(s,'speck')):face(m_,[F.p((x+s*.03+s2*.03,a,za-.34)),F.p((x+s*.03+s2*.03,b,zb-.34)),F.p((x+s*.03+s2*.03,b,zb+.95 if b>4 else zb+.1)),F.p((x+s*.03+s2*.03,a,za+.95 if a>=RUN-.1 else za+.1))],4,2,F.d((s2,0,0)))
        face('steel',[F.p((x+s*.03-.03,a,za+.95 if a>=RUN-.1 else za+.1)),F.p((x+s*.03+.03,a,za+.95 if a>=RUN-.1 else za+.1)),F.p((x+s*.03+.03,b,zb+.95 if b>4 else zb+.1)),F.p((x+s*.03-.03,b,zb+.95 if b>4 else zb+.1))],1,4,np.array([0,0,1.]))
    grip(F,x-s*.09,[(-.2,0),(0,0),(RUN,-DZ),(RUN+1.3,-DZ),(yl,-2*DZ),(yl+.3,-2*DZ)]);solidq(F.p((x,0,0))[:2],F.p((x,yl-4.1,0))[:2],KZ-DZ-1.2,KZ+1.1);solidq(F.p((x,yl-4.1,0))[:2],F.p((x,yl,0))[:2],PF,KZ-DZ+1.2)
p,q=F.p((-w,yl-4.1,0)),F.p((w,yl-4.1,0));solidq(p[:2],q[:2],PF,PF+1.75);SOLID2.append(np.array([F.p((x,y,0))[:2] for x,y in((-w-.05,yl-4.1),(w+.05,yl-4.1),(w+.05,yl),(-w-.05,yl))]))
STR2.append(np.array([F.p((x,y,0))[:2] for x,y in((-w,0),(w,0),(w,yl),(-w,yl))]));SOLID2.append(np.array([T.p((*q,0))[:2] for q in((18.75,-145.7),(19.6,-145.7),(19.4,-135.9),(18.75,-135.9))]))
# 에스컬레이터 두 대(북쪽으로 내려감)와 강판 옆면, 비스듬한 천장
def escS(uc,u0,u1,west):
    esc2(uc,-127.,KS);te,ts=-123.66,-119.4;h9=ZH+HH
    for x,s in((u0,1),(u1,-1)):
        hwall(*(((x,te),(x,-127.)) if s>0 else ((x,-127.),(x,te))),HS,ZH,col=False)
        face('panelw',[T.p((x,te,HS)),T.p((x,ts,HS)),T.p((x,ts,HS+.02)),T.p((x,te,h9-1.6))],8,4,T.d((s,0,0)));face('panelw',[T.p((x,te,h9-1.62)),T.p((x,te+.05,h9-1.65)),T.p((x,te+.05,h9)),T.p((x,te,h9))],1,2,T.d((s,0,0)))
    face('panelw',[T.p((u0,te,h9-1.6)),T.p((u1,te,h9-1.6)),T.p((u1,ts,HS)),T.p((u0,ts,HS))],4,8,T.d((0,-.6,-.8)));hwall((u1,te+.02),(u0,te+.02),h9-1.62,h9,col=False)
    for x,s in((uc-.70,-1),(uc+.70,1)):                                               # 승강장 쪽 옆면: 스테인리스, 북쪽은 낮고 유리
        hz=lambda t:max(0,(-118.35-t))*np.tan(np.radians(30));P=[(-117.4,.95),(-118.3,.95),(-120.4,min(2.12,hz(-120.4)+.95)),(-123.7,2.12)]
        for (a,ha),(b,hb) in zip(P,P[1:]):upright('msteel',[T.p((x,a,0)),T.p((x,b,0)),T.p((x,b,hb)),T.p((x,a,ha))] if s<0 else [T.p((x,b,0)),T.p((x,a,0)),T.p((x,a,ha)),T.p((x,b,hb))])
        for a in(-119.2,-120.4,-121.5,-122.6):T.box('steel',x+s*.002-.002,x+s*.002+.002,a-.006,a+.006,0,min(2.1,hz(a)+.95),'xX')
        Q=[(-119.0,hz(-119.0)+.95),(-120.4,2.12),(-122.2,2.12),(-122.2,HS),(-119.0,HS)];V=np.array([T.p((x-s*.02,*q)) for q in Q])
        for s2 in(-1,1):B.addfix('kglasst',V,np.tile(T.d((s2,0,0)),(5,1)),np.zeros((5,2)),[[0,1,4],[1,2,3],[1,3,4]]) if s2==s else None
        for a in(-119.3,-120.6):T.tube('orange',[(x+s*.03,a,hz(a)+1.0),(x+s*.03,a,HS)],.035,10)
        T.box('speck',min(x,x+s*.34),max(x,x+s*.34),-126.4,-122.2,2.12,HS,('X' if s>0 else 'x')+'yYz',res=.12,uvm=1.5)
        solidq(T.p((x+s*.02,-117.4,0))[:2],T.p((x+s*.02,-123.7,0))[:2],PF,PF+1.95)
    a,b=uc-.72,uc+.72;T.quad('msteel',(a,-123.7,0),(b-a,0,0),(0,0,2.12),res=.10);T.quad('speck',(a,-122.2,2.12),(b-a,0,0),(0,-4.2,0),res=.12,uvm=1.5);T.quad('speck',(a,-126.4,2.12),(b-a,0,0),(0,0,HS-2.12),res=.12,uvm=1.5)
    p,q=T.p((a,-123.7,0)),T.p((b,-123.7,0));solidq(p[:2],q[:2],PF,PF+1.95);SOLID2.append(np.array([T.p((*q,0))[:2] for q in((a,-123.72),(b,-123.72),(b,-117.3),(a,-117.3))]))
    F=PR.Fr(B,T.p((uc,-117.0,0))[:2],KN_,PF);F.box('yellowm',-.55,.55,-.02,.02,.45,.95,'xXyYzZ');[F.tube('yellowm',[(x,-.2,0),(x,0,.95),(x,.2,0)],.018,8) for x in(-.55,.55)];F.quad('at13',(-.42,-.024,.52),(.84,0,0),(0,0,.36),uv=A8['cau'],sub=(2,2));solidq(F.p((-.6,0,0))[:2],F.p((.6,0,0))[:2],PF,PF+1.4)
escS(.11,-.78,1.0,True);escS(15.08,14.39,15.76,False)
# 홀의 문, 게시판, 표시
def onH(p,q,s,h0,w,h,uv,at='at13lit',fr='steel',th=.03):
    p,q=np.array(p,float),np.array(q,float);c=p+(q-p)*s;e=T.d((*(q-p),0))[:2];F=PR.Fr(B,T.p((*c,0))[:2],np.array([-e[1],e[0]]),KZ)
    if fr:F.box(fr,-w/2-.03,w/2+.03,-th,0,h0-.03,h0+h+.03,'xXyzZ')
    if uv:F.quad(at,(-w/2,-th-.004,h0),(w,0,0),(0,0,h),uv=A8[uv],sub=(max(2,int(w*1.5)),max(2,int(h*1.5))))
    return F
HN=((14.45,-127.14),(1.06,-127.36));HS_=((1.1,-132.44),(8.2,-132.32));HW=((-.78,-123.69),(-.53,-138.05));HD=((8.2,-132.32),(12.2,-137.73))
onH(*HN,.347,.85,2.1,1.0,'info');F=onH(*HN,.485,0,.62,1.15,None,fr=None);F.box('panelw',-.32,.32,-.03,0,0,1.15,'xXyZ',res=.1);F.box('dred',-.05,.05,-.05,-.03,.9,1.0,'xXyzZ')
F=onH(*HN,.66,0,2.,2.,None,fr=None);door(F,-1.,1.,0,2.12,'panelw',pair=True)
onH(*HS_,.74,.72,3.5,1.14,'pr',fr='mbase');F=onH(*HS_,.74,.72,3.9,1.14,None,fr=None);F.box('dback',-1.8,1.8,-.12,0,1.92,2.0,'xXyzZ');[LAMPS.append((*F.p((x,-.32,1.9)),2)) for x in(-1.2,0,1.2)]
onH((1.1,-132.44),(8.2,-132.32),.16,.0,.75,2.0,None,fr='steel');onH(*HD,.16,.8,.62,1.1,'n45');onH(*HD,.55,.8,1.2,.8,'art')
onH(*HW,.585,.35,.72,1.62,'n3');onH(*HW,.52,.9,.9,.68,'info');onH(*HW,.66,.9,1.0,.75,'art')
F=PR.Fr(B,T.p((3.72,-129.9,0))[:2],KE,KZ);F.box('panelw',-2.6,2.6,-.12,.12,2.08,HH,'yYz',res=.12);[F.box('panelw',x-.12,x+.12,-.12,.12,0,2.08,'xXyY',res=.12,collide=True) for x in(-2.42,2.36)]      # 서쪽 문틀
F=onH(*HN,.90,0,2.0,1.95,None,fr=None);F.box('darkrib',-.95,.95,-.05,0,.05,1.95,'xXyzZ',res=.12);F.box('steel',-1.0,1.0,-.07,-.05,1.95,2.02,'xXyzZ')
hwall((1.19,-138.02),(-.53,-138.05),ZH,ZH+HH) if 0 else None;F=PR.Fr(B,T.p((.33,-137.6,0))[:2],KN_,KZ);F.box('shutterw',-.86,.86,-.02,.02,0,HH,'y',res=.12,uvm=1.92);solidq(F.p((-.9,0,0))[:2],F.p((.9,0,0))[:2],KZ,KZ+2.2)
F=PR.Fr(B,T.p((15.6,-138.6,0))[:2],KN_,KZ);F.box('shutterw',-1.35,1.35,-.02,.02,0,HH,'y',res=.12,uvm=1.92);solidq(F.p((-1.4,0,0))[:2],F.p((1.4,0,0))[:2],KZ,KZ+2.2)
SOLIDH.append(np.array([T.p((*q,0))[:2] for q in((14.2,-138.6),(16.9,-138.6),(16.9,-143.9),(14.2,-143.9))]));SOLIDH.append(np.array([T.p((*q,0))[:2] for q in((-.6,-137.6),(1.25,-137.6),(1.25,-138.1),(-.6,-138.1))]))
F=PR.Fr(B,T.p((13.2,-127.75,0))[:2],KS,KZ);F.box('panelw',-.35,.35,-.05,.45,0,1.55,'xXyZ',res=.1,collide=True);F.quad('at8lit',(-.28,-.056,.95),(.56,0,0),(0,0,.42),uv=A8['fare'],sub=(2,2));F.box('mbase',-.3,.3,-.055,-.05,.3,.85,'y')
solidq(T.p((1.02,-126.35,0))[:2],T.p((-.8,-126.35,0))[:2],KZ,KZ+1.8);solidq(T.p((14.37,-126.35,0))[:2],T.p((15.86,-126.35,0))[:2],KZ,KZ+1.8);[SOLIDH.append(np.array([T.p((*q,0))[:2] for q in((a,-126.4),(b,-126.4),(b,-123.3),(a,-123.3))])) for a,b in((-.85,1.05),(14.3,15.85))]
for a,b in((-.8,1.),(14.4,15.8)):F=PR.Fr(B,T.p(((a+b)/2,-127.4,0))[:2],KS,KZ);F.box('yellowm',-.5,.5,-.02,.02,.45,.9,'xXyYzZ');[F.tube('yellowm',[(x,-.2,0),(x,0,.9),(x,.2,0)],.018,8) for x in(-.5,.5)];F.quad('at13',(-.4,-.024,.5),(.8,0,0),(0,0,.34),uv=A8['cau'],sub=(2,2))
def htac(p,q):
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));d=(q-p)/L
    for i in range(int(L/.3)):c=T.p((*(p+d*(.15+i*.3)),ZH));dd=T.d((*d,0))[:2];B.box('ktac',c,dd*.148,np.array([-dd[1],dd[0]])*.148,.004,uvm=.6)
htac((.1,-130.6),(17.4,-130.6));htac((17.7,-131.2),(17.7,-135.9));htac((18.9,-130.6),(22.,-130.6))
# 개찰기: 폭 5.5m
F=PR.Fr(B,T.p((19.15,-132.17,0))[:2],-KE,KZ);kk=['kgateg','kgate','kgatep','kgateg','kgate_e2'];gx=[-2.45,-1.2,-.35,.5,2.35]
for k,x in zip(kk,gx):PP.place(B,k,*F.p((x,0,0))[:2],PP.facing(*-KE),KZ)
F.box('panelw',-2.75,2.75,-.16,.16,2.0,HH,'xXyYz',res=.12)
for s in(1,-1):G_=PR.Fr(B,F.o[:2],-KE*s,KZ);G_.quad('at13lit',(-.5,-.17,2.05),(1.0,0,0),(0,0,.33),uv=A8['gate'],sub=(2,2));G_.quad('at13lit',(-2.6,-.17,2.05),(1.9,0,0),(0,0,.33),uv=A8['tr'],sub=(3,2))
for t in(-129.41,-134.93):                                                          # 개찰기 줄 양옆의 유리 칸막이
    a,b=T.p((18.2 if t>-130 else 18.8,t,0)),T.p((20.1,t,0));solidq(a[:2],b[:2],KZ,KZ+1.8);L_=20.1-(18.2 if t>-130 else 18.8);F=PR.Fr(B,(a[:2]+b[:2])/2,KS,KZ);[F.box('steel',x-.025,x+.025,-.025,.025,0,1.2,'xXyYZ') for x in(-L_/2+.03,0,L_/2-.03)];F.box('kglasst',-L_/2,L_/2,-.006,.006,.1,1.1,'yY');F.box('steel',-L_/2,L_/2,-.03,.03,1.17,1.22,'xXyYzZ')
# 개찰구 바깥 통로: 북쪽 끝은 셔터, 남쪽 끝은 연결 통로 구역(z_keiolink)으로 트임
hwall((22.42,-136.6),(22.42,-126.2),ZH,ZH+HH);hwall((22.42,-126.2),(18.2,-126.2),ZH,ZH+HH,'shutterw');hwall((18.2,-126.2),(18.2,-129.41),ZH,ZH+HH);hwall((18.82,-134.93),(18.82,-136.6),ZH,ZH+HH);hwall((18.2,-134.93),(18.82,-134.93),ZH,ZH+HH) if 0 else None
onH((22.42,-136.6),(22.42,-126.2),.5,.7,3.9,1.14,'pr',fr='mbase');onH((22.42,-136.6),(22.42,-126.2),.84,.8,1.6,1.2,'info');onH((22.42,-136.6),(22.42,-126.2),.17,.8,1.4,1.2,'art')
def hdisc(u,t):c=T.p((u,t,ZH+HH-.004));B.lathe('trim',c[0],c[1],[(.12,c[2]),(.12,c[2]-.012),(.09,c[2]-.012)],18);k=np.linspace(0,2*np.pi,15)[:-1];V=np.c_[c[0]+.09*np.cos(k),c[1]+.09*np.sin(k),np.full(14,c[2]-.010)];B.addfix('lamp',np.r_[V,[[c[0],c[1],c[2]-.010]]],np.tile([0,0,-1.],(15,1)),np.zeros((15,2)),[[i,(i+1)%14,14] for i in range(14)]);LAMPS.append((c[0],c[1],c[2]-.03,1))
for u in np.arange(2.3,17.5,2.4):[hdisc(u,t) for t in(-128.7,-131.3)]
for u,t in((.1,-129.),(.1,-131.6),(.3,-134.6),(12.6,-134.5),(15.,-134.2),(15.4,-136.8),(17.6,-133.4),(17.9,-137.5),(17.9,-140.),(17.9,-142.4),(20.3,-128.),(20.3,-130.6),(20.3,-133.2),(20.3,-135.6),(.1,-125.),(15.1,-125.)):hdisc(u,t)
for u,t in((5.2,-130.1),(10.4,-130.1),(20.3,-129.3)):
    c=T.p((u,t,ZH+HH));B.lathe('panelw',c[0],c[1],[(.31,c[2]-.07),(.40,c[2]-.05),(.42,c[2]-.002)],28);B.lathe('mbase',c[0],c[1],[(.31,c[2]-.07),(.29,c[2]-.02)],28,inward=True);B.lathe('panelw',c[0],c[1],[(.001,c[2]-.10),(.10,c[2]-.10),(.22,c[2]-.09),(.25,c[2]-.02)],24);B.lathe('mbase',c[0],c[1],[(.24,c[2]-.022),(.32,c[2]-.022)],24)
W.quad('bcave',(-14.,TSX,4.32),(0,TS2+2-TSX,0),(UW+14.5,0,0),sub=(6,12));W.quad('bcave2',(-14.,TSX,-1.16),(UW+14.5,0,0),(0,TS2+2-TSX,0),sub=(12,6));W.quad('bcave',(UW,TSX,3.6),(0,TS2-TSX,0),(0,0,.8)) if 0 else None;[LAMPS.append((*T.p((u,t,2.6)),1)) for u,t in((16.4,-164.6),(16.4,-168.),(8.5,-164.5))]
# ---------- 남쪽 끝: 강판과 반투명 판 난간
def endrail(p,q,n):
    p,q=np.array(p,float),np.array(q,float);d=(q-p)/n;e=T.d((*(q-p),0))[:2];F=PR.Fr(B,T.p((*p,0))[:2],np.array([e[1],-e[0]]),PF);L=np.hypot(*e)/n;s=1. if F.ex[:2]@e>0 else -1.
    for i in range(n):
        a,b=sorted((s*i*L,s*(i+1)*L));F.box('steel',a-.03,a+.03,-.03,.03,0,1.12,'xXyYZ');F.box('msteel',a+.03,b-.03,-.015,.015,.10,.42,'xXyYZz');F.box('frost' if i%2==0 else 'msteel',a+.06,b-.06,-.012,.012,.46,1.02,'xXyYZz')
    F.box('steel',min(0,s*L*n),max(0,s*L*n),-.035,.035,1.10,1.15,'xXyYzZ');solidq(T.p((*p,0))[:2],T.p((*q,0))[:2],PF,PF+2.)
u2,u1=wu(E2,TS2),wu(E1,TS2);endrail((u2+.1,TS2),(15.3,-165.5),5);endrail((15.3,-165.5),(17.6,-165.5),2);endrail((17.6,-165.5),(u1-.1,TS2),4)
a,b=wu(E0W,TS2)+.1,wu(E0E,TS2)-.1;endrail((a,TS2+.1),(b,TS2+.1),3)
for h in range(12):T.box('yellowm',19.6+h*.27,19.9+h*.27,-171.6,-170.7,-1.0+h*.24,-.96+h*.24,'xXyYzZ')
for t in(-170.7,-171.6):T.tube('yellowm',[(19.6,t,-.1),(22.8,t,2.8)],.025,8);T.tube('yellowm',[(19.6,t,-1.),(22.8,t,1.9)],.04,8)
RAISED2S=[(0.,True,STR2[-1]),(KZ,False,np.array(max(polys(HF_),key=lambda q:q.area).exterior.coords))];STR2.pop()
EXTRA2=[dict(col=[],cols=[],raised=[RAISED2S[1]],solids=SOLIDH,outline=RAISED2S[1][2])]      # 승강장 위에 겹친 층: 보행 검사에서 따로 본다
