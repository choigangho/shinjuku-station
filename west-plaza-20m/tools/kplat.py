# 게이오선 승강장(지하 2층): 서쪽부터 3번선, 내리는 승강장, 2·1번선. 실내지도에 이 층이 없어 사진 열 곳(2017-01)으로 계산했다
# 기둥은 위층과 같은 격자. 승강장 끝·벽 자리는 사진의 방위와 내려본 각도로 계산(오차 약 0.3m), 깊이(계단 28단)·남쪽 끝·선로 바닥은 추정
from tex8 import A8
# 남쪽(t -42부터)은 승강장이 휘어 있다: 승강장 끝 형광등 다섯 줄이 지나는 u. 사진 열세 곳을 함께 맞춘 계산값(t -160부터 -40까지 5m마다, 오차 약 0.15m)
CURVE={'S3':[4.20,3.93,3.66,3.39,3.12,2.85,2.58,2.32,2.05,1.78,1.47,1.05,0.50,-0.15,-0.84,-1.58,-2.32,-3.07,-3.79,-4.48,-5.13,-5.71,-6.17,-6.48,-6.64],
 'SW':[8.15,7.88,7.61,7.34,7.07,6.80,6.53,6.25,5.97,5.70,5.41,5.03,4.46,3.80,3.10,2.37,1.63,0.89,0.16,-0.53,-1.17,-1.74,-2.21,-2.56,-2.81],
 'SE':[10.98,10.67,10.36,10.05,9.73,9.41,9.07,8.71,8.32,7.90,7.46,7.02,6.59,6.19,5.79,5.42,5.09,4.79,4.53,4.28,4.04,3.80,3.55,3.34,3.23],
 'S2':[15.13,14.81,14.50,14.20,13.88,13.56,13.22,12.85,12.46,12.04,11.61,11.18,10.75,10.35,9.95,9.56,9.20,8.90,8.66,8.45,8.23,7.98,7.72,7.48,7.38],
 'S1':[19.52,19.53,19.53,19.53,19.53,19.50,19.44,19.35,19.23,19.12,19.01,18.91,18.82,18.72,18.62,18.51,18.33,17.92,17.43,16.94,16.49,16.15,15.97,15.84,15.73],}
from scipy.interpolate import CubicSpline
_K=np.arange(-160,-39.9,5.);_CS={k:CubicSpline(_K,v,bc_type='natural') for k,v in CURVE.items()};_X=np.array([-6.64,-2.86,3.21,7.39,15.66]);THI=-57.   # THI: 이 남쪽은 천장이 2.87m로 낮다(사진)
def wu(u,t):
    """곧은 u를 휘어진 자리로"""
    if t>-40 or u<=-17.4:return u
    q=max(t,-160.);y=np.array([float(_CS[k](q))+(t-q)*float(_CS[k](-160.,1)) for k in('S3','SW','SE','S2','S1')])-_X;return u+float(np.interp(u,_X,y))*min(1.,(-40-t)/6)
def wh(h,t):return float(np.interp(h,[2.5,3.2,3.42,3.8],[2.5,2.77,2.99,3.8])) if t<THI+5e-4 and 2.5<h<3.8 else h
class Bend(PR.Fr):
    """곧은 좌표로 적은 것을 휘어진 승강장에 맞춰 놓는다"""
    def p(s,v):return PR.Fr.p(s,(wu(v[0],v[1]),v[1],wh(v[2],v[1])))
    def quad(s,mat,o,du,dv,uv=None,res=None,uvm=1.,sub=None,collide=False):
        o,du,dv=(np.asarray(k,float) for k in(o,du,dv));q=s.p(o);s.B.quad(mat,q,s.p(o+du)-q,s.p(o+dv)-q,res and (res*1.35 if o[1]<-42 else res),uvm,uv,collide,sub)
T=PR.Fr(B,KO2,KS,PF);W=Bend(B,KO2,KS,PF)                                            # T: u 동쪽, t 북쪽, h 승강장 바닥에서 위로. W: 같은 좌표를 휘어진 승강장에 맞춘 것
def wd(u,t,v):
    """그 자리에서 끝선 방향에 맞춰 돌린 방향(2D)"""
    k=wu(u,t+.5)-wu(u,t-.5);n=(KN_+KE*k)/np.hypot(1,k);e=np.array([n[1],-n[0]]);v=np.asarray(v,float);return e*(v@KE)+n*(v@KN_)
CH=3.30;TS2,TWS,TE,TN2=-161.5,-160.6,42.5,49.;TSX=-178.;T3S=-152.                                       # 천장 높이, 모형의 남쪽 끝, 걷는 곳의 남쪽 끝, 선로 끝, 북쪽 벽
E3,E0W,E0E,E2,E1,UW=-6.30,-3.20,3.55,7.05,16.0,19.5                                # 승강장 끝선 다섯과 동쪽 벽
S1_,S2_=-13.5,-17.5;HU,HT0,HT1=-23.5,-1.,13.                                       # 3번선 서쪽 벽(북·남), 서쪽 홀
def wb(a,b,c,d):
    t=np.r_[np.arange(c,min(d,-38.),2.),d] if c<-40 else np.array([c,d]);return Polygon([W.p((b,q,0))[:2] for q in t]+[W.p((a,q,0))[:2] for q in t[::-1]])
def tb(a,b,c,d):return Polygon([T.p((x,y,0))[:2] for x,y in((a,c),(b,c),(b,d),(a,d))])
# 3번선 남쪽의 서쪽 벽(사진으로 계산). -13.55,-70.6 앞의 움푹한 곳에는 직원용 경사로
W3=[(S2_,-42.),(S2_,-50.),(-15.9,-54.8),(-14.5,-57.1),(-13.45,-60.),(-13.55,-64.3),(-16.4,-64.3),(-16.4,-70.6),(-13.57,-70.6),(-10.2,-73.),(-9.15,-77.1),(-8.5,-80.4),(-7.66,-82.6),(-7.1,-85.3),(-7.2,-92.8),(-6.9,-93.),(-6.9,-104.7),(-6.7,-105.9),(-7.1,-111.8),(-4.1,-118.1),(-2.85,-118.7),(-2.3,-124.8),(-.77,-126.2),(-.77,T3S)]
def P2z(polys_):return unary_union(polys_).buffer(.01,join_style=2).buffer(-.01,join_style=2)
P3=P2z([wb(S1_,E3,-24,TN2),tb(S2_,E3,-42.,-22.3),Polygon([T.p((*q,0))[:2] for q in W3]+[W.p((E3,t,0))[:2] for t in np.arange(T3S,-41.9,2.)]),wb(-19.6,S2_,-36,-26),wb(HU,S1_,HT0,HT1),wb(-18.,-16.15,-20.5,HT0)]);P0=wb(E0W,E0E,TS2,TN2);P1=P2z([wb(E2,E1,TS2,TN2),Polygon([W.p((E2,TS2,0))[:2],T.p((15.3,-165.6,0))[:2],T.p((17.6,-165.6,0))[:2],W.p((E1,TS2,0))[:2]])]);NH=wb(S1_,UW,TE,TN2)
HALL=P2z([wb(HU,S1_,HT0,HT1),wb(-18.,-16.15,-20.5,HT0),tb(S2_,-13.2,-50,-22.3),wb(-19.6,S2_,-36,-26)])      # 색 판이 섞인 바닥
ALLP=P2z([P3,P0,P1,NH]);LIM=tb(-40,40,-166,TN2+1);NEAR=tb(-40,40,-40,TN2+1);FAR=tb(-40,40,-170,-40);bb=lambda g:g.buffer(.1).bounds
for g in(P3,P2z([P0,NH]),P1.difference(NH)):
    for reg,rs in((NEAR,.10),(FAR,.16)):
        q=g.intersection(reg);f_=Flat(PF,True,bb(q),rs);f_.put('bfloor',q.difference(HALL),3.6,True);h_=q.intersection(HALL)
        if h_.area>.1:f_.put('bhall',h_,3.6,True)
