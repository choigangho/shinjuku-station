# 도에이 신주쿠선 신주쿠산초메역 승강장(바닥 -15.63). 휜 섬식 승강장 하나, 10량(200m)
# 승강장의 자리·휜 정도·폭(약 10.3m), 기둥 두 줄과 간격, 양 끝의 벽돌 벽, 계단 칸의 자리는 2017-03 사진 아홉 곳의 각도로 계산. 승강장 문은 위키미디어 공개 사진(2019~2022)을 보고 눈대중
# 바닥 높이는 이웃 선로와의 위아래 순서와 계단 칸의 길이로 어림(추정). 선로 깊이와 천장 위쪽도 추정
exec(open(os.path.join(ZDIR,'../z_s3toei/zsd_util.py')).read())
ZP=ZT;ZU=ZTU;UP=ZU-ZP;PCH=2.90;UP0,UP1=9.7,219.5;VE,VG,VT=5.15,4.55,8.5;TU0,TU1=UP0-20,UP1+20;bx=lambda u0,u1,v0,v1:box(u0,v0,u1,v1);WT=.12
def rng(P):
    top,s,(v0,v1),st,es,uh=P;return sorted((top,top+s*RUN)),v0,v1
PITS=[PITW,PITE];BXS=[bx(*rng(P)[0],rng(P)[1]-WT,rng(P)[2]+WT) for P in PITS];EL=bx(82.4,84.7,-1.4,1.1)
END=[bx(UP0,UP0+.6,-3.2,3.2),bx(UP1-.6,UP1,-3.2,3.2)]
PLT=bx(UP0,UP1,-VE,VE);INN=PLT.difference(unary_union([*BXS,EL]));rf('zsd_floor',INN,0,True,.13,2.,True)
VC=VE-.15;rf('zsd_slat',bx(UP0,UP1,-VC,VC).difference(unary_union([*BXS,EL])),PCH,False,.15,2.)
# ---------- 선로 쪽: 주황 판 벽과 녹색 띠, 그 위는 어두운 굴
def br(a,b,*x,st=5.):return sorted({a,b,*[k for k in x if a<k<b],*[round(k,3) for k in np.arange(a+st,b-1,st)]})
for s in(-1,1):
    e=br(TU0,TU1,UP0,UP1);X=lambda P:[(u,s*v,h) for u,v,h in P];o=(lambda P:X(P) if s>0 else X(P)[::-1]);OW=lambda P:X(P)[::-1] if s>0 else X(P)
    for a,b in zip(e,e[1:]):
        mid=(a+b)/2;ins=UP0<mid<UP1;far=not UP0-8<mid<UP1+8;V8=VE+1.4;m_='zsd_cave'
        if ins:wq(m_,o([(b,VC,PCH),(a,VC,PCH),(a,VC,PCH+.5),(b,VC,PCH+.5)]),res=.3);wq(m_,o([(b,VC,PCH+.5),(a,VC,PCH+.5),(a,V8,4.),(b,V8,4.)]),res=.3)
        else:wq(m_,o([(b,VE,3.6),(a,VE,3.6),(a,V8,4.),(b,V8,4.)]),res=.3);wq('bwall',OW([(a,VE,-1.15),(b,VE,-1.15),(b,VE,3.6),(a,VE,3.6)]),res=.3)
        wq(m_,o([(b,V8,4.),(a,V8,4.),(a,VT,3.7),(b,VT,3.7)]),res=.3)
        wa=lambda m,h0,h1,um,v=VT,**k:wq(m,OW([(b,v,h0),(a,v,h0),(a,v,h1),(b,v,h1)]),uvm=um,**k)
        if far:wa(m_,-1.15,3.7,2.,res=.3)
        else:
            wa('bwall',-1.15,-.55,2.,res=.25)
            for h0,h1 in((-.55,1.42),(1.60,2.35)):q=OW([(b,VT,h0),(a,VT,h0),(a,VT,h1),(b,VT,h1)]);k=s;wq('zsd_panel',q,res=.15,UV=[(-s*u/4,-h/4) for u,_,h in q])
            wa('zsd_green',1.42,1.60,1.,VT-.01,res=.2);wa(m_,2.35,3.7,1.2,res=.25)
        q=X([(a,VE,-1.15),(b,VE,-1.15),(b,VT,-1.15),(a,VT,-1.15)]);wq('ballast',q if s>0 else q[::-1],res=.3,uvm=2.)
        if ins:wq('bwall',OW([(a,VE,-1.15),(b,VE,-1.15),(b,VE,-.002),(a,VE,-.002)]),res=.25,uvm=2.)
        c=s*(VE+1.62)
        for d in(-.686,.686):wq('rail',[(a,c+d-.035,-.90),(b,c+d-.035,-.90),(b,c+d+.035,-.90),(a,c+d+.035,-.90)]);wq('rail',[(a,c+d-.035,-1.05),(b,c+d-.035,-1.05),(b,c+d-.035,-.90),(a,c+d-.035,-.90)]);wq('rail',[(b,c+d+.035,-1.05),(a,c+d+.035,-1.05),(a,c+d+.035,-.90),(b,c+d+.035,-.90)])
    for u in np.arange(TU0,TU1,.75):wbox('bcave',u-.11,u+.11,c-1.1,c+1.1,-1.15,-1.05,'uUZ')
    for u,f in((TU0,'U'),(TU1,'u')):wbox('bcave',u-.02,u+.02,min(s*VE,s*VT),max(s*VE,s*VT),-1.15,4.1,f)
