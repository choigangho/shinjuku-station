# JR 1·2번선 지상 승강장. 선로 중심선은 OSM(확인), 폭·기둥·방·계단 자리는 사진 각도로 계산, 천장 높이와 안쪽은 추정. 근거는 NOTES.md
from zp_atlas import A as AP,A2 as AP2
from zv_atlas import A3 as AP3
JOIN=os.environ.get('JOIN','')                                          # 1이면 위층·아래층 계단과 만나는 곳의 임시 벽을 뺀다
NB=os.environ.get('NB','')                                              # 1이면 옆 승강장 구역과 함께 쓴다: 옆 구역 몫의 배경은 빛 계산에만 쓰고 저장하지 않는다
_add=B.add;BGF=[0]
def bg(v):BGF[0]=1 if v and NB else 0                                   # 켜 두면 재질 이름 뒤에 |99가 붙는다. bake.py는 그대로 읽고 export.py는 건너뛴다
B.add=lambda mat,*a,**k:_add(mat+('|99' if BGF[0] else ''),*a,**k)
Z0=5.10;ZR=Z0-1.10;ZB=Z0-1.27;TJ=json.load(open(ZDIR+'/tracks.json'));rgp=np.random.default_rng(12)
from scipy.interpolate import CubicSpline
exec(compile(open(f'{ZDIR}/kit.py').read(),f'{ZDIR}/kit.py','exec'))
WE,EE=off('2',1.5),off('1',-1.5);M15=mid(WE,EE);PF=(WE,EE);DR=lambda y:(lambda g:np.array([g,1.])/np.hypot(g,1))(float(TC['2'](y,1)+TC['1'](y,1))/2)
PY0,PY1=-237.,105.;YD,YR,YN=-186.,-57.,44.                                # 남쪽 끝, 북쪽 끝 / 신남쪽 콩코스의 남쪽 끝, 북쪽 끝(여기부터 도로와 남쪽 콩코스 밑), 그 북쪽 끝
SLB=10.9;CE=3.62;CN=4.05;CNE=4.5;CNM=4.48;SE=3.38;SC=3.27                                                # 위층 밑면(추정), 남쪽 지붕(CE 기준, SE 처마, SC 가운데)과 북쪽 지붕(CN 골, CNE 처마, CNM 마루) 밑면 높이: 도쿄도 점군의 윗면에서 두께를 뺀 계산값
WT=.15;TE=(-330.,126.)
def roofz(WE,EE,y,x):
    a,b=float(WE(y)),float(EE(y))
    if y>YN:return Z0+float(np.interp(x,[a,a+2.1,(a+b)/2,b-2.1,b],[CNE,CN,CNM,CN,CNE]))
    return Z0+(3.90 if y>YD else float(np.interp(x,[a-.75,a+1.5,b-1.5,b+.75],[SE,SC,SC,SE])))
SBS=dict(n=sbox((50.10,28.80),(53.72,29.56),(56.42,16.64),(52.80,15.88)),   # 남쪽 출구 쪽에서 내려오는 계단(사진 각도로 계산. 위층에는 아직 받는 자리가 없다)
 p12=sbox((70.29,-71.59),(73.32,-70.96),(76.28,-85.05),(73.25,-85.68)))       # 신남쪽 개찰구에서 내려오는 에스컬레이터
SB=unary_union(list(SBS.values()))
# ---- 중앙 통로로 내려가는 계단(북쪽 끝). 위 끝 자리와 폭은 사진 각도로 계산
R_,T_,LD=.17,.31,1.40;YL=13*T_+LD;SYF=YL+15*T_;SO,SD,HW,SL=np.array([40.095,91.91]),np.array([-.193,.981]),2.65,6.85;SD=SD/np.hypot(*SD);SF=PR.Fr(B,SO,-SD,Z0);HD=sq(SF,-HW,HW,0,SL)
ALLH=unary_union([SB,HD])
# ---- 바닥: 북쪽과 남쪽은 흰 타일, 공사 중인 가운데는 어두운 철판
F1=RS(WE,EE,PY0,PY1,Z0,Z0,True,.09);YP=((PY0,-104.,'zv_tile'),(-104.,-46.,'zv_plate'),(-46.,31.,'zv_tile'),(31.,91.9,'zv_asph'))
for a,b,m in YP:bands(F1,WE,EE,a,b,ALLH,None,flo=m)
F1.put('zv_asph',strip(WE,EE,91.9,PY1).difference(HD),1.6)              # 울타리 뒤, 들어갈 수 없는 바닥
edge(WE,EE,PY0,PY1,.2);solid_floor(WE,EE,PY0,PY1,ALLH)
def deco(p,m='zv_grey',dz=.0025):
    p=p.difference(ALLH.buffer(.02)).intersection(strip(sh(WE,1.44),sh(EE,-1.44),PY0,PY1))
    if p.area>.01:F1.put(m,p,1.,'xy',dz)
