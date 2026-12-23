# 벽의 구간을 나누고(뒤에 무엇이 있는지는 실내지도), 가게 앞·계단 출구·닫힌 문을 붙인다
from shapely.strtree import STRtree
cr2=lambda a,b:a[0]*b[1]-a[1]*b[0]
NB=[(c,p[0]) for c,p,_ in SP if p[0].area>.8 and not p[0].buffer(-.2).intersects(WALKS.buffer(-.6)) and p[0].distance(WALKS)<1.];_tr=STRtree([p for _,p in NB])
def behind(m,n):
    for d in(.25,.6):
        P=Point(m-n*d);h=[i for i in _tr.query(P) if NB[i][1].contains(P)]
        if h:return min(h,key=lambda i:NB[i][1].area)
    return -1
def runs(poly):
    """외곽을 [p,q,n,뒤에 있는 칸, 왼쪽 모서리, 오른쪽 모서리] 구간으로. p->q는 앞에서 보아 왼쪽에서 오른쪽"""
    for g in polys(poly):
        g=orient(g)
        for r in[g.exterior,*g.interiors]:
            C=np.array(r.simplify(.01).coords)[:-1];N=len(C);D=[C[(i+1)%N]-C[i] for i in range(N)];T=[np.arctan2(cr2(D[i-1],D[i]),D[i-1]@D[i]) for i in range(N)]
            for i in range(N):
                a,b=C[i],C[(i+1)%N];L=np.hypot(*(b-a));d=(b-a)/L;n=np.array([-d[1],d[0]]);k=max(1,int(L/.1));ids=[behind(a+d*L*(j+.5)/k,n) for j in range(k)];s=0
                for j in range(1,k+1):
                    if j==k or ids[j]!=ids[s]:
                        yield a+d*L*j/k,a+d*L*s/k,n,ids[s],(-np.tan(T[(i+1)%N]/2) if j==k else 0),(-np.tan(T[i]/2) if s==0 else 0);s=j
RUN=[];_nr=[r for r in runs(WALKS)]
for r in _nr:                                                                             # 아주 짧은 토막은 옆과 합침
    if RUN and np.hypot(*(RUN[-1][1]-r[0]))<.01 or not RUN:pass
    RUN.append(list(r))
CATF=['wearA','wearA','wearB','wearC','shoes','bags','gift','eye','drug','hair','sweets'];CATR=['rice','noodle','curry','sushi','izaka','cafe','cafe','bakery','sweets','rice']
SHOP={}
def style(i):
    if i not in SHOP:
        c=NB[i][1].centroid;food=c.y>395+(-.28)*(c.x-150)*0 and c.x<131 and c.y>400;L=CATR if food and rs_.random()<.75 else CATF+['books','cafe','drug'];k=L[rs_.integers(len(L))];u=rs_.random()
        s='shut' if u<.10 else 'resto' if k in('rice','noodle','curry','sushi','izaka') else 'glass' if k in('cafe','eye','hair') or u<.35 else 'open';SHOP[i]=(k,s,[])
    return SHOP[i]
EXN=[];STAIRQ=[]
def exbase(i):
    """계단 칸에서 드나드는 변의 가운데: 비스듬한 변(지도의 끊은 표시)의 맞은편, 없으면 None"""
    c=np.array(orient(NB[i][1]).exterior.coords)[:-1]
    if len(c)!=4:return None
    D=[c[(k+1)%4]-c[k] for k in range(4)];D=[d/np.hypot(*d) for d in D];sk=[abs(cr2(D[k],D[(k+2)%4])) for k in(0,1)];k=int(np.argmax(sk))
    if sk[k]<.12:return None
    j=max((k,k+2),key=lambda q:abs(D[q]@D[(q+1)%4]));o=(j+2)%4;return (c[o]+c[(o+1)%4])/2
