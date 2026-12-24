# 오모이데요코초: 네 구획의 가게 줄, 위층, 상점가 지붕, 둑 벽과 골목의 물건. zone.py에서 exec로 읽는다. 가게 이름은 모두 지어낸 것
# 구획·지붕·둑·기둥 자리는 앞 판의 값(점군, PLATEAU, 사진의 각도로 계산) 그대로이고, 가게 칸과 물건의 배치는 사진을 보고 어림한 추정
cnt=0;BIGP=[];Hq=lambda x,y:Fz(x,y)+4.25;UPW=(MOR,SID,TIN,MOR,WDK,SID,TIL);FA=0;USEDP=[];rq=np.random.default_rng(77)
def cut_units(L,n,seed):
    """칸 너비를 조금씩 다르게 나눔"""
    g=np.random.default_rng(seed);w=1+g.uniform(-.17,.17,n) if n>1 else np.ones(1);return np.r_[0,np.cumsum(w/w.sum()*L)]
def depth(Q,F,A,Z):
    """다른 칸이나 구획 밖과 겹치지 않는 가장 깊은 안쪽"""
    for d in(2.3,1.9,1.55,1.25,.95,.62):
        P=F.poly(A-.05,Z+.05,-d-.06,-.03)
        if Q.buffer(.02).contains(P) and not any(P.intersection(q).area>.004 for q in USEDP):return d,P
    return 0.,None
KIND=dict(W='tjhdsjhdvdtjhd',I='jjdjsjjhjjtdjjsj',E='jdhjjsdjhtdjhd',C='jsdjdhjd')
def upper_(F,u0,u1,zt,top,k,um,arc,inner):
    """1층 위의 벽: 창, 실외기, 관"""
    c=np.random.default_rng(k*17+4);wq(um,F,u0,u1,zt,top,0.);w=u1-u0;m=(u0+u1)/2;L=loc(F,0,0,0);cube(L,'gry',u0,u1,-.12,.045,top-.02,top+.05,.006)
    if arc or w<1.4:return
    r=c.random()
    if r<.62:window(F,m+c.uniform(-.2,.2)*(w-1.5),zt+.74,min(1.15,w-.4),.70,k)
    elif r<.90 and k%3:
        n_=pick('acw',F.p(m,0,0));pv(loc(F,m,0,zt+.12-PV.INFO[n_]['min'][2]),n_)
    elif r<.90:bracket(loc(F,m,0,zt+.80),.78,.30);acunit(loc(F,m,.01,zt+.80),feet=False);pipe(bend([F.p(m+.45,.03,zt+1.0),F.p(m+.52,.03,zt+.85),F.p(m+.52,.03,zt+.08)]),.017,7,'crm')
    if c.random()<.5:wallpipes(F,u0+.05,zt+.05,top-.03,k)
    if c.random()<.6:pv(loc(F,u1-.30,0,zt+.95),'vent',hmax=.8)
    if c.random()<.4 and w>1.7:pv(loc(F,u0+.45,0,zt+.42),['pv_wire_box','pv_wire_coil','pv_wire_taps','pv_lamp_flood','pv_box_joint','pv_lamp_enamel'],wmax=.85)
