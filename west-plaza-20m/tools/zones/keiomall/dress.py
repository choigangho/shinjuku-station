# ---------- 기둥
def sqcol(x,y,wx,wy,ang,z,h,mat='zk_stone',cap=True,pn=None):
    f=np.array([np.sin(np.radians(ang)),-np.cos(np.radians(ang))]);F=PR.Fr(B,(x,y),f,z);a,b=wx/2,wy/2
    F.box(mat,-a,a,-b,b,.16,h-.22 if cap else h,'xXyY',res=.07,uvm=1.6,collide=True)
    if cap:
        F.box(mat,-a-.05,a+.05,-b-.05,b+.05,0,.16,'xXyYZ',res=.10,uvm=1.6);F.box(mat,-a-.05,a+.05,-b-.05,b+.05,h-.22,h-.10,'xXyYz',res=.10,uvm=1.6);F.box(mat,-a-.09,a+.09,-b-.09,b+.09,h-.10,h,'xXyYz',res=.10,uvm=1.6)
    else:F.box('steel',-a-.012,a+.012,-b-.012,b+.012,0,.10,'xXyYZ',res=.12)
    SOLIDZ.append(np.array([F.p(v)[:2] for v in((-a-.05,-b-.05,0),(a+.05,-b-.05,0),(a+.05,b+.05,0),(-a-.05,b+.05,0),(-a-.05,-b-.05,0))]));return F
def rcol(x,y,r,z,h,mat='panelw',edge=False):
    B.lathe(mat,x,y,[(r,z+.12),(r,z+h)],48,res=.09,uvm=2.);B.lathe('steel',x,y,[(r-.02,z),(r-.02,z+.12),(r,z+.125)],48,res=.12);t=np.linspace(0,2*np.pi,41);SOLIDZ.append(np.array(Point(x,y).buffer(r).exterior.coords)) if edge else KCOLS.append((x,y,r,z))      # edge: 구역 끝에 붙은 기둥(검사가 바깥에서 밀지 않게)
    for a,c in zip(t,t[1:]):
        p0,p1=[x+r*np.cos(a),y+r*np.sin(a)],[x+r*np.cos(c),y+r*np.sin(c)];B.col.append(np.array([[[*p0,z],[*p1,z],[*p1,z+h]],[[*p0,z],[*p1,z+h],[*p0,z+h]]]))
    for a in np.arange(4)*np.pi/2+.4:B.box('steel',(x+r*np.cos(a),y+r*np.sin(a),z+.12),np.array([np.cos(a),np.sin(a)])*.004,np.array([-np.sin(a),np.cos(a)])*.006,h-.12)
for i,(x,y) in enumerate(HCOL):
    rcol(x,y,.935,ZS_,CHH)
    if i%2==0:                                                            # 둥근 기둥의 광고(지어낸 것)
        for a in(.9,.9+np.pi):
            h=.40;B.lathe('zk_lit',x,y,[(.95,ZS_+.95),(.95,ZS_+2.15)],12,a0=a-h,a1=a+h,uv=AK[f'ad{i//2%4}']);B.lathe('steel',x,y,[(.935,ZS_+.91),(.96,ZS_+.91),(.96,ZS_+.95),(.945,ZS_+.95)],12,a0=a-h,a1=a+h);B.lathe('steel',x,y,[(.945,ZS_+2.15),(.96,ZS_+2.15),(.96,ZS_+2.19),(.935,ZS_+2.19)],12,a0=a-h,a1=a+h)
