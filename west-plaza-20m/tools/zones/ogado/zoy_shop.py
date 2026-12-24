# 오모이데요코초의 가게 칸: 꼬치집, 미닫이문 가게, 셔터, 벽과 설비, 전당포, 표 가게, 자판기. zone.py에서 exec로 읽는다(zoy_kit.py 다음)
# 칸의 자리와 너비, 층 높이는 추정. 가게 이름, 상품, 상표는 모두 지어낸 것
UVM=dict(zoy_shut=3.8,zoy_tin=3.2,zoy_wdk=1.1,zoy_whn=1.1,zoy_sid=1.5,zoy_mor=3.,zoy_til=1.,zoy_asp=3.,zoy_ilb=2.4,zg_step=1.2,zg_shut=1.9);TIN,WDK,WHN,SID,MOR,TIL=['zoy_'+k for k in('tin','wdk','whn','sid','mor','til')]
LK=10                                                                         # bake.py의 따뜻한 전구
def shift(F):return (F.a[0]*.73+F.a[1]*1.37)%9
def wq(mat,F,u0,u1,z0,z1,o=0.,res=.06,back=False,grain=False):
    """앞면. 그림이 칸마다 되풀이되지 않게 자리에 따라 밀어 놓음. grain이면 결을 눕힘"""
    if u1-u0<.01 or z1-z0<.01:return
    m=UVM.get(mat,2.);s=shift(F)+o*3.7;a,b=(u1,u0) if back else (u0,u1);q=[(a,z0),(b,z0),(b,z1),(a,z1)];P4(mat,[F.p(u,o,z) for u,z in q],res,uv=[((z+s)/m,u/m) if grain else ((u+s)/m,-z/m) for u,z in q])
def ws(mat,F,v,o0,o1,z0,z1,s=1,res=.06):
    """옆면. s=1이면 u가 커지는 쪽을 봄"""
    m=UVM.get(mat,2.);Q=[(o1,z0),(o0,z0),(o0,z1),(o1,z1)];Q=Q if s>0 else [Q[1],Q[0],Q[3],Q[2]];P4(mat,[F.p(v,o,z) for o,z in Q],res,uv=[((o+v+shift(F))/m,-z/m) for o,z in Q])
def wh(mat,F,u0,u1,o0,o1,z,down=False,res=.08):
    m=UVM.get(mat,2.);s=shift(F);q=[(u0,o1),(u1,o1),(u1,o0),(u0,o0)];q=q[::-1] if down else q;P4(mat,[F.p(u,o,z) for u,o in q],res,uv=[((u+s)/m,o/m) for u,o in q])
gz=lambda F,u:float(Fz(*F.p(u,.02,0)[:2]))+.012                               # 가게 바닥은 앞길의 비탈을 따름
def niche(F,A,Z,dp,g,zs,back,side_=None,floor='zg_step',ceil=WDK,res=.06):
    side_=side_ or back;wq(back,F,A,Z,g-.08,zs,-dp,res);ws(side_,F,A,-dp,0,g-.08,zs,1,res);ws(side_,F,Z,-dp,0,g-.08,zs,-1,res);P4(floor,[F.p(A,.0,gz(F,A)),F.p(Z,.0,gz(F,Z)),F.p(Z,-dp,gz(F,Z)),F.p(A,-dp,gz(F,A))],res,uv=[(A/1.2,0),(Z/1.2,0),(Z/1.2,dp/1.2),(A/1.2,dp/1.2)]);wh(ceil,F,A,Z,-dp,0.,zs,True,.1);P4('zg_conc',[F.p(A,.004,gz(F,A)-.3),F.p(Z,.004,gz(F,Z)-.3),F.p(Z,.004,gz(F,Z)),F.p(A,.004,gz(F,A))],.08)
def bulb(F,u,o,z,drop=.35,lamp=True):
    """갓 달린 전구"""
    L=loc(F,u,o,z);pipe(L.pt([(0,0,0),(0,0,-drop)]),.004,4,'blk');q=L.at(0,0,-drop-.08);rev(q,[(.115,0),(.112,.012),(.045,.06),(.022,.088)],'dgrn' if int(u*7)%2 else 'wht',12);rev(q,[(.001,-.038),(.026,-.026),(.028,-.004),(.018,.02)],'lyel',8,LIT)
    if lamp:LAMPS.append((*F.p(u,o,0)[:2],z-drop-.13,LK))
def bottles(F,u0,u1,o,z,g,big=.4,dens=.76):
    u=u0+.05
    while u<u1-.04:
        e=g.random();b=g.random()<big
        if e<.045 and u1-u>.72:
            q=pick('shelf' if big>.35 else ['pv_tb_mixed'],F.p(u,o,0))
            pv(loc(F,u+pvw(q)/2,o,z),q);u+=pvw(q)+.05;continue
        if e<dens:bottle(loc(F,u,o+g.uniform(-.02,.02),z,g.uniform(0,6.)),int(g.integers(24)),b,False)
        u+=(.128 if b else .102)+(g.uniform(.1,.25) if e>.96 else 0)
def stack(L,n=6,i=0):
    """겹쳐 놓은 접시"""
    rev(L,[(.05,0)]+[q for j in range(n) for q in((.086,.012+j*.022),(.076,.020+j*.022))],('wht','navy','bmb','lgry')[i%4],10);rev(L,[(.082,.0+n*.022),(.05,-.008+n*.022),(.001,-.008+n*.022)],('wht','lblu','bmb','wht')[i%4],10)
