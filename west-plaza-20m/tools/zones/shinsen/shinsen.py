"""게이오신선·도에이 신주쿠선 신주쿠역: 승강장(지하 5층), 지하 4층 홀, 지하 1층 개찰구 안쪽. 근거와 확인·계산·추정 구분은 NOTES.md"""
import pickle,json,os,sys
from lib import *
TMP=os.environ.get('NO_TMP') is None                                                      # 개찰구 바깥과 오에도선 쪽의 임시 벽·바닥. 합칠 때는 NO_TMP=1로 뺀다
DZ=-1.15;Z5,Z4,Z1=-21.2-DZ,-16.2-DZ,0.;H5,H4,H1=2.80,2.80,2.62;TR=.3533                                     # 층 높이(추정), 천장 높이(계산). 모형은 개찰구 바닥을 0으로 두고 짓고, 저장할 때 전체를 DZ만큼 내린다(개찰구 -1.15, 지하 4층 -16.2, 승강장 -21.2)
COL=[[],[],[]];CYL=[[],[],[]];SOL=[[],[],[]];RSD=[[],[],[]];OUT=[None]*3
def part(k):B.part=k;B.col=COL[k]
box_=lambda s0,s1,n0,n1:box(s0,n0,s1,n1)
GRID=11.2+6.3*np.arange(-1,32)                                                            # 기둥 간격 6.3m(계산)
E5=5.83                                                                                   # 승강장 반폭(계산 11.65m, 공개 지도와 일치)
# ---------- 층을 잇는 계단: (아랫단 s, 방향, 남북 범위, 이름). 31단 x 16.1cm
RUN=30*TR;JS=(68.1,1,-2.1,3.1);HS=(86.6,1,-3.1,.9);GS=(132.6,-1,-3.1,3.1);SC=6.7;SW=.16
def shaft5(st,mi,mo,lanes):
    """승강장 쪽: 계단 앞 6.7m는 천장까지 막힌 벽 덩어리, 그 위로는 기운 천장"""
    sb,D,n0,n1=st;s=lambda y:sb+D*y;a,b=sorted((s(0),s(SC)));f='E' if D>0 else 'W'
    for n,h in((n0,-1),(n1,1)):
        wall('zn_brick',(a,n),(b,n),Z5,Z5+H5,(0,h),.12,(1.8,2.8));lo=lambda q:Z5-.1+max(0,(q-sb)*D)*.161/TR-.3
        slope_wall(mi,min(s(0),s(RUN)),max(s(0),s(RUN)),n-h*SW,-h,lo,lambda q:(Z4 if st is HS else Z5+H5+.05+max(0,(q-sb)*D)*5/RUN),um=(1.8,1.8) if mi=='zn_brickp' else .3534,zr=Z5,collide=True)
        COL[1].append(COL[0][-1]);wall('zn_brick',(s(0),n),(s(0),n-h*SW),Z5,Z5+H5,(-D,0),.10,(1.8,2.8))
    wall('zn_brick',(s(SC),n0),(s(SC),n1),Z5,Z5+H5,(D,0),.12,(1.8,2.8))
    for a_,b_ in lanes:stairs(sb,D,a_,b_,Z5,Z4,TR,lab=(a_+.45,b_-.45),cols=(COL[1],))
    if st is not HS:
        for p,q in split((s(0),0),(s(RUN),0),3.):
            z=lambda v:Z5+H5+abs(v-sb)*5/RUN;q4('zn_slope',[(p[0],n0+SW,z(p[0])),(q[0],n0+SW,z(q[0])),(q[0],n1-SW,z(q[0])),(p[0],n1-SW,z(p[0]))],(0,0,-1),.12,None,1.2)
    else:q4('zn_brick',[(sb,n0+SW,Z5+H5),(sb,n1-SW,Z5+H5),(sb,n1-SW,Z4),(sb,n0+SW,Z4)],(D,0,0),.12,None,(1.8,2.8))
    SOL[0]+=[box_(a,b,n0-.02,n0+SW+.02),box_(a,b,n1-SW-.02,n1+.02)]
    RSD[0].append((Z5+3.2,True,box_(min(sb,s(SC)),max(sb,s(SC)),n0+SW,n1-SW)));c,d=sorted((s(SC+.1),s(RUN)));RSD[1].append((Z4,True,box_(c,d,n0+SW,n1-SW)))
    pt=[(s(-.35),Z5),(s(-TR),Z5),(s(RUN),Z4),(s(RUN+.3),Z4)];rail(pt,n0+SW,1);rail(pt,n1-SW,-1)
    return pt
# ==================== 지하 5층 승강장
part(0)
L_=box_(0,5.5,-3.1,3.1);MR=box_(18.1,24.,-3.1,3.1);K_=box_(31.,41.6,-2.4,2.4);EV=box_(46.8,49.2,-1.25,1.25);F_=box_(196.,206.,-3.1,3.1)
JB=box_(68.1,68.1+SC,-2.1,3.1);HB=box_(86.6,86.6+SC,-3.1,.9);GB=box_(132.6-SC,132.6,-3.1,3.1);PL=box_(0,210,-E5,E5)
BLK=unary_union([L_,MR,K_,EV,F_]);FL5=PL.difference(BLK).difference(unary_union([JB,HB,GB]))
flat('zn_floor5',PL.difference(unary_union([MR,EV])),Z5,True,.10,4.,True)
flat('zn_ceil5',box_(0,210,-E5+.02,E5-.02).difference(unary_union([MR,EV,L_.intersection(box_(0,5.5,-3.1,-.2)),K_,box_(196,206,-3.1,3.1),JB,HB,GB])),Z5+H5,False,.12,1.2)
def bl(s,n,a,b):return ('zn_brick',(1.8,2.8))
ringwalls(MR,Z5,Z5+H5,lambda *k:None)
def out(g,op=()):
    """덩어리 바깥벽. op: 트인 면을 (s0,s1,n0,n1)로"""
    s0,n0,s1,n1=g.bounds
    for a,b,h in(((s0,n0),(s1,n0),(0,-1)),((s0,n1),(s1,n1),(0,1)),((s0,n0),(s0,n1),(-1,0)),((s1,n0),(s1,n1),(1,0))):
        if h in op:continue
        wall('zn_brick',a,b,Z5,Z5+H5,h,.12,(1.8,2.8))
out(MR);out(L_,((1,0),(-1,0)));out(K_,((-1,0),));out(F_,((-1,0),))
wall('zn_brick',(5.5,-.2),(5.5,3.1),Z5,Z5+H5,(1,0),.12,(1.8,2.8))
def dead(sb,D,n0,n1,mt='zn_brickp'):
    """막힌 계단: 14단까지만 보이고 그 뒤는 어둠. 앞에는 이동식 울타리"""
    k=14;s=lambda y:sb+D*y;y=k*TR
    for i in range(k):
        z=Z5+i*.161;a=i*TR;q4('zn_step',[(s(a),n0,z),(s(a),n1,z),(s(a),n1,z+.161),(s(a),n0,z+.161)],(-D,0,0),.12,None,1.2);q4('zn_step',[(s(a),n0,z+.161),(s(a+TR),n0,z+.161),(s(a+TR),n1,z+.161),(s(a),n1,z+.161)],(0,0,1),.12,None,1.2);q4('zn_nose',[(s(a-.004),n0,z+.164),(s(a+.045),n0,z+.164),(s(a+.045),n1,z+.164),(s(a-.004),n1,z+.164)],(0,0,1),sub=(1,5))
    for n,h in((n0,1),(n1,-1)):slope_wall(mt,min(s(0),s(y)),max(s(0),s(y)),n,h,lambda q:Z5,lambda q:Z5+H5+abs(q-sb)*.456,um=(1.8,1.8),zr=Z5)
    q4('zn_slope',[(s(0),n0,Z5+H5),(s(y),n0,Z5+H5+y*.456),(s(y),n1,Z5+H5+y*.456),(s(0),n1,Z5+H5)],(0,0,-1),.14,None,1.2);bx('zn_black',min(s(y),s(y+.05)),max(s(y),s(y+.05)),n0,n1,Z5+k*.161,Z5+H5+y*.456,'E' if D>0 else 'W')
    c=np.arange(n0+.35,n1-.2,.98)
    for n in c:
        F=FR(s(-.5),n+.3,'E' if D>0 else 'W',Z5)
        for x in(-.45,.45):F.tube('steel',[(x,0,.02),(x,0,.92),(x*.93,0,.98),(0,0,.98)],.018,8);F.box('blackm',x-.03,x+.03,-.2,.2,0,.03,'xXyYZ')
        for h in(.2,.38,.56,.74):F.tube('steel',[(-.45,0,h),(.45,0,h)],.009,6)
        sign(F,'noent',0,.62,.26,.26,-.02)
    solid((s(-.52),n0),(s(-.52),n1),Z5,Z5+2.2);solid((s(-.52),n0),(s(0),n0),Z5,Z5+2.2);solid((s(-.52),n1),(s(0),n1),Z5,Z5+2.2)
dead(5.5,-1,-2.95,-.2);dead(31.,1,-2.25,2.25);dead(196.,1,-2.95,-.95);dead(196.,1,.95,2.95)
for s_,D in((31.,-1),(196.,-1)):
    for n0,n1 in(((-2.4,-2.25),(2.25,2.4)) if s_==31. else ((-3.1,-2.95),(2.95,3.1),(-.95,.95))):wall('zn_brick',(s_,n0),(s_,n1),Z5,Z5+H5,(-1,0),.12,(1.8,2.8))
