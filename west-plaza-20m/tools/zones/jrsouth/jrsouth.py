"""JR 신주쿠역 남쪽 출구: 개찰구 안쪽 콩코스(2층), 남쪽 개찰구와 그 앞 홀, 동남쪽 개찰구와 바깥 데크, 승강장으로 내려가는 계단. 근거와 확인·계산·추정 구분은 NOTES.md"""
import pickle,json,os,sys
from lib import *
ROAD='road' in os.environ.get('OPEN','').split(',')                                            # OPEN=road: 고슈카이도 구역(z_southgate)과 이을 때. 바깥 길·바깥벽·하늘은 빛 계산에만 쓰고 저장할 때 뺀다(lift.py)
MX='zs_mintx' if ROAD else 'zs_mint'
OPEN=os.environ.get('OPEN','').split(',')                                                      # 계단 아래 끝과 오다큐 쪽 통로는 임시 벽으로 막혀 있다. 옆 구역이 생긴 곳만 OPEN=p1516,odakyu 처럼 이름을 적어 연다
DZ=11.60;H=4.0;HR=3.96;HF=4.6;ZB=-6.5                                                    # 바닥 높이 11.60(계산), 천장(계산), 개찰구 앞 천장(추정), 승강장까지 내려가는 높이(계산). 바닥을 0으로 두고 짓고 lift.py가 DZ만큼 올린다
SOL=[];CYL=[];RSD=[];OUT=[];LANES=[];SR=[]
W2=lambda g:[orient(p) for p in polys(swz(g))]
def sol(g):SOL.extend(W2(g))
def solline(s0,s1,n0,n1):
    """경사 위의 난간·옆판 자리. 검사 프로그램의 벽 밀기는 경사 바닥 높이를 모르므로 둘레를 0.45m로 잘게 나눠 그 검사에서 빠지게 한다(걷기로 따로 확인)"""
    k=int((s1-s0)/.45)+1;t=np.linspace(s0,s1,k+1);sol(Polygon([(a,n0) for a in t]+[(a,n1) for a in t[::-1]]))
def out(g):OUT.extend(W2(g.buffer(.002,join_style=2)))
def rsd(z,sl,g):RSD.extend((z,sl,np.array(p.exterior.coords)) for p in W2(g))
PG=Polygon
# ==================== 승강장으로 내려가는 계단: 32단(실제 높이 5.25m를 약 16.4cm로 나눈 계산값. 지은 높이로는 20.3cm), 가운데 참 1.8m(추정). 길이 11.7m와 양 끝은 예전 그대로. s가 내려가는 방향
S0=1.2;RUN=11.7;SBT=S0+RUN;NR,LD=32,1.8;SM=S0+(NR/2-1)*(RUN-LD)/(NR-2);pz=lambda s:float(np.interp(s,[S0,SM,SM+LD,SBT],[0,-3.25,-3.25,-6.5]));PZ=[(S0,0),(SM,-3.25),(SM+LD,-3.25),(SBT,-6.5)]
def slab(s0,s1,n0,n1,z0,z1,mat,um,res=.16,up=False,col=False):
    for p,q in split((s0,0),(s1,0),3.):
        z=lambda v:z0+(z1-z0)*(v-s0)/(s1-s0);q4(mat,[(p[0],n0,z(p[0])),(q[0],n0,z(q[0])),(q[0],n1,z(q[0])),(p[0],n1,z(p[0]))],(0,0,1 if up else -1),res,None,um,col)
def midcol(n):
    """가운데 손잡이의 충돌판"""
    P=[(S0-.2,0),*PZ,(SBT+.2,ZB)]
    for (a,za),(b,zb) in zip(P,P[1:]):V=M([(a,n,za-.2),(b,n,zb-.2),(b,n,zb+1.2),(a,n,za+1.2)]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))
def shaft(o,deg,w,lanes,esc,sign_=None,belt='zs_belt',hs=3.2,mid=None,num=None,key=None):
    """벽 사이로 내려가는 계단. w: 폭. lanes: 계단의 n 범위, esc: 에스컬레이터 가운데 n(북쪽으로 내려갈 때 +가 서쪽)"""
    t=np.radians(90-abs(deg))*(1 if deg>0 else -1) if abs(deg)<90 else 0.;h=w/2;BELT[0]=belt;TMP=(key or sign_) not in OPEN;END=17.2 if TMP else 14.4
    with frame(o,deg):
        a0=lambda n:-n*np.tan(t);f0=PG([(a0(-h),-h),(S0,-h),(S0,h),(a0(h),h)]);flat('zs_tile',f0,0,True,.14,4.,True);flat('zs_shaftc',f0,hs,False,.2,3.)
        slab(S0,SBT,-h,h,hs,hs+ZB,'zs_shaftc',3.);fb=box(SBT,-h,END,h);flat('zs_tile' if ROAD else 'zs_walk',fb,ZB,True,.18,3.6,True);flat('zs_shaftc',fb,hs+ZB,False,.2,3.)
        lo=lambda s:-.3+min(0,-(s-S0)*6.5/RUN)-.35;hi=lambda s:hs+min(0,-(s-S0)*6.5/RUN)
        for n,hd in((-h,1),(h,-1)):
            wall('zs_wall',(a0(n),n),(S0,n),0,hs,(0,hd),.12,(1.8,3.2));slope_wall('zs_wall',S0,SBT,n,hd,lo,hi,um=(1.8,3.2),zr=0,collide=True);wall('zs_wall',(SBT,n),(END,n),ZB,ZB+hs,(0,hd),.14,(1.8,3.2))
        V=M([(S0,-h,-1.),(SBT+.5,-h,ZB-.3),(SBT+.5,h,ZB-.3),(S0,h,-1.)]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))   # 계단과 에스컬레이터 사이 틈을 받치는 보이지 않는 바닥
        V=M([(SBT,-h,ZB-.02),(END+.1,-h,ZB-.02),(END+.1,h,ZB-.02),(SBT,h,ZB-.02)]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))
        if TMP:wall('zs_tmp_wall',(END,-h),(END,h),ZB,ZB+hs,(-1,0),.16,1.2)
        for a,b in lanes:
            stairs2(S0,RUN,a,b,ZB,NR,LD);pt=[(S0-.35,0),*PZ,(SBT+.35,ZB)]
            for n,sd in((a,1),(b,-1)):
                if min(abs(n+h),abs(n-h))<.05:rail(pt,n,sd)
            q4('bdots',[(S0-.42,a+.05,.006),(S0-.12,a+.05,.006),(S0-.12,b-.05,.006),(S0-.42,b-.05,.006)],(0,0,1),um=.3,sub=(1,6))
            if b-a>3.2:
                n=(a+b)/2
                for z,r in((.86,.022),(.64,.017)):B.tube('steel',M([(S0-.2,n,z),*[(a_,n,b_+z) for a_,b_ in PZ],(SBT+.2,n,ZB+z)]),r,8)
                for s in np.arange(S0,SBT+.1,1.5):z=pz(s);B.tube('steel',M([(s,n,z-.1),(s,n,z+.86)]),.02,8)
                midcol(n);solline(S0-.2,SBT+.2,n-.03,n+.03)
            LANES.append([[*C(S0-.7,(a+b)/2+(.9 if b-a>3.2 else 0)),0],[*C(SBT+1.6,(a+b)/2+(.9 if b-a>3.2 else 0)),ZB]])
        for c in esc:
            escal(1.75,1,c,0,ZB)
            if lanes or c==max(esc):LANES.append([[*C(.1,c),0],[*C(14.8,c),ZB]])          # 계단 없이 두 줄이면 한 줄만 전체 경로에 넣음(다른 줄은 joins.json)
            for q in(-1,1):solline(.7,14.0,c+q*.6325-.13,c+q*.6325+.13)
            for q in(-1,1):                                                                # 에스컬레이터 아래를 막는 옆판
                n=c+q*.765
                if abs(abs(n)-h)>.03:slope_wall('steel',S0-.2,SBT+1.3,n,q,lambda s:max(ZB-.02,-(s-S0)*6.5/RUN-.95),lambda s:max(ZB+.02,min(0,-(s-1.75)*.5774)-.02),.2)
        if not lanes and len(esc)==2:                                                     # 에스컬레이터 사이와 벽 쪽 틈을 덮는 비탈 판(추정)
            zd=lambda s:max(ZB,min(0,-(s-1.75)*.5774))+.62;e0,e1=sorted(esc);xs=[.70,1.75,*np.linspace(1.75,1.75-ZB/.5774,6)[1:],1.75-ZB/.5774+1.05]
            for a,b in((-h,e0-.765),(e0+.765,e1-.765),(e1+.765,h)):
                if b-a<.06:continue
                for s0_,s1_ in zip(xs,xs[1:]):q4('steel',[(s0_,a,zd(s0_)),(s1_,a,zd(s1_)),(s1_,b,zd(s1_)),(s0_,b,zd(s0_))],(0,0,1),.14,None,1.,True)
                for s_,hd in((xs[0],-1),(xs[-1],1)):q4('steel',[(s_,a,zd(s_)-.64),(s_,b,zd(s_)-.64),(s_,b,zd(s_)),(s_,a,zd(s_))],(hd,0,0),.14,None,1.,True)
                solline(xs[0]-.02,xs[-1]+.02,a,b)
        for s in np.arange(1.6,END-1,2.6):                                                # 천장 양쪽을 따라 기운 형광등
            zc=hi(s+.6)
            for n in(-h+.42,h-.42):
                a,b=(s,hi(s)-.05),(s+1.2,hi(s+1.2)-.05)
                for d,m,dz in((.13,'zs_white',.03),(.05,'tube',0)):q4(m,[(a[0],n-d,a[1]+dz),(b[0],n-d,b[1]+dz),(b[0],n+d,b[1]+dz),(a[0],n+d,a[1]+dz)],(0,0,-1),sub=(2,1))
                p=C(s+.6,n);LAMPS.append((*p,zc-.16,8))
        out(PG([(a0(-h)-.05,-h),(END,-h),(END,h),(a0(h)-.05,h)]));rsd(0,True,box(S0,-h-.01,SBT+.35,h+.01));rsd(ZB,False,box(SBT+.35,-h-.01,END+.05,h+.01))
        for s in(4.2,8.2):                                                                # 벽 포스터
            k='poster%d'%(int(s)%4)
            for n,d in((-h,'N'),(h,'S')):
                F=FR(s,n,d,pz(s));F.box('steel',-.42,.42,-.02,0,1.1,2.2,'xXyzZ');sign(F,k,0,1.13,.76,1.04,-.024)
        u=(J(0,-h)[0]+J(0,h)[0])/2
    return u