SLOT=[kr(min(a[0],b[0])-.05,max(a[1],b[1])+.05,TN,TS_) for a,b in zip(US,LS)]
CEIL_=P2z([P3,P0,P1,NH,wb(-16.15,S1_,-22.3,-12.4)]).difference(unary_union([SHAFT,tb(-.78,1.,-125.5,-119.4),tb(14.39,15.76,-125.5,-119.4),tb(16.87,18.8,-144.7,-136.28)]))
for reg,rs,h_ in((tb(-40,40,THI,TN2+1),.12,CH),(tb(-40,40,-170,THI),.20,wh(CH,-60.))):q=CEIL_.intersection(reg);f_=Flat(PF+h_,False,bb(q),rs);f_.put('bceil',q,2.4)
def seg(mat,u0,u1,t0,t1,h0,h1,faces,step=4.,res=None,**k):
    if t0<THI-.01 and t1>THI+.01:seg(mat,u0,u1,THI+.001,t1,h0,h1,faces,step,res,**k);t1=THI
    n=max(1,int(round((t1-t0)/step)))
    for i in range(n):W.box(mat,u0,u1,t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n,h0,h1,faces,res=res,**k)
def wall(u0,t0,u1,t1,mat='panelw',h0=0.,h1=CH,res=.12,uvm=2.,col=True,step=9.):
    """북쪽으로 갈 때 동쪽을 보는 벽"""
    L=np.hypot(u1-u0,t1-t0);n=max(1,int(round(L/step)));d=np.array([u1-u0,t1-t0])/n
    for i in range(n):W.quad(mat,(u0+d[0]*i,t0+d[1]*i,h0),(*d,0),(0,0,h1-h0),res=res,uvm=uvm)
    if col:solidq(W.p((u0,t0,0))[:2],W.p((u1,t1,0))[:2],PF,PF+2.6)
# ---------- 바깥벽
G8=.0
for a in((S2_,-50,S2_,-36),(S2_,-36,-19.6,-36),(-19.6,-36,-19.6,-26),(-19.6,-26,S2_,-26),(S2_,-26,S2_,-22.3),(S2_,-22.3,-16.05,-22.3),(-16.05,-22.3,-16.05,-12.4),(-13.6,-22.3,S1_,-22.3),(S1_,-22.3,S1_,HT0),(-18.,-20.5,-18.,HT0),
 (-18.,HT0,HU,HT0),(S1_,HT0,-16.15,HT0),(HU,HT0,HU,HT1),(HU,HT1,S1_,HT1)):wall(*a)
wall(-16.15,HT0,-16.15,-20.5,h1=CH);wall(-13.6,-12.4,-13.6,-22.3,h1=CH);wall(-16.15,-20.5,-18.,-20.5,h1=CH) if 0 else None
wall(S1_,HT1,S1_,TN2,'bbrown');wall(S1_,TN2,UW,TN2,'plaster');wall(UW,TN2,UW,TE,'plaster');
for p_ in np.arange(TE,-40,-9.):wall(UW,p_,UW,max(p_-9.,-40),'bwall',-1.15,3.78,res=.16,col=False)
for p_ in np.arange(-40,TSX+.1,-3.):W.quad('bwall',(UW,p_,-1.15),(0,-3.,0),(0,0,4.93),res=.16,uvm=2.)
for (a,b),(c,d) in zip(W3[1:],W3[2:]):
    L_=np.hypot(c-a,d-b);k_=max(1,int(round(L_/6)));e_=np.array([c-a,d-b])/k_;[T.quad('panelw',(a+e_[0]*(i+1),b+e_[1]*(i+1),0),(*-e_,0),(0,0,CH),res=.12,uvm=2.) for i in range(k_)];solidq(T.p((a,b,0))[:2],T.p((c,d,0))[:2],PF,PF+2.6)