wall('zn_brick',(5.5,-3.1),(5.5,-2.95),Z5,Z5+H5,(1,0),.12,(1.8,2.8))
FENCE=[box_(5.5,6.02,-3.1,-.2),box_(30.48,31.,-2.4,2.4),box_(195.48,196.,-3.1,-.95),box_(195.48,196.,.95,3.1)]
rail([(68.1,Z5)]*2,0,1) if 0 else None
shaft5(JS,'zn_brickp','zn_brick',[(-2.1+SW,3.1-SW)]);shaft5(HS,'zn_dark','zn_brick',[(-3.1+SW,.9-SW)]);shaft5(GS,'zn_brickp','zn_brick',[(-3.1+SW,-.98),(.98,3.1-SW)])
# J의 가운데 손잡이, G의 가운데 에스컬레이터와 그 옆 난간 벽
def midrail(st,n):
    sb,D=st[:2];p=[(sb-D*TR,Z5),(sb+D*RUN,Z4)]
    for h,r in((.86,.022),(.64,.018)):B.tube('steel',M([(a,n,z+h) for a,z in p]),r,8)
    for y in np.arange(0,RUN+.01,1.5):z=Z5+(y+TR)*.161/TR;B.tube('steel',M([(sb+D*y,n,z-.05),(sb+D*y,n,z+.86)]),.02,8)
    W_=M([(p[0][0],n,Z5-.3),(p[1][0],n,Z4-.3),(p[1][0],n,Z4+1.2),(p[0][0],n,Z5+1.2)])
    for k in(0,1):COL[k].append(np.array([W_[[0,1,2]],W_[[0,2,3]]]))
midrail(JS,.5)
LG=escal(123.0,1,0.,Z4,Z5,.5,.27,cols=(COL[1],))
for t in(-1,1):                                                                           # 계단과 에스컬레이터 사이를 메우는 판
    n=t*.77;lo=lambda q:Z5-.05
    zz=lambda q:Z5+np.clip((132.6-q)*.161/TR+.161,0,5.)
    slope_wall('steel',122.,125.9,t*.98,t,lambda q:max(zz(q)-.5,Z5+H5+.06),lambda q:zz(q)+.62,.14);slope_wall('steel',125.9,132.6,t*.98,t,lambda q:zz(q)-.5,lambda q:zz(q)+.62,.14)
    for p,q in split((122.,0),(132.6,0),3.):q4('zn_grey',[(p[0],t*.76,zz(p[0])+.62),(q[0],t*.76,zz(q[0])+.62),(q[0],t*.98,zz(q[0])+.62),(p[0],t*.98,zz(p[0])+.62)],(0,0,1),.14)
    slope_wall('steel',122.,125.9,t*.76,-t,lambda q:Z5+H5+.06,lambda q:zz(q)+.62,.14);slope_wall('steel',125.9,132.6,t*.76,-t,lambda q:Z5,lambda q:zz(q)+.62,.14)      # 막힌 벽(s 125.9)보다 뒤는 승강장 천장 위만;wall('steel',(132.6,t*.76),(132.6,t*.98),Z5,Z5+.8,(1,0),.1)
    W_=M([(122.,t*.98,Z4-.3),(132.6+TR,t*.98,Z5-.3),(132.6+TR,t*.98,Z5+1.25),(122.,t*.98,Z4+1.25)]);[COL[k].append(np.array([W_[[0,1,2]],W_[[0,2,3]]])) for k in(0,1)]
    B.tube('steel',M([(132.6+TR,t*1.05,Z5+.86),(122.,t*1.05,Z4+.86)]),.02,8)
# 두 끝: 승강장 끝 울타리와 터널
for s_,h in((0.,-1),(210.,1)):
    wall('zn_conc',(s_,-E5),(s_,E5),Z5-1.1,Z5,(h,0),.2,2.,False)
    for a,b in((-E5,-3.1),(3.1,E5)) if s_==0 else ((-E5,E5),):
        q=s_-h*.25
        for z in(.35,.7,1.05):B.tube('steel',M([(q,a+.05,Z5+z),(q,b-.05,Z5+z)]),.02,8)
        for n in np.linspace(a+.1,b-.1,max(3,int((b-a)/1.1)+1)):B.tube('steel',M([(q,n,Z5),(q,n,Z5+1.05)]),.022,8)
        for n in np.arange(a+.6,b-.4,1.7):F=FR(q-h*.03,n,'W' if h<0 else 'E',Z5);sign(F,'noent',0,.5,.3,.3,-.02)
        solid((q,a),(q,b),Z5,Z5+2.2)
wall('zn_conc',(0,-3.1),(0,3.1),Z5,Z5+3.6,(-1,0),.25,2.,False);wall('zn_conc',(0,-E5),(0,E5),Z5+H5,Z5+3.6,(-1,0),.25,2.,False);wall('zn_conc',(210,-E5),(210,E5),Z5+H5,Z5+3.6,(1,0),.25,2.,False)
for s_,h in((-.3,1),(210.3,-1)):wall('zn_conc',(s_,-4.9),(s_,4.9),Z5-1.1,Z5+3.6,(h,0),.2,2.,False)
for s0,s1 in((-34.,0.),(210.,244.)):                                                      # 터널: 두 선로 사이 벽
    e=s0 if s0<0 else s1
    for t in(-1,1):wall('zn_conc',(s0,t*4.9),(s1,t*4.9),Z5-1.05,Z5+3.4,(0,t),.3,2.,False,step=5)
    wall('zn_black',(e,-10.),(e,10.),Z5-1.1,Z5+4.,(1 if s0<0 else -1,0),None,1.,False)
    for t in(-1,1):
        for s in np.arange(s0+3,s1-1,4.):bx('zn_conc',s-.12,s+.12,min(t*4.9,t*9.6),max(t*4.9,t*9.6),Z5+3.05,Z5+3.36,'WED')
        for s in np.arange(s0+4,s1,9.):bx('zn_lampbox',s-.3,s+.3,min(t*9.5,t*9.44),max(t*9.5,t*9.44),Z5+1.9,Z5+2.0,'WENSTD');p=C(s,t*9.3);LAMPS.append((p[0],p[1],Z5+1.95,2))
# 선로(남쪽 4번선, 북쪽 5번선)
for t in(-1,1):
    e=t*E5;x=lambda d:t*(E5+d);ST=[(p[0],q[0]) for p,q in split((-34.,0),(244.,0),4.)]
    for a,b in ST:
        pf=a>=-.01 and b<=210.01;R_=.22 if pf else .35
        def st(mat,d0,z0,d1,z1,hd,hz,res=R_,um=1.,zr=Z5):q4(mat,[(a,x(d0),Z5+z0),(b,x(d0),Z5+z0),(b,x(d1),Z5+z1),(a,x(d1),Z5+z1)],(0,t*hd,hz),res,None,um,False,zr)
        st('zn_bed',-1.0,-1.05,2.95,-1.05,0,1,um=2.4);st('zn_dirt',2.95,-1.05,3.75,-.5,-.5,1,um=2.4);st('zn_track' if pf else 'zn_conc',3.75,-.5,3.75,2.73,-1,0,res=.15 if pf else .3,um=(3.6,3.23) if pf else 2.,zr=Z5-.5)
        st('zn_conc',3.75,2.73,3.1,3.38,-1,-.8,um=2.);st('zn_conc',3.1,3.38,.75,3.38,0,-1,um=2.)
        if not pf:st('zn_conc',.75,3.38,-1.0,3.38,0,-1,um=2.)
        if pf:st('zn_conc',.75,3.38,-.02,2.80,1,-.9,um=2.);st('zn_dirt',-.50,-1.05,-.50,-.26,1,0,um=2.4);st('zn_conc',-.50,-.26,0,-.26,0,-1,um=2.);st('zn_grey',0,-.26,0,0,1,0)
    for g in(-.686,.686):
        for a,b in ST:bx('rail',a,b,min(x(1.65+g)-.033,x(1.65+g)+.033),max(x(1.65+g)-.033,x(1.65+g)+.033),Z5-1.05,Z5-.90,'NST',step=5.)
    for a in np.arange(-20,232,.70):
        for g in(-.686,.686):bx('zn_black',a-.09,a+.09,x(1.65+g)-.16,x(1.65+g)+.16,Z5-1.05,Z5-1.0,'WET')
    for z,d,r in((3.30,2.9,.035),(3.22,2.2,.025),(3.05,3.34,.03),(3.30,1.35,.045)):B.tube('zn_black',M([(s,x(d),Z5+z) for s in np.arange(-34,245,4.)]),r,6)
    for s in np.arange(-30,240,4.2):bx('zn_black',s-.04,s+.04,x(2.6)-.05,x(2.6)+.05,Z5+3.2,Z5+3.38,'WENS')
    # 가장자리: 홈 파인 판 0.6m, 노란 점자블록 0.3m
    for p,q in split((0,0),(210.,0),3.):
        a,b=p[0],q[0];q4('edgerib',[(a,x(-.01),Z5+.004),(b,x(-.01),Z5+.004),(b,x(-.61),Z5+.004),(a,x(-.61),Z5+.004)],(0,0,1),um=.6,sub=(4,1));q4('bdots',[(a,x(-.62),Z5+.005),(b,x(-.62),Z5+.005),(b,x(-.92),Z5+.005),(a,x(-.92),Z5+.005)],(0,0,1),um=.3,sub=(5,1))
        solid((a,x(-.10)),(b,x(-.10)),Z5,Z5+2.4)
    for s in np.arange(1.6,209,3.15):lamp(s,x(-.55),Z5+H5,2.4,kind=(8,1,2))
    # 선로 벽의 안내
    for s in np.arange(9,205,21.):onwall(s,x(3.74),'N' if t<0 else 'S','name',Z5+1.10,2.4,.44,True)
    for i,s in enumerate(np.arange(16,205,10.5)):onwall(s,x(3.74),'N' if t<0 else 'S',('info','note','map','note')[i%4],Z5+.25,(.42,.36,.9,.36)[i%4],(.60,.5,.62,.5)[i%4],th=.012)
    for i,s in enumerate(np.arange(26,200,31.5)):onwall(s,x(3.74),'N' if t<0 else 'S','p%d'%(i%3),Z5+.45,1.6,2.0,th=.03)