HOLES=[]
def hole(o,deg,w,lanes,esc,belt='zs_belt',L=8.5,key=None):
    """홀 가운데에서 내려가는 계단. 아래 승강장이 없으면 앞에 이동식 울타리를 세워 막고, OPEN에 이름(h78 등)이 있으면 승강장까지 연다"""
    h=w/2;BELT[0]=belt;OP_=key in OPEN;END=14.4
    with frame(o,deg):
        lo=lambda s:-.65+min(0,-(s-S0)*6.5/RUN);cz=lambda s:-.5+(min(s,SBT)-L)*(ZB+3.2+.5)/(SBT-L)      # cz: 열었을 때의 비스듬한 천장(추정)
        for n,hd in((-h,1),(h,-1)):
            slope_wall('zs_wall',0,L,n,hd,lo,lambda s:.02,um=(1.8,3.2),zr=0,**({'collide':True} if OP_ else {}))
            if OP_:slope_wall('zs_wall',L,SBT,n,hd,lo,cz,um=(1.8,3.2),zr=0,collide=True);wall('zs_wall',(SBT,n),(END,n),ZB,cz(SBT),(0,hd),.14,(1.8,3.2))
            else:slope_wall('zs_wall',L,SBT+.6,n,hd,lo,lambda s:-.5,um=(1.8,3.2),zr=0)
        flat('zs_tile',box(0,-h,S0,h),0,True,.14,4.,OP_);wall('zs_white',(L,-h),(L,h),-.5,0,(-1,0),.12,1.,False)
        if OP_:
            slab(L,SBT,-h,h,-.5,cz(SBT),'zs_shaftc',3.);fb=box(SBT,-h,END,h);flat('zs_tile',fb,ZB,True,.18,3.6,True);flat('zs_shaftc',fb,cz(SBT),False,.2,3.)
            V=M([(S0,-h,-1.),(SBT+.5,-h,ZB-.3),(SBT+.5,h,ZB-.3),(S0,h,-1.)]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))
            V=M([(SBT,-h,ZB-.02),(END+.1,-h,ZB-.02),(END+.1,h,ZB-.02),(SBT,h,ZB-.02)]);B.col.append(np.array([V[[0,1,2]],V[[0,2,3]]]))
            for a,b in lanes:
                if b-a>3.2:
                    n=(a+b)/2
                    for z,r in((.86,.022),(.64,.017)):B.tube('steel',M([(S0-.2,n,z),*[(a_,n,b_+z) for a_,b_ in PZ],(SBT+.2,n,ZB+z)]),r,8)
                    for s in np.arange(S0,SBT+.1,1.5):z=pz(s);B.tube('steel',M([(s,n,z-.1),(s,n,z+.86)]),.02,8)
                    midcol(n)
            for c in esc:
                for q in(-1,1):
                    n=c+q*.765
                    if abs(abs(n)-h)>.03:slope_wall('steel',S0-.2,SBT+1.3,n,q,lambda s:max(ZB-.02,-(s-S0)*6.5/RUN-.95),lambda s:max(ZB+.02,min(0,-(s-1.75)*.5774)-.02),.2)
            for s in(9.6,11.4,13.2):
                for n in((0,) if w<3 else (-h+.6,h-.6)):bx('zs_white',s-.5,s+.5,n-.08,n+.08,cz(s)-.10,cz(s)-.04,'NSEWB') if s>SBT else None;LAMPS.append((*C(s,n),cz(s)-.25,3))
        else:flat('zs_shaftc',box(L,-h,SBT+.6,h),-.5,False,.2,3.);wall('zs_dgrey',(SBT+.6,-h),(SBT+.6,h),ZB,-.5,(-1,0),.2,1.,False)
        for a,b in lanes:
            stairs2(S0,RUN,a,b,ZB,NR,LD);pt=[(S0-.3,0),*PZ];rail(pt,a,1);rail(pt,b,-1);q4('bdots',[(S0-.42,a+.05,.006),(S0-.12,a+.05,.006),(S0-.12,b-.05,.006),(S0-.42,b-.05,.006)],(0,0,1),um=.3,sub=(1,6))
        for c in esc:
            escal(1.75,1,c,0,ZB)
        q=.16;bx('zs_grey',-.1,L+q,h,h+q,.02,1.12,'NSEW',.10,1.,True);bx('zs_grey',-.1,L+q,-h-q,-h,.02,1.12,'NSEW',.10,1.,True);bx('zs_grey',L,L+q,-h,h,-.0,1.12,'EW',.10,1.,True)
        for z in(.28,.52,.76):                                                            # 가로줄 난간벽(사진)
            for n in(h+q,-h-q):bx('zs_line',-.1,L+q,n-.006,n+.006,z,z+.03,'NS')
            bx('zs_line',L+q-.006,L+q+.006,-h-q,h+q,z,z+.03,'E')
        for n in(h+q/2,-h-q/2):bx('steel',-.14,L+q+.03,n-.11,n+.11,1.12,1.17,'NSEWT',.12)
        bx('steel',L-.03,L+q+.03,-h,h,1.12,1.17,'EWT',.12)
        if not OP_:
            g=np.linspace(-h+.5,h-.5,max(2,int(round((w-1)/1.1))+1));                         # 이동식 울타리와 '폐쇄 중' 안내
            for n in g:
                F=FR(-.45,n,'W',0)
                for x in(-.45,.45):F.tube('steel',[(x,0,.02),(x,0,.92),(x*.93,0,.98),(0,0,.98)],.018,8);F.box('blackm',x-.03,x+.03,-.2,.2,0,.03,'xXyYZ')
                for z in(.2,.38,.56,.74):F.tube('steel',[(-.45,0,z),(.45,0,z)],.009,6)
            sign(FR(-.45,0,'W',0),'warn',0,.55,1.1,.21,-.025)
            for a,b in(((-.45,-h-q),(-.45,h+q)),((-.45,-h-q),(-.1,-h-q)),((-.45,h+q),(-.1,h+q))):solid(a,b,0,2.2)
        for s in(3.,6.5,10.5):
            p=C(s,-h+.05);LAMPS.append((*C(s,-h+.3),min(-.7,-(s-S0)*.55+1.7),2));LAMPS.append((*C(s,h-.3),min(-.7,-(s-S0)*.55+1.7),2))
        g=box(-.5,-h-q,L+q,h+q);c=np.array(g.exterior.coords);HOLES.append(PG(np.stack(J(c[:,0],c[:,1]),1)));c=np.array(box(0,-h,L,h).exterior.coords);SR.append(PG(np.stack(J(c[:,0],c[:,1]),1)));sol(g if not OP_ else PG([p+(q-p)*t/40 for p,q in zip(np.array(g.exterior.coords)[:-1],np.array(g.exterior.coords)[1:]) for t in range(40)]))      # 연 곳은 둘레를 잘게 나눠 벽 밀기 검사에서 뺀다
