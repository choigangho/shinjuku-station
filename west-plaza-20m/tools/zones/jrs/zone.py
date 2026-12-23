# JR 5·6번선 지상 승강장. 선로 중심선은 OSM(확인), 폭·기둥·방 자리는 사진 각도로 계산, 천장 높이와 안쪽은 추정. 근거는 NOTES.md
from zp_atlas import A as AP,A2 as AP2
from zq_atlas import A3 as AP3
JOIN=os.environ.get('JOIN','')                                          # 1이면 신남쪽 계단과 만나는 곳의 임시 벽을 뺀다
NB=os.environ.get('NB','')                                              # 1이면 옆 승강장 구역과 함께 쓴다: 옆 구역 몫의 배경은 빛 계산에만 쓰고 저장하지 않는다
_add=B.add;BGF=[0]
SOUTH=os.environ.get('SOUTH','') and NB                                  # 1이면 7~16번선 남쪽 구역(z_jrp7s)이 서쪽을 채운다: 7번선 서쪽(y -186 북쪽)은 배경으로 돌린다
def bg(v):BGF[0]=1 if v and NB else 0                                   # 켜 두면 재질 이름 뒤에 |99가 붙는다. bake.py는 그대로 읽고 export.py는 건너뛴다
B.add=lambda mat,*a,**k:_add(mat+('|99' if BGF[0] else ''),*a,**k)
Z0=5.10;ZR=Z0-1.10;ZB=Z0-1.27;TJ=json.load(open(ZDIR+'/tracks.json'));rgp=np.random.default_rng(56)
from scipy.interpolate import CubicSpline
exec(compile(open(f'{ZDIR}/kit.py').read(),f'{ZDIR}/kit.py','exec'))
WE,EE=off('6',1.5),off('5',-1.5);M15=mid(WE,EE);PF=(WE,EE);DR=lambda y:(lambda g:np.array([g,1.])/np.hypot(g,1))(float(TC['6'](y,1)+TC['5'](y,1))/2)
PY0,PY1=-284.,-56.;YD=-186.                                             # 남쪽 끝, 북쪽 끝, 위층 콩코스가 끝나는 곳
SLB=10.9;CE=3.50                                                        # 콩코스 밑면(추정), 남쪽 천장 높이(추정)
WT=.15
def roofz(WE,EE,y,x):return (Z0+3.80 if y>YD else Z0+CE+.02)
SB=sbox((49.04,-123.88),(46.00,-124.52),(43.04,-110.43),(46.08,-109.79))   # 신남쪽 개찰구에서 내려오는 계단(zone-south-ground의 p56)
SF6=PR.Fr(B,(36.02,-59.50),(.0849,-.9964),Z0);HOLE6=sq(SF6,-1.50,1.50,0,7.4);BOX6=sq(SF6,-1.65,1.65,0,10.23)      # 지하 연결 통로로 내려가는 계단: 위 끝, 내려가는 방향의 반대쪽
# ---- 바닥
F1=RS(WE,EE,PY0,PY1,Z0,Z0,True,.09);HS=unary_union([SB,HOLE6]);bands(F1,WE,EE,PY0,PY1,HS,None,flo='zq_tile');edge(WE,EE,PY0,PY1,.2);solid_floor(WE,EE,PY0,PY1,HS)
TE=(-330.,-2.);YS=-190. if SOUTH else -40.
XC,XE=mid(off('7',0),off('6',0)),mid(off('5',0),off('4',0));YJ=-40.                # 제 몫의 서쪽 끝(y -40 북쪽), 동쪽 끝. y -40 북쪽의 7번선 서쪽은 7~16번선 구역 몫
IN6=lambda s:(lambda y:W2p(SF6,s*1.6*np.sign(SF6.ex[0]),0)[0]+(np.asarray(y)-W2p(SF6,s*1.6*np.sign(SF6.ex[0]),0)[1])*SF6.ey[0]/SF6.ey[1])      # 계단 상자의 양옆(s=-1 서쪽, 1 동쪽). 승강장이 상자보다 좁아지는 곳에서는 폭 0
rib('zq_ballast',off('8',-26.),sh(WE,.46),TE[0],YS,ZB,ZB,.3,uvm=1.5);rib('zq_ballast',XC,sh(WE,.46),YS,TE[1],ZB,ZB,.3,uvm=1.5);rib('zq_ballast',lambda y:np.where((y>PY1-3)&(y<-49.2),np.maximum(sh(EE,-.46)(y),IN6(1)(y)),sh(EE,-.46)(y)),XE,*TE,ZB,ZB,.3,uvm=1.5)
bg(1);rib('zq_ballast',off('8',-26.),XC,YS,TE[1],ZB,ZB,.3,uvm=1.5);rib('zq_ballast',XE,off('1',6.),*TE,ZB,ZB,.3,uvm=1.5);bg(0)
for a,b in((TE[0],PY0),(-49.2,TE[1])):rib('zq_ballast',sh(WE,.44),sh(EE,-.44),a,b,ZB,ZB,.4,uvm=1.5)
rib('zq_ballast',lambda y:np.minimum(sh(WE,.44)(y),IN6(-1)(y)-.004),IN6(-1),PY1,-49.2,ZB,ZB,.3,uvm=1.5);rib('zq_ballast',IN6(1),lambda y:np.maximum(sh(EE,-.44)(y),IN6(1)(y)+.004),PY1,-49.2,ZB,ZB,.3,uvm=1.5)
def track(k,sl=True,y0=TE[0],y1=TE[1]):
    for d in(-.5335,.5335):
        a,b=off(k,d-.034),off(k,d+.034);rib('zq_rail',a,b,y0,y1,ZR,ZR,step=2.5)
        for e,s in((a,-1),(b,1)):rib('zq_rust',e,e,y0,y1,ZR-.15,ZR,step=2.5,n=(s,0,0))
    if sl:
        f=TC[k]
        for y in np.arange(y0+.3,y1,.62):x=float(f(y));g=float(f(y,1));t=np.array([g,1.])/np.hypot(g,1);n=np.array([t[1],-t[0]]);B.box('zq_sleep',(x,y,ZB-.02),n*1.0,t*.11,.12)