# ---------- 승강장 문: 10량 x 문 넷(5m마다 하나). 문에 창이 있어 뒤의 주황 벽이 비침(사진)
DC=[17.1+5*k for k in range(40)]
def gates(s):
    a,b=(VG+.03,VG+.36) if s>0 else (-VG-.36,-VG-.03);i='v' if s>0 else 'V';m=.5*(a+b)
    def cab(u0,u1):
        if u1-u0<.05:return
        wbox('msteel',u0,u1,a,b,0,1.26,'uUvV',res=.16);wbox('zsc_white',u0-.01,u1+.01,a-.012,b+.012,1.26,1.32,'uUvVZz');wbox('mbase',u0,u1,a-.004,b+.004,0,.12,i)
    cab(UP0,DC[0]-1.2);cab(DC[-1]+1.2,UP1)
    for k,c in enumerate(DC):
        for x in(-1.2,1.0):wbox('zsd_green',c+x,c+x+.2,a+.02,b-.02,0,1.26,'uUvVZ',res=.16)
        for x in(-1.,.01):
            u0,u1=c+x,c+x+.99;wbox('zsc_white',u0,u1,m-.025,m+.025,.04,.42,'uUvVz',res=.16);wbox('zsc_white',u0,u1,m-.025,m+.025,1.12,1.22,'uUvVZz')
            for q in(u0,u1-.12):wbox('zsc_white',q,q+.12,m-.025,m+.025,.42,1.12,'uUvV')
            P=[(u0+.12,m,.42),(u1-.12,m,.42),(u1-.12,m,1.12),(u0+.12,m,1.12)];wq('kglasst',P if i=='v' else [P[1],P[0],P[3],P[2]])
        if k<39:
            cab(c+1.2,c+3.8);F=wfrm(c+2.5,a if s>0 else b,i);F.quad('zm_at',(-.2,-.006,.66),(.4,0,0),(0,0,.4),uv=ZA['deca'])
    e=br(UP0,UP1,st=4.)
    for a_,b_ in zip(e,e[1:]):
        w=lambda v0,v1,m_,um,h:wq(m_,[(a_,min(s*v0,s*v1),h),(b_,min(s*v0,s*v1),h),(b_,max(s*v0,s*v1),h),(a_,max(s*v0,s*v1),h)],UV=[(0,0),(0,(b_-a_)/um),(abs(v1-v0)/um,(b_-a_)/um),(abs(v1-v0)/um,0)],sub=(3,1))
        w(3.92,4.52,'bdots',.3,.004);w(VE-.13,VE,'edgerib',.6,.004)
    ee=np.linspace(UP0-.3,UP1+.3,60)
    for a_,b_ in zip(ee,ee[1:]):wcol((a_,s*VG),(b_,s*VG),-1.,2.6)
