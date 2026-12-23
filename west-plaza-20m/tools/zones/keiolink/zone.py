# 게이오 남쪽 개찰구 바깥 통로 ~ 게이오몰 남쪽 홀의 넓은 계단 위. 평면·기둥·점자블록 자리는 국교성 실내지도(확인), 높이와 마감은 대부분 추정(NOTES.md)
KM=os.path.join(os.path.dirname(ZDIR),'keiomall');sys.path.insert(0,KM)
_s=open(KM+'/zone.py').read();exec(compile(_s[:_s.index('sp1={}')],'km','exec'))      # 경사 바닥, 벽, 그림 붙이기 도구
def grab(f,*names):
    """다른 구역 파일에서 함수 몇 개만 가져온다"""
    L=open(f).read().split('\n')
    for n in names:
        i=next(i for i,l in enumerate(L) if l.startswith('def '+n+'('));j=i+1
        while j<len(L) and (not L[j].strip() or L[j][0]==' '):j+=1
        exec(compile('\n'.join(L[i:j]),n,'exec'),globals())
grab(KM+'/dress.py','rcol','tac','onwall','prop','stairup');grab(KM+'/plan.py','disc','downl','tubel');grab(os.path.join(KM,'../oedo/common.py'),'patch','esc')
from zl_atlas import AL
def pl(F,k,x,y,z,w,h,mat='zl_at'):F.quad(mat,(x-w/2,y,z),(w,0,0),(0,0,h),uv=AL[k],sub=(max(1,int(w/.5)),max(1,int(h/.5))))
O0=np.array([-115.,0.]);ZK,ZH_=.60,.21;TS=[(-400,ZH_),(-58,ZH_),(-44,ZK),(400,ZK)]           # 두 바닥의 차이 0.39m는 통로의 완만한 비탈(약 2.8%)로 이음(추정)
CC,CHL,CR=2.42,2.75,2.45                                                                       # 천장: 통로는 개찰구 홀과 같음, 홀은 계단 위와 같음, 방은 추정
a_,b_=T.p((18.82,-136.6,0))[:2],T.p((22.42,-136.6,0))[:2]
COR=Polygon([a_,b_,(-98.34,-50.49),(-98.24,-51.4),(-97.75,-51.34),(-96.75,-59.3),(-97.4,-59.42),(-97.32,-59.98),(-103.1,-60.71),(-103.63,-56.83),(-104.48,-56.93),(-104.75,-55.13),(-103.19,-54.94),(-104.81,-41.09),(-103.05,-40.88)])
ST_=[(-137.11,-71.45),(-126.82,-76.87),(-123.15,-83.91)];SE=((-95.52,-77.95),(-91.32,-76.85));PW=[np.array((-137.23,-70.43)),np.array((-125.47,-74.41))]
HAL=Polygon([(-97.32,-59.98),(-97.09,-61.55),(-99.88,-71.82),(-92.96,-70.14),SE[1],SE[0],(-96.03,-75.92),(-99.14,-76.77),(-111.91,-80.28),ST_[2],ST_[1],ST_[0],PW[0],PW[1],(-125.33,-75.21),(-125.15,-75.4),(-124.44,-75.36),(-124.21,-75.23),(-124.,-75.67),(-118.77,-72.94),(-118.21,-74.02),(-104.34,-66.88),(-104.98,-65.67),(-103.64,-65.01),(-103.71,-64.81),(-102.87,-62.42),(-103.1,-60.71)])
EL=[(-137.14,-68.12),(-135.58,-67.92),(-133.82,-67.7),(-132.14,-67.48),(-131.97,-68.74),(-126.37,-68.08)]
ROOM=Polygon([*EL,(-126.21,-69.39),(-125.06,-69.25),(-124.51,-73.94),(-125.36,-74.04),(-125.49,-74.26),PW[1],PW[0],(-138.24,-70.54),(-138.64,-67.12),(-137.27,-66.9)])
assert COR.is_valid and HAL.is_valid and ROOM.is_valid
REG=dict(cor=COR,hall=HAL,room=ROOM);WMAT=dict(cor=('panelw',CC,2.),hall=('zl_wall',CHL,1.),room=('zl_wall',CR,1.))
OPEN=[LineString([a_,b_]),LineString(ST_),LineString(SE),LineString(EL)];WSEG=[]
for nm,G_ in REG.items():
    r=np.array(orient(G_).exterior.coords);oth=[g.buffer(.06) for k,g in REG.items() if k!=nm]
    for a,b in zip(r,r[1:]):
        if np.hypot(*(b-a))<.02:continue
        L=LineString([b,a]).difference(unary_union([o.buffer(.07,cap_style=2) for o in OPEN]+oth))
        for l in getattr(L,'geoms',[L]):
            if l.is_empty or l.length<.012:continue
            p,q=np.array(l.coords[0]),np.array(l.coords[-1]);d=(q-p)/l.length;p=p-d*(.08 if np.hypot(*(p-b))>.01 else 0);q=q+d*(.08 if np.hypot(*(q-a))>.01 else 0)
            m,h,um=WMAT[nm];WSEG.append((nm,p,q));tp_,tq=ut(p)[1],ut(q)[1];K_=sorted([0.,1.]+[(k-tp_)/(tq-tp_) for k in(-44,-58) if min(tp_,tq)+.02<k<max(tp_,tq)-.02]);K_=[p+(q-p)*k for k in K_]
            for s,e in zip(K_,K_[1:]):wq(m,s,e,-.02,h+.02,uvm=um)
            K_=[s+(e-s)*i/k for s,e in zip(K_,K_[1:]) for k in[max(1,int(np.hypot(*(e-s))/3.))] for i in range(k)]+[q];n=len(K_)-1
            for i in range(n):                                             # 걸레받이와 벽판 이음매. 비탈을 따라가도록 짧게 나눔
                s,e=K_[i],K_[i+1];z0,z1=zf(s),zf(e);f=np.array([d[1],-d[0]])*.012
                B.quad('mbase',(*(s+f),z0),(*(e-s),z1-z0),(0,0,.09));B.quad('mbase',(*(s+f),z0+.09),(*(e-s),z1-z0),(*(-f),0))
            if nm=='cor' and l.length>1.5:
                for x in np.arange(.9,l.length-.2,.9):c=p+d*x;F=PR.Fr(B,c,(d[1],-d[0]),zf(c));F.box('mbase',-.003,.003,-.003,0,.09,CC,'y')