for s in GRID:
    for n in(-3.55,3.55):
        if s>209.5 or s<1:continue
        column(s,n,Z5,Z5+H5,bands=True);c=C(s,n);CYL[0].append((c[0],c[1],.47,Z5))
for i,s in enumerate(GRID):
    if s<1 or s>209:continue
    for t in(-1,1):
        k=(i*2+(t>0))%5;a=90*t
        if k in(0,3):oncol(s,t*3.55,'l4' if t<0 else 'l5',Z5+.75,.48,1.62,a)
        if k==1 and 40<s<150:oncol(s,t*3.55,'colE',Z5+.12,.52,2.02,a+(180 if i%2 else 90)*0+(0 if i%2 else 180))
        if k==2:oncol(s,t*3.55,'danger',Z5+.95,.19,.78,a);oncol(s,t*3.55,'note',Z5+1.1,.36,.48,a+120)
        if k==4:oncol(s,t*3.55,'info',Z5+.9,.5,.7,a)
# 매달린 표지와 천장 설비
for s in(14.3,44.,62.5,80.,104.,140.,166.,188.):hang(s,-1.1,'S','name',2.3,.42,Z5+2.18,Z5+H5)
for s in(27.6,58.,110.,146.,176.):
    hang(s,-2.,'E','dep4',1.75,.75,Z5+2.0,Z5+H5,mat='blackm');hang(s,2.,'E','dep5',1.75,.75,Z5+2.0,Z5+H5,mat='blackm')
for s,d in((66.6,'E'),(84.8,'E'),(134.4,'W')):hang(s,{66.6:.5,84.8:-1.1,134.4:0.}[s],d,'exit',2.4,.375,Z5+2.28,Z5+H5)
for s in(52.,72.,94.,118.):hang(s,4.45 if s in(72.,94.) else 0,'E','oedo',2.0,.35,Z5+2.32,Z5+H5)
for s in(28.9,116.,152.,178.):hang(s,0.,'E','plat',3.0,.40,Z5+2.3,Z5+H5)
for i,s in enumerate(np.arange(7.5,208,3.15)):
    for n in(-1.5,1.6):
        if any(b.buffer(.8).contains(Point(s,n)) for b in polys(unary_union([BLK,JB,HB,GB]))):continue
        k=(i+(n>0))%4
        if k==0:grille(s,n,Z5+H5)
        elif k==2:c=C(s,n);PR.smoke(B,c[0],c[1],Z5+H5);c=C(s+.8,n);PR.speaker(B,c[0],c[1],Z5+H5)
for s in(10.,40.,60.,100.,125.,150.,175.,200.):
    for t in(-1,1):F=FR(s,t*4.75,'E',Z5);F.box('steel',-.13,.13,-.12,.12,2.32,2.62,'xXyYzZ');F.quad('blackm',(-.09,-.124,2.38),(.18,0,0),(0,0,.17));F.box('steel',-.02,.02,-.02,.02,2.62,H5,'xXyY')
# 엘리베이터
bx('zn_white',46.8,49.2,-1.25,1.25,Z5,Z5+H5,'WENS',.12,collide=True);F=FR(46.8,0,'E',Z5);ZP.lift(F,1.,2.1,win=True)
for s,n,d,w in((46.8,0,'E',1.25),(49.2,0,'W',1.25),(48.,-1.25,'S',1.2),(48.,1.25,'N',1.2)):
    F=FR(s,n,d,Z5);[ZP.seams(F,a,b,0,H5,1.25,(1.25,2.45),.10,'steel',True) for a,b in(((-w,-.62),(.62,w)) if d=='E' else ((-w,w),))];[F.box('msteel',min(t*w,t*(w-.05)),max(t*w,t*(w-.05)),-.012,0,0,H5,'xXy') for t in(-1,1)]
# 벽의 작은 것들
for s,n,d in((21.,-3.1,'S'),(21.,3.1,'N'),(36.,2.4,'N')):F=FR(s,n,d,Z5);ZP.door(F,-1.35,-.45,0,2.08,'zn_white');F.box('zn_white',.5,.72,-.05,0,1.05,1.40,'xXyzZ');F.box('zn_grey',1.1,1.34,-.02,0,.35,.75,'xXyzZ')
onwall(5.5,1.4,'W','map',Z5+.95,1.5,1.03);onwall(18.1,-1.4,'E','info',Z5+.6,1.05,1.48);onwall(18.1,1.0,'E','map',Z5+.95,1.5,1.03);onwall(24.,0,'W','p0',Z5+.7,1.03,1.456);onwall(24.,1.6,'W','p1',Z5+.7,1.03,1.456);onwall(41.6,0,'W','p2',Z5+.7,1.03,1.456);onwall(74.8,.5,'W','map',Z5+.95,1.5,1.03);onwall(93.3,-1.,'W','p1',Z5+.7,1.03,1.456);onwall(125.9,0.,'E','info',Z5+.6,1.05,1.48);onwall(125.9,1.9,'E','p2',Z5+.7,1.03,1.456);onwall(206.,0.,'W','p0',Z5+.7,1.03,1.456)
for s,n,d in((71.,-2.1,'S'),(90.,.9,'N'),(129.,-3.1,'S')):onwall(s,n,d,'pB' if s!=129. else 'bC',Z5+.72,.94,1.30)
for s,n0,n1 in((67.15,-1.9,2.9),(85.65,-2.9,.7),(133.3,-2.9,-1.),(133.3,1.,2.9)):dotpad(s,s+.3,n0,n1,Z5)
onfloor('stick',65.2,-.8,'W',Z5,1.6,.34) if 0 else None
def bench(s,n,d='S'):
    F=FR(s,n,d,Z5)
    for i in range(4):x=-.93+i*.62;F.prism('zn_pinkg' if i%2 else 'bluem',[(-.22,.42),(.20,.38),(.24,.40),(.24,.80),(.20,.82),(.18,.45),(-.22,.47)],x-.23,x+.23)
    F.box('steel',-1.2,1.2,-.02,.06,.32,.38,'xXyYzZ')
    for x in(-.9,.9):F.box('steel',x-.03,x+.03,-.02,.04,0,.34,'xXyY')
    F.box('steel',-1.2,1.2,-.24,.26,0,.85,'',collide=True)
for s in(25.9,43.2,55.3,64.,98.6,112.,121.5,137.,155.,170.,184.,192.):bench(s,.8,'S')
BN=[box_(s-1.25,s+1.25,.8-.3,.8+.3) for s in(25.9,43.2,55.3,64.,98.6,112.,121.5,137.,155.,170.,184.,192.)]
PR_=[]
def put(k,name,s,n,d,z):
    prop(name,s,n,d,z);I=PP.INFO[name];w=I['max'][0]-I['min'][0];q=I['max'][1]-I['min'][1]+.05;dx,dy=DS[d]
    SOL[k].append(box_(*( (min(s,s+dx*q),max(s,s+dx*q),n-w/2,n+w/2) if dx else (s-w/2,s+w/2,min(n,n+dy*q),max(n,n+dy*q)))))
put(0,'vending_white',24.,-1.8,'W',Z5);put(0,'vending_red',24.,-.75,'W',Z5) if 0 else None;put(0,'bins_3',41.6,-1.5,'W',Z5);put(0,'vending_red',206.,-1.6,'W',Z5);put(0,'bins_2',74.8,2.4,'W',Z5);put(0,'bins_3',125.9,-1.9,'E',Z5)
OUT[0]=box_(.30,209.7,-E5+.12,E5-.12).difference(BLK.union(unary_union(FENCE)).union(unary_union(BN)))
# ==================== 지하 4층 홀
part(1)
WD=(-8.65,-3.95);DL=[-7.83,-6.30,-4.77];DS_,CS_=49.6,68.2;LE=-Z4/np.tan(np.radians(30));DB,CB=DS_+LE,CS_+LE            # 에스컬레이터 D와 C: 위쪽 시작과 아래쪽 끝
q0=Ci(-142.2,-130.7);q1=Ci(-137.4,-129.3);print('오에도선 입구 선(축 좌표)',q0,q1)                                    # 오에도선 구역과 정한 입구 선
HW=box_(86.6,97.2,-3.1,.9)
HALL4=unary_union([box_(78.7,85.,-12.,5.5),box_(DB-.02,78.75,*WD),box_(84.9,122.,-3.1,5.5),box_(CB,110.,-8.65,-3.0)]);COR=Polygon([(84.,-12.05),(84.,-17.),q0,q1,(q1[0],-12.6),(79.,-12.6),(79.,-12.05)]) if q0[0]>q1[0] else None
if abs(q1[0]-79)>1:COR=Polygon([(84.,-11.95),(84.,-16.9),(q0[0]+.0,-16.9),q0,q1,(q1[0],-12.4),(79.,-12.4),(79.,-11.95)])
COR=COR.buffer(0);ALL4=unary_union([HALL4,COR]).buffer(.001,join_style=2)
flat('zn_floor4',ALL4.difference(HW),Z4,True,.10,4.,True)
CEIL4=unary_union([HALL4,HW]);flat('zn_ceil4',CEIL4.difference(box_(CB-4.6,CB+.01,-8.7,-3.1)),Z4+H4,False,.12,1.2);flat('zn_ceil4',COR,Z4+2.6,False,.12,1.2)
wall('zn_ceil4' if 0 else 'zn_slope',(79.,-11.99),(84.,-11.99),Z4+2.6,Z4+H4,(0,1),.12,1.2,False)
def w4(s,n,a,b):
    if n<-10.5:
        if abs(n+12)<.08 and 79<=s<=84:return None
        if s<=max(q0[0],q1[0])+.05 and n<-16.5 and s>min(q0[0],q1[0])-.05 and abs(a[0]-b[0])>4:return None
        return('zn_brick',(1.8,2.8),(Z4,Z4+(2.6 if n<-12.05 else H4)))
    if abs(s-78.7)<.06 and -2.2<n<3.2 and abs(a[0]-b[0])<.1:return None                       # 아래에서 J를 따로
    if abs(s-122.)<.05 or (abs(s-DB)<.1 and n<-3.9) or (abs(s-CB)<.05 and n<-3.1):return None
    return('zn_brick',(1.8,2.8))