sqcol(-164.3,-109.2,1.05,1.05,-66,ZS_,CHH,'panelw',False)
F=sqcol(-152.0,-79.33,1.26,2.0,6.7,ZS_,CHH);G=sqcol(-146.05,-77.33,1.26,1.0,6.7,ZS_,CHH)       # 입구의 살구색 돌기둥(확인: 공개 사진, 자리는 실내지도)
g=PR.Fr(B,F.p((-.63,0,0))[:2],-F.ex[:2],ZS_);pic(g,'food0',0,-.012,1.0,1.1,.63);pic(g,'tenant',0,-.012,1.75,1.1,.64)
g=PR.Fr(B,F.p((0,1.0,0))[:2],F.ey[:2],ZS_);pic(g,'map',0,-.012,1.25,1.05,.5)
g=PR.Fr(B,G.p((0,-.5,0))[:2],-G.ey[:2],ZS_);pic(g,'tenant',0,-.012,1.2,1.05,.62)
F=sqcol(-161.16,-.9,1.05,1.05,6.7,ZN,CH);G=sqcol(-167.92,-1.87,1.05,1.05,6.7,ZN,CH)
for g_,k in(((0,.525,0),'dots'),):g=PR.Fr(B,F.p(g_)[:2],F.ey[:2],ZN);pic(g,k,0,-.012,.95,.8,1.18)
g=PR.Fr(B,F.p((0,-.525,0))[:2],-F.ey[:2],ZN);pic(g,'ad2',0,-.012,.95,.8,1.18);g=PR.Fr(B,G.p((.525,0,0))[:2],G.ex[:2],ZN);pic(g,'ad0',0,-.012,.95,.8,1.18);g=PR.Fr(B,G.p((0,-.525,0))[:2],-G.ey[:2],ZN);pic(g,'tenant',0,-.012,1.1,.95,.56)
for x,y,r in((-165.1,140.1,.8),(-173.4,141.2,.6),(-166.,149.4,.6)):
    if PLZ.buffer(-r-.05).contains(Point(x,y)):rcol(x,y,r,0.,H,'gloss',True)
# ---------- 계단: 모양만 만들고 발치에서 보이지 않는 벽으로 막는다
def stairup(k,n=13,rise=.17,run=.30,h=3.0,sign='stair',mat='zk_tile',tail=1.3):
    p,q=STR[k];F,L=seg(p,q);a=L/2;D=n*run+tail;Zt=n*rise
    for i in range(n):
        y=i*run;F.quad('zk_step',(-a,y,i*rise),(L,0,0),(0,0,rise),res=.10);F.quad('zk_step',(-a,y,(i+1)*rise),(L,0,0),(0,run,0),res=.10);F.box('blackm',-a,a,y-.004,y+.045,(i+1)*rise-.004,(i+1)*rise+.004,'yZ')
    F.quad('zk_step',(-a,n*run,Zt),(L,0,0),(0,tail,0),res=.12);F.quad(mat,(-a,D,Zt),(L,0,0),(0,0,h),res=.10,uvm=1.6);y1=1.2
    for s in(-1,1):                                                        # 옆벽: 계단 모양을 덮는 다각형
        g=PR.Fr(B,F.p((s*a,0,0))[:2],-s*F.ex[:2],F.o[2]);sg=1 if s>0 else -1
        X=lambda y:-sg*y if s>0 else y
        P=Polygon([(X(0),0),(X(n*run),Zt),(X(D),Zt),(X(D),Zt+h),(X(n*run),Zt+h),(X(y1),h),(X(0),h)]).buffer(0);wpoly(g,mat,P,0,1.6,.10)
        g.tube('steel',[(X(.1),-.06,.95),(X(n*run),-.06,Zt+.90),(X(D-.2),-.06,Zt+.90)],.02,8)
    F.quad('zk_ceil',(-a,y1,h),(L,0,0),(0,-y1,0),res=.12);F.quad('zk_ceil',(-a,n*run,Zt+h),(L,0,0),(0,y1-n*run,h-Zt-h),res=.12);F.quad('zk_ceil',(-a,D,Zt+h),(L,0,0),(0,-tail,0),res=.12)
    c=F.p((0,.7,0));tubel(c[:2],F.o[2]+h,F.ex[:2],8);c=F.p((0,D-.6,0));tubel(c[:2],F.o[2]+Zt+h,F.ex[:2],8);pic(F,f'ad{len(k)%4}',0,D-.015,Zt+.9,.8,1.18)
    ccol(F,-a,a,.0,-.3,3.);w=min(2.2,L*.8);F.box('zk_white',-w/2-.02,w/2+.02,.05,.11,2.45,2.45+w*.168+.02,'xXyYzZ');pic(F,sign,0,.048,2.46,w,w*.168,'zk_lit');return F,L
for k in('s33','s161','s96','s3','s189','s164','s209','s128'):stairup(k,h=CH if k!='s128' else 2.9)
for k in('s127','s173'):                                                  # 내려가는 계단: 접이문으로 막음(추정)
    F,L=seg(*STR[k]);F.quad('zk_shw',(-L/2,.05,0),(L,0,0),(0,0,2.5),res=.08,uvm=1.92);F.quad('zk_white',(-L/2,.0,2.5),(L,0,0),(0,0,.52),res=.12);F.box('steel',-L/2,L/2,.0,.05,2.46,2.5,'yz');reveal(F,-L/2,L/2,-.02,2.5,'steel',.07);F.quad('steel',(-L/2,-.01,.002),(L,0,0),(0,.08,0));ccol(F,-L/2,L/2,.04,-.2,3.)