# ---------- 바닥과 천장
jn=lambda *g:unary_union([q.buffer(.015,join_style=2) for q in g]).buffer(-.015,join_style=2)
ub=lambda g:affine_transform(g,[UE[0],UE[1],UN[0],UN[1],-O0@UE,-O0@UN]).bounds
for t0,t1,m in((-44,-20,'zl_flk'),(-58,-44,'zl_fls'),(-66,-58,'zl_fl')):
    g=COR.intersection(TW(box(-60,t0,90,t1)))
    if g.area<.01:continue
    b=ub(g);A_=max(t0,b[1]-.05) if t0!=-58 else t0;E_=min(t1,b[3]+.05) if t0!=-58 else t1
    Pl(b[0]-.05,b[2]+.05,A_,E_,True,.06).put(m,g,1.6,(0,0),True);Pl(b[0]-.05,b[2]+.05,A_,E_,False,.12,CC).put('zl_ceil',g,.6)
for g,h in((HAL,CHL),(ROOM,CR)):
    b=ub(g);Pl(b[0]-.05,b[2]+.05,b[1]-.05,b[3]+.05,True,.07).put('zl_fl',g,1.6,(0,0),True);Pl(b[0]-.05,b[2]+.05,b[1]-.05,b[3]+.05,False,.13,h).put('zl_ceil',g,.6)