for k in('6','5'):track(k,True,-300.,-2. if NB else -30.)
track('7',True,-300.,YS);track('8',False,-215.,YS);bg(1);track('7',True,YS,-30.);track('8',False,YS);track('4',True,-300.,-30.);track('3',False);track('2',False);track('1',False);bg(0)
for k in('6','5','4'):
    bg(k=='4');f=TC[k];Y=np.arange(-300,-40,2.5);B.tube('zq_dark',np.c_[f(Y),Y,np.full(len(Y),ZR+5.0)],.013,4)
bg(0)
# ---- 형광등: 양 가장자리를 따라 이어진 두 줄
def tubes(WE,EE,y0,y1,step=2.5,z=3.44,w=1.05):
    for s,e in((-1,WE),(1,EE)):
        f=sh(e,-s*w)
        for y in np.arange(y0+1.3,y1-1.2,step):
            g=float(f(y+.1)-f(y))/.1;u=np.array([g,1.])/np.hypot(g,1);n=np.array([u[1],-u[0]]);c=np.array([float(f(y)),y]);B.box('zq_white',(*c,Z0+z),n*.13,u*1.22,.06,bottom=True)
            for d in(-.06,.06):B.tube('tube',[(*(c+n*d-u*1.17),Z0+z-.03),(*(c+n*d+u*1.17),Z0+z-.03)],.018,8)
            lamp(*c,Z0+z-.05)