W.quad('bcave',(E0W,TS2,-1.15),(E0E-E0W,0,0),(0,0,1.15)) if 0 else None
W.quad('bcave',(UW+.5,TSX,-1.15),(-UW-12.,0,0),(0,0,5.6),sub=(12,3));T.quad('panelw',(wu(E3,T3S),T3S,0),(-wu(E3,T3S)-.77,0,0),(0,0,CH),res=.14,uvm=2.);solidq(T.p((-.8,T3S,0))[:2],W.p((E3,T3S,0))[:2],PF,PF+2.6);W.quad('bwall',(E3-.5,TSX,-1.15),(0,T3S-TSX,0),(0,0,5.5),sub=(8,4))
# ---------- 선로: 바닥, 레일, 승강장 옆면, 천장 보
TRK=[(E3,E0W),(E0E,E2),(E1,UW)]
for k,(a,b) in enumerate(TRK):
    c=(a+b)/2 if k<2 else a+1.6
    for t0,t1,top in(((TSX,-21.2,4.26),(-21.2,-3.6,3.30),(-3.6,28.,4.26),(28.,TE,3.76)) if k<2 else ((TSX,TE,3.76),)):      # 구멍 사이의 선로 위는 낮은 판(사진)
        n=max(1,int((t1-t0)/(10 if t0>-60 else 4)))
        for i in range(n):
            p,q=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n;W.quad('ballast',(a-.6,p,-1.15),(b-a+(1.2 if k<2 else .6),0,0),(0,q-p,0),res=.25);W.quad('bcave2',(a-.6,q,top),(b-a+(1.2 if k<2 else .6),0,0),(0,p-q,0),res=.22)
        for t in np.arange(t0+1.1,t1,2.31) if top>3.4 else []:W.box('bcave',a-.6,b+(.6 if k<2 else 0),t-.30,t+.30,top-.44,top,'yYz')
    if k<2:W.quad('bcave',(a-.6,28.,3.76),(b-a+1.2,0,0),(0,0,.5));W.quad('bwall',(a-.6,-3.6,3.3),(b-a+1.2,0,0),(0,0,.96)) if 0 else W.quad('bwall',(b+.6,-3.6,3.3),(-b+a-1.2,0,0),(0,0,.96));W.quad('bwall',(a-.6,-21.2,3.3),(b-a+1.2,0,0),(0,0,.96))
    for s in(-.686,.686):seg('rail',c+s-.035,c+s+.035,TSX,TE-1.,-1.05,-.90,'xXZ',3.)
    for t in np.arange(TSX,TE-1,.65):W.box('bcave',c-1.1,c+1.1,t-.11,t+.11,-1.15,-1.05,'yYZ')
    for u,s in((a,-1),(b,1))[:2 if k<2 else 1]:                                     # 승강장 밑: 얇은 바닥판과 안으로 들어간 벽, 받침 기둥
        f='X' if s<0 else 'x';seg('bwall',min(u,u+s*.6),max(u,u+s*.6),TS2,TE,-.24,-.002,f+'z',3.);seg('bcave2',min(u+s*.6,u+s*.62),max(u+s*.6,u+s*.62),TS2,TE,-1.15,-.24,f,3.)
        for t in np.arange(TS2,TE,2.4):W.box('dback',min(u+s*.12,u+s*.26),max(u+s*.12,u+s*.26),t-.07,t+.07,-1.15,-.24,'xXyY')
        sl=.42;V0=lambda p,q:np.array([W.p((u,p,CH)),W.p((u,q,CH)),W.p((u-s*sl,q,CH+.46)),W.p((u-s*sl,p,CH+.46))])
        for p,q in [(p_,min(p_+2.5,e_)) for s_,e_ in (((TS2,THI),(THI+.001,-21.2),(-3.6,TE)) if k<2 else ((TS2,THI),(THI+.001,TE))) for p_ in np.arange(s_,e_-.01,2.5)]:V=V0(p,q);nn=W.d((-s*.74,0,-.67));B.addfix('panelw',V,np.tile(nn,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]]);W.quad('bcave2',(u-s*sl,q if s>0 else p,CH+.45),(0,(p-q) if s>0 else (q-p),0),(0,0,.56),sub=(3,1));nn=-nn;B.addfix('bcave2',V,np.tile(nn,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    wall(a-.0,TE,b+.0,TE,'bwall',-1.15,0,.2,col=False);W.box('yellowm',c-1.0,c+1.0,TE-1.5,TE-1.1,-.75,-.35,'xXyYZz');W.box('blackm',c-.8,c-.6,TE-1.52,TE-.3,-1.1,-.4,'xXyYZ');W.box('blackm',c+.6,c+.8,TE-1.52,TE-.3,-1.1,-.4,'xXyYZ')
    W.quad('bcave',(b,TE,3.3),(a-b,0,0),(0,0,.46)) if 0 else W.quad('panelw',(a,TE,CH),(b-a,0,0),(0,0,.46))
    for zz in(1.0,.55,.1):W.tube('steel',[(a-.0,TE+.12,zz),(b+.0,TE+.12,zz)],.02,8)
    for u in np.linspace(a,b,5):W.tube('steel',[(u,TE+.12,0),(u,TE+.12,1.0)],.02,8)
    solidq(W.p((a-.1,TE+.12,0))[:2],W.p((b+.1,TE+.12,0))[:2],PF,PF+1.8)
seg('bwall',UW-.18,UW,TSX,TE,-1.15,-.10,'xZ',3.)                                      # 동쪽 벽 아래 턱
# ---------- 천장의 검은 홈과 둥근 등, 승강장 끝의 두 줄 형광등
def bdisc(u,t):
    if any(q.buffer(.35).contains(Point(W.p((u,t,0))[:2])) for q in SHG):return
    c=W.p((u,t,CH-.004))
    if not CEIL_.buffer(-.35).contains(Point(c[:2])):return
    B.lathe('trim',c[0],c[1],[(.15,c[2]),(.15,c[2]-.014),(.115,c[2]-.014)],18);k=np.linspace(0,2*np.pi,15)[:-1];V=np.c_[c[0]+.115*np.cos(k),c[1]+.115*np.sin(k),np.full(14,c[2]-.012)];B.addfix('lamp',np.r_[V,[[c[0],c[1],c[2]-.012]]],np.tile([0,0,-1.],(15,1)),np.zeros((15,2)),[[i,(i+1)%14,14] for i in range(14)]);LAMPS.append((c[0],c[1],c[2]-.03,1))
SHG=polys(SHAFT);TC=lambda k:-1.76-6.93*k                                            # 기둥 줄의 t
def groove(p,q,w=.26):
    p,q=np.array(p,float),np.array(q,float);n_=max(1,int(abs(q[1]-p[1])/2.5));R_=[p+(q-p)*i/n_ for i in range(n_+1)];L=[x for x in[LineString([W.p((*a,0))[:2],W.p((*b,0))[:2]]).intersection(CEIL_.buffer(-.02)) for a,b in zip(R_,R_[1:])] if not x.is_empty];L=[y for x in L for y in getattr(x,'geoms',[x])]
    for l in L:
        if l.geom_type!='LineString' or l.length<.2:continue
        a,b=np.array(l.coords[0]),np.array(l.coords[-1]);d=b-a;m=np.array([-d[1],d[0]])/np.hypot(*d)*w/2;B.quad('kstrip',(*(a+m),PF+wh(CH,((a+b)/2-KO2)@KN_)-.003),(*d,0),(*(-2*m),0),None,sub=(max(1,int(l.length/1.2)),1))
for u in(-11.0,-8.6,-1.0,1.4,9.0,11.4,14.0):groove((u,TS2+.05),(u,TN2),.16)
for k in np.arange(-7,23,.5):
    t=TC(k)
    if t>TN2-.4 or t<TS2:continue
    for a,b in((HU,E3-.5),(E0W+.5,E0E-.5),(E2+.5,UW if t>TE else E1-.5)):groove((a,t),(b,t))
    for u in((-15.6,-12.4,-7.6) if t<-22 else (-21.5,-18.4,-15.4,-12.2,-7.6) if HT0<t<HT1 else (-12.2,-7.6))+(-2.3,2.6,8.0,12.6)+((-4.8,5.3,17.5) if t>TE else ()):bdisc(u,t)
for u,s in((E3,-1),(E0W,1),(E0E,-1),(E2,1),(E1,-1)):
    c=u+s*.34;seg('kstrip',c-.17,c+.17,TS2,TE,CH-.006,CH,'z',3.)
    for t in np.arange(TS2+.3,TE-.3,2.5):
        if t<THI<t+2.45:continue
        if u==E3 and t<T3S:continue
        for o in(-.075,.075):W.box('tube',c+o-.026,c+o+.026,t,t+2.42,CH-.055,CH-.010,'xXyYz')
        if t>-1e3:p=W.p((c,t+.6,CH-.07));LAMPS.append((*p,8));p=W.p((c,t+1.85,CH-.07));LAMPS.append((*p,8))
        else:p=W.p((c,t+1.2,CH-.07));LAMPS.append((*p,3))
# 계단 옆 통로의 천장등(사진)
for u,t0,t1 in((-12.72,-21.5,-3.2),(-7.55,-19.5,-5.5)):
    seg('kstrip',u-.17,u+.17,t0,t1,CH-.006,CH,'z',4.)
    for t in np.arange(t0+.1,t1-2.3,2.5):
        for o in(-.075,.075):W.box('tube',u+o-.026,u+o+.026,t,t+2.42,CH-.055,CH-.010,'xXyYz')
        for q in(.6,1.85):LAMPS.append((*W.p((u,t+q,CH-.07)),8))
# ---------- 기둥
def bcol(i,k,u=None,t=None,W=T):
    if u is None:u,t=.19+10*i,TC(k)
    h1=wh(CH,t)
    W.box('panelw',u-.5,u+.5,t-.6,t+.6,.10,h1,'xXyY',res=.09,collide=True);W.box('blackm',u-.49,u+.49,t-.59,t+.59,0,.10,'xXyY');W.box('blackm',u-.51,u+.51,t-.61,t+.61,h1-.09,h1,'xXyYz')
    for a in(-.5,.5):
        for b in(-.6,.6):W.box('steel',u+a-.03,u+a+.03,t+b-.03,t+b+.03,.10,h1-.09,'xXyY')
    c=W.p((u,t,0));KCOLS.append((c[0],c[1],.55,PF)) if t>TWS+1 else None
def onw(u,t,f,x,h0,w,h,uv,at='at8',fr='steel',th=.02):
    """면(f: x 서, X 동, y 남, Y 북)에 붙은 판"""
    F=PR.Fr(B,W.p((u,t,0))[:2],wd(u,t,{'x':-KE,'X':KE,'y':KS,'Y':KN_}[f]),PF);F.box(fr,x-w/2-.02,x+w/2+.02,-th,0,h0-.02,h0+h+.02,'xXyzZ');F.quad(at,(x-w/2,-th-.004,h0),(w,0,0),(0,0,h),uv=A8[uv],sub=(3,3))
for i in(-1,0,1):
    for k in range(-6,7):
        if k in(1,2):continue
        bcol(i,k);u,t=.19+10*i,TC(k)
        q=(k*3+i)%6
        onw(u,t-.61,'y',0,1.2,.56,.66,('guide','note','guide2','fare','note','guide')[q],'at8lit' if q in(0,2) else 'at8');onw(u,t+.61,'Y',0,1.35,.5,.58,('note','guide2','fare','guide','note','fare')[q])
        if q in(1,4):onw(u+.51,t,'X',0,1.15,.62,.72,'guide' if q==1 else 'note')
        if q in(2,5):onw(u-.51,t,'x',0,1.15,.62,.72,'guide2')
        W.box('panelw',u-.07,u+.07,t-.625,t-.60,2.62,2.80,'xXyzZ')
# ---------- 승강장 문(높이 1.3m, 4.95m마다 문 하나)과 내리는 승강장의 울타리
PD=4.95
def sline(u,t0,t1):
    q=np.r_[np.arange(t0,-38,2.),t1]
    for a,b in zip(q,q[1:]):solidq(W.p((u,a,0))[:2],W.p((u,b,0))[:2],PF,PF+2.2)
def doors(u,s,band,leaf,side,t0=TS2+.4,t1=TE-.6):
    """u 승강장 끝선, s 승강장 쪽(+1 동, -1 서)"""
    a=u+s*.14;b=u+s*.42;lo,hi=min(a,b),max(a,b);f,g=('X','x') if s>0 else ('x','X');n=int((t1-t0)/PD)
    for i in range(n):
        t=t0+i*PD
        if u==E3 and t<T3S+.2:continue
        far=False
        W.box('dwhite',lo,hi,t,t+2.45,0,1.24,'yY'+f,res=None if far else .14);W.box('dback',lo,hi,t,t+2.45,0,1.24,g,res=None if far else .16);W.box('dwhite',lo-.015,hi+.015,t-.01,t+2.46,1.24,1.30,'xXyYZz')
        q=b+s*.004;W.box(band,min(b,q),max(b,q),t+.02,t+2.43,.92,1.13,f)
        if not far:
            for z_ in(t+1.0,t+1.75):W.box('mbase',min(b,q)-.001,max(b,q)+.001,z_-.004,z_+.004,.02,1.24,f)
            onw(b+s*.003,t+(.42 if s>0 else 2.03),f,0,.30,.42,.50,'decal',fr='dwhite',th=.002)
        for x0,x1,k in((2.45,2.80,0),(2.80,3.70,1),(3.70,4.60,1),(4.60,4.95,0)):
            c=(a+b)/2;m=side if not k else leaf;[W.box(m,c-.035,c+.035,t+p_,t+q_,h0_,h1_,'xXyYZz',mats={g:'dback'}) for p_,q_,h0_,h1_ in(((x0+.01,x1-.01,.05,1.16),) if not k else ((x0+.01,x1-.01,.05,.38),(x0+.01,x1-.01,1.02,1.16),(x0+.01,x0+.13,.38,1.02),(x1-.13,x1-.01,.38,1.02)))]
            if k:
                for v,fc in((c+.037,'X'),(c-.037,'x')):W.box('kglasst',v-.001,v+.001,t+x0+.13,t+x1-.13,.38,1.02,fc)
    sline(u+s*.30,t0-.5,TE+.2);ed(u,s,True)
def ed(u,s,door):
    """끝선에서 안쪽으로: 홈 파인 판, 노란 점자블록, 안내 띠"""
    x=lambda a,b:(min(u+s*a,u+s*b),max(u+s*a,u+s*b));B_=(('edgerib',.0,.60,.6),('bdots',.62,.92,.3)) if door else (('edgerib',.02,.62,.6),('bdots',.64,.94,.3))
    for m_,a,b,um in B_:
        p,q=x(a,b);n=int((TE-TS2)/2.5)
        for i in range(n):t=TS2+(TE-TS2)*i/n;W.quad(m_,(q,t,.004),(0,(TE-TS2)/n,0),(p-q,0,0),uvm=um,sub=(4,1)) if m_=='edgerib' else W.quad(m_,(p,t,.004),(q-p,0,0),(0,(TE-TS2)/n,0),uvm=um,sub=(1,5))
doors(E3,-1,'dred','dred','dorange');doors(E2,1,'dgreen','dgreen','dlime');doors(E1,-1,'dblue','dblue','dsky')
def queue(u,s,ks):
    """문 앞의 줄 서는 선(사진)"""
    for i in range(int((TE-TS2)/PD)):
        t=TS2+.4+i*PD+3.7
        if t<-156 or (u==E3 and t<-117) or (u==E1 and -148<t<-116) or t>41:continue
        if any(q.buffer(1.2).contains(Point(W.p((u+s*2,t,0))[:2])) for q in SLOT):continue
        m_=ks[i%2];a=u+s*.98
        if t<-42:                                                                    # 남쪽: 길고 촘촘한 줄(사진)
            for j,o in enumerate((-1.75,-1.15,-.55,.55,1.15,1.75)):
                g_=j in(0,5) or (j in(2,3) and u!=E1);L_=(4.2 if g_ else 3.4) if u==E3 else 2.2 if u==E2 else 1.7
                while L_>.8 and not ALLP.buffer(-.15).contains(Point(W.p((a+s*L_,t+o,0))[:2])):L_-=.3
                W.box('qgreen' if g_ else 'orange' if u==E1 and j in(1,4) else 'qblue',min(a,a+s*L_),max(a,a+s*L_),t+o-.035,t+o+.035,.0,.004,'Z')
        else:
          for o in(-1.15,-.55,.55,1.15):W.box('bluem' if m_=='qb' else 'dsky' if u<0 else 'orange',min(a,a+s*1.9),max(a,a+s*1.9),t+o-.03,t+o+.03,.0,.004,'Z')
        for o in(-.95,.95):p=W.p((a+s*.17,t+o,0));F=PR.Fr(B,p[:2],wd(u,t,KE*-s),PF);F.quad('at8',(-.16,-.17,.0045),(.32,0,0),(0,.62,0),uv=A8[m_])
queue(E3,-1,('qb','qo'));queue(E1,-1,('qo','qb'));queue(E2,1,('qb','qb'))
def fence(u,s):
    ed(u,s,False);x=u+s*.24
    for i in range(int((TE-TS2)/PD)):
        t=TS2+.4+i*PD-.15;t1=t+2.8;n=8
        W.tube('dwhite',[(x,t,.0),(x,t,.92),(x,t+.08,1.0),(x,t1-.08,1.0),(x,t1,.92),(x,t1,0)],.024,8);W.tube('dwhite',[(x,t,.14),(x,t1,.14)],.016,6)
        for q in np.arange(t+.15,t1-.05,.15) if n else []:W.tube('dwhite',[(x,q,.17),(x,q,.55),(x,q,.965)],.009,5)
        if n:
            for q in(t+.75,t+2.05):onw(x-s*.03,q,'X' if s<0 else 'x',0,.70,.78,.24,'caution',th=.012);onw(x+s*.03,q,'x' if s<0 else 'X',0,.70,.78,.24,'caution',th=.012)
    sline(u+s*.22,TS2,TE+.2)
fence(E0W,1);fence(E0E,-1)
# ---------- 콩코스와 잇는 계단
def face(mat,P,nu,nv,n_=None):
    """네 점(반시계)을 잘게 나눈 면: 정점 조명"""
    P=np.asarray(P,float);a,b=[k.ravel() for k in np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1))];V=(P[0][None]*((1-a)*(1-b))[:,None]+P[1][None]*(a*(1-b))[:,None]+P[2][None]*(a*b)[:,None]+P[3][None]*((1-a)*b)[:,None])
    n0=np.cross(P[1]-P[0],P[3]-P[0]);n0/=np.linalg.norm(n0);n0=n0 if n_ is None or n0@n_>0 else -n0;F_=[]
    for j in range(nv):
        for i in range(nu):k=j*(nu+1)+i;F_+=[[k,k+1,k+nu+2],[k,k+nu+2,k+nu+1]]
    B.addfix(mat,V,np.tile(n0,(len(V),1)),np.c_[a*np.linalg.norm(P[1]-P[0])/2,b*np.linalg.norm(P[3]-P[0])/2],F_)