gates(1);gates(-1)
# ---------- 위층에서 내려오는 계단 칸 둘: 계단 하나와 에스컬레이터 둘(멈춰 있고 막음)
def pit(P_):
    top,sg,(v0,v1),(sv0,sv1),es,uh=P_;P=(lambda x,y,z:W3(top+y,-x,UP+z)) if sg>0 else (lambda x,y,z:W3(top-y,x,UP+z));xr=lambda a,b:sorted((-a,-b)) if sg>0 else sorted((a,b))
    X0,X1=xr(v0,v1);S0,S1=xr(sv0,sv1);E_=[-v if sg>0 else v for v in es];YH=abs(uh-top);cov=sg<0;ZC0=2.45 if cov else -.5
    ZS=-.5;zc=lambda y:ZC0 if y<=YH-.01 else ZS+(PCH-UP-ZS)*max(0,y-YH)/(RUN-YH)       # 위층 벽 너머부터는 위층 바닥 아래(-.5)로 천장을 낮춤(위층으로 삐져나오지 않게)
    ys=[0,YH/2,YH,(YH+RUN)/2,RUN];top_=lambda y:(ZC0 if cov else 0.) if y<YH-.01 else zc(y)
    for x,s in((X0,1),(X1,-1)):
        for a,b in zip(ys,ys[1:]):
            ta,tb=(top_(a),top_(b-.02));tb=ZC0 if cov and b==YH else tb;ta=ta if a<YH-.01 else zc(a);Q=[P(x,a,-UP),P(x,b,-UP),P(x,b,tb),P(x,a,ta)];U=[(a,0),(b,0),(b,-(tb+UP)),(a,-(ta+UP))]
            if s<0:Q=[Q[1],Q[0],Q[3],Q[2]];U=[U[1],U[0],U[3],U[2]]
            q4('zsd_brick',Q,res=.15,UV=U)
        for a,a1 in zip([*np.linspace(0,YH,4)[:-1],*np.linspace(YH,RUN,4)[:-1]],[*np.linspace(0,YH,4)[1:],*np.linspace(YH,RUN,4)[1:]]):zq=ZU+2.4 if a<YH-.01 else ZU-.1;p,q=P(x,a,0)[:2],P(x,a1,0)[:2];B.col.append(np.array([[[*p,ZP-.3],[*q,ZP-.3],[*q,zq]],[[*p,ZP-.3],[*q,zq],[*p,zq]]]))
    if cov:q4('zsd_brick',[P(X0,YH,ZS),P(X1,YH,ZS),P(X1,YH,ZC0),P(X0,YH,ZC0)],res=.2)
    if cov:q4('zsd_slat',[P(X0,YH,ZC0),P(X1,YH,ZC0),P(X1,0,ZC0),P(X0,0,ZC0)],res=.16,uvm=2.)
    else:q4('zsd_brick',[P(X0,YH,-.5),P(X1,YH,-.5),P(X1,YH,0),P(X0,YH,0)],res=.2)
    q4('zsd_slat',[P(X0,RUN,PCH-UP),P(X1,RUN,PCH-UP),P(X1,YH,ZS),P(X0,YH,ZS)],res=.16,uvm=2.)
    # 계단
    for k in range(3):
        y0=k*(NF*ST+NL);z0=-k*NF*SR;flight(lambda x,y,z,y0=y0,z0=z0:P(x,y+y0,z+z0),NF,SR,ST,S0,S1,'mstone')
        if k<2:q4('mstone',[P(S0,y0+NF*ST,z0-NF*SR),P(S1,y0+NF*ST,z0-NF*SR),P(S1,y0+NF*ST+NL,z0-NF*SR),P(S0,y0+NF*ST+NL,z0-NF*SR)],res=.14,uvm=2.5)
    for a,b in zip(SPT,SPT[1:]):scol(P,X0,X1,a[0],a[1],b[0],b[1])
    G=[(-.3,0)]+SPT+[(RUN+.3,-DROP)]
    for x in(S0+.08,S1-.08):grips(P,x,G);[B.tube('steel',[P(x,y,z-.03),P(x,y,z+.86)],.017,6) for y in np.arange(.15,RUN,1.6) for z in(syz(y),)]
    # 계단과 에스컬레이터 사이의 비스듬한 턱, 에스컬레이터
    f=lambda y:-DROP*y/RUN
    def slab(x0,x1,h0,h1,mt,mb):
        q4(mt,[P(x0,0,h1),P(x1,0,h1),P(x1,RUN,f(RUN)+h1),P(x0,RUN,f(RUN)+h1)],sub=(1,8),res=.2 if mt!='steel' else None,uvm=1.)
        for x,s in((x0,-1),(x1,1)):Q=[P(x,0,h0),P(x,RUN,f(RUN)+h0),P(x,RUN,f(RUN)+h1),P(x,0,h1)];q4(mb,Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],sub=(8,1))
        for y,s in((0,-1),(RUN,1)):Q=[P(x1,y,f(y)+h0),P(x0,y,f(y)+h0),P(x0,y,f(y)+h1),P(x1,y,f(y)+h1)];q4(mb,Q);q4(mb,Q[::-1])
    for xe in E_:
        w=.50;n=48;L=RUN-3.2;d=DROP/n
        for y0,z0 in((0,0),(RUN-1.6,-DROP)):q4('msteel',[P(xe-w,y0,z0+.012),P(xe+w,y0,z0+.012),P(xe+w,y0+1.6,z0+.012),P(xe-w,y0+1.6,z0+.012)],res=.2)
        for i in range(n):
            y=1.6+i*L/n;y1=y+L/n;q4('mbase',[P(xe+w,y,-(i+1)*d),P(xe-w,y,-(i+1)*d),P(xe-w,y,-i*d),P(xe+w,y,-i*d)]);q4('msteel',[P(xe-w,y,-(i+1)*d),P(xe+w,y,-(i+1)*d),P(xe+w,y1,-(i+1)*d),P(xe-w,y1,-(i+1)*d)]);q4('yellowm',[P(xe-w,y,-(i+1)*d+.004),P(xe+w,y,-(i+1)*d+.004),P(xe+w,y+.03,-(i+1)*d+.004),P(xe-w,y+.03,-(i+1)*d+.004)])
        for s in(-1,1):
            x=xe+s*.62;pts=[(0,0),(1.6,0),(RUN-1.6,-DROP),(RUN,-DROP)]
            for (a,za),(b,zb) in zip(pts,pts[1:]):
                for o in(-.09,.09):Q=[P(x+o,a,za-.5),P(x+o,b,zb-.5),P(x+o,b,zb+.93),P(x+o,a,za+.93)];q4('steel',Q if o>0 else [Q[1],Q[0],Q[3],Q[2]],sub=(4,1))
                q4('msteel',[P(x-.09,a,za+.93),P(x+.09,a,za+.93),P(x+.09,b,zb+.93),P(x-.09,b,zb+.93)],sub=(1,4))
            for y,z in((0,0),(RUN,-DROP)):Q=[P(x+.09,y,z),P(x-.09,y,z),P(x-.09,y,z+.93),P(x+.09,y,z+.93)];q4('steel',Q);q4('steel',Q[::-1])
            B.tube('rubber',[P(x,a,z+.97) for a,z in pts],.034,8)
        for y,z in((-.06,0),(RUN+.06,-DROP)):
            for o in(-.03,.03):Q=[P(xe-.5,y+o,z+.55),P(xe+.5,y+o,z+.55),P(xe+.5,y+o,z+.95),P(xe-.5,y+o,z+.95)];q4('redm',Q);q4('redm',Q[::-1])
            for x in(-.45,.45):B.tube('steel',[P(xe+x,y,z),P(xe+x,y,z+.55)],.02,6)
    gap=[x for x in(S0,S1) if X0+.2<x<X1-.2];eA,eB=min(E_)-.71,max(E_)+.71;x0,x1=(S1,eA) if S1<eA else (eB,S0)
    if x1-x0>.02:slab(x0,x1,-.6,.55,'steel','steel')
    for y in np.arange(0,RUN-.1,RUN/6):                                                  # 계단에서 에스컬레이터 쪽으로 못 넘어가게
        zq=ZU+2.4 if y+RUN/6<=YH+.01 else ZU-.1
        for x in(S1 if S1<eA else S0,):p,q=P(x,y,0)[:2],P(x,y+RUN/6,0)[:2];B.col.append(np.array([[[*p,ZP-.3],[*q,ZP-.3],[*q,zq]],[[*p,ZP-.3],[*q,zq],[*p,zq]]]))
    xa,xb=(eA,X1) if S1<eA else (X0,eB)
    for y,z0 in((-.04,ZU),(RUN+.04,ZP)):p,q=P(xa,y,0)[:2],P(xb,y,0)[:2];B.col.append(np.array([[[*p,z0-.2],[*q,z0-.2],[*q,z0+2.4]],[[*p,z0-.2],[*q,z0+2.4],[*p,z0+2.4]]]))
    LAMPS.extend([(*P((X0+X1)/2,-.9,1.9),1),(*P((X0+X1)/2,.8,2.2),1)])                              # 위층 등이 계단 머리에 닿는 몫
    # 등
    for i,y in enumerate((2.2,5.6,9.,12.4,15.8,18.4)):
        zz=(zc(y) if y>YH or cov else None);xm=(X0+X1)/2
        if zz is not None:
            k=(zc(y+.6)-zc(y-.6))/1.2 if y>YH+.6 else 0.
            for x in(X0+.45,X1-.45):q4('tube',[P(x-.05,y+.6,zz+.6*k-.03),P(x+.05,y+.6,zz+.6*k-.03),P(x+.05,y-.6,zz-.6*k-.03),P(x-.05,y-.6,zz-.6*k-.03)],sub=(1,3))
            LAMPS.append((*P(xm,y,zz-.12),3))
        LAMPS.append((*P(xm,y,syz(min(y,RUN))+1.9),1))
    # 승강장 쪽에서 본 바깥 벽
    (u0,u1),a0,a1=rng(P_);u_in=top;o0,o1=a0-WT,a1+WT
    for v,f in((o0,'v'),(o1,'V')):
        wbox('zsd_brick',u0,u1,v-.001,v+.001,0,PCH,f,res=.15,uvm=1.);wbox('blackm',u0,u1,v-.012,v+.012,0,.16,f)
        e=np.linspace(u0,u1,6);[wcol((a,v),(b,v),-1.,2.6) for a,b in zip(e,e[1:])]
    f='u' if sg>0 else 'U';wq('zsd_brick',[(top,o1,0),(top,o0,0),(top,o0,PCH),(top,o1,PCH)] if sg>0 else [(top,o0,0),(top,o1,0),(top,o1,PCH),(top,o0,PCH)],res=.15);wcol((top,o0),(top,o1),-1.,2.6)
    ub=top+sg*RUN
    for v0_,v1_ in((o0,a0),(a1,o1)):wq('zsd_brick',[(ub,v0_,0),(ub,v1_,0),(ub,v1_,PCH),(ub,v0_,PCH)] if sg>0 else [(ub,v1_,0),(ub,v0_,0),(ub,v0_,PCH),(ub,v1_,PCH)],res=.12)
    F=wfrm(ub,(a0+a1)/2,'U' if sg>0 else 'u');F.box('yellowm',-1.9,1.9,-.10,0,2.32,PCH-.02,'xXyz');zt(F,0,2.38,3.6,.42,'yP',True,None,y=-.104)
    F=wfrm(top,(a0+a1)/2,f);zt(F,0,.8,2.6,1.1 if 0 else .36,'line',True,'blackm');zs(F,-1.4,1.25,.95,1.2,'bp0',False,'steel');zs(F,1.4,1.25,.95,1.2,'p2',True,'steel')