def stand(F,u,o,g,k,rot=0.,w=.44,h=.66):
    """A자 세움판(칠판)"""
    L=loc(F,u,o,g,rot)
    for s in(1,-1):
        q=Loc(L.O,L.X*s,L.Y*s,L.Z).at(0,.13,0);q=Loc(q.O,q.X,q.Y+q.Z*0,q.Z);t=q.tip(.16);cube(t,'brn',-w/2,w/2,-.012,.012,0,.86,.004);a,b=t.pt([-w/2+.03,.0135,.16]),t.pt([w/2-.03,.0135,.16]);c=t.pt([w/2-.03,.0135,.82]);d=t.pt([-w/2+.03,.0135,.82]);P=[a,b,c,d];n=np.cross(b-a,d-a)
        if n@t.Y<0:P=[b,a,d,c]
        P4(AT,P,None,uv=AY[k])
def frame_(F,u0,u1,z0,z1,o,k='dbrn',t=.045,d=.035):L=loc(F,0,o,0);[cube(L,k,*q,.004) for q in((u0,u0+t,0,d,z0,z1),(u1-t,u1,0,d,z0,z1),(u0+t,u1-t,0,d,z0,z0+t),(u0+t,u1-t,0,d,z1-t,z1))]
def slide(F,u0,u1,z0,z1,o,st=0,k='dbrn'):
    """미닫이 유리문 한 짝"""
    L=loc(F,0,o,0);frame_(F,u0,u1,z0,z1,o,k,.05);zk=z0+(.62,.30,.85)[st%3]
    wq(WDK,F,u0+.05,u1-.05,z0+.045,zk,o+.026,.07);cube(L,k,u0+.05,u1-.05,0,.035,zk,zk+.05,.004);F.q('kglasst',u0+.05,u1-.05,zk+.05,z1-.045,o+.017)
    if st%3==0:[cube(L,k,u-.009,u+.009,.004,.030,zk+.05,z1-.045) for u in np.linspace(u0+.05,u1-.05,5)[1:-1]];[cube(L,k,u0+.05,u1-.05,.006,.028,z-.009,z+.009) for z in np.linspace(zk+.05,z1-.045,4)[1:-1]]
    elif st%3==2:[cube(L,k,u-.007,u+.007,.004,.030,zk+.05,z1-.045) for u in np.arange(u0+.11,u1-.06,.062)]
    cube(L,'blk',u1-.040,u1-.012,.030,.038,z0+.88,z0+1.06,.003)
def eave(F,u0,u1,z,kind,seed=0,d=.46):
    """차양: 골함석, 천, 널"""
    if kind=='awn':awn(F,u0,u1,z+.10,d+.12,('org','dred','grn','navy','org','crm')[seed%6],seed,.17)
    elif kind=='tin':
        corr(F.p(u0,.01,z+.12),F.p(u1,.01,z+.12),np.r_[F.n*d,-.14]);L=loc(F,0,0,0);cube(L,'dbrn',u0,u1,d-.05,d-.015,z-.062,z-.022,.004)
        for u in np.arange(u0+.08,u1,max(.5,(u1-u0-.16)/3-.001)):pipe([F.p(u,.01,z+.10),F.p(u,d-.03,z-.03)],.016,6,'dbrn');pipe([F.p(u,.01,z-.22),F.p(u,d*.6,z+.015)],.012,6,'dbrn')
    else:
        a,b=np.array([0.,z+.10]),np.array([d,z-.03]);P4(WDK,[F.p(u0,b[0],b[1]),F.p(u1,b[0],b[1]),F.p(u1,a[0],a[1]),F.p(u0,a[0],a[1])],.1,uv=[(u0/1.1,0),(u1/1.1,0),(u1/1.1,-.45),(u0/1.1,-.45)]);P4(WDK,[F.p(u0,a[0],a[1]-.02),F.p(u1,a[0],a[1]-.02),F.p(u1,b[0],b[1]-.02),F.p(u0,b[0],b[1]-.02)],.1,(1.1,1.1));L=loc(F,0,0,0);cube(L,'dbrn',u0,u1,d-.012,d+.012,z-.075,z-.02,.004);n=int((u1-u0)/.42)+1
        for u in np.linspace(u0+.04,u1-.04,n):
            for q in(.028,):pipe([F.p(u,0.,z+.115),F.p(u,d,z-.012)],.016,5,'brn')
        [pipe([F.p(u,.01,z-.24),F.p(u,d*.7,z-.03)],.016,6,'dbrn') for u in(u0+.08,u1-.08)]
def lanterns(F,u0,u1,z,o,cs,step=.60,r=.112,h=.30):
    n=max(1,int((u1-u0)/step));w=(u1-u0)/n
    pipe([F.p(u0-.02,o,z+.004),F.p(u1+.02,o,z+.004)],.005,4,'blk')
    q_=np.random.default_rng(int(abs(F.a[1]*7+u0*13))).choice([.86,.95,1.,1.05,1.22],n)
    for j in range(n):
        if (j*3+int(abs(F.a[1])*3+u0*5))%5<3:pv(loc(F,u0+w*(j+.5),o,z),'lan',18*sin(j*3.+u0));continue
        lantern_y(loc(F,u0+w*(j+.5),o,z,.6*sin(j*2.3+u0)).tip(.05*sin(j*5.1)),cs[j%len(cs)] if (j*7+int(u0*9))%5 else (3,7,0,5)[j%4],r*q_[j],h*q_[j]*(1.+.18*sin(j*3.1+z)),cord=.04+.03*(j%3==1))