def exitst(F,w,z,dep,hc,tile,doors=True,sky=True):
    """땅 위로 오르는 계단 출구: 유리문 뒤로 보이기만 함. 단 수와 기울기는 추정"""
    w0=w;w=min(w,3.4);h=2.32;P=F.p
    if w0>w+.05:
        for s in(-1,1):F.quad('zsn_wall',(-w0/2 if s<0 else w/2,0,0),((w0-w)/2,0,0),(0,0,h),res=.14)
    F.quad('zsn_wall',(-w0/2,0,h),(w0,0,0),(0,0,hc-h),res=.14);F.quad('brick' if tile=='brick' else 'zsn_wall',(-w/2,.2,h),(w,0,0),(0,-.2,0),res=.14)
    n=int((dep-.9)/.3);y0=.9;top=n*.165
    F.quad('mstone',(-w/2,0,.002),(w,0,0),(0,y0,0),res=.14,uvm=1.2)
    for i in range(n):F.quad('mstone',(-w/2,y0+i*.3,i*.165),(w,0,0),(0,0,.165),res=.16,uvm=1.2);F.quad('mstone',(-w/2,y0+i*.3,(i+1)*.165),(w,0,0),(0,.3,0),res=.16,uvm=1.2);F.quad('kstrip',(-w/2,y0+i*.3-.002,(i+1)*.165+.003),(w,0,0),(0,.04,0),sub=(4,1))
    Y=y0+n*.3
    for x,s in((-w/2,1),(w/2,-1)):
        A=[(x,0,0),(x,Y,0),(x,Y,top+2.5),(x,y0,2.5),(x,0,h)] ;Q=[A[0],A[1],A[2],A[4]] if s>0 else [A[1],A[0],A[4],A[2]];q4(tile,[P(q) for q in Q],res=.14,UV=[(q[1]/(2. if tile=='brick' else 1.2),-q[2]/(2. if tile=='brick' else 1.2)) for q in Q])
    q4('zsn_ceilr',[P(q) for q in((-w/2,Y,top+2.5),(w/2,Y,top+2.5),(w/2,.0,h),(-w/2,.0,h))],res=.16,uvm=2.4)
    F.quad('zsn_sky' if sky else 'zsn_wall',(-w/2,Y,top),(w,0,0),(0,0,2.5),sub=(3,3))
    for x in((-w/2+.09,0,w/2-.09) if w>2.4 else(-w/2+.09,w/2-.09)):F.tube('steel',[(x,y0-.4,.82),(x,y0,.86),(x,Y,top+.86)],.02,8);F.tube('steel',[(x,y0-.3,0),(x,y0-.3,.84)],.016,6)
    for t in(.35,.75):
        y=y0+n*.3*t;zz=2.44+(top+2.5-h)*(y/Y)-.16
        for s in(-1,1):q4('tube',[P((s*(w/2-.10),y+a,zz+a*.45+b)) for a,b in((-.55,0),(.55,0),(.55,.06),(-.55,.06))][::s],sub=(3,1))
        LAMPS.append((*P((0,y,zz-.1)),1))
    LAMPS.append((*P((0,.55,h-.12)),1))
    for x in(-w/2+.03,w/2-.03):F.box('msteel',x-.03,x+.03,-.04,.05,0,h,'xXy')
    F.box('msteel',-w/2,w/2,-.04,.05,h-.05,h+.03,'yzZ')
    if doors:
        m=max(2,int(round(w/.95)))
        for i in range(m):
            a,b=-w/2+.06+i*(w-.12)/m,-w/2+.06+(i+1)*(w-.12)/m;F.quad('kglasst',(a+.05,.0,.08),(b-a-.1,0,0),(0,0,h-.2));[F.box('msteel',x,x+.05,-.02,.02,0,h-.05,'xXyY') for x in(a,b-.05)];F.box('msteel',a,b,-.02,.02,0,.09,'yYZ');F.box('zsn_navy',a+.05,b-.05,-.006,-.004,1.12,1.17,'y');F.box('steel',a+(.10 if i%2 else b-a-.13),a+(.13 if i%2 else b-a-.10),-.06,-.03,.85,1.35,'xXy')
    zsign(F,0,h+.05,.33,.33,'ex',True,None,y=-.02) if hc<2.9 else None
