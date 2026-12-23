# 후쿠토신선 신주쿠산초메역 승강장(바닥 -11.52). 곧은 섬식 승강장 하나와 위층이 트인 자리 둘
# 길이와 방향은 OSM(확인). 폭(문 사이 12.1m), 기둥 두 줄과 8.1m 간격, 선로 벽까지의 거리는 2018-06 사진 한 곳의 각도로 계산. 가운데 선은 그 사진 자리에 맞춰 OSM보다 1.5m 동쪽
# 트인 자리·둥근 기둥·난간의 모습은 위키미디어 공개 사진(2008~2022)을 보고 눈대중. 바닥 높이, 천장 높이, 트인 자리의 정확한 끝, 선로 깊이는 추정
exec(open(os.path.join(ZDIR,'../z_s3fuku/zsf_util.py')).read())
ZP=ZF_PL;ZU=ZF_UP;UP=ZU-ZP;VC=-1.5;PCH=3.0;UP0,UP1=0.,212.;VE,VG,VT=6.70,6.05,9.9;TU0,TU1=UP0-20,UP1+20;bx=lambda u0,u1,v0,v1:box(u0,v0,u1,v1);WT=.12
HC=[UP+2.5,UP+2.5,UP+2.8]                                                                   # 트인 자리 천장: 위층 천장 높이
V2,V1,VS=bx(11.25,27.4,-3.1,3.05),bx(90.3,101.,-3.1,2.9),bx(-2.,8.5,-1.7,1.7);VP=bx(119.9,130.8,-1.7,1.7)
ST2=9.3+1.5+(31-26)*.3                                                                     # 31단과 계단참
BXP=bx(120.,130.8,-1.7-WT,1.7+WT);NST=bx(196.,UP1,-1.9,1.9)
PLT=bx(UP0,UP1,-VE,VE);INN=PLT.difference(unary_union([BXP,NST]));EL=bx(139.5,141.9,-.5,1.8);INN=INN.difference(EL)
rf('zsf_ptile',INN,0,True,.14,3.,True)
VCL=VE-.15;CEI=bx(UP0,UP1,-VCL,VCL).difference(unary_union([BXP,NST,EL,V2,V1,VS]));rf('zsf_ceil',CEI,PCH,False,.16,2.7)
# ---------- 선로 쪽(사진): 아래 콘크리트, 밝은 회색 판에 보라 판, 위쪽 콘크리트 굴
def br(a,b,*x,st=6.):return sorted({a,b,*[k for k in x if a<k<b],*[round(k,3) for k in np.arange(a+st,b-1,st)]})
for s in(-1,1):
    e=br(TU0,TU1,UP0,UP1);OW=lambda P:[(u,s*v,h) for u,v,h in (P if s>0 else P[::-1])];o=OW
    for a,b in zip(e,e[1:]):
        mid=(a+b)/2;ins=UP0<mid<UP1;far=not UP0-8<mid<UP1+8;V8=VE+1.6;C='zsf_conc'
        if ins:wq(C,o([(b,VCL,PCH),(a,VCL,PCH),(a,VCL,PCH+.45),(b,VCL,PCH+.45)]),res=.3);wq(C,o([(b,VCL,PCH+.45),(a,VCL,PCH+.45),(a,V8,4.3),(b,V8,4.3)]),res=.3)
        else:wq(C,o([(b,VE,3.6),(a,VE,3.6),(a,V8,4.3),(b,V8,4.3)]),res=.3);wq(C,OW([(b,VE,-1.15),(a,VE,-1.15),(a,VE,3.6),(b,VE,3.6)]),res=.3)
        wq(C,o([(b,V8,4.3),(a,V8,4.3),(a,VT,3.8),(b,VT,3.8)]),res=.3)
        wa=lambda m,h0,h1,um,v=VT,**k:wq(m,OW([(a,v,h0),(b,v,h0),(b,v,h1),(a,v,h1)]),uvm=um,**k)
        if far:wa(C,-1.15,3.8,2.,res=.3)
        else:
            wa(C,-1.15,.30,2.,res=.25);wa(C,2.50,3.8,2.,res=.25)
            for h,t in((.30,.05),(-.15,.04),(-.60,.04)):wbox('blackm',a,b,*sorted((s*(VT-.03),s*(VT+.02))),h-t,h,('v' if s>0 else 'V')+'Zz')
            q=OW([(a,VT,.30),(b,VT,.30),(b,VT,2.50),(a,VT,2.50)]);wq('zsf_trk',q,res=.15,UV=[(-s*u/4.8,-h/4.8) for u,_,h in q])
        q=OW([(a,VE,-1.15),(b,VE,-1.15),(b,VT,-1.15),(a,VT,-1.15)]);wq('ballast',q,res=.3,uvm=2.)
        if ins:wq('bwall',OW([(b,VE,-1.15),(a,VE,-1.15),(a,VE,-.002),(b,VE,-.002)]),res=.25,uvm=2.)
        c=s*(VE+1.6)
        for d in(-.533,.533):wq('rail',[(a,c+d-.035,-.90),(b,c+d-.035,-.90),(b,c+d+.035,-.90),(a,c+d+.035,-.90)]);wq('rail',[(a,c+d-.035,-1.05),(b,c+d-.035,-1.05),(b,c+d-.035,-.90),(a,c+d-.035,-.90)]);wq('rail',[(b,c+d+.035,-1.05),(a,c+d+.035,-1.05),(a,c+d+.035,-.90),(b,c+d+.035,-.90)])
    for u in np.arange(TU0,TU1,.75):wbox('bcave',u-.11,u+.11,c-1.,c+1.,-1.15,-1.05,'uUZ')
    for u,f in((TU0,'U'),(TU1,'u')):wbox('bcave',u-.02,u+.02,min(s*VE,s*VT),max(s*VE,s*VT),-1.15,4.3,f)