for P_ in PITS:pit(P_)
# ---------- 승강기, 양 끝의 벽돌 벽
for a,b in bwalls(orient(EL)):bwall(a,b,PCH,'zsc_wpanel',1.8,'blackm',.12)
F=wfrm(83.55,1.1,'V');F.box('steel',-.62,.62,-.04,0,0,2.2,'xXyZ',res=.1);F.quad('kglasst',(-.45,-.044,.08),(.9,0,0),(0,0,1.95));zs(F,.82,1.35,.22,.22,'ev')
for g,f in((END[0],'U'),(END[1],'u')):
    u0,v0,u1,v1=g.bounds;wbox('zsd_brick',u0,u1,v0,v1,0,PCH,'uUvV',res=.14,uvm=1.);u=u1 if f=='U' else u0;wq('blackm',[(u+(.01 if f=='U' else -.01),*p) for p in(((v0,0),(v1,0),(v1,.16),(v0,.16)) if f=='U' else ((v1,0),(v0,0),(v0,.16),(v1,.16)))]);wcol((u,-VE),(u,VE),-1.,2.6)
    F=wfrm(u,0,f);F.box('zsc_white',-1.1,1.1,-.12,0,.15,1.45,'xXyZz',res=.12);F.box('redm',-.02,.02,-.124,-.12,.2,1.4,'y')
    for s in(-1,1):a,b=((u,s*3.2),(u,s*VE));fence(*((a,b) if (s>0)==(f=='U') else (b,a)))
