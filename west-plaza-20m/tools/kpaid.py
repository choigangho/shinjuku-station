# 게이오 개찰구 안쪽 콩코스, 백화점 쪽 개찰구 줄과 홀, JR 쪽으로 내려가는 통로
# 기둥은 실내지도와 사진 네 곳이 함께 맞는 격자(동서 10m x 남북 6.93m, 계산). 구멍·난간·개찰구 줄 자리는 사진 방위로 계산, 아래층 안쪽은 추정
KN_=-KS;z=KZ;RW=lambda i,k:np.array([-135.85,98.52])+KE*10*i+KS*6.93*k          # 기둥 격자: i 동쪽, k 남쪽
PF=KZ-26*.16                                                                      # 구멍 바닥(계단 26단에서 끊음, 추정)
fl_=lambda u,t,f,z_=KZ:PR.Fr(B,ku(u,t),f,z_)
def solidq(p,q,z0=KZ,z1=KZ+2.2):p,q=np.array(p,float),np.array(q,float);B.col.append(np.array([[[*p,z0],[*q,z0],[*q,z1]],[[*p,z0],[*q,z1],[*p,z1]]]))
# ---------- 낮은 천장과 경계
KSKC=Flat(ZL,False,(LOWZ.bounds[0]-.1,LOWZ.bounds[1]-.1,LOWZ.bounds[2]+.1,LOWZ.bounds[3]+.1),.16);KSKC.put('kceil2',LOWZ,2.4)
beam=unary_union([kr(-9.9,14.0,-5.7,-6.1),kr(-9.9,14.0,-19.5,-19.9)]);east=LineString(EW)
for a,b in bwalls(LOWZ):                                                          # 낮은 천장 둘레의 세로 면(번호판과 동쪽 띠는 따로)
    m=(a+b)/2;M_=Point(m);L=np.hypot(*(b-a))
    if L<.05 or PAIDK.exterior.distance(M_)<.1 or beam.contains(M_) or east.distance(M_)<.12:continue
    B.quad('panelw',(*a,ZL),(*(b-a),0),(0,0,KC2-ZL),.16,2.)
def disc(c,z_,r=.38):
    B.lathe('trim',*c,[(r+.05,z_),(r+.05,z_-.018),(r,z_-.018)],28);t=np.linspace(0,2*np.pi,25)[:-1];V=np.c_[c[0]+r*np.cos(t),c[1]+r*np.sin(t),np.full(24,z_-.014)];B.addfix('lamp',np.r_[V,[[*c,z_-.014]]],np.tile([0,0,-1.],(25,1)),np.zeros((25,2)),[[i,(i+1)%24,24] for i in range(24)]);LAMPS.append((*c,z_-.05,6))
for u in np.arange(-19.6,22,3.0):
    for t in np.arange(-7.6,-58,-4.5):
        c=ku(u,t)
        if LOWZ.buffer(-.7).contains(Point(c)):disc(c,ZL)
for y in np.arange(62.5,106.5,3.6):                                               # 동쪽 통로
    for x in([-116.6] if y>76 else [-117.6,-115.2]):
        c=np.array([x-(y-70)*.1 if y>76 else x,y])
        if LOWZ.buffer(-.4).contains(Point(c)) and all(np.hypot(*(np.array(l[:2])-c))>1.6 for l in LAMPS[-60:]):disc(c,ZL)
# ---------- 번호가 적힌 기운 벽(북쪽 면과 남쪽 면)
def slant(t,f,u0,u1,items):
    F=fl_((u0+u1)/2,t,f,0.);W=u1-u0;H_=KC2-ZL;s=.55/H_;F.quad('panelw',(-W/2,0,ZL),(W,0,0),(0,-.55,H_),res=.10);sg=1 if f@KE*0+(F.ex[:2]@KE)>0 else -1
    F.box('kstrip',-W/2,W/2,-.02,.34,ZL-.03,ZL+.02,'yz');F.quad('panelw',(W/2,.34,ZL),(-W,0,0),(0,0,H_),res=.2)
    for u,w,h,zz,k,at in items:
        x=(u-(u0+u1)/2)*sg;F.quad(at,(x-w/2,-s*(zz-ZL)-.012,zz),(w,0,0),(0,-s*h,h),uv=(A5 if at[2]=='5' else A7)[k],sub=(4,3))
        if k in('led','pmap','clock'):F.quad('blackm',(x-w/2-.06,-s*(zz-.05-ZL)-.006,zz-.05),(w+.12,0,0),(0,-s*(h+.1),h+.1),sub=(3,2))