INN=[(WHN,WHN),(TIL,WHN),(WHN,WDK),(MOR,WHN),(WHN,WHN),(WDK,WHN)]
def stall(F,A,Z,o,g,zt,i,dp,wide=True):
    """길로 트인 꼬치집: 계산대, 둥근 의자, 화덕, 진열장, 술병 선반, 차림표"""
    c=np.random.default_rng(i*13+5);zs=g+2.28;w=Z-A;bk,sd=INN[i%6];niche(F,A,Z,dp,g,zs,bk,sd);wq(WDK,F,A,Z,zs,zt,0.);wh(WDK,F,A,Z,-.10,0.,zs-.001,True,.1);fl=i%2;U=(lambda u:A+Z-u) if fl else (lambda u:u)
    L=loc(F,0,0,0);deep=dp>1.45;c0,c1=(-.98,-.52) if deep else (-.92,-.50);gap=.52 if w>1.9 else .0;x0,x1=sorted((U(A+.015),U(Z-gap-.015)))
    front=(WDK,WHN,TIL,'red','dgrn')[i%5];zc=g+.90
    if front in('red','dgrn'):cube(L,front,x0,x1,c0+.04,c1-.05,g,zc,.006,f='xXY');[cube(L,'dbrn',u-.012,u+.012,c1-.052,c1-.042,g,zc,.002) for u in np.arange(x0+.02,x1,.24)]
    else:wq(front,F,x0,x1,g,zc,c1-.05);ws(front,F,x1,c0,c1-.05,g,zc,1);ws(front,F,x0,c0,c1-.05,g,zc,-1)
    cube(L,'lwood' if i%3 else 'wood',x0-.01,x1+.01,c0,c1,zc,zc+.045,.010,f='xXyYz');wh(WHN if i%3 else WDK,F,x0,x1,c0+.01,c1-.01,zc+.0455,False,.05);zc+=.046;cube(L,'brn',x0,x1,c1-.16,c1-.12,g+.16,g+.19,.006)
    busy=[];a,b=x0+.05,x1-.05;kind=i%4;co=c0+.15                                 # 계산대 위: 화덕이나 진열장은 뒤쪽 끝에
    if kind in(0,2) and b-a>1.5:showcase(loc(F,a,co,zc),min(1.15,(b-a)*.55));busy.append((a,a+min(1.15,(b-a)*.55)))
    if kind in(1,2) and b-a>1.7:q=.78;grill(loc(F,b-q,co,zc-.02),q);busy.append((b-q,b));hood(F,b-q-.05,b+.05,co,zs)
    u=a+.12
    while u<b-.1:
        r=c.random();of=c1-.13
        if any(p-.1<u<q+.1 for p,q in busy):of=c1-.10;r=r*.6+.4
        q_=pick('table',F.p(u,of,0),b-u,.30) if c.random()<.36 and not any(p-.1<u+.2<q+.1 for p,q in busy) else None
        if q_ and u+pvw(q_)<b:pv(loc(F,u+pvw(q_)/2,of-.02,zc),q_,c.uniform(-9,9));u+=pvw(q_)+c.uniform(.06,.2);continue
        if r<.22:tray(loc(F,u+.05,of,zc,c.uniform(-.1,.1)));u+=.12
        elif r<.42:mug(loc(F,u,of,zc,c.uniform(0,6)),r<.36)
        elif r<.72:q=loc(F,u,of,zc);dish(q,int(c.integers(4)),.07);[skewer(loc(F,u-.02+.03*j,of,zc+.030,.2),j) for j in range(int(c.integers(0,3)))]
        elif r<.86:bottle(loc(F,u,of,zc,c.uniform(0,6)),int(c.integers(24)),r<.80)
        else:mug(loc(F,u,of,zc,2.));dish(loc(F,u+.14,of,zc),1,.06);u+=.10
        u+=c.uniform(.16,.30)
    n=max(1,int((x1-x0-.16)/.47));sk=int(c.integers(4));sp=pick('stool',F.p((x0+x1)/2,-.25,0))
    for j in range(n):
        us=x0+.10+(x1-x0-.2)*(j+.5)/n
        if i%3 or j==n-1:pv(loc(F,us,-.255+.05*sin(j*5+i),gz(F,us)),sp if (j*3+i)%5 else 'stool',c.uniform(-40,40));continue
        stool(loc(F,us,-.255+.03*sin(j*5+i),gz(F,us),c.uniform(0,1.5)),sk,.60 if i%3 else .56)
    if deep:                                                                 # 안쪽 조리대
        cube(L,'stl',A+.03,Z-.03,-dp+.0,-dp+.40,g+.80,g+.84,.005);wq(TIL,F,A+.05,Z-.05,g+.02,g+.80,-dp+.37,.10);u=A+.22
        while u<Z-.2:
            r=c.random();q=loc(F,u,-dp+.20,g+.84)
            if r<.35:rev(q,[(.001,0),(.13,.002),(.135,.02),(.135,.20),(.142,.205),(.142,.215),(.128,.215)],'stl',14,GL);disc(q.at(0,0,.19),.128,'cald');u+=.34
            elif r<.6:[stack(q.at(sx,0,0),int(c.integers(2,5)),int(c.integers(4))) for sx in(-.09,.09)];u+=.40
            elif r<.66:keg(q);u+=.46
            elif r<.84:
                q_=pick(['pv_tb_oden','pv_tb_mugs','pv_tb_ice','pv_tb_empties','pv_tb_oden'],q.O,Z-.05-u+.15,.4)
                if q_:pv(loc(F,u-.12+pvw(q_)/2,-dp+.2,g+.84),q_);u+=pvw(q_)
                else:u+=.3
            else:bottles(F,u-.1,min(u+.35,Z-.1),-dp+.2,g+.84,c);u+=.42
    for zz in((g+1.42,g+1.82) if i%3==0 else (g+1.52,)):
        cube(L,'wood',A+.01,Z-.01,-dp,-dp+.20,zz-.028,zz,.004);[cube(L,'dbrn',u-.012,u+.012,-dp,-dp+.17,zz-.13,zz-.028,.003) for u in np.linspace(A+.12,Z-.12,3)];bottles(F,A+.03,Z-.03,-dp+.10,zz,c,.55 if zz<g+1.7 else .3)
    strips(F,A+.06,Z-.06,zs-.02 if i%3 else g+1.36,-dp+.012,i*3+1,.40 if i%3 else .36)
    for v,s in((A,1),(Z,-1)):                                                 # 옆벽: 차림표와 포스터
        G=Face(F.p(v,0,0)[:2],F.p(v,-dp,0)[:2]) if s>0 else Face(F.p(v,-dp,0)[:2],F.p(v,0,0)[:2]);G=G if G.n@F.d*s>0 else Face(G.b,G.a);off=lambda a_,b_:(a_,b_) if s>0 else (G.L-b_,G.L-a_)
        if c.random()<.7:p,q=off(.08,min(.95,G.L-.1));strips(G,p,q,g+2.0,.012,i*5+int(s),.42)
        else:p,q=off(.12,.50);pic(G,'po%d'%c.integers(10),p,q,g+1.42,g+1.42+.38*364/256,.012,tilt=c.normal(0,.01))
    if gap:                                                                   # 드나드는 틈
        m=(x1+Z)/2 if not fl else (A+x0)/2;e=i%4
        if e==0:pv(loc(F,m,-.66,g+.012),'crate',90,dmax=.55 if gap>.5 else .4)
        elif e==1:pv(loc(F,m,-.42,g+.012),'sign',8,.5)
        elif e==2:pv(loc(F,m,-.70,g+.012),'junk',0,.5,.6)
        else:pv(loc(F,m,-.58,g+.012),['pv_keg','pv_keg_co2','pv_can18_pile','pv_can18_broom'])
    [bulb(F,u,-.78 if deep else -.6,zs,.22) for u in ([(A+Z)/2] if w<2.1 else [A+w*.27,A+w*.73])]
    if i%2==0:noren(F,int(c.integers(8)),A+.12,Z-.12,zs-.02,.36,-.045,max(3,int(w/.45)),i)
    if i%3==1 and w>1.8:pv(loc(F,U(A+.55),-dp,zs-.56),['pv_clock_calendar','pv_plaques','pv_enamel_ads','pv_board_tin'],hmax=.6)
    if i%5==3:pic(F,'nt%d'%(i%10),A+.05,A+.05+.13,zs+.06,zs+.06+.182,.006)