for a,b in((PY0,-104.),):                                       # 점자 블록 옆의 회색 줄과 가로 줄
    deco(strip(sh(WE,1.44),sh(WE,1.80),a,b));deco(strip(sh(EE,-1.80),sh(EE,-1.44),a,b))
    for y in np.arange(a+2.,b-1,4.8):d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(M15(y)),y]);q=[c-n*9-d*.16,c+n*9-d*.16,c+n*9+d*.16,c-n*9+d*.16];deco(Polygon(q).intersection(strip(sh(WE,1.44),sh(EE,-1.44),a,b)))
def hatch(P):
    """계단 옆 좁은 바닥의 붉은 빗금"""
    deco(P,'zv_hat',.003);x0,y0,x1,y1=P.bounds
    for u in np.arange(y0-(x1-x0),y1,.36):deco(Polygon([(x0,u),(x1,u+(x1-x0)*.75),(x1,u+(x1-x0)*.75+.14),(x0,u+.14)]).intersection(P),'zv_hat2',.0045)
for k,y0,y1 in(('n',12.,24.),):
    c=[np.array(q) for q in SBS[k].exterior.coords[:-1]];ln=lambda p,q,o:(lambda y:p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1])+o);hatch(strip(sh(WE,1.50),ln(c[0],c[3],-.03),y0,y1));hatch(strip(ln(c[1],c[2],.03),sh(EE,-1.50),8.,y1+4))
# ---- 선로와 자갈. 제 몫은 4번선과 3번선 둘레
XW,XE=mid(off('3',0),off('2',0)),off('1',6.)
rib('zv_ballast',XW,sh(WE,.46),*TE,ZB,ZB,.3,uvm=1.5);rib('zv_ballast',sh(EE,-.46),XE,*TE,ZB,ZB,.3,uvm=1.5)
bg(1);rib('zv_ballast',off('8',-26.),XW,*TE,ZB,ZB,.4,uvm=1.5);bg(0)
for a,b in((TE[0],PY0),(PY1,TE[1])):rib('zv_ballast',sh(WE,.44),sh(EE,-.44),a,b,ZB,ZB,.4,uvm=1.5)
def track(k,sl=True,y0=TE[0],y1=TE[1]):
    for d in(-.5335,.5335):
        a,b=off(k,d-.034),off(k,d+.034);rib('zv_rail',a,b,y0,y1,ZR,ZR,step=2.5)
        for e,s in((a,-1),(b,1)):rib('zv_rust',e,e,y0,y1,ZR-.15,ZR,step=2.5,n=(s,0,0))
    if sl:
        f=TC[k]
        for y in np.arange(y0+.3,y1,.62):x=float(f(y));g=float(f(y,1));t=np.array([g,1.])/np.hypot(g,1);n=np.array([t[1],-t[0]]);B.box('zv_sleep',(x,y,ZB-.02),n*1.0,t*.11,.12)
for k in('2','1'):track(k,True,-300.,130. if NB else 90.)
bg(1);track('4',True,-300.,90.);track('3',True,-300.,90.);[track(k,False) for k in'567'];track('8',False,-215.);bg(0)
for k in('2','1'):f=TC[k];Y=np.arange(-300,122,2.5);B.tube('zv_dark',np.c_[f(Y),Y,np.full(len(Y),ZR+5.0)],.013,4)
# ---- 형광등: 양 가장자리를 따라 이어진 두 줄
def tubes(WE,EE,y0,y1,step=2.5,z=3.44,w=1.05,cut=None):
    for s,e in((-1,WE),(1,EE)):
        f=sh(e,-s*w)
        for y in np.arange(y0+1.3,y1-1.2,step):
            g=float(f(y+.1)-f(y))/.1;u=np.array([g,1.])/np.hypot(g,1);n=np.array([u[1],-u[0]]);c=np.array([float(f(y)),y]);B.box('zv_white',(*c,Z0+z),n*.13,u*1.22,.06,bottom=True)
            for d in(-.06,.06):B.tube('tube',[(*(c+n*d-u*1.17),Z0+z-.03),(*(c+n*d+u*1.17),Z0+z-.03)],.018,8)
            lamp(*c,Z0+z-.05)