# ---------- 승강장 문: 10량 x 문 넷(5m마다 하나, 추정). 크림색 문과 흰 덮개(사진)
DC=[8.5+5*k for k in range(40)]
def gates(s):
    a,b=(VG+.03,VG+.40) if s>0 else (-VG-.40,-VG-.03);i='v' if s>0 else 'V';m=.5*(a+b)
    def cab(u0,u1):
        if u1-u0<.05:return
        wbox('zsf_door',u0,u1,a,b,0,1.27,'uUvV',res=.16);wbox('zsf_white',u0-.01,u1+.01,a-.015,b+.015,1.27,1.35,'uUvVZz',res=.2);wbox('mbase',u0,u1,a-.004,b+.004,0,.10,i)
    cab(UP0,DC[0]-1.2);cab(DC[-1]+1.2,UP1)
    for k,c in enumerate(DC):
        for x in(-1.2,1.1):wbox('zsf_white',c+x,c+x+.1,a+.02,b-.02,0,1.27,'uUvVZ',res=.16)
        for x in(-1.1,.01):wbox('zsf_door',c+x,c+x+1.09,m-.03,m+.03,.04,1.20,'uUvVZz',res=.16)
        wbox('blackm',c-.02,c+.02,m-.034,m+.034,.04,1.20,'vV')
        if k<39:cab(c+1.2,c+3.8);F=wfrm(c+2.5,a if s>0 else b,i);F.quad('zm_at',(-.6,-.006,.70),(.32,0,0),(0,0,.32),uv=ZA['deca']);F.quad('zsf_at',(.0,-.006,.74),(1.05,0,0),(0,0,.14),uv=ZF['line'])
    e=br(UP0,UP1,st=4.)
    for a_,b_ in zip(e,e[1:]):
        w=lambda v0,v1,m_,um,h:wq(m_,[(a_,min(s*v0,s*v1),h),(b_,min(s*v0,s*v1),h),(b_,max(s*v0,s*v1),h),(a_,max(s*v0,s*v1),h)],UV=[(0,0),(0,(b_-a_)/um),(abs(v1-v0)/um,(b_-a_)/um),(abs(v1-v0)/um,0)],sub=(3,1))
        w(VG-1.65,VG-1.05,'bdots',.3,.004);w(VE-.13,VE,'edgerib',.6,.004)
    ee=np.linspace(UP0-.3,UP1+.3,60)
    for a_,b_ in zip(ee,ee[1:]):wcol((a_,s*VG),(b_,s*VG),-1.,2.6)
gates(1);gates(-1)
# ---------- 트인 자리: 흰 판으로 두른 위층 가장자리, 흰 난간, 위층 천장과 뒷벽
def face(p,q,h0,h1,mat='zsf_white',uvm=1.):wedge(p,q,h0,h1,mat,uvm=uvm,col=False)
def well(g,hc,sides,tubes=()):
    """sides: 'vVuU' 가운데 난간과 흰 판을 두를 쪽"""
    u0,v0,u1,v1=g.bounds;E=dict(v=((u1,v0),(u0,v0)),V=((u0,v1),(u1,v1)),u=((u0,v0),(u0,v1)),U=((u1,v1),(u1,v0)))
    for k,(p,q) in E.items():
        face(p,q,PCH,UP-.25);face(p,q,UP-.25,UP+.02,'steel')
        if k in sides:rail_(p,q,UP)
    return E