# 남동쪽 넓은 계단(8단, 확인: 도면의 단 수. 참 뒤는 추정)
n=8;pf=[np.array(v,float) for v in S168];pt=[np.array(v,float) for v in S168T];lp=lambda i:[a+(b-a)*i/n for a,b in zip(pf,pt)]
for i in range(n):
    a,b=lp(i),lp(i+1);z=ZS_+i*.17
    for j in(0,1):
        B.quad('zk_step',(*a[j],z),(*(a[j+1]-a[j]),0),(0,0,.17),.10);P=Polygon([a[j],a[j+1],b[j+1],b[j]]);bb=P.bounds;f=Flat(z+.17,True,(bb[0]-.05,bb[1]-.05,bb[2]+.05,bb[3]+.05),.12);f.put('zk_step',P,1.6)
        F,L=seg(a[j],a[j+1]);F.box('blackm',-L/2,L/2,-.004,.045,z+.166-F.o[2],z+.174-F.o[2],'yZ')
zl=ZS_+n*.17;bk=[pt[0]+(1.6,2.9),pt[1]+(2.2,2.4),pt[2]+(3.0,1.5)];LD=Polygon(pt+bk[::-1]).buffer(0);bb=LD.bounds;f=Flat(zl,True,(bb[0]-.05,bb[1]-.05,bb[2]+.05,bb[3]+.05),.12);f.put('zk_step',LD,1.6) if not JOIN else None      # JOIN: 참은 게이오 연결 통로 구역(z_keiolink)이 만든다
AL=unary_union([*([] if JOIN else [LD]),Polygon(pf+pt[::-1]).buffer(.0)]).buffer(.01);bb=AL.bounds;f=Flat(zl+2.75,False,(bb[0]-.05,bb[1]-.05,bb[2]+.05,bb[3]+.05),.12);f.put('zk_ceil',AL,1.6)
for a,b,m in((pf[0],pt[0],'panelw'),(pt[2],pf[2],'panelw'),*(() if JOIN else ((bk[0],bk[1],'panelw'),(bk[1],bk[2],'panelw'),(pt[0],bk[0],'panelw'),(bk[2],pt[2],'panelw')))):
    F,L=seg(a,b);F.o[2]=ZS_;F.quad(m,(-L/2,0,0),(L,0,0),(0,0,4.2),res=.11,uvm=2.)
for j in(0,1):
    F,L=seg(pf[j],pf[j+1]);F.quad('panelw',(L/2,.0,CHH),(-L,0,0),(0,0,1.2),res=.12);w=2.4
    if JOIN:                                                               # 걸어 오르는 계단: 충돌면은 비탈 하나
        F.box('zk_white',-w/2,w/2,.05,.11,2.42,2.68,'xXyYzZ');pic(F,'d4',0,.047,2.44,w-.05,(w-.05)*.0931,'zk_lit');q=[(*pf[j],ZS_),(*pf[j+1],ZS_),(*pt[j+1],zl),(*pt[j],zl)];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
        a,b=(pf[0],pt[0]) if j==0 else (pf[2],pt[2]);B.col.append(np.array([[(*a,ZS_-.1),(*b,ZS_-.1),(*b,zl+2.4)],[(*a,ZS_-.1),(*b,zl+2.4),(*a,zl+2.4)]]))
    else:ccol(F,-L/2,L/2,.0,-.2,CHH);F.box('zk_white',-w/2,w/2,.05,.11,2.42,2.86,'xXyYzZ');pic(F,'stair',0,.047,2.44,w-.05,(w-.05)*.168,'zk_lit')
    for s in np.linspace(-L/2+1,L/2-1,3):F.tube('steel',[(s,.15,.95),(s,.15,.17)],.02,8)