tubes(WE,EE,PY0,-186.,w=1.0);tubes(WE,EE,-186.,PY1-15.)
# ---- 위층 밑면. 신남쪽 콩코스 밑은 베이지색 판과 철골, 도로와 남쪽 콩코스 밑은 어두운 골판과 철골
W0,E0=off('8',-26.),off('1',8.);X9=E0
SEG=[(XW,X9,0),(W0,XW,1)]+([(XE,E0,1)] if X9 is XE else []) if NB else[(W0,E0,0)]      # 제 몫과 배경 몫
for a,b,g in SEG:
    bg(g);_r=RS(a,b,YD,YR,SLB,SLB,False,.5);_r.put('zv_deck',strip(a,b,YD,YR).difference(SB),2.4)
    _r=RS(a,b,YR,YN,SLB,SLB,False,.5);_r.put('zv_road',strip(a,b,YR,YN).difference(SB),1.6)
bg(0)
def isb(x,y,m=.4):return SB.buffer(m).contains(Point(x,y))
def across(y,mat,z,w,h,flg=True):
    """선로를 가로지르는 보. 계단 자리는 비운다"""
    d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(M15(y)),y]);f=lambda e:float((float(e(y))-c[0])/n[0])
    for W_,E_,b_ in SEG:
        bg(b_);L=LineString([c+n*f(W_),c+n*f(E_)]).difference(SB.buffer(.3))
        for g in getattr(L,'geoms',[L]):
            p,q=g.coords[0],g.coords[-1];bar(mat,(*p,z-h/2),(*q,z-h/2),w,h);bar(mat,(*p,z-h),(*q,z-h),w+.16,.05) if flg else None
    bg(0)
def along(f,mat,ys,z,w,h):
    for a,b in zip(ys,ys[1:]):
        p,q=(float(f(a)),a),(float(f(b)),b)
        if not LineString([p,q]).intersects(SB.buffer(.1)):bar(mat,(*p,z-h/2),(*q,z-h/2),w,h)
COLD=[-61.7-8.9*i for i in range(14)]                                   # 콩코스 기둥 줄(5·6번선과 같은 줄)
COLR=[30.8-10.3*i for i in range(9)]                                    # 도로 밑 기둥 줄, 간격 10.3m(사진 각도로 계산)
for y in COLD+[YD+.4]:across(y,'zv_beam',SLB,.30,.95)
for y in COLR+[41.1,YN-.3]:across(y,'zv_iron',SLB,.34,.90)
for y in COLR:across(y-5.15,'zv_iron',SLB,.22,.5,False)
AD=np.arange(YD,YR+1,8.6);AR=np.linspace(YR,YN,21)
fx=lambda o:sh(M15,o)
for o_,w,h,g in[(x,.16,.42,0) for x in(-5.,-2.6,2.6,5.)]+[(x,.16,.42,1) for x in(-30.,-24.,-18.,-14.,-10.,-7.5,7.5,10.)]:bg(g);along(fx(o_),'zv_beam',AD,SLB,w,h);along(fx(o_*.93),'zv_iron',AR,SLB,w,h*.8)
bg(0)
for f in(off('2',1.85),off('1',-1.85)):along(f,'zv_beam',AD,SLB,.30,.80)
def pier(x,y,mat,r=.30):d=DR(y);n=np.array([d[1],-d[0]]);B.box(mat,(x,y,ZB),n*r,d*r,SLB-.85-ZB,res=.35)
for y in COLD:
    for i,f in enumerate([off('1',4.2),off('4',-3.4),off('7',-3.),off('8',-5.)]):bg(i);pier(float(f(y)),y,'zv_beam')