# ---------- 기둥: 가운데는 둥근 것, 양 끝 쪽은 네모(사진)
free=lambda u,v,d:not any(g.buffer(d).contains(Point(u,v)) for g in(*BXS,EL))
for k in range(42):
    u=13.2+4.95*k
    for v in(-3.45,3.45):
        if u>UP1-2 or not free(u,v,1.4):continue
        sq=u<44 or u>180;pcol(u,v,.42 if sq else .40,PCH,sq=sq)
        s=1 if v>0 else -1
        if not sq and k%3==1:
            p=wp(u,v);R2=.404;al=ctr(u)[1]
            for ph in(0,np.pi):
                t=np.linspace(-.9,.9,13)+al+ph;V=np.array([[p[0]+R2*np.cos(x),p[1]+R2*np.sin(x),ZP+z] for z in(1.15,2.1) for x in t]);g=ZD['col'];B.addfix('zsd_at',V,np.array([[np.cos(x),np.sin(x),0] for _ in(0,1) for x in t]),np.array([[g[0]+(g[2]-g[0])*j/12,y] for y in(g[3],g[1]) for j in range(13)]),[q for j in range(12) for q in([j,j+1,j+14],[j,j+14,j+13])])
        elif not sq and k%3==2:F=wfrm(u,v-s*.41,'v' if s>0 else 'V');F.box('yellowm',-.17,.17,-.03,.04,1.05,1.95,'xXyzZ');zt(F,0,1.5,.32,.21,'xC1' if u>90 else 'xA-E',True,None,y=-.034);zt(F,0,1.2,.32,.21,'xC5' if u>90 else 'xC4',True,None,y=-.034)