for c in((-131.5,-74.8),(-134.8,-72.9),(-124.8,-78.6)) if not JOIN else ((-133.,-75.0),(-125.4,-81.0)):tubel(c,zl+2.75,(.86,-.5) if c[0]<-130 else (.46,-.88),3)
if JOIN:LAMPS+=[(x,y,2.85,3) for x,y in((-131.5,-72.6),(-128.6,-74.2),(-123.9,-77.4),(-122.2,-80.6))]                    # 옆 구역 등의 빛
# ---------- 이음과 임시 벽
OUTZ=jn(*REG.values(),*WALKR)
def gseg(k):                                                              # 걷는 쪽에서 본 왼쪽·오른쪽
    p,q=GATE[k];F,L=seg(p,q)
    if not OUTZ.contains(Point(F.p((0,-.3,0))[:2])):F,L=seg(q,p)
    F.o[2]=zf((np.array(p)+np.array(q))/2);return F,L
def close(k,m='zk_shw',h=3.0):
    F,L=gseg(k);F.quad(m,(-L/2,.02,0),(L,0,0),(0,0,h if m!='zk_shw' else 2.55),res=.09,uvm=1.92,collide=True);ccol(F,-L/2,L/2,.0,-.2,h)
    if m=='zk_shw':
        F.box('zk_white',-L/2,L/2,-.05,.02,2.55,h,'yz',res=.12);n_=max(1,round(L/3.4))
        for i in range(1,n_):F.box('steel',-L/2+L*i/n_-.05,-L/2+L*i/n_+.05,-.03,.02,0,2.55,'xXy')
        F.box('steel',-L/2,L/2,-.01,.02,0,.05,'yZ')
close('annex',h=CHH);close('lum',h=CHH);close('pw');close('plzn',h=H);close('plzw',h=H)
for k,sg in(('shin1','gs'),('shin2','gs'),('shinc',''),('oedo','go')):                 # 개찰구 쪽 천장(신선 2.62m, 오에도선 2.60m)과 홀 천장(2.97m) 사이의 내림벽(확인: 공개 사진)
    F,L=gseg(k);z0=2.60 if k!='oedo' else 2.58;F.box('zk_white',-L/2,L/2,-.03,.03,z0,CHH+.01,'yYz',res=.10);w=min(3.3,L*.6)
    if not sg:continue
    F.box('zk_white',-w/2-.02,w/2+.02,-.08,-.03,z0+.01,z0+.03+w*.1056,'xXyzZ');pic(F,sg,0,-.083,z0+.02,w,w*.1056,'zk_lit')
if not JOIN:
    for k,m,h in(('shin1','zk_white',CHH),('shin2','zk_white',CHH),('shinc','zk_white',CHH),('oedo','zk_white',CHH),('keio','zk_white',3.0),('plaza','zk_white',H)):close(k,m,h)
# ---------- 남쪽 입구: 네온 간판과 들보
for a,b in zip(LS,LS[1:]):
    F,L=seg(a,b);F.box('zk_white',-L/2-.02,L/2+.02,-.09,.09,2.70,CH+.02,'xXyYz',res=.10)
for a,b,w in(((-158.4,-85.35),(-152.9,-81.35),4.4),((-151.3,-80.35),(-146.7,-78.4),3.5)):      # 네온 간판 둘(자리: 공개 사진 두 장)
    F,L=seg(a,b);h=w/12;F.box('zk_frame',-w/2,w/2,-.30,-.22,2.50,2.50+h,'xXyYzZ');pic(F,'mall',0,-.303,2.503,w-.02,h-.006,'zk_neon')
    for x in(-w*.39,0,w*.39):F.tube('blackm',[(x,-.26,2.50+h),(x,-.26,CHH)],.012,6)
# ---------- 점자블록
def tac(P_):
    """선형 점자블록: 30cm 판 위에 돌기 네 줄"""
    P_=[np.array(v,float) for v in P_]
    for a,b in zip(P_,P_[1:]):
        L=np.hypot(*(b-a));d=(b-a)/L;n_=np.array([-d[1],d[0]]);k=max(1,round(L/.3))
        for i in range(k):
            s,e=a+d*(L*i/k+.003),a+d*(L*(i+1)/k-.003);z0,z1=zf(s)+.004,zf(e)+.004;dd=(*(e-s),z1-z0)
            B.quad('zk_tac',(*(s-n_*.147),z0),dd,(*(n_*.294),0))
            for j in range(4):
                o=(-.1125+.075*j);q0=s+d*.012;q1=e-d*.012;dq=(*(q1-q0),z1-z0);w=.011
                B.quad('zk_tac',(*(q0+n_*(o-w)),z0+.005),dq,(*(n_*2*w),0));B.quad('zk_dkwd' if 0 else 'zk_tac',(*(q0+n_*(o-w-.006)),z0),dq,(*(n_*.006),.005));B.quad('zk_tac',(*(q0+n_*(o+w)),z0+.005),dq,(*(n_*.006),-.005))