bg(0)
for y in COLR:                                                           # 선로 사이의 둥근 콘크리트 기둥
    for i,f in enumerate([XW,off('1',3.4),off('4',-3.),off('7',3.2),off('8',3.)]):bg(i>1);x=float(f(y));B.lathe('zv_conc',x,y,[(.34,ZB),(.34,ZB+2),(.34,ZB+4),(.34,SLB-.85)],14)
bg(0)
# 신남쪽 콩코스 밑: 회색 철골 틀과 H형강 기둥
def hcol(x,y,s):
    d=DR(y);n=np.array([d[1],-d[0]]);p=np.array([x,y]);F=PR.Fr(B,p,-d,Z0)
    for u in(-.14,.128):F.box('zv_cream',-.15,.15,u,u+.012,0,3.70,'xXyY')
    F.box('zv_cream',-.007,.007,-.128,.13,0,3.70,'xX');F.quad('zv_at3',(-.36,-.36,.012),(.72,0,0),(0,.72,0),uv=AP3['bump']);block(F,-.2,.2,-.2,.2,3.6)
    for sy in(-1,1):G=PR.Fr(B,p+d*sy*.15,d*sy,Z0);pic(G,'hazard',0,-.004,2.3,.30,.5);G.box('zv_white',-.13,.13,-.018,0,.85,2.02,'xXzZ');pic(G,'hira5',0,-.02,.85,.25,1.17)
    G=PR.Fr(B,p+n*s*.2,-d,Z0);G.box('zv_ymark',-.07,.07,-.09,.09,1.5,1.82,'xXyYzZ');G.box('zv_white',-.12,.12,-.012,.012,2.05,2.52,'xXzZ');pic(G,'emg',0,-.014,2.05,.24,.46);pic(PR.Fr(B,p+n*s*.2,d,Z0),'emg',0,-.014,2.05,.24,.46)
S_G='zv_slate'
for y in COLD:
    d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(M15(y)),y]);h=half(WE,EE,y)-.35
    if y<-124 and y>YD:[hcol(*(c+n*s*(h-2.0)),s) for s in(-1,1)]
    L=LineString([c-n*(h+.2),c+n*(h+.2)]).difference(SB.buffer(.25))
    for g in getattr(L,'geoms',[L]):bar(S_G,(*g.coords[0],Z0+4.02),(*g.coords[-1],Z0+4.02),.16,.24)
A=np.arange(YD,YR+.1,8.9/2)
for f,z,w,h in((sh(WE,.15),4.0,.14,.20),(sh(EE,-.15),4.0,.14,.20),(sh(WE,2.15),4.0,.14,.20),(sh(EE,-2.15),4.0,.14,.20),(fx(-1.4),4.05,.10,.12),(fx(1.4),4.05,.10,.12)):along(f,S_G,A,Z0+z,w,h)
for e in(sh(WE,.7),sh(EE,-.7),sh(WE,1.5),sh(EE,-1.5)):
    for a,b in zip(A,A[1:]):B.tube('zv_steel',[(float(e(a)),a,Z0+4.08),(float(e(b)),b,Z0+4.08)],.035,6)
# 도로 밑: 네모난 크림색 기둥, 어두운 틀, 가장자리 위의 베이지색 판 줄
def sqcol(x,y,s,h=5.0,r=.35):
    d=DR(y);F=PR.Fr(B,(x,y),-d,Z0);F.box('zv_cream',-r,r,-r,r,0,h,'xXyY',res=.13);F.box('zv_dgrey',-r-.012,r+.012,-r-.012,r+.012,0,.30,'xXyYZ');block(F,-r,r,-r,r,4.)
    for i,(G,m) in enumerate(faces(PR.Fr(B,F.p((0,-r,0))[:2],-d,Z0),r,2*r)):
        for u in(-.25,.10):G.quad('zv_at',(u-.1,-.006,2.25),(.35,0,0),(0,0,.55),uv=AP['hazard'])
        G.quad('zv_steel',(-r,-.004,2.0),(2*r,0,0),(0,0,.012))
        if i<2:pic(G,'here' if (i==0)==(s<0) else 'near',0,-.008,1.12,.52,.73);pic(G,'nosm',0,-.008,.42,.36,.45)
        else:pic(G,'big2' if s<0 else 'big1',0,-.008,1.35,.44,.55)
    G=PR.Fr(B,F.p((s*(r+.09),0,0))[:2],-d,Z0);G.box('zv_ymark',-.08,.08,-.09,.09,1.35,1.72,'xXyYzZ');G.box('zv_white',-.12,.12,-.012,.012,2.05,2.52,'xXzZ');pic(G,'emg',0,-.014,2.05,.24,.46);pic(PR.Fr(B,F.p((s*(r+.09),0,0))[:2],d,Z0),'emg',0,-.014,2.05,.24,.46)
