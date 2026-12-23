# 마루노우치선 신주쿠산초메역 승강장(바닥 -5.40). 승강장의 양 끝과 선로 자리, 계단·에스컬레이터 자리는 OSM(확인), 폭은 두 선로 사이 거리에서 계산.
# 기둥 두 줄·바닥의 갈색 띠·갈색 선로 벽·천장 띠는 위키미디어 공개 사진(2022-10, MaedaAkihiko, CC BY-SA 4.0)을 보고 눈대중. 바닥 깊이와 계단 단 수는 신주쿠역과 같다고 봄(추정)
exec(open(os.path.join(ZDIR,'../z_sanchome/zsc_util.py')).read())
ZP=-5.40;ZU=-2.10;V0=.4;PCH=2.50;UP0,UP1=-1.,139.;VE,VG,VT=4.1,3.56,7.4;TU0,TU1=UP0-18.,UP1+18.;SW_=1.3;WO=SW_+.1
bx=lambda u0,u1,v0,v1:box(u0,v0,u1,v1);zt=ZU-ZP
HW,HX,HE=bx(31.5,37.5,-WO,WO),bx(96.,102.,-.75,.75),bx(126.7,132.7,-WO,WO)                   # 서쪽 계단, 에스컬레이터, 동쪽 계단
PLT=bx(UP0,UP1,-VE,VE);INN=PLT.difference(unary_union([HW,HX,HE]))
for a,b,m in((-VE,-.8,'zsc_ptile'),(-.8,-.3,'zsc_pband'),(-.3,.3,'zsc_ptile'),(.3,.8,'zsc_pband'),(.8,VE,'zsc_ptile')):rf(m,INN.intersection(bx(-9,200,a,b)),0,True,.12,4.,True)
VC=VE-.2;rf('zsc_pslat',bx(UP0,UP1,-VC,VC).difference(unary_union([bx(31.5,37.5,-WO,WO),bx(96.,102.,-.75,.75),bx(126.7,132.7,-WO,WO)])),PCH,False,.13,2.)
# ---------- 선로 쪽
br=lambda a,b,*x:[k for k in sorted({a,b,*x,*[5.4*i for i in range(-20,60)]}) if a<=k<=b]
for s in(-1,1):
    e=br(TU0,TU1,UP0,UP1);X=lambda P:[(u,s*v,h) for u,v,h in P];o=(lambda P:X(P) if s>0 else X(P)[::-1]);OW=lambda P:X(P)[::-1] if s>0 else X(P)
    for a,b in zip(e,e[1:]):
        mid=(a+b)/2;ins=UP0<mid<UP1;far=not UP0-8<mid<UP1+6;V8,V9=VE+1.6,VT-.55
        if ins:wq('zm_soffit',o([(b,VC,PCH),(a,VC,PCH),(a,VC,PCH+.10),(b,VC,PCH+.10)]));wq('zm_soffit',o([(b,VC,PCH+.10),(a,VC,PCH+.10),(a,V8,3.0),(b,V8,3.0)]),res=.2)
        else:wq('bcave',o([(b,VE,3.0),(a,VE,3.0),(a,V8,3.0),(b,V8,3.0)]),res=.3);wq('bwall' if not far else 'bcave',OW([(a,VE,-1.15),(b,VE,-1.15),(b,VE,3.0),(a,VE,3.0)]),res=.3)
        wq('zm_soffit' if not far else 'bcave',o([(b,V8,3.0),(a,V8,3.0),(a,VT,3.0),(b,VT,3.0)]),res=.2)
        wa=lambda m,h0,h1,um,v=VT,**k:wq(m,OW([(b,v,h0),(a,v,h0),(a,v,h1),(b,v,h1)]),uvm=um,**k)
        if far:wa('bwall',-1.15,3.0,2.,res=.3)
        else:wa('bwall',-1.15,-.55,2.,res=.2);wa('zsc_brown',-.55,1.85,2.4,res=.13);wa('zsc_maroon',1.85,2.12,1.,VT-.012,res=.2);wa('bcave',2.12,3.0,1.2,res=.2)
        q=X([(a,VE,-1.15),(b,VE,-1.15),(b,VT,-1.15),(a,VT,-1.15)]);wq('ballast',q if s>0 else q[::-1],res=.3,uvm=2.)
        if ins:wq('bwall',OW([(a,VE,-1.15),(b,VE,-1.15),(b,VE,-.002),(a,VE,-.002)]),res=.2,uvm=2.)
    c=s*(VE+1.65)
    for d in(-.7175,.7175):wbox('rail',TU0,TU1,c+d-.035,c+d+.035,-1.05,-.90,'vVZ')
    wbox('dwhite',TU0,TU1,s*(VT-.35)-.06,s*(VT-.35)+.06,-.98,-.80,'vVZ')
    for u in np.arange(TU0,TU1,.7):wbox('bcave',u-.11,u+.11,c-1.1,c+1.1,-1.15,-1.05,'uUZ')
    for u,f in((TU0,'U'),(TU1,'u')):wbox('bcave',u-.02,u+.02,min(s*VE,s*VT),max(s*VE,s*VT),-1.15,3.1,f)