tac([W2(.92,-79.5),W2(.92,-76),W2(.92,-43),W2(.92,-9),W2(.92,1.2),W2(.92,37.5),(-167.9,42.2)]);tac([W2(.92,1.2),(-160.6,1.35),(-155.3,4.9)]);tac([(-167.9,42.2),(-149.6,44.3)]);tac([W2(.92,-4.3),(-171.8,-5.6),(-181.,-6.3)])
p0=W2(.92,-79.5);tac([p0,(-152.2,-93.2)]);tac([(-165.9,-98.6),(-152.2,-93.2),(-127.8,-83.9)]);tac([(-165.9,-98.6),(-164.5,-115.),(-163.5,-122.5)]);tac([(-167.9,42.2),(-169.0,54),(-172.4,88),(-172.2,96)]);tac([(-172.2,96),(-167.5,112),(-168.3,131),(-167.,147)])
# ---------- 매단 안내판과 현수막
def board(p,k,face,w=3.0,h=None,z=2.45,mat='zk_lit',k2=None,ratio=.0931):
    z0=zf(p);h=h or w*ratio;f=np.array(face,float);F=PR.Fr(B,p,f,z0);F.box('zk_white',-w/2-.02,w/2+.02,-.05,.05,z,z+h+.02,'xXyYzZ')
    pic(F,k,0,-.053,z+.01,w,h,mat);G=PR.Fr(B,p,-f,z0);pic(G,k2 or k,0,-.053,z+.01,w,h,mat)
    for a in(-w*.38,w*.38):F.tube('steel',[(a,0,z+h),(a,0,CH+(.02 if 1 else 0))],.012,6)
board(W2(-.6,-79.6),'d1',-UN,3.2,k2='d2');board(W2(-.6,-50.),'d2',UN,3.0,k2='d1');board(W2(-.6,-7.2),'d1',-UN,3.2,k2='d3');board(W2(-.6,33.5),'d4',-UN,3.0,k2='d2');board((-170.6,-2.9),'wc',UE,1.7,ratio=.211,k2='d3');board((-157.7,41.8),'d4',-UE,3.0,k2='d2');board((-172.0,72.),'d1',-UN,3.0,k2='d2');board((-153.,-90.),'d2',UN,3.4,k2='d1',z=2.40);board((-163.7,-118.5),'d1',(.25,-1),3.2,k2='d5',z=2.40);board((-139.8,-87.6),'d4',(-.9,-.35),3.2,k2='d3',z=2.40);board((-168.,105.),'d2',UN,3.4,k2='d1',z=2.38)
for i,t in enumerate((-66,-57.5,-33,-20,4.5,10.5,20.,29.5)):board(W2(-.65,t),f'ban{i%2}',-UN,1.55,.57,2.32,'zk_at')
# ---------- 벽 광고와 설비
def onwall(p,q,x,fn):F,L=seg(p,q);fn(PR.Fr(B,F.p((x,0,0))[:2],-F.ey[:2],zf(F.p((x,0,0))[:2])))
def adf(k,w=.92,z=.72,lit=True):
    def f(F):h=w*680/460;F.box('steel',-w/2-.05,w/2+.05,-.05,0,z-.05,z+h+.05,'xXyzZ');pic(F,k,0,-.053,z,w,h,'zk_lit' if lit else 'zk_at')
    return f
def prop(n,p,f,z=None,solid=True):
    z=zf(p) if z is None else z;PP.place(B,n,p[0],p[1],PP.facing(*f),z,True)
    if solid:
        m0,m1=PP.INFO[n]['min'],PP.INFO[n]['max'];F=PR.Fr(B,p,f,z);SOLIDZ.append(np.array([F.p((a,b,0))[:2] for a,b in((m0[0],m0[1]),(m1[0],m0[1]),(m1[0],m1[1]),(m0[0],m1[1]),(m0[0],m0[1]))]))