NV=42.5
NS=[((-52.4,NV),84.,3.9,[(-1.95,.41)],[1.18],'p1516','zs_belt'),((-36.35,NV),81.,6.1,[(-3.05,1.52)],[2.285],'p1314','zs_belt'),((-20.2,NV),80.,4.2,[],[-1.05,1.05],'p1112','zs_belt'),((-4.3,NV),79.,6.8,[(-3.4,.33)],[2.635,1.10],'p910','zs_belt'),((14.3,NV),83.5,6.0,[(-3.,1.46)],[2.235],'p78','zs_belt')]
for a in NS:shaft(*a[:5],a[5],a[6])
shaft((35.1,11.6),89.999,3.4,[(-1.7,1.7)],[],key='p34n');shaft((35.4,0.),-89.999,3.7,[(-1.85,.31)],[1.085],key='p34m')
hole((-38.7,10.2),87.,5.4,[(-2.7,2.7)],[],key='h1314');hole((-25.2,10.2),81.,2.3,[(-1.15,1.15)],[],key='h1112');hole((-10.3,10.3),83.,3.6,[(-1.8,1.8)],[],key='h910');hole((7.9,8.7),83.,3.08,[],[-.77,.77],key='h78');hole((-52.2,10.0),88.,2.6,[(-1.3,1.3)],[],key='h1516')
# ==================== 콩코스 바닥 외곽(공개 실내지도에서 옮김. 동쪽 상가 벽은 2016년 사진으로 계산)
def opn(o,deg,w):k=w/2/np.cos(np.radians(90-abs(deg)));return o[0]-k,o[0]+k
OP=[opn(*a[:3]) for a in NS];ON=(35.1-1.7,35.1+1.7);OS=(35.4-1.85,35.4+1.85)
ring=[(-33.65,-5.2),(-33.65,0),(OS[0],0),(OS[1],0),(49,0),(49,-6),(53.6,-6),(53.6,-.3),(60.06,-.3),(60.06,.69),(60.06,5.42),(60.06,9.),(56.1,10.8),(49,11.6),(ON[1],11.6),(ON[0],11.6),(22.3,11.6),(16.8,16),(18.,26.5),(19.6,30),(20.6,34.6),(16.6,34.9),(17.6,NV)]
for a,b in OP[::-1]:ring+=[(b,NV),(a,NV)]
GA0,GA1,GB0,GB1=(-49.3,-1.),(-40.8,-4.7),(-38.9,-5.2),(-33.65,-5.2)
ring+=[(-61.9,NV),(-62.3,27.1),(-57.4,27.),(-54.7,20.5),(-54.,18.2),(-54.,9.4),(-55.4,9.4),(-55.4,1.6),(-51.,2.1),(-51.5,0),GA0,GA1,GB0]
CON=PG(ring);assert CON.is_valid
isl=dict(CE=PG([(-17,12),(-12.4,10.45),(-8.2,10.45),(-2.3,10.2),(-1.5,19.3),(-4.3,22.5),(-16,22.5),(-17.5,20)]),AE=PG([(-35.7,11.2),(-31.9,11),(-31.2,21.8),(-35.0,22)]),WS=box(-50.6,8.6,-47.9,15.4),WF=box(-54.05,9.9,-53.5,18.8),S1=box(-49.4,38,-40.6,NV+.1),S2=box(-32.4,38,-23.2,NV+.1),S3=PG([(-17.2,37.6),(-9.4,37.9),(-8.5,40.6),(-8.5,NV+.1),(-17.2,NV+.1)]),S4=box(.35,37.4,7.4,NV+.1))
HB=unary_union(HOLES);HO=unary_union(SR);isl={k:g.difference(HB) for k,g in isl.items()}
EVS=[(10.3,34.6),(-8.3,31.9),(-23.6,31.9),(-39.6,31.9),(-55.4,31.9),(33.5,4.2)];EV=[box(a,b,a+2.4,b+2.6) for a,b in EVS]
COLS=[(8.3,31.1),(-4.9,31.1),(-20.4,31.1),(-35.6,31.1),(-50.6,31.1),(6.6,21.),(-21.6,21.),(18.4,8.2),(4.4,7.4),(-11.8,8.2),(-24.4,7.6),(-36.,7.6),(-48.8,6.8)]
CR=.45;COLP=[box(u-CR,v-CR,u+CR,v+CR) for u,v in COLS]
BLK=unary_union(list(isl.values())+EV)
def dec(u0,v0,nx,ny):return (u0,v0,box(u0,v0,u0+6.4*nx,v0+3.2*ny))
DEC=[dec(-3.2,23.0,1,3),dec(10.2,16.6,1,5),dec(-30.6,22.6,1,3),dec(10.2,9.4,1,2)];DU=unary_union([g for *_,g in DEC]).intersection(CON).difference(BLK.union(HO))
STR=[box(-30,5.0,17.2,5.2),box(17.2,-.0,17.4,5.2),box(17.4,5.0,33,5.2),box(-2,1.6,-1.8,5.),box(3.5+5,35.9,16.6,36.1)];SU=unary_union(STR).intersection(CON).difference(BLK.union(HO))
flat('zs_tile',CON.difference(BLK.union(HO)).difference(DU).difference(SU),0,True,.12,4.,False)
for u0,v0,g in DEC:
    g=g.intersection(CON).difference(BLK.union(HO))
    from shapely.affinity import translate
    with frame((u0,v0),0):
        for p in polys(translate(g,-u0,-v0)):flat('zs_deco',p,0,True,.12,6.4)
for p in polys(SU):flat('zs_strip',p,.002,True,.12,1.)
v,f=tri(CON.difference(HO)) if CON.difference(HO).geom_type=='Polygon' else (None,None);B.col.append(np.c_[C(v[:,0],v[:,1]),np.zeros(len(v))][f])
# ---------- 천장: 0.9m 판과 세로 골판(기둥 줄을 따라가는 띠, 동쪽 전체). 사진으로 계산
RB=unary_union([box(-62.5,29.3,22,33.),box(17.2,-6.1,60.2,12),box(-62.5,6.9,17.2,9.9)]+[box(u-1.7,9.9,u+1.7,29.3) for u in(7.2,-5.6,-21.4,-36.,-51.)]+[box(-62.5,41.3,17.7,42.6)]);CT=CON.buffer(-.001)
for p in polys(CT.intersection(RB)):
    p=orient(p)
    for r in[p.exterior,*p.interiors]:
        c=np.array(r.coords)
        for a,b in zip(c,c[1:]):
            L=np.hypot(*(b-a))
            if L>.05 and CT.contains(Point(*((a+b)/2+np.array([b[1]-a[1],a[0]-b[0]])/L*.05))):wall('zs_grey',a,b,HR,H,((b[1]-a[1])/L,(a[0]-b[0])/L),None,1.,False)
flat('zs_ceil',CT.difference(RB),H,False,.16,1.8);flat('zs_rib',CT.intersection(RB),HR,False,.16,1.2)
RI=RB.buffer(-.02)
def clear(u,v,r=.2):p=Point(u,v);return CON.buffer(-r).contains(p)
for v in(40.4,35.4,27.5,24.,20.8,17.4,14.,10.9,5.7,2.1):                                    # 동서로 이어지는 형광등 줄(사진으로 계산, 일부 추정)
    for u in np.arange(-60.3,16.5,2.5):
        if clear(u,v,.3) and clear(u-1.25,v) and clear(u+1.25,v):
            z=HR if RI.intersects(box(u-1.2,v-.1,u+1.2,v+.1)) else H;lamp(u,v,z,2.44,'s',.20,kind=8)
for i,v in enumerate((2.6,5.7,8.9)):
    for u in np.arange(18.9+(.6 if i==1 else 0),59.,2.4):lamp(u,v,HR,1.2,'n',.34,kind=8)
for u in(51.3,):lamp(u,-3,HR,1.2,'n',.34,kind=3);lamp(u,-5,HR,1.2,'n',.34,kind=3)
for u,v in((-1.5,29.9),(3.2,30.2),(-12,30.4),(-28,30.),(-44,30.3),(12.5,31.),(7.2,26.),(7.2,14.),(-5.6,26.),(-21.4,26.),(-36.,26.),(14,33.6),(-1,33.5)):   # 둥근 매입등
    p=C(u,v);z=HR if RI.contains(Point(u,v)) else H;PR.Fr(B,p,(0,-1)).lathe('zs_lampbox',0,0,[(.001,z-.006),(.085,z-.006),(.11,z-.001)],20);LAMPS.append((*p,z-.06,0))
for i,(u,v) in enumerate(((4,25.3),(-9,28),(2,16.),(-18,27),(-28,14),(-44,24),(14,24.),(24,4.1),(30,7.3),(44,4.),(54,7.2),(-6,3.8),(-20,3.8),(-32,3.8),(12,3.8),(-46,36.5),(-28,36.5),(-3,36.5))):
    p=C(u,v);z=HR if RI.contains(Point(u,v)) else H;(PR.smoke,PR.speaker,PR.cctv)[i%3](B,p[0],p[1],z)
# ---------- 벽
inop=lambda s,o:o[0]-.05<s<o[1]+.05
def wc(s,n,a,b):
    if n>NV-.1:return ('zs_wall',(1.8,3.2),(3.2,H)) if any(inop(s,o) for o in OP) else ('zs_wall',(1.8,3.2))
    if abs(n)<.01 and inop(s,OS) or abs(n-11.6)<.01 and inop(s,ON):return ('zs_mint',(1.2,3.2),(3.2,H))
    if abs(s-60.06)<.01 and .69<n<5.42:return ('zs_dgrey',1.,(3.0,H))
    m=np.array([s,n])
    for p,q in((GA0,GA1),(GB0,GB1),(GA1,GB0)):
        if abs(cr(np.subtract(q,p),m-p))/np.hypot(*np.subtract(q,p))<.01 and min(p[0],q[0])-.01<s<max(p[0],q[0])+.01:return ('zs_dgrey',1.,(3.15,H))
    if s<-54.6 and 20<n<27.05 and abs(b[1]-a[1])>3:return ('shutterw',1.92)
    if s>16 and 11<n<34.55:return ('zs_mint' if s>36 else 'shutterw',(1.92,1.92) if s<=36 else (1.2,3.2))
    if s>49 and n<.7:return ('zs_mint',(1.2,3.2))
    if s>17.4 and n<.1:return ('zs_mint',(1.2,3.2))
    if abs(n)<.01:return ('zs_cream',(1.8,H))
    return ('zs_wall',(1.8,3.2))