# ---------- 승강장 문: 6량 x 문 셋(6m마다 하나)
DC=[19.+6*k for k in range(18)]
def gates(s):
    a,b=(VG+.03,VG+.38) if s>0 else (-VG-.38,-VG-.03);i='v' if s>0 else 'V';m=.5*(a+b)
    def cab(u0,u1):
        if u1-u0<.05:return
        wbox('zm_box',u0,u1,a,b,0,1.24,'uUvV',res=.14);wbox('zm_box',u0-.01,u1+.01,a-.015,b+.015,1.24,1.30,'uUvVZz')
        for q in np.arange(u0+.55,u1-.3,1.18):wbox('mbase',q-.004,q+.004,a-.002,b+.002,.02,1.24,i)
    cab(UP0,DC[0]-1.27);cab(DC[-1]+1.27,UP1)
    for k,c in enumerate(DC):
        for x in(-1.27,.88):wbox('zm_red',c+x,c+x+.39,a+.05,b-.05,0,1.24,'uUvVZ',res=.14)
        for x in(-.88,.01):wbox('zm_doorw',c+x,c+x+.87,m-.03,m+.03,.04,1.18,'uUvVZz',res=.14);wbox('kstrip',c+x+.02,c+x+.85,m-.034,m+.034,.04,.12,'vV')
        if k<17:cab(c+1.27,c+4.73)
        F=wfrm(c+1.75,a if s>0 else b,i);F.quad('zm_at',(-.24,-.006,.62),(.48,0,0),(0,0,.48),uv=ZA['deca'])
        q=sorted((s*2.62,s*2.84));wq('zm_at',[(c-1.15,q[0],.004),(c+1.15,q[0],.004),(c+1.15,q[1],.004),(c-1.15,q[1],.004)],UV=[(ZA['qb' if k%2 else 'qc'][x],ZA['qb'][y]) for x,y in((0,3),(0,1),(2,1),(2,3))],sub=(4,1))
    e=br(UP0,UP1)
    for a_,b_ in zip(e,e[1:]):
        w=lambda v0,v1,m_,um,h:wq(m_,[(a_,min(s*v0,s*v1),h),(b_,min(s*v0,s*v1),h),(b_,max(s*v0,s*v1),h),(a_,max(s*v0,s*v1),h)],UV=[(0,0),(0,(b_-a_)/um),(abs(v1-v0)/um,(b_-a_)/um),(abs(v1-v0)/um,0)],sub=(4,1))
        w(2.92,3.52,'bdots',.3,.004);w(VE-.13,VE,'edgerib',.6,.004)
    ee=np.linspace(UP0-.3,UP1+.3,30)
    for a_,b_ in zip(ee,ee[1:]):wcol((a_,s*VG),(b_,s*VG),-1.,2.4)