F,L=seg((-97.32,-59.98),(-103.1,-60.71));F.o[2]=ZH_                                            # 셔터 선(확인: 실내지도): 낮은 천장의 턱과 셔터 상자, 옆 기둥
F.quad('zl_wall',(-L/2,0,CC),(L,0,0),(0,0,CHL-CC),res=.10,uvm=1.);F.quad('zl_wall',(L/2,0,CC),(-L,0,0),(0,0,CHL-CC),res=.12,uvm=1.)
F.box('msteel',-L/2,L/2,-.03,.03,CC-.03,CC+.012,'yYz')
for s in(-1,1):F.box('msteel',s*L/2-.04,s*L/2+.04,-.06,.06,0,CC,'xXyY')
# ---------- 방과 홀 사이의 벽과 열린 문 두 짝(확인: 사진. 폭과 자리는 추정)
F,L=seg(PW[0],PW[1]);s0=-L/2;d0,d1=s0+2.15,s0+5.25;HD=2.14
for a,b in((s0,d0),(d1,-s0)):
    F.quad('zl_wall',(a,-.09,0),(b-a,0,0),(0,0,CHL),res=.10,uvm=1.);F.quad('zl_wall',(b,.09,0),(a-b,0,0),(0,0,CR),res=.10,uvm=1.)
    for y in(-.09,.09):ccol(F,a,b,y,0,2.4)
    SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((a,-.09),(b,-.09),(b,.09),(a,.09),(a,-.09))]))
F.quad('zl_wall',(d0,-.09,HD),(d1-d0,0,0),(0,0,CHL-HD),res=.10,uvm=1.);F.quad('zl_wall',(d1,.09,HD),(d0-d1,0,0),(0,0,CR-HD),res=.10,uvm=1.);F.box('steel',d0,d1,-.10,.10,HD-.03,HD,'yYz')
for x,s in((d0,1),(d1,-1)):F.box('steel',min(x,x+s*.05),max(x,x+s*.05),-.11,.11,0,HD,'xXyY',res=.10);ccol(F,x,x+s*.001,-.09,0,2.2)
for x,s,k in((d0,-1,'dl'),(d1,1,'dr')):                                                        # 방 쪽으로 활짝 열려 벽에 붙은 문
    G=PR.Fr(B,F.p((x+s*.80,.09,0))[:2],F.ey[:2],ZH_);G.box('dblue',-.74,.74,-.05,-.01,.02,HD-.05,'xXyZ',res=.10);pl(G,'dr' if k=='dl' else 'dl',0,-.053,.025,1.46,2.06);G.box('steel',(.6 if s>0 else -.64),(.64 if s>0 else -.6),-.10,-.05,.95,1.08,'xXyzZ')
pl(PR.Fr(B,F.p(((d0+d1)/2,-.09,0))[:2],-F.ey[:2],ZH_),'pk',0,-.012,2.24,2.3,.475,'zl_lit')
# ---------- 방 북쪽: 에스컬레이터 세 대와 계단(자리는 확인: 실내지도. 오르는 높이 5.9m와 마감은 추정). 발치에서 보이지 않는 벽으로 막는다
n_=np.array((-139.22,-48.02))-np.array((-137.14,-68.12));n_/=np.hypot(*n_);W=PR.Fr(B,EL[0],-n_,ZH_);xw=lambda p:float((np.array(p)-np.array(EL[0]))@W.ex[:2]);yw=lambda p:float((np.array(p)-np.array(EL[0]))@W.ey[:2])
RS,e0,e1,tz=5.9,3.2,3.2+5.9/np.tan(np.radians(30)),19.6;x3,x9=xw(EL[3]),xw((-128.56,-46.92));hz=lambda y:float(np.interp(y,(e0,e1),(0,RS)));hc=lambda y:float(np.interp(y,(1.4,e1-1.8),(CR,RS+CR)))
XE=[xw(((EL[i][0]+EL[i+1][0])/2,(EL[i][1]+EL[i+1][1])/2)) for i in range(3)]
for uc in XE:esc(uc,e0,e1,0.,RS,{1:(-.115,.22),-1:(-.22,.115)})
KN=sorted({0.,e0,e1,tz,1.4,e1-1.8,6.5,10.})
y5=yw(EL[4]);patch('zl_wall',[(x3,y5,-.05),(x3,0.,-.05),(x3,0.,CR+.02),(x3,y5,CR+.02)],.12,(1.,1.));patch('zl_wall',[(x9,y5,-.05),(x9,0.,-.05),(x9,0.,CR+.02),(x9,y5,CR+.02)][::-1],.12,(1.,1.));patch('zl_ceil',[(x3,0.,CR),(x9,0.,CR),(x9,y5-.05,CR),(x3,y5-.05,CR)],.14,(.6,.6))
for p,q in zip(KN,KN[1:]):
    for x,s in((0.,1),(x3,-1),(x3,1),(x9,-1)):                                                 # 옆벽 네 장
        P_=[(x,p,min(hz(p),hz(p))-.6),(x,q,hz(q)-.6),(x,q,hc(q)+.02),(x,p,hc(p)+.02)];patch('zl_wall',P_ if s>0 else P_[::-1],.12,(1.,1.))
    for a,b in((0.,x3),(x3,x9)):patch('zl_ceil',[(a,q,hc(q)),(b,q,hc(q)),(b,p,hc(p)),(a,p,hc(p))],.14,(.6,.6))
    if q<=e0+.01 or p>=e1-.01:patch('zl_fls',[(0.,p,hz(p)-.0),(x3,p,hz(p)),(x3,q,hz(q)),(0.,q,hz(q))],.12,(1.6,1.6))