CQ=[]
for y in COLR:
    for s,e in((-1,WE),(1,EE)):
        o_=2.35
        if (s,round(y,1))==(1,99):continue
        x=float(e(y))-s*o_;CQ.append((x,y));sqcol(x,y,s,SLB-.9-Z0,.26 if abs(y-20.5)<.1 else .35) if not(9<y<32) else None
AQ=sorted([y for y in COLR]+[y-5.15 for y in COLR]+[36.,41.,YN])
for f in(sh(WE,1.02),sh(EE,-1.02),fx(-1.4),fx(1.4)):along(f,'zv_iron',AQ,Z0+4.05,.12,.16)
for y in AQ[::2]:
    d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(M15(y)),y]);h=half(WE,EE,y)-.35;L=LineString([c-n*h,c+n*h]).difference(SB.buffer(.25))
    for g in getattr(L,'geoms',[L]):bar('zv_iron',(*g.coords[0],Z0+4.2),(*g.coords[-1],Z0+4.2),.14,.2)
for e,s in((WE,1),(EE,-1)):
    a_,b_=sh(e,s*.08),sh(e,s*.86);rib('zv_beam',a_,b_,YR,YN,Z0+3.80,Z0+3.80,.25,n=(0,0,-1));rib('zv_iron',b_,b_,YR,YN,Z0+3.80,Z0+3.98,None,n=(s,0,0));rib('zv_iron',a_,a_,YR,YN,Z0+3.80,Z0+3.98,None,n=(-s,0,0))
    for y in np.arange(YR+.3,YN,.62):B.quad('zv_iron',(min(float(a_(y)),float(b_(y))),y+.02,Z0+3.797),(.78,0,0),(0,-.04,0),sub=(2,1))
    for q,r in((1.25,.03),(1.36,.022),(1.6,.05)):
        f=sh(e,s*q);Y=[y for y in AQ]
        for a,b in zip(Y,Y[1:]):
            if not isb(float(f(a)),a,.1) and not isb(float(f(b)),b,.1):B.tube('zv_steel' if r<.04 else 'zv_iron',[(float(f(a)),a,Z0+4.0),(float(f((a+b)/2)),(a+b)/2,Z0+3.93),(float(f(b)),b,Z0+4.0)],r,6)
# ---- 남쪽: 가장자리 밖으로 나온 베이지색 골판 지붕
SY0=PY0-1.2;eL,eR=sh(WE,-.75),sh(EE,.75);cL,cR=sh(WE,1.5),sh(EE,-1.5)
for e,c_ in((eL,cL),(eR,cR)):rib('zv_tan',e,c_,SY0,YD,Z0+SE,Z0+SC,.2,n=(0,0,-1),uvm=1.6)
rib('zv_tan',cL,cR,SY0,YD,Z0+SC,Z0+SC,.2,n=(0,0,-1),uvm=1.6)
for e,s in((eL,-1),(eR,1)):rib('zv_cream',e,e,SY0,YD,Z0+SE-.04,Z0+SE+.14,.4,n=(s,0,0))
for e,c_ in((eL,cL),(eR,cR)):rib('zv_tan',e,c_,SY0,YD,Z0+SE+.14,Z0+SC+.14,None,n=(0,0,1),uvm=1.6)
rib('zv_tan',cL,cR,SY0,YD,Z0+SC+.14,Z0+SC+.14,None,n=(0,0,1),uvm=1.6)
COLS=[y for y in(-191.6-10.3*i for i in range(6)) if y>PY0+.6]
for y in COLS+[SY0+.4]:
    l,r=float(eL(y)),float(eR(y));a,b=float(cL(y)),float(cR(y));bar('zv_cream',(a,y,Z0+SC-.12),(b,y,Z0+SC-.12),.16,.22);bar('zv_cream',(l+.1,y,Z0+SE-.07),(a,y,Z0+SC-.12),.12,.14);bar('zv_cream',(b,y,Z0+SC-.12),(r-.1,y,Z0+SE-.07),.12,.14)