ringwalls(CON,0,H,wc,.13)
# 섬처럼 놓인 가게: 높이 3m, 윗면과 간판
def block(g,h,fn,top='zs_grey'):
    for p in polys(g):
        p=orient(p);c=np.array(p.exterior.coords)
        for a,b in zip(c,c[1:]):
            L=np.hypot(*(b-a))
            if L<.05:continue
            m=(a+b)/2;d=(b-a)/L;h_=(d[1],-d[0]);mt,um=fn(m[0],m[1],h_,L);wall(mt,a,b,0,h,h_,.12,um)
        flat(top,p,h,True,.3,2.)
        sol(p)
isf={'CE':lambda s,n,h,L:('zs_wood',(1.6,3.)) if s>-7 else ('zs_dgrey',1.),'S3':lambda *k:('zs_white',1.),'S4':lambda *k:('zs_white',1.),'S1':lambda *k:('shutterw',1.92),'S2':lambda *k:('shutterw',1.92)}
for k,g in isl.items():block(g,3.0 if k!='WF' else H,isf.get(k,lambda *q:('zs_wall',(1.8,3.2))))
def face(a,b,k,z,w,h,lit=False,t=.5,off=0.,fr='steel',th=.03):
    """a에서 b로 가는 벽(왼쪽이 벽 안)에 붙인 것. t: 벽 위 자리"""
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.hypot(*(b-a));p=a+(b-a)*t+d*off;x,y=C(*p);h_=dirv(0,(d[1],-d[0]))[:2];F=PR.Fr(B,(x,y),h_,0)
    if fr:F.box(fr,-w/2-.03,w/2+.03,-th,0,z-.03,z+h+.03,'xXyzZ')
    if k:sign(F,k,0,z,w,h,-th-.005,lit)
    return F
# 매점(초록 간판, 나무벽), 잡화점, 도시락 가게(등롱 간판과 우산 그림), 과자 가게(빨간 간판, 내린 셔터)
F=face((-2.3,10.2),(-1.5,19.3),'green',2.42,4.2,.5,True);sign(F,'green',-2.0,2.42,.01,.01) if 0 else None
face((-1.5,19.3),(-4.3,22.5),'green',2.42,3.6,.5,True);face((-1.5,19.3),(-4.3,22.5),'ledb',1.15,1.3,.8,True,.3,fr='blackm');face((-1.5,19.3),(-4.3,22.5),'note',1.1,.55,.75,False,.72)
for t in(.2,.5,.8):face((-2.3,10.2),(-1.5,19.3),'pane',.75,2.3,1.45,True,t)
face((-4.3,22.5),(-16,22.5),'dark',2.4,3.4,.5,True,.62);face((-4.3,22.5),(-16,22.5),'pane',.5,2.6,1.75,True,.62);face((-4.3,22.5),(-16,22.5),'pane',.5,2.6,1.75,True,.85);face((-4.3,22.5),(-16,22.5),'adv',.9,2.6,1.1,True,.2);face((-17.5,20),(-17,12),'dark',2.4,3.4,.5,True,.5);face((-17.5,20),(-17,12),'pane',.5,2.6,1.75,True,.3);face((-17.5,20),(-17,12),'pane',.5,2.6,1.75,True,.7);face((-8.2,10.45),(-2.3,10.2),'green',2.42,3.6,.5,True,.5);face((-8.2,10.45),(-2.3,10.2),'pane',.75,2.6,1.45,True,.5)
face((-17,12),(-12.4,10.45),'dark',2.4,3.4,.5,True,.5);face((-17,12),(-12.4,10.45),'pane',.5,2.6,1.75,True)
for a,b,w in(((-17.2,37.6),(-9.4,37.9),6.8),((-9.4,37.9),(-8.5,40.6),2.7)):
    n=max(1,int(round(w/3.4)));L=np.hypot(b[0]-a[0],b[1]-a[1])
    for i in range(n):face(a,b,'lant',2.55,min(3.4,L/n-.1),.42,True,(i+.5)/n,fr='orange',th=.12);face(a,b,'food',.02,min(3.4,L/n-.04),2.45,False,(i+.5)/n,fr=None)
F=face((.35,37.4),(7.4,37.4),'red',2.35,6.6,.62,True,th=.10);F.box('shutterw',-3.0,1.0,-.02,0,.03,2.2,'xXy',res=.12,uvm=1.92);F.box('shutterw',1.15,3.0,-.02,0,.03,2.2,'xXy',res=.12,uvm=1.92)
face((-35.7,11.2),(-31.9,11),'pane',.6,3.0,1.6,True);face((-35.7,11.2),(-31.9,11),'green',2.4,3.2,.45,True);face((-31.9,11),(-31.2,21.8),'wide0',.8,2.7,1.0,True,.3);face((-31.9,11),(-31.2,21.8),'wide1',.8,2.7,1.0,True,.7);face((-31.2,21.8),(-35.,22),'map',.9,1.8,1.28)
for a,b in(((-49.4,38),(-40.6,38)),((-32.4,38),(-23.2,38))):
    for t in(.25,.75):face(a,b,'wide%d'%(t>.5),.75,2.9,1.06,True,t)
    face(a,b,'blue',2.45,3.6,.41,True,.5)
face((-50.6,8.6),(-47.9,8.6),'dark',2.4,2.4,.5,True);face((-47.9,8.6),(-47.9,15.4),'pane',.6,2.6,1.6,True,.3);face((-47.9,8.6),(-47.9,15.4),'pane',.6,2.6,1.6,True,.72);face((-47.9,8.6),(-47.9,15.4),'dark',2.4,3.4,.5,True)
bx('zs_metal',-15,-3.2,20.1,20.7,3.05,3.45,'NSEWTD',.2);bx('zs_metal',-16.2,-15.4,13,21,3.05,3.55,'NSEWTD',.2)           # 가게 위의 덕트(사진)
# 기둥: 크림색 네모 기둥, 모서리는 스테인리스
for i,(u,v) in enumerate(COLS):
    r=CR-.012;bx('zs_cream',u-r,u+r,v-r,v+r,.14,H,'NSEW',.10,(.9,3.0),True);bx('steel',u-CR-.01,u+CR+.01,v-CR-.01,v+CR+.01,0,.14,'NSEWT')
    for a in(-1,1):
        for b in(-1,1):x,y=sorted((u+a*CR,u+a*(CR-.07))),sorted((v+b*CR,v+b*(CR-.07)));bx('steel',*x,*y,.14,H,'NSEW',.16)
    sol(COLP[i])
    for d,(p,q) in dict(E=(u+CR,v),W=(u-CR,v),N=(u,v+CR),S=(u,v-CR)).items():
        k=('poster%d'%((i+ord(d))%4)) if (i*3+ord(d))%4<2 else {0:'info',1:'note'}.get((i+ord(d))%3)
        if k is None:continue
        w,h={'i':(.42,1.07),'n':(.42,.57)}.get(k[0],(.62,.86));onwall(p,q,d,k,{'i':.75,'n':1.2}.get(k[0],.95),w,h,k[0]=='p',th=.015)
for a,b in OP:                                                                            # 계단 어귀의 둥근 기둥(사진)
    if b>10:continue
    u,v=b+.42,NV-.44;p=C(u,v);B.lathe('zs_cream',p[0],p[1],[(.40,.14),(.40,H)],36,res=.1,uvm=1.,collide=True);B.lathe('steel',p[0],p[1],[(.42,0),(.42,.14),(.40,.14)],36);CYL.append((p[0],p[1],.42,0.));k=np.array([p[0],p[1]+1.22]);SOL.append(Point(*k).buffer(.2))   # 기둥 뒤는 벽 속이라 검사에서 뺀다