for a,b in((0.,x3),(x3,x9)):patch('zl_wall',[(a,tz,RS-.1),(b,tz,RS-.1),(b,tz,RS+CR),(a,tz,RS+CR)],.12,(1.,1.));G=PR.Fr(B,W.p(((a+b)/2,tz,0))[:2],-W.ey[:2],ZH_+RS);pl(G,'w0' if a==0 else 'w3',0,-.02,.7,3.0,1.3,'zl_lit')
n=34;rr=RS/n;run=(e1-e0+.4)/n;fy=lambda i:e0-.4+i*run                             # 계단 34단
patch('zl_fls',[(x3,y5-.02,0),(x9+.4,y5-.02,0),(x9+.4,fy(0),0),(x3,fy(0),0)],.12,(1.6,1.6));patch('zl_fls',[(x3,fy(n),RS),(x9,fy(n),RS),(x9,tz,RS),(x3,tz,RS)],.12,(1.6,1.6))
for i in range(n):
    y=fy(i);patch('zk_step',[(x3,y,i*rr),(x9,y,i*rr),(x9,y,(i+1)*rr),(x3,y,(i+1)*rr)],.14);patch('zk_step',[(x3,y,(i+1)*rr),(x9,y,(i+1)*rr),(x9,y+run,(i+1)*rr),(x3,y+run,(i+1)*rr)],.14);W.box('blackm',x3,x9,y-.004,y+.045,(i+1)*rr-.004,(i+1)*rr+.004,'yZ')
for x in(x3+.07,(x3+x9)/2,x9-.07):W.tube('steel',[(x,fy(0)-.3,.88),(x,fy(0),.92),(x,fy(n),RS+.9),(x,fy(n)+.5,RS+.9)],.022,8)
for y in np.arange(1.6,tz-.8,2.6):
    for x in(XE[0]+.9,XE[2]-.2,(x3+x9)/2-1.3,(x3+x9)/2+1.3):
        e=.58;P_=[W.p((x,y-e,hc(y-e)-.05)),W.p((x,y+e,hc(y+e)-.05))];W.B.tube('tube',P_,.022,8);c=W.p((x,y,hc(y)-.10));LAMPS.append((*c,3))