def disc(L,r,cell,n=20,mat=AT):
    q=np.linspace(0,2*np.pi,n+1);u0,v0,u1,v1=AY[cell];V=np.r_[np.c_[np.cos(q)*r,np.sin(q)*r,0*q],[[0,0,0]]];mesh(mat,L.pt(V),np.tile(L.Z,(n+2,1)),np.c_[(u0+u1)/2+V[:,0]/r*(u1-u0)*.49,(v0+v1)/2-V[:,1]/r*(v1-v0)*.49],[[j,j+1,n+1] for j in range(n)])
def hood(F,u0,u1,o,zs):
    """화덕 위의 배기 갓"""
    L=loc(F,0,o,0);z=zs-.42;a,b,d=u0,u1,.21;t=.10
    lo=[(a,-d,z),(b,-d,z),(b,d,z),(a,d,z)];hi=[(a+t,-d+t,z+.24),(b-t,-d+t,z+.24),(b-t,d-t,z+.24),(a+t,d-t,z+.24)]
    for j in range(4):k=(j+1)%4;P4(AT,L.pt([lo[j],lo[k],hi[k],hi[j]]),None,uv=AY['hood']) if np.cross(L.pt(lo[k])-L.pt(lo[j]),L.pt(hi[j])-L.pt(lo[j]))@(L.pt(np.mean([lo[j],lo[k]],0))-L.pt([(a+b)/2,0,z]))>0 else P4(AT,L.pt([lo[k],lo[j],hi[j],hi[k]]),None,uv=AY['hood'])
    cube(L,'gry',a+t,b-t,-d+t,d-t,z+.24,zs,.0,f='xXyY');cube(L,'gry',a-.01,b+.01,-d-.01,d+.01,z-.03,z,.004)