cen=np.mean([np.array(q.centroid.coords[0]) for q in QUAD.values()],0);FRONT=[]
for qn,Q in QUAD.items():
    c=np.array(orient(Q).exterior.coords);CQ=[(a,b) for a,b in zip(c,c[1:])]
    for fi,(a,b) in enumerate(CQ):
        F=Face(a,b);cx=np.array(F.p(F.L/2,1.,0)[:2])
        if F.L<.35:F.q('zg_tilef',0,F.L,float(Fz(*cx))-.5,float(Hq(*cx)),0.,res=.3);continue
        arc=qn in('SW','NW') and F.n[0]<-.8 or (qn in('NW','NE') and F.n[1]>.6);inner=(qn in('SW','NW') and F.n[0]>.7) or (qn in('SE','NE') and F.n[0]<-.7);corner=qn=='SW' and F.n[1]<-.5;east=qn in('SE','NE') and F.n[0]>.6;n=max(1,int(round(F.L/(2.7 if inner else 3.3))));U_=cut_units(F.L,n,fi*7+ord(qn[1])+ord(qn[0]));mode='W' if arc else 'I' if inner else 'E' if east else 'C';skip=0;pw=qn=='NW' and arc and F.n[0]<-.8 and F.L>6 and not any(q[0]=='pawn' for q in FRONT)
        for i in range(n):
            u0,u1=U_[i],U_[i+1];g=float(Fz(*F.p((u0+u1)/2,.4,0)[:2]));zt=g+2.72;k=cnt;cnt+=1;top=g+4.3;um=UPW[(k//2*3+ord(qn[1]))%7];L=loc(F,0,0,0);w=u1-u0
            ps=[(u0,u0+.09)]*(not skip)+[(u1-.09,u1)]*(not(pw and i==min(1,n-2)));[(wq((WDK,'zg_conc',WDK,MOR)[k%4],F,x0,x1,g-.5,zt,.04),cube(L,('dbrn','con','dbrn','crm')[k%4],x0,x1,-.10,.04,g-.5,zt,.0,f='xXZ')) for x0,x1 in ps];A,Z=u0+.09,u1-.09
            if skip:skip=0;upper_(F,u0,u1,zt,top,k,um,arc,inner);continue
            if pw and i==min(1,n-2):                                          # 주황색 전당포: 두 칸을 이음
                v1=U_[i+2];B0=F.poly(A,v1-.09,-1.16,-.03);USEDP.append(B0);pawn(F,A,v1-.09,g,zt);skip=1;FRONT.append(('pawn',F));upper_(F,u0,u1,zt,top,k,um,arc,inner);continue
            if corner and F.a[0]<-103:ticket(F,A,Z,g,zt,k,i==0);wq(um,F,u0,u1,zt,top,-.01);FRONT.append(('ticket',F));continue
            t=KIND[mode][(i+fi*3+ord(qn[0])%5)%len(KIND[mode])];d,P=depth(Q,F,A,Z)
            if w<1.25:t='s' if w>.9 else 'h'
            if qn=='SW' and F.n[1]>.6 and w>1.3:t='s';k-=k%12;k+=0
            if qn=='NW' and F.n[1]<-.6 and w>1.6:t='j'
            if t in'jt' and (d<1.25 or w<1.5):t='d' if d>=.95 and w>1.5 else 's'
            if t=='d' and (d<.95 or w<1.5):t='h'
            if t=='v' and (d<.62 or w<1.3):t='h'
            if d and t!='h':USEDP.append(F.poly(A-.05,Z+.05,-{'j':d,'t':d,'d':min(d,1.25),'s':min(d,.62),'v':min(d,.72)}[t]-.06,-.03))
            if t in'jt':stall(F,A,Z,0.,g,zt,k,d)
            elif t=='d':doorshop(F,A,Z,0.,g,zt,k,d)
            elif t=='s':service(F,A,Z,0.,g,zt,k,d)
            elif t=='v':vending(F,A,Z,0.,g,zt,k,d)
            else:shutter(F,A,Z,0.,g,zt,k,int(east and k%3==1),'fa%d'%(FA%24) if k%2 else None)
            if t=='h' and mode=='E' and w>1.9 and sum(n in PVN for n in('pv_bike_fold','pv_bike_sport','pv_lpg_pair'))<3:       # 닫은 셔터 앞에 세워 둔 자전거와 가스통
                n_=[n for n in('pv_bike_fold','pv_bike_sport','pv_lpg_pair') if n not in PVN][0];um_=(A+Z)/2;pv(loc(F,um_,.38,float(Fz(*F.p(um_,.38,0)[:2]))),n_,4);[obs(Point(F.p(um_+e_,.38,0)[:2]).buffer(.3,quad_segs=2)) for e_ in(-.5,0,.5)]
            if mode in'WE' and w>1.5 and (k%3!=2 if mode=='W' else k%2):                     # 가게 앞에 내놓은 것
                kd=(['pv_komo_three','pv_bench_bamboo','pv_bench_blue','pv_plants_poor'] if k%4==0 else 'nobori' if k%4==1 else 'sign') if mode=='W' else (('crate','keg','sign','junk')[k//2%4]);q_=A+.45 if k%2 else Z-.45;e_=.50 if mode=='W' else .34;pv(loc(F,q_,e_,float(Fz(*F.p(q_,e_,0)[:2]))),kd,8*sin(k),1.5 if mode=='W' else .7,.9 if mode=='W' else .5,block=True)
            FRONT.append((t,F,A,Z,g,zt,k,mode));shop=t in'jtdh' and w>1.5;ek=('awn','tin','wood','tin','awn')[k%5] if shop else 'tin'
            if shop or t=='s':
                ed=.40 if inner else .52
                if t!='s' or k%2:eave(F,A-.05,Z+.05,zt,ek,k,ed)
                cs=[(2,2,5),(8,),(2,),(9,),(0,1),(4,2)][k%6]
                if t in'jtd' and not arc or t=='j' or t=='t':lanterns(F,A+.05,Z-.05,zt-(.17 if ek=='awn' else .06),ed*.55,cs)
            if shop:
                h=min(.40,(min(Z-A-.05,3.2))/AR('fa0'));wf=h*AR('fa0');m=(A+Z)/2;z0=zt+(.24 if ek!='awn' else .26);board(F,'fa%d'%(FA%24),m-wf/2,m+wf/2,z0,z0+h,.0,.075 if k%3 else .13,('dbrn','lgry','blk')[k%3],k%3==0);FA+=1
                if k%3:[gooseneck(loc(F,m+s*wf*.28,.02,z0+h+.03),.42) for s in(-1,1)] if k%2 else None
            if arc:cube(L,'lgry',u0,u1,.0,.03,zt+.74,zt+.80,.004)
            if not shop:upper_(F,u0,u1,zt,top,k,um,arc,inner)
            else:
                wq(um,F,u0,u1,zt,top,0.);cube(L,'gry',u0,u1,-.12,.045,top-.02,top+.05,.006)
                if not arc:window(F,(A+Z)/2,zt+.82,min(1.3,w-.5),.62,k) if k%4!=2 else wallpipes(F,u0+.2,zt+.7,top-.03,k)
            cables(F,u0,u1,2.60 if t!='h' else 2.66,.0 if t in'jth' else .03,k)
            if k%3!=1:drop(F,u0+.045 if k%2 else u1-.075,g,zt,k)
            if inner and k%3==0 and w>1.6:bamboo(F,u0,u1,top-.10,k)
            if not arc and k%5==2 and not inner or arc and k%4==1:vsign(F,u1-.02,zt+.15 if not arc else zt+.05,'bl%d'%(k*5%12),.38,1.42,.06,k%2==0)
            elif inner and k%4==1:vsign(F,u1-.02,zt+.62,'bl%d'%(k*7%12),.27,1.0,.05,k%8==1)
    sheet('zg_roofd',Q,Hq,4.)
print('칸 종류',{t:sum(f[0]==t for f in FRONT) for t in sorted({f[0] for f in FRONT})},'간판',FA)
# ---------- 구획 뒤쪽의 높은 부분: PLATEAU 윤곽과 높이에 창과 설비를 붙임(창 자리는 추정)
HT={k:max(np.array(R[0])[:,2].max() for t,R in [q for q in BG if q['id']==k][0]['P']) for k in MASS}
def masswall(R,z0,mat,seed,k):
    r=np.array(R[0]);nn=np.zeros(3)
    for p,q in zip(r,r[1:]):nn+=np.cross(p-r[0],q-r[0])
    l=np.linalg.norm(nn)
    if l<.4 or abs(nn[2])>.3*l:return
    nn=nn[:2]/np.hypot(*nn[:2]);d=np.array([-nn[1],nn[0]]);s=r[:,:2]@d;p,q=r[s.argmin(),:2],r[s.argmax(),:2]
    if np.hypot(*(q-p))<1.3:return
    F=Face(p,q);W=Polygon(np.c_[(r[:,:2]-p)@F.d,r[:,2]]).buffer(0);g=np.random.default_rng(seed);n=int(F.L/1.9) or 1;hi=r[:,2].max();ac=0
    for j in range(8):
        z=z0+.62+j*2.65
        if z+1.2>hi:break
        for i in range(n):
            u=F.L*(i+.5)/n;c=Point(F.p(u,.7,0)[:2]);e=g.random();w=min(1.25,F.L/n-.45)
            if w<.5 or not W.buffer(-.12).contains(box(u-w/2,z,u+w/2,z+.95)) or any(o!=k and FOOT[o].contains(c) and HT[o]>z+.3 for o in MASS):continue
            if e<.72:window(F,u,z,w,.92,int(g.integers(99)),far=j>0)
            if e>.55 and ac<5:ac+=1;zz=z-.62 if e<.72 else z;bracket(loc(F,u,0,zz));acunit(loc(F,u,.02,zz),feet=False);pipe(bend([F.p(u+.46,.03,zz+.2),F.p(u+.55,.03,zz+.1),F.p(u+.55,.03,z0+.03)]),.017,6,'crm')
    if F.L>2 and not any(o!=k and FOOT[o].contains(Point(F.p(.3,.7,0)[:2])) for o in MASS):wallpipes(F,.18,z0,hi-.15,seed)
    if W.area>2:cube(loc(F,0,0,0),'gry',0,F.L,-.05,.05,hi-.03,hi+.05,.005) if np.ptp(r[r[:,2]>hi-.4][:,:2]@d)>F.L*.9 else None
for k in MASS:
    b=[q for q in BG if q['id']==k][0];g=float(Fz(*FOOT[k].centroid.coords[0]));m=UPW[int(k)%7];m=(TIL,MOR,SID)[int(k)%3] if HT[k]-g>9 else m
    for j,(t,R) in enumerate(b['P']):
        if t=='W':wallpoly(m,R,g+4.2,UVM[m],UVM[m],g+4.2,st=4.);masswall(R,g+4.2,m,int(k)%900+j,k)
        else:roofpoly('zg_roofd',R,g+4.2)
# ---------- 상점가 지붕: 누런 반투명 판과 가는 나무 살, 쇠 기둥
zc=lambda x,y:np.interp(y,[345,425],[8.7,6.4])
sheet('zg_steel',ARC,lambda x,y:zc(x,y)+.42,3.);sheet('zoy_pol',ARC,lambda x,y:zc(x,y)+.10,2.,True,.12)
c=np.array(orient(ARC).exterior.coords)
for a,b in zip(c,c[1:]):
    for p,q in seg(a,b,4.):P4('zg_steel',[(*p,float(zc(*p))-.02),(*q,float(zc(*q))-.02),(*q,float(zc(*q))+.42),(*p,float(zc(*p))+.42)],.15);P4('zg_steel',[(*q,float(zc(*q))-.02),(*p,float(zc(*p))-.02),(*p,float(zc(*p))+.12),(*q,float(zc(*q))+.12)],.15)
AO_=LineString(ARC_O);AI_=LineString(ARC_I)
def beam(p,q,w,h,k,z=lambda v:0.,b=.004):
    """두 점을 잇는 네모 부재. 점은 부재의 아래 가운데"""
    p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);x=(q-p)/l;y=np.array([-x[1],x[0],0])/np.hypot(x[0],x[1]);cube(Loc(p,x,y,np.cross(x,y)),k,0,l,-w/2,w/2,0,h,b)
def hbeam(p,q,w,h,k,t=.012):
    p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);x=(q-p)/l;y=np.array([-x[1],x[0],0])/(np.hypot(x[0],x[1]) or 1) if abs(x[2])<.9 else np.array([0,1.,0]);L=Loc(p,x,y,np.cross(x,y));cube(L,k,0,l,-w/2,w/2,0,t,.002);cube(L,k,0,l,-w/2,w/2,h-t,h,.002);cube(L,k,0,l,-t/2,t/2,t,h-t,0,f='yY')
P_=[]
for t in np.arange(1.2,AO_.length-1,5.4):
    p=np.array(AO_.interpolate(t).coords[0]);q=np.array(AI_.interpolate(AI_.project(Point(p))).coords[0]);d=(q-p)/np.hypot(*(q-p));p=p+d*.55
    if DP['D3'].buffer(.7).contains(Point(p)):p=p+np.array([.35,2.3])
    z=float(Fz(*p));zt=float(zc(*p));obs(Point(p).buffer(.2,quad_segs=2));X=np.r_[d,0];Y=np.array([-d[1],d[0],0]);L=Loc((*p,z),X,Y);[(cube(L,'lgry',-.09,.09,-.09,-.078,h0,h1),cube(L,'lgry',-.09,.09,.078,.09,h0,h1),cube(L,'lgry',-.006,.006,-.078,.078,h0,h1,f='xX')) for h0,h1 in((-.1,.03),(.03,zt-z-.45),(zt-z-.45,zt-z-.14))];cube(L,'gry',-.16,.16,-.16,.16,-.02,.016,.004);[rev(L.at(sx*.125,sy*.125,.016),[(.016,0),(.016,.014),(.010,.026),(.001,.027)],'chr',6) for sx in(-1,1) for sy in(-1,1)]
    hbeam((*(p-d*.5),float(zc(*(p-d*.5)))-.14),(*q,float(zc(*q))-.14),.14,.16,'lgry');pipe([(*(p+d*.05),zt-.75),(*(p+d*.65),zt-.14)],.02,6,'lgry')
    
    for f in((.30,.72) if np.hypot(*(q-p))>3 else (.5,)):m=p+(q-p)*f;G=Face(m-d*.6,m+d*.6);z1=float(zc(*m))-.14;H=loc(G,0,0,0);cube(H,'wht',.0,1.2,-.07,.07,z1-.07,z1-.0,.008);cube(H,'wht',.06,1.14,-.022,.022,z1-.115,z1-.075,.018,mat=LIT);LAMPS.append((*m,z1-.35,8))
    P_.append((p,d,z,zt));sl=Loc((*(p+d*.10),zt-.55),Y,X);spot(sl) if len(P_)%2 else None
    if len(P_)%3==1:pic_=Loc((*p,z+1.35),Y,-X);cube(pic_.at(0,.092,0),'wht',-.08,.08,0,.004,0,.224,.0,front=dict(Y='nt%d'%(len(P_)%10)))
def kerbtree(x,y,seed,h=5.2):
    """지붕 바깥 찻길 쪽의 어린 가로수: 굽은 줄기, 성근 가지, 말라 가는 잎, 쇠고리 두 개(자리는 추정)"""
    g=np.random.default_rng(seed);z=float(Fz(x,y));T_=[np.array([x+.10*sin(t*3+seed)*t,y+.12*sin(t*2.3+seed*2)*t,z-.05+h*.62*t]) for t in np.linspace(0,1,7)]
    for a,b,r in zip(T_,T_[1:],np.linspace(.062,.036,6)):pipe([a,b],r,9,'dbrn')
    for j in range(11):
        t=g.uniform(.45,1.);p=np.array([np.interp(t,np.linspace(0,1,7),[v[k] for v in T_]) for k in range(3)]);an=j*2.4+g.uniform(-.4,.4);l=g.uniform(.9,1.7)*(1.3-.45*t);d=np.array([np.cos(an)*l*.62,np.sin(an)*l*.62,l*g.uniform(.75,1.15)]);e=p+d;m=(p+e)/2+np.r_[d[:2]*.18,-.06];curve([p,m,e],.014,'dbrn',5,4)
        for w in range(3):f=p+(e-p)*g.uniform(.4,1.);q=f+g.normal(0,1,3)*(.28,.28,.16)+np.r_[0,0,.14];pipe([f,q],.006,4,'dbrn');n=int(g.integers(9,18));leafs(f+(q-f)*g.random((n,1))+g.normal(0,.09,(n,3)),('dry','ivy2','brn','ivy','dry'),.085,int(g.integers(1<<30)))
    for q in(0,1):
        c,s_=cos(q*1.571+.3),sin(q*1.571+.3);t=np.linspace(0,np.pi,11);pipe([(x+c*.30,y+s_*.30,z-.05)]+[(x+c*.30*np.cos(v),y+s_*.30*np.cos(v),z+.42+.16*np.sin(v)) for v in t]+[(x-c*.30,y-s_*.30,z-.05)],.021,8,'dgry')
    cube(here(x,y,.2,z),'dbrn',-.42,.42,-.42,.42,-.05,.045,.004);cube(here(x,y,.2,z),'dgry',-.47,.47,-.47,.47,-.05,.038,.004);obs(Point(x,y).buffer(.36,quad_segs=2))
KT=[]
for j,t in enumerate(np.arange(5.,AO_.length-4,8.1)):
    p=np.array(AO_.interpolate(t).coords[0]);q=np.array(AI_.interpolate(AI_.project(Point(p))).coords[0]);d=(q-p)/np.hypot(*(q-p));p=p-d*.35
    if min([np.hypot(*(p-np.array(v.centroid.coords[0]))) for v in DP.values()])<7.:continue
    kerbtree(*p,j+3,4.9+.5*(j%3));KT.append(p.round(1).tolist())
print('어귀 가로수',KT)
n_=int(AO_.length/.62)
for j in range(n_):                                                            # 지붕 살
    p=np.array(AO_.interpolate((j+.5)/n_,True).coords[0]);q=np.array(AI_.interpolate(AI_.project(Point(p))).coords[0]);beam((*p,float(zc(*p))+.025),(*q,float(zc(*q))+.025),.045,.075,'wood' if j%4 else 'lwood',b=.003)
for f in(.12,.5,.88):                                                          # 길이 방향 도리
    P=[]
    for t in np.linspace(0,1,34):p=np.array(AO_.interpolate(t,True).coords[0]);q=np.array(AI_.interpolate(AI_.project(Point(p))).coords[0]);m=p+(q-p)*f;P.append((*m,float(zc(*m))-.035))
    [beam(a,b,.06,.06,'brn') for a,b in zip(P,P[1:]) if np.hypot(*(np.subtract(b,a)[:2]))>.05]
P=[np.array(AO_.interpolate(t,True).coords[0]) for t in np.linspace(0,1,60)];pipe([(*p,float(zc(*p))+.02) for p in P],.055,8,'gry')
for j in range(0,len(P_),3):p,d,z,zt=P_[j];pipe([(*(p-d*.45),zt),(*(p-d*.12),zt-.35),(*(p-d*.12),z+.1)],.035,8,'gry')
def arch(a,b,w,z,o,lit=True):
    """초록 어귀 간판: 두꺼운 틀과 양쪽 그림"""
    F=Face(a,b);h=w/AR('omo');m=F.L/2;L=loc(F,0,0,0);cube(L,'dgrn',m-w/2-.03,m+w/2+.03,o-.09,o+.09,z-.03,z+h+.03,.010);pic(F,'omo',m-w/2,m+w/2,z,z+h,o+.092,LIT if lit else AT,sub=4);G=Face(b,a);pic(G,'omo',G.L-m-w/2,G.L-m+w/2,z,z+h,-o+.092,LIT if lit else AT,sub=4)
    [cube(L,'lgry',m+s*w*.36-.02,m+s*w*.36+.02,o-.015,o+.015,z+h+.03,z+h+.32,.003) for s in(-1,1)]
for a,b,w in(((-110.6,346.2),(-107.2,345.4),2.7),((-102.,427.7),(-94.6,426.7),5.2),((-119.,411.),(-113.6,419.4),5.2)):
    F=Face(a,b);z=float(zc(*F.p(F.L/2,0,0)[:2]));arch(a,b,w,z+(.03 if w<4 else -.72),.10 if F.n@(np.array(F.p(F.L/2,0,0)[:2])-ARC.centroid.coords[0])>0 else -.10)
F=Face((-110.6,346.2),(-107.2,345.4));F=F if F.n[1]<0 else Face(F.b,F.a);F.pan('kin',F.L-.55,.8,.6,float(zc(-107,345))+.45,o=.08)
# ---------- 둑 쪽 골목: 붉은 기둥, 긴 등롱 줄, 쓰레기통, 전봇대, 버드나무 장식
WL_=LineString(WS_[1:]);nr=[]
def along(t,o):
    """둑 벽을 따라 t, 벽에서 o만큼 떨어진 자리와 벽 방향"""
    p=np.array(WL_.interpolate(t).coords[0]);e=np.array(WL_.interpolate(t+.5).coords[0])-p;e/=np.hypot(*e);n=np.array([-e[1],e[0]]);n=n if n[0]<0 else -n;return p+n*o,e,n
def willow(c,z,seed,n=16,L_=1.15):
    g=np.random.default_rng(seed)
    for j in range(n):
        a=g.uniform(0,6.28);r=g.uniform(.12,.42);l=L_*g.uniform(.6,1.15);t=np.linspace(0,1,9);P=np.c_[c[0]+np.cos(a)*r*np.sqrt(t),c[1]+np.sin(a)*r*np.sqrt(t),z+.16*np.sin(t*3.1)*(1-t)-l*t**1.5];pipe(P,.0035,3,'dgrn');u=np.linspace(.12,1,22);leafs(np.stack([np.interp(u,t,P[:,i]) for i in range(3)],1),('wil','wil2','lgrn'),.085,seed*50+j)
for i,t in enumerate(np.arange(8.,WL_.length-3,13.)):
    q,e,n=along(t,.45);z=float(Fz(*q));pipe([(*q,z+h) for h in(-.1,.2,2.,4.05,4.3)],.075,16,'red');rev(here(*q),[(.105,-.05),(.105,.10),(.078,.13)],'dred',16);rev(here(*q).at(0,0,4.3),[(.076,0),(.085,.01),(.07,.05),(.001,.07)],'dred',16);pipe(bend([(*q,z+4.12),(*(q+n*.45),z+4.30),(*(q+n*.72),z+4.22)],.2,5),.026,8,'red');pipe([(*q,z+3.75),(*(q+n*.42),z+4.24)],.014,6,'red');obs(Point(q).buffer(.12,quad_segs=2));nr.append((q+n*.12,z+3.5))
    if i%2:lantern_y(Loc((*(q+n*.68),z+4.20),(1.,0,0),(0,1.,0)),(0,3,7)[i%3],.17,.42,cord=.08,tas=True)
    else:                                                                    # 붉은 갓을 쓴 네모 등
        M=Loc((*(q+n*.68),z+3.62),(*e,0),(*n,0));cube(M,'crm',-.125,.125,-.125,.125,.03,.34,.01,mat=LIT);cube(M,'red',-.15,.15,-.15,.15,0,.035,.004);[cube(M,'red',x*.13-.014,x*.13+.014,y_*.13-.014,y_*.13+.014,.03,.36,.002) for x in(-1,1) for y_ in(-1,1)];rev(M.at(0,0,.35,.785),[(.30,0),(.31,.012),(.16,.12),(.05,.17),(.03,.20),(.001,.22)],'red',4);pipe([(*(q+n*.68),z+3.82+.35),(*(q+n*.68),z+4.24)],.012,6,'red')
    G=Face(q-e*.5+n*.078,q+e*.5+n*.078);G=G if G.n@n>0 else Face(G.b,G.a);h=1.5;w=h*64/620;[(cube(loc(G,.5,0,z+zz),'wht',-w/2-.006,w/2+.006,-.012,.004,0,h,.002),pic(G,'sp%d'%((i+s)%4),.5-w/2,.5+w/2,z+zz,z+zz+h,.006)) for s,zz in((0,1.15),)]
    G2=Face(q+n*.5+e*.078,q-n*.5+e*.078);G2=G2 if G2.n@e>0 else Face(G2.b,G2.a);cube(loc(G2,.5,0,z+1.3),'wht',-w/2-.006,w/2+.006,-.012,.004,0,h,.002);pic(G2,'sp%d'%((i+2)%4),.5-w/2,.5+w/2,z+1.3,z+1.3+h,.006);willow(q,z+4.35,i+5)
for s_,((p,z0),(q,z1)) in enumerate(zip(nr,nr[1:])):                           # 긴 등롱 줄
    P=[(*(p+(q-p)*t),z0+(z1-z0)*t-1.35*t*(1-t)) for t in np.linspace(0,1,25)];pipe(P,.010,5,'blk')
    for j in range(1,24,2):
        if (j//2+s_)%5 in(0,2,3):pv(Loc(P[j],(cos(j),sin(j),0),(-sin(j),cos(j),0)),'lan');continue
        lantern_y(Loc(P[j],(cos(j),sin(j),0),(-sin(j),cos(j),0)),(2,1,0,5,4,3,8,6)[(j//2+s_*3)%8],*((.150,.50),(.145,.46),(.165,.33),(.160,.27),(.125,.44),(.175,.38))[(j//2*5+s_)%6],cord=.05+.05*(j%3),tas=j%6==1)
def bag(L,k='lgry',s=1.):
    """묶은 비닐 봉지: 바닥은 퍼지고, 묶은 목으로 갈수록 주름이 깊어지고, 면마다 구겨짐"""
    g=np.random.default_rng(int(abs(L.O[0]*97+L.O[1]*31))%9999);n,m=26,13;t=np.linspace(0,2*np.pi,n+1);h=np.linspace(0,1,m)
    R_=np.interp(h,[0,.04,.12,.30,.52,.70,.82,.88,.94,1],[.15,.205,.245,.255,.225,.155,.070,.030,.055,.085])*s;Z_=np.interp(h,[0,.04,.12,.30,.52,.70,.82,.88,.94,1],[0,.008,.055,.16,.28,.365,.405,.43,.465,.50])*s
    q=g.normal(0,1,(m,n));q=(q+np.roll(q,1,1)+np.roll(q,1,0))/1.7;q=np.c_[q,q[:,:1]];e=np.clip((h-.45)/.4,0,1)[:,None]      # 구김, 목 쪽 주름의 세기
    w=1+.10*np.sin(2*t+g.uniform(0,6))[None]*(1-e)+.040*q*(1-.5*e)+.16*e*np.where(np.arange(n+1)%2,1,-1)
    V=np.stack([R_[:,None]*w*np.cos(t),R_[:,None]*w*np.sin(t),Z_[:,None]+.012*s*q*(h[:,None]>.1)*(h[:,None]<.8)],-1);N=np.cross(np.gradient(V,axis=1),np.gradient(V,axis=0));N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    T=np.array([f for j in range(m-1) for i in range(n) for a in [j*(n+1)+i] for f in ([a,a+1,a+n+2],[a,a+n+2,a+n+1])]);v,o=V.reshape(-1,3)[T],N.reshape(-1,3)[T];f=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);f/=np.linalg.norm(f,axis=1,keepdims=True)+1e-9
    o=o*.45+f[:,None]*np.sign((f*o.mean(1)).sum(1))[:,None,None]*.55;o/=np.linalg.norm(o,axis=-1,keepdims=True)+1e-9;cpt(GL,L.pt(v.reshape(-1,3)),L.vc(o.reshape(-1,3)),np.arange(len(T)*3).reshape(-1,3).tolist(),k)
ty=lambda y:WL_.project(Point(float(np.interp(y,[v[1] for v in WL_.coords],[v[0] for v in WL_.coords])),y))
def seat(y,o,rot=0.):
    """벽 밑 턱 위의 자리: y, 벽에서 o"""
    q,e,n=along(ty(y),o);h=(.13 if y<YN_ else .24) if y>341.5 and o<.62 else 0.;return Loc((*q,float(Fz(*q))+h),(*e,0),(*n,0)).at(0,0,0,rot),q
def bin_(L,i,lid=0):
    """뚜껑 있는 물통. 크기, 색, 눌린 자국, 뚜껑이 놓인 모양이 저마다 다름. lid: 0 덮임, 1 비뚤게, 2 봉지가 비어져 나옴, 3 열림"""
    g=np.random.default_rng(i*17+3);k=('pail','lblu','pail2','wht','lgry','pail','teal','pail2','crm')[i%9];c=('lid','lblu','lid','wht','gry','pail','lid','lgry','ntt')[(i*5+i//3)%9];a,b=g.uniform(.80,1.06),g.uniform(.84,1.08);L=Loc(L.O,L.X*a*g.uniform(.95,1.05),L.Y*a,L.Z*b).at(0,0,0,g.uniform(0,6.28)).tip(g.normal(0,.018))
    rev(L,[(.215,0),(.220,.035),(.246,.20),(.253,.206),(.249,.226),(.268,.44),(.276,.446),(.271,.466),(.285,.60),(.306,.606),(.306,.632),(.292,.638),(.284,.60),(.262,.42)],k,20);[cube(L.at(q*.287,0,.52),k,-.03,.03,-.06,.06,0,.05,.012) for q in(-1,1)]
    if lid<2:
        M=L if lid==0 else L.at(g.uniform(-.05,.05),.06,.02).tip(g.uniform(.08,.2));rev(M,[(.309,.626),(.316,.632),(.316,.652),(.300,.668),(.262,.672),(.256,.664),(.225,.690),(.215,.684),(.12,.700),(.001,.706)],c,20);cube(M,c,-.075,.075,-.017,.017,.70,.734,.012);[cube(M.at(0,0,0,q*1.571),c,.29,.325,-.03,.03,.60,.655,.006) for q in range(4)]
        if i%3!=1:cube(M,('wht','lyel','wht')[i%3],-.09,.02,-.20,-.11,.694,.697,0,f='Z')
    elif lid==2:bag(L.at(0,0,.42),('lgry','blk','wht')[i%3],.98)
    else:
        rev(L,[(.262,.42),(.001,.40)],'tar',14);[cube(L.at(*g.uniform(-.13,.13,2),.40,g.uniform(0,6)),('brn','wht','lyel','grn','lblu')[int(g.integers(5))],-.06,.06,-.04,.04,0,g.uniform(.05,.2),.01) for _ in range(5)]
lid_=(0,0,1,0,2,0,0,3,0,1,0)
for n_,(y0,y1,st) in enumerate(((350.7,355.4,.66),(357.2,360.9,.70),(365.,370.6,.72),(373.6,376.4,.70),(380.4,385.8,.72),(389.4,393.4,.70),(401.,403.2,.70),(405.2,408.8,.68))):
    for j,y in enumerate(np.arange(y0,y1,st)):
        i=n_*7+j;L,q=seat(y+.05*sin(i*2.3),.33+.05*sin(i*1.7))
        if min(np.hypot(*(q-v[0])) for v in nr)<.42 or ty(y)>WL_.length-.5:continue
        pv(L,'tub',25*sin(i*2.9)) if (i*2+n_)%5<3 else bin_(L,i*4+n_,lid_[(i*3+n_)%11] if n_ else (1,0,0,0,1,0,0)[j%7]);obs(Point(q).buffer(.31,quad_segs=2))
for y,o,i in((361.6,.30,0),(361.9,.32,1),(371.4,.3,2),(386.6,.34,3),(386.95,.30,0),(394.2,.3,1),(403.9,.28,2),(404.2,.33,3),(404.52,.3,1)):L,q=seat(y,o,.2*sin(i*3+y));pv(L,'can',12*sin(y),.3) if i%2 else (can18(L,i),can18(L.at(.01,.02,.352,.25),i+1) if i==2 else 0);obs(Point(q).buffer(.16,quad_segs=2))
for y,o,k,h in((404.95,.36,'crm',.26),(377.2,.3,'org',.24),(362.4,.34,'lblu',.25),(387.6,.4,'gry',.28)):L,q=seat(y,o);rev(L,[(.10,0),(.145,h),(.158,h+.004),(.158,h+.018),(.138,h+.01),(.10,.03),(.001,.03)],k,18);cube(L,'dbrn',-.05,.06,-.04,.05,.03,h+.07,.01);obs(Point(q).buffer(.16,quad_segs=2))
def net(y0,y1):
    """까마귀를 막는 노란 그물: 벽에 댄 흰 봉에서 물통 위로 늘어짐"""
    m,n=int((y1-y0)/.055),28;G_=np.zeros((m+1,n+1,3));g=np.random.default_rng(3)
    for a in range(m+1):
        y=y0+(y1-y0)*a/m;q,e,nn=along(ty(y),0.);z=float(Fz(*(q+nn*.4)))+.13;c=y*4.2
        for b in range(n+1):
            t=b/n;o=.20+.52*t**1.15+.035*sin(c+t*5)*t;G_[a,b]=(*(q+nn*o+e*.03*sin(b*.9+a*.13)),z+1.20-.42*t**.75-.62*max(0,t-.42)**1.05-.05*sin(c*1.3)*t+.03*sin(a*.35)*(t<.5))
    for a in range(0,m+1):pipe(G_[a],.0021,3,'lyel')
    for b in range(0,n+1):pipe(G_[:,b],.0021,3,'lyel')
    P=[(*(along(ty(y),.20)[0]),float(Fz(*along(ty(y),.4)[0]))+1.335) for y in(y0-.15,(y0+y1)/2,y1+.15)];pipe(P,.016,8,'wht');[pipe([(*along(ty(y),.0)[0],p[2]-.02),p],.010,6,'gry') for y,p in zip((y0-.15,(y0+y1)/2,y1+.15),P)]
net(350.35,354.2)
# 빈 자리를 메우는 잡동사니: 사진처럼 물통 사이가 거의 비지 않게(자리는 추정)
PVG['fill']=['pj_buckets','st_tub_open','pj_veg_crate','pj_rice_sacks','st_tub_square','pj_charcoal','pj_pots','st_tub_nested','pj_bottle_bag','pj_kerosene','st_tub_bagged','pj_pet_water','pj_broken_pot','st_tub_overflow','pj_step','pj_flat_card','st_card_bundle','pj_sign_back','pj_brooms']
_oq=[np.array(o.centroid.coords[0]) for o in OBS if o.area<1.2]
for i,y in enumerate(np.arange(345.8,409.6,.52)):
    L,q=seat(y+.07*sin(i*3.1),.34)
    if ty(y)>WL_.length-.6 or min(np.hypot(*(q-v[0])) for v in nr)<.45 or min(np.hypot(*(q-o)) for o in _oq)<.50 or i%9==4:continue
    n=pv(L,'fill',14*sin(i*1.9),.98,.72)
    if n:_oq.append(np.array(q));obs(Point(q).buffer(.29,quad_segs=2))
for i,(t,kd) in enumerate(((5.6,'c'),(6.3,'k'),(26.2,'b'),(26.8,'b'),(ty(371.9),'c'),(ty(356.4),'k'),(ty(378.),'c'),(ty(387.9)+.5,'b'),(ty(394.9),'c'),(ty(395.6),'k'))):  # 벽 앞에 내놓은 맥주 상자, 생맥주 통, 봉지, 얼음 상자(자리는 추정)
    if t>WL_.length-1:continue
    q,e,n=along(t,.32);L=Loc((*q,float(Fz(*q))+((.13 if q[1]<YN_ else .24) if q[1]>341.5 else 0)),(*e,0),(*n,0));obs(Point(q).buffer(.27,quad_segs=2))
    if kd=='c':pv(L,'crate',6*sin(i))
    elif kd=='k':pv(L,'keg',9*sin(i))
    elif kd=='b':bag(L);bag(L.at(.10,.06,.30,1.),'wht',.78)
    else:pv(L,'junk',5)
def pole(q,e,n,i):
    """전봇대: 콘크리트 기둥, 완금, 변압기, 발판 못, 붙은 표지"""
    z=float(Fz(*q));P=[(*q,z+h) for h in(-.1,.3,1.2,3.,5.,7.,9.6)];tube('zg_conc',P,.15,20);L=Loc((*q,z),(*e,0),(*n,0));[cube(L,'gry',-.75,.75,-.05,.05,h,h+.09,.006) for h in(8.4,9.1)];[rev(L.at(x,0,h+.09),[(.03,0),(.045,.03),(.03,.05),(.045,.07),(.03,.09),(.012,.13),(.001,.135)],'wht',10) for x in(-.6,-.2,.25,.65) for h in(8.4,9.1)]
    rev(L.at(0,.36,6.9),[(.001,0),(.21,.0),(.22,.03),(.22,.74),(.20,.78),(.06,.80),(.05,.88),(.001,.88)],'lgry',20);cube(L,'gry',-.05,.05,.12,.2,7.05,7.6,.004);[pipe(L.pt([(0,s*.14,h),(0,s*.29,h)]),.010,6,'stl') for j,h in enumerate(np.arange(2.1,6.6,.42)) for s in((1 if j%2 else -1),)];[rev(L.at(0,0,h),[(.152,0),(.156,.004),(.156,.036),(.152,.04)],'stl',20) for h in(2.7,4.6,6.95,7.6)]
    G=Face(q-e*.5+n*.152,q+e*.5+n*.152);G=G if G.n@n>0 else Face(G.b,G.a);cube(loc(G,.5,0,z+1.9),'yel',-.095,.095,-.05,.004,0,.532,.002);pic(G,'elp',.405,.595,z+1.9,z+2.432,.006);cube(L,'lgry',-.14,.14,.14,.30,3.2,3.72,.012,front=dict(Y='brk'));pipe(L.pt([(.10,.17,3.2),(.10,.17,.0)]),.022,8,'gry');[pic(G,'sk%d'%((i*3+j)%14),.5-.04,.5+.04,z+1.25+j*.13,z+1.33+j*.13,.003) for j in range(3)]
for i,t in enumerate((4.,27.,ty(362.9),ty(398.6))):q,e,n=along(t,.35);pole(q,e,n,i);obs(Point(q).buffer(.2,quad_segs=2));nr.append((q,float(Fz(*q))+8.5))
W4=nr[-4:]
for (p,z0),(q,z1) in zip(W4,W4[1:]):
    for j,(o,h) in enumerate(((-.5,0),(0,.05),(.5,0),(-.4,.7),(.4,.7),(.2,-1.2),(.15,-1.5),(.1,-2.1))):a=p+np.array([0,o]);b=q+np.array([0,o]);wire((*a,z0+h),(*b,z1+h),.35+.05*(j%3),.013 if j<5 else .024,9)
for p,z in W4:
    for j in range(5):q=p+np.array([-9.-j*1.3,(j-2)*2.6]);wire((*p,z-.8),(*q,z-2.7),.25,.011,7)
eshelf(WL_)
def onwall(t,z0):q,e,n=along(t,0.);G=Face(q-e*.8,q+e*.8);G=G if G.n@n>0 else Face(G.b,G.a);return G,float(Fz(*(q+n*.3)))+z0
for t in(18.5,52.):G,z=onwall(t,.75);cube(loc(G,.8,0,z),'red',-.17,.17,0,.17,0,.62,.012);cube(loc(G,.8,0,z),'wht',-.11,.11,.17,.173,.36,.52,0,front=dict(Y='nt2'))
rk=np.random.default_rng(12)
for t0 in np.arange(1.,WL_.length-1,.17):                                      # 둑 위에서 늘어진 마른 덩굴과 담쟁이. 북쪽에 많음
    q,e,n=along(min(t0,WL_.length-.6),.0);N_=ekind(q[1])=='N'
    if rk.random()<(.42+.5*sin(t0*.31+1) if N_ else .05):
        f=float(Fz(*(q+n*.3)));zt=etop(q[1])
        if abs(q[1]-TY(q[0]))<2.4:continue
        l=min(rk.uniform(.5,1.3)*(2.6 if rk.random()<.22 else 1),zt-f-.9)
        if l<.3:continue
        for r_ in range(1+int(rk.integers(3))):
            s=np.linspace(0,1,11);x=np.cumsum(rk.normal(0,.035,11));l_=l*rk.uniform(.6,1);P=np.c_[q[0]+n[0]*(.13+.03*np.sin(s*9))+e[0]*x,q[1]+n[1]*(.13+.03*np.sin(s*9))+e[1]*x,zt+.10-l_*s];pipe(P,rk.uniform(.003,.007),4,('dry','dbrn')[r_%2])
        m=int(l*(30 if N_ else 14));u=rk.uniform(0,1,m)**1.7;V=np.stack([np.interp(u,s,P[:,k]) for k in range(3)],1)+np.c_[rk.normal(0,.07,(m,2)),rk.normal(0,.05,m)]+np.r_[n*.05,0];leafs(V,('ivy','ivy2','ivy','dry','dry'),.075,int(t0*100))
for y in np.arange(381.,WL_.coords[-1][1]-1,.45):                                # 울타리 위로 넘어온 덤불
    if sin(y*.9)+sin(y*.37)>-.5:q,e,n=along(ty(y),.02);V=np.array([*q,etop(y)+.12])+rk.normal(0,1,(90,3))*(.16,.22,.12);leafs(V,('ivy','ivy2','wil2','dry'),.09,int(y*10))
for y in(392.6,399.4,407.6):q,e,n=along(ty(y),.30);willow(q,etop(y)+.30,int(y),26,1.9)
for y,x0,x1 in((347.,-77.4,-72.9),):                                             # 골목 어귀의 초록 거리 표지
    z=float(Fz((x0+x1)/2,y));P0,P1=np.array([x0+.12,y]),np.array([x1-.5,y-.6]);[(pipe([(*p,z+h) for h in(-.1,.2,2.,3.4,4.4)],.07,16,'red'),rev(Loc((*p,z),(1.,0,0),(0,1.,0)),[(.10,-.05),(.10,.12),(.072,.15)],'dred',16)) for p in(P0,P1)];[obs(Point(p).buffer(.12,quad_segs=2)) for p in(P0,P1)];w=np.hypot(*(P1-P0))-.3;arch(P0,P1,w,z+3.6,0.);[pipe([(*P0,z+h),(*P1,z+h)],.022,8,'red') for h in(3.52,3.6+w/AR('omo')+.07)];[willow(p,z+4.5,40+j) for j,p in enumerate((P0,P1))]
for (a,b) in(((-93.1,342.8),(-90.8,341.7)),((-102.,422.6),(-104.2,419.))):       # 가운데 골목 두 어귀의 작은 표지
    m=(np.array(a)+b)/2;z=float(Fz(*m));w=np.hypot(*np.subtract(a,b))-.1;arch(a,b,w,z+2.95,0.);[pipe([(*np.array(v),z+2.9),(*np.array(v),z+3.4)],.03,8,'red') for v in(a,b)]
def noticeboard(y):
    """두 다리로 선 초록 게시판: 짙은 틀, 종이 넉 장(지어낸 안내문), 옆면에 붙은 딱지"""
    L,q=seat(y,.30);a=np.array(L.pt((-.72,0,0))[:2]);b=np.array(L.pt((.72,0,0))[:2]);G=Face(a,b);G=G if G.n@L.Y[:2]>0 else Face(b,a);z=float(L.O[2]);M=loc(G,.72,0,z)
    [cube(M,'dbrn',s*.70-.045,s*.70+.045,-.035,.035,-.12,2.06,.006) for s in(-1,1)];P4(AT,[G.p(.065,.012,z+.965),G.p(1.375,.012,z+.965),G.p(1.375,.012,z+1.955),G.p(.065,.012,z+1.955)],.05,uv=np.tile(uc('grnb'),(4,1)));cube(M,'dbrn',-.655,.655,-.03,-.01,.96,1.96,0,f='y');cube(M,'dbrn',-.80,.80,-.07,.11,2.06,2.10,.006);[cube(M,'dbrn',-.655,.655,-.03,.045,h,h+.07,.006) for h in(.90,1.95)]
    c=np.random.default_rng(6);[pic(G,k,.72+u,.72+u+.27,z+h,z+h+.38,.016+.002*i,tilt=c.normal(0,.025)) for i,(k,u,h) in enumerate((('nt1',-.50,1.50),('po4',-.51,1.08),('nt6',.18,1.49),('po8',.17,1.04)))];[rev(Loc(G.p(.72+u,.018,z+h),(*G.d,0),(0,0,1.),(*G.n,0)),[(.007,0),(.007,.006),(.001,.008)],k,6) for u,h,k in((-.37,1.86,'red'),(-.37,1.44,'yel'),(.31,1.85,'red'),(.30,1.40,'lblu'),(-.05,1.7,'red'),(.55,1.2,'yel'))]
    E_=Face(G.p(0,-.045,0)[:2],G.p(0,.035,0)[:2]);[pic(Face(*(lambda A,B:(A,B))(G.p(-.028,-.03,0)[:2],G.p(-.028,.036,0)[:2])),'sk%d'%j,.003,.063,z+1.05+j*.12,z+1.12+j*.12,.002) for j in range(6)];obs(LineString([a,b]).buffer(.12,cap_style=2))
L,q=seat(349.0,.30);pv(Loc(np.r_[L.O[:2],L.O[2]-.02],L.X,L.Y,L.Z),'pv_board_green');obs(Point(q).buffer(.62,quad_segs=2).intersection(Point(q).buffer(.62)))
x_,y_=along(ty(347.55),.62)[0];q,e,n=along(ty(347.2),.66);pv(Loc((*q,float(Fz(*q))),(*e,0),(*n,0)),'pv_bike_black',-6);obs(Point(q).buffer(.35,quad_segs=2));obs(Point(x_,y_).buffer(.35,quad_segs=2))
L,q=seat(346.7,.36);bin_(Loc(L.O,L.X,L.Y*.72,L.Z).tip(.22),6,3);L,q=seat(346.0,.32);bin_(L,3,1);obs(Point(q).buffer(.31,quad_segs=2))
for y,z_,s_,k in((364.3,.62,.6,'tar'),(384.6,1.5,.7,'dgry'),(399.9,1.45,.55,'teal')):
    q,e,n=along(ty(y),0.);G=Face(q-e*.8,q+e*.8);G=G if G.n@n>0 else Face(G.b,G.a);tag(G,.3,float(Fz(*(q+n*.3)))+z_,.006,int(y),s_,k)
L,q=seat(396.8,.30);cube(L,'gry',-.45,.45,-.22,.22,0,1.86,.012);cube(L,'lgry',-.43,-.01,.22,.232,.06,1.80,.004);cube(L,'lgry',.01,.43,.22,.232,.06,1.80,.004);[cube(L,'stl',v,v+.02,.232,.26,.9,1.05,.004) for v in(-.06,.04)];obs(Point(q).buffer(.42,quad_segs=2))      # 회색 철 캐비닛
def litter(P,m,seed):
    """바닥에 떨어진 잎, 종잇조각, 꽁초"""
    g=np.random.default_rng(seed);x0,y0,x1,y1=P.bounds;V=[];K_=[]
    while len(V)<m:
        x,y=g.uniform(x0,x1),g.uniform(y0,y1)
        if P.contains(Point(x,y)):V.append((x,y))
    for x,y in V:
        k=('dry','mapo','dry','wht','brn','crm','dry','mapy','wht')[int(g.integers(9))];a=g.uniform(0,6.28);w,l=((.006,.028) if k=='crm' else (.022,.04) if k!='wht' else (.02,.035));w*=g.uniform(.6,1.5);l*=g.uniform(.6,1.5);z=float(Fz(x,y))+.010;c,q=cos(a),sin(a);W=[(x+c*u-q*v,y+q*u+c*v,z+h) for u,v,h in((-l,-w*.4,0),(0,-w,g.uniform(0,.014)),(l,0,.004),(0,w,g.uniform(0,.014)))];n=np.array([g.normal(0,.25),g.normal(0,.25),1.]);n/=np.linalg.norm(n);cpt(AT,W,[n]*4,[[0,1,2],[0,2,3]],k)
litter(Polygon([*[tuple(along(t,.62)[0]) for t in np.arange(ty(343.),WL_.length-1,2.)],*[tuple(along(t,1.5)[0]) for t in np.arange(ty(343.),WL_.length-1,2.)[::-1]]]).buffer(0),520,8);litter(CALY.intersection(box(-120,340,-80,425)),420,9)
for x,y,an,m in((-72.4,337.4,1.2,'pv_bike_child'),(-72.9,338.35,1.1,'pv_bike_deliver'),(-73.2,339.4,1.3,'pv_bike_rust'),):pv(Loc((x,y,float(Fz(x,y))),(cos(an),sin(an),0),(-sin(an),cos(an),0)),m);obs(LineString([(x-.6*cos(an),y-.6*sin(an)),(x+.6*cos(an),y+.6*sin(an))]).buffer(.25))
# ---------- 가운데 골목 위: 단풍 장식, 전선, 등
rm=np.random.default_rng(5);MP=('mapr','mapo','mapy','mapo','red')
for w_,(L_,R_) in enumerate([(AW,AE),(BWs[1:],BEs[1:])]):
    xs=lambda P,y:np.interp(y,[v[1] for v in P],[v[0] for v in P]);y0,y1=max(L_[0][1],R_[0][1])+1.,min(L_[-1][1],R_[-1][1])-.6
    for sd,P,o in((0,L_,.34),(1,R_,-.34)):                                     # 처마를 따라 두른 단풍
        ys=np.arange(y0,y1,.35);V=np.array([(xs(P,y)+o,y,float(Fz(xs(P,y),y))+2.78+.07*sin(y*2.1+sd)) for y in ys]);pipe(V,.007,4,'dry')
        for j in range(len(ys)-1):
            if sin(ys[j]*.45+sd*2+w_)>-.25:m=int(rm.integers(4,10));u=rm.random(m)[:,None];maple(V[j]+(V[j+1]-V[j])*u+rm.normal(0,(.07,.05,.08),(m,3)),MP,.050,int(rm.integers(1<<30)))
    for i,y in enumerate(np.arange(y0+.9,y1,2.9)):                                # 처마 끝에 매단 단풍 가지 뭉치(사진의 주황 단풍 장식)
        sd=i%2;P=(L_,R_)[sd];q=np.array([float(xs(P,y))+(.55 if sd==0 else -.55),y,float(Fz(xs(P,y),y))+2.62]);g_=np.random.default_rng(i*5+w_)
        for b_ in range(5):e_=q+np.r_[g_.normal(0,.16),g_.normal(0,.42),-g_.uniform(.05,.42)];curve([q+np.r_[0,g_.normal(0,.2),.25],(q+e_)/2+g_.normal(0,.05,3),e_],.004,'dbrn',4,4);n_=int(g_.integers(16,30));t_=g_.uniform(.25,1.1,n_)[:,None];maple(q+(e_-q)*t_+g_.normal(0,.055,(n_,3)),('mapo','mapo','mapr','mapy','mapo'),.078,int(g_.integers(1<<30)))
    for i,y in enumerate(np.arange(y0+1.6,y1-.4,4.2)):
        xa,xb=float(xs(L_,y)),float(xs(R_,y));z=float(Fz((xa+xb)/2,y));V=wire((xa,y,z+3.35),(xb,y+rm.uniform(-.5,.5),z+3.35),.22,.008,13);LAMPS.append(((xa+xb)/2,y,z+2.75,1))
        if i%2:[lantern_y(Loc(V[j],(1.,0,0),(0,1.,0)),(2,5,8)[j//4%3],.12,.32,cord=.05) for j in(3,6,9)]
        else:m=56;u=rm.random(m);maple(np.stack([np.interp(u,np.linspace(0,1,13),[v[k] for v in V]) for k in range(3)],1)+rm.normal(0,(.05,.09,.10),(m,3)),MP,.052,i+90)
        for k in range(3):o=rm.uniform(-1.4,1.4);wire((xa-.05,y+o,z+rm.uniform(3.5,4.2)),(xb+.05,y+o+rm.uniform(-1.2,1.2),z+rm.uniform(3.5,4.2)),.12,.007,7)
    for sd,P,o in((0,L_,.07),(1,R_,-.07)):                                     # 벽을 따라 가는 전선 다발
        ys=np.arange(y0,y1,2.7)
        for a_,b_ in zip(ys,ys[1:]):
            for k,h in enumerate((3.42,3.47,3.55)):wire((xs(P,a_)+o,a_,float(Fz(xs(P,a_),a_))+h),(xs(P,b_)+o,b_,float(Fz(xs(P,b_),b_))+h),.05+.03*k,.009 if k else .014,6)
# ---------- 바닥의 맨홀 뚜껑과 빗물받이
def onfloor(x,y,h=.006):
    e=.6;gx=(float(Fz(x+e,y))-float(Fz(x-e,y)))/2/e;gy=(float(Fz(x,y+e))-float(Fz(x,y-e)))/2/e;X=np.array([1,0,gx]);X/=np.linalg.norm(X);Z=np.cross(X,[0,1,gy]);Z/=np.linalg.norm(Z);return Loc((x,y,float(Fz(x,y))+h),X,np.cross(Z,X),Z)
for x,y,r in((-92.6,349.2,.31),(-94.6,364.6,.31),(-97.2,380.5,.31),(-100.6,394.,.31),(-102.2,409.4,.31),(-103.,416.,.22),(-77.2,352.6,.34),(-80.4,371.,.34),(-85.6,394.4,.34),(-88.9,411.6,.34),(-112.4,370.,.31),(-116.,402.,.31),(-90.,386.9,.31),(-107.,386.2,.22)):q=onfloor(x,y);disc(q,r,'mhole',28);rev(q.at(0,0,-.004),[(r+.001,.006),(r+.022,.005)],'gry',28)
def grating(a,b,w=.24):
    a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));n=max(1,round(l/1.2));d=(b-a)/l;m=np.array([-d[1],d[0]])*w/2
    for j in range(n):p,q=a+(b-a)*j/n,a+(b-a)*(j+1)/n;P4(AT,[(*v,float(Fz(*v))+.007) for v in(p-m,q-m,q+m,p+m)],None,uv=AY['grat'])
for i,(a,b) in enumerate((((-99.4,387.8),(-96.6,388.6)),((-93.4,362.6),(-91.2,362.4)),((-95.2,366.),(-94.4,366.)))[:2]):grating(a,b)
for t0,t1 in((6,30),(36,66)):
    for t in np.arange(t0,t1,1.2):p,_,_=along(t,.98);q,_,_=along(t+1.2,.98);grating(p,q,.20)
for x,y,an in((-73.9,345.2,0),(-79.2,366.2,1),(-90.6,421.,2)):                    # 안전 원뿔
    L=here(x,y,an);cube(L,'dred',-.18,.18,-.18,.18,0,.025,.006);rev(L.at(0,0,.025),[(.13,0),(.108,.14)],'org',20);rev(L.at(0,0,.025),[(.108,.14),(.083,.30)],'wht',20);rev(L.at(0,0,.025),[(.083,.30),(.058,.46)],'org',20);rev(L.at(0,0,.025),[(.058,.46),(.040,.57)],'wht',20);rev(L.at(0,0,.025),[(.040,.57),(.026,.67),(.001,.675)],'org',20)

# 북쪽 모퉁이의 높은 건물(2356)에 걸린 큰 광고판
b=[q for q in BG if q['id']=='2356'][0]
for t,R in b['P']:
    r=np.array(R[0])
    if t!='W' or r[:,2].max()<12:continue
    n=np.cross(r[1]-r[0],r[2]-r[0]);n/=np.linalg.norm(n)+1e-9;d=np.array([-n[1],n[0]])
    if abs(n[2])>.1:continue
    s=r[:,:2]@d;p,q=r[s.argmin(),:2],r[s.argmax(),:2];F=Face(p,q);h=r[:,2].max();print('2356 벽',np.round(F.n,1),round(F.L,1),round(h,1))
    if F.L>5.5 and (F.n[1]>.5 or F.n[0]<-.7):w=min(F.L-.6,8.);F.pan('bb0' if F.n[1]>.5 else 'bb1',F.L/2,w,w*.656,h-w*.656-.8,o=.18,lit=True);F.pan('bb1' if F.n[1]>.5 else 'bb0',F.L/2,w,w*.656,h-w*1.312-1.4,o=.18,lit=True)
print('새 소품',sum(PVN.values()),'개',len(PVN),'종', '안 쓴 것',[n[3:] for n in PV.INFO if n.startswith('pv_') and n not in PVN])
if os.environ.get('PVSTAT'):print(sorted([(sum(len(PV.load(n)[k]) for k in PV.load(n) if k.endswith('/f'))*c,c,n[3:]) for n,c in PVN.items()])[::-1][:40])