E2=well(V2,HC[0],'vVuU');well(V1,HC[2],'vV');well(VS,HC[1],'')
u0,v0,u1,v1=V2.bounds;rf('zsf_ceil',bx(u0-.05,u1+2.6,v0-.8,v1+.02),HC[0],False,.16,2.7)                                    # 서쪽 유리벽은 위층 구역에 있음
rf('zsf_ptile',unary_union([bx(u0,u1+2.6,v0-.8,v0),bx(u1,u1+2.6,v0,v1)]),UP,True,.2,3.);wedge((u1+2.6,v0-.8),(u0-.05,v0-.8),UP,UP+.9,'zsf_white',col=False,uvm=1.)
wedge((u1+2.6,v0-.8),(u0-.05,v0-.8),UP+.9,UP+2.5,'zsf_dkgl',col=False);wedge((u1+2.6,v1+.02),(u1+2.6,v0-.8),UP,UP+2.5,'zsf_wall',uvm=2.4,col=False);wedge((u1,v1+.02),(u1+2.6,v1+.02),UP,UP+2.5,'zsf_wall',uvm=2.4,col=False);wedge((u0,v0-.8),(u0,v0),UP,UP+2.5,'zsf_wall',uvm=2.4,col=False)
for x in np.arange(u0+2.7,u1+2,2.7):wbox('zsf_white',x-.04,x+.04,v0-.80,v0-.74,UP+.9,UP+2.5,'uUV',res=.2)
F=wfrm(u1+2.58,0,'u');zf(F,-.6,UP+.7,1.9,1.1,'wv',True,'steel') if 0 else None
u0,v0,u1,v1=V1.bounds;rf('zsf_ceil',bx(u0-.05,u1,v0,v1+.2),HC[2],False,.16,2.7);wedge((u1,v0),(u0-.05,v0),UP,UP+2.8,'zsf_wall',uvm=2.4,col=False);wedge((u0-.05,v0),(u0-.05,v1+.2),UP,UP+2.8,'zsf_wall',uvm=2.4,col=False)
# ---------- 계단과 에스컬레이터
def flight3(top,sg,x0,x1):
    P=lambda x,y,z:W3(top+sg*y,-sg*x,UP+z);S=stair2(P,x0,x1,16,15);return P,S