ringwalls(ALL4,Z4,Z4+H4,w4)
for a,b in((-3.95,-2.1+SW),(3.1-SW,5.5)):wall('zn_brick',(78.7,a),(78.7,b),Z4,Z4+H4,(1,0),.12,(1.8,2.8))
for a,b in((-3.1,-3.1+SW),(3.1-SW,5.5)):wall('zn_brick',(122.,a),(122.,b),Z4,Z4+H4,(-1,0),.12,(1.8,2.8))
wall('zn_brick',(CB,-3.95),(CB,-3.0),Z4,Z4+H4,(1,0),.12,(1.8,2.8));wall('zn_brick',(CB,-3.11),(97.2,-3.11),Z4,Z4+H4,(0,-1),.12,(1.8,2.8));SOL[1].append(box_(CB,97.2,-3.11,-3.0))
# H 계단 구멍의 난간벽: 높이 1.12m, 흰 세로 타일에 스테인리스 윗면. 위로 뜬 세로줄 금속 벽
T=.18
for a,b,h in(((86.6-T,.9+T),(97.2,.9+T),(0,1)),((86.6-T,-3.1),(86.6-T,.9+T),(-1,0))):wall('zn_brick',a,b,Z4,Z4+1.12,h,.10,(1.8,2.8))
wall('zn_dark',(86.6,.9),(97.2,.9),Z4,Z4+1.12,(0,-1),.12,.3534);wall('zn_dark',(86.6,-3.1),(86.6,.9),Z4,Z4+1.12,(1,0),.12,.3534);wall('zn_dark',(86.6-T,-3.08),(97.2,-3.08),Z4-.02,Z4+H4,(0,1),.12,.3534);wall('zn_brick',(97.2,.9),(97.2,.9+T),Z4,Z4+1.12,(1,0),.1,(1.8,2.8))
bx('steel',86.6-T-.03,97.23,.88,.9+T+.03,Z4+1.12,Z4+1.17,'WENSTD',.12);bx('steel',86.6-T-.03,86.62,-3.1,.88,Z4+1.12,Z4+1.17,'WENSTD',.12)
for y in(88.5,91.5,94.5):sconce(y,-3.07,'N',Z4+1.3-(97.2-y)*.12);sconce(y+.6,.9-SW,'S',Z4-.55-(97.2-y)*.42) if y<94 else None
SOL[1].append(box_(93.2,97.2,.9-SW-.02,.9+T))
for y in(3.2,6.4,9.):[sconce(68.1+y,n,d,Z5+1.95+y*.4717) for n,d in((-2.1+SW,'N'),(3.1-SW,'S'))];[sconce(132.6-y,n,d,Z5+1.95+y*.4717) for n,d in((-3.1+SW,'N'),(3.1-SW,'S'))]
for n in(-2.75,3.6):                                                                       # 지하 4층 기둥 자리는 사진 한 장으로 계산
    for s in 83.9+6.3*np.arange(0,6):
        if not 79.6<s<121.2 or not ALL4.difference(HW.buffer(.5)).contains(Point(s,n)) or not HALL4.buffer(-.1).contains(Point(s,n)):continue
        pk=(s<86 or 107<s<112);column(s,n,Z4,Z4+H4,clad=pk);c=C(s,n);CYL[1].append((c[0],c[1],.47,Z4))
        if pk:oncol(s,n,'pB',Z4+1.36,.62,.86,-60,.462);oncol(s,n,'oedo',Z4+1.05,.62,.12,90,.462);oncol(s,n,'exit',Z4+.95,.62,.12,200,.462);oncol(s,n,'note',Z4+.5,.3,.4,200,.462)
column(78.6,-2.75,Z4,Z4+H4)
# 등
for s in np.arange(80.4,121.5,3.5):
    for n in(2.2,4.7):lamp(s,n,Z4+H4)
for s in(99.,102.5,106.,109.5,113.,116.5,120.):lamp(s,-1.2,Z4+H4)
for s in(88.2,91.7,95.2):lamp(s,-1.,Z4+H4)
for n in(-1.2,-4.6,-7.4,-10.4):lamp(81.,n,Z4+H4)
for s in(99.,102.5,106.,108.9):
    for n in(-5.2,-7.6):lamp(s,n,Z4+H4)
for s in np.arange(min(q0[0],q1[0])+1.6,84,3.6):lamp(s,-14.6,Z4+2.6)
for s,n in((83.2,1.),(94.,3.4),(108.,3.3),(115.,1.),(104.,-6.4)):grille(s,n,Z4+H4,.7,.45);
for s,n in((86.,3.4),(100.5,1.6),(111.,3.4),(80.,-8.6),(70.,-14.)):c=C(s,n);PR.smoke(B,c[0],c[1],Z4+(H4 if n>-12 else 2.6));c=C(s+1.2,n);PR.speaker(B,c[0],c[1],Z4+(H4 if n>-12 else 2.6))
# 표지
hang(85.6,2.5,'E','oedo',2.8,.49,Z4+2.12,Z4+H4);hang(80.2,.6,'W','exit',2.4,.375,Z4+2.2,Z4+H4,'plat');hang(99.5,1.5,'E','exit',2.3,.36,Z4+2.25,Z4+H4);hang(119.5,0.,'E','plat',2.8,.37,Z4+2.25,Z4+H4,'oedo');hang(100.,-5.9,'W','up2',.95,.59,Z4+2.05,Z4+H4,'exit');hang(81.5,-10.6,'N','oedo',2.4,.42,Z4+2.12,Z4+H4,'exit');hang((q0[0]+q1[0])/2+6,-14.6,'W','exit',2.2,.34,Z4+2.12,Z4+2.6,'oedo');hang(82.5,3.4,'S','exitg',.62,.28,Z4+2.35,Z4+H4)
onwall(81.6,5.5,'S','map',Z4+.85,2.0,1.38,fr='jmintb' if 0 else 'zn_grey');onwall(90.4,5.5,'S','note',Z4+1.35,.45,.6);onwall(103.6,5.5,'S','p0',Z4+.7,1.03,1.456);onwall(105.,5.5,'S','p1',Z4+.7,1.03,1.456);onwall(116.,5.5,'S','p2',Z4+.7,1.03,1.456);onwall(104.,-8.65,'N','map',Z4+.85,2.2,1.5);onwall(107.,-8.65,'N','info',Z4+.6,1.05,1.48);onwall(85.,-6.4,'E','map',Z4+.85,2.0,1.38);onwall(85.,-9.4,'E','p1',Z4+.7,1.03,1.456);onwall(116.,-3.1,'N','p0',Z4+.7,1.03,1.456)
for s,n,d in((79.4,5.5,'S'),(92.8,5.5,'S'),(112.4,-3.1,'N')):F=FR(s,n,d,Z4);ZP.door(F,-.48,.48,0,2.1,'zn_white')
for s,n,d in((83.0,-.6,'S'),(82.8,-3.6,'S'),(87.6,2.3,'W'),(94.6,3.3,'W'),(103.4,1.2,'W'),(110.,1.2,'W'),(81.6,-7.6,'S')):onfloor('stick',s,n,d,Z4,2.4,.5)
for a,b in((79.05,79.35),(121.4,121.7)):dotpad(a,b,-1.9 if a<100 else -2.9,2.9,Z4)
dotpad(97.4,97.7,-2.9,.7,Z4);dotpad(78.75-.0,79.05,-8.4,-4.2,Z4);dotpad(CB+1.4,CB+1.7,-8.4,-4.2,Z4)
T0=Ci(-139.06,-129.78);ZP.tactile(B,[(C(*a),C(*b)) for a,b in((T0,(T0[0],-14.)),((T0[0],-14.),(81.9,-14.)),((81.9,-14.),(81.9,-.2)),((81.9,-.2),(79.35,-.2)))],Z4)            # 오에도선 구역의 점자블록과 이어짐
put(1,'bins_2',85.,-4.6,'E',Z4);PP.place(B,'cone',*C(95.4,5.0),0,Z4);SOL[1].append(box_(95.21,95.59,4.81,5.19))
# 에스컬레이터 D(동쪽)와 C(서쪽): 지하 1층까지. 멈춘 상태로 걷는다
def bank(s0,sw,ex):
    e=s0+LE
    for c in DL:escal(s0,1,c,Z1,Z4,.5,.265)
    lo=lambda q:Z1-max(0,q-s0)*.57735-.55;top=lambda q:(H1 if q<sw else -.40-(q-sw)*(Z4+H4+.40)/(sw-e)*-1)
    for n,h in((WD[0],1),(WD[1],-1)):
        for a,b in((s0,sw),(sw,e)):
            if h>0 or a>=sw:slope_wall('zn_rib1' if h>0 and a<sw else 'zn_rib1',a,b,n,h,lambda q:lo(q)-.02,lambda q:H1 if b==sw else top(q+1e-6),.14,.3534,Z4)
            else:slope_wall('zn_rib1',a,b,n,h,lambda q:lo(q)-.02,lambda q:-.02,.14,.3534,Z4)
    for p,q in split((sw,0),(e,0),3.):
        z=lambda v:-.40+(v-sw)*(Z4+H4+.40)/(e-sw);q4('zn_slope',[(p[0],WD[0],z(p[0])),(q[0],WD[0],z(q[0])),(q[0],WD[1],z(q[0])),(p[0],WD[1],z(p[0]))],(0,0,-1),.12,None,1.2)
        for n in(-7.06,-5.54):m=(p[0]+q[0])/2;zz=z(m);d=np.array([1,0,(Z4+H4+.40)/(e-sw)]);d/=np.linalg.norm(d);A=np.array([m,n,zz-.02]);q4('zn_white',[A-d*1.2+[0,-.16,0],A+d*1.2+[0,-.16,0],A+d*1.2+[0,.16,0],A-d*1.2+[0,.16,0]],(0,0,-1),.12);[B.tube('tube',M([A-d*1.12+[0,o,-.04],A+d*1.12+[0,o,-.04]]),.017,8) for o in(-.07,.07)];[LAMPS.append((*M(A+d*k+[0,0,-.12]),8)) for k in(-.6,.6)]
    q4('zn_rib1',[(sw,WD[0],-.42),(sw,WD[1],-.42),(sw,WD[1],0.),(sw,WD[0],0.)],(-1,0,0),.12,None,.3534)
    for n,h in((WD[0],1),(WD[1],-1)):                                                     # 옆벽 틈을 가리는 덮개와 벽등
        for p,q in split((s0-.02,n),(e,n),3.):zz=lambda v:Z1-max(0,v-s0)*.57735+.90;q4('zn_grey',[(p[0],n,zz(p[0])),(q[0],n,zz(q[0])),(q[0],n+h*.06,zz(q[0])),(p[0],n+h*.06,zz(p[0]))],(0,0,1))
    for v in np.arange(sw+1.,e-1,4.5):sconce(v,WD[0],'N',Z1-(v-s0)*.57735+1.55)
    # 요철 유리 띠
    for p,q in split((s0-1.6,0),(sw+1.2,0),2.4):F_=[(p[0],WD[0]+.02,1.18),(q[0],WD[0]+.02,1.18),(q[0],WD[0]+.02,2.12),(p[0],WD[0]+.02,2.12)];q4('zn_relief',F_,(0,1,0),.12,None,(2.4,.94),False,1.18)