def doorshop(F,A,Z,o,g,zt,i,dp):
    """미닫이문 가게: 문 두세 짝과 벽, 안은 얕지만 불이 켜져 있음"""
    c=np.random.default_rng(i*7+2);zs=g+2.18;w=Z-A;dp=min(dp,1.25);nd=2 if w<2.6 else 3;dw=min(.86,(w-.35)/nd);dd=dw*nd-.05*(nd-1);fl=i%2;u0=A+.05 if fl else Z-.05-dd;u1=u0+dd;wm=(WDK,MOR,WDK,TIL,SID)[i%5];bk,sd=INN[(i+2)%6]
    niche(F,A,Z,dp,g,zs+.02,bk,sd);wq(wm,F,A,Z,zs,zt,0.);L=loc(F,0,0,0)
    for a,b in((A,u0),(u1,Z)):
        if b-a>.02:wq(wm,F,a,b,g-.4,zs,0.);cube(L,'dbrn',a,b,-.10,-.02,g,zs,0,f='xXy')
    [cube(L,'dbrn',v-.035,v+.035,-.11,.012,g-.1,zs,.006) for v in(u0-.02,u1+.02)];cube(L,'dbrn',u0-.055,u1+.055,-.11,.016,zs-.05,zs+.03,.006);wq('zg_conc',F,u0,u1,g-.3,g+.022,.006);wh('zg_conc',F,u0,u1,-.11,.006,g+.022)
    for j in range(nd):slide(F,u0+j*(dw-.05),u0+j*(dw-.05)+dw,g+.02,zs-.05,-.055 if j%2 else -.095,i,('dbrn','brn','dbrn')[i%3])
    cube(L,'wood',A+.1,Z-.1,-dp+.02,-dp+.34,g+.86,g+.90,.006);wq((WHN,TIL,WDK)[i%3],F,A+.1,Z-.1,g,g+.86,-dp+.32,.08);[stack(loc(F,u,-dp+.2,g+.90),3,j) for j,u in enumerate(np.arange(A+.3,Z-.2,.42))];cube(L,'wood',A,Z,-dp,-dp+.2,g+1.44,g+1.468,.004);bottles(F,A+.05,Z-.05,-dp+.1,g+1.468,c,.6);strips(F,A+.05,Z-.05,zs-.02,-dp+.012,i)
    bulb(F,(A+Z)/2,-dp*.55,zs+.02,.25);k,e=max(((u0-A,A),(Z-u1,u1)));m=e+k/2
    if k>.5:
        r=i%4;q=min(.52,k-.12)
        if r==0:pic(F,'po%d'%c.integers(10),m-q/2,m+q/2,g+1.0,g+1.0+q*364/256,.008);strips(F,e+.05,e+k-.05,g+.92,.008,i,.30)
        elif r==1:board(F,'bk%d'%(i%4),m-q/2,m+q/2,g+.85,g+.85+q*380/260,.0,.03,'brn')
        elif r==2:strips(F,e+.06,e+k-.04,g+1.95,.008,i,.42);pic(F,'nt%d'%(i%10),m-.09,m+.09,g+1.12,g+1.12+.25,.008)
        else:pic(F,'po%d'%c.integers(10),m-q/2,m+q/2,g+1.25,g+1.25+q*364/256,.008);meter(loc(F,m,.0,g+.75))
    if i%3!=1:noren(F,int(c.integers(8)),u0+.05,u1-.05,zs-.08,.40,.055,nd*2,i)
def shutter(F,A,Z,o,g,zt,i,kind=0,name=None):
    """내린 셔터: 골, 옆 홈, 감는 통, 스티커"""
    c=np.random.default_rng(i*3+8);zs=zt-.36;g0=min(gz(F,u)for u in np.linspace(A,Z,5))-.10;L=loc(F,0,0,0);slats(F,A+.05,Z-.05,g0,zs,-.075,AT if kind else 'zoy_shut','navy' if kind else None);[cube(L,'gry',a,b,-.09,-.02,g0-.1,zs,.004) for a,b in((A,A+.055),(Z-.055,Z))];cube(L,'navy' if kind else ('bei','gry','dbrn')[i%3],A,Z,-.09,.05,zs,zt,.010);cube(L,'dgry',A+.055,Z-.055,-.075,-.045,g0,g0+.07,.004);cube(L,'gry',(A+Z)/2-.05,(A+Z)/2+.05,-.055,-.045,g+.35,g+.41,.003)
    if name and Z-A>1.7:h=min(.36,(Z-A-.5)/AR(name));w=h*AR(name);m=(A+Z)/2;pic(F,name,m-w/2,m+w/2,g+1.42,g+1.42+h,-.0555)
    if i%5 in(1,4) and Z-A>1.5:tag(F,A+.25+(Z-A)*.1*(i%4),g+1.0+.12*(i%3),-.054,i,.45+.08*(i%4),('tar','blk','teal','dred')[i%4])
    if i%3==0 and Z-A>.7:sticker(F,A+.2,Z-.2,g+.5,g+1.8,-.052,i,int(c.integers(3,8)))
    if Z-A>1.2 and i%3==1:pv(loc(F,A+.32 if i%2 else Z-.32,-.02,g+1.62),['pv_board_tin','pv_enamel_ads'],3*sin(i) if 0 else 0)
    u=A+max(0,Z-A-.21)*c.uniform(.25,.7);pic(F,'nt%d'%c.integers(10),u,u+.21,g+.98,g+.98+.294,-.050,tilt=c.normal(0,.03))