def goods(R,k,Z,hh=2.72):
    """가게 안: 바닥, 천장, 물건이 진열된 벽"""
    if R.area<1:return
    c=R.minimum_rotated_rectangle;q=np.array(c.exterior.coords);e=q[1]-q[0];e/=np.hypot(*e);rflat('zsn_sfloor',R,Z+.004,True,q[0],e,.3,2.);rflat('zsn_ceilp',R,Z+hh,False,q[0],e,.3,3.)
    for a,b in bwalls(R):
        L=np.hypot(*(b-a))
        if L<.05 or FL_.distance(Point((a+b)/2))<.06:continue
        p,q_=b,a;m=max(1,int(round(L/2.4)))
        for i in range(m):
            u,v=p+(q_-p)*i/m,p+(q_-p)*(i+1)/m;f=min(1.,L/m/2.4);t=ZT['g_'+k] if 'g_'+k in ZT else ZT['g_wearC'];B.quad('zsn_atlit',(*u,Z),(*(v-u),0),(0,0,2.4),uv=(t[0],t[1],t[0]+(t[2]-t[0])*f,t[3]),sub=(2,2))
        B.quad('zsn_white',(*p,Z+2.4),(*(q_-p),0),(0,0,hh-2.4),.16)
FRT={}
for r in RUN:
    if r[3]>=0 and NB[r[3]][0]=='B001' and np.hypot(*(r[1]-r[0]))>1.3:FRT.setdefault(r[3],[]).append(r)
def rackrow(F,w,k,R,Z):
    A=R.buffer(-.12)
    for y in(.95,2.15):
        x=-w/2+1.0+(.5 if y>1.5 else 0)
        while x<w/2-.8:
            g=Polygon([F.p((x+a,y+b,0))[:2] for a,b in((-.7,-.3),(.7,-.3),(.7,.3),(-.7,.3))])
            if A.contains(g) and rs_.random()<.86:
                if k.startswith('wear') and rs_.random()<.68:
                    t=ZT[f'rk{dict(wearA=0,wearB=1,wearC=2)[k] if rs_.random()<.7 else 3}'];F.box('zsn_at',x-.62,x+.62,y-.24,y+.24,.12,1.38,'y',uv=t,res=.2);F.quad('zsn_at',(x+.62,y+.24,.12),(-1.24,0,0),(0,0,1.26),uv=t,res=.2);F.box('zsn_wall',x-.62,x+.62,y-.24,y+.24,.3,1.34,'xXZ',res=.2);[F.box('steel',x+s*.66-.015,x+s*.66+.015,y-.2,y+.2,0,1.42,'xXyYZ') for s in(-1,1)]
                else:
                    t=ZT['table' if k.startswith('wear') or k in('bags','shoes') else 'disp'];h=.82;F.box('zsn_white' if not k in('cafe','bakery') else 'zsn_wood',x-.62,x+.62,y-.3,y+.3,0,h,'xXyY',res=.2);F.quad('zsn_at',(x-.62,y-.3,h),(1.24,0,0),(0,.6,0),uv=t)
                    for q in range(3):a=x-.45+q*.42;hh=rs_.uniform(.12,.34);F.box(('zsn_wall','zsn_wood','zsn_white')[rs_.integers(3)],a-.08,a+.08,y-.07,y+.07,h,h+hh,'xXyYZ',res=.1)
            x+=1.75