bank(DS_,57.,0);bank(CS_,75.6,0)
# C 아래쪽: 홀 천장보다 낮게 내려온 밑면과 옆벽
OUT[1]=ALL4.difference(HW).difference(unary_union([box_(86.6-T,97.2,-3.1,.9+T)]))
OUT[1]=unary_union([OUT[1],box_(97.2-(RUN-SC-.1),97.25,-3.1+SW,.9-SW),box_(68.1+SC+.1,78.75,-2.1+SW,3.1-SW),box_(121.95,132.6-SC-.1,-3.1+SW,-.98),box_(121.95,132.6-SC-.1,.98,3.1-SW)]).buffer(.003,join_style=2)
OUT[1]=OUT[1].difference(unary_union([box_(DB-.1,DB+1.15,*WD),box_(CB-.1,CB+1.15,*WD)]))     # 에스컬레이터 끝의 좁은 발판은 걷기로만 검사
if TMP:wall('zn_tmp_wall',q0,q1,Z4,Z4+2.6,(0,1),.14,1.2)
else:R_=M([(q0[0],q0[1]+.1,Z4),(q1[0],q1[1]+.1,Z4),(q1[0],q1[1]-.1,Z4),(q0[0],q0[1]-.1,Z4)]);B.col.append(np.array([R_[[0,1,2]],R_[[0,2,3]]]))      # 오에도선 구역과 만나는 선의 바닥 틈을 메우는 보이지 않는 받침
# ==================== 지하 1층 개찰구 안쪽
part(2)
GA0,GA1=Ci(-141.8,-101.7),Ci(-152.8,-105.2);GB0,GB1=Ci(-153.2,-106.5),Ci(-155.8,-113.3);print('개찰구 선',GA0,GA1,GB0,GB1)    # 확인: 실내지도
NW=7.5;U1=1.6
HALL1=Polygon([(40.,NW),(GA0[0],NW),GA0,GA1,GB0,GB1,(76.,1.6),(76.,-3.95),(68.2,-3.95),(68.2,-8.65),(57.,-8.65),(57.,-3.95),(49.6,-3.95),(49.6,-8.65),(41.,-8.65),(41.,-3.0),(41.,2.6),(40.,2.6)])
UP=box_(33.,38.0,-8.65,2.6);ST1=box_(38.0,41.0,-.4,2.6)                                          # 북동쪽 짧은 계단과 위쪽 홀(추정)
flat('zn_floor1',HALL1,0.,True,.09,6.4,True);flat('zn_floor1b',UP,U1,True,.12,6.4,True)
WELL=unary_union([box_(49.6,57.,*WD),box_(68.2,75.6,*WD)])
flat('zn_ceil1',unary_union([HALL1,WELL.intersection(box_(0,76,-9,0)),box_(38.,41.02,-8.65,2.6)]).buffer(.002,join_style=2),H1,False,.12,1.2);flat('zn_slope',UP,U1+2.5,False,.14,1.2)
def w1(s,n,a,b):
    p=np.array([a,b]);on=lambda q,r:np.abs(cr(r-q,p-q)/np.hypot(*(r-q))).max()<.05
    if on(np.array(GA0),np.array(GA1)) or on(np.array(GB0),np.array(GB1)):return None
    if abs(n+3.95)<.02 and(49<s<57.1 or 68<s<76):return None
    if n<-3.9 and(abs(s-49.6)<.03 or abs(s-68.2)<.03 or abs(s-57.)<.03):return None
    if abs(s-41.)<.02:return None
    if abs(n-NW)<.02 or abs(s-40)<.02:return('zn_white',1.)
    if s>66:return('zn_white',1.)
    return('zn_rib1',.3534)
ringwalls(HALL1,0.,H1,w1,.11)
# 동쪽: 주황 벽돌 벽(1.3m)과 난간, 그 뒤의 높은 홀, 계단 10단
wall('zn_obrick',(41.,-8.65),(41.,-.4),0,1.36,(1,0),.09,(1.26,1.2));bx('zn_nose',40.86,41.03,-8.65,-.4,1.36,1.42,'WET',.1);wall('zn_obrick',(38.,-.4),(41.,-.4),0,1.62,(0,1),.09,(1.26,1.2));wall('zn_obrick',(38.,-8.65),(38.,-.4),0,U1,(1,0),None,(1.26,1.2),False)
flat('zn_floor1b',box_(38.,40.88,-8.65,-.42),U1,True,.14,6.4,True);[wall('zn_rib1',(38.,n),(41.,n),0,U1+2.5,(0,h),.12,.3534) for n,h in((-8.65,1),(2.6,-1))];wall('zn_obrick',(41.,-.4),(41.,-.38),0,1.4,(1,0))
q4('zn_rib1',[(38.,-8.65,H1),(38.,2.6,H1),(38.,2.6,U1+2.5),(38.,-8.65,U1+2.5)],(-1,0,0),.14,None,.3534)
nr=10;t1=.30
for i in range(nr):
    z=i*.16;s=41.-i*t1;q4('zn_nose',[(s,-.4,z),(s,2.6,z),(s,2.6,z+.16),(s,-.4,z+.16)],(1,0,0),.10);q4('zn_grey',[(s,-.4,z+.16),(s-t1,-.4,z+.16),(s-t1,2.6,z+.16),(s,2.6,z+.16)],(0,0,1),.10);q4('zn_black',[(s-.02,-.38,z+.163),(s-.06,-.38,z+.163),(s-.06,2.58,z+.163),(s-.02,2.58,z+.163)],(0,0,1),sub=(1,4))
R_=M([(41.+t1,-.4,0),(41.+t1,2.6,0),(38.0+t1,2.6,U1),(38.0+t1,-.4,U1)]);B.col.append(np.array([R_[[0,1,2]],R_[[0,2,3]]]));R_=M([(38.0+t1,-.4,U1),(38.0+t1,2.6,U1),(37.9,2.6,U1),(37.9,-.4,U1)]);B.col.append(np.array([R_[[0,1,2]],R_[[0,2,3]]]))
[q4('zn_white',[(41.05,n,-.02),(38.,n,-.02),(38.,n,U1),(41.05,n,0.)],(0,k,0)) for n in(-.4,2.6) for k in(-1,1)];rail([(41.4,0),(41.3,0),(38.3,U1),(37.8,U1)],2.6,-1);rail([(41.4,0),(41.3,0),(38.3,U1),(37.8,U1)],-.4,1)
for s0,n0,s1,n1 in((40.94,-8.6,40.94,-.42),(38.3,-.44,40.94,-.44)):
    for z in(.0,.95):B.tube('steel',M([(s0,n0,U1+.05+z if z else 1.5),(s1,n1,U1+.05+z if z else 1.5)]),.02,8)
    for q in np.linspace(0,1,int(np.hypot(s1-s0,n1-n0)/.14)):B.tube('steel',M([(s0+(s1-s0)*q,n0+(n1-n0)*q,1.45),(s0+(s1-s0)*q,n0+(n1-n0)*q,U1+1.)]),.008,5)
    solid((s0,n0),(s1,n1),0,U1+1.8)