# ---------- 선로 벽: 역 이름, 등, 그림
for s in(-1,1):
    f='v' if s>0 else 'V'
    for i,u in enumerate(np.arange(UP0+4,UP1-2,5.)):
        F=wfrm(u,s*(VT-.02),f);k=i%4
        if k==0:zt(F,0,1.0,2.4,.24,'eki',True,None)
        elif k==2:zs(F,0,.35,1.5,.84,('wide','wide2')[i//4%2],False,'steel')
        F.box('tube',.9,2.2,-.10,-.02,1.62,1.68,'xXyzZ')
    for u in(20.,45.,104.,140.,165.,195.):
        if free(u,s*3.,.3):zth(u,s*2.6,'u',1.7,'n1' if s<0 else 'n2','n1' if s<0 else 'n2',2.36,PCH)
for u in(33.,131.,152.,185.):zth(u,0,'u',2.,'yP','yC',2.4,PCH,dark='yellowm')
# ---------- 의자, 안내판, 자판기
CH_='zsd_green'
def bench(u,v,n=4):
    F=wfrm(u,v,'v')
    for k in range(n):x=(k-(n-1)/2)*.56;F.box(CH_,x-.24,x+.24,-.24,.20,.40,.45,'xXyYzZ');F.box(CH_,x-.24,x+.24,.18,.24,.45,.84,'xXyYZ')
    F.box('msteel',-n*.28,n*.28,-.04,.02,.32,.40,'xXyYzZ')
    for x in(-n*.2,n*.2):F.box('msteel',x-.03,x+.03,-.03,.03,0,.34,'xXyY');F.box('msteel',x-.04,x+.04,-.25,.25,0,.03,'xXyYZ')
    F.box('steel',-n*.28,n*.28,-.26,.26,0,1.2,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-n*.28,-.27),(n*.28,-.27),(n*.28,.27),(-n*.28,.27))]))
