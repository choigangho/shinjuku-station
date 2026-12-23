# 오모이데요코초: 네 구획의 작은 가게 줄, 상점가 지붕, 골목의 등과 기둥. zone.py에서 exec로 읽는다. 가게 이름은 모두 지어낸 것
def stall(F,a,b,o,g,zt,i):
    """꼬치집 한 칸: 안쪽 벽의 차림표, 나무 계산대와 의자, 천 가리개와 등"""
    m=(a+b)/2;w=b-a;zs=min(g+2.35,zt-.35);dp=1.35;c=np.random.default_rng(i*13+5);wd='zkb_wood'
    F.q(wd,a,b,g,zs,o-dp,res=.25,uvm=1.6);F.h('zg_step',a,b,o-dp,o,g+.015,res=.2,uvm=1.2);F.h(wd,a,b,o-dp,o,zs,True,res=.25)
    for s,v in((1,a),(-1,b)):Q=[F.p(v,o,g),F.p(v,o-dp,g),F.p(v,o-dp,zs),F.p(v,o,zs)];P4(wd,Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],.25,(1.6,1.6))
    F.pan('strip' if i%2 else 'strip2',m,min(w-.2,2.),min(w-.2,2.)*.40,g+1.35,o=o-dp+.02,lit=True,frame=None)
    F.box(wd,a+.02,b-.55,o-.95,o-.55,g,g+.98,'frt',.2,1.6);F.box('zg_cream',a+.02,b-.52,o-.98,o-.50,g+.98,g+1.03,'frtb')                   # 계산대
    for u in np.arange(a+.25,b-.7,.42):
        r=c.random();q=F.p(u,o-.80,0)
        if r<.45:lat(('zkb_grn','zkb_wood','zg_white')[int(r*30)%3],q[0],q[1],[(.035,g+1.03),(.036,g+1.2),(.014,g+1.27),(.014,g+1.32)],8)
        elif r<.8:lat('zg_white',q[0],q[1],[(.05,g+1.03),(.09,g+1.06)],10)
    for u in np.arange(a+.35,b-.75,.62):q=F.p(u,o-.28,0);lat('zkb_redp' if i%3 else 'zg_navy',q[0],q[1],[(.15,g+.52),(.16,g+.60),(.001,g+.61)],12);tube('zg_metal',[(q[0],q[1],g),(q[0],q[1],g+.53)],.02,6);lat('zg_metal',q[0],q[1],[(.14,g+.02),(.03,g+.05)],10)
    F.box('zkb_warm',a+.3,b-.3,o-.85,o-.70,zs-.06,zs-.01,'b');LAMPS.append((*F.p(m,o-.8,0)[:2],zs-.15,1))
    k=max(3,int(w/.42));mt=('zg_navy','zkb_redp','zg_cream','zkb_wood')[i%4]                                                   # 천 가리개
    if c.random()<.55:F.pan('no%d'%(i%4),m,min(w-.3,1.6),min(w-.3,1.6)*.31,zs-.52,o=o-.05,frame=None)
    else:[F.q(mt,a+.1+(w-.2)*q/k+.01,a+.1+(w-.2)*(q+1)/k-.01,zs-.5,zs-.04,o-.05) for q in range(k)]
    F.box(wd,a,b,o-.06,o-.02,zs-.05,zs,'fbt')
def lampb(p,z,i,r=.13):
    """등롱: 흰색, 노란색, 붉은색"""
    m=('zog_lany','zog_lanw','zog_lanr')[i%3];h=r*2.5;lat(m,p[0],p[1],[(r*.45,z+.02),(r*.88,z+h*.22),(r,z+h*.5),(r*.88,z+h*.78),(r*.45,z+h-.02)],10);lat('zg_dark',p[0],p[1],[(r*.45,z-.01),(r*.45,z+.025)],8);lat('zg_dark',p[0],p[1],[(r*.45,z+h-.025),(r*.45,z+h+.01)],8)