# 남쪽 개찰구: 위 끝 u -2, 북으로 내려감. 북쪽 방의 계단: 위 끝 u 130.8, 남으로 내려감. 저마다 계단 하나와 에스컬레이터 하나
def pit(top,sg,xs,xe,walls):
    """xs: 계단의 x 범위, xe: 에스컬레이터 가운데"""
    P,S=flight3(top,sg,*xs);RN=S[-1][0];D_=-S[-1][1];escal(P,xe,RN,D_);X0,X1=-1.7,1.7;k=1 if xe>xs[1] else -1;xm=xs[1] if k>0 else xs[0]
    for a in np.arange(0,RN-.1,RN/4):ecol(P,xm,a,-D_*a/RN,xm,a+RN/4,-D_*(a+RN/4)/RN)
    for a in(X0,X1):[ecol(P,a,b,-D_*b/RN,a,b+RN/4,-D_*(b+RN/4)/RN,2.4,.2) for b in np.arange(0,RN-.1,RN/4)]
    for y,z in((-.04,0),(RN+.04,-D_)):ecol(P,*((xm,y,z,X1 if k>0 else X0,y,z)),2.2,.1)
    f=lambda y:-D_*y/RN
    for x,s in((X0,1),(X1,-1)):                                                              # 옆 벽
        ys=np.linspace(0,RN,6)
        for a,b in zip(ys,ys[1:]):
            if walls:                                                                         # 아래 승강장에서 보면 벽으로 둘러싸인 칸
                tp=lambda y:min(0.,f(y)+PCH+.6) if y<RN-.01 else -D_+PCH;Q=[P(x,a,-UP),P(x,b,-UP),P(x,b,tp(b)),P(x,a,0. if a<.01 else tp(a))];U=[(q_/1.2,0) for q_ in(a,b)]
                U=[(a/2.4,0),(b/2.4,0),(b/2.4,-(tp(b)+UP)/2.4),(a/2.4,-(tp(a)+UP)/2.4)]
            else:Q=[P(x,a,f(a)-.6),P(x,b,f(b)-.6),P(x,b,f(b)+.95),P(x,a,f(a)+.95)];U=[(0,0),(1,0),(1,-1),(0,-1)]
            m='zsf_wall' if walls else 'zsf_white'
            (q4(m,Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],res=.15,UV=U if s>0 else [U[1],U[0],U[3],U[2]]))
            if not walls:q4(m,Q[::-1] if s>0 else [Q[1],Q[0],Q[3],Q[2]][::-1],res=.2)
    if walls:
        q4('zsf_ceil',[P(X0,RN,PCH-UP),P(X1,RN,PCH-UP),P(X1,5.0,-.35),P(X0,5.0,-.35)],res=.16,uvm=2.7);q4('zsf_wall',[P(X0,5.,-.35),P(X1,5.,-.35),P(X1,5.,-.25),P(X0,5.,-.25)],res=.2)
        for y in(6.4,8.4,10.4):z=-.35+(PCH-UP+.35)*(y-5)/(RN-5);k_=(PCH-UP+.35)/(RN-5);[q4('tube',[P(x-.05,y+.5,z+.5*k_-.03),P(x+.05,y+.5,z+.5*k_-.03),P(x+.05,y-.5,z-.5*k_-.03),P(x-.05,y-.5,z-.5*k_-.03)],sub=(1,3)) for x in(-1.1,1.1)];LAMPS.append((*P(0,y,z-.15),3))
        LAMPS.append((*P(0,.6,2.2),3));LAMPS.append((*P(0,-.9,1.9),1));LAMPS.append((*P(0,2.6,1.6),3))
        for y in(1.,3.5,6.,8.5,10.8):LAMPS.append((*P(0,y,f(min(y,RN))+1.8),1))
    else:
        q4('zsf_white',[P(X0,0,-.6),P(X0,RN,-D_-.6),P(X1,RN,-D_-.6),P(X1,0,-.6)],res=.2);two('zsf_white',[P(X0,0,-.6),P(X1,0,-.6),P(X1,0,-.01),P(X0,0,-.01)],res=.2)
        LAMPS.append((*P(0,-.9,1.9),1))
        for y in(1.,4.,7.,10.):LAMPS.append((*P(0,y,f(y)+1.9),1))
    for x in(xs[0]+.4,(xs[0]+xs[1])/2,xs[1]-.4):
        q=[P(x,0,-UP),P(x,RN,-UP),P(x,0,-.4)];B.col.append(np.array([q]))                       # 계단 밑의 안 보이는 빈 곳을 메움
    return P,S,RN,D_
PS,SS,RN,DR=pit(-2.,1,(-1.62,.25),.95,False);PN,SN__,_,_=pit(130.8,-1,(-.25,1.62),-.95,True)
print('계단 길이',RN,'아래 끝',-2+RN,130.8-RN)
BXP=bx(130.8-RN,130.8,-1.7-WT,1.7+WT)
# 트인 자리로 내려오는 에스컬레이터 둘(사진: 유리 너머로 보이는 것)
PE=lambda x,y,z:W3(101.-y,x-.1,UP+z);[escal(PE,x,10.8,UP) for x in(-.75,.75)]
for x in(-1.46,1.46):
    for a in np.arange(0,10.7,2.7):ecol(PE,x,a,-UP*a/10.8,x,a+2.7,-UP*(a+2.7)/10.8)
LAMPS.append((*PE(0,-.9,1.9),1))
for y,z in((-.05,0),(10.85,-UP)):ecol(PE,-1.46,y,z,1.46,y,z,2.2,.1)
# 막힌 아래쪽(에스컬레이터 밑)
def under(u0,u1,v0,v1,sg,back):
    """계단 밑의 낮은 곳을 두르는 흰 벽: 머리가 닿는 높이까지"""
    P=lambda u:(u0 if sg>0 else u1);a,b=(u0,v0),(u1,v1)
    for p,q in(((u1,v0),(u0,v0)),((u0,v1),(u1,v1)),((u0,v0),(u0,v1)),((u1,v1),(u1,v0))):bwall(q,p,PCH,'zsf_white',1.2,'blackm',.12) if 0 else None