tubes(WE,EE,PY0,PY1)
# ---- 북쪽: 콩코스 밑면과 베이지색 철골, 선로 사이의 굵은 기둥
W0,E0=off('8',-26.),off('1',8.);
for a,b,p,q,g in(((XC,XE,YD,-2.,0),(W0,XC,YD,-2.,1)) if SOUTH else ((W0,XE,YD,YJ,0),(XC,XE,YJ,-2.,0),(W0,XC,YJ,-2.,1)))+((XE,E0,YD,-2.,1),) if NB else((W0,E0,YD,-2.,0),):bg(g);RU=RS(a,b,p,q,SLB,SLB,False,.5);RU.put('zq_deck',strip(a,b,p,q).difference(SB),2.4)
bg(0)
COLD=[-61.7-8.9*i for i in range(14)]                                   # 콩코스 기둥 줄, 간격 8.9m(사진 각도로 계산)
def isb(x,y,m=.4):return SB.buffer(m).contains(Point(x,y))
for y in COLD+[YD+.4]:
    d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(M15(y)),y])
    e_=float((float(XE(y))-c[0])/n[0]);w_=float((float(XC(y))-c[0])/n[0]) if SOUTH else -34.
    for a,b,g in(((-34.,w_,1),) if SOUTH else ())+(((w_,-1.9,0),(1.9,e_,0),(e_,44.,1)) if SB.buffer(.5).intersects(LineString([c-n*4,c+n*4])) else((w_,e_,0),(e_,44.,1))):
        bg(g);p,q=c+n*a,c+n*b;bar('zq_beam',(*p,SLB-.48),(*q,SLB-.48),.30,.95);bar('zq_beam',(*p,SLB-.95),(*q,SLB-.95),.46,.05)
bg(0)
for f,w,h,g in[(sh(M15,x),.16,.42,x>8 or (SOUTH and x<-6)) for x in(-14.,-10.,-7.5,-5.,-2.6,2.6,5.,7.5,10.,14.,18.)]+[(off('6',-1.85),.30,.80,0),(off('5',1.85),.30,.80,0),(off('4',3.4),.30,.80,1),(off('7',-3.),.30,.80,SOUTH)]:
    bg(g)
    A=np.arange(YD,-1.,8.9)
    for a,b in zip(A,A[1:]):bar('zq_beam',(float(f(a)),a,SLB-h/2),(float(f(b)),b,SLB-h/2),w,h)
for y in COLD:
    for i,f in enumerate((off('6',-1.85),off('5',1.85),off('4',3.4),off('7',-3.),off('8',-5.),off('8',-13.))):
        bg(i==2 or (SOUTH and i>2));x=float(f(y));d=DR(y);n=np.array([d[1],-d[0]]);B.box('zq_beam',(x,y,ZB),n*.30,d*.30,SLB-.9-ZB,res=.35)
        for s in(-1,1):bar('zq_beam',(x+n[0]*s*.25,y+n[1]*s*.25,SLB-2.2),(x+n[0]*s*1.5,y+n[1]*s*1.5,SLB-.9),.22,.22)
bg(0)
# 승강장 위의 회색 철골 틀과 H형강 기둥
COLN=[y for y in COLD if y!=-88.4 and not -124.5<y<-101.];S_G='zq_slate'
for y in COLD:
    d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(M15(y)),y]);h=half(WE,EE,y)-.35;cut=SB.buffer(.3).intersects(LineString([c-n*h,c+n*h]))
    for s,o_ in((-1,1.8),(1,1.7)):
        p=c+n*s*(h-o_);t=n*s
        if y in COLN:
            F=PR.Fr(B,p,-d,Z0)
            for u in(-.14,.128):F.box(S_G,-.15,.15,u,u+.012,0,3.70,'xXyY')
            F.box(S_G,-.007,.007,-.128,.13,0,3.70,'xX')
            F.quad('zq_at3',(-.36,-.36,.012),(.72,0,0),(0,.72,0),uv=AP3['bump']);block(F,-.2,.2,-.2,.2,3.7)
            for sy in(-1,1):
                G=PR.Fr(B,p+d*sy*.15,d*sy,Z0);pic(G,'hazard',0,-.004,2.3,.30,.5);(pic(G,'hira5',0,-.02,.85,.25,1.17) if s>0 else pic(G,'nosm',0,-.006,1.3,.27,.34));G.box('zq_white',-.13,.13,-.018,0,.85,2.02,'xXzZ') if s>0 else None
            G=PR.Fr(B,p+n*s*.2,-d,Z0);G.box('zq_ymark',-.07,.07,-.09,.09,1.5,1.82,'xXyYzZ');G.box('zq_white',-.12,.12,-.012,.012,2.05,2.52,'xXzZ');pic(G,'emg',0,-.014,2.05,.24,.46);pic(PR.Fr(B,p+n*s*.2,d,Z0),'emg',0,-.014,2.05,.24,.46)
        if not cut:bar(S_G,(*(c+n*s*.05),Z0+3.82),(*(c+n*s*(h+.2)),Z0+3.82),.16,.24)
        else:bar(S_G,(*(c+n*s*2.6),Z0+3.82),(*(c+n*s*(h+.2)),Z0+3.82),.16,.24)