gates(1);gates(-1)
# ---------- 기둥 두 줄(화강석)
CK=[(2.9+5.4*k,s*1.75) for k in range(25) for s in(-1,1)];CR=.34;CL=[]
for i,(u,v) in enumerate(CK):
    p=wp(u,v);B.lathe('zsc_granite',*p,[(CR,ZP+.10),(CR,ZP+PCH)],32,res=.10);B.lathe('mbase',*p,[(CR+.006,ZP),(CR+.006,ZP+.10)],32);t=np.linspace(0,2*np.pi,17)
    for a,b in zip(t,t[1:]):P_,Q_=[p[0]+CR*np.cos(a),p[1]+CR*np.sin(a)],[p[0]+CR*np.cos(b),p[1]+CR*np.sin(b)];B.col.append(np.array([[[*P_,ZP],[*Q_,ZP],[*Q_,ZP+PCH]],[[*P_,ZP],[*Q_,ZP+PCH],[*P_,ZP+PCH]]]))
    near=any(g.buffer(.9).contains(Point(u,v)) for g in(HW,HE));CL.append((u,v))
    if near:t=np.linspace(0,2*np.pi,13)[:-1];SOLIDZ.append(np.c_[p[0]+(CR+.02)*np.cos(t),p[1]+(CR+.02)*np.sin(t)])
    else:KCOLS.append((*p,CR,ZP))
    s=1 if v>0 else -1
    if (i//2)%3==1:F=wfrm(u,v+s*(CR+.01),'V' if s>0 else 'v');F.box('yellowm',-.19,.19,-.03,0,1.10,1.98,'xXyzZ');zs(F,0,1.66,.34,.22,('xA5' if u<70 else 'xA1'),True,None,y=-.034);zs(F,0,1.40,.34,.22,('xB5' if u<70 else 'xB3'),True,None,y=-.034);zs(F,0,1.14,.34,.22,('xB6' if u<70 else 'xB4'),True,None,y=-.034)
    elif (i//2)%3==2:                                                                      # 역 이름을 감은 기둥
        R2=CR+.004;t=np.linspace(-.95,.95,13)+(np.pi/2 if s>0 else -np.pi/2)+A0;V=np.array([[p[0]+R2*np.cos(x),p[1]+R2*np.sin(x),ZP+z] for z in(1.25,2.05) for x in t]);g=ZC['col'];B.addfix('zsc_at',V,np.array([[np.cos(x),np.sin(x),0] for _ in(0,1) for x in t]),np.array([[g[0]+(g[2]-g[0])*k/12,y] for y in(g[3],g[1]) for k in range(13)]),[k for j in range(12) for k in([j,j+1,j+14],[j,j+14,j+13])])
# ---------- 천장의 등
inb=lambda u,v,d=.3:any(g.buffer(d).contains(Point(u,v)) for g in(bx(31.5,37.5,-WO,WO),bx(96.,102.,-.75,.75),bx(126.7,132.7,-WO,WO)))
def panel(u,v,L=1.3,W=.30):
    if inb(u,v,.5):return
    wbox('msteel',u-L/2-.02,u+L/2+.02,v-W/2-.02,v+W/2+.02,PCH-.03,PCH,'uUvVz');wq('zsc_down',[(u-L/2,v+W/2,PCH-.034),(u+L/2,v+W/2,PCH-.034),(u+L/2,v-W/2,PCH-.034),(u-L/2,v-W/2,PCH-.034)],sub=(4,1));LAMPS.append((*W3(u,v,PCH-.07),3))
for i,u in enumerate(np.arange(UP0+1.55,UP1,2.7)):
    for s in(-1,1):
        panel(u,s*2.75);LAMPS.append((*W3(u,s*4.7,PCH-.15),1)) if i%2 else None
    if i%2:panel(u,0.);None
    elif i%4==0 and not inb(u,0.,1.):
        wbox('blackm',u-.75,u+.75,-.22,.22,PCH-.025,PCH-.02,'z');[wbox('dback',u-.72+q*.12,u-.69+q*.12,-.2,.2,PCH-.05,PCH-.02,'uUz') for q in range(13)]
# ---------- 양 끝 벽
for u,f in((UP0,'U'),(UP1,'u')):
    P=[(u,VE,0),(u,-VE,0),(u,-VE,PCH),(u,VE,PCH)];P=P if f=='u' else [P[1],P[0],P[3],P[2]];wq('zsc_wpanel',P,res=.12,uvm=1.8);wcol((u,-VE),(u,VE),-1.,2.4);F=wfrm(u,0,f);F.box('doorg',-.9,.9,-.03,0,0,2.05,'xXyZ',res=.12);F.box('blackm',-.004,.004,-.035,-.03,0,2.05,'y');zs(F,2.1,.8,.8,1.12,'p1');zs(F,-2.1,.8,.8,1.12,'p2')
# ---------- 계단 둘: 위층 개찰구 안에서 내려온다. 20단
def well(top,sgn,hw,zc,stairs):
    """top: 위 끝의 u, sgn: 내려가는 쪽(+1 동, -1 서)"""
    P=(lambda x,y,z:W3(top+y,-x,zt+z)) if sgn>0 else (lambda x,y,z:W3(top-y,x,zt+z))
    for x,s in((-hw,1),(hw,-1)):                                                            # 안쪽 옆벽과 비스듬한 천장
        for k in range(3):
            a,b=SL*k/3,SL*(k+1)/3;g=lambda y:zc-zt+(PCH-zc)*y/SL;Q=[P(x,a,-zt),P(x,b,-zt),P(x,b,g(b)),P(x,a,g(a))];Q=Q if s>0 else [Q[1],Q[0],Q[3],Q[2]];q4('zsc_wpanel',Q,res=.13,UV=[(y/1.8,-(h+zt)/1.8) for y,h in(((a,-zt),(b,-zt),(b,g(b)),(a,g(a))) if s>0 else ((b,-zt),(a,-zt),(a,g(a)),(b,g(b))))])
        p,q=P(x,0,0)[:2],P(x,SL,0)[:2];B.col.append(np.array([[[*p,ZP-.3],[*q,ZP-.3],[*q,ZP+zc]],[[*p,ZP-.3],[*q,ZP+zc],[*p,ZP+zc]]]))
    q4('zsc_white',[P(-hw,SL,PCH-zt),P(hw,SL,PCH-zt),P(hw,0,zc-zt),P(-hw,0,zc-zt)],res=.14)
    o=hw+.1;u0,u1=sorted((top,top+sgn*SL))
    for v0,v1,f in((-o,-hw,'v'),(hw,o,'V')):wbox('zsc_wpanel',u0,u1,v0,v1,0,PCH,f,res=.13,uvm=1.8);wbox('zsc_dbase',u0,u1,v0-(.012 if f=='v' else 0),v1+(.012 if f=='V' else 0),0,.16,f);wbox('zsc_wpanel',u0,u1,v0,v1,0,PCH,'U' if sgn>0 else 'u',res=.13);wcol((u0,v0 if f=='v' else v1),(u1,v0 if f=='v' else v1),-1.,2.4);e=top+sgn*SL;wcol((e,v0),(e,v1),-1,2.4)
    wbox('zsc_wpanel',top-.02,top+.02,-o,o,0,PCH,'u' if sgn>0 else 'U',res=.13,uvm=1.8);wcol((top,-o),(top,o),-1,2.4)
    for y in(1.4,3.4,5.2):
        h=zc-zt+(PCH-zc)*y/SL-.04;k=(PCH-zc)/SL
        for x in((-.55,.55) if hw>1 else(0,)):q4('zsc_down',[P(x-.1,y+.55,h+.55*k),P(x+.1,y+.55,h+.55*k),P(x+.1,y-.55,h-.55*k),P(x-.1,y-.55,h-.55*k)],sub=(1,3));LAMPS.append((*P(x,y,h-.08),3)) if x<=0 else None
        LAMPS.append((*P(0,y,h-.6),1)) if y==3.4 else None
    return P
PW,PE=well(31.5,1,SW_,zt+2.40,True),well(132.7,-1,SW_,zt+2.60,True)
for P in(PW,PE):
    flight(P,SN,SR,ST,-SW_,SW_,'mstone');scol(P,-SW_,SW_,-.02,0,SL,-SR*SN)
    for x in(-SW_+.08,0,SW_-.08):grips(P,x,((-.35,0),(0,0),(SL,-SR*SN),(SL+.35,-SR*SN)));[B.tube('steel',[P(x,y,-y*SR/ST-.05),P(x,y,-y*SR/ST+.86)],.017,6) for y in np.arange(.1,SL,1.45)]
# ---------- 에스컬레이터(멈춰 있고 양 끝을 막음)
PX=well(102.,-1,.65,zt+2.60,False)
for i in range(SN):
    y=i*ST;q4('mbase',[PX(.45,y,-(i+1)*SR),PX(-.45,y,-(i+1)*SR),PX(-.45,y,-i*SR),PX(.45,y,-i*SR)]);q4('msteel',[PX(-.45,y,-(i+1)*SR),PX(.45,y,-(i+1)*SR),PX(.45,y+ST,-(i+1)*SR),PX(-.45,y+ST,-(i+1)*SR)]);q4('yellowm',[PX(-.45,y-.03,-i*SR+.004),PX(.45,y-.03,-i*SR+.004),PX(.45,y,-i*SR+.004),PX(-.45,y,-i*SR+.004)])
for s in(-1,1):
    x=s*.55
    for o in(-1,1):Q=[PX(x+o*.1,0,-.3),PX(x+o*.1,SL,-SR*SN-.0),PX(x+o*.1,SL,-SR*SN+.9),PX(x+o*.1,0,.9)];q4('steel',Q if o<0 else Q[::-1],sub=(6,1))
    q4('steel',[PX(x-.1,0,.9),PX(x+.1,0,.9),PX(x+.1,SL,-SR*SN+.9),PX(x-.1,SL,-SR*SN+.9)][::-1],sub=(1,6));B.tube('rubber',[PX(x,0,.94),PX(x,SL,-SR*SN+.94)],.034,8)
for s in(-1,1):                                                                             # 난간 앞뒤 마구리
    x=s*.55
    for y,z in((SL+.004,-SR*SN),(-.004,0.)):Q=[PX(x-.1,y,z),PX(x+.1,y,z),PX(x+.1,y,z+.9),PX(x-.1,y,z+.9)];q4('steel',Q);q4('steel',Q[::-1])
for u,f in((95.95,'u'),(102.05,'U')):F=wfrm(u,0,f,0. if u<100 else zt);F.box('redm',-.44,.44,-.02,.02,.55,.95,'xXyYzZ');F.box('zm_doorw',-.38,.38,-.024,.024,.60,.90,'yY')
wcol((96.,-.75),(96.,.75),-1.,2.4);wcol((102.,-.75),(102.,.75),0.,zt+2.4)
F=wfrm(96.-.0,0,'u');F.box('mnavy',-.75,.75,-.06,0,2.12,PCH,'xXyz');zs(F,0,2.16,1.3,.2,'yE',True,None,y=-.064)
for u,f,k in((37.5,'U','yW'),(126.7,'u','yE')):F=wfrm(u,0,f);F.box('yellowm',-WO,WO,-.10,0,2.14,PCH,'xXyz');zs(F,0,2.18,2.2,.26,k,True,None,y=-.104)
# ---------- 선로 벽의 역 이름 띠와 그림
for s in(-1,1):
    f='v' if s>0 else 'V'
    for i,u in enumerate(np.arange(UP0+4,UP1-2,4.6)):
        F=wfrm(u,s*(VT-.015),f);k=i%4
        if k in(0,2):zs(F,0,1.36,2.1,.21,'eki',True,None)
        elif k==1:F.box('blackm',-1.32,1.32,-.07,0,.42,1.72,'xXyzZ');zs(F,-.65,.5,1.2,1.12,('wide','wide2')[i//4%2],True,None,y=-.074);zs(F,.65,.5,1.2,1.12,('p0','p3')[i//4%2],True,None,y=-.074)
        else:zs(F,0,.45,2.0,1.1,('wide2','wide')[i//4%2],False,'steel')
# ---------- 매단 안내, 의자, 자판기
for u in(8.,24.,48.,70.,88.,112.,136.):
    zh(u,-2.75,'u',1.7,'nv1','nv1',2.08,PCH);zh(u,2.75,'u',1.7,'nv2','nv2',2.08,PCH)
    if not inb(u,0,3.):zh(u+2.,0,'u',1.9,'yE','yW',2.10,PCH,dark='yellowm')
def bench(u,n=5):
    F=wfrm(u,0,'v');L=n*.55
    for s in(-1,1):
        for k in range(n):
            x=-L/2+.275+k*.55;F.box('zm_seat',x-.24,x+.24,min(s*.10,s*.54),max(s*.10,s*.54),.40,.44,'xXyYzZ');F.box('blackm',x-.24,x+.24,min(s*.05,s*.09),max(s*.05,s*.09),.46,.86,'xXyYZz')
        for k in range(n+1):x=-L/2+k*.55;F.box('blackm',x-.02,x+.02,min(s*.12,s*.52),max(s*.12,s*.52),.60,.64,'xXyYzZ')
    F.box('blackm',-L/2,L/2,-.05,.05,.34,.40,'xXyYzZ')
    for x in(-L/2+.3,L/2-.3):F.box('blackm',x-.04,x+.04,-.04,.04,0,.36,'xXyY');F.box('blackm',x-.05,x+.05,-.36,.36,0,.03,'xXyYZ')
    for x in(-L/2-.10,L/2+.10):F.box('blackm',x-.05,x+.05,-.05,.05,0,PCH,'xXyY',res=.2)                  # 의자 끝의 검은 기둥(사진)
    F.box('steel',-L/2-.14,L/2+.14,-.56,.56,0,1.2,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-L/2-.14,-.56),(L/2+.14,-.56),(L/2+.14,.56),(-L/2-.14,.56))]))
for u in(5.6,16.4,45.,56.,77.4,109.8):bench(u)
for u in(66.,120.):
    for k,nm in enumerate(('vending_white','vending_red')):F=wfrm(u+k*1.1,-.05,'v');PP.place(B,nm,*F.o[:2],PP.facing(*(-F.ey[:2])),ZP)
    F=wfrm(u+.55,0,'v');F.box('steel',-1.1,1.1,-.45,.45,0,2.,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-1.1,-.5),(1.1,-.5),(1.1,.5),(-1.1,.5))]));F=wfrm(u+.55,.40,'V');F.box('msteel',-1.08,1.08,0,.04,0,1.85,'xXyZ');zs(F,0,.6,1.7,1.05,'area')