UB=[]
for u0,u1,v0,v1,hi in((UP0+.0,4.3,-1.82,1.82,0),(94.6,101.,-1.68,1.48,1)):                     # 계단 밑의 창고 벽. 높이는 계단 밑면까지
    top=lambda u:min(PCH,(UP-.6-DR*(u+2.)/RN) if not hi else (UP-.6-UP*(101.-u)/10.8))
    for v,s in((v0,-1),(v1,1)):
        e=np.linspace(u0,u1,4)
        for a,b in zip(e,e[1:]):Q=[(a,v,0),(b,v,0),(b,v,top(b)),(a,v,top(a))];wq('zsf_wall',Q if s<0 else [Q[1],Q[0],Q[3],Q[2]],res=.15,uvm=2.4);wcol((a,v),(b,v),0,2.4)
    for u,f in((u0,'u'),(u1,'U')):
        if hi or f=='U':h=top(u);wq('zsf_wall',[(u,v1,0),(u,v0,0),(u,v0,h),(u,v1,h)] if f=='u' else [(u,v0,0),(u,v1,0),(u,v1,h),(u,v0,h)],res=.15,uvm=2.4);wcol((u,v0),(u,v1),0,2.4)
    UB.append(bx(u0,u1,v0,v1))
SLP=[bx(-2.,-2+RN,-1.7,1.7),bx(90.2,101.,-1.68,1.48)]
# 북쪽 방 계단 칸을 승강장에서 본 바깥 벽
u0,v0,u1,v1=BXP.bounds
for v,f in((v0,'v'),(v1,'V')):
    wbox('zsf_wall',u0,u1,v-.001,v+.001,0,PCH,f,res=.15,uvm=2.4);wbox('blackm',u0,u1,v-.012,v+.012,0,.14,f);e=np.linspace(u0,u1,5);[wcol((a,v),(b,v),-1.,2.6) for a,b in zip(e,e[1:])]
wq('zsf_wall',[(u1,v0,0),(u1,v1,0),(u1,v1,PCH),(u1,v0,PCH)],res=.15,uvm=2.4);wcol((u1,v0),(u1,v1),-1.,2.6)
for a,b in((v0,v0+WT),(v1-WT,v1)):wq('zsf_wall',[(u0,b,0),(u0,a,0),(u0,a,PCH),(u0,b,PCH)],res=.12)
F=wfrm(u0,0,'u');F.box('mnavy',-1.8,1.8,-.10,0,2.34,PCH-.02,'xXyz');zf(F,0,2.40,2.9,.45,'nMS',True,None,y=-.104);F=wfrm(u1,0,'U');zf(F,0,.8,2.6,.30,'line',True,'blackm');zs(F,-1.1,1.25,.95,1.2,'bp0',False,'steel');zs(F,.6,1.25,1.7,1.15,'area',False,'steel')
# ---------- 북쪽 끝의 계단(지하 1층으로 바로 오름. 첫 계단참에서 막음)과 양 끝 벽
u0,v0,u1,v1=NST.bounds;PQ=lambda x,y,z:W3(u0+5.4-y,x,18*.165+z);flight(PQ,18,.165,.3,-.05,1.78,'mstone');escal(lambda x,y,z:W3(u0+9.6-y,x,4.6+z),-1.,9.6,4.6)
q4('mstone',[PQ(-.05,-3.,0),PQ(1.78,-3.,0),PQ(1.78,0,0),PQ(-.05,0,0)][::1],res=.16,uvm=2.5)
for x,s in((-1.78,1),(1.78,-1)):
    for a,b in((u0,u0+4.5),(u0+4.5,u0+9.6)):Q=[W3(b,x,0),W3(a,x,0),W3(a,x,3.+4.4*(a-u0)/9.6),W3(b,x,3.+4.4*(b-u0)/9.6)];q4('zsf_wall',Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],res=.15,uvm=2.4)