for u,v in((26.,.4),(45.6,.4),(127.,.8),(137.,.4),(158.,.4),(188.,.4)):bench(u,v)
def board(u,v):
    F=wfrm(u,v,'u')
    for x in(-.95,.95):F.box('zsd_teal',x-.04,x+.04,-.04,.04,0,2.1,'xXyYZ')
    F.box('zsd_teal',-.95,.95,-.03,.03,.7,2.05,'yYzZ');F.quad('zsc_atlit',(-.9,-.034,.75),(1.8,0,0),(0,0,1.25),uv=ZC['area'],sub=(3,2));F.quad('zsc_atlit',(.9,.034,.75),(-1.8,0,0),(0,0,1.25),uv=ZC['fare'],sub=(3,2));F.box('steel',-1.,1.,-.05,.05,0,2.,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-1.,-.06),(1.,-.06),(1.,.06),(-1.,.06))]))
for u in(50.,133.,172.):board(u,0.)
for u in(38.,146.):
    F=wfrm(u,0,'v')
    for k,nm in enumerate(('vending_white','vending_red')):PP.place(B,nm,*F.p((-.55+k*1.1,.0,0))[:2],PP.facing(*(-F.ey[:2])),ZP)
    F.box('steel',-1.1,1.1,-.45,.45,0,2.,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-1.1,-.47),(1.1,-.47),(1.1,.47),(-1.1,.47))]));F.box('msteel',-1.08,1.08,.40,.44,0,1.85,'xXYZ')
# ---------- 등: 선로를 따라 두 줄, 가운데 띄엄띄엄
BLKD=wmap(INN.buffer(-.1));MC=ZP+PCH
for v in(-4.2,4.2):tubesT(UP0+.4,UP1-.3,v,5.,4.6)
for u in np.arange(UP0+3,UP1-3,9.9):
    if free(u,0,2.6):mlight(wp(u-1.2,0.),wp(u+1.2,0.))
fill(np.arange(UP0+1.5,UP1,3.3),(-3.9,-1.4,1.4,3.9),INN.buffer(-.2),4)
for u in np.arange(UP0+2,UP1,5.):
    for s in(-1,1):LAMPS.append((*W3(u,s*(VE+1.3),1.9),2 if int(u/5)%2 else 1))
TA=INN.buffer(-.2)
for c in CL:TA=TA.difference(Point(c[:2]).buffer(c[2]+.18))
for L in([(56.2,1.4),(56.2,3.8)],[(56.2,1.4),(56.2,-3.8)],[(117.8,-1.9),(117.8,3.8)],[(117.8,-1.9),(117.8,-3.8)]):tline(L,TA)
for i,u in enumerate(np.arange(14,UP1-4,11.)):
    for v,k in((2.2,'cctv'),(-2.2,'speaker'),(.8,'smoke')):
        if free(u,v,.3):p=wp(u,v);PP.place(B,k,*p,0.,ZP+PCH)