F,L=seg(EL[0],EL[3]);ccol(F,-L/2,L/2,.0,-.2,2.4);F,L=seg(EL[4],EL[5]);ccol(F,-L/2,L/2,.0,-.2,2.4);F,L=seg(EL[3],EL[4]);ccol(F,-L/2,L/2,0,-.2,2.4);F.quad('zl_wall',(-L/2,.0,0),(L,0,0),(0,0,CR),res=.10,uvm=1.)
for q in(EL[0:4],EL[4:6]):F,L=seg(q[0],q[-1]);[F.box('yellowm',x-.55,x+.55,-.36,-.32,.45,.92,'xXyYzZ') or [F.tube('yellowm',[(x+o,-.54,0),(x+o,-.34,.92),(x+o,-.14,0)],.018,8) for o in(-.55,.55)] for x in(np.linspace(-L/2,L/2,2*len(XE)+1)[1::2] if len(q)>2 else (-1.4,1.4))]
# ---------- 남동쪽 계단(자리는 확인, 단 수는 추정)
STR=dict(se=SE);CH=CHL;stairup('se',n=15,rise=.17,run=.32,h=CHL,sign='stair',mat='zl_wall',tail=3.3)
# ---------- 기둥 넷(확인: 실내지도의 자리와 굵기)
for x,y,r in((-117.49,-78.97,.535),(-123.66,-76.27,.525),(-105.39,-72.62,.36),(-111.16,-75.7,.51)):
    if r==.525:rcol(x,y,r,ZH_,CHL,'zl_wall',True)
    else:rcol(x,y,r,ZH_,CHL,'zl_wall')
    if r>.4:
        for a in(.3,.3+np.pi):h=.52;B.lathe('zl_lit',x,y,[(r+.015,ZH_+1.0),(r+.015,ZH_+1.0+1.15)],12,a0=a-h,a1=a+h,uv=AL['v0' if x<-115 else 'v1'])
# ---------- 점자블록(확인: 실내지도의 선)
tac([(-123.0,-82.95),(-94.6,-74.62),(-93.75,-76.85)]);tac([(-101.95,-34.2),(-100.2,-50.5),(-100.0,-60.2),(-101.4,-68.),(-102.3,-76.9)])
# ---------- 등
for x in(0,1):
    for t in np.arange(-34.2,-60,-2.6):
        p=np.array((-102.9 if x else -101.0,t))+np.array((.115,0))*(-(t+33.5))
        if COR.buffer(-.4).contains(Point(p)):downl(p,zf(p)+CC,k=3)
ds=np.array((-94.6+123.0,-74.62+82.95));ds/=np.hypot(*ds);dn=np.array((-ds[1],ds[0]));c0=np.array((-123.0,-82.95))
for i in range(-3,14):
    for j in range(8):
        p=c0+ds*(1.2+i*2.7)+dn*(1.0+j*2.35)
        if HAL.buffer(-.75).contains(Point(p)) and all(np.hypot(p[0]-x,p[1]-y)>1.0 for x,y,_ in((-117.49,-78.97,0),(-123.66,-76.27,0),(-105.39,-72.62,0),(-111.16,-75.7,0))):
            tubel(p,ZH_+CHL,ds,3)
            if (i+j)%2==0:q=p+ds*1.35;(PR.smoke if j%2 else PR.sprinkler)(B,*q,ZH_+CHL) if HAL.buffer(-.4).contains(Point(q)) else None
for p in((-135.8,-69.1),(-132.6,-70.2),(-129.4,-70.4),(-126.6,-71.6),(-129.,-72.2)):tubel(p,ZH_+CR,(.947,-.32),3)
LAMPS+=[(*W2(u,-t),3.02-.12,3) for u in(11.8,13.8) for t in(31.6,28.6)] if 0 else []
_A=np.array(T.p((20.3,-135.2,0))[:2]);LAMPS+=[(_A[0]+x,_A[1]+y,2.92,3) for x in(-.9,.9) for y in(0,2.6)]                    # 옆 구역 등의 빛
for a,b in zip(ST_,ST_[1:]):
    a,b=np.array(a),np.array(b);m=(a+b)/2;e=(b-a)/np.hypot(*(b-a));f=np.array((e[1],-e[0]));f=f if f@np.array((-1.,-1.))>0 else -f;LAMPS+=[(*(m+e*s*2.4+f*k),1.75,3) for s in(-1,1) for k in(1.6,4.2)]