q4('zsf_ceil',[W3(u0,-1.78,3.),W3(u0,1.78,3.),W3(u0+9.6,1.78,7.4),W3(u0+9.6,-1.78,7.4)][::-1],res=.16,uvm=2.7);wq('shutterw',[(u0+8.4,1.78,0),(u0+8.4,-1.78,0),(u0+8.4,-1.78,7.4),(u0+8.4,1.78,7.4)],res=.15,uvm=1.92)
for x in(.03,1.7):grips(PQ,x,[(0,0),(5.4,-2.97),(5.7,-2.97)])
for u in(u0+1.5,u0+4.,u0+6.6):LAMPS.append((*W3(u,0,1.6+.46*(u-u0)),1));LAMPS.append((*W3(u,0,2.7+.46*(u-u0)),3))
for v,f in((v0,'v'),(v1,'V')):wbox('zsf_wall',u0,u1,v-.001,v+.001,0,PCH,f,res=.15,uvm=2.4);wbox('blackm',u0,u1,v-.012,v+.012,0,.14,f);[wcol((a,v),(a+4.,v),-1.,2.6) for a in np.arange(u0,u1,4.)]
for a,b in((v0,v0+.12),(v1-.12,v1)):wq('zsf_wall',[(u0,b,0),(u0,a,0),(u0,a,PCH),(u0,b,PCH)],res=.12)
wcol((u0-.02,v0),(u0-.02,v1),-.5,2.6);F=wfrm(u0,0,'u');F.box('mnavy',-1.9,1.9,-.10,0,2.34,PCH-.02,'xXyz');zf(F,-.1,2.40,2.9,.45,'nMS',True,None,y=-.104);F.box('redm',-1.7,1.7,-.02,.0,.72,.98,'yYzZ')
for u,f in((UP0,'U'),(UP1,'u')):
    for a,b in(((-VE,VE),) if u==UP0 else ((-VE,-1.9),(1.9,VE))):wq('zsf_wall',[(u,a,0),(u,b,0),(u,b,PCH),(u,a,PCH)] if f=='U' else [(u,b,0),(u,a,0),(u,a,PCH),(u,b,PCH)],res=.15,uvm=2.4)
    wcol((u+(.02 if f=='U' else -.02),-VE),(u+(.02 if f=='U' else -.02),VE),-1.,2.6)
for a,b in bwalls(orient(EL)):bwall(a,b,PCH,'zsf_perf',.6,'blackm',.12)
liftdoor((141.9,-.5),(141.9,1.8))
# ---------- 기둥: 흰 판을 두른 둥근 기둥(사진: 두 줄, 8.1m 간격). 트인 자리에서는 위층 천장까지
free=lambda u,v,d:not any(g.buffer(d).contains(Point(u,v)) for g in(BXP,EL,NST,*SLP,*UB))
SPN=[]
for k in range(27):
    u=5.7+8.1*(k-0)
    for v in(-1.95,1.95):
        vv=v if free(u,v,.95) else np.sign(v)*2.9
        if u>UP1-1.5 or not free(u,vv,.5):continue
        h=HC[0] if V2.contains(Point(u,vv)) else HC[2] if V1.buffer(-.5).contains(Point(u,vv)) else PCH
        pcol(u,vv,.42,h,'zsf_white','steel');p=wp(u,vv)
        for z in np.arange(1.05,h-.1,1.05):B.lathe('mbase',*p,[(.4215,ZP+z),(.4215,ZP+z+.014)],32)
        SPN.append((u,vv))
        if k%2==0:
            t=ZF['col3' if vv<0 else 'col4'];R2=.426
            for ph in(0,np.pi):
                th=np.linspace(-.95,.95,13)+FA+ph;V=np.array([[p[0]+R2*np.cos(x),p[1]+R2*np.sin(x),ZP+z] for z in(1.05,2.45) for x in th]);B.addfix('zsf_at',V,np.array([[np.cos(x),np.sin(x),0] for _ in(0,1) for x in th]),np.array([[t[0]+(t[2]-t[0])*j/12,y] for y in(t[3],t[1]) for j in range(13)]),[q for j in range(12) for q in([j,j+1,j+14],[j,j+14,j+13])])