E1,E0=(-161.07,-4.72),(-157.89,-31.83)                                     # 동쪽 긴 타일 벽: 북쪽 끝, 남쪽 끝
for i,x in enumerate(np.arange(-12.,12.1,4.0)):onwall(E1,E0,x,adf(f'ad{i%4}') if i!=3 else (lambda F:(adf('bigmap',1.0)(F))))
L_=[(p,q) for nm,p,q in WSEG if nm=='pas' and np.hypot(*(q-p))>6]
for p,q in L_:
    L=np.hypot(*(q-p))
    for i,x in enumerate(np.arange(-L/2+2.5,L/2-2,6.5)):onwall(p,q,x,adf(f'ad{(i*3+1)%4}'))
for p,q in[(p,q) for nm,p,q in WSEG if nm=='hall' and np.hypot(*(q-p))>5]:
    L=np.hypot(*(q-p))
    for i,x in enumerate(np.arange(-L/2+1.6,L/2-1,3.6)):onwall(p,q,x,adf(f'ad{(i+2)%4}',1.0))
for p,q in[(p,q) for nm,p,q in WSEG if nm=='cross' and np.hypot(*(q-p))>4.4]:
    L=np.hypot(*(q-p))
    for i,x in enumerate(np.arange(-L/2+2.2,L/2-1.4,4.6)):onwall(p,q,x,adf(f'ad{(i*3)%4}'))
for p,q in[(p,q) for nm,p,q in WSEG if nm=='plz' and np.hypot(*(q-p))>5]:
    L=np.hypot(*(q-p));onwall(p,q,0,adf('bigmap',1.1));[onwall(p,q,s*L*.3,adf(f'ad{1+s}')) for s in(-1,1)]
F,L=seg((-173.5,-.2),(-168.46,.39))                                       # 화장실 입구(안은 만들지 않음)
for x,c in((-1.2,0),(1.1,1)):
    F.box('zk_frame',x-.5,x+.5,-.012,0,0,2.15,'xXyZ');F.quad('zk_white',(x-.43,-.014,0),(.86,0,0),(0,0,2.08),res=.12);F.lathe('steel',x+.32,-.05,[(.0,1.0),(.02,1.0),(.02,1.03),(.0,1.03)],10)
pic(F,'wc',0,-.02,2.3,1.6,.34,'zk_lit');F,L=seg((-173.15,-3.18),(-173.5,-.2));F.box('zk_white',-1.2,1.2,-.05,0,.9,2.3,'xXyzZ',res=.12);pic(F,'food1',0,-.052,1.0,2.1,1.19,'zk_lit')
w_=(np.array((-172.72,-6.44))-np.array((-166.97,-5.77)));w_/=np.hypot(*w_);nw=np.array([w_[1],-w_[0]]);nw=nw if nw[1]>0 else -nw
for i,k in enumerate(('vending_red','vending_white','vending_red')):prop(k,np.array((-167.9,-5.88))+w_*(i*1.06)+nw*.46,nw)
prop('bins_3',np.array((-167.9,-5.88))+w_*3.9+nw*.36,nw)
prop('locker_8',(-176.55,71.32-.45),(.05,-1));prop('locker_6',(-170.7,-51.24+.42) if 0 else (-168.55,-51.02+.42),(-.117,.993))
_done=0
for nm,p,q in WSEG:                                                       # 소화전, 소화기
    L=np.hypot(*(q-p))
    if L>4 and nm in('cross','hall') and _done<4:_done+=1;onwall(p,q,L/2-.7,lambda F:PP.place(B,'hydrant',*F.o[:2],PP.facing(*-F.ey[:2]),F.o[2],False))
for i,t in enumerate(np.arange(-78,37,4.15)):                             # 천장 설비
    for u,fn in((-1.9 if i%2 else .9,PR.smoke),(-2.95,PR.sprinkler),(1.45,PR.sprinkler)):
        p=W2(u,t+2.9 if fn is PR.sprinkler else t+.6)
        if MALL.buffer(-.2).contains(Point(p)) and not any(P.buffer(.1).contains(Point(p)) for P,_ in cof) and not cove.buffer(.1).contains(Point(p)):fn(B,*p,zf(p)+CH)
    if i%3==0:
        p=W2(-.65,t+.35)
        if not any(P.buffer(.2).contains(Point(p)) for P,_ in cof):PR.speaker(B,*p,zf(p)+CH)
    if i%5==2:p=W2(1.35,t-.3);PR.cctv(B,*p,zf(p)+CH) if MALL.buffer(-.2).contains(Point(p)) and not any(P.buffer(.1).contains(Point(p)) for P,_ in cof) else None