for a,b,h in(((33.,-8.65),(33.,2.6),(1,0)),((33.,-8.65),(38.,-8.65),(0,1)),((33.,2.6),(38.,2.6),(0,-1))):wall('zn_white',a,b,U1,U1+2.5,h,.13)
F=FR(33.,-3.,'W',U1);F.box('steel',-2.3,2.3,-.08,0,0,2.35,'xXyZ');F.box('shutterw',-2.2,2.2,-.10,-.08,0,2.25,'y',res=.12,uvm=1.92);put(2,'vending_white',36.,-8.63,'N',U1);put(2,'vending_white',37.2,-8.63,'N',U1);prop('cone',36.6,-7.3,'N',U1,False);SOL[2].append(box_(36.3,36.9,-7.6,-7.0))
# 구멍 둘레: D와 C의 북쪽 난간벽(윗면 화분과 전광판), 서쪽 끝 벽
for s0,sw in((DS_,57.),(CS_,75.6)):
    if s0==DS_:
        bx('zn_rib1',s0+.0,sw+.12,-3.95,-3.77,0,1.02,'WENS',.10,.3534,True);bx('zn_nose',s0-.03,sw+.15,-3.98,-3.74,1.02,1.07,'WENST',.1);bx('zn_rib1',sw,sw+.12,-8.65,-3.95,0,1.02,'WE',.10,.3534,True);bx('zn_nose',sw-.02,sw+.15,-8.65,-3.95,1.02,1.07,'WET',.1)
        F=FR(s0+2.2,-3.96,'S',0);F.quad('zn_atlit',(-1.35,-.03,.30),(2.7,0,0),(0,0,.57),uv=AZ['led'],sub=(5,2));F.box('blackm',-1.38,1.38,-.028,0,.27,.90,'xXyzZ')
        for v in(1.2,3.4,5.6):
            c=C(s0+v,-3.86);PR.Fr(B,c,(0,-1)).lathe('zn_white',0,0,[(.10,1.07),(.14,1.32),(.001,1.32)],16);r_=np.random.default_rng(int(v*10))
            for _ in range(90):w=r_.normal(0,1,3);w/=np.linalg.norm(w);g=np.array([c[0],c[1],1.62])+w*np.array([.24,.24,.30])*r_.uniform(.3,1);u=np.cross(w,r_.normal(0,1,3));u/=np.linalg.norm(u);k=np.cross(w,u);V=np.array([g-u*.07-k*.03,g+u*.07-k*.03,g+u*.02+k*.08]);B.addfix('leaf',V,np.tile(w,(3,1)),V[:,:2],[[0,1,2]])
    else:wall('zn_rib1',(68.2,-3.95),(76.,-3.95),0,H1,(0,1),.12,.3534);wall('zn_rib1',(68.2,-3.95),(75.6,-3.95),0,H1,(0,-1),.12,.3534);wall('zn_rib1',(75.6,-8.65),(75.6,-3.95),-.02,H1,(-1,0),.12,.3534);wall('zn_rib1',(68.2,-8.65),(75.6,-8.65),0,H1,(0,1),.2,.3534,False) if 0 else None
    # 승강구 위의 가로 들보와 진입 금지 표시, 앞의 안내 울타리
    n0,n1=WD;bx('zn_dark',s0-.55,s0-.35,n0,-3.95,2.02,2.34,'WENSTD',.12,.3534)
    for v in(-3.95-.06,-5.54,-7.06):bx('zn_dark',s0-.48,s0-.42,v-.03,v+.03,2.34,H1,'WENS')
    for c,k in zip(DL,('go','noent','noent')):F=FR(s0-.55,c,'E',0);F.box('blackm',-.17,.17,-.03,0,2.05,2.31,'xXyzZ');sign(F,k,0,2.06,.24 if k!='go' else .40,.24,-.034,True)
    q4('zn_plate',[(s0-3.2,n0+.02,.004),(s0-1.3,n0+.02,.004),(s0-1.3,n1-.02,.004),(s0-3.2,n1-.02,.004)],(0,0,1),.10,None,.5)
    for v in(-5.54,-7.06):
        F=FR(s0-1.62,v,'S',0)
        for x in(-.38,.38):F.box('steel',x-.03,x+.03,-.03,.03,0,.92,'xXyY')
        for z in(.12,.5,.90):F.box('steel',-.38,.38,-.025,.025,z-.03,z+.03,'yYzZ')
        F.box('steel',-.41,.41,-.05,.05,0,1.,'',collide=True);SOL[2].append(box_(s0-2.05,s0-1.05,v-.08,v+.08))
# 네모 기둥: 청동빛 세로줄 금속(0.9m), 격자는 승강장과 같음
P1=[(43.65,-2.48,.50,.98),(49.6,-3.1,.50,.75),(43.55,4.,.45,.45),(49.85,4.,.45,.45),(56.15,4.,.45,.45),(62.45,4.,.45,.45),(62.45,-3.4,.45,.45)]
for i,(s,n,a,b) in enumerate(P1):
    bx('zn_rib1',s-a,s+a,n-b,n+b,.12,H1,'WENS',.09,.3534,True);bx('steel',s-a-.02,s+a+.02,n-b-.02,n+b+.02,0,.12,'WENST');SOL[2].append(box_(s-a,s+a,n-b,n+b))
    for d,q,w in(('W',s+a,b),('E',s-a,b),('N',n+b,a),('S',n-b,a)):
        k={0:{'W':'pB','N':'l4'},1:{'E':'note','N':'l5','W':'bC'},2:{'S':'note','W':'l4'},3:{'S':'colE','W':'l5','E':'p1'},4:{'S':'colE','E':'l4','W':'note'},5:{'E':'pB','S':'bC','N':'info'},6:{'N':'bC','E':'bC','W':'note'}}[i].get(d)
        if k is None:continue
        h={'pB':1.25,'bC':1.25,'note':.55,'l4':1.55,'l5':1.55,'colE':2.0,'p1':1.1,'info':1.1}[k];w_=h*(AZ[k][2]-AZ[k][0])*2/(AZ[k][3]-AZ[k][1]);z={'colE':.3,'note':1.2}.get(k,.62);p=(q,n) if d in 'WE' else (s,q);onwall(*p,d,k,z,min(w_,2*w-.1),h,th=.012)
# 문 모양 들보(사진: 에스컬레이터 앞과 넓은 홀 사이)
bx('zn_rib1',41.3,41.5,-8.65,-1.5,2.2,H1,'WED',.10,.3534)
hang(47.9,-1.75,'S','exit',3.1,.485,2.08,H1)
for s in(45.,48.4):hang(s,-6.,'W','oedo',1.6,.28,2.2,H1) if 0 else None
hang(52.6,1.2,'W','plat',2.8,.37,2.1,H1);hang(60.,.2,'E','exit',2.8,.44,2.08,H1,'plat');hang(66.,-6.2,'E','plat',2.4,.32,2.2,H1,'exit') if 0 else None;hang(47.6,2.2,'W','exitg',.62,.28,2.25,H1)
F=FR(61.6,7.2,'N',0);F.box('blackm',-2.75,2.75,-.08,.08,1.92,2.52,'xXyYzZ');sign(F,'dep5',-1.45,1.95,1.32,.54,-.084,True);sign(F,'dep4',1.45,1.95,1.32,.565,-.084,True);sign(F,'station',0,2.1,1.2,.25,-.084,True)
for x in(-2.2,0,2.2):F.box('blackm',x-.03,x+.03,-.03,.03,2.52,H1,'xXyY')
# 등: 두 줄씩 드문드문
for s in np.arange(42.2,75,3.7):
    for n in(-1.4,1.7,5.6):
        if Polygon(HALL1.exterior).buffer(-.3).contains(Point(s,n)) and s>41.6:lamp(s,n,H1,kind=(8,2,2))