# ---------- 선로 벽: 보라 판과 역 이름, 그림
for s in(-1,1):
    f='v' if s>0 else 'V'
    for i,u in enumerate(np.arange(UP0+5,UP1-3,7.2)):
        F=wfrm(u,s*(VT-.01),f)
        if i%2==0:F.quad('zsf_at',(-1.2,-.008,.32),(2.4,0,0),(0,0,2.16),uv=ZF['wv'],res=.2) if 0 else zf(F,0,.32,2.4,2.16,'wv',False,None,y=-.004);zf(F,0,1.02,2.2,.22,'eki',True,'msteel')
        else:zs(F,0,.85,1.9,1.05,('wide','wide2','area')[i//2%3],i%4==1,'steel')
    for u in(15.,48.,72.,112.,150.,180.):zfh(u,s*3.4,'u',2.4,'n4' if s>0 else 'n3','n4' if s>0 else 'n3',2.42 if not V2.contains(Point(u,s*3.)) else 2.42,PCH,'blackm')
for u in(64.,86.,136.,187.):zfh(u,0,'u',2.6,'nMS','y58',2.42,PCH)
# ---------- 의자, 자판기, 안내판
def bench(u,v,n=4):
    F=wfrm(u,v,'v')
    for k in range(n):x=(k-(n-1)/2)*.56;F.box('mnavy',x-.24,x+.24,-.24,.20,.40,.45,'xXyYzZ');F.box('mnavy',x-.24,x+.24,.18,.24,.45,.84,'xXyYZ')
    F.box('msteel',-n*.28,n*.28,-.04,.02,.32,.40,'xXyYzZ')
    for x in(-n*.2,n*.2):F.box('msteel',x-.03,x+.03,-.03,.03,0,.34,'xXyY');F.box('msteel',x-.04,x+.04,-.25,.25,0,.03,'xXyYZ')
    F.box('steel',-n*.28,n*.28,-.26,.26,0,1.2,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-n*.28,-.27),(n*.28,-.27),(n*.28,.27),(-n*.28,.27))]))
for u in(18.,34.,66.5,82.,108.5,149.,174.,190.):bench(u,.3)
def board(u,v):
    F=wfrm(u,v,'u')
    for x in(-.95,.95):F.box('mnavy',x-.04,x+.04,-.04,.04,0,2.1,'xXyYZ')
    F.box('mnavy',-.95,.95,-.03,.03,.7,2.05,'yYzZ');F.quad('zsc_atlit',(-.9,-.034,.75),(1.8,0,0),(0,0,1.25),uv=ZC['area'],sub=(3,2));F.quad('zsc_atlit',(.9,.034,.75),(-1.8,0,0),(0,0,1.25),uv=ZC['fare'],sub=(3,2));F.box('steel',-1.,1.,-.05,.05,0,2.,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-1.,-.06),(1.,-.06),(1.,.06),(-1.,.06))]))
for u in(27.,75.,157.,181.):board(u,0.)
for u in(58.5,165.):
    F=wfrm(u,0,'v')
    for k,nm in enumerate(('vending_white','vending_red')):PP.place(B,nm,*F.p((-.55+k*1.1,.0,0))[:2],PP.facing(*(-F.ey[:2])),ZP)
    F.box('steel',-1.1,1.1,-.45,.45,0,2.,'',collide=True);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-1.1,-.47),(1.1,-.47),(1.1,.47),(-1.1,.47))]));F.box('msteel',-1.08,1.08,.40,.44,0,1.85,'xXYZ')
# ---------- 등: 선로 쪽을 따라 두 줄(사진), 가운데 드문드문, 트인 자리의 둥근 등
BLKD=wmap(CEI.buffer(-.1));MC=ZP+PCH
for v in(-VG+.35,VG-.35):tubesT(UP0+.4,UP1-.3,v,5.,4.8)
for u in np.arange(UP0+9,UP1-15,5.4):mlight(wp(u,-1.2),wp(u,1.2))
def dl(u,v,h):
    p=wp(u,v);t=np.linspace(0,2*np.pi,13)[:-1]
    for m_,r,z in(('zsc_down',.15,h-.006),('msteel',.185,h-.003)):c=np.array([*p,ZP+z]);V=np.vstack([c,c+np.c_[np.cos(t)*r,np.sin(t)*r,0*t]]);B.addfix(m_,V,np.tile([0,0,-1.],(13,1)),V[:,:2],[[0,i+1,(i+1)%12+1] for i in range(12)])
    for z in(h-.05,):LAMPS.append((*p,ZP+z,8))
for g,h in((V2,HC[0]),(V1,HC[2])):
    a0,b0,a1,b1=g.bounds
    for u in np.arange(a0+2.2,a1-1,2.7):
        for v in(-2.2,0.1,2.3):dl(u,v,h) if not(g is V1 and abs(v)<1) else None
        LAMPS.append((*W3(u,0,h-1.6),1)) if int(u/2.7)%2==0 or g is V1 else None
        LAMPS.append((*W3(u,0,h-2.2),9))