for f in(cL,cR):
    for a,b in zip([SY0]+COLS[::-1],COLS[::-1]+[YD]):bar('zv_cream',(float(f(a)),a,Z0+SC-.14),(float(f(b)),b,Z0+SC-.14),.12,.2)
for y in COLS:
    if y>PY0:
        x=float(M15(y));q=.11;B.lathe('zv_white',x,y,[(q,Z0),(q,Z0+1.2),(q,Z0+2.4),(q,Z0+SC-.1)],14);d=DR(y);F=PR.Fr(B,(x,y),-d,Z0);block(F,-.16,.16,-.16,.45,3.)
        F=PR.Fr(B,(x,y)+d*.28,-d,Z0);F.box('zv_cream',-.13,.13,-.13,.13,0,2.55,'xXyYZ');F.box('zv_ymark',-.15,.15,-.24,-.13,1.25,1.75,'xXyzZ')
        for G,_ in faces(PR.Fr(B,F.p((0,-.13,0))[:2],-d,Z0),.13,.26):G.quad('zv_at',(-.13,-.004,1.95),(.26,0,0),(0,0,.5),uv=AP['hazard'])
        pic(F,'emg',0,-.135,2.0,.24,.46);pic(F,'nosm',0,-.135,.6,.24,.30)
B.quad('zv_white',(float(eR(YD)),YD+.02,Z0+SC-.1),(float(eL(YD)-eR(YD)),0,0),(0,0,SLB-Z0-SC+.1),res=.3);bg(1);B.quad('zv_louv',(float(W0(YD)),YD-.05,SLB-.3),(float(E0(YD)-W0(YD)),0,0),(0,0,7.5),res=.8,uvm=7);bg(0)
# ---- 북쪽: 낮은 옛 골판 지붕
NY=(YN+.05,91.);o1,o2=sh(WE,.05),sh(EE,-.05);v1,v2=sh(WE,2.1),sh(EE,-2.1)       # 처마·골·마루 높이와 끝 위치는 점군으로 계산
for a_,b_,za,zb in((o1,v1,CNE,CN),(v1,M15,CN,CNM),(M15,v2,CNM,CN),(v2,o2,CN,CNE)):rib('zv_oldr',a_,b_,*NY,Z0+za,Z0+zb,.2,n=(0,0,-1),uvm=1.6);rib('zv_oldr',a_,b_,*NY,Z0+za+.12,Z0+zb+.12,None)
for e,s in((o1,-1),(o2,1)):rib('zv_iron',e,e,*NY,Z0+CNE-.1,Z0+CNE+.14,.4,n=(s,0,0));rib('zv_iron',e,e,*NY,Z0+CNE-.1,Z0+CNE+.14,.4,n=(-s,0,0))
for y in list(np.arange(NY[0]+.3,NY[1]-.6,2.9))+[NY[1]-.07]:
    Q=[(o1,CNE,.05),(v1,CN,0),(M15,CNM,0),(v2,CN,0),(o2,CNE,-.05)]
    for (a_,za,da),(b_,zb,db) in zip(Q,Q[1:]):bar('zv_iron',(float(a_(y))+da,y,Z0+za-.12),(float(b_(y))+db,y,Z0+zb-.12),.12,.2)
for f_,z_ in((v1,CN),(v2,CN),(M15,CNM)):along(f_,'zv_cream',np.linspace(NY[0],NY[1],7),Z0+z_-.0,.07,.12)
B.quad('zv_iron',(float(W0(YN)),YN+.03,SLB-.95),(float(E0(YN)-W0(YN)),0,0),(0,0,2.6),res=.8) if 0 else B.quad('zv_iron',(float(E0(YN)),YN+.03,SLB-.95),(float(W0(YN)-E0(YN)),0,0),(0,0,2.6),res=.8)
RAISEDZ=[(Z0,False,strip(WE,EE,PY0,PY1)),(Z0,True,HD)]
_J=JOIN;JOIN='';southbox(SBS['n'],'zv_cream2',True);JOIN=_J;southbox(SBS['p12'],'zv_white',True)
OUTZ=strip(WE,EE,PY0+.02,99.0)
for f in('stair','dress','back'):exec(compile(open(f'{ZDIR}/{f}.py').read(),f'{ZDIR}/{f}.py','exec'))