for s in np.arange(57.6,67,3.7):lamp(s,9.,H1,kind=(8,2,2))
for s,n in((42.8,-6.2),(46.2,-7.2),(46.2,-5.),(52.,-7.2),(52.,-5.),(55.6,-6.2),(59.,-5.),(59.,-7.4),(62.8,-6.2),(66.4,-7.4),(66.4,-5.),(70.4,-6.3),(73.8,-6.3)):lamp(s,n,H1,kind=(8,2,2))
for s,n in((35.5,-6.6),(35.5,-3.),(35.5,.6),(39.3,-5.)):lamp(s,n,(U1+2.5) if s<38 else H1)
for i,(s,n) in enumerate(((44.4,.2),(51.,3.),(58.,-1.),(64.5,3.),(70.,-1.),(54.,6.2),(64.,-5.),(45.4,-6.))):grille(s,n,H1);c=C(s+1.4,n+.5);PR.smoke(B,c[0],c[1],H1);c=C(s-1.3,n-.6);(PR.speaker if i%2 else PR.cctv)(B,c[0],c[1],H1)
# 북쪽 벽: 광고판(지어낸 것), 창구
for i,s in enumerate((43.2,44.4,45.6,46.8)):onwall(s,NW,'S','p%d'%(i%3),.72,1.03,1.456)
onwall(41.4,NW,'S','p3',1.0,.66,.71);onwall(48.8,NW,'S','map',.85,1.9,1.31);onwall(51.4,NW,'S','note',.95,.7,.93);onwall(40.,5.,'W','map',.85,2.1,1.45);onwall(40.,3.3,'W','info',.7,.98,1.38)
F=FR(54.,NW,'S',0);F.box('steel',-1.3,1.3,-.05,0,.95,2.05,'xXyzZ');F.quad('glass',(-1.2,-.054,1.05),(2.4,0,0),(0,0,.9));F.box('steel',-1.35,1.35,-.28,0,.90,.95,'xXyzZ');sign(F,'staff',0,2.12,1.0,.41,-.03,True)
onwall(41.02,-6.,'W','p2',.15,.8,1.13) if 0 else None;onwall(76.,-1.,'E','map',.85,2.0,1.38);onwall(61.5,-8.65,'N','bC',.7,1.0,1.385);onwall(59.2,-8.65,'N','info',.6,1.05,1.48);onwall(44.,-8.65,'N','pB',.45,1.05,1.45);onwall(65.,-8.65,'N','p2',.7,1.03,1.456);onwall(42.2,-8.65,'N','note',1.2,.4,.53)
c=C(42.1,-5.3);PR.Fr(B,c,(0,-1)).lathe('bluem',0,0,[(.12,0),(.17,.30),(.001,.30)],16);B.tube('wood',np.array([[c[0],c[1],.3],[c[0]+.04,c[1],.8],[c[0],c[1]+.05,1.2]]),.018,8);r_=np.random.default_rng(3);SOL[2].append(box_(41.9,42.3,-5.5,-5.1));B.col.append(np.array([M([(41.9,-5.5,0),(42.3,-5.1,0),(42.3,-5.1,1.4)]),M([(41.9,-5.1,0),(42.3,-5.5,0),(42.3,-5.5,1.4)])]))
for _ in range(150):w=r_.normal(0,1,3);w/=np.linalg.norm(w);g=np.array([c[0],c[1],1.35])+w*np.array([.42,.42,.40])*r_.uniform(.3,1);u=np.cross(w,r_.normal(0,1,3));u/=np.linalg.norm(u);k=np.cross(w,u);V=np.array([g-u*.08-k*.04,g+u*.08-k*.04,g+u*.02+k*.10]);B.addfix('leaf',V,np.tile(w,(3,1)),V[:,:2],[[0,1,2]])
put(2,'info_stand',55.2,NW-.35,'S',0) if 0 else None;put(2,'bins_2',56.9,-1. if 0 else -8.63,'N',0) if 0 else None
for s,n,d in((51.6,1.8,'E'),(56.6,1.8,'E'),(61.4,1.8,'E'),(46.7,-.6,'S')):onfloor('stick',s,n,d,0,2.4,.5)
_c=lambda *q:[(C(*a),C(*b)) for a,b in q];ZP.tactile(B,_c(((58.2,9.),(58.2,2.9)),((42.,2.9),(66.8,2.9)),((46.75,2.9),(46.75,-6.2)),((64.2,2.9),(64.2,-6.2)),((64.2,-6.2),(65.2,-6.2))),0.,pads=_c(((46.75,-7.9),(46.75,-4.5)),((65.35,-7.9),(65.35,-4.5))));dotpad(46.0,46.3,-8.5,-4.1,0) if 0 else None;dotpad(41.35,41.65,-.3,2.5,0)
# ---------- 개찰기: 은색 몸통, IC 전용은 분홍, 위쪽은 보라·파랑 불빛
def machine(F,pk,ends,col=True,w=.11,L=1.72):
    F.box('steel',-w,w,.10,L-.10,.10,.92,'xX',res=.12);F.box('blackm',-w+.01,w-.01,.05,L-.05,0,.10,'xXyY')
    for y0,y1,sg in((0,.10,-1),(L-.10,L,1)):F.prism('zn_pinkg' if pk else 'steel',[(y0,.10),(y1,.10),(y1,1.0),(y0+.03 if sg<0 else y0,1.0 if sg>0 else .97),(y0,.80)] if sg<0 else [(y0,.10),(y1,.10),(y1,.80),(y1-.03,.97),(y0,1.0)],-w,w)
    top=[(.05,.98),(.22,1.03),(.5,1.06),(L-.5,1.06),(L-.22,1.03),(L-.05,.98)]
    for (a,za),(b,zb) in zip(top,top[1:]):
        for s in(-1,1):F.quad('zn_grey',(s*w,a if s>0 else b,.90),(0,(b-a)*s,0),(0,0,(za+zb)/2-.90))
        P=np.array([F.p((-w,a,za)),F.p((w,a,za)),F.p((w,b,zb)),F.p((-w,b,zb))]);n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n);B.addfix('zn_grey',P,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        for s in(-1,1):Q=np.array([F.p((s*w*.62,a,za+.006)),F.p((s*w*.98,a,za+.006)),F.p((s*w*.98,b,zb+.006)),F.p((s*w*.62,b,zb+.006))]);B.addfix('zn_violet' if pk else 'zn_blueg',Q,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    for y,sg in((-.004,1),(L+.004,-1)):
        F.quad('zn_atlit',(-.07*sg,y,.62),(.14*sg,0,0),(0,0,.14),uv=AZ['stop' if ends[0 if sg>0 else 1]=='x' else 'go']);F.quad('zn_at',(-.055*sg,y,.40),(.11*sg,0,0),(0,0,.16),uv=AZ['noent'])
        F.quad('blackm',(-.075,.16 if sg>0 else L-.40,1.045),(.15,0,0),(0,.24,.0))
    for y in(L*.5-.35,L*.5+.35):
        for s in(-1,1):F.box('zn_pinkg' if pk else 'zn_grey',min(s*w,s*(w+.17)),max(s*w,s*(w+.17)),y-.015,y+.015,.60,.84,'xXyYzZ')
    if col:F.box('steel',-w,w,0,L,0,1.25,'',collide=True)
LANE=[]
def gates(a,b,ks,nm):
    """a에서 b로 가는 선 위의 개찰기. ks: (선 위 거리, 분홍 여부)"""
    a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));m=np.array([-d[1],d[0]]);X=[M([(*(a+d*k),0)])[0,:2] for k,_ in ks]
    v=M([(*(a+m),0)])[0,:2]-M([(*a,0)])[0,:2]
    if (a+m)[1]<a[1]:v=-v
    for (k,pk),x in zip(ks,X):
        f=v/np.hypot(*v);F=PR.Fr(B,x+f*.86,f,0);machine(F,pk,'gx' if int(k*10)%3 else 'xg');q=a+d*k;SOL[2].append(Polygon([tuple(q+d*i*.13+m*j*.88) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]))
    for (k,pk),(k2,_) in zip(ks,ks[1:]):
        if k2-k>1.3:continue
        q=a+d*(k+k2)/2;LANE.append(tuple(q));x=M([(*q,0)])[0,:2];f=v/np.hypot(*v)
        for g,kk in((1,'ic' if pk else 'tk'),(-1,'exit')):F=PR.Fr(B,x,f*g,0);w=.52;F.box('zn_grey',-w/2-.01,w/2+.01,-.03,.03,2.12,2.39,'xXyYzZ');F.quad('zn_atlit',(-w/2,-.034,2.13),(w,0,0),(0,0,.25),uv=AZ[kk] if kk!='exit' else (AZ['exit'][0]+.026,AZ['exit'][1],AZ['exit'][0]+.105,AZ['exit'][3]),sub=(2,1))
        F.box('zn_grey',-.012,.012,-.012,.012,2.39,H1,'xXyY')
LA=np.hypot(GA1[0]-GA0[0],GA1[1]-GA0[1]);gates(GA0,GA1,[(1.7,0),(2.5,0),(3.3,0),(5.7,1),(6.86,1),(7.66,1),(8.46,1),(9.26,0),(10.06,0)],'A')
LB=np.hypot(GB1[0]-GB0[0],GB1[1]-GB0[1]);gates(GB0,GB1,[(1.2,0),(2.0,0),(2.8,1),(3.6,1),(4.4,1),(5.2,0),(6.0,0)],'B')
# 개찰구 줄의 기둥과 막음: 사진의 큰 기둥(첫 묶음과 둘째 묶음 사이), 양쪽 벽
def along(a,b,k):a,b=np.array(a),np.array(b);return a+(b-a)*k/np.hypot(*(b-a))
def bar(a,b,k0,k1,hw,z0,z1,mat,um=.3534):
    """개찰구 선을 따라 놓인 벽이나 기둥"""
    a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));m=np.array([-d[1],d[0]]);P=[a+d*k0-m*hw,a+d*k1-m*hw,a+d*k1+m*hw,a+d*k0+m*hw]
    for i in range(4):p,q=P[i],P[(i+1)%4];e=(p+q)/2-(a+d*(k0+k1)/2);wall(mat,p,q,z0,z1,tuple(e),.10,um)
    SOL[2].append(Polygon([tuple(p) for p in P]))
bar(GA0,GA1,0,1.36,.12,0,H1,'zn_white',1.);bar(GA0,GA1,3.72,4.95,.60,0,H1,'zn_rib1');bar(GA0,GA1,4.95,5.50,.03,0,1.02,'steel',1.);bar(GA0,GA1,10.38,LA+.2,.30,0,H1,'zn_rib1');bar(GB0,GB1,0,.90,.30,0,H1,'zn_rib1');bar(GB0,GB1,6.30,LB,.20,0,H1,'zn_rib1')
m=along(GA0,GA1,4.33);onwall(m[0],m[1]+.60,'N','station',1.75,.95,.20,True);onwall(m[0],m[1]+.60,'N','map',.95,.95,.655);onwall(m[0],m[1]-.60,'S','info',.7,.85,1.2);m=along(GA0,GA1,.68);onwall(m[0],m[1]+.12,'N','staff',1.9,.9,.37,True)
F=FR(m[0],m[1]+.12,'N',0);F.box('steel',-.55,.55,-.04,0,.95,1.75,'xXyzZ');F.quad('glass',(-.5,-.044,1.0),(1.,0,0),(0,0,.7))
F=FR(*along(GA0,GA1,7.6),'N',0) if 0 else None
if TMP:                                                                                   # 임시: 개찰구 바깥 약 8m(게이오몰 구역이 대신함)
    TP=Polygon([(GA0[0]-.0,GA0[1]),(GA0[0],GA0[1]+7.5),(76.5,GA0[1]+7.5),(80.,GB1[1]+1.5),(GB1[0]+.0,GB1[1]),GB0,GA1]);flat('zn_tmp_floor',TP,0,True,.12,3.6,True);flat('zn_tmp_ceil',TP,H1+.15,False,.14,2.4)
    gl=[(np.array(GA0),np.array(GA1)),(np.array(GB0),np.array(GB1)),(np.array(GA1),np.array(GB0))]
    def wt(s,n,a,b):
        for k,(p,q) in enumerate(gl):
            if max(abs(cr(q-p,v-p)/np.hypot(*(q-p))) for v in(a,b))<.02:return None if k<2 else None
        return('zn_tmp_wall',1.2)
    ringwalls(TP,0,H1+.15,wt,.14)
    for a,b in gl[:2]:wall('zn_slope',a,b,H1,H1+.15,tuple(np.array([-(b-a)[1],(b-a)[0]])*(1 if -(b-a)[1]*0+(b-a)[0]>0 else -1)),None,1.2,False)
    for s in np.arange(58,76,3.):
        for n in(13.,16.):
            if TP.buffer(-.6).contains(Point(s,n)):lamp(s,n,H1+.15)
    lamp(75.,8.,H1+.15);lamp(77.,6.,H1+.15)