A=np.arange(YD,PY1+.1,8.9/2)
for a,b in zip(A,A[1:]):
    for e,o_ in((WE,.15),(WE,2.15),(EE,-.15),(EE,-2.05)):f=sh(e,o_);bar(S_G,(float(f(a)),a,Z0+3.90),(float(f(b)),b,Z0+3.90),.14,.20)
    if not -128<a<-104:
        for x in(-1.4,1.4):f=sh(M15,x);bar(S_G,(float(f(a)),a,Z0+4.0),(float(f(b)),b,Z0+4.0),.10,.12)
    for e,o_ in((WE,.7),(EE,-.7),(WE,1.5),(EE,-1.4)):f=sh(e,o_);B.tube('zq_steel',[(float(f(a)),a,Z0+3.99),(float(f(b)),b,Z0+3.99)],.035,6)
# ---- 남쪽: 가장자리는 평평한 흰 판, 가운데는 기둥 사이마다 부푼 흰 천장(사진)
COLS=[-194.,-203.2,-213.,-222.6,-232.3,-242.,-251.7,-261.4,-271.1];IW,IE=2.75,2.2;SY0=PY0-.6
aL,aR=sh(WE,IW),sh(EE,-IE)
for e,i,s in((WE,aL,1),(EE,aR,-1)):
    rib('zq_vault',sh(e,-s*.35),i,SY0,YD,Z0+CE+.53,Z0+CE+.50,None,uvm=1.6)
    o=sh(e,-s*.35);rib('zq_vault',o,i,SY0,YD,Z0+CE,Z0+CE,.18,n=(0,0,-1),uvm=1.6);rib('zq_white',o,o,SY0,YD,Z0+CE-.02,Z0+CE+.55,.3,n=(-s,0,0));rib('zq_vault',i,i,SY0,YD,Z0+CE,Z0+CE+.40,.18,n=(s,0,0))
    for j in np.arange(SY0+.6,YD,2.42):B.quad('zq_dark',(float(o(j)),j,Z0+CE-.002),(float(i(j)-o(j)),0,0),(0,-.015,0),sub=(3,1))
def vault(y0,y1,n=14):
    a=np.linspace(-1,1,n*2+1);A_,B_=np.meshgrid(a,a);Y=(y0+y1)/2+B_*(y1-y0)/2;L,R=aL(Y),aR(Y);X=(L+R)/2+A_*(R-L)/2;h=np.minimum(1-A_**2,1-B_**2);Z=Z0+CE+.40+.85*h**.85
    P=np.stack([X,Y,Z],-1);gx=np.gradient(P,axis=1);gy=np.gradient(P,axis=0);N=np.cross(gx,gy);N/=np.linalg.norm(N,axis=-1)[...,None];N*=-np.sign(N[...,2:3]);m=len(a);F=[]
    for i in range(m-1):
        for j in range(m-1):q=i*m+j;F+=[[q,q+m,q+1],[q+1,q+m,q+m+1]]
    B.addfix('zq_vault',P.reshape(-1,3),N.reshape(-1,3),np.c_[X.ravel(),-Y.ravel()]/1.6,F,None,False)
    B.addfix('zq_vault',P.reshape(-1,3)+[0,0,.10],-N.reshape(-1,3),np.c_[X.ravel(),-Y.ravel()]/1.6,[f[::-1] for f in F],None,False)      # 위에서 보이는 면
    for s in(1,-1):
        t=np.linspace(-1,1,29);y=(y0+y1)/2+t*(y1-y0)/2;l,r=aL(y),aR(y);x=(l+r)/2+s*t*(r-l)/2;z=Z0+CE+.40+.85*(1-t**2)**.85-.05;B.tube('zq_steel',np.c_[x,y,z],.06,8)