# ---------- 걷는 구역
OUTZ=wmap(bx(UP0+.62,UP1-.62,-VG,VG))
for P_ in PITS:(u0,u1),a0,a1=rng(P_);q=[W3(*p,0) for p in((u0-.3,a0-.1),(u1+.3,a0-.1),(u1+.3,a1+.1),(u0-.3,a1+.1))];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
def cc(g):return np.array(wmap(orient(g)).exterior.coords)[:-1]
for P_ in PITS:
    top,sg=P_[:2];(u0,u1),a0,a1=rng(P_);SOLIDZ.append(cc(bx(*sorted((top,top-sg*.02 if 0 else top+sg*.12)),a0-WT,a1+WT)))
    e=[v for v in(P_[3][0],P_[3][1])];v0,v1=(a0-WT,e[0]) if e[0]-a0>1. else (e[1],a1+WT);SOLIDZ.append(cc(bx(u0,u1,v0,v1)))                                 # 에스컬레이터 쪽 덩어리
SOLIDZ.append(cc(EL));full=wmap(bx(UP0-.05,UP1+.05,-VG-.05,VG+.05));sp_=[wmap(bx(*rng(P)[0],*P[3])) for P in PITS];RAISEDZ+=[(ZP,False,full.buffer(.0713,join_style=2)),(ZP,False,full.buffer(.0457,join_style=2)),(ZP,False,full.segmentize(1.37).buffer(.0619,join_style=2))]+[(ZU,True,g) for g in sp_]+[(ZU-1.8,True,wmap(bx(P[5]+.05,rng(P)[0][1],*P[3]) if rng(P)[0][1]-P[0]>P[0]-rng(P)[0][0] else bx(rng(P)[0][0],P[5]-.05,*P[3]))) for P in PITS]      # 위층 바닥 밑으로 들어간 뒤쪽 절반은 그 바닥 아래에서 높이를 잼
FREE=bx(UP0+.62,UP1-.62,-VG,VG).buffer(-.55).difference(unary_union([g.buffer(.55,join_style=2) for g in(*BXS,EL)]))
for c in CL:FREE=FREE.difference(Point(c[:2]).buffer(c[2]+.55))
for s in SOLIDZ:FREE=FREE.difference(Polygon([Winv(*p) for p in s]).buffer(.55))
g=lambda u,v,h=0.:[*wp(u,v).round(3).tolist(),round(ZP+h,3)];A_=lambda V:[g(u,v) for u,v in autoroute(FREE,V,.25,40)]
def climb(P_,v):top,sg=P_[:2];return [g(top+sg*y,v,UP+z) for y,z in [(RUN+.8,-DROP)]+[(a+(b-a)*t,c+(d-c)*t) for (a,c),(b,d) in list(zip(SPT,SPT[1:]))[::-1] for t in(.96,.5) if abs(d-c)>1]+[(.35,-.18)]]
cE,cW=climb(PITE,-1.85),climb(PITW,1.45);bE,bW=(97.5+RUN+1.2,-1.85),(76.5-RUN-1.2,1.45)
ZJ['route']=A_([bE,(124.,2.),(131.,0.),(150.,2.),(170.,-2.),(200.,1.),(217.,0.),(200.,-1.5),(160.,-1.5),(125.,-2.),bE])+cE+cE[::-1]+A_([bE,(119.,3.6),(108.,3.7),(94.,1.),(90.,-1.),(80.,3.6),(66.,3.7),(56.,3.2),bW])+cW+cW[::-1]+A_([bW,(52.,-2.),(35.,1.5),(12.,0.),(30.,-1.5),(52.,-3.),(66.,-3.75),(80.,-3.),(94.,0.),(108.,-3.75),(119.,-3.6),bE])
R_=[ZJ['route'][0]]
for r in ZJ['route'][1:]:
    k=int(np.ceil(np.hypot(r[0]-R_[-1][0],r[1]-R_[-1][1])/15));a=R_[-1]
    if k:R_+=[[a[j]+(r[j]-a[j])*i/k for j in range(3)] for i in range(1,k+1)]
ZJ['route']=[np.round(r,3).tolist() for r in R_];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(R_),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(R_,R_[1:]))),'m 등',len(LAMPS),'기둥',len(CL))