for u in np.arange(4,UP1-4,15.):
    for v,k in((2.2,'cctv'),(-2.2,'speaker'),(.8,'smoke')):
        if not inb(u,v,.3):p=W3(u,v,PCH);PP.place(B,k,p[0],p[1],0.,p[2])
# ---------- 걷는 구역
OUTZ=wmap(bx(UP0+.002,UP1-.002,-VG,VG));_f=[W3(*p,0) for p in((31.,-1.5),(38.,-1.5),(38.,1.5),(31.,1.5))]
for a,b,w in((31.,38.,1.5),(95.5,102.5,.9),(126.,133.,1.5)):q=[W3(*p,0) for p in((a,-w),(b,-w),(b,w),(a,w))];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))      # 계단 밑
SOLIDZ+=[np.array([wp(*p) for p in c]) for c in(((96.,-.76),(102.05,-.76),(102.05,.76),(96.,.76)),((31.38,-WO),(31.52,-WO),(31.52,WO),(31.38,WO)),((132.68,-WO),(132.82,-WO),(132.82,WO),(132.68,WO)))]
sp_=[wmap(g) for g in(bx(31.5,37.5,-SW_,SW_),bx(126.7,132.7,-SW_,SW_))];full=wmap(bx(UP0-.05,UP1+.05,-VG-.05,VG+.05));RAISEDZ+=[(ZP,False,full.buffer(.0713,join_style=2)),(ZP,False,full.buffer(.0457,join_style=2))]+[(ZU,True,g) for g in sp_]
FREE=bx(UP0,UP1,-VG,VG).buffer(-.55).difference(unary_union([g.buffer(.55) for g in(bx(31.4,37.5,-WO,WO),HX,bx(126.7,132.8,-WO,WO))]))
for u,v in CL:FREE=FREE.difference(Point(u,v).buffer(CR+.55))
for s in SOLIDZ:FREE=FREE.difference(Polygon([Winv(*p) for p in s]).buffer(.55))
g=lambda u,v,h=0.:[*wp(u,v).round(3).tolist(),round(ZP+h,3)]
A_=lambda V:[g(u,v) for u,v in autoroute(FREE,V,.2,48)]
s1=[g(38.8,.65),g(34.5,.65,zt/2),g(32.0,.65,zt-.275)];s2=[g(125.4,.65),g(129.7,.65,zt/2),g(132.2,.65,zt-.275)]
ZJ['route']=A_([(39.6,.65),(48.5,0.),(60.,2.8),(80.,2.8),(99.,2.8),(118.,0.),(124.6,.65)])+s2+s2[::-1]+A_([(124.6,.65),(124.,2.8),(130.,2.8),(137.5,0.),(130.,-2.8),(99.,-2.8),(94.6,0.),(80.,-2.8),(60.,-2.8),(34.,-2.8),(28.,0.),(10.,-2.8),(.6,0.),(10.,2.8),(34.,2.8),(39.6,.65)])+s1+s1[::-1]+A_([(39.6,.65),(48.5,0.)])
R_=[ZJ['route'][0]]
for r in ZJ['route'][1:]:
    k=int(np.ceil(np.hypot(r[0]-R_[-1][0],r[1]-R_[-1][1])/24));a=R_[-1]
    if k:R_+=[[a[j]+(r[j]-a[j])*i/k for j in range(3)] for i in range(1,k+1)]
ZJ['route']=[np.round(r,3).tolist() for r in R_];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(R_),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(R_,R_[1:]))),'m 등',len(LAMPS),'기둥',len(CK))