RT,RR,NS_=.31,.16,14;RUN=(NS_-1)*RT;DZ=NS_*RR
def flight(F,x0,x1,label=False):
    """F의 원점 높이에서 +y로 내려가는 14단. 밑면·옆면 포함"""
    w=x1-x0
    for i in range(NS_):
        y=i*RT;F.quad('step',(x1,y,-(i+1)*RR),(-w,0,0),(0,0,RR),res=.08,uvm=1.2)
        if i<NS_-1:F.quad('step',(x0,y,-(i+1)*RR),(w,0,0),(0,RT,0),res=.12,uvm=1.2);
        F.quad('nose',(x0+.03,y-.045,-i*RR+.003),(w-.06,0,0),(0,.045,0),sub=(5,1));F.quad('cream',(x0+.03,y-.072,-i*RR+.003),(w-.06,0,0),(0,.02,0),sub=(5,1))
        if label and i%5==1:F.quad('at8',(x1-.25,y+.003,-(i+1)*RR+.015),(-(w-.5),0,0),(0,0,.12),uv=A8['stairs'],sub=(2,1))
    B.col.append(np.array([[F.p((x0,0,0)),F.p((x1,0,0)),F.p((x1,RUN,-DZ))],[F.p((x0,0,0)),F.p((x1,RUN,-DZ)),F.p((x0,RUN,-DZ))]]))
    th=.34;y1=RUN;zb=lambda y:-RR*y/RT-th;face('panelw',[F.p((x1,-.2,zb(-.2))),F.p((x0,-.2,zb(-.2))),F.p((x0,y1,zb(y1))),F.p((x1,y1,zb(y1)))],3,8,F.d((0,-.46,-.89)))