LEDS=lambda u:[(u,2.5,.23,ZL+.42+.27*q,'led','at5lit') for q in range(4)]
slant(-5.9,KN_,-9.8,14.0,[(-6.4,1.5,1.35,ZL+.28,'n3','at5'),*LEDS(-3.7),(-1.75,.58,.58,ZL+.78,'clock','at5lit'),(7.6,2.5,1.3,ZL+.3,'n12','at5'),*LEDS(4.9),(2.75,.58,.58,ZL+.78,'clock','at5lit')])
slant(-19.7,KS,-13.2,14.0,[(-9.4,1.5,1.35,ZL+.28,'n3','at5'),*LEDS(-6.6),(-4.4,.58,.58,ZL+.78,'clock','at5lit'),(-.9,5.0,1.30,ZL+.3,'pmap','at7lit'),(3.7,.58,.58,ZL+.78,'clock','at5lit'),*LEDS(6.0),(9.4,2.5,1.3,ZL+.3,'n12','at5')])
# ---------- 구멍: 옆벽, 바닥, 유리 난간, 계단, 에스컬레이터
def vpier(u,t,dz=0):
    """V자로 벌어진 회색 기둥 한 쌍: 아래는 모이고 위는 1.2m씩 벌어짐(사진)"""
    for s in(-1,1):
        b,tp=ku(u+s*.22,t),ku(u+s*1.25,t);e,n=KE,KN_;P=lambda c,hw,hn,zz:[np.array([*(c-e*hw-n*hn),zz]),np.array([*(c+e*hw-n*hn),zz]),np.array([*(c+e*hw+n*hn),zz]),np.array([*(c-e*hw+n*hn),zz])]
        lo,hi=P(b,.24,.42,PF),P(tp,.42,.62,ZL-.03)
        k=(KZ+.3-PF)/(ZL-PF);md=[a+(b_-a)*k*0+np.array([0,0,KZ+.3-PF]) for a,b_ in zip(lo,hi)]
        ls=[lo,md]+[[a+(b_-a)*q for a,b_ in zip(md,hi)] for q in(.2,.4,.6,.8,1.)]
        for A,C in zip(ls,ls[1:]):
            for i in range(4):V=np.array([A[i],A[(i+1)%4],C[(i+1)%4],C[i]]);nn=np.cross(V[1]-V[0],V[3]-V[0]);nn/=np.linalg.norm(nn);B.addfix('plaster',V,np.tile(nn,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
def stairn(u0,u1,side,rails=(0,1),n=26):
    """side 1: 북쪽 끝에서 남쪽으로 내려감, -1: 남쪽 끝에서 북쪽으로"""
    t=TN if side>0 else TS_;f=KN_ if side>0 else KS;F=fl_((u0+u1)/2,t,f);w=(u1-u0)/2-.06;L=n*.31
    for i in range(n):F.quad('step',(-w,i*.31,-(i+1)*.16),(2*w,0,0),(0,.31,0),res=.16,uvm=1.2);F.quad('nose',(-w,i*.31-.015,-i*.16+.003),(2*w,0,0),(0,.045,0),sub=(5,1));F.quad('step',(w,i*.31,-(i+1)*.16),(-2*w,0,0),(0,0,.16),sub=(6,1),uvm=1.2)
    for s in(-1,1):V=np.array([F.p((s*(w+.03),0,.02)),F.p((s*(w+.03),L,-n*.16+.02)),F.p((s*(w+.03),L,-n*.16-.3)),F.p((s*(w+.03),0,-.34))]);[B.addfix('panelw',V,np.tile(F.d((q,0,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]]) for q in(-1,1)]
    xs=[-w+.06,w-.06]+([0.] if w>1.6 else [])
    for x in xs:
        for h,r in((.86,.021),(.62,.017)):F.tube('steel',[(x,-.25,h),(x,.05,h),(x,L,-n*.16+h)],r)
        for q in np.arange(0,L,1.55):F.tube('steel',[(x,q,-.516*q),(x,q,-.516*q+.86)],.016,6)
    solidq(F.p((-w-.05,.04,0))[:2],F.p((w+.05,.04,0))[:2],KZ,KZ+2.)
    for q in range(max(2,int(2*w/.3))):                                          # 계단 앞 점자블록 두 줄
        for j in(0,1):c=F.p((-w+.15+q*.3,-.42-.3*j,0));B.box('ktac',c,F.ex[:2]*.148,F.ey[:2]*.148,.004,uvm=.6)
    if u0<-3 and u1>3 or u0==-1.5:F.quad('at5',(-min(w,.95),-1.52,.004),(2*min(w,.95),0,0),(0,.42,0),uv=A5['stop'])
def escal(u,t0,f,L_,two=False):
    """t0에서 f 반대쪽으로 내려가는 에스컬레이터"""
    F=fl_(u,t0,f);w=.50;tn=np.tan(np.radians(30));dz=L_*tn
    for i in range(int(L_/.4)):F.box('blackm',-w,w,.9+i*.4,.9+(i+1)*.4,-(i+1)*.4*tn-.02,-(i+1)*.4*tn,'Z');F.quad('msteel',(-w,.9+i*.4,-(i+1)*.4*tn),(2*w,0,0),(0,0,.4*tn));F.quad('yellowm',(-w,.9+i*.4,-(i+1)*.4*tn+.004),(2*w,0,0),(0,.03,0))
    F.quad('msteel',(-w,-.1,.006),(2*w,0,0),(0,1.0,0))
    for s in(-1,1):
        x=s*(w+.14);F.box('panelw',x-.12,x+.12,-.15,.9,0,.16,'xXyZ')
        for n_ in(-1,1):
            for m_,a,b in(('panelw',-.5,.16),('kglasst',.16,.86)):V=np.array([F.p((x+.03*n_,.9,a)),F.p((x+.03*n_,.9+L_,a-dz)),F.p((x+.03*n_,.9+L_,b-dz)),F.p((x+.03*n_,.9,b))]);B.addfix(m_,V,np.tile(F.d((n_,0,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
            F.quad('kglasst',(x+.03*n_,-.3,.16),(0,1.2,0) if n_>0 else (0,1.2,0),(0,0,.70)) if n_>0 else F.quad('kglasst',(x+.03*n_,.9,.16),(0,-1.2,0),(0,0,.70))
        F.tube('rubber',[(x,-.28,.30),(x,-.42,.55),(x,-.36,.80),(x,-.2,.92),(x,.9,.92),(x,.9+L_,.92-dz)],.036)
    solidq(F.p((-w-.3,.0,0))[:2],F.p((w+.3,.0,0))[:2],KZ,KZ+2.)
def monitor(u,t,f,k='wa'):F=fl_(u,t,f);F.box('panelw',-.52,.52,-.10,.16,0,1.05,'xXyYZ',res=.12,collide=True);F.box('blackm',-.50,.50,-.13,-.10,1.02,1.62,'xXyzZ');F.box('blackm',-.50,.50,-.10,.02,1.02,1.62,'xXYzZ');F.quad('at7lit',(-.46,-.134,1.06),(.92,0,0),(0,0,.52),uv=A7[k],sub=(3,2))
OPEN={'N':[(-7.8,-5.9),(-13.5,-10.2),(-3.3,3.95),(7.2,9.1)],'S':[(-17.9,-15.9),(-10.0,-8.1),(-7.7,-6.4),(-3.1,-1.8),(-1.5,1.2),(7.3,8.7),(9.0,11.2),(11.5,13.6)]}
for W_ in WELLS:
    r=np.array(orient(W_).exterior.coords)[:]
    for a,b in zip(r,r[1:]):                                                      # 안쪽을 보는 면
        L=np.hypot(*(b-a))
        if L<.1:continue
        k=max(1,int(L/9))
        for i in range(k):p,q=a+(b-a)*i/k,a+(b-a)*(i+1)/k;B.quad('panelw',(*q,PF),(*(p-q),0),(0,0,KZ-PF),.16,2.)
        m=(a+b)/2-KO2;ns=abs((b-a)@KE)/L>.5;side='N' if (-m@KS)>-8 else 'S'
        if ns and L>0:                                                            # 북쪽·남쪽 끝: 트인 곳을 뺀 난간
            ua,ub=sorted((((a-KO2)@KE),((b-KO2)@KE)));t_=-(m@KS);cur=ua;ops=sorted(o for o in OPEN[side] if o[0]>ua-.2 and o[1]<ub+.2) if min(abs(t_-TN),abs(t_-TS_))<.3 else ([(-13.5,-10.2)] if t_<-10 else [])
            for o in ops+[(ub,ub)]:
                if o[0]-cur>.25:kglass(ku(cur,t_),ku(o[0],t_))
                cur=o[1]
        else:kglass(a,b)
    EXTRA.append(np.array(orient(W_).exterior.coords))
    v,f=tri(W_);x0,y0,x1,y1=W_.bounds;ch=B.plane_chart((x0,y0,PF),(x1-x0,0,0),(0,y1-y0,0),.25);B.addfix('kapron',np.c_[v,np.full(len(v),PF)],np.tile([0,0,1.],(len(v),1)),v/3.6,f,B.cuv(ch,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0)))
for a in(-7.8,-5.9,-1),(-3.3,3.95,-1),(7.2,9.1,-1):stairn(a[0],a[1],1)
for a in(-17.9,-15.9),(-10.0,-8.1),(-1.5,1.2),(9.0,11.2),(11.5,13.6):stairn(*a,-1)
for u in(-7.05,-2.45,8.0):escal(u,TS_,KS,6.0);monitor(u,TS_-.75,KS,('wa','wb')[int(u)%2])
for u in(-12.75,-11.0):escal(u,-12.5,KN_,6.2)
for u,t in((-8.0,-17.2),(-2.2,-17.2),(4.6,-17.2),(10.6,-17.2),(-8.6,-7.6),(-1.6,-7.6),(5.2,-7.6),(10.6,-7.6)):vpier(u,t)
for W_ in WELLS:                                                                  # 구멍 아래의 빛(추정)
    for u in np.arange(-16.5,14,3.2):
        for t in(-7.,-12.4,-17.8):
            c=ku(u,t)
            if W_.buffer(-.4).contains(Point(c)):LAMPS.append((*c,KZ-.4,6))
# 흰 상자 안내판(화살표), 화분
def arrbox(u,t,f,k):F=fl_(u,t,f,KZ);F.box('panelw',-.62,.62,-.11,.11,.35,1.18,'xXyYzZ',res=.12);F.quad('at7lit',(-.58,-.114,.40),(1.16,0,0),(0,0,.74),uv=A7[f'arr{k}'],sub=(3,2));[F.box('steel',x-.02,x+.02,-.02,.02,0,.35,'xXyY') for x in(-.4,.4)]
for i in range(4):
    arrbox(-3.05,-8.6-i*1.45,-KE,i);arrbox(3.7,-8.6-i*1.45,KE,3-i)
    if i<3:arrbox(-14.0,-6.2-i*1.45,KE,i)
def plant(u,t,k='wooddk',s=1.):
    p=ku(u,t);B.box(k,(*p,KZ),KE*.45,KN_*.21,.46,.12,1.,True)
    for a_ in range(110):
        v=R.normal(0,1,3);v/=np.linalg.norm(v);g=np.array([*p,KZ+.78*s])+(v*np.array([.42,.24,.36*s])*R.uniform(.4,1));s_=.10;u_=np.cross(v,R.normal(0,1,3));u_/=np.linalg.norm(u_);w_=np.cross(v,u_);V=np.array([g-u_*s_-w_*s_*.4,g+u_*s_-w_*s_*.4,g+u_*s_*.2+w_*s_]);B.addfix('leaf',V,np.tile(v,(3,1)),V[:,:2],[[0,1,2]])
for u,t,k in((-9.0,-3.85,'wooddk'),(8.0-1.6,-4.0,'wooddk'),(5.0,-4.6,'panelw'),(-5.35,-20.0,'wooddk'),(4.6,-6.4,'panelw'),(-5.4,-7.4,'panelw'),(-14.6,-24.8,'panelw')):plant(u,t,k,1.25 if t<-19 else 1.)
# ---------- 파란 기둥, 개찰구 줄의 기둥, 홀의 기둥
def vcap(c,hw,k):
    """기둥 위쪽으로 갈수록 짙어지는 보라색 빛과 천장 밑의 얇은 갓"""
    for f in(KE,KS,-KE,-KS):PR.Fr(B,c+f*(hw+.006),f,0.).quad('at7lit',(-hw,0,3.55),(2*hw,0,0),(0,0,KC2-3.55),uv=A7[k],sub=(2,6))
    B.box('vglow',(*c,4.90),KE*(hw+.20),-KS*(hw+.20),.04,None,1.,False,True)
def kviolet(c,mat,hw=.50):
    kbox(c,hw,mat,KC2);vcap(c,hw,'gb' if mat=='kblue' else 'gw')
def onc(c,f,x,z_,w,h,k,at='at7lit',hw=.50):F=PR.Fr(B,c+f*(hw+.004),f,KZ);F.box('steel',x-w/2-.02,x+w/2+.02,-.02,0,z_-.02,z_+h+.02,'xXyzZ');F.quad(at,(x-w/2,-.024,z_),(w,0,0),(0,0,h),uv=(A5 if at[2]=='5' else A7)[k],sub=(3,3))
for i in(-1,0,1):
    c=RW(i,3);kviolet(c,'kblue');onc(c,KS,.0,1.05,.62,.86,f'b{i+1}');onc(c,-KE,.0,1.0,.60,.84,f'b{(i+2)%4}');onc(c,KS,0,2.15,.34,.30,'toilet' if 0 else 'note','at7');onc(c,KN_,0,1.1,.6,.84,'b3')
for i in(-1,0,1):kviolet(RW(i,4),'panelw')
MLC=[np.array(p) for p in((-142.1,62.95),(-141.5,56.25),(-131.5,57.15),(-130.75,50.6))]
for q,c in enumerate(MLC):
    kviolet(c,'panelw')
    if q>1:B.box('panelw',(*c,KZ+.05),KE*.70,-KS*.70,1.80,.10,2.,True);KCOLS[-1]=(c[0],c[1],.70,KZ);[onc(c,f,0,.35,.9,1.36,f'b{(q+j)%4}' if j%2 else 's%d'%(j//2),'at7lit' if j%2 else 'at5lit',.70) for j,f in enumerate((KE,KS,-KE,KN_))]
kviolet(np.array([-122.45,65.05]),'panelw',.95)
# ---------- 개찰구 줄: 백화점 쪽(서), 연락구(가운데), 연락구 동쪽
PP._C['kgateg']={k.replace('prop_salmon','msteel').replace('prop_blue','mbase'):v for k,v in PP.load('odq_gate').items()};PP._C['kgatey']={k.replace('prop_salmon','yellowm').replace('prop_blue','mbase'):v for k,v in PP.load('odq_gate').items()};PP._C['kgatep']={k.replace('prop_salmon','kgate').replace('prop_blue','mbase'):v for k,v in PP.load('odq_gate').items()};PP._C['jgate']={k.replace('prop_salmon','jrgreen').replace('prop_blue','mbase'):v for k,v in PP.load('odq_gate').items()}
PP._C['kgate_e2']={k.replace('prop_salmon','msteel').replace('prop_blue','mbase'):v for k,v in PP.load('odq_gate_end').items()}
def gline(a,b,kinds,uv,front,head=True,zh=2.62,wide=3):
    """개찰기 한 줄과 매달린 표시. front: 표지가 보는 쪽"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));n=len(kinds);F=PR.Fr(B,(a+b)/2,front,KZ);G2=PR.Fr(B,(a+b)/2,-np.array(front),KZ);WG=1.35;s0=(L-.7-WG)/(n-2);gx=[-L/2+.35+k*s0+(WG-s0 if k>wide else 0) for k in range(n)];sp_=s0      # 한 칸은 넓은 통로(휠체어용)
    for k,nm in enumerate(kinds):x=gx[k];PP.place(B,nm,*F.p((x,0,0))[:2],PP.facing(*front),KZ)
    if not head:return F,L,sp_
    F.box('panelw',-L/2,L/2,-.24,.24,zh,zh+.36,'xXyYz',res=.12);F.box('msteel',-L/2,L/2,-.25,.25,zh-.04,zh,'xXyYz',res=.12);F.box('panelw',-L/2,L/2,-.18,.18,zh+.36,zh+1.02,'xXyYZ',res=.12);[F.box('steel',x-.03,x+.03,-.03,.03,zh+1.02,KC2-KZ,'xXyY') for x in np.linspace(-L/2+.5,L/2-.5,4)]
    w=min(L-.2,8.6)
    for Q in(F,G2):
        Q.quad('at7lit',(-w/2,-.185,zh+.38),(w,0,0),(0,0,.62),uv=A7[uv],sub=(14,2))
        for k in range(n-1):
            g0,g1=(gx[k],gx[k+1]) if Q is F else (-gx[n-1-k],-gx[n-2-k]);x=(g0+g1)/2;p=1 if kinds[k if Q is F else n-1-k] in('kgatep','kgate') else 0;Q.quad('at7lit',(x-sp_*.47,-.245,zh+.03),(sp_*.94,0,0),(0,0,.30),uv=A7['ic' if p else 'ind'],sub=(3,1))
    return F,L,sp_
C0,C1,C2,C3=RW(-1,4),RW(0,4),RW(1,4),np.array([-114.75,72.72]);e=KE
gline(C0+e*.62,C1-e*2.35,['kgateg','kgate','kgate','kgateg','kgate','kgateg','kgateg','kgateg'],'dep',KS)
gline(C1+e*1.75,C2-e*.62,['kgateg','kgatep','kgateg','kgateg','kgatep','kgateg','kgatep','kgateg','kgate_e2'],'kw',KS)
gline(C2+e*.62,C3-e*.10,['jgate','kgatep','kgatep','jgate','jgate','kgatey','kgatey','kgatey','kgate_e2'],'kw',KS,zh=2.02) if 0 else gline(C2+e*.62,C3-e*.10,['jgate','kgatep','kgatep','jgate','jgate','kgatey','kgatey','kgatey','kgate_e2'],'kw',KS,head=False)
for a,b in((RW(-1,4)-e*.62,np.array([-145.0,69.7])),):F=PR.Fr(B,(a+b)/2,KS,KZ);L=np.hypot(*(b-a));F.box('panelw',-L/2,L/2,-.05,.05,0,KC2-KZ,'yY',res=.14,collide=True)
# 안내소(기둥을 둘러싼 낮은 창구와 위의 큰 흰 판)
def desk(c,hx,hy,h=1.02,navy=True):
    c=np.array(c,float);B.box('panelw',(*c,KZ),KE*hx,KN_*hy,h-.10,.10,2.,True);B.box('white',(*c,KZ+h-.05),KE*(hx+.04),KN_*(hy+.04),.05,None,1.,False,True)
    if navy:B.box('mnavy',(*c,KZ+h-.24),KE*(hx+.006),KN_*(hy+.006),.12)
IC=C1+KS*.6-e*.35
desk(IC-e*1.55,.32,1.75);desk(IC+KN_*1.55+e*.1,1.35,.30);desk(IC-KN_*1.75+e*.55,.95,.30);desk(IC+e*1.55-KN_*.1,.30,1.45)
B.box('panelw',(*IC,KZ+2.75),e*1.75,KN_*1.75,KC2-KZ-2.75,.12,2.,False,True)
for f,k in((-e,1.751),(KS,1.751),(e,1.751),(KN_,1.751)):F=PR.Fr(B,IC+f*k,f,KZ);F.quad('at7',(-.75,-.004,2.82),(1.5,0,0),(0,0,1.5),uv=A7['q'],sub=(3,3)) if f@KS<.5 else F.quad('at5',(-1.0,-.004,2.80),(2.0,0,0),(0,0,1.56),uv=A5['info'],sub=(3,3))
for p,q in((-1.55,.7),(-1.55,-.6),(0.4,1.55),(1.5,.4)):F=PR.Fr(B,IC+e*p+KN_*q,-e,KZ);F.box('plastic',-.17,.17,-.12,.12,1.02,1.40,'xXyYZ');F.quad('blackm',(-.14,-.124,1.12),(.28,0,0),(0,0,.24))
KCOLS.append((IC[0],IC[1],1.2,KZ))
# ---------- 백화점 쪽 홀: 서쪽 발매기 벽, 붙박이 벽, 남쪽 끝
F,L=fascia('panelw',(-144.72,66.1),(-143.22,51.7),KZ,KC2,KE,.12,th=.03);zt=KZ
F.box('blackm',-L/2+2.6,L/2-.5,-.42,0,zt+.08,zt+.74,'xXy',collide=True,res=.12);F.box('bluem',-L/2+2.6,L/2-.5,-.46,0,zt+.74,zt+.80,'xXyzZ');F.box('panelw',-L/2+2.6,L/2-.5,-.44,0,zt,zt+.08,'xXy')
F.box('panelw',-L/2,L/2,-.50,0,zt+2.02,zt+3.95,'xXyzZ',res=.12);F.quad('at5lit',(-L/2+.3,-.505,zt+2.12),(L-.6,0,0),(0,0,.86),uv=A5['fare'],sub=(16,2));F.box('blackm',-L/2,L/2,-.52,-.49,zt+3.0,zt+3.06,'xXyzZ');F.box('lampw',-L/2,L/2,-.504,-.50,zt+3.10,zt+3.80,'y');F.box('tube',-L/2+.1,L/2-.1,-.60,-.54,zt+3.90,zt+3.95,'xXyYz');F.box('tube',-L/2+.3,L/2-.4,-.44,-.38,zt+1.97,zt+2.0,'xXyYz')
for k in range(9):
    x=-L/2+3.4+k*1.18;PP.place(B,('odq_ticket_blue','odq_ticket_white','odq_ticket_blue2')[k%3],*F.p((x,-.012,0))[:2],PP.facing(*KE),KZ);p=F.p((x,-.7,0));LAMPS.append((p[0],p[1],KZ+1.98,2)) if k%2==0 else 0
for x in np.arange(-L/2+1,L/2,1.8):p=F.p((x,-.85,0));LAMPS.append((p[0],p[1],KZ+3.92,2))
F.box('doorg',-L/2+.9,-L/2+2.0,-.03,0,zt,zt+1.95,'xXyZ')
pl('rack_mag',F.p((-L/2+.35,-.05,0))[:2],KE,KZ)
F,L=fascia('darkrib',(-146.28,75.5),(-145.05,69.65),KZ,KC2,KE,.12,th=.03) if 0 else fascia('darkrib',(-145.62,74.85),(-145.02,69.75),KZ,KC2,KE,.12,th=.03)
F.box('panelw',-1.9,-.9,-.05,0,zt+.8,zt+2.0,'xXyzZ');F.quad('at7',(-1.85,-.055,zt+.85),(.9,0,0),(0,0,1.1),uv=A7['note'],sub=(2,2))
for u,t in((-9.7,-26.4),):plant(u-.3,t,'panelw',1.4)
F,L=fascia('panelw',(-153.6,74.8),(-146.4,75.45),KZ,ZL,KN_,.12,th=.03);F.box('doorg',-.2,.75,-.03,0,zt,zt+2.1,'xXyZ');F.quad('at7',(-.45+1.6,-.02,zt+1.4),(.5,0,0),(0,0,.36),uv=A7['note']);F.box('panelw',1.5,3.4,-.5,0,zt,zt+1.35,'xXyZ',res=.12,collide=True)
def blank(a,b,front,mat='shutterw',z1=2.6):
    F,L=fascia('panelw',a,b,KZ,ZL,front,.14,th=.03);F.quad(mat,(-L/2+.15,-.02,KZ),(L-.3,0,0),(0,0,z1),res=.14,uvm=1.92);return F,L
blank((-149.55,47.6),(-149.15,42.1),KE);F,L=fascia('panelw',(-137.4,43.45),(-127.9,44.5),KZ,ZL,KN_,.12,th=.03)
for x in(-2.6,.4):F.box('steel',x-.75,x+.75,-.05,0,zt,zt+2.25,'xXyZ');F.box('msteel',x-.62,x-.01,-.058,-.05,zt,zt+2.12,'y');F.box('msteel',x+.01,x+.62,-.058,-.05,zt,zt+2.12,'y')      # 승강기 문(사진)
F.quad('at7lit',(2.2,-.03,zt+.9),(1.7,0,0),(0,0,.62),uv=A7['wb'],sub=(3,2))
F,L=fascia('panelw',(-128.25,48.85),(-123.45,49.35),KZ,KC2,KN_,.12,th=.03);F.box('steel',-L/2+.3,L/2-.3,-.05,0,zt,zt+2.5,'xXyZ');F.quad('shutterw',(-L/2+.4,-.055,zt),(L-.8,0,0),(0,0,2.4),res=.12,uvm=1.92);F.quad('at5lit',(-1.6,-.06,zt+2.6),(3.2,0,0),(0,0,.36),uv=A5['up'],sub=(6,1))
F,L=fascia('panelw',(-121.4,51.3),(-122.1,57.9),KZ,KC2,-KE,.12,th=.03)
for x in(-2.0,.6):F.box('trim',x-.05,x+1.75,-.05,0,zt+.7,zt+2.05);F.quad('at7lit',(x,-.055,zt+.75),(1.7,0,0),(0,0,1.25),uv=A7['wa' if x<0 else 'wb'],sub=(4,3))
# JR 연락 개찰구와 울타리, 기둥을 둘러싼 흰 사무 상자
SB=np.array([-132.3,64.3]);B.box('panelw',(*SB,KZ),KE*1.25,KN_*1.05,1.78,.10,2.,True);B.box('mnavy',(*SB,KZ+1.44),KE*1.257,KN_*1.057,.16);kbox(SB,.50,'panelw',KC2);KCOLS[-1]=(SB[0],SB[1],1.05,KZ);vcap(SB,.50,'gw')
J0,J1=np.array([-130.85,64.55]),np.array([-126.5,61.45]);jn=np.array([(J1-J0)[1],-(J1-J0)[0]])/np.hypot(*(J1-J0));jn=jn if jn[1]>0 else -jn
gline(J0,J1,['jgate','jgate','jgate','jgate','jgate','kgate_e2'],'jr',jn,wide=2)
def pfence(a,b,h=1.0):
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));d=(b-a)/L
    for zz in(h,.14):B.tube('steel',[[*a,KZ+zz],[*b,KZ+zz]],.021,8)
    for t in np.linspace(0,L,max(2,int(L/1.6)+1)):B.tube('steel',[[*(a+d*t),KZ],[*(a+d*t),KZ+h]],.021,8)
    for t in np.arange(.13,L,.13):B.tube('steel',[[*(a+d*t),KZ+.14],[*(a+d*t),KZ+h]],.008,5)
    solidq(a,b,KZ,KZ+1.7)
pfence((-126.4,61.35),(-122.1,60.75));pfence(SB+KN_*1.06+KE*.2,IC-KN_*2.05+e*.5);pfence(SB+KE*1.3+KN_*.9,J0+jn*.5)
# ---------- 동쪽: 위층 창과 그림 띠, 그 아래 낮은 통로, 전시창, 정산기
for a,b in zip(EW,EW[1:]):
    F,L=fascia('panelw',a,b,ZL-.02,KC2,-KE,.14);fascia('panelw',a,b,ZL-.02,KC2,KE,.3,th=.12)
    n=max(1,round(L/5.6))
    for k in range(n):w=L/n;x=-L/2+k*w;F.quad('at7lit',(x+.03,-.012,ZL+.08),(w-.06,0,0),(0,0,.86),uv=A7['bill'] if b[1]>70 else A7['wa'],sub=(8,2));F.quad('at7lit',(x,-.012,ZL+1.02),(w,0,0),(0,0,KC2-ZL-1.06),uv=A7['win'],sub=(8,2))
    F.box('steel',-L/2,L/2,-.03,.12,ZL-.05,ZL-.02,'yz')
ew=lambda y:np.array([np.interp(y,[63.2,107.0],[-113.7,-118.15]),y]);NE=np.array([-.995,-.1010])
def eface(y0,y1,mat='panelw',z1=ZL,th=.03):return fascia(mat,ew(y0),ew(y1),KZ,z1,-KE,.12,th=th)
F,L=eface(84.6,89.6);F.box('panelw',-L/2,L/2,-.42,0,0+KZ,KZ+.72,'xXyZ',res=.12,collide=True);F.quad('at7',(-L/2+.05,-.05,KZ+.78),(L-.1,0,0),(0,0,.92),uv=A7['bill'],sub=(8,3));F.quad('glass',(-L/2+.02,-.40,KZ+.74),(L-.04,0,0),(0,0,.0+.02));F.box('mnavy',-L/2,L/2,-.43,-.40,KZ+1.74,KZ+1.90,'xXyzZ')
for zz in(1.95,2.12):F.box('tube',-L/2+.1,L/2-.1,-.36,-.30,KZ+zz,KZ+zz+.05,'xXyYz')
for x in np.arange(-L/2+.6,L/2,1.3):p=F.p((x,-.6,0));LAMPS.append((p[0],p[1],KZ+1.93,2))
F,L=eface(77.2,83.4);F.box('stone',-L/2+.2,L/2-1.6,-.62,0,KZ+.70,KZ+.82,'xXyzZ',res=.12,collide=True);F.box('panelw',-L/2+.2,L/2-1.6,-.50,0,KZ,KZ+.70,'xXy',res=.12)
for k in range(3):x=-L/2+.95+k*1.28;PP.place(B,('odq_ticket_blue','odq_ticket_blue2','odq_ticket_white')[k],*F.p((x,-.10,0))[:2],PP.facing(*-KE),KZ+.08);F.quad('at7lit',(x-.58,-.02,KZ+1.86),(1.16,0,0),(0,0,.60),uv=A7['sale'],sub=(3,2))
F.box('doorg',L/2-1.35,L/2-.35,-.03,0,KZ,KZ+2.05,'xXyZ')
F,L=eface(73.6,76.9);F.quad('mshut',(-L/2+.2,-.02,KZ),(L-.4,0,0),(0,0,2.2),res=.12,uvm=1.92)
pl('vending_white',ew(91.0)-KE*.02,-KE,KZ);pl('vending_red',ew(92.3)-KE*.02,-KE,KZ);pl('extinguisher',ew(94.2)-KE*.02,-KE,KZ) if PP.INFO['extinguisher']['kind']!='ceiling' else None
F,L=eface(95.5,106.2);F.box('doorg',-2.2,-1.1,-.03,0,KZ,KZ+2.05,'xXyZ')
for x in(-.2,2.2):F.box('steel',x-.06,x+1.96,-.05,0,KZ+.8,KZ+2.12,'xXyzZ');F.quad('at7lit',(x,-.055,KZ+.86),(1.9,0,0),(0,0,1.20),uv=A7['wb' if x>1 else 'wa'],sub=(4,3))
# ---------- 서쪽 통로: 광고판과 긴 등, 산 이름판과 골판 띠
WA=np.array([-155.1,88.2]);WB_=np.array([-153.75,75.0])
F,L=fascia('panelw',WA,WB_,KZ,KC2,KE,.12,th=.03)
for k in range(8):x=-L/2+.5+k*1.56;F.box('steel',x-.04,x+1.46,-.05,0,KZ+.55,KZ+1.90,'xXyzZ');F.quad('at7lit' if k%2 else 'at5lit',(x,-.055,KZ+.60),(1.42,0,0),(0,0,1.25),uv=A7['wa' if k%4==1 else 'wb'] if k%2 else A5['big'],sub=(3,3))
def trough(F,L,p0=.3):
    F.box('panelw',-L/2,L/2,-.40,0,KZ+2.30,KZ+2.42,'xXyzZ',res=.12);F.box('panelw',-L/2,L/2,-.42,-.38,KZ+2.10,KZ+2.44,'xXyYzZ');F.box('tube',-L/2+.1,L/2-.1,-.24,-.18,KZ+2.24,KZ+2.29,'xXyYz')
    for x in np.arange(-L/2+.6,L/2,1.3):p=F.p((x,-.55,0));LAMPS.append((p[0],p[1],KZ+2.1,2))
trough(F,L);F.box('hydr' if 0 else 'panelw',L/2-.45,L/2-.05,-.08,0,KZ+.8,KZ+1.9,'xXyzZ')
F,L=fascia('panelw',(-156.0,99.3),(-155.12,88.3),KZ,KC2,KE,.14,th=.03);trough(F,L)
for k in range(6):x=-L/2+.6+k*1.7;F.box('steel',x-.04,x+1.56,-.05,0,KZ+.55,KZ+1.90,'xXyzZ');F.quad('at7lit' if k%2==0 else 'at5lit',(x,-.055,KZ+.60),(1.52,0,0),(0,0,1.25),uv=A7['wb' if k%4==0 else 'wa'] if k%2==0 else A5['wall'],sub=(3,3))
F.box('mnavy',-L/2+.5,L/2-.3,-.05,0,KZ+2.62,KZ+3.35,'xXyzZ');F.quad('at5lit',(-L/2+.6,-.055,KZ+2.66),(L-1.0,0,0),(0,0,.65),uv=A5['wall'],sub=(12,2));F.quad('slats',(-L/2,-.02,KZ+3.4),(L,0,0),(0,0,KC2-KZ-3.4),res=.14,uvm=1.)
# 서쪽 통로 위의 줄무늬 환기 천장
q=[ku(-19.4,-6.5),ku(-15.2,-6.5),ku(-15.2,-12.6),ku(-18.9,-12.6)]
for k in range(24):a=q[3]+(q[0]-q[3])*(k+.5)/24;b=q[2]+(q[1]-q[2])*(k+.5)/24;B.box('trim',(*(a+b)/2,KC2-.14),(b-a)/2,KN_*.03,.12,bottom=True)
# ---------- 천장의 등 띠
kstrips(KO2,-.25,2.3,PAIDK.intersection(kr(-23,26,-20.6,-60)).difference(LOWZ.buffer(.1)),KC2,.36,3.0,.5) if 0 else None
# ---------- 점자블록: 가운데 통로와 개찰구 앞(사진)
ktac(ku(-4.6,-1.0),ku(-4.6,-23.4));ktac(ku(-20.6,-22.9),ku(14.6,-22.9));ktac(ku(-17,-21.4),ku(-17,-22.8));ktac(ku(12.6,-21.4),ku(12.6,-22.8));ktac(ku(-4.6,-23.1),RW(0,4)-e*3.1+KN_*1.0);ktac(RW(0,4)-e*3.1-KN_*1.0,RW(0,6)-e*3.1);ktac(np.array([-129.6,69.4]),np.array([-116.2,68.6]))
# ---------- JR 쪽 계단과 지하 통로
F=PR.Fr(B,PO,-PE,KZ);w=3.3;n=19;rh=(KZ-PZ)/n;rn=.30                                 # F: y가 동쪽
for i in range(n-1):F.quad('step',(-w,i*rn,-(i+1)*rh),(2*w,0,0),(0,rn,0),res=.14,uvm=1.2);F.quad('nose',(-w,i*rn-.02,-i*rh+.003),(2*w,0,0),(0,.05,0),sub=(12,1))
F.quad('step',(-w,-.35,-.001),(2*w,0,0),(0,.35,0),sub=(12,1))
for i in range(n):F.quad('step',(w,i*rn,-(i+1)*rh),(-2*w,0,0),(0,0,rh),res=.14,uvm=1.2)
B.col.append(np.array([[F.p((-w,.02,0)),F.p((w,.02,0)),F.p((w,(n-1)*rn,PZ-KZ))],[F.p((-w,.02,0)),F.p((w,(n-1)*rn,PZ-KZ)),F.p((-w,(n-1)*rn,PZ-KZ))]]))
for s in(-1,1):
    x=s*w;o=(x,0,PZ-KZ-.1) if s<0 else (x,5.45,PZ-KZ-.1);F.quad('panelw',o,(0,5.45,0) if s<0 else (0,-5.45,0),(0,0,ZL-PZ+.1),res=.12,uvm=2.,collide=True)
    for zz,r_ in((.86,.022),(.64,.018)):F.tube('steel',[(x-s*.09,-.0,zz),(x-s*.09,.3,zz),(x-s*.09,(n-1)*rn,PZ-KZ+zz+.05),(x-s*.09,(n-1)*rn+.3,PZ-KZ+zz+.05)],r_)
    F.box('steel',x-.13,x+.13,5.33,5.47,PZ-KZ,.2,'xXyY')
fs_=lambda y0,y1,z_,m,r_:F.quad(m,(-w,y1,z_),(2*w,0,0),(0,y0-y1,0),res=r_,uvm=2.4)
fs_(0,5.3,ZL-KZ,'kceil',.14);HP=2.62;F.quad('panelw',(w,5.3,PZ-KZ+HP),(-2*w,0,0),(0,0,ZL-PZ-HP),res=.12) if 1 else F.quad('panelw',(-w,3.0,PZ-KZ+HP),(2*w,0,0),(0,0,ZL-PZ-HP),res=.12)
for x in(-2.,0,2.):
    for y in(.7,2.0,3.4,4.8):p=F.p((x,y,ZL-KZ));downl(p[0],p[1],ZL);LAMPS[-1]=(p[0],p[1],ZL-.05,6)
pf=Flat(PZ,True,(PASS.bounds[0]-.1,PASS.bounds[1]-.1,PASS.bounds[2]+.1,PASS.bounds[3]+.1),.14);pf.put('pfloor',PASS,4.8,True)
G=PR.Fr(B,PO,-PE,PZ);L0,L1_=5.4,45.4
fs2=lambda x0,x1,y0,y1,z0,z1,m:G.quad(m,(x0,y1,z0),(x1-x0,0,z1-z0),(0,y0-y1,0),res=.14,uvm=2.4)
fs2(-w,-1.9,5.3,L1_,2.25,HP,'panelw');fs2(-1.9,1.9,5.3,L1_,HP,HP,'panelw');fs2(1.9,w,5.3,L1_,HP,2.25,'panelw')                       # 가장자리가 낮아지는 천장
for y in np.arange(5.4,45,2.4):G.quad('kstrip',(-1.9,y+.012,HP-.002),(3.8,0,0),(0,-.024,0),sub=(6,1))
for s in(-1,1):
    for k in range(5):y0=L0+k*8.;G.quad('panelw',(s*w,y0 if s<0 else y0+8.,0),(0,8. if s<0 else -8.,0),(0,0,2.27),res=.12,uvm=2.,collide=True)
    G.box('mbase',min(s*w,s*(w-.02)),max(s*w,s*(w-.02)),L0,L1_,0,.12,'xXZ');G.box('panelw',min(s*w,s*(w-.24)),max(s*w,s*(w-.24)),7.0,L1_-.5,2.12,2.20,'xXyYzZ')
    for k in range(12):
        y=8.0+k*3.1;Q=PR.Fr(B,G.p((s*(w-.004),y+1.2,0))[:2],-s*G.ex[:2],PZ)
        G.box('tube',min(s*(w-.10),s*(w-.17)),max(s*(w-.10),s*(w-.17)),y-.2,y+2.6,2.06,2.11,'xXyYz')
        for j in(0,1):Q.box('steel',-1.2+j*1.2,-.02+j*1.2,-.06,0,.80,1.92,'xXyzZ');Q.quad('at7lit',(-1.17+j*1.2,-.064,.84),(1.12,0,0),(0,0,1.04),uv=A7[f'b{(k*2+j+(s>0))%4}'],sub=(3,3))
        for yy in(y+.5,y+1.9):p=G.p((s*(w-.42),yy,2.05));LAMPS.append((p[0],p[1],p[2],3))
G.quad('panelw',(-w,L1_,0),(2*w,0,0),(0,0,HP),res=.14,collide=True);G.quad('shutterw',(-w+.3,L1_-.02,0),(2*w-.6,0,0),(0,0,2.2),res=.14,uvm=1.92)   # 통로 동쪽 끝(이어지는 계단은 아직 안 만듦)
for y in(5.75,L1_-.9):
    for q_ in range(int(2*w/.3)-1):
        for j in(0,1):c=G.p((-w+.3+q_*.3,y+.3*j,0));B.box('ktac',c,G.ex[:2]*.148,G.ey[:2]*.148,.004,uvm=.6)
# 떠 있는 안내: 가운데 통로, 홀
def khang(c,f,w_,uv,zz=2.35,h=.40,at='at5lit'):
    F=PR.Fr(B,c,f,KZ);G_=PR.Fr(B,c,-np.array(f),KZ);F.box('blackm',-w_/2-.05,w_/2+.05,-.05,.05,zz-.04,zz+h+.04,'xXyYzZ')
    for Q in(F,G_):Q.quad(at,(-w_/2,-.054,zz),(w_,0,0),(0,0,h),uv=(A5 if at[2]=='5' else A7)[uv],sub=(6,2))
    for x in(-w_*.35,w_*.35):F.box('steel',x-.012,x+.012,-.012,.012,zz+h,KC2-KZ,'xXyY')
khang(np.array([-137.0,52.0]),KN_,2.6,'yel',2.5,.44);khang(np.array([-120.2,67.5]),-KE,2.4,'yel2',2.0,.40) if 0 else None
PP.place(B,'exit_sign',*ku(-4.8,-19.0),PP.facing(*KS),ZL)

# 안내소 판 바로 옆의 천장 등은 빛 계산에서 뺀다(판이 하얗게 타는 것을 막음)
LAMPS[:]=[l for l in LAMPS if not(np.hypot(l[0]-IC[0],l[1]-IC[1])<2.7 and l[2]>4.5)]