def tag(F,u,z,o,seed,s=.5,k='tar'):
    """스프레이로 휘갈긴 낙서(뜻 없는 획)"""
    g=np.random.default_rng(seed*7+1);x=0.
    for j in range(int(g.integers(3,6))):
        n=int(g.integers(4,8));w=g.uniform(.16,.30)*s;P=np.c_[x+w*(.5+.55*np.cos(np.linspace(g.uniform(0,6),g.uniform(6,11),n))),s*.30*np.sin(np.linspace(g.uniform(0,6),g.uniform(5,12),n))+g.normal(0,.03*s,n)];Q=[F.p(u+a+.25*b,o,z+b) for a,b in P];curve(Q,.0085*g.uniform(.7,1.3)*(s/.5)**.5,k,4,5);x+=w*.72
def sticker(F,u0,u1,z0,z1,o,seed,n):
    c=np.random.default_rng(seed+99)
    for j in range(n):u,z,s=c.uniform(u0,u1),c.uniform(z0,z1),c.uniform(.06,.12);pic(F,'sk%d'%c.integers(14),u-s/2,u+s/2,z-s/2,z+s/2,o+.0006*(j+1),tilt=c.normal(0,.25))
def cylinder(L,i=0):
    """취사용 가스통"""
    rev(L,[(.14,0),(.15,.02),(.182,.05),(.185,.09),(.185,.95),(.165,1.03),(.10,1.09),(.045,1.11)],'lgry',16);rev(L,[(.1856,.52),(.1856,.60)],'red',16);rev(L,[(.10,1.085),(.112,1.09),(.112,1.21),(.10,1.215)],'gry',12);rev(L.at(0,0,1.10),[(.022,0),(.022,.05),(.034,.055),(.034,.075),(.001,.08)],'bra',8)
def broom(L):
    pipe(L.pt([(0,.0,1.28),(0,.10,.26)]),.011,6,'lwood');cube(L.at(0,.115,0),'grn',-.10,.10,-.02,.02,.03,.27,.012);rev(L.at(.30,.13,0),[(.10,0),(.125,.02),(.145,.25),(.150,.255),(.150,.265),(.138,.262),(.118,.03),(.001,.028)],'blu',14)
def service(F,A,Z,o,g,zt,i,dp):
    """가게 사이의 벽: 계량기, 배전함, 배기관, 실외기, 쌓은 상자. 물건은 벽을 물린 자리에 둠"""
    c=np.random.default_rng(i*11+3);w=Z-A;d=min(dp,.62);wm=(MOR,MOR,SID,TIN)[i%4];s=i%3;L=loc(F,0,0,0)
    if d<.3:d=.0;wq(wm,F,A,Z,g-.4,zt,0.)
    else:niche(F,A,Z,d,g,zt-.02,wm,wm,ceil=wm);wq(WDK,F,A,Z,zt-.02,zt,0.)
    if s==0:                                                                  # 계량기 벽(사진의 크림색 모퉁이)
        if w>1.45:meterwall(F,A,Z,-d,g,zt,i)
        else:
            for j in range(3):
                u=A+w*.45+j*.24;meter(loc(F,u,-d,g+1.45+.05*(j%2)));r=.013;pipe(bend([F.p(u,-d+.05,g+1.45),F.p(u,-d+.05,g+1.22-.03*j),F.p(A+w*.30-.05*j,-d+.03,g+1.22-.03*j),F.p(A+w*.30-.05*j,-d+.03,g-.05)]),r,7,'dgry');pipe(bend([F.p(u,-d+.05,g+1.65),F.p(u,-d+.05,g+2.0+.05*j),F.p(A+.12+.05*j,-d+.03,g+2.05+.05*j),F.p(A+.12+.05*j,-d+.03,zt-.03)]),r,7,'blk' if j else 'gry')
            board(F,'brk',A+w*.42,A+w*.42+.46,g+.78,g+1.12,-d,-d+.14,'lgry');sticker(F,A+.08,A+w*.42,g+1.35,g+1.95,-d+.004,i,8);pv(loc(F,A+.36,-d,g+.012),'low',5,back=True) if d else None
            if d and w>1.5:pv(loc(F,Z-.32,-d,g+.012),'crate',4,.6,.46,back=True)
    elif s==1:                                                                # 실외기와 배기관
        z=g+.0
        if d:pv(loc(F,A+.50,-d,g+.012),'ac' if i%2 else ['pv_ac_two','pv_ac_a'],0,1.05,.56,back=True);bracket(loc(F,A+.48,-d,g+1.40));acunit(loc(F,A+.48,-d+.02,g+1.40),feet=False)
        [pipe(bend([F.p(A+.90+.05*j,-d+.03,g+.35+(.0 if j else .8)),F.p(A+.98+.05*j,-d+.03,g+.6+.6*j),F.p(A+.98+.05*j,-d+.03,zt-.03)]),.017,7,'bei' if j else 'crm') for j in(0,1)]
        pic(F,'nt%d'%(i%10),A+1.12,A+1.30,g+1.5,g+1.75,-d+.006);sticker(F,A+1.05,max(A+1.3,Z-.75),g+1.0,g+1.35,-d+.004,i,4)
        if w>2.2:broom(loc(F,A+1.25,-d+.02,g+.012))
        if w>1.6:(duct(loc(F,Z-.30,-d,g+1.35),zt-g-1.40) if i%2 else pv(loc(F,Z-.34,-d,g+1.45),'vent',hmax=.8));pv(loc(F,Z-.36,-d,g+.012),'low' if d<.5 else 'junk',-6,.66,.62,back=True)
    else:                                                                     # 쇠문과 공고
        q=min(.80,w-.3);u=A+.12;k=('dgrn','lblu','brn','gry')[i%4];cube(L,'dgry',u-.045,u+q+.045,-d,-d+.05,g,g+2.02,.004);cube(L,k,u,u+q,-d+.02,-d+.062,g+.02,g+1.98,.006);louver(loc(F,u+q/2,-d+.055,g+.25),q*.6,.26);rev(Loc(F.p(u+q-.08,-d+.06,g+1.0),F.d[[0,1]].tolist()+[0],[0,0,1.],np.r_[F.n,0]),[(.024,0),(.012,.012),(.012,.035),(.026,.045),(.026,.065),(.001,.07)],'chr',12,GL);pic(F,'nt%d'%(i%10),u+.12,u+.30,g+1.35,g+1.60,-d+.064)
        if w>1.45:pic(F,'elp',u+q+.14,u+q+.14+.20,g+1.2,g+1.2+.56,-d+.006);sticker(F,u+q+.1,Z-.1,g+.9,g+1.15,-d+.004,i,3);[board(F,'po%d'%((i+j*3)%10),u+q+.50+.56*j,u+q+.94+.56*j,g+1.12,g+1.12+.44*364/256,-d,-d+.025,'lgry') for j in range(int((Z-u-q-.5)/.56))]
        if d and i%2 and w>1.5:
            for j in range(2):cylinder(loc(F,Z-.24-.40*j,-d+.21,g+.012));pipe([F.p(Z-.24-.40*j,-d+.21,g+1.17),F.p(Z-.24-.40*j,-d+.05,g+1.32),F.p(A+q+.2,-d+.03,g+1.38+.02*j)],.008,5,'red')
            cube(L,'gry',Z-.90,Z-.03,-d+.0,-d+.015,g+.72,g+.75)
        elif d and w>1.5:pv(loc(F,Z-.34,-d,g+.012),'crate',-4,.66,.55,back=True)
        if w>1.3 and u+q+.5<Z:pv(loc(F,Z-.26,-d,g+1.42),['pv_meter_one','pv_meter_two','pv_gas_meter','pv_box_joint'])
    if s and w>1.2:pv(loc(F,A+.10,-d,g-.0),'pipe',wmax=.35)
    if d:LAMPS.append((*F.p((A+Z)/2,-d*.4,0)[:2],zt-.3,LK)) if i%2 else None