VY=[SY0]+[y for y in COLS[::-1]]+[YD]
for a,b in zip(VY,VY[1:]):vault(a,b)
for y in VY[1:-1]:                                                       # 칸 사이의 보
    l,r=float(aL(y)),float(aR(y));B.box('zq_vault',((l+r)/2,y,Z0+CE),((r-l)/2,0),(0,.16),.44,bottom=True)
for y,s in((SY0,1),(YD,-1)):l,r=float(WE(y))-.35,float(EE(y))+.35;B.quad('zq_white',*(((r,y,Z0+CE),(l-r,0,0)) if s>0 else((l,y,Z0+CE),(r-l,0,0))),(0,0,.55),res=.2) if 0 else None
B.quad('zq_white',(float(EE(YD))+.35,YD+.02,Z0+CE),(float(WE(YD)-EE(YD))-.7,0,0),(0,0,SLB-Z0-CE),res=.3)       # 콩코스 쪽 끝 벽
bg(1);B.quad('zq_louv',(float(W0(YD)),YD-.05,SLB-.3),(float(E0(YD)-W0(YD)),0,0),(0,0,7.5),res=.8,uvm=7);bg(0)
CX=[]
for y in COLS:
    for e,o_,s in((WE,2.35,-1),(EE,-1.8,1)):
        x=float(e(y))+o_;q=.24;CX.append((x,y));B.lathe('zq_slate',x,y,[(q,Z0+.0),(q,Z0+.6),(q,Z0+1.2),(q,Z0+1.8),(q,Z0+2.4),(q,Z0+3.0),(q,Z0+CE)],20);B.lathe('zq_dark',x,y,[(q+.01,Z0),(q+.01,Z0+.08)],20)
        P=box(x-q,y-q,x+q,y+q);ccl(list(P.exterior.coords)[:-1],Z0,Z0+3.6,True);SOLIDZ.append(np.array(P.exterior.coords[:-1]));u0,v0,u1,v1=AP['hazard'];w_=2*.248*np.sin(np.pi/12)
        for a in np.arange(12)*np.pi/6:n_=np.array([np.cos(a),np.sin(a)]);G=PR.Fr(B,(x+n_[0]*.2406,y+n_[1]*.2406),n_,Z0);k_=int(round(a/(np.pi/6)))%3;G.quad('zq_at',(-w_/2,-.006,1.95),(w_,0,0),(0,0,.52),uv=(u0+(u1-u0)*k_/3,v0,u0+(u1-u0)*(k_+1)/3,v1))
        for sy in(-1,1):F=PR.Fr(B,(x,y+sy*q),(0,sy),Z0);F.box('zq_white',-.13,.13,-.03,0,.75,1.93,'xXyzZ');pic(F,'hira5' if (s>0)==(sy>0) else 'yel',0,-.033,.76,.25,1.15)
        F=PR.Fr(B,(x+s*.30,y),(0,-1),Z0);F.box('zq_ymark',-.07,.07,-.10,.10,1.55,1.87,'xXyYzZ');F.box('zq_white',-.12,.12,-.012,.012,2.05,2.52,'xXzZ');pic(F,'emg',0,-.014,2.05,.24,.46);pic(PR.Fr(B,(x+s*.30,y),(0,1),Z0),'emg',0,-.014,2.05,.24,.46)
RAISEDZ=[(Z0,False,strip(WE,EE,PY0,PY1))]
southbox(SB,'zq_white',True)
OUTZ=strip(WE,EE,PY0+.02,PY1-.02)
for f in('dress','stair56','back'):exec(compile(open(f'{ZDIR}/{f}.py').read(),f'{ZDIR}/{f}.py','exec'))