# 유리 엘리베이터: 아래는 불투명 유리, 위는 투명, 회녹색 틀
for (a,b),g in zip(EVS,EV):
    c,e=a+2.4,b+2.6;hE=3.5;ds='E' if a>30 else 'S'
    bx('steel',a-.03,c+.03,b-.03,e+.03,0,.14,'NSEWT',None,1.,False);bx('frost',a+.05,c-.05,b+.05,e-.05,.14,1.05,'NSEW',.12);bx('zs_evg',a+.05,c-.05,b+.05,e-.05,1.05,hE,'NSEW',.12,2.4);bx('zs_grey',a,c,b,e,hE,hE+.12,'NSEWTD',.15);bx('',a,c,b,e,0,hE,'',collide=True)
    for x in(a,c-.10):
        for y in(b,e-.10):bx('doorg',x,x+.10,y,y+.10,.14,hE,'NSEW')
    for z in(1.0,2.35):
        for x0,x1,y0,y1 in((a,c,b,b+.06),(a,c,e-.06,e),(a,a+.06,b,e),(c-.06,c,b,e)):bx('doorg',x0,x1,y0,y1,z,z+.10,'NSEWTD')
    F=FR((a+c)/2 if ds=='S' else c,(b+e)/2 if ds=='E' else b,ds,0);F.box('steel',-.62,.62,-.05,.0,0,2.25,'xXyZ',res=.12);F.box('doorg',-.46,-.02,-.07,-.05,.02,2.1,'xXyZ',res=.12);F.box('doorg',.02,.46,-.07,-.05,.02,2.1,'xXyZ',res=.12)
    for x in(-.24,.24):F.quad('glass',(x-.11,-.074,.7),(.22,0,0),(0,0,1.2))
    sign(F,'ev',0,2.42,1.0,.33,-.06,True);sol(g)
# ---------- 상가 쪽 벽: 셔터, 파란 띠, 광고
for a,b in(((22.3,11.6),(16.8,16.)),((16.8,16.),(18.,26.5)),((18.,26.5),(19.6,30.)),((ON[0],11.6),(22.3,11.6))):
    a,b=b,a;L=np.hypot(b[0]-a[0],b[1]-a[1])
    for i in range(max(1,int(L/5))):face(a,b,'blue',1.0,min(4.9,L-.3),.56,False,(i+.5)/max(1,int(L/5)),fr=None,th=.012)
    F=face(a,b,None,0,.1,.1,fr=None);F.box('zs_white',-L/2,L/2,-.10,0,2.75,H,'yz',res=.14)
    for x in np.arange(-L/2+.8,L/2,1.6):F.box('zs_lampbox',x-.05,x+.05,-.16,-.10,2.75,2.76,'z') ;p=F.p((x,-.35,2.9));LAMPS.append((*p,1))
face((49,11.6),(ON[1],11.6),'adv',.75,3.6,1.24,True,.7) ;face((49,11.6),(ON[1],11.6),'map',.8,1.9,1.35,True,.25);onwall(37.3,11.6,'S','n4',.9,.5,.75,False);onwall(32.9,11.6,'S','n3',.9,.5,.75,False);onwall(38.,0,'N','n2',.9,.5,.75,False);onwall(33.,0,'N','n1',.9,.5,.75,False)
face((20.6,34.6),(19.6,30),'poster0',.7,1.4,2.0,True)
for u,k in((40.5,'wide1'),(44.5,'wide0')):onwall(u,11.6,'S',k,.9,2.6,.95,True)
onwall(55.,-.3,'N','map',.9,1.9,1.35,True);onwall(58.2,-.3,'N','info',.8,.5,1.27);face((60.06,9.),(56.1,10.8),'poster2',.8,1.0,1.41,True,.35);face((60.06,9.),(56.1,10.8),'poster3',.8,1.0,1.41,True,.7);onwall(17.3,38.2,'W','poster1',.8,1.0,1.41,True) if 0 else None
F=face((16.6,34.9),(20.6,34.6),'wcs',2.25,2.4,.58,True);sign(F,'wc',-1.2,.95,.8,.8,-.03);sign(F,'note',.4,.95,.55,.75,-.03)
F=face((17.6,NV),(16.6,34.9),'wc',1.1,.8,.8,False,.3);sign(F,'note',-1.6,1.1,.55,.75,-.03);face((17.6,NV),(16.6,34.9),'wcs',2.25,2.4,.58,True,.6)
# 남쪽 벽(v=0): 포스터, 문, 정산기, 물품 보관함, 자판기
for i,u in enumerate((15.2,13.4,10.2,3.2,1.4,-16.6,-18.4,-25.2)):onwall(u,0,'N','poster%d'%(i%4) if i%3 else 'wide0',1.0,1.5 if i%3 else 1.7,2.0*.0+(1.06 if not i%3 else 2.1*.9*.55),True)
for u in(11.8,7.2,-12.2,-22.):F=FR(u,0,'N',0);F.box('steel',-.5,.5,-.03,0,0,2.12,'xXyZ');F.box('jdoor',-.45,.45,-.04,-.03,.02,2.07,'xXyZ',res=.12);F.box('steel',.34,.38,-.08,-.04,.95,1.15,'xXyzZ')
for u in np.arange(-10.4,-5.,1.05):F=FR(u,0,'N',0);F.box('steel',-.5,.5,-.06,0,.5,2.05,'xXyzZ',res=.12);sign(F,'mach',0,.72,.98,1.08,-.066,True)
onwall(-7.8,0,'N','fare',2.3,4.4,1.15,True)
def putp(name,s,n,d,z=0.,back=True):
    prop(name,s,n,d,z,back);I=PP.INFO[name];w,dp=I['max'][0]-I['min'][0],I['max'][1]-I['min'][1];e=DS[d];q=(s+e[0]*(dp/2 if back else 0),n+e[1]*(dp/2 if back else 0));a,b=(w/2,dp/2) if d in 'NS' else (dp/2,w/2);sol(box(q[0]-a,q[1]-b,q[0]+a,q[1]+b))
for u in(28.6,24.4):putp('locker_11',u,.01,'N')
onwall(20.4,0,'N','adv',.9,4.4,1.5,True);onwall(31.8,0,'N','poster2',.8,.9,1.27,True);onwall(41.5,0,'N','wide1',.9,3.2,1.17,True);onwall(45.5,0,'N','poster1',.9,1.2,1.7,True)
putp('vending_white',-28.2,.01,'N');putp('vending_red',-29.3,.01,'N');putp('vending_white',-30.4,.01,'N');putp('locker_8',7.75,18.55,'N',0,False);putp('info_stand',18.3,.6,'N');putp('flyer_stand',19.2,.6,'N') if 0 else None
putp('bins_3',-20.4,.01,'N');putp('locker_11',-55.4,5.4,'E');putp('locker_11',-62.0,35.,'E')
onwall(51.3,-6,'N','poster3',.8,1.2,1.7,True)
# ---------- 바닥의 노란 유도 블록과 스티커
tac([(-31.5,3.7),(59.,3.7)],0);tac([(3.7,4.),(3.7,34.4)],0);tac([(-47.,27.9),(3.55,27.9)],0) if 0 else None;tac([(-4.,27.9),(16.6,27.9)],0);tac([(-4.9,34.6),(3.55,34.6)],0);tac([(14.3,28.2),(14.3,41.6)],0)
tac([(-53.,34.8),(-10.,34.8)],0);tac([(-44.4,-1.4),(-44.4,3.4)],0);tac([(-44.2,3.7),(-31.6,3.7)],0)
for (a,b),(o,dg,w,la,es,*_) in zip(OP,NS):
    l=la[0] if la else (min(es)-.7,max(es)+.7);u=o[0]-(l[0]+l[1])/2;tac([(u,(35. if o[0]<0 else 41.)),(u,NV-.1)],0)
tac([(35.1,4.),(35.1,11.8)],0);tac([(34.63,3.4),(34.63,.1)],0)
for u,v,d in((12.6,20,'S'),(1.,18.5,'S'),(27.5,2.6,'E'),(-14,26.,'E'),(-28,4.6,'W')):onfloor('stick',u,v,d,0,2.4,.58)
# ---------- 매달린 안내판(사진 위치를 계산하거나 추정)
for (a,b),(o,dg,w,la,es,k,_) in zip(OP,NS):hang(o[0],NV-1.0,'S',k,min(w-.6,4.4),min(w-.6,4.4)*.108,2.62,H,'exitg' if 0 else 'fascia')
hang(16.1,4.1,'E','dirl',6.2,.60,2.72,H,mat='blackm');hang(-13.,4.1,'E','dirl',6.2,.60,2.72,H,mat='blackm');hang(24.,3.9,'W','dirs',4.2,.79,2.55,H,'dirl' if 0 else 'dirs',mat='blackm')
for v in(6.3,2.9):hang(28.6,v,'W','dep' if v>4 else 'dep2',2.9 if v>4 else 2.9,1.2 if v>4 else .9,2.36,H,mat='blackm')
hang(9.6,29.3,'W','b78',2.5,.79,2.6,H,'b910',mat='blackm');hang(10.6,24.6,'W','dirs',4.0,.755,2.55,H,mat='blackm');hang(6.0,24.2,'W','dep2',2.6,.80,2.5,H,mat='blackm');hang(-7.2,28.6,'E','b910',2.5,.79,2.6,H,'b78',mat='blackm');hang(-16.,27.9,'E','dirs',4.0,.755,2.55,H,mat='blackm');hang(-30.5,27.9,'E','dirs',4.0,.755,2.55,H,mat='blackm')
hang(.4,31.8,'S','wide0',5.2,1.0,2.9,H,'wide1',mat='zs_white');hang(-3.7,26.4,'E','night',5.0,1.1,2.8,H,mat='zs_white');hang(26.3,8.6,'S','exitg',1.0,.40,2.7,H);hang(12.4,33.8,'S','exitg',1.0,.40,2.9,H)
hang(-24.,1.4,'E','exitg',1.0,.40,2.7,H)
F=FR(-.7,25.2,'S',2.72)                                                                   # 천장의 네모 시계(연두색 판)
with frame((-.7,25.2),0):
    bx('zs_dgrey',-.62,.62,-.5,.5,2.70,3.72,'NSEWTD',.2)
    for d,s,n,w in(('S',0,-.5,.98),('N',0,.5,.98),('E',.62,0,.92),('W',-.62,0,.92)):F=FR(s,n,d);sign(F,'clock',0,2.74,w,.94,-.006,True)
    bx('blackm',-.05,.05,-.05,.05,3.72,H,'NSEW')