OUT[2]=unary_union([HALL1,TP]) if TMP else HALL1
OUT[2]=unary_union([OUT[2],ST1,UP,box_(37.9,38.1,-.4,2.6)]).buffer(.003,join_style=2)
OUT[2]=OUT[2].difference(unary_union([box_(DS_-1.2,DS_+.1,*WD),box_(CS_-1.2,CS_+.1,*WD)]));OUT[2]=unary_union([OUT[2],box_(37.9,40.7,-8.65,-.65)]).buffer(.002,join_style=2);RSD[2]=[(U1,False,box_(33.,38.3,-8.65,2.6)),(U1,False,box_(38.2,40.75,-8.7,-.6)),(U1,True,box_(38.3,41.3,-.4,2.6))]
# ==================== 저장
json.dump(dict(DB=DB,CB=CB,q0=q0,q1=q1,GA0=GA0,GA1=GA1,GB0=GB0,GB1=GB1,lanes=LANE),open(D_+'/layout.json','w'))
ME=B.done()
for g in ME.values():g['v'][:,2]+=DZ
for c in B.charts:
    for a in c:
        if isinstance(a,np.ndarray) and a.ndim==3 and a.shape[-1]==3 and a is c[4]:a[...,2]+=DZ
LAMPS=[(l[0],l[1],l[2]+DZ,*l[3:]) for l in LAMPS]
nt=sum(len(g['f']) for g in ME.values());print('삼각형',nt,'조명',len(LAMPS),'라이트맵',[round(k/4096,2) for k in B.sys],'텍셀',sum(c[2]*c[3] for c in B.charts))
sr=lambda g:[np.array(orient(p).exterior.coords) for p in polys(swz(g))]
def notch(k,c):
    """H 계단으로 내려가는 트인 가장자리는 벽이 아니라서 밀기 검사에서 빠지게 0.5m보다 짧게 나눈다"""
    o=[]
    for a,b in zip(c,c[1:]):
        s=Ci(*((a+b)/2));m=int(np.ceil(np.hypot(*(b-a))/.45)) if k==1 and 93.2<s[0]<93.6 and -3.<s[1]<.8 else 1;o+=[a+(b-a)*i/m for i in range(m)]
    return np.array(o+[c[-1]])
def zone(k,fl):
    o=max(polys(swz(OUT[k])),key=lambda p:p.area);print('구역',k,'외곽 넓이',round(o.area,1),'떨어진 조각',[round(p.area,2) for p in polys(OUT[k])][1:]);o=orient(o);S=[a for g in SOL[k] for a in sr(g)]+[notch(k,np.array(r.coords)) for r in o.interiors]
    return dict(col=np.concatenate(COL[k])+[0,0,DZ],cols=[(*c[:3],c[3]+DZ) if len(c)>3 else c for c in CYL[k]],raised=[(fl+DZ,False,np.array(o.exterior.coords))]+[(z+DZ,sl,a) for z,sl,g in RSD[k] for a in sr(g)],solids=S,outline=np.array(o.exterior.coords))
Z=[zone(0,Z5),zone(1,Z4),zone(2,Z1)]
for m in ME:
    if m.split('|')[0].startswith('zn_floor1b'):pass
ZJ=json.load(open(D_+'/zones3.json'))
def lanes(g,o):
    """개찰구 통로마다 안(-1.7m)에서 밖(+1.7m)으로 나갔다 돌아오기"""
    r=[]
    for q in LANE:
        A=np.array(GA0),np.array(GA1);isA=q[1]>10;a,b=A if isA else (np.array(GB0),np.array(GB1));d=(b-a)/np.hypot(*(b-a));m=np.array([-d[1],d[0]]);m=m if m[1]>0 else -m
        if isA==g:q=np.array(q);r+=[[*(q-m*1.7),0],[*(q+m*(1.7 if TMP else -.35)),0],[*(q-m*1.7),0]]
    return r
P5=lambda *k:[[a,b,Z5] for a,b in k];P4=lambda *k:[[a,b,Z4] for a,b in k];P1_=lambda *k:[[a,b,0.] for a,b in k]
R5=P5((27.5,0),(27.5,-4.8),(1.2,-4.8),(8,-4.8),(8,0),(8,4.8),(1.2,4.8),(27.5,4.8),(45,4.8),(45,0),(45,-4.8),(66.8,-4.8),(66.8,-.8),(78.4,-.8),(66.8,-.8),(66.8,1.8),(78.4,1.8),(66.8,1.8),(66.8,4.8),(85.6,4.8),(85.6,-1.1),(97.,-1.1),(85.6,-1.1),(85.6,-4.8),(102.5,-4.8),(102.5,-1),(118,-1),(121.5,-4.8),(134.5,-4.8),(134.5,-2),(122.2,-2),(134.5,-2),(134.5,0),(122.2,0),(134.5,0),(134.5,2),(122.2,2),(134.5,2),(134.5,-1.),(190.7,-1.),(190.7,-4.8),(208.8,-4.8),(208.8,4.8),(45,4.8),(27.5,4.8),(27.5,0))
def updn(b,t,z0,z1):return sum(([[b,n,z0],[t,n,z1],[b,n,z0]] for n in DL),[])
R4=P4((100,2.2),(119.6,1),(119.6,-1.5),(112.5,-1.5),(107.5,-6.3),(CB+2.3,-6.3))+updn(CB+2.3,67.2,Z4,0.)+P4((CB+2.3,-6.3),(103,-1.2),(100,2.2),(82,2.1),(80.6,0),(81.2,-6.3),(DB+2.2,-6.3))+[[DB+2.2,DL[0],Z4],[48.6,DL[0],0.],[DB+2.2,DL[0],Z4],[DB+2.2,DL[1],Z4],[48.6,DL[1],0.],[DB+2.2,DL[1],Z4],[DB+2.2,DL[2],Z4],[48.6,DL[2],0.],[DB+2.2,DL[2],Z4]]+P4((81.4,-10.5),(81.4,-14.5),(62.5,-14.5),(62.5,-16.3),(62.5,-14.5),(81.4,-14.5),(81.4,0),(84,2.1),(100,2.2))
R1=P1_((53,.4),(46.7,.4),(46.7,-5.9),(42.8,-7.6),(46.7,-5.9),(46.7,.6),(42.3,1.))+[[36.,1.,U1],[36.,-5.6,U1],[36.,1.,U1]]+P1_((42.3,1.),(42.3,5.8),(53,6.2))+lanes(True,1)+P1_((60,6.4),(59.4,0),(59.8,-6.2),(65.6,-6.3),(59.8,-6.2),(59.4,-.6),(71.8,-.4),(74.4,-2.6),(71,0.))+lanes(False,1)+P1_((66.,.6),(53,.4))
TOUR=P1_((53,.4),(46.7,.4),(46.7,-6.3),(48.2,-6.3))+P4((DB+2.2,-6.3),(81.2,-6.),(81.2,-.8))+P5((66.8,-.8),(66.8,-4.8),(85.6,-4.8),(85.6,-1.1))+P4((98.4,-1.1),(100,1),(112,1),(121,-2.))+P5((134.5,-2.),(134.5,2.))+P4((120.8,2.),(112,1),(107.5,-6.3),(CB+2.3,-6.3))+P1_((66.6,-6.3),(59.8,-6.2),(59.4,0),(53,.4))
def fine(r):
    o=[r[0]]
    for a,b in zip(r,r[1:]):
        m=max(1,int(np.ceil(np.hypot(a[0]-b[0],a[1]-b[1])/12.)));o+=[[a[i]+(b[i]-a[i])*k/m for i in range(3)] for k in range(1,m+1)]
    return o
for j,r in zip(ZJ,(R5,R4,R1)):j['route_sn']=fine(r)
json.dump([[float(C(p[0],p[1])[0])+120,p[2]+DZ,-(float(C(p[0],p[1])[1])-200)] for p in fine(TOUR)],open(D_+'/tour.json','w'))
env=[(*C(14.3,-2.),Z5+1.6+DZ),(*C(100.,2.4),Z4+1.6+DZ),(*C(53.,.4),1.6+DZ)]
for j,e in zip(ZJ,env):j['env']=[float(v) for v in e];j['route']=[[*map(float,C(p[0],p[1])),p[2]+DZ] for p in j.pop('route_sn')]
pickle.dump(dict(mesh=ME,charts=B.charts,lamps=LAMPS,**Z[0],zones=Z[1:],tri=(nt,0),zj=ZJ,envs=[(e[0],e[1],e[2]) for e in env]),open(os.environ.get('WORK','/tmp/w')+'/all.pkl','wb'))