def front(r,k,st,Z,first):
    p,q,n=r[0],r[1],r[2];w=np.hypot(*(q-p));F=PR.Fr(B,(p+q)/2,n,Z);wcl(p,q,Z,Z+2.6);a,b=-w/2,w/2
    for x0,x1 in((a,a+.16),(b-.16,b)):F.box('zsn_wall' if st!='resto' else 'zsn_dkw',x0,x1,-.05,.12,0,OP,'xXy',res=.14)
    lx=min(w-.4,2.5)
    if st=='shut':
        m=max(1,int(round((w-.32)/3.2)));u=(w-.32)/m;c='zsn_shuty' if rs_.random()<.6 else 'zsn_shutc'
        for i in range(m):F.quad(c,(a+.16+i*u+.04,-.004,.0),(u-.08,0,0),(0,0,OP),res=.14,uvm=.8)
        for i in range(m+1):F.box('zsn_wall',a+.16+i*u-.04,a+.16+i*u+.04,-.02,.03,0,OP,'xXy')
        return
    if st=='resto':
        F.box('zsn_dkw',a,b,-.03,.1,2.12,OP,'yz');F.quad('zsn_atlit',(-lx/2,-.034,2.15),(lx,0,0),(0,0,lx*.13 if lx<2.5 else .33),uv=ZT['s_'+k],sub=(4,1));F.box('zsn_wood',a+.16,b-.16,-.002,.05,0,2.12,'y',uvm=1.2,res=.14)
        dw=min(1.5,w*.4);dx=(b-.3-dw/2) if rs_.random()<.5 else (a+.3+dw/2);F.box('zsn_atlit',dx-dw/2,dx+dw/2,-.02,.02,1.05,2.10,'y',uv=ZT['noren'+str(rs_.integers(2))]);t=ZT['g_cafe'];F.quad('zsn_atlit',(dx-dw/2,-.012,.05),(dw,0,0),(0,0,1.0),uv=(t[0],t[1]+(t[3]-t[1])*.6,t[2],t[3]));[F.box('zsn_wood',dx+s*dw/2-.05,dx+s*dw/2+.05,-.03,.03,0,2.12,'xXy') for s in(-1,1)]
        s0,s1=(a+.3,dx-dw/2-.2) if dx>0 else (dx+dw/2+.2,b-.3);m=int((s1-s0)/1.7)
        for i in range(m):
            x=s0+(i+.5)*(s1-s0)/m;u=min(1.5,(s1-s0)/m-.15)
            if i%3<2:F.box('zsn_dkw',x-u/2-.04,x+u/2+.04,-.28,.02,.55,1.72,'xXyzZ');F.quad('zsn_atlit',(x-u/2,-.284,.62),(u,0,0),(0,0,1.02),uv=ZT[f'food{rs_.integers(3)}'],sub=(2,2));F.box('zsn_wood',x-u/2,x+u/2,-.24,.02,0,.55,'xXy')
            else:zsign(F,x,.95,.95,.72,'menu',True,'zsn_dkw',.06)
        return
    if st=='glass':
        dk='zsn_dkw' if k=='cafe' else 'msteel';m=max(2,int(round((w-.32)/1.45)));u=(w-.32)/m;d_=m//2
        for i in range(m+1):x=a+.16+i*u;F.box(dk,x-.03,x+.03,-.02,.05,0,OP-.32,'xXyY')
        for i in range(m):
            x=a+.16+i*u;F.quad('kglasst',(x+.03,.01,.10),(u-.06,0,0),(0,0,OP-.44));F.box(dk,x,x+u,-.02,.05,0,.10,'yYZ')
            if i==d_:F.box('steel',x+u*.5-.12,x+u*.5-.09,-.06,-.03,.8,1.4,'xXy');F.box(dk,x+u*.5-.02,x+u*.5+.02,-.01,.04,0,OP-.32,'xXyY')
        F.box(dk,a+.16,b-.16,-.03,.06,OP-.34,OP,'yYz')
    else:F.box('zsn_white',a+.16,b-.16,.0,.10,OP-.34,OP,'yYz',res=.14)
    F.quad('zsn_atlit',(-lx/2,-.036,OP-.335),(lx,0,0),(0,0,.33),uv=(lambda t:t)(ZT['s_'+k]),sub=(4,1))