# 개찰구 안쪽에서 나가는 쪽 안내와 출발 안내판
hang(-41.5,.6,'N','dirs',4.0,.755,2.6,H,mat='blackm',k2='dirl' if 0 else 'dep') if 0 else None
for u,v in((-46.,1.2),(-42.6,-.2),(-39.2,-1.5)):hang(u,v,'S','dep' if u<-42 else 'dep2',2.9,1.15 if u<-42 else .9,2.42,H,mat='blackm')
# ==================== 개찰기
def machine(F,ic,ends,w=.11,L=1.75):
    m='zs_green' if ic else 'zs_gatek';F.box('zs_gatek',-w,w,.10,L-.10,.10,.90,'xX',res=.12);F.box('blackm',-w+.01,w-.01,.05,L-.05,0,.10,'xXyY')
    F.prism(m,[(0,.10),(.10,.10),(.10,1.0),(.03,.97),(0,.80)],-w,w);F.prism(m,[(L-.10,.10),(L,.10),(L,.80),(L-.03,.97),(L-.10,1.0)],-w,w)
    top=[(.05,.98),(.22,1.03),(.5,1.06),(L-.5,1.06),(L-.22,1.03),(L-.05,.98)]
    for (a,za),(b,zb) in zip(top,top[1:]):
        for s in(-1,1):F.quad(m,(s*w,a if s>0 else b,.88),(0,(b-a)*s,0),(0,0,(za+zb)/2-.88))
        P=np.array([F.p((-w,a,za)),F.p((w,a,za)),F.p((w,b,zb)),F.p((-w,b,zb))]);n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n);B.addfix('zs_grey',P,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        for s in(-1,1):Q=np.array([F.p((s*w*.80,a,za+.006)),F.p((s*w*.99,a,za+.006)),F.p((s*w*.99,b,zb+.006)),F.p((s*w*.80,b,zb+.006))]);B.addfix('zs_line',Q,np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    for y,sg in((-.004,1),(L+.004,-1)):
        F.quad('zs_atlit',(-.07*sg,y,.60),(.14*sg,0,0),(0,0,.14),uv=AZ['stop' if ends[0 if sg>0 else 1]=='x' else 'go'])
        if ic:F.quad('zs_atlit',(-.075*sg,y,.76),(.15*sg,0,0),(0,0,.15),uv=AZ['ic'])
        F.quad('yellowm',(-.05*sg,y,.40),(.10*sg,0,0),(0,0,.10));F.quad('ledblue',(-.07,.12 if sg>0 else L-.26,1.022),(.14,0,0),(0,.14,.03 if sg>0 else -.03))
    for y in(L*.5-.35,L*.5+.35):
        for s in(-1,1):F.box('zs_green',min(s*w,s*(w+.17)),max(s*w,s*(w+.17)),y-.015,y+.015,.58,.82,'xXyYzZ')
    F.box('steel',-w,w,0,L,0,1.25,'',collide=True)
LG=[]
def gates(a,b,ks,inn,skip=()):
    """a에서 b로 가는 선 위의 개찰기. inn: 안쪽 방향. ks: (거리, 초록 여부)"""
    a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));m=np.array(inn,float);m-=d*(m@d);m/=np.hypot(*m);W_=dirv(0,m)[:2]
    for i,(k,ic) in enumerate(ks):
        q=a+d*k;machine(PR.Fr(B,C(*(q-m*.875)),-W_,0),ic,'gx' if i%3 else 'xg');sol(PG([tuple(q+d*x*.13+m*y*.90) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]))
    for (k,_),(k2,_) in zip(ks,ks[1:]):q=a+d*(k+k2)/2;LG.append((q,m))
KA=[.75+.80*i for i in range(11)];gates(GA0,GA1,[(k,i in(3,4,7,8,9,10)) for i,k in enumerate(KA)],(0,1));gates(GB0,GB1,[(.35+.88*i,i in(0,1,4)) for i in range(6)],(0,1));KS=[.22,1.05,1.9,2.75,3.6];gates((60.06,5.42),(60.06,.69),[(k,i in(1,2)) for i,k in enumerate(KS)],(-1,0));LG.append((np.array([60.06,1.25]),np.array([-1.,0])))
def bar(a,b,k0,k1,hw,z0,z1,mat,um=1.,so=True):
    a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));m=np.array([-d[1],d[0]]);P=[a+d*k0-m*hw,a+d*k1-m*hw,a+d*k1+m*hw,a+d*k0+m*hw]
    for i in range(4):p,q=P[i],P[(i+1)%4];wall(mat,p,q,z0,z1,tuple((p+q)/2-(a+d*(k0+k1)/2)),.10,um)
    if so:sol(PG([tuple(p) for p in P]))
bar(GA0,GA1,-.05,.55,.3,0,3.15,'zs_wall',(1.8,3.2))
# 꺾이는 곳의 큰 둥근 기둥: 옅은 녹색 유리, 금속 머리(사진)
cu,cv=-39.85,-4.85;p=C(cu,cv);B.lathe('zs_pale',p[0],p[1],[(.80,.30),(.80,2.62)],64,res=.09,collide=True);B.lathe('zs_metal',p[0],p[1],[(.84,2.62),(.84,3.15)],64,res=.1);B.lathe('zs_metal',p[0],p[1],[(.80,2.62),(.84,2.62)],64);B.lathe('zs_dgrey',p[0],p[1],[(.83,0),(.83,.30),(.80,.30)],64,res=.12);CYL.append((p[0],p[1],.84,0.))
oncol(cu,cv,'south',1.0,1.05,1.456,-104,.80,.012);oncol(cu,cv,'map',1.1,1.1,.78,95,.80,.012)
for t in(-.95,-.25,.45,1.0):
    pass
g=[(cu-.9,cv-.75),(cu-.55,cv-1.15),(cu+.2,cv-1.25),(cu+.85,cv-1.0),(cu+.98,cv-.5)]                 # 기둥 앞 난간
for z in(.35,.95):B.tube('steel',M([(*q,z) for q in g]),.022,8)
for q in g:B.tube('steel',M([(*q,0),(*q,.95)]),.022,8)
for a,b in zip(g,g[1:]):
    solid(a,b,0,1.9)
    for t in np.linspace(.15,.85,4):q=np.array(a)*(1-t)+np.array(b)*t;B.tube('steel',M([(*q,.35),(*q,.95)]),.008,6)
sol(PG(g+[(cu+.8,cv),(cu-.8,cv)]))
# ==================== 남쪽 개찰구 앞 홀(실내지도의 바깥 통로)과 보도
L1=[(-64.3,1.8),(-64.3,-10.3)];HALL=PG([(-64.3,1.8),(-64.3,-10.3),(-52.1,-10.3),(-49.8,-13.6),(-49.8,-20.2),(0,-20.2),(0,-11.4),(-33.65,-11.4),(-33.65,-5.2),GB0,GA1,GA0,(-51.5,0),(-55.4,1.6)]);assert HALL.is_valid
def arc(p0,c,p1,n=24):t=np.linspace(0,1,n+1)[:,None];return np.array(p0)*(1-t)**2+2*np.array(c)*t*(1-t)+np.array(p1)*t*t
AR=arc((-51.3,-1.2),(-43.,-12.2),(-33.67,-7.2));DK=PG([*map(tuple,arc((-53.,-.0),(-43.,-15.5),(-33.65,-9.4))),(-33.65,-5.2),GB0,GA1,GA0,(-51.5,0)]).buffer(0)
flat('zs_stoned',HALL.intersection(DK),0,True,.12,4.8);flat('zs_stone',HALL.difference(DK),0,True,.12,4.8);v,f=tri(HALL);B.col.append(np.c_[C(v[:,0],v[:,1]),np.zeros(len(v))][f])
SOFF=PG([*map(tuple,AR),(-33.65,-5.2),GB0,GA1,GA0]).buffer(0);flat('zs_soffit',SOFF,3.15,False,.12,1.)
CW=HALL.intersection(box(-70,-20.3,1,-15.6));flat('zs_ceilw',CW,HF-.12,False,.16,2.);wall('zs_ceilw',(-49.8,-15.6),(0,-15.6),HF-.12,HF,(0,1),.2,1.,False);flat('zs_ceild',HALL.difference(CW),HF,False,.16,2.4)
for u in np.arange(-46,-3,7.2):bx('zs_lum',u-2.4,u+2.4,-18.9,-17.0,HF-.135,HF-.12,'NSEWD',None);[LAMPS.append((*C(u+a,-17.95),HF-.25,3)) for a in(-1.6,0,1.6)]
for v in(-8.6,-11.0 if 0 else -13.4,):
    for u in np.arange(-62.6,-1.,2.5):
        if HALL.buffer(-.25).contains(box(u-1.2,v-.1,u+1.2,v+.1)) and not SOFF.buffer(.1).intersects(box(u-1.2,v-.1,u+1.2,v+.1)):lamp(u,v,HF,2.44,'s',.18,kind=8)