# ---------- 안내판
def brd(p,k,face,w,z,k2=None,r=.1029,c=CHL):
    z0=zf(p);h=w*r;f=np.array(face,float);F=PR.Fr(B,p,f,z0);F.box('zk_white',-w/2-.02,w/2+.02,-.05,.05,z,z+h+.02,'xXyYzZ');pl(F,k,0,-.053,z+.01,w,h,'zl_lit');G=PR.Fr(B,p,-f,z0);pl(G,k2 or k,0,-.053,z+.01,w,h,'zl_lit')
    for a in(-w*.38,w*.38):F.tube('steel',[(a,0,z+h),(a,0,c)],.012,6)
nn=np.array((-.115,.9934));brd((-100.6,-63.4),'kg',(.05,-1),3.4,2.22,'kn');brd((-102.0,-47.),'kn',nn,2.6,2.08,'kg',c=CC);brd((-112.6,-77.7),'kn',ds,3.2,2.24,'kg');brd((-121.6,-79.0),'kg',-ds,3.0,2.26,'kn')
c=(np.array(SE[0])+np.array(SE[1]))/2;brd(c+np.array((-.24,.93))*1.5,'up',(-.24,.97),1.9,2.2,r=.2067)
# ---------- 벽 광고, 창구, 설비
def wide(k,w=2.7,z=.85,lit=True):
    def f(F):h=w*440/1016;F.box('steel',-w/2-.05,w/2+.05,-.06,0,z-.05,z+h+.05,'xXyzZ');pl(F,k,0,-.063,z,w,h,'zl_lit' if lit else 'zl_at')
    return f
def tall(k,w=.9,z=.75,lit=False):
    def f(F):h=w*484/330;F.box('steel',-w/2-.04,w/2+.04,-.035,0,z-.04,z+h+.04,'xXyzZ');pl(F,k,0,-.038,z,w,h,'zl_lit' if lit else 'zl_at')
    return f
def win(F):
    F.box('steel',-1.95,1.95,-.05,0,.90,2.10,'xXyzZ');pl(F,'win',0,-.053,.98,3.7,1.04);F.box('steel',-2.0,2.0,-.26,0,.84,.90,'xXyzZ');pl(F,'no',0,-.056,1.35,.95,.32)
Wh=sorted([(np.hypot(*(q-p)),p,q) for nm,p,q in WSEG if nm=='hall' and np.hypot(*(q-p))>3],key=lambda v:-v[0]);used=0
for L,p,q in Wh:
    south=(p[1]+q[1])/2<-76 and L>9
    n=max(1,int(L/4.4))
    for i in range(n):
        x=-L/2+L*(i+.5)/n;onwall(p,q,x,win if south and i==n//2 else wide(f'w{used%4}')) if L/n>3.2 else None;used+=1
for nm,p,q in WSEG:
    L=np.hypot(*(q-p))
    if nm=='cor' and L>7:
        n=int(L/3.4)
        for i in range(n):x=-L/2+L*(i+.5)/n;onwall(p,q,x,wide(f'w{(i*3+1)%4}',2.2,.9) if i%2==0 else tall(f'v{i%3}'))
    if nm=='room' and L>3.5:onwall(p,q,0,tall('v2'))
i=0
for nm,p,q in WSEG:
    L=np.hypot(*(q-p))
    if nm=='hall' and L>9 and i<2:i+=1;onwall(p,q,L/2-.7,lambda F:PP.place(B,'hydrant',*F.o[:2],PP.facing(*-F.ey[:2]),F.o[2],False))
# ---------- 외곽
slope_col()
OUTZ=jn(COR,HAL,ROOM);OUTZ=max(polys(OUTZ),key=lambda g:g.area)
RAISEDZ=[(ZK,False,TW(box(-60,-44,90,20)).exterior),(ZH_,False,TW(box(-60,-160,90,-58)).exterior),(ZK,True,TW(box(-60,-58,90,-44)).exterior)]