for i,fs in FRT.items():
    k,st,_=style(i);Z=ZS;big=max(fs,key=lambda r:np.hypot(*(r[1]-r[0])))
    if st in('open','glass'):
        FL_=unary_union([LineString([r[0],r[1]]) for r in fs]);R=NB[i][1].buffer(-.05,join_style=2);R=unary_union([R,FL_.buffer(.06,cap_style=2).intersection(NB[i][1])]).intersection(FL_.buffer(3.4,cap_style=2,join_style=2)).buffer(-.02,join_style=2).buffer(.02,join_style=2);R=unary_union([g for g in polys(R) if g.area>1])
        for g in polys(R):goods(g,k if k!='hair' else 'eye',Z)
        for r in fs:
            w=np.hypot(*(r[1]-r[0]));F=PR.Fr(B,(r[0]+r[1])/2,r[2],Z)
            if w>2:rackrow(F,w,k if k!='hair' else 'gift',R,Z)
            for x in np.arange(-w/2+1.2,w/2-.6,2.4):
                p=F.p((x,1.5,2.66))
                if R.contains(Point(p[:2])):
                    LAMPS.append((*p,1));[disc('zsn_spot',*F.p((x+o,y,2.712)),.055,n=8) for o in(-.5,.6) for y in(.6,1.6,2.6) if R.contains(Point(F.p((x+o,y,0))[:2]))]
    for r in fs:front(r,k if st!='shut' else 'gift',st,Z,r is big)
    if st!='shut':                                                                       # 천장에서 내려온 둥근 표지
        w=np.hypot(*(big[1]-big[0]));F=PR.Fr(B,(big[0]+big[1])/2,big[2],Z);c=F.p((w/2-.8,-.75,0));ex=F.ey[:2]
        if WALKS.buffer(-.6).contains(Point(c[:2])):
            G2=PR.Fr(B,c[:2],F.ex[:2],Z);v=np.linspace(0,2*np.pi,21)
            for s in(-1,1):
                H_=PR.Fr(B,c[:2],F.ex[:2]*s,Z);V=np.array([H_.p((0,-.035,2.50))]+[H_.p((.30*np.cos(t),-.035,2.50+.185*np.sin(t))) for t in v[:-1]]);t=ZT['r_'+k];U=np.array([[(t[0]+t[2])/2,(t[1]+t[3])/2]]+[[(t[0]+t[2])/2+(t[2]-t[0])/2*np.cos(x),(t[1]+t[3])/2-(t[3]-t[1])/2*np.sin(x)] for x in v[:-1]]);B.addfix('zsn_atlit',V,np.tile(H_.d((0,-1,0)),(21,1)),U,[[0,i_+1,(i_+1)%20+1] for i_ in range(20)])
            for a_,b_ in zip(v,v[1:]):q4('blackm',[G2.p((.31*np.cos(a_),-.045,2.50+.195*np.sin(a_))),G2.p((.31*np.cos(a_),.045,2.50+.195*np.sin(a_))),G2.p((.31*np.cos(b_),.045,2.50+.195*np.sin(b_))),G2.p((.31*np.cos(b_),-.045,2.50+.195*np.sin(b_)))][::-1])
            for x in(-.1,.1):G2.box('blackm',x-.012,x+.012,-.012,.012,2.68,HC,'xXyY')
# ---------- 가게가 아닌 벽
DOORL=LineString([(-13.4,498.6),(-5.05,500.1)]);NEX=0
def cove(p,q,n,kl,kr,Z=ZS):
    """가게 위의 물결 빛 띠: 아래가 벽 쪽, 위가 통로 쪽으로 기운다"""
    d=(q-p)/np.hypot(*(q-p));kl,kr=np.clip([kl,kr],-1.2,1.2);f=lambda P,k,o,z,s:np.array([*(P+n*o+d*s*k*o),Z+z]);L=np.hypot(*(q-p))
    a,b,c,e=f(p,kl,.10,OP+.03,-1),f(q,kr,.10,OP+.03,1),f(q,kr,.30,2.93,1),f(p,kl,.30,2.93,-1);u=p@np.abs(d)/2.4
    q4('zsn_wave',[a,b,c,e],UV=[(u,.98),(u+L/2.4,.98),(u+L/2.4,.02),(u,.02)],sub=(max(1,int(L/2)),1));q4('zsn_white',[np.array([*p,Z+OP]),np.array([*q,Z+OP]),b,a][::-1],sub=(max(1,int(L/2)),1))
    q4('zsn_spot',[f(p,kl,.28,2.935,-1),f(q,kr,.28,2.935,1),f(q,kr,.16,2.95,1),f(p,kl,.16,2.95,-1)],sub=(max(1,int(L/2)),1))
def plainw(p,q,n,Z,hc,mat='zsn_wall',base='zsn_base',col=True):
    L=np.hypot(*(q-p));k=max(1,int(L/8))
    for i in range(k):a,b=p+(q-p)*i/k,p+(q-p)*(i+1)/k;B.quad(mat,(*a,Z),(*(b-a),0),(0,0,hc),.14,1.8 if mat=='zmu_wall' else 2.,collide=col)
    B.quad(base,(*(p+n*.012),Z),(*(q-p),0),(0,0,.16),None,sub=(max(1,int(L/1.2)),1))