def door(F,a,b,o,g,zt,i):
    """미닫이 유리문과 벽"""
    zs=min(g+2.3,zt-.3);w=b-a;d=min(1.7,w-.5);u=a+.2 if i%2 else b-.2-d;mt=('zkb_wood','zg_cream','zg_dark','zkb_wood')[i%4];F.q('zkb_lit',u,u+d,g,zs,o-.10,uv=AO[('win0','win1')[i%2]]);F.q('kglasst',u,u+d,g,zs,o-.04)
    for v in np.linspace(u,u+d,5):F.box('zkb_wood',v-.025,v+.025,o-.09,o+.01,g,zs,'flr')
    for z in(g,g+.75,g+1.5,zs-.05):F.box('zkb_wood',u,u+d,o-.09,o+.0,z,z+.06,'fbt')
    F.box('zkb_wood',u,u+d,o-.09,o-.02,g+.06,g+.75,'f')
    for v0,v1 in((a,u),(u+d,b)):
        if v1-v0>.05:F.q(mt,v0,v1,g-.4,zs,o,res=.2,uvm=1.6)
    e=max((u-a,a,u),(b-u-d,u+d,b))
    if e[0]>.55:F.pan(('beer','yaki')[i%2],(e[1]+e[2])/2,min(.5,e[0]-.1),min(.5,e[0]-.1)*(1.4 if i%2==0 else 2.9),g+.8 if i%2==0 else g+.6,o=o+.02,frame=None)