def vend(L,i):
    """음료 자판기"""
    k=('blu','red')[i%2];cube(L,k,-.50,.50,0,.60,.03,1.83,.012,front=dict(Y='vend%d'%(i%2)));cube(L,'blk',-.47,.47,.02,.56,0,.03);                                          # 상품 창은 유리, 틀은 볼록하게
    u0,v0,u1,v1=AY['vend%d'%(i%2)];P=[(-.44,1.02),(.44,1.02),(.44,1.76),(-.44,1.76)];Q=L.pt([(x,.603,z) for x,z in P]);n=np.cross(Q[1]-Q[0],Q[3]-Q[0]);uv=[(u0+(u1-u0)*((x+.5) if np.cross(L.X,L.Y)@L.Z<0 else .5-x),v1+(v0-v1)*(z-.03)/1.8) for x,z in P];o=[0,1,2,3] if n@L.Y>0 else [1,0,3,2];P4(LIT,Q[o],None,uv=[uv[j] for j in o])
    [cube(L,'lgry',*q,.004) for q in((-.46,-.44,.60,.625,1.0,1.78),(.44,.46,.60,.625,1.0,1.78),(-.46,.46,.60,.625,1.76,1.78),(-.46,.46,.60,.625,1.0,1.02))];cube(L,'blk',-.36,.36,.60,.615,.20,.42,.006);cube(L,'dgry',-.34,.34,.612,.622,.36,.41,.003)
def vending(F,A,Z,o,g,zt,i,dp):
    d=min(dp,.72);niche(F,A,Z,d,g,zt-.3,TIN,MOR);wq(WDK,F,A,Z,zt-.3,zt,0.);n=2 if Z-A>2.2 else 1;w=(Z-A)/n;[vend(loc(F,A+w*(j+.5),-d+.03,g+.012),i+j) for j in range(n)];board(F,'vtop',A+.1,min(Z-.1,A+.1+2.0),zt-.32+.0,zt-.32+.42*min(1,(Z-A-.2)/2.),0,.05,'grn',True);LAMPS.append((*F.p((A+Z)/2,-.05,0)[:2],zt-.4,8))