fill(np.arange(UP0+1.5,UP1,3.3),(-4.6,-1.5,1.5,4.6),INN.buffer(-.2),6)
for u in np.arange(UP0+2,UP1,5.):
    for s in(-1,1):LAMPS.append((*W3(u,s*(VE+1.3),2.2),1));LAMPS.append((*W3(u+2.5,s*(VE+1.6),1.6),2))
TA=INN.buffer(-.2)
for c in CL:TA=TA.difference(Point(c[:2]).buffer(c[2]+.18))
for g in(*UB,*SLP):TA=TA.difference(g)
for L in([(10.6,1.),(10.6,4.4)],[(10.6,1.),(10.6,-4.4)],[(118.,.9),(118.,4.4)],[(118.,.9),(118.,-4.4)]):tline(L,TA)
for i,u in enumerate(np.arange(60,UP1-18,11.)):
    for v,k in((3.6,'cctv'),(-3.6,'speaker'),(2.6,'smoke')):
        if free(u,v,.3) and not V1.contains(Point(u,v)):PP.place(B,k,*wp(u,v),0.,ZP+PCH)
# ---------- 걷는 구역
edgefloor(INN.difference(NST));OUTZ=wmap(bx(UP0+.03,UP1-.03,-VG,VG));cc=lambda g:np.array(wmap(orient(g)).exterior.coords)[:-1]
SOLIDZ+=[cc(NST),cc(EL),*[cc(g) for g in UB]]
SOLIDZ.append(cc(bx(130.8-RN,130.8,-1.82,.25)))                                                   # 북쪽 계단 칸의 에스컬레이터 쪽 (x=v)
SOLIDZ.append(cc(bx(-2+4.3,-2+RN,-1.7,-.25)));SOLIDZ.append(cc(SLP[1]));SOLIDZ.append(cc(bx(130.7,130.85,-1.82,1.82)));SOLIDZ.append(cc(bx(130.8-RN,130.8,1.62,1.84)))
full=wmap(bx(UP0-.05,UP1+.05,-VG-.05,VG+.05));sS=wmap(bx(-2.,-2+RN,-.25,1.62));sN=wmap(bx(130.8-RN,130.8,.25,1.62))
RAISEDZ+=[(ZP,False,full.buffer(.0713,join_style=2)),(ZP,False,full.buffer(.0457,join_style=2)),(ZP,False,full.segmentize(1.37).buffer(.0619,join_style=2)),(ZU,True,sS),(ZU,True,sN)]
FREE=bx(UP0+.1,UP1-.1,-VG,VG).buffer(-.55).difference(unary_union([g.buffer(.6,join_style=2) for g in(BXP,NST,EL,*UB,*SLP)]))
for c in CL:FREE=FREE.difference(Point(c[:2]).buffer(c[2]+.55))
for s in SOLIDZ:FREE=FREE.difference(Polygon([Winv(*p) for p in s]).buffer(.55))
g=lambda u,v,h=0.:(u,v,h);A_=lambda V:[(u,v,0.) for u,v in autoroute(FREE,V,.25,40)]
def climb(top,sg,v,S):return [(top+sg*y,v,UP+z) for y,z in [(RN+.7,-DR)]+[(a+(b-a)*t,c+(d-c)*t) for (a,c),(b,d) in list(zip(S,S[1:]))[::-1] for t in(.95,.5) if abs(d-c)>.1]+[(.3,-.15)]]
cS,cN=climb(-2.,1,.70,SS),climb(130.8,-1,.95,SN__);bS,bN=(-2+RN+1.2,.7),(130.8-RN-1.2,.95)
R_=A_([bS,(6.,-3.6),(1.,-3.),(1.,4.),(20.,3.6),(33.,-3.5),(47.,.5),(62.,2.),(70.,-3.),(84.,2.),(89.,0.),(96.,-3.5),(104.,0.),(110.,3.5),bN])+cN+cN[::-1]+A_([bN,(118.,3.6),(133.,0.),(138.,-2.),(146.,2.),(170.,-3.),(194.,0.),(210.,3.6),(192.,2.),(210.,-3.6),(180.,-3.6),(140.,-3.6),(120.,-3.8),(100.,3.6),(80.,-3.7),(50.,-3.7),(20.,-3.7),bS])+cS+cS[::-1]
ZJ['route']=[[*wp(u,v).round(3).tolist(),round(ZP+h,3)] for u,v,h in split(R_,15)];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(ZJ['route']),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(ZJ['route'],ZJ['route'][1:]))),'m 등',len(LAMPS),'기둥',len(CL))