WN=0;USED=set()
for r in sorted(RUN,key=lambda r:-np.hypot(*(r[1]-r[0]))):
    p,q,n,i,kl,kr=r;w=np.hypot(*(q-p));F=PR.Fr(B,(p+q)/2,n,ZS);m=Point((p+q)/2);c=NB[i][0] if i>=0 else None
    if w<.02:continue
    iscol=any(f.exterior.distance(m)<.03 for f in COLS_);isdiv=DIV.exterior.distance(m)<.03
    if STP.exterior.distance(m)<.06 or isdiv:continue
    if STRIP.distance(m)<.05:continue
    if iscol:plainw(p,q,n,ZS,HC,'zsn_marble');continue
    if i in FRT and any(r is f for f in FRT[i]):B.quad('zsn_wall',(*p,ZS+OP),(*(q-p),0),(0,0,HC-OP),None,sub=(max(1,int(w/2)),1));cove(p,q,n,kl,kr);continue
    if DOORL.distance(m)<.3 and w>4:
        exitst(F,w,ZS,2.4,HC,'zsn_white',True,False);wcl(p,q,ZS,ZS+2.6);zsign(F,0,2.38,2.6,.37,'navB',True,'msteel',.03);continue
    if c=='B021' and w>1.5 and i not in USED and not (m.y<303 and m.x<152):
        eb=exbase(i);side=eb is not None and np.hypot(*(eb-(p+q)/2))>max(.8,w*.3)
        if not side:
            g=NB[i][1];dep=max([(np.array(v)-(p+q)/2)@-n for v in g.exterior.coords]);wcl(p,q,ZS,ZS+2.6)
            if dep>2.2:exitst(F,w,ZS,min(max(dep+1.2,4.2),6.6),HC,'zsn_green' if m.y<390 and m.x<200 else 'brick');NEX+=1;USED.add(i);EXN.append((m.x,m.y,n));cove(p,q,n,kl,kr) if w>1.8 else None;continue
    plainw(p,q,n,ZS,HC)
    if w>.35:cove(p,q,n,kl,kr)
    if c in('B008','B011') and w>2:F.box('zsn_white',-.75,.75,-.02,0,0,2.2,'xXyZ',res=.14);F.box('zsn_dkw',-.6,.6,-.024,-.02,0,2.1,'y');zsign(F,0,1.9,1.0,.36,'wc',True,'msteel',.10)
    elif c in('B022','B023') and w>1.6:F.box('msteel',-.72,.72,-.03,0,0,2.2,'xXyZ',res=.12);F.box('steel',-.6,.6,-.034,-.03,0,2.1,'y');F.box('blackm',-.004,.004,-.038,-.034,0,2.1,'y')
    elif c in('B019','B021','B007') and w>1.3:
        if w>3.2:
            for s in np.arange(-w/2+1.6,w/2-1.2,3.):F.quad('zsn_shutc',(s-1.35,-.02,.02),(2.7,0,0),(0,0,2.3),res=.14,uvm=.8);F.box('msteel',s-1.41,s-1.35,-.05,0,0,2.34,'xXy');F.box('msteel',s+1.35,s+1.41,-.05,0,0,2.34,'xXy');F.box('zsn_white',s-1.41,s+1.41,-.07,0,2.32,2.48,'xXyz')
        else:F.box('zsn_white',-.47,.47,-.02,0,0,2.12,'xXyZ',res=.12);F.box('msteel',-.50,-.47,-.03,0,0,2.15,'xXy');F.box('msteel',.47,.50,-.03,0,0,2.15,'xXy');F.box('steel',.34,.42,-.05,-.02,.95,1.0,'xXyzZ')
    elif w>2.2:
        for s in np.arange(-w/2+1.3,w/2-.9,3.2):
            WN+=1
            if WN%4==0:F.quad('zsn_slat',(s-.8,-.02,.16),(1.6,0,0),(0,0,2.3),res=.14,uvm=1.2);F.box('zsn_wall',s-.84,s+.84,-.03,0,.12,.16,'xXyZ')
            else:zsign(F,s,.75,(1.9,.95,1.0)[WN%4-1],1.35,('wide','p%d'%(WN//4%4),'p%d'%((WN//4+2)%4))[WN%4-1],True,'blackm')
print('가게',len(FRT),'출구 계단',NEX,EXN and [(round(a),round(b)) for a,b,_ in EXN],'구간',len(RUN))