def pawn(F,A,Z,g,zt):
    """주황색 전당포(이름은 지어낸 것): 큰 간판과 전구 줄, 진열창, 입구"""
    L=loc(F,0,0,0);w=Z-A;h=min(1.25,(w-.1)*420/1500);board(F,'orgs',A+.02,Z-.02,zt-.10,zt-.10+h,0,.24,'org',False,.012);LAMPS.extend([(*F.p(A+w*t,.45,0)[:2],zt-.25,LK) for t in(.25,.75)])
    [rev(loc(F,u,.255,zt-.13),[(.001,-.012),(.013,-.006),(.016,.006),(.010,.02)],'lyel',8,LIT) for u in np.arange(A+.1,Z-.05,.12)];cube(L,'org',A,Z,-.02,.25,zt-.115,zt-.10,.003)
    a=A+w*.30;b=A+w*.62;zs=zt-.12
    niche(F,A,a,1.1,g,zs,WHN,MOR,ceil=MOR);cube(L,'org',a,b,-.3,0.,g-.2,zs,.0,f='xXY');pic(F,'orgw',a+.05,b-.05,g+.95,g+.95+(b-a-.1)*420/620,.012,LIT);strips(F,a+.1,b-.1,g+.88,.01,5,.38);cube(L,'dred',a,b,0,.03,g-.1,g+.40,.004)
    slide(F,A+.04,A+.04+(a-A)*.5,g+.02,zs-.03,-.10,1,'stl');slide(F,A+(a-A)*.48,a-.03,g+.02,zs-.03,-.14,1,'stl');LAMPS.append((*F.p((A+a)/2,-.6,0)[:2],zs-.25,8));[pic(F,'po%d'%j,A+.1+.5*j,A+.5+.5*j,g+1.1,g+1.1+.57,-1.09) for j in range(2) if A+.5+.5*j<a]
    niche(F,b,Z,.62,g+.75,zs-.1,WHN,WHN,floor='zg_step',ceil=MOR);wq(TIL,F,b,Z,g-.3,g+.75,0.);wq('zoy_mor',F,b,Z,zs-.1,zs,0.);F.q('kglasst',b,Z,g+.77,zs-.1,-.03);frame_(F,b,Z,g+.75,zs-.08,-.05,'chr',.03);LAMPS.append((*F.p((b+Z)/2,-.25,0)[:2],zs-.2,8))
    c=np.random.default_rng(4)
    for zz,oo in((g+.80,-.18),(g+1.15,-.34),(g+1.50,-.46)):
        cube(L,'wht',b+.02,Z-.02,oo-.12,oo+.10,zz-.02,zz,.004)
        for u in np.arange(b+.10,Z-.06,.115):
            r=c.random();q=loc(F,u,oo,zz)
            if r<.55:cube(q,('blk','navy','crm')[int(r*30)%3],-.030,.030,-.03,.03,0,.045,.010);rev(Loc(q.pt([0,.0,.075]),q.X,q.Z,q.Y),[(.024,-.004),(.026,.0),(.024,.006),(.001,.007)],('bra','chr','bra')[int(r*50)%3],14,GL)
            elif r<.85:cube(q,('brn','dred','blk','tar')[int(r*40)%4],-.042,.042,-.02,.03,0,.065,.012);q_=np.linspace(0,np.pi,8);pipe(q.pt(np.c_[.026*np.cos(q_),0*q_,.063+.035*np.sin(q_)]),.004,5,'bra')
            else:rev(q,[(.001,0),(.02,.002),(.006,.02),(.010,.05),(.022,.07),(.018,.09),(.001,.092)],'bra',10,GL)
    [pic(F,'nt%d'%(j%10),b+.08+.26*j,b+.26+.26*j,g+.32,g+.57,.008) for j in range(int((Z-b-.1)/.26))]
def ticket(F,A,Z,g,zt,i=0,big=True):
    """모퉁이 표 가게(이름은 지어낸 것): 노란 벽, 자홍색 간판, 작은 셔터와 안내 종이"""
    L=loc(F,0,0,0);w=Z-A;cube(L,'yel',A,Z,-.02,.03,g+2.05,zt+1.5,.004);h=min(1.25,(w-.1)*330/900);W_=h*900/330;m=(A+Z)/2;board(F,'tkt',m-W_/2,m+W_/2,zt-.02,zt-.02+h,.03,.17,'pnk',True) if big else [board(F,'po%d'%q_,m-1.2+q_*.62,m-.66+q_*.62,zt+.18,zt+.18+.54*364/256,.03,.08,'pnk',True) for q_ in range(4)];q=min(w-.1,2.6);board(F,'tkt2',m-q/2,m+q/2,g+2.10,g+2.10+q*140/900,.03,.09,'wht',True) if g+2.10+q*140/900<zt-.02 else None
    cube(L,'yel',A,A+.42,-.02,.05,g-.3,g+2.05,.006,f='xXYZ');cube(L,'yel',Z-.42,Z,-.02,.05,g-.3,g+2.05,.006,f='xXYZ');slats(F,A+.42,Z-.42,g+.40,g+2.05,-.06);cube(L,'dred',A,Z,-.06,.10,g-.4,g+.24,.008);cube(L,'chr',A+.42,Z-.42,-.06,.06,g+.24,g+.42,.006);c=np.random.default_rng(3+i)
    for u0,u1 in((A+.04,A+.38),(Z-.38,Z-.04)):
        z=g+1.95
        while z>g+.42:pic(F,'nt%d'%c.integers(10),u0,u0+.16,z-.22,z,.054,tilt=c.normal(0,.02));pic(F,'nt%d'%c.integers(10),u0+.17,u0+.33,z-.22,z,.054,tilt=c.normal(0,.02));z-=.24
    for u in np.arange(A+.55,Z-.75,.31):pic(F,('po%d' if c.random()<.4 else 'nt%d')%c.integers(10),u,u+.25,g+1.35,g+1.35+.35,-.040,tilt=c.normal(0,.02))
    [gooseneck(loc(F,u,.03,zt+h+.02),.45) for u in(m-w*.25,m+w*.25)]