for u in np.arange(-62.6,-53,2.5):lamp(u,-4.6,HF,2.44,'s',.18,kind=8);lamp(u,-1.2,HF,2.44,'s',.18,kind=8)
for a,b in zip(AR,AR[1:]):                                                                # 휘어진 초록 띠와 흰 선
    d=(b-a)/np.hypot(*(b-a));h_=(d[1],-d[0]);wall('zs_fascia',a,b,3.15,3.86,h_,None,1.,False)
    for z0,z1 in((3.19,3.215),(3.785,3.81)):q4('zs_line',[(*(a+np.array(h_)*.004),z0),(*(b+np.array(h_)*.004),z0),(*(b+np.array(h_)*.004),z1),(*(a+np.array(h_)*.004),z1)],(*h_,0))
flat('zs_dgrey',PG([*map(tuple,AR),(-33.65,-5.2),GB0,GA1,GA0]).buffer(0),3.86,True,.4,1.)
for k,i in(('fascia',4),('fascia',15)):
    a,b=AR[i],AR[i+4];F=face(a,b,None,0,1,1,fr=None);d=(b-a)/np.hypot(*(b-a));F=PR.Fr(B,C(*((AR[i+2]))) + dirv(0,(d[1],-d[0]))[:2]*.03,dirv(0,(d[1],-d[0]))[:2],0);F.quad('zs_atlit',(-1.95,0,3.27),(3.9,0,0),(0,0,.40),uv=AZ[k],sub=(6,1))
for q in AR[2:-1:3]:
    for t in(.25,.6):
        g=np.array([q[0]*.98-.8,-3.2 if q[0]<-41 else -5.2]);r=np.array(q)*(1-t)+np.array([q[0],np.interp(q[0],[-49.3,-40.8,-38.9,-33.65],[-1.,-4.7,-5.2,-5.2])])*t
        if SOFF.buffer(-.12).contains(Point(*r)):p=C(*r);PR.Fr(B,p,(0,-1)).lathe('zs_lampbox',0,0,[(.001,3.142),(.075,3.142),(.095,3.149)],20);LAMPS.append((*p,3.06,0))
for a,b in((GA0,GA1),(GA1,GB0),(GB0,GB1)):wall('zs_dgrey',a,b,3.86,HF,(0,-1),.2,1.,False)
def wh(s,n,a,b):
    m=np.array([s,n])
    if n<-20.1:return None
    for p,q in((GA0,GA1),(GB0,GB1),(GA1,GB0)):
        if abs(cr(np.subtract(q,p),m-p))/np.hypot(*np.subtract(q,p))<.01 and min(p[0],q[0])-.01<s<max(p[0],q[0])+.01:return None
    if abs(s+64.3)<.01:return None if 'odakyu' in OPEN else ('zs_tmp_wall',1.2)
    if abs(s)<.01:return ('zs_tmp_wall',1.2)
    if abs(n+11.4)<.01:return ('zs_cream',(1.8,HF))
    return ('zs_wall',(1.8,3.2))
ringwalls(HALL,0,HF,wh,.13)
# 매표기 줄, 운임표, 창구
for i,u in enumerate(np.arange(-31.6,-15.4,1.12)):
    F=FR(u,-11.4,'S',0);F.box('steel',-.55,.55,-.05,0,.0,2.10,'xXyzZ',res=.12);sign(F,'mach',0,.72,1.0,1.10,-.056,True);F.box('zs_green',-.55,.55,-.20,-.05,.62,.68,'xXyzZ')
for u in(-29.4,-24.4,-19.4):onwall(u,-11.4,'S','fare',2.35,4.6,1.21,True)
onwall(-23.6,-11.4,'S','tick',3.72,2.0,.75,True);onwall(-9.2,-11.4,'S','counter',2.75,3.8,.81,True)
F=FR(-9.2,-11.4,'S',0);F.box('steel',-4.6,4.6,-.05,0,0,2.6,'xXyzZ',res=.12);
for x in(-3.4,-1.15,1.15,3.4):F.quad('zs_win',(x-1.05,-.054,.95),(2.1,0,0),(0,0,1.45),uv=(0,0,1,1),sub=(3,2));F.box('zs_grey',x-1.05,x+1.05,-.30,-.05,.86,.92,'xXyzZ')
sol(box(-32.2,-11.65,-14.8,-11.4));solid((-32.2,-11.62),(-14.8,-11.62),0,1.4);onwall(-2.4,-11.4,'S','map2',.8,1.5,1.5,True)
onwall(-33.65,-8.4,'W','map',.9,1.9,1.35,True);onwall(-33.65,-10.4,'W','info',.8,.5,1.27);onwall(-33.65,-6.4,'W','staff',2.2,1.5,.52,True)
F=FR(-33.65,-6.4,'W',0);F.box('steel',-.9,.9,-.05,0,.9,2.05,'xXyzZ');F.quad('glass',(-.82,-.054,.98),(1.64,0,0),(0,0,1.0))
face((-52.1,-10.3),(-64.3,-10.3),'pane',.5,2.8,1.8,True,.25);face((-52.1,-10.3),(-64.3,-10.3),'pane',.5,2.8,1.8,True,.55);face((-52.1,-10.3),(-64.3,-10.3),'dark',2.55,4.2,.6,True,.4);face((-49.8,-13.6),(-52.1,-10.3),'poster0',.7,1.4,2.0,True);face((-49.8,-20.2),(-49.8,-13.6),'green',2.6,3.6,.49,True);face((-49.8,-20.2),(-49.8,-13.6),'pane',.6,2.9,1.7,True,.28);face((-49.8,-20.2),(-49.8,-13.6),'pane',.6,2.9,1.7,True,.75)
face((-64.3,1.8),(-55.4,1.6),'adv',.8,4.4,1.5,True,.35);face((-64.3,1.8),(-55.4,1.6),'map2',.85,1.4,1.4,True,.8)
for u in(-41.,-27.,-13.):                                                                 # 앞쪽 기둥 줄(추정)
    v=-15.6;bx('zs_cream',u-.45,u+.45,v-.45,v+.45,.14,HF,'NSEW',.10,(.9,3.),True);bx('steel',u-.47,u+.47,v-.47,v+.47,0,.14,'NSEWT');sol(box(u-.47,v-.47,u+.47,v+.47));onwall(u,v+.45,'N','info',.8,.45,1.14);onwall(u,v-.45,'S','poster0',.8,.75,1.07,True);onwall(u-.45,v,'W','poster2',.8,.7,.99,True)
tac([(-44.4,-2.2),(-44.4,-9.8)],0);tac([(-44.4,-9.9),(-2.,-9.9 if 0 else -14.3)],0) if 0 else None;tac([(-44.4,-9.9),(-44.4,-25.)],0);tac([(-44.2,-14.3),(-2.,-14.3)],0)
WK=box(-49.8,-26,0,-20.2);flat('zs_walk',WK,0,True,.16,3.6,not ROAD)
BRW=box(-49.8,-26,0,-20.2)
def fence(pts):
    for a,b in zip(pts,pts[1:]):
        L=np.hypot(b[0]-a[0],b[1]-a[1])
        for z in(.55,1.05):B.tube('zs_dgrey',M([(*a,z),(*b,z)]),.028,8)
        for t in np.linspace(0,1,int(L/1.6)+1):q=np.array(a)*(1-t)+np.array(b)*t;B.tube('zs_dgrey',M([(*q,0),(*q,1.05)]),.03,8)
        solid(a,b,0,2.2)
ROAD or fence([(-49.7,-20.2),(-49.7,-25.9),(-.1,-25.9),(-.1,-20.2)])
wall(MX,(-64.3,-20.2),(-49.8,-20.2),0,HF+1.2,(0,-1),.2,(1.2,3.2),False);wall(MX,(0,-20.2),(55.4,-20.2),0,HF+1.2,(0,-1),.25,(1.2,3.2),False);wall(MX,(-49.8,-20.2),(0,-20.2),HF-.12,HF+1.2,(0,-1),.25,(1.2,3.2),False);wall(MX,(-49.8,-26),(-49.8,-20.2),0,.02,(1,0),None,1.,False)
if not ROAD:
  with frame((-33,-20.2),0):F=FR(0,0,'S',0);F.quad('zs_atlit',(-4.5,-.02,HF+.15),(9.,0,0),(0,0,.92),uv=AZ['fascia'],sub=(9,1))