def rail(F,x,pts,h=1.02,glass=True,posts=True):
    """계단 옆: 옆판, 손잡이 두 줄, 막는 면. pts: (y,z) 꺾은선"""
    for (a,za),(b,zb) in zip(pts,pts[1:]):
        n=max(1,int(abs(b-a)/.8))
        for s in(-1,1):face('panelw',[F.p((x+s*.03,a,za-.36)),F.p((x+s*.03,b,zb-.36)),F.p((x+s*.03,b,zb+.14)),F.p((x+s*.03,a,za+.14))],n,1,F.d((s,0,0)))
        face('steel',[F.p((x-.035,a,za+.14)),F.p((x+.035,a,za+.14)),F.p((x+.035,b,zb+.14)),F.p((x-.035,b,zb+.14))],1,n,np.array([0,0,1.]))
        for q in np.arange(b-.30,a+.15,-.9):                                                    # 옆판의 이음매와 아래 테두리
            z_=za+(zb-za)*(q-a)/(b-a);k_=(zb-za)/(b-a)*.006
            for s in(-1,1):face('mbase',[F.p((x+s*.0325,q,z_-.35)),F.p((x+s*.0325,q+.006,z_+k_-.35)),F.p((x+s*.0325,q+.006,z_+k_+.135)),F.p((x+s*.0325,q,z_+.135))],1,1,F.d((s,0,0)))
        for s in(-1,1):face('msteel',[F.p((x+s*.033,a,za-.36)),F.p((x+s*.033,b,zb-.36)),F.p((x+s*.033,b,zb-.325)),F.p((x+s*.033,a,za-.325))],n,1,F.d((s,0,0)))
        if glass:
            for s in(-1,1):V=np.array([F.p((x+s*.008,a+.03,za+.16)),F.p((x+s*.008,b-.03,zb+.16)),F.p((x+s*.008,b-.03,zb+h-.10)),F.p((x+s*.008,a+.03,za+h-.10))]);B.addfix('kglasst',V,np.tile(F.d((s,0,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        for q in np.arange(a,b,1.2) if posts else []:z_=za+(zb-za)*(q-a)/(b-a);F.tube('steel',[(x,q,z_+.12),(x,q,z_+h)],.016,6)
        Q=[F.p((x,a,za-.3)),F.p((x,b,zb-.3)),F.p((x,b,zb+1.5)),F.p((x,a,za+1.5))];B.col.append(np.array([[Q[0],Q[1],Q[2]],[Q[0],Q[2],Q[3]]]))
    F.tube('steel',[(x,y,z_+h) for y,z_ in pts],.024,8)
def grip(F,x,pts):
    for h,r_ in((.86,.020),(.64,.016)):F.tube('steel',[(x,y,z_+h) for y,z_ in pts],r_,8)
SOLID2=[];RAISED2=[(PF,False,None)];LB,LL=6.0,7.4                                   # 아래쪽 계단이 시작하는 자리, 참의 안쪽 끝
def ustair(t0,f,us,ls):
    uc=(us[0]+us[1])/2;F=fl_(uc,t0,f,KZ);sg=1. if F.ex[:2]@KE>0 else -1.;X=lambda u:(u-uc)*sg;a0,a1=sorted(map(X,us));b0,b1=sorted(map(X,ls));mid=(a1+b0)/2 if b0>a0 else (b1+a0)/2;s=1. if b0>a0 else -1.   # s: 아래쪽 계단이 있는 쪽
    a0,a1=(a0,mid-.03) if s>0 else (mid+.03,a1);b0,b1=(mid+.03,b1) if s>0 else (b0,mid-.03);flight(F,a0,a1);lz=-DZ;ao=a0 if s>0 else a1;bo=b1 if s>0 else b0;lo,hi=min(a0,b0),max(a1,b1)
    F.quad('step',(lo,LB,lz),(hi-lo,0,0),(0,LL-LB,0),res=.10,uvm=1.2,collide=True);F.quad('step',(a0 if s>0 else mid-.03,RUN,lz),(a1-a0+.03,0,0),(0,LB-RUN,0),res=.10,uvm=1.2,collide=True)
    F.quad('panelw',(lo,LL,lz-.32),(hi-lo,0,0),(0,LB-LL,0),res=.14);F.quad('panelw',(a0 if s>0 else mid-.03,LB,lz-.32),(a1-a0+.03,0,0),(0,RUN-LB-.1,0),res=.14)
    G_=fl_((ls[0]+ls[1])/2,0,-np.array(f),KZ-DZ);o=F.p(((b0+b1)/2,LB,0));G_=PR.Fr(B,o[:2],-np.array(f),KZ-DZ);hw=(b1-b0)/2;flight(G_,-hw,hw,True)
    up=[(-.02,0),(0.,0),(RUN,lz),(LB,lz)];rail(F,ao,up[1:]+[(LL,lz)]);rail(F,mid,up[1:]);rail(F,bo,[(LB-RUN,-2*DZ+.02),(LB,lz),(LL,lz)])
    for x,q in((ao+(.09 if s>0 else -.09),up),(mid-s*.09,up)):grip(F,x,q)
    for x in(bo-s*.09,mid+s*.09):grip(F,x,[(LB-RUN-.25,-2*DZ),(LB-RUN,-2*DZ),(LB,lz)])
    Q=[F.p((lo,LL,lz)),F.p((hi,LL,lz)),F.p((hi,LL,lz+1.6)),F.p((lo,LL,lz+1.6))];B.col.append(np.array([[Q[0],Q[1],Q[2]],[Q[0],Q[2],Q[3]]]));F.tube('steel',[(lo,LL,lz+1.02),(hi,LL,lz+1.02)],.024,8);[F.quad('panelw',(lo,LL+.0,lz-.32),(hi-lo,0,0),(0,0,.46),sub=(4,1)),F.quad('panelw',(hi,LL+.03,lz-.32),(lo-hi,0,0),(0,0,.46),sub=(4,1))]
    for v in((lo,hi),):[B.addfix('kglasst',np.array([F.p((lo,LL+.01*k,lz+.16)),F.p((hi,LL+.01*k,lz+.16)),F.p((hi,LL+.01*k,lz+.92)),F.p((lo,LL+.01*k,lz+.92))]),np.tile(F.d((0,k,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]]) for k in(-1,1)]
    # 아래쪽 계단 밑은 난간으로 막는다
    H_=PR.Fr(B,F.o[:2],f,PF)
    for x in(b0+.02,b1-.02):
        yy=[LB-RUN+1.4,LB-.5];H_.tube('steel',[(x,yy[0],.9*0+.35),(x,yy[0]+.9,1.0),(x,yy[1],1.0)],.02,8)
        for q in np.arange(yy[0]+.15,yy[1],.15):H_.tube('steel',[(x,q,.02),(x,q,min(1.0,.35+.72*(q-yy[0])))],.008,5)
        p,q=H_.p((x,LB-RUN,0)),H_.p((x,LB,0));solidq(p[:2],q[:2],PF,PF+1.75)
    p,q=H_.p((b0,LB-.4,0)),H_.p((b1,LB-.4,0));solidq(p[:2],q[:2],PF,PF+1.75)
    SOLID2.append(np.array([H_.p((x,y,0))[:2] for x,y in((b0,LB-RUN+.2),(b1,LB-RUN+.2),(b1,LB+1.),(b0,LB+1.))]));R4=lambda x0,x1,y0,y1:np.array([F.p((x,y,0))[:2] for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
    SOLID2.append(R4(a0,a1,0,LL))                                                          # 위쪽 계단 밑의 빈 곳(막혀 있음)
STR2=[]
for us,ls in zip(US,LS):
    ustair(TN,KN_,us,ls);ustair(TS_,KS,us,ls)
    # 두 참을 받치는 흰 벽: 아래가 넓고 위가 좁은 사다리꼴, ㅅ자 줄(사진)
    lo,hi=min(us[0],ls[0])+.28,max(us[1],ls[1])-.28;b0,b1=TN-LB+1.1,TS_+LB-1.1;c0,c1=TN-LL+.75,TS_+LL-.75;ht=2*DZ-DZ-.32
    for x,s in((lo,-1),(hi,1)):
        o_,e_=(W.p((x,b1,0)),W.d((0,b0-b1,0))) if s>0 else (W.p((x,b0,0)),W.d((0,b1-b0,0)));ch=B.plane_chart(o_,e_,(0,0,ht),.08);V=np.array([W.p((x,*q)) for q in((b1,0),(b0,0),(c0,ht),(c1,ht))]);r_=(np.array([b1,b0,c0,c1])-b1)/(b0-b1);B.addfix('panelw',V,np.tile(W.d((s,0,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]],B.cuv(ch,r_ if s>0 else 1-r_,np.array([0,0,1.,1.])))
        for p,q in(((b0-1.2,0),(-12.4+.05,1.7)),((b1+1.2,0),(-12.4-.05,1.7))):W.tube('mbase',[(x+s*.004,p[0],p[1]),(x+s*.004,q[0],q[1])],.022,6)
        W.box('mbase',x-.004,x+.004,-12.83,-12.82,0,1.45,'xX') if 0 else [W.box('mbase',x+s*.003-.003,x+s*.003+.003,v-.008,v+.008,0,1.42,'xX') for v in(-12.85,-11.95)];W.box('mbase',x+s*.003-.003,x+s*.003+.003,-12.85,-11.95,1.41,1.425,'xX');onw(x+s*.004,-12.4,'X' if s>0 else 'x',0,2.0,.16,.22,'note')
    for (p,q),s in(((b0,c0),1),((b1,c1),-1)):face('panelw',[W.p((lo,p,0)),W.p((hi,p,0)),W.p((hi,q,ht)),W.p((lo,q,ht))],4,6,W.d((0,s,.3)))
    for p,q in(((lo,b0),(lo,b1)),((hi,b0),(hi,b1)),((lo,b0),(hi,b0)),((lo,b1),(hi,b1)),((lo,b0),(hi,b1))):solidq(W.p((*p,0))[:2],W.p((*q,0))[:2],PF,PF+1.45)
    SOLID2.append(np.array([W.p((*p,0))[:2] for p in((lo,b0),(hi,b0),(hi,b1),(lo,b1))]))
# 서쪽 곧은 계단(중간 참 하나)
F=fl_((WS[0]+WS[1])/2,TS_,KS,KZ);w=(WS[1]-WS[0])/2;flight(F,-w,w);F.quad('step',(-w,RUN,-DZ),(2*w,0,0),(0,1.3,0),res=.12,uvm=1.2,collide=True);G_=PR.Fr(B,F.p((0,RUN+1.3,0))[:2],KS,KZ-DZ);flight(G_,-w,w)
yl=2*RUN+1.3
for x,s in((-w,-1),(w,1)):
    grip(F,x-s*.09,[(-.2,0),(0,0),(RUN,-DZ),(RUN+1.3,-DZ),(yl,-2*DZ),(yl+.3,-2*DZ)]);Q=[(x,0),(x,yl)];solidq(F.p((x,0,0))[:2],F.p((x,yl,0))[:2],PF,KZ+1.1)
    F.quad('panelw',(x,0 if s<0 else yl,-2*DZ),(0,yl if s<0 else -yl,0),(0,0,2*DZ-.6),res=.16)
W.quad('panelw',(WS[0],-20.5,0),(WS[1]-WS[0],0,0),(0,0,CH)) if 0 else None
STR2.append(np.array([F.p((x,y,0))[:2] for x,y in((-w,0),(w,0),(w,yl),(-w,yl))]))
wall(-16.15,-11.2,-18.,-11.2,h1=1.6,col=True) if 0 else None
# 에스컬레이터: 서쪽 두 대(북쪽에서 타고 남쪽으로 내려감), 동쪽 한 대(남쪽에서 타고 북쪽으로)
LE=2*DZ/np.tan(np.radians(30))
def esc2(u,t0,f):
    escal(u,t0,f,LE);F=fl_(u,t0,f);e=.9+LE;w=.64;face('panelw',[F.p((w,.5,-.62)),F.p((-w,.5,-.62)),F.p((-w,e-.9,-2*DZ)),F.p((w,e-.9,-2*DZ))],2,10,F.d((0,-.5,-.86)))
    for s in(-1,1):
        x=s*(w+.06);face('panelw',[F.p((x,.9,-.50)),F.p((x,.9+LE,-2*DZ-.5)),F.p((x,.9+LE,-2*DZ+.16)),F.p((x,.9,.16))],10,1,F.d((s,0,0)));F.tube('rubber',[(s*w,e,.92-2*DZ),(s*w,e+.9,.92-2*DZ),(s*w,e+1.1,.80-2*DZ),(s*w,e+1.14,.55-2*DZ),(s*w,e+1.0,.3-2*DZ)],.036);F.box('panelw',s*w-.10,s*w+.10,e,e+1.0,-2*DZ,-2*DZ+.18,'xXyYZ')
        for n_ in(-1,1):F.quad('kglasst',(s*w+.03*n_,e if n_>0 else e+1.0,-2*DZ+.18),(0,1. if n_>0 else -1.,0),(0,0,.7)) if n_>0 else F.quad('kglasst',(s*w+.03*n_,e+1.0,-2*DZ+.18),(0,-1.,0),(0,0,.7))
    F.quad('msteel',(-.5,e,-2*DZ+.006),(1.,0,0),(0,1.1,0),sub=(3,3));p,q=F.p((-.75,e+1.0,0)),F.p((.75,e+1.0,0));solidq(p[:2],q[:2],PF,PF+2.)
    for x in(-.78,.78):solidq(F.p((x,4.2,0))[:2],F.p((x,e+1.0,0))[:2],PF,PF+1.75)
    p,q=F.p((-.78,4.2,0)),F.p((.78,4.2,0));solidq(p[:2],q[:2],PF,PF+1.75);SOLID2.append(np.array([F.p((x,y,0))[:2] for x,y in((-.78,4.2),(.78,4.2),(.78,e+1.),(-.78,e+1.))]))
for u in(-15.42,-14.22):esc2(u,-12.4,KN_)
esc2(13.12,TS_,KS)
# ---------- 매달린 표지, 역 이름판, 발차 안내판
A13_=('ex','tr','gate')
def hang(u,t,w,h,h0,k,axis='t',k2=None,mat='panelw'):
    """axis t: 남북을 보는 판, u: 동서를 보는 판"""
    f=KS if axis=='t' else -KE
    for s,kk in((1,k),(-1,k2 or k)):F=PR.Fr(B,W.p((u,t,0))[:2],wd(u,t,np.array(f)*s),PF);F.quad('at8lit',(-w/2,-.066,h0),(w,0,0),(0,0,h),uv=A8[kk],sub=(5,2)) if kk not in A13_ else F.quad('at13lit',(-w/2,-.066,h0),(w,0,0),(0,0,h),uv=A8[kk],sub=(5,2))
    F.box('mbase' if mat!='blackm' else 'blackm',-w/2-.03,w/2+.03,-.06,.06,h0-.03,h0+h+.03,'xXyYzZ')
    for x in(-w*.36,w*.36):F.box('blackm',x-.03,x+.03,-.03,.03,h0+h+.03,wh(CH,t),'xXyY')
for t in(24.,1.5,-26.):hang(-8.0,t,2.3,.99,2.02,'dep3',mat='blackm') if t!=1.5 else hang(-9.0,t,2.3,.99,2.05,'dep3',mat='blackm')
for t in(22.,1.6,-29.):hang(11.8,t,2.3,.99,2.05,'dep12',mat='blackm')
for t in(33.,12.,-31.5,-44.):hang(-8.7,t,2.3,.40,2.45,'p3');hang(13.4,t+1.2,2.3,.40,2.45,'p1');hang(9.0 if t!=-31.5 else 8.6,t-1.6,2.3,.40,2.45,'p2');hang(.2,t+2.,2.3,.40,2.45,'p0')
for t in(15.,-34.):
    for u in(-12.0,1.2,10.2):hang(u+.2,t,2.9,.38,2.50,'exit')
for t in(36.,14.8,-46.):hang(-11.3,t,1.5,.5,2.4,'wc')
for u,t in((-11.7,6.9),(-.2,8.6),(11.4,9.0),(-12.6,-41.5),(11.2,-45.),(.1,-39.6),(.2,29.5),(10.2,29.4)):hang(u,t,2.7,.62,2.35,'name','u')
for u,t in((-12.1,2.6),(13.6,5.2)):
    c=W.p((u,t,0));F=PR.Fr(B,c[:2],KS,PF)                                          # 둥근 시계
    for s in(1,-1):G_=PR.Fr(B,c[:2],KS*s,PF);k=np.linspace(0,2*np.pi,25)[:-1];V=np.array([G_.p((.24*np.cos(a),-.05,2.55+.24*np.sin(a))) for a in k]+[G_.p((0,-.05,2.55))]);B.addfix('prop_glow',V,np.tile(G_.d((0,-1,0)),(25,1)),np.zeros((25,2)),[[i,(i+1)%24,24] for i in range(24)]);G_.box('blackm',-.008,.008,-.056,-.052,2.55,2.72,'xXyzZ');G_.box('blackm',0,.12,-.056,-.052,2.542,2.558,'xXyzZ')
    F.box('blackm',-.02,.02,-.02,.02,2.79,CH,'xXyY')
# ---------- 동쪽 벽의 광고판과 역 이름판
for i,t in enumerate(np.arange(-161.6,TE-3,5.4)):
    k=i%7
    if k==3:onw(UW-(.01 if t>-46 else .055),t,'x',0,1.30,2.0,.55,'wname','at8lit')
    elif k==5 and t>-46:onw(UW-.01,t,'x',0,1.0,4.6,1.05,'sup','at8lit','dred')
    else:[W.box('steel',UW-(.05 if t>-46 else .085),UW-.01,t+o-.70,t+o+.70,1.05,2.15,'xyYzZ') or W.box('dwhite',UW-(.055 if t>-46 else .09),UW-.05,t+o-.67,t+o+.67,1.08,2.12,'x') for o in(-.71,.71)]
for t in np.arange(-162.6,TE,5.4):W.box('blackm',UW-.03,UW-.01,t-.35,t+.35,2.95,3.15,'xyYzZ')
# ---------- 가구
def bench(u,t,axis='t',L=1.9):
    F=PR.Fr(B,W.p((u,t,0))[:2],KE if axis=='t' else KS,PF)
    for s in(-1,1):
        for k in range(4):F.box('wooddk',-L/2+.08,L/2-.08,s*(.10+k*.105)-.045,s*(.10+k*.105)+.045,.40,.43,'xXyYzZ')
        for k in range(4):F.box('wooddk',-L/2+.08,L/2-.08,s*.035-.012,s*.035+.012,.50+k*.10,.58+k*.10,'xXyYzZ')
    for x in(-L/2,L/2):
        for y in(-.42,0,.42):F.box('wooddk',x-.05,x+.05,y-.06,y+.06,0,.68 if y else .95,'xXyYZ')
        F.tube('steel',[(x,-.42,.72),(x,.42,.72)],.018,8)
    F.box('steel',-L/2-.05,L/2+.05,-.5,.5,0,.9,'',collide=True)
def pt(name,u,t,f):
    """벽면(u,t) 앞에 놓기"""
    d={'x':-KE,'X':KE,'y':KS,'Y':KN_}[f];I=PP.INFO[name];pl(name,W.p((u,t,0))[:2]+d*(I['max'][1]-I['min'][1]+.02),d,PF)
for k in(-6,-4,-3,-1,4,5,6):t=TC(k)-3.45;bench(10.1,t)
for k in(-5,-2,3):t=TC(k)-3.45;bench(.2,t) if k in(-5,7) else None
for k in(-5,-2,4):bench(-12.6 if k==-2 else -9.8,TC(k)-3.45)
pt('vending_white',10.2,TC(-2)-.62,'y');pt('vending_red',10.2,TC(6)-.62,'y');pt('vending_white',10.2,TC(3)+.62,'Y');pt('bins_3',10.2,TC(-5)-.62,'y');pt('bins_2',-9.8,TC(-2)-.62,'y');pt('bins_3',-9.8,TC(5)+.62,'Y')
for i,n in enumerate(('vending_white','vending_red','vending_white','vending_red')):pt(n,-19.58,-34.6+i*1.25,'X')
pt('bins_3',-19.55,-28.6,'X');onw(-19.59,-27.2,'X',0,1.0,1.8,1.0,'vend','at8lit')
# 3번선 남쪽: 흰 붙박이장(위는 세로살)과 붉은 광고판
for t0,t1 in((-46.5,-37.2),):
    T.box('panelw',S2_,S2_+1.6,t0,t1,0,1.95,'XyY',res=.10,collide=True);T.box('slats',S2_,S2_+1.6,t0,t1,1.95,2.85,'XyY',res=.12,uvm=.35);T.box('panelw',S2_,S2_+1.62,t0-.01,t1+.01,2.85,CH,'XyYz',res=.14)
    for t in np.arange(t0+1.16,t1,1.16):T.box('mbase',S2_+1.600,S2_+1.604,t-.006,t+.006,0,1.95,'X')
    SOLID2.append(np.array([T.p((*p,0))[:2] for p in((S2_-.1,t0),(S2_+1.55,t0),(S2_+1.55,t1),(S2_-.1,t1))]))
# 서쪽 홀: 유리 대합실, 화분, 물품 보관함, 자판기
def groom(u0,u1,t0,t1):
    for a in((u0,t0,u0,t1),(u0,t1,u1,t1),(u1,t1,u1,t0),(u1,t0,u0,t0)):
        p,q=W.p((a[0],a[1],0))[:2],W.p((a[2],a[3],0))[:2];L=np.hypot(*(q-p));d=(q-p)/L;m=np.array([-d[1],d[0]]);solidq(p,q,PF,PF+2.4);n=max(1,round(L/1.3))
        for s in(-1,1):B.quad('kglasst',(*((p if s>0 else q)+m*-s*.01),PF+.08),(*(d*L*s),0),(0,0,2.5))
        for i in range(n+1):c=p+d*L*i/n;B.box('steel',(*c,PF),d*.05,m*.05,2.62)
        B.box('steel',(*(p+q)/2,PF+2.58),d*L/2,m*.06,.12,bottom=True);B.box('panelw',(*(p+q)/2,PF+2.70),d*L/2,m*.05,CH-2.70);B.box('steel',(*(p+q)/2,PF),d*L/2,m*.05,.08)
    SOLID2.append(np.array([W.p((*p,0))[:2] for p in((u0,t0),(u1,t0),(u1,t1),(u0,t1))]))
groom(-22.9,-18.6,HT0+.1,2.6)
for i in range(3):bench(-20.8,-.1+i*0,'u',3.0) if i==0 else None
def bplant(u,t,s=1.3):
    c=W.p((u,t,0));B.box('dwhite',c,KE*.32,KN_*.32,.48,.10,1.,True)
    for a_ in range(150):
        v=R.normal(0,1,3);v/=np.linalg.norm(v);g=c+np.array([0,0,.5+.62*s])+v*np.array([.42,.42,.55*s])*R.uniform(.35,1);s_=.10;u_=np.cross(v,R.normal(0,1,3));u_/=np.linalg.norm(u_);w_=np.cross(v,u_);V=np.array([g-u_*s_-w_*s_*.4,g+u_*s_-w_*s_*.4,g+u_*s_*.2+w_*s_]);B.addfix('leaf',V,np.tile(v,(3,1)),V[:,:2],[[0,1,2]])
bplant(-17.0,3.4);bplant(-17.0,5.6);bench(-17.2,4.5,'t',1.5)
onw(HU+.01,6.4,'X',0,.55,6.2,2.05,'sup','at8lit','dred');onw(HU+.01,11.4,'X',0,.9,2.4,1.3,'vend','at8lit');onw(HU+.01,1.2,'X',0,.9,2.4,1.3,'lock','at8lit','orange') if 0 else None
for i in range(3):pt(('locker_8','locker_6','locker_8')[i],-22.0+i*2.75,HT1-.02,'y')
onw(-19.2,HT1-.01,'y',0,2.25,5.6,.62,'lock','at8lit','orange') if 0 else None
F=PR.Fr(B,W.p((-14.9,HT1,0))[:2],KS,PF);F.box('orange',-.85,.85,-.10,0,2.2,3.1,'xXyzZ');F.quad('at8lit',(-.82,-.104,2.23),(1.64,0,0),(0,0,.84),uv=A8['lock'],sub=(3,2));pt('vending_red',-14.6,HT1-.02,'y')
# 화장실 앞(3번선 북쪽 갈색 벽): 유리 칸막이와 붉은 표지
for t,k in((19.8,'wcm'),(23.6,'wcw')):
    W.box('steel',S1_,S1_+.06,t-1.0,t+1.0,0,2.75,'XyYZ');W.box('frost',S1_+.06,S1_+.065,t-.94,t+.94,.08,2.68,'X');F=PR.Fr(B,W.p((S1_+.07,t,0))[:2],KE,PF);F.quad('at8',(-.5,-.004,.75),(1.,0,0),(0,0,1.2),uv=A8[k],sub=(3,3))
W.box('dred',S1_,S1_+.05,25.1,25.7,0,2.75,'XyYZ');door(PR.Fr(B,W.p((S1_,17.15,0))[:2],KE,PF),-.55,.55,0,2.1)
for t in(29.5,33.5,37.5):onw(S1_+.01,t,'X',0,1.0,2.6,1.25,('vend','sup','lock')[int(t)%3],'at8lit')
for u in(-9.,14.):W.box('steel',u-1.6,u+1.6,TN2-.06,TN2,0,2.5,'xXyZ');W.box('shutterw',u-1.5,u+1.5,TN2-.07,TN2-.06,0,2.4,'y',res=.12,uvm=1.92);W.box('panelw',u-1.7,u+1.7,TN2-.10,TN2,2.5,3.0,'xXyzZ')
for u in(-2.,4.,9.):onw(u,TN2-.01,'y',0,1.0,2.2,1.2,('guide','vend','sup')[int(u)%3],'at8lit')
# 1·2번선 남쪽의 닫힌 매점(사진: 둥근 모서리, 가로살 지붕)
def kiosk(u,t):
    o=[tuple(x) for x in rrect(1.2,1.6,.55,6)];E_=[]
    for i in range(len(o)):                                                            # 동쪽 면은 문과 셔터로 나눔
        a,b=o[i],o[(i+1)%len(o)];E_.append(a)
        if a[0]>1.15 and b[0]>1.15 and abs(a[1]-b[1])>1.5:E_.append((1.2,.05))
    o=E_;n=len(o)
    for i in range(n):
        a,b=np.array(o[i]),np.array(o[(i+1)%n]);a,b=(a,b);p,q=W.p((u+a[0],t+a[1],0)),W.p((u+b[0],t+b[1],0));L=np.hypot(*(q-p)[:2])
        if L<.01:continue
        nn=np.cross(q-p,[0,0,1.]);c=W.p((u,t,0));out=nn@((p+q)/2-c)>0
        if not out:p,q=q,p
        md=(p+q)/2-c;door=md[:2]@KE>1.0 and md[:2]@KN_<.1 and L>.6;m_='dred' if door else 'shutterw'
        B.quad(m_,q,(0,0,2.25),p-q,.12,1.92)                                               # 세로 골
        if door:
            e_=(q-p)/L;n_=np.cross(e_,[0,0,1.])
            for a_ in(.03,L/2-.01,L-.05):B.quad('mbase',p+e_*a_+n_*.004+[0,0,.03],e_*.02,(0,0,2.18),None)
            for a_ in(.18,L/2+.16):B.quad('at8',p+e_*a_+n_*.006+[0,0,1.25],e_*.42,(0,0,.6),None,uv=A8['note'])
        B.quad('dwhite',p+(p-c)*.06*np.array([1,1,0])+[0,0,2.25],(q-p)*1.06,(0,0,.24),None,sub=(max(1,int(L/.5)),1))
        for z_ in(2.62,2.80,2.98,3.14):B.quad('dwhite',p+(p-c)*.06*np.array([1,1,0])+[0,0,z_],(q-p)*1.06,(0,0,.09),None,sub=(max(1,int(L/.5)),1));B.quad('dwhite',p+(p-c)*.055*np.array([1,1,0])+(q-p)*1.05+[0,0,z_],-(q-p)*1.05,(0,0,.09),None,sub=(max(1,int(L/.5)),1))
        solidq(p[:2],q[:2],PF,PF+2.2)
    F_=PR.Fr(B,W.p((u,t+1.66,0))[:2],KN_,PF);SOLID2.append(np.array([W.p((u+a,t+b,0))[:2] for a,b in((-1.15,-1.55),(1.15,-1.55),(1.15,1.55),(-1.15,1.55))]))
kiosk(11.0,-40.1+.0)
# 노란 점자블록: 3번선 가운데 길(사진)
def ttac(p,q):
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));d=(q-p)/L
    for i in range(int(L/.3)):c=W.p((*(p+d*(.15+i*.3)),0));dd=W.d((*d,0))[:2];B.box('ktac',c,dd*.148,np.array([-dd[1],dd[0]])*.148,.004,uvm=.6)
ttac((-12.4,14.5),(-12.4,44.));ttac((-12.4,14.5),(-12.4,-22.8));ttac((-12.4,3.0),(-7.4,3.0));ttac((-14.8,-23.6),(-7.4,-23.6));ttac((-12.4,44.),(14.,44.))
for t in np.arange(-46,40,7.):                                                     # 환승 안내 띠(바닥)
    if not -21<t<-3:F=PR.Fr(B,W.p((-13.05+.0 if t>-22 else -13.6,t,0))[:2],KS,PF);F.quad('at8',(-.24,-.41,.0045),(.48,0,0),(0,.82,0),uv=A8['nori'],sub=(1,2))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kplats.py')).read())       # 휘어진 남쪽 부분의 벽 앞, 기둥, 계단, 위층 홀
def west3(G):
    """3번선 서쪽 벽의 빈 곳: 점검문, 소화전, 게시판(사진에 있음. 자리는 추정)"""
    for t,k in((-10.6,'door'),(-8.6,'hydrant'),(-6.4,'poster'),(-13.6,'notice_board'),(-15.4,'poster'),(-17.6,'hydrant'),(-19.4,'door')):
        p,n=aim(*W.p((-12.4,t,0))[:2],float(np.degrees(np.arctan2(-KE[0],-KE[1]))),G);u=(p-KO2)@KE
        if n@KE<.9 or u<-14.2 or u>-12.7:print('서쪽 벽 없음',t,round(u,2));continue
        F=PR.Fr(B,p+n*.004,n,PF)
        if k=='door':door(F,-.5,.5,0,2.1)
        elif k=='poster':onw(u+.004,t,'X',0,.85,1.7,1.15,'vend' if t<-9 else 'sup','at8lit')
        else:pl(k,p+n*.02,n,PF)
# ---------- 걷는 구역(보행 검사와 바닥 거울)
WALKP=max(polys(ALLP.intersection(LIM)),key=lambda q:q.area);OUT2=np.array(WALKP.exterior.coords);west3(WALKP);RAISED2=RAISED2S+[(PF,False,OUT2)]+[(0.,True,q) for q in STR2]
if len(WALKP.interiors):SOLID2+=[np.array(r_.coords) for r_ in WALKP.interiors]