OMS=('kush','niko','oden','mizu');cnt=0;UPM=('zog_ua','zog_ub','zog_uc','zog_ud','zog_ue');BIGP=[];rq=np.random.default_rng(77);ED=[]
Hq=lambda x,y:Fz(x,y)+4.25
for qn,Q in QUAD.items():
    c=np.array(orient(Q).exterior.coords)
    for a,b in zip(c,c[1:]):
        F=Face(a,b);cx=np.array(F.p(F.L/2,1.,0)[:2])
        if F.L<.35:F.q('zg_tilef',0,F.L,float(Fz(*cx))-.5,float(Hq(*cx)),0.,res=.3);continue
        arc=qn in('SW','NW') and F.n[0]<-.8 or (qn in('NW','NE') and F.n[1]>.6);inner=(qn in('SW','NW') and F.n[0]>.7) or (qn in('SE','NE') and F.n[0]<-.7);n=max(1,int(round(F.L/(2.7 if inner else 3.3))));w=F.L/n
        ED.append((qn,F,arc,inner))
        for i in range(n):
            u0,u1=i*w,(i+1)*w;g=float(Fz(*F.p((u0+u1)/2,.4,0)[:2]));zt=g+2.72;k=cnt;cnt+=1;ue=UPM[(k*7//2+ord(qn[1]))%5];r=rq.random()
            [F.box(('zkb_wood','zg_tilef','zkb_wood','zg_conc')[k%4],x0,x1,-.1,.04,g-.5,zt,'flr',.25,1.2) for x0,x1 in((u0,u0+.09),(u1-.09,u1))];A,Z=u0+.09,u1-.09
            if qn=='SW' and F.n[1]<-.5:                                          # 모퉁이의 노란 표 가게
                F.box('zog_yel',A,Z,-.05,.02,g+2.0,zt+.14,'fb',.25);[F.box('zog_yel',x,x+.35,-.05,.03,g-.2,g+2.05,'flr',.25) for x in(A,Z-.35)];F.q('zg_shut',A+.35,Z-.35,g-.05,g+2.05,-.03,res=.2,uvm=1.9);F.box('zg_red',A,Z,-.05,.1,g-.4,g+.22,'ft');F.pan('tick',(A+Z)/2,Z-A,(Z-A)*.329,zt+.12,o=.12,lit=True);F.pan('cure',(A+Z)/2,1.,.5,g+2.2,o=.08,frame=None)
            elif u1-u0<1.2:F.q('zg_shut',A,Z,g-.05,zt,-.03,res=.2,uvm=1.9)
            elif arc:
                t='srdgrs'[k%6];F.box('zg_white',A,Z,0,.02,zt,zt+.9,'f',.3,1.8);bay(F,A,Z,0.,g,zt+.7,t,k)
            elif r<(.62 if inner else .42):stall(F,A,Z,0.,g,zt,k)
            elif r<.80:door(F,A,Z,0.,g,zt,k)
            else:F.q('zg_shut',A,Z,g-.05,zt-.35,-.03,res=.2,uvm=1.9);F.box('zg_steel',(A+Z)/2-.02,(A+Z)/2+.02,-.03,.01,g,zt-.35,'flr')
            top=lambda x,y,z=g+4.25:np.full(np.shape(x),z)
            if not arc and not(qn=='SW' and F.n[1]<-.5):
                F.box(('zkb_wood','zg_cream','zg_dark','zkb_redp')[k%4],A,Z,-.02,.06,zt-.37,zt,'fb',.2,1.8);s=OMS[k%4]
                if u1-u0>1.6:ww=min(Z-A-.1,2.9);F.pan(s,(A+Z)/2,ww,ww*88/620,zt-.32 if ww*88/620<.36 else zt-.36,o=.07,lit=k%3!=0,frame=None)
                pm=('zkb_redp','zg_navy','zkb_wood','zkb_grn')[k//2%4];F.box(pm,A,Z,-.02,.34 if inner else .55,zt+.02,zt+.08,'flrtb') if k%5 else None               # 차양
                [lampb(F.p(v,.24,0),zt-.40,k+j) for j,v in enumerate(np.arange(A+.3,Z-.1,.55 if k%2 else .8))] if k%3 else None
                if k%3==1 and not inner:blade(F,u0+.3,zt+.3,('no%d'%(k%4)) if 0 else V_[k%12],.42,1.5,.05)
                elif k%4==1:blade(F,u1-.25,zt+.25,V_[(k+5)%12],.34,1.1,.05)
            F.q(ue,u0,u1,zt,g+4.3,0.,res=.3,uv=[(u0/6,0),(u1/6,0),(u1/6,-1.55/5.6),(u0/6,-1.55/5.6)])
            if k%2 and not arc and not(qn=='SW' and F.n[1]<-.5):v=(u0+u1)/2+.4;F.box('zg_steel',v-.38,v+.38,.02,.30,zt+.75,zt+1.3,'flrtb')                                              # 실외기
            if not arc:                                                         # 위층 앞면의 들쭉날쭉한 높이
                hh=(0,.6,1.5,2.2,2.6)[int(rq.integers(5))]
                if hh:F.box(UPM[(k+2)%5],u0+.02,u1-.02,-2.2,-.02,g+4.3,g+4.3+hh,'flrtk',.45,6.)
    sheet('zg_roofd',Q,Hq,4.)
for k in MASS:                                                                   # 뒤쪽의 높은 부분: PLATEAU 윤곽과 높이
    b=[q for q in BG if q['id']==k][0];g=float(Fz(*FOOT[k].centroid.coords[0]));m=UPM[int(k)%5];hi=max(np.array(R[0])[:,2].max() for t,R in b['P']);um,vm=6.,5.6
    if hi>g+10.5:m,um,vm=(('zkb_fbei',18,22),('zkb_fgry',12,17),('zkb_fcrm',13,20.4))[int(k)%3]
    for t,R in b['P']:
        if t=='W':wallpoly(m,R,g+4.2,um,vm,g+4.2,st=4.)
        else:roofpoly('zg_roofd',R,g+4.2)
# ---------- 상점가 지붕: 낮은 물매의 철판, 도로 쪽 기둥
zc=lambda x,y:np.interp(y,[345,425],[8.7,6.4])
sheet('zg_steel',ARC,lambda x,y:zc(x,y)+.42,3.);sheet('zog_cor',ARC,zc,2.,True,.4)
c=np.array(orient(ARC).exterior.coords)
for a,b in zip(c,c[1:]):
    F=Face(a,b)
    for p,q in seg(a,b,4.):P4('zg_steel',[(*p,float(zc(*p))),(*q,float(zc(*q))),(*q,float(zc(*q))+.42),(*p,float(zc(*p))+.42)],.3)
AO_=LineString(ARC_O);AI_=LineString(ARC_I)
for t in np.arange(1.2,AO_.length-1,5.4):
    p=np.array(AO_.interpolate(t).coords[0]);q=np.array(AI_.interpolate(AI_.project(Point(p))).coords[0]);d=(q-p)/np.hypot(*(q-p));p=p+d*.55
    if DP['D3'].buffer(.7).contains(Point(p)):p=p+np.array([.35,2.3])
    z=float(Fz(*p));tube('zog_canv',[(*p,z-.1),(*p,float(zc(*p)))],.10,12);lat('zg_dark',p[0],p[1],[(.17,z-.02),(.17,z+.12),(.11,z+.16)],12);obs(Point(p).buffer(.2,quad_segs=2));bar('zog_canv',(*p,float(zc(*p))-.12),(*q,float(zc(*q))-.12),.06,8)
    m=(p+q)/2;G=Face(m-d*.7,m+d*.7);z=float(zc(*m));G.box('zg_metal',0,1.4,-.08,.08,z-.24,z-.16,'flrtk');G.h('zg_glow',.02,1.38,-.07,.07,z-.243,True);LAMPS.append((*m,z-.5,8))
for a,b,k,w in(((-110.6,346.2),(-107.2,345.4),'omo',2.7),((-102.,427.7),(-94.6,426.7),'omo',5.2),((-119.,411.),(-113.6,419.4),'omo',5.2)):
    F=Face(a,b);F=F if (F.p(F.L/2,1.,0)[1]-F.p(F.L/2,0,0)[1])*(-1 if a[1]<350 else 1)>0 or abs(F.n[1])<.05 else Face(b,a);c_=F.p(F.L/2,0,0);z=float(zc(*c_[:2]));F.pan(k,F.L/2,w,w*.15,z+(.0 if w<4 else -.18),o=.10,lit=True)
F=Face((-110.6,346.2),(-107.2,345.4));F=F if F.n[1]<0 else Face(F.b,F.a);F.pan('kin',F.L-.55,.8,.6,float(zc(-107,345))+.45,o=.08)
# ---------- 둑 쪽 골목의 붉은 기둥, 등 줄, 쓰레기통, 전봇대
WL_=LineString(WS_[1:]);nr=[]
for i,t in enumerate(np.arange(8.,WL_.length-3,13.)):
    p=np.array(WL_.interpolate(t).coords[0]);e=np.array(WL_.interpolate(t+.5).coords[0])-p;e/=np.hypot(*e);n=np.array([-e[1],e[0]]);n=n if n[0]<0 else -n;q=p+n*.45;z=float(Fz(*q));tube('zg_red',[(*q,z-.1),(*q,z+4.3)],.075,10);tube('zg_red',[(*q,z+4.1),(*(q+n*.7),z+4.25)],.03,6);lampb(q+n*.7,z+3.75,2,.17);obs(Point(q).buffer(.12,quad_segs=2));nr.append((q+n*.12,z+3.5))
for (p,z0),(q,z1) in zip(nr,nr[1:]):
    P=[(*(p+(q-p)*t),z0+(z1-z0)*t-1.9*t*(1-t)) for t in np.linspace(0,1,15)];tube('zg_dark',P,.012,4);[lampb(v,v[2]-.36,j,.125) for j,v in enumerate(P[1:-1])]
for i,t in enumerate(np.r_[np.arange(12.,24,.72),np.arange(30.,38,.72),np.arange(46,58,.74),np.arange(64.,70,.72)]):
    p=np.array(WL_.interpolate(t).coords[0]);e=np.array(WL_.interpolate(t+.5).coords[0])-p;e/=np.hypot(*e);n=np.array([-e[1],e[0]]);n=n if n[0]<0 else -n;q=p+n*.42
    if min(np.hypot(*(q-v[0])) for v in nr)<.45:continue
    z=float(Fz(*q));m=('zog_bin','zog_bin','zg_white','zkb_blue')[i%4 if i%7 else 2];lat(m,q[0],q[1],[(.22,z),(.28,z+.62),(.30,z+.64)],14);lat('zg_white' if i%3 else 'zog_bin',q[0],q[1],[(.31,z+.63),(.30,z+.69),(.12,z+.75),(.001,z+.76)],14);obs(Point(q).buffer(.31,quad_segs=2))
for i,t in enumerate((4.,27.,41.,61.)):                                          # 전봇대와 전선
    p=np.array(WL_.interpolate(t).coords[0]);e=np.array(WL_.interpolate(t+.5).coords[0])-p;e/=np.hypot(*e);n=np.array([-e[1],e[0]]);n=n if n[0]<0 else -n;q=p+n*.35;z=float(Fz(*q));tube('zg_conc',[(*q,z+h) for h in(-.1,.3,1.2,3.,5.,7.,9.6)],.15,12);obs(Point(q).buffer(.2,quad_segs=2));G=Face(q-e*.7,q+e*.7);[G.box('zg_dark',0,1.4,-.05,.05,z+h,z+h+.09,'flrtbk') for h in(8.4,9.1)];lat('zg_steel',*(q+n*.35),[(.22,z+6.9),(.22,z+7.7),(.05,z+7.75)],12);nr.append((q,z+8.5))
W4=nr[-4:]
for (p,z0),(q,z1) in zip(W4,W4[1:]):
    for j,(o,h) in enumerate(((-.5,0),(0,.05),(.5,0),(-.4,.7),(.4,.7),(.2,-1.2),(.15,-1.5))):a=p+np.array([0,o]);b=q+np.array([0,o]);tube('zg_dark',[(*(a+(b-a)*t),z0+h+(z1-z0)*t-1.4*t*(1-t)) for t in np.linspace(0,1,7)],.014 if j<5 else .03,4)
for p,z in W4:
    for j in range(5):q=p+np.array([-9.-j*1.3,(j-2)*2.6]);tube('zg_dark',[(*(p+(q-p)*t),z-.8+(-1.9)*t-1.*t*(1-t)) for t in np.linspace(0,1,6)],.013,4)
for y,x0,x1 in((347.,-77.4,-72.9),):                                             # 골목 어귀의 초록 거리 표지
    z=float(Fz((x0+x1)/2,y));P0,P1=np.array([x0+.12,y]),np.array([x1-.5,y-.6]);[tube('zg_red',[(*p,z-.1),(*p,z+4.4)],.07,10) for p in(P0,P1)];[obs(Point(p).buffer(.12,quad_segs=2)) for p in(P0,P1)]
    for a,b in((P0,P1),(P1,P0)):G=Face(a,b);G.pan('omo',G.L/2,G.L-.3,(G.L-.3)*.15,z+3.6,o=.06,lit=True)
for (a,b),z_ in((((-93.1,342.8),(-90.8,341.7)),0),(((-102.,422.6),(-104.2,419.)),0)):      # 가운데 골목 두 어귀의 작은 표지
    m=(np.array(a)+b)/2;z=float(Fz(*m));G=Face(a,b);H_=Face(b,a);[q.pan('omo',q.L/2,q.L-.1,(q.L-.1)*.15,z+2.95,o=.06,lit=True) for q in(G,H_)]
a=np.array(WL_.interpolate(33.).coords[0]);b=np.array(WL_.interpolate(35.).coords[0]);G=Face(b,a);z=float(Fz(*a));G.pan('board',1.,1.8,1.36,z+.8,o=.12,frame='zg_dark')
for x,y,an,m in((-72.4,337.6,1.2,'zkb_blk'),(-72.9,338.4,1.1,'zg_navy'),(-73.2,339.3,1.3,'zkb_blk'),(-78.6,392.6,1.4,'zkb_grn'),(-81.6,402.6,1.35,'zkb_blk')):bike(x,y,an,m);obs(LineString([(x-.6*cos(an),y-.6*sin(an)),(x+.6*cos(an),y+.6*sin(an))]).buffer(.25))
IN_=[(AW,AE),(BWs[1:],BEs[1:])]
for L_,R_ in IN_:                                                                  # 가운데 골목 위를 지나는 등 줄
    ys=np.arange(max(L_[0][1],R_[0][1])+3,min(L_[-1][1],R_[-1][1])-1,4.2)
    for i,y in enumerate(ys):
        xa=np.interp(y,[v[1] for v in L_],[v[0] for v in L_]);xb=np.interp(y,[v[1] for v in R_],[v[0] for v in R_]);z=float(Fz((xa+xb)/2,y))+3.3;P=[(xa+(xb-xa)*t,y,z-.25*t*(1-t)*4) for t in np.linspace(0,1,5)];tube('zg_dark',P,.01,4);[lampb(v,v[2]-.30,i+j,.11) for j,v in enumerate(P[1:-1])]
        LAMPS.append(((xa+xb)/2,y,z-.55,1))

# 북쪽 모퉁이의 높은 건물(2356)에 걸린 큰 광고판
b=[q for q in BG if q['id']=='2356'][0]
for t,R in b['P']:
    r=np.array(R[0])
    if t!='W' or r[:,2].max()<12:continue
    n=np.cross(r[1]-r[0],r[2]-r[0]);n/=np.linalg.norm(n)+1e-9;d=np.array([-n[1],n[0]])
    if abs(n[2])>.1:continue
    s=r[:,:2]@d;p,q=r[s.argmin(),:2],r[s.argmax(),:2];F=Face(p,q);h=r[:,2].max();print('2356 벽',np.round(F.n,1),round(F.L,1),round(h,1))
    if F.L>5.5 and (F.n[1]>.5 or F.n[0]<-.7):w=min(F.L-.6,8.);F.pan('bb0' if F.n[1]>.5 else 'bb1',F.L/2,w,w*.656,h-w*.656-.8,o=.18,lit=True);F.pan('bb1' if F.n[1]>.5 else 'bb0',F.L/2,w,w*.656,h-w*1.312-1.4,o=.18,lit=True)