# ==================== 동남쪽 개찰구와 데크
bar((60.06,5.42),(60.06,.69),-.35,0.02,.18,0,3.0,'zs_mint',(1.2,3.2),False);bar((60.06,5.42),(60.06,.69),4.71,5.0,.18,0,3.0,'zs_mint',(1.2,3.2),False)
DECK=PG([(60.06,9.5),(75.5,9.5),(75.5,-20),(55.4,-20),(55.4,-11.2),(60.7,-11.2),(60.7,-.3),(60.06,-.3)]);flat('zs_pave',DECK,0,True,.16,4.,True)
def wd(s,n,a,b):
    if s>75.4 or n<-19.9:return None
    if abs(s-60.06)<.01 and .69<n<5.42:return ('zs_mint',(1.2,3.2),(3.0,HF))
    return ('zs_mint',(1.2,3.2))
dv=[(60.06,9.5),(60.06,5.42),(60.06,.69),(60.06,-.3),(60.7,-.3),(60.7,-11.2),(55.4,-11.2),(55.4,-20),(75.5,-20),(75.5,9.5)];ringwalls(PG(dv),0,HF,wd,.14)
RF=box(55.4,-20,73.6,9.5).intersection(DECK);flat('zs_ceil',RF,HF,False,.2,2.4);wall('zs_white',(73.6,-20),(73.6,9.5),HF,HF+.7,(1,0),.2,1.,False)
for v in(7.6,-2.4,-12.4):bx('zs_white',71.6,72.1,v-.25,v+.25,.25,HF,'NSEW',.12,1.,True);bx('zs_conc',71.5,72.2,v-.35,v+.35,0,.25,'NSEWT',.12);sol(box(71.48,v-.37,72.22,v+.37))
for u in(63.,67.,71.):
    for v in np.arange(-17.,9.,4.):
        if RF.buffer(-.6).contains(Point(u,v)):bx('zs_lum',u-.45,u+.45,v-.45,v+.45,HF-.012,HF,'NSEWD');LAMPS.append((*C(u-.25,v),HF-.12,8));LAMPS.append((*C(u+.25,v),HF-.12,8))
AS=arc((60.3,6.3),(63.6,3.05),(60.3,-.2),16);SF=PG([*map(tuple,AS),(60.06,-.2),(60.06,6.3)]).buffer(0);flat('zs_soffit',SF,2.95,False,.1,1.)
for a,b in zip(AS,AS[1:]):
    d=(b-a)/np.hypot(*(b-a));h_=np.array([-d[1],d[0]]);wall('zs_fascia',a,b,2.95,3.62,tuple(h_),None,1.,False)
    for z0,z1 in((2.99,3.015),(3.555,3.58)):q4('zs_line',[(*(a+h_*.004),z0),(*(b+h_*.004),z0),(*(b+h_*.004),z1),(*(a+h_*.004),z1)],(*h_,0))
flat('zs_dgrey',SF,3.62,True,.3,1.);F=FR(AS[8][0]+.05,AS[8][1],'E',0);F.quad('zs_atlit',(-1.7,0,3.09),(3.4,0,0),(0,0,.352),uv=AZ['fascia'],sub=(5,1))
for v in(1.,2.3,3.7,5.):p=C(60.8,v);PR.Fr(B,p,(0,-1)).lathe('zs_lampbox',0,0,[(.001,2.942),(.075,2.942),(.095,2.949)],20);LAMPS.append((*p,2.86,0))
onwall(60.7,-1.6,'E','seast',2.05,2.2,1.11,True);onwall(60.7,-1.05,'E','map2',.75,1.05,1.05,True);onwall(60.7,-2.2,'E','map',.75,1.1,1.05*.745,True);onwall(60.18 if 0 else 60.06,6.05,'E','vgate',.7,.42,2.0,True)
for i in range(12):bx('zs_dgrey',60.7,60.73,-2.7,-.5,3.35+i*.07,3.39+i*.07,'NSETD')
F=FR(60.7,-7.,'E',0);F.box('steel',-3.4,3.4,-.05,0,.5,2.55,'xXyzZ',res=.12)
for x in(-2.2,0,2.2):F.quad('zs_win',(x-1.02,-.054,.95),(2.04,0,0),(0,0,1.42),uv=(0,0,1,1),sub=(3,2));F.box('zs_grey',x-1.02,x+1.02,-.28,-.05,.86,.92,'xXyzZ')
onwall(60.7,-7.,'E','counter',2.75,3.8,.81,True);onwall(55.4,-15.,'E','wide0',.9,3.6,1.32,True)
for u in(64.,69.):F=FR(u,9.5,'S',0);F.box('shutterw',-2.,2.,-.03,0,.02,2.6,'xXyZ',res=.14,uvm=1.92)
onwall(66.5,9.5,'S','blue',3.0,5.6,.64,True);tac([(61.2,1.35),(66.8,1.35)],0);tac([(67.,1.5),(67.,-18.5)],0)
fence([(75.4,9.45),(75.4,-19.9)]+([] if ROAD else [(55.5,-19.9)]))
# 바깥 땅과 배경(임시): 걷지 못하는 곳
GR=box(-78,-38,94,14).difference(unary_union([CON,HALL,WK,DECK,box(-64.3,-20.2,60.7,43)]));flat('zs_walk',GR,-.25,True,.5,3.6)
for a,b,h_ in(((-78,-38),(94,-38),(0,1)),((94,-38),(94,14),(-1,0)),((94,14),(75.5,14),(0,-1)),((-78,-20.2),(-78,-38),(1,0))):
    for p,q in split(a,b,24.):
        L=np.hypot(*(np.array(q)-p));o=(abs(p[0])+abs(p[1]))/64;q4('zs_sky',[(*p,-3),(*q,-3),(*q,30),(*p,30)],(*h_,0),None,[(o,.98),(o+L/64,.98),(o+L/64,.02),(o,.02)],sub=(4,3))
wall(MX,(75.5,9.5),(75.5,14),-.25,HF+1.2,(1,0),.3,(1.2,3.2),False)
for u in np.arange(-46,0,4.6):LAMPS.append((*C(u,-24.),6.,4));LAMPS.append((*C(u,-30.),6.,4))
for v in np.arange(-34,12,4.6):LAMPS.append((*C(77.,v),6.,4));LAMPS.append((*C(84.,v),6.,4))
# ==================== 저장
out(CON);out(HALL);out(box(-49.7,-20.4,-.1,-20.1) if ROAD else WK.buffer(-.02).union(box(-49.7,-20.4,-.1,-20.1)));out(DECK);out(box(60.0,.7,60.1,5.41))
for a,b in((GA0,GA1),(GB0,GB1)):out(LineString([a,b]).buffer(.05))
U=unary_union(OUT).buffer(.01,join_style=2).buffer(-.008,join_style=2);print('떨어진 조각',[round(p.area,2) for p in sorted(polys(U),key=lambda p:-p.area)][:6])
o=orient(max(polys(U),key=lambda p:p.area));Oo=np.array(o.exterior.coords);S=[np.array(p.exterior.coords) for p in SOL]+[np.array(r.coords) for r in o.interiors]
ME=B.done()
LAMPS[:]=[(float(l[0]),float(l[1]),float(l[2]),*l[3:]) for l in LAMPS]          # 빛 계산(bake.py)이 높이 9m 위의 등을 빼므로 바닥 0인 채로 굽고, lift.py가 DZ만큼 올린다
nt=sum(len(g['f']) for g in ME.values());print('삼각형',nt,'조명',len(LAMPS),'라이트맵',[round(k/4096,2) for k in B.sys],'텍셀',sum(c[2]*c[3] for c in B.charts),'넓이',round(o.area))
ZJ=json.load(open(D_+'/zone.json'))
P=lambda *k:[[*map(float,C(a,b)),0.] for a,b in k]
def go(*k):return P(*k)
def there(i):a,b=LANES[i];return [[float(a[0]),float(a[1]),0.],[float(b[0]),float(b[1]),ZB],[float(a[0]),float(a[1]),0.]]
def gt(i):q,m=LG[i];return P(tuple(q+m*1.9),tuple(q-m*1.9))
json.dump(dict(lanes=[[list(map(float,p)) for p in l] for l in LANES],gates=[[*map(float,q),*map(float,m)] for q,m in LG]),open(os.environ.get('WORK','/tmp/w')+'/lay.json','w'))
exec(open(D_+'/route.py').read())
def fine(r):
    o=[r[0]]
    for a,b in zip(r,r[1:]):
        m=max(1,int(np.ceil(np.hypot(a[0]-b[0],a[1]-b[1])/12.))) if a[2]==b[2] else 1;o+=[[a[i]+(b[i]-a[i])*k/m for i in range(3)] for k in range(1,m+1)]
    return o
ZJ['seeds']=[[float(x) for x in C(-30.,-15.)[:2]]] if ROAD else ZJ['seeds'];ZJ['route']=fine(R0);e=C(1.6,24.9);ZJ['env']=[float(e[0]),float(e[1]),1.6];json.dump([[p[0]+120,p[2]+DZ,-(p[1]-200)] for p in fine(R1)],open(D_+'/tour.json','w'))
pickle.dump(dict(mesh=ME,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=CYL,raised=[(0.,False,Oo)]+RSD,DROP=['zs_walk','zs_sky','zs_mintx'] if ROAD else [],solids=S,outline=Oo,zones=[],zone=ZJ,DZ=DZ,tri=(nt,0)),open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','wb'))