for x in np.arange(-172,-126,4.8):
    for y in np.arange(-128,-76,4.8):
        p=(x+1.1,y+.7)
        if HS.buffer(-.4).contains(Point(p)) and all(np.hypot(p[0]-a,p[1]-b)>1.1 for a,b in HCOL):PR.sprinkler(B,*p,ZS_+CHH);PR.smoke(B,p[0]+1.3,p[1]+.9,ZS_+CHH) if HS.buffer(-.4).contains(Point(p[0]+1.3,p[1]+.9)) else None
for p,f in((W2(-.6,37.2),-UN),((-179.5,-5.7),(1,0)),((-165.,-92.),(1,0)),((-156.3,4.7),(-.9,-.4))):
    F=PR.Fr(B,p,f,zf(p)+2.62);F.box('plastic',-.20,.20,-.03,.03,0,.32,'xXyYzZ')
    for g in(F,PR.Fr(B,p,-np.array(f,float),zf(p)+2.62)):pic(g,'exit',0,-.033,.01,.36,.30,'zk_lit')
    F.tube('steel',[(0,0,.32),(0,0,.38)],.012,6)
# 북쪽 끝의 돌 문틀(확인: 사진, 치수 추정)
p,q=np.array((-171.36,38.2)),np.array((-165.46,38.89));F,L=seg(p,q)
for s in(-1,1):F.box('zk_stone',s*L/2-.16,s*L/2+.16,-.22,.22,0,CH,'xXyY',res=.08,uvm=1.6,collide=True);SOLIDZ.append(np.array([F.p((s*L/2+a,b,0))[:2] for a,b in((-.16,-.22),(.16,-.22),(.16,.22),(-.16,.22),(-.16,-.22))]))
F.box('zk_stone',-L/2,L/2,-.20,.20,2.56,CH,'yYz',res=.08,uvm=1.6)
# ---------- 광장 서쪽의 찻길 구멍: 난간과 건너편(추정)
V_=[(-178.78,98.59),(-171.9,112.14),(-172.7,130.67),(-175.,134.4)]
for a,b in zip(V_,V_[1:]):
    F,L=seg(a,b);F.box('granite',-L/2-.08,L/2+.08,.0,.28,0,1.10,'yYZ',res=.10,uvm=2.);ccol(F,-L/2,L/2,0,-.2,2.9);F.box('zk_ceil',-L/2-.08,L/2+.08,.0,.5,H,4.45,'yzY',res=.12);F.tube('steel',[(-L/2,.14,1.20),(L/2,.14,1.20)],.03,10)
    for x in np.arange(-L/2+.6,L/2,1.8):F.box('steel',x-.02,x+.02,.12,.16,1.10,1.18,'xXyY')
VO=space(-190,120);b=VO.bounds;f=Flat(-2.6,True,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.3);f.put('asphalt',VO,2.);f=Flat(4.4,False,(b[0]-.1,b[1]-.1,b[2]+.1,b[3]+.1),.5);f.put('zk_sky',VO,2.)
r=np.array(orient(VO).exterior.coords)
for a,b in zip(r,r[1:]):
    far=not LineString(V_+[(-178.92,140.75)]).buffer(.4).contains(LineString([a,b]).centroid);B.quad('concrete',(*b,-2.6),(*(a-b),0),(0,0,7.0 if far else 2.6),.2,2.)
RAISEDZ=[(ZN,False,TW(box(-60,-9,40,52)).exterior),(ZS_,False,TW(box(-60,-160,60,-43)).exterior),(0.,False,TW(box(-60,88,60,180)).exterior),(ZN,True,TW(box(-60,-43,40,-9)).exterior),(ZN,True,TW(box(-60,52,40,88)).exterior)]
if os.environ.get('DBG'):print({k:round(v.area,1) for k,v in REG.items()})

if os.environ.get('DBG'):
    for c in((-163.5,-87),(-165.8,38.3),(-171,45.3)):
        q=Point(c).buffer(1.3);print('자리',c);[print('  구역',k,[tuple(round(float(v),2) for v in p) for p in g.exterior.coords if q.contains(Point(p))]) for k,g in REG.items() if g.intersects(q)];[print('  벽',nm,p.round(2),e.round(2)) for nm,p,e in WSEG if LineString([p,e]).intersects(q)]
