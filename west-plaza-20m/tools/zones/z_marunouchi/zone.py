# 마루노우치선 신주쿠역 승강장(지하 2층 아래). 기둥 자리와 휜 선은 실내지도(확인), 폭·천장·문·띠는 2018-05 사진 네 곳의 각도로 계산,
# 바닥 높이·계단 단 수·동쪽 끝은 추정. 서쪽 계단은 메트로 서쪽 개찰구 안, 동쪽 계단은 동쪽 개찰구 안으로 올라간다
exec(open(os.path.join(ZDIR,'../z_marunouchi/zm_util.py')).read())
UP0,UP1=UW1+SL,113.5;VE,VG,VT=6.5,5.95,9.8;UE2=UE1-SL;TU0,TU1=UP0-20.,UP1+16.              # 승강장 서·동 끝, 끝선·문 안쪽·선로 벽, 동쪽 계단 아래 끝, 선로 양 끝
PIT=5.02;U0=-1.61                                                                          # 기둥 간격(실내지도)
# ---------- 바닥: 12 x 12장(한 변 .418m)이 기둥 한 칸. 가운데 줄은 어두운 판이 섞인 무늬
br=lambda a,b,*x:[k for k in sorted({a,b,*x,*[U0+PIT*i for i in range(-20,40)]}) if a<=k<=b]
def slab(mat,us,v0,v1,h,up=True,res=.10,collide=False,uvm=PIT):
    for a,b in zip(us,us[1:]):
        if b-a<1e-3:continue
        c=[(a,v0),(b,v0),(b,v1),(a,v1)];c=c if up else c[::-1];t=[((v+PIT/2)/uvm,(u-U0)/uvm) if up else ((u-U0)/uvm,v/uvm) for u,v in c];wq(mat,[(*p,h) for p in c],res=res,UV=t,sub=(2,1) if up else (1,1),collide=collide)
HM=PIT/2
slab('zm_pdia',br(UP0,UP1,UE2,UE1),-HM,HM,0.) if 0 else None
for a,b,vs in((UP0,UE2,((-VE,-HM,'zm_pfloor'),(-HM,HM,'zm_pdia'),(HM,VE,'zm_pfloor'))),(UE2,UE1,((-VE,-EV,'zm_pfloor'),(EV,VE,'zm_pfloor'))),(UE1,UP1,((-VE,-HM,'zm_pfloor'),(-HM,HM,'zm_pdia'),(HM,VE,'zm_pfloor')))):
    for v0,v1,m in vs:slab(m,br(a,b),v0,v1,0.,collide=True)
# ---------- 천장: 가로로 놓인 금속 띠, 양쪽 끝의 턱과 경사진 회색 면
VC=6.26;CU=4.9                                                                             # 천장 끝(사진), 띠 14개가 4.9m
for a,b,vs in((UP0,UE2-.3,((-VC,VC),)),(UE2-.3,UE1,((-VC,-EV),(EV,VC))),(UE1,UP1,((-VC,VC),))):
    for v0,v1 in vs:slab('zm_pceil',br(a,b),v0,v1,PCH,False,.12,uvm=CU)
for s in(-1,1):
    e=br(TU0,TU1,UP0,UP1);X=lambda P:[(u,s*v,h) for u,v,h in P];OW=lambda P:X(P)[::-1] if s>0 else X(P)
    for a,b in zip(e,e[1:]):
        mid=(a+b)/2;ins=UP0<mid<UP1;o=(lambda P:X(P) if s>0 else X(P)[::-1])
        far=not UP0-8<mid<UP1+6;R_=.3 if far else .14
        if ins:
            wq('zm_soffit',o([(b,VC,PCH-.02),(a,VC,PCH-.02),(a,VC,PCH+.10),(b,VC,PCH+.10)]));wq('zm_soffit',o([(b,VC,PCH+.10),(a,VC,PCH+.10),(a,8.2,3.22),(b,8.2,3.22)]),res=.2)
        else:wq('zm_soffit' if not far else 'bcave',o([(b,VE,3.22),(a,VE,3.22),(a,8.2,3.22),(b,8.2,3.22)]),res=.3);wq('bwall' if not far else 'bcave',OW([(a,VE,-1.15),(b,VE,-1.15),(b,VE,3.22),(a,VE,3.22)]),res=.3)
        wq('zm_soffit',o([(b,8.2,3.22),(a,8.2,3.22),(a,9.25,3.22),(b,9.25,3.22)]),res=.2)
        # 선로 벽: 황토색 타일, 붉은 띠, 위쪽 흰 타일, 안으로 굽은 윗부분
        wa=lambda m,h0,h1,um,v=VT,**k:wq(m,OW([(b,v,h0),(a,v,h0),(a,v,h1),(b,v,h1)]),uvm=um,**k)
        if far:wa('bwall',-1.15,2.65,2.,res=.3)
        else:wa('bwall',-1.15,-.55,2.,res=.2);wa('zm_wtile',-.55,1.57,1.2,res=.13);wa('zm_band',1.57,1.82,1.,VT-.012,res=.2);wa('zm_wup',1.82,2.65,1.2,res=.13)
        wq('zm_wup' if not far else 'bwall',OW([(b,VT,2.65),(a,VT,2.65),(a,VT-.20,3.05),(b,VT-.20,3.05)]),res=.2,uvm=1.2);wq('zm_soffit',OW([(b,VT-.20,3.05),(a,VT-.20,3.05),(a,9.25,3.22),(b,9.25,3.22)]))
        q=X([(a,VE,-1.15),(b,VE,-1.15),(b,VT,-1.15),(a,VT,-1.15)]);wq('ballast',q if s>0 else q[::-1],res=.3,uvm=2.)
        if ins:wq('bwall',OW([(a,VE,-1.15),(b,VE,-1.15),(b,VE,-.002),(a,VE,-.002)]),res=.2,uvm=2.)
    c=s*8.15
    for d in(-.7175,.7175):wbox('rail',TU0,TU1,c+d-.035,c+d+.035,-1.05,-.90,'vVZ')
    wbox('dwhite',TU0,TU1,s*9.35-.06,s*9.35+.06,-.98,-.80,'vVZ')                              # 전기를 보내는 셋째 레일의 덮개(추정)
    for u in np.arange(TU0,TU1,.7):wbox('bcave',u-.11,u+.11,c-1.15,c+1.15,-1.15,-1.05,'uUZ')
    for u,f in((TU0,'U'),(TU1,'u')):wbox('bcave',u-.02,u+.02,min(s*VE,s*VT),max(s*VE,s*VT),-1.15,3.3,f)
# ---------- 승강장 끝: 문 줄(6m마다 하나, 높이 1.3m), 노란 점자블록, 홈 파인 판
def gates(s):
    a,b=(5.98,6.33) if s>0 else (-6.33,-5.98);i,o=('v','V') if s>0 else ('V','v');m=.5*(a+b)
    def cab(u0,u1):
        if u1-u0<.05:return
        wbox('zm_box',u0,u1,a,b,0,1.24,'uUvV',res=.14);wbox('zm_box',u0-.01,u1+.01,a-.015,b+.015,1.24,1.30,'uUvVZz')
        for q in(u0+.55,u1-.55):wbox('mbase',q-.004,q+.004,a-.002,b+.002,.02,1.24,i)
    cab(UP0,-20.6-1.27)
    for k in range(-4,14):
        c=3.4+6*k
        for x in(-1.27,.88):wbox('zm_red',c+x,c+x+.39,a+.05,b-.05,0,1.24,'uUvVZ',res=.14)
        for x in(-.88,.01):wbox('zm_doorw',c+x,c+x+.87,m-.03,m+.03,.04,1.18,'uUvVZz',res=.14);wbox('kstrip',c+x+.02,c+x+.85,m-.034,m+.034,.04,.12,'vV')
        cab(c+1.27,c+4.73 if k<13 else UP1);F=wfrm(c+(1.75 if s<0 else -1.75) if k>-4 else c+1.8,a if s>0 else b,i)
        F.quad('zm_at',(-.24,-.006,.62),(.48,0,0),(0,0,.48),uv=ZA['deca']);F.box('ledblue',-.03,.03,-.018,-.015,1.26,1.28,'y')
        if -20<c<UP1-2 and not UE2-3<c<UE1+2:                                              # 줄 서는 선과 파란 안내 띠
            for x in(-1.05,-.55,.55,1.05):q=sorted((s*2.9,s*4.95));wbox('bluem' if k%2 else 'mbase',c+x-.025,c+x+.025,*q,0,.003,'Z')
            q=sorted((s*4.72,s*4.95));wq('zm_at',[(c-1.15,q[0],.004),(c+1.15,q[0],.004),(c+1.15,q[1],.004),(c-1.15,q[1],.004)],UV=[(ZA['qb' if k%2 else 'qc'][x],ZA['qb'][y]) for x,y in((0,3),(0,1),(2,1),(2,3))],sub=(4,1))
    e=br(UP0,UP1)
    for a_,b_ in zip(e,e[1:]):
        w=lambda v0,v1,m_,um,h:wq(m_,[(a_,min(s*v0,s*v1),h),(b_,min(s*v0,s*v1),h),(b_,max(s*v0,s*v1),h),(a_,max(s*v0,s*v1),h)],UV=[(0,0),(0,(b_-a_)/um),(abs(v1-v0)/um,(b_-a_)/um),(abs(v1-v0)/um,0)],sub=(4,1))
        w(5.25,5.85,'bdots',.3,.004);w(6.35,6.5,'edgerib',.6,.004)
    ee=np.linspace(UP0-.3,UP1+.3,30)
    for a_,b_ in zip(ee,ee[1:]):wcol((a_,s*VG),(b_,s*VG),-1.,2.4)
gates(1);gates(-1)
# ---------- 천장의 등: 양쪽 끝을 따라 이어지는 빛줄기, 가운데의 짧은 등
def trough(u0,u1,v,w=.26):
    n=max(1,round((u1-u0)/2.5));e=np.linspace(u0,u1,n+1)
    for a,b in zip(e,e[1:]):
        wq('mrefl',[(a,v+w/2,PCH-.012),(b,v+w/2,PCH-.012),(b,v-w/2,PCH-.012),(a,v-w/2,PCH-.012)],sub=(2,1))
        for d in(-.055,.055):wbox('tube',a+.03,b-.03,v+d-.022,v+d+.022,PCH-.05,PCH-.02,'uUvVz')
        for d in(-1,1):wbox('blackm',a,b,v+d*(w/2+.02)-.02,v+d*(w/2+.02)+.02,PCH-.035,PCH,'vVz')
        for t in(.25,.75):LAMPS.append((*W3(a+(b-a)*t,v,PCH-.06),7))
for s in(-1,1):
    trough(UP0+.4,UP1-.4,s*5.02)
    for u in np.arange(UP0+1.2,UP1,2.5):LAMPS.append((*W3(u,s*6.75,PCH-.02),1))          # 보정: 빛줄기의 옆빛이 선로 벽까지 가는 몫(굽는 도구의 관은 아래로만 비춘다)
def cross(u,v,L=1.25,along='v'):
    x=(.13,L/2) if along=='v' else (L/2,.13);wbox('msteel',u-x[0],u+x[0],v-x[1],v+x[1],PCH-.05,PCH,'uUvV');wq('mrefl',[(u-x[0],v+x[1],PCH-.05),(u+x[0],v+x[1],PCH-.05),(u+x[0],v-x[1],PCH-.05),(u-x[0],v-x[1],PCH-.05)],sub=(2,2));y=(.03,L/2-.04) if along=='v' else (L/2-.04,.03);wbox('tube',u-y[0],u+y[0],v-y[1],v+y[1],PCH-.075,PCH-.05,'uUvVz');LAMPS.append((*W3(u,v,PCH-.10),3))
CT=[U0+PIT*(i+.5) for i in range(-5,23)]
for i,u in enumerate(CT):
    if UE2-1.5<u<UE1+.5 or u>UP1-4:continue
    for v in((-1.9,1.9) if i%2 else (0.,)):cross(u,v)
    if i%4==2:                                                                             # 붉은 테를 두른 검은 환기구
        wbox('zm_red',u+.95,u+2.55,-.55,.55,PCH-.02,PCH,'uUvVz');wbox('blackm',u+1.0,u+2.5,-.5,.5,PCH-.025,PCH-.02,'z');[wbox('dback',u+1.0+q*.12,u+1.03+q*.12,-.5,.5,PCH-.05,PCH-.02,'uUz') for q in range(13)]
# ---------- 기둥: 실내지도 B2의 자리. 흰 둥근 기둥에 쇠띠 두 줄
KP=[]
for c,ps in load('Fixture','B2'):
    p=ps[0];m=(p.max(0)+p.min(0))/2;d=p.max(0)-p.min(0);u,v=Winv(*m)
    if not (UP0+.5<u<UP1-.5 and abs(v)<4.6):continue
    KP.append((u,v,m,d[0],len(p)<9))
KSK=[Winv(-23.21,288.91)[0],Winv(16.65,293.64)[0]]                                          # 둥근 붙박이 칸이 감싼 가운데 기둥(사진)
def ring(c,r,h0,h1,z=ZP):
    t=np.linspace(0,2*np.pi,17)
    for a,b in zip(t,t[1:]):p,q=[c[0]+r*np.cos(a),c[1]+r*np.sin(a)],[c[0]+r*np.cos(b),c[1]+r*np.sin(b)];B.col.append(np.array([[[*p,z+h0],[*q,z+h0],[*q,z+h1]],[[*p,z+h0],[*q,z+h1],[*p,z+h1]]]))
CI=0
for u,v,m,d,sq in sorted(KP,key=lambda k:k[0]):
    if any(abs(u-k)<.5 and abs(v)<1 for k in KSK):continue
    a=ctr(u)[1];e=np.array([np.cos(a),np.sin(a)]);n=np.array([-e[1],e[0]]);CI+=1
    if sq:
        B.box('zm_col',(*m,ZP),e*.40,n*.40,PCH,.10,2.,True);SOLIDZ.append(np.array([m+e*x*.41+n*y*.41 for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]));continue
    r=.275 if d<.7 else d/2-.03
    B.lathe('zm_col',*m,[(r,ZP+.08),(r,ZP+PCH)],32,res=.10);B.lathe('mbase',*m,[(r+.006,ZP),(r+.006,ZP+.08)],32);B.lathe('blackm',*m,[(r+.02,ZP+PCH-.03),(r+.02,ZP+PCH)],32);ring(m,r,0,2.4);KCOLS.append((*m,r,ZP))
    for s in(-1,1):B.box('steel',(*(m+e*s*(r+.005)),ZP),e*.018,n*.085,PCH-.03)
    if CI%3==1:                                                                            # 역 이름을 감은 기둥
        t=np.linspace(-np.pi,np.pi,41);R2=r+.004
        for sd in(-np.pi/2,np.pi/2):
            t=np.linspace(-.95,.95,13)+sd+a;V=np.array([[m[0]+R2*np.cos(x),m[1]+R2*np.sin(x),ZP+z] for z in(1.35,2.05) for x in t]);N=np.array([[np.cos(x),np.sin(x),0] for _ in(0,1) for x in t]);g=ZA['col'];UVc=np.array([[g[0]+(g[2]-g[0])*i/12,y] for y in(g[3],g[1]) for i in range(13)]);B.addfix('zm_at',V,N,UVc,[k for i in range(12) for k in([i,i+1,i+14],[i,i+14,i+13])])
    elif CI%3==2:
        F=PR.Fr(B,m-n*(r+.01),-n,ZP);F.box('yellowm',-.17,.17,-.03,0,1.15,1.95,'xXyzZ');F.quad('zm_atlit',(-.155,-.034,1.18),(.31,0,0),(0,0,.74),uv=ZA['ylw'],sub=(1,2))
for u in KSK:                                                                              # 닫힌 둥근 매점 칸
    c=W3(u,0,0)[:2];R1=1.75
    B.lathe('zm_pink',*c,[(R1,ZP+.10),(R1,ZP+2.12)],40,res=.12);B.lathe('mbase',*c,[(R1+.01,ZP),(R1+.01,ZP+.10)],40);B.lathe('zm_doorw',*c,[(R1+.02,ZP+2.12),(R1+.02,ZP+PCH)],40,res=.12);ring(c,R1,0,2.4);KCOLS.append((*c,R1,ZP))
    for k in range(10):t=k*np.pi/5;B.box('mbase',(*(c+(R1+.001)*np.array([np.cos(t),np.sin(t)])),ZP+.1),np.array([np.cos(t),np.sin(t)])*.004,np.array([-np.sin(t),np.cos(t)])*.006,2.0)
    for f,k in(('v','board'),('V','lmap'),('u','p1'),('U','p3')):F=wfrm(u+dict(u=-R1,U=R1).get(f,0),dict(v=-R1,V=R1).get(f,0),f);F.box('msteel',-.62,.62,-.05,.22,.75,1.75,'xXyzZ');F.quad('zm_atlit',(-.58,-.054,.79),(1.16,0,0),(0,0,.92),uv=ZA[k],sub=(3,3))
# ---------- 양 끝 벽
def endw(u,f,vs,h1=PCH):
    for v0,v1 in vs:
        P=[(u,v1,0),(u,v0,0),(u,v0,h1),(u,v1,h1)] if f=='u' else [(u,v0,0),(u,v1,0),(u,v1,h1),(u,v0,h1)];wq('zm_marble',P,res=.12,uvm=1.8);wcol((u,v0),(u,v1),-1.,2.4)
endw(UP0,'U',((-VE,WV0),(WV1,VE)));endw(UP1,'u',((-VE,VE),))
F=wfrm(UP0+.0,3.9,'U');ZPL.door(F,-.48,.48,0,2.1);zsign(F,-1.3,.8,.8,1.12,'p0');F=wfrm(UP1,0,'u');ZPL.door(F,-.95,.95,0,2.1,pair=True);zsign(F,2.7,.75,2.0,1.12,'wide');zsign(F,-2.7,.75,2.0,1.12,'wide2')
# ---------- 서쪽 계단: 메트로 서쪽 개찰구 안에서 동쪽으로 20단 내려온다
PW=lambda x,y,z:W3(UW1+y,(WV0+WV1)/2-x,-ZP+ZU+z)                                          # x 오른쪽(남), y 내려가는 쪽(동)
hw=(WV1-WV0)/2;zt=ZU-ZP;zc=ZUC-ZP
flight(PW,SN,SR,ST,-hw,hw);scol(PW,-hw,hw,-.02,0,SL,-SR*SN)
def swall(u0,u1,v,f,c0,c1,b0=0.,b1=0.,mat='zm_marble',n=3):
    """계단 옆벽: 아래 높이 b0~b1, 위 높이 c0~c1"""
    e=np.linspace(0,1,n+1)
    for a,b in zip(e,e[1:]):
        g=lambda t,x,y:x+(y-x)*t;p,q=g(a,u0,u1),g(b,u0,u1);P=[(p,v,g(a,b0,b1)),(q,v,g(b,b0,b1)),(q,v,g(b,c0,c1)),(p,v,g(a,c0,c1))];P=P if f=='v' else [P[1],P[0],P[3],P[2]]
        wq(mat,P,res=.13,UV=[(k[0]/1.8,-k[2]/1.8) for k in P])
    wcol((u0,v),(u1,v),min(b0,b1)-.3,max(c0,c1)-.2)
swall(UW1,UP0,WV0,'V',zc,PCH);swall(UW1,UP0,WV1,'v',zc,PCH)
def sceil(u0,u1,v0,v1,h0,h1):
    L=np.hypot(u1-u0,h1-h0);wq('zm_pcs',[(u0,v1,h0),(u1,v1,h1),(u1,v0,h1),(u0,v0,h0)],res=.14,UV=[(0,v1/CU),(L/CU,v1/CU),(L/CU,v0/CU),(0,v0/CU)])
sceil(UW1,UP0,WV0,WV1,zc,PCH)
for x in(-hw+.08,0,hw-.08):
    grips(PW,x,((-.35,0),(0,0),(SL,-SR*SN),(SL+.35,-SR*SN)))
    for y in np.arange(.1,SL,1.45):B.tube('steel',[PW(x,y,-y*SR/ST-.05),PW(x,y,-y*SR/ST+.86)],.017,6)
def stubes(u0,u1,h0,h1,vs):
    for v in vs:
        for t in(.2,.5,.8):
            u=u0+(u1-u0)*t;h=h0+(h1-h0)*t-.03;k=(h1-h0)/(u1-u0);wq('mrefl',[(u-.6,v+.10,h-.6*k),(u+.6,v+.10,h+.6*k),(u+.6,v-.10,h+.6*k),(u-.6,v-.10,h-.6*k)],sub=(3,1));wq('tube',[(u-.58,v+.03,h-.02-.58*k),(u+.58,v+.03,h-.02+.58*k),(u+.58,v-.03,h-.02+.58*k),(u-.58,v-.03,h-.02-.58*k)],sub=(3,1));LAMPS.append((*W3(u,v,h-.08),3))
stubes(UW1,UP0,zc,PCH,(-2.1,.4))
F=wfrm(UW1+3.0,WV1-.0,'v',zt-3.0*SR/ST);zsign(F,0,1.0,1.5,.85,'wide');F=wfrm(UW1+3.0,WV0,'V',zt-3.0*SR/ST);zsign(F,0,1.0,1.5,.85,'lmap')
F=wfrm(UP0+.35,(WV0+WV1)/2,'U');zhang(F,2.3,.27,2.1,'yex','nv2',PCH) if 0 else None
# 위층(서쪽 개찰구 안)에서 보이는 계단 칸의 바깥 면. 기존 구멍 WELLM(길이 8.63m)을 다 덮는다
UW9=UW1+8.63
for v0,v1,f,c in((WV0-.06,WV0,'uUv',WV0-.06),(WV1,WV1+.06,'uUV',WV1+.06)):wbox('zm_marble',UW1,UW9,v0,v1,zt,zc,f,res=.13,uvm=1.8);wcol((UW1,c),(UW9,c),zt,zc-.3)
wq('zm_marble',[(UW9,WV0,zt),(UW9,WV1,zt),(UW9,WV1,zc),(UW9,WV0,zc)],res=.13,uvm=1.8);wcol((UW9,WV0),(UW9,WV1),zt,zc-.3)
# ---------- 동쪽 계단: 동쪽 개찰구 안에서 서쪽으로 내려온다. 계단 둘 사이에 에스컬레이터(막힘)
PE=lambda x,y,z:W3(UE1-y,x,-ZP+ZU+z)                                                       # x 오른쪽(북), y 내려가는 쪽(서)
EM=.72
q4('mbase',[PE(-EV,0,-.40),PE(EV,0,-.40),PE(EV,SL,-SR*SN-.40),PE(-EV,SL,-SR*SN-.40)])      # 계단과 에스컬레이터 사이로 바깥이 보이지 않게
for x0,x1 in((-EV,-EM),(EM,EV)):
    flight(PE,SN,SR,ST,x0,x1);scol(PE,x0,x1,-.02,0,SL,-SR*SN)
    for x in(x0+.08,x1-.08):grips(PE,x,((-.35,0),(0,0),(SL,-SR*SN),(SL+.35,-SR*SN)));[B.tube('steel',[PE(x,y,-y*SR/ST-.05),PE(x,y,-y*SR/ST+.86)],.017,6) for y in np.arange(.1,SL,1.45)]
for v,f,g in((-EV,'V','v'),(EV,'v','V')):
    swall(UE2,UE1,v,f,PCH,zc);wbox('zm_marble',UE2-.02,UE1+.12,min(v,v*1.045),max(v,v*1.045),0,PCH,g+'uU',res=.13,uvm=1.8);wcol((UE2-.02,v*1.045),(UE1+.12,v*1.045),-1,2.4)
wbox('zm_marble',UE1,UE1+.12,-EV,EV,0,PCH,'U',res=.12,uvm=1.8);wcol((UE1+.12,-EV*1.045),(UE1+.12,EV*1.045),-1,2.4);wcol((UE1+.0,-EV),(UE1+.0,EV),-1,3.2)
sceil(UE2-.3,UE1,-EV,EV,PCH,zc);stubes(UE2,UE1,PCH,zc,(-1.85,1.85))
B.addfix('zm_gblock',np.array([W3(UE2+1.7,EV-.012,2.1),W3(UE2+4.6,EV-.012,3.75),W3(UE2+4.6,EV-.012,2.75)][::1]),np.tile(np.r_[-np.array([-np.sin(ctr(UE1)[1]),np.cos(ctr(UE1)[1])]),0.],(3,1)),np.zeros((3,2)),[[0,1,2]])      # 북쪽 벽의 세모난 유리벽돌 창(사진)
zsign(wfrm(UE2+3.0,-EV,'V',3.0*SR/ST),0,1.05,1.9,.8,'lmap')
# 에스컬레이터: 디딤판, 유리 난간, 고무 손잡이. 움직이지 않으므로 양쪽 끝을 막음
for i in range(SN):
    y=i*ST;q4('mbase',[PE(.45,y,-(i+1)*SR),PE(-.45,y,-(i+1)*SR),PE(-.45,y,-i*SR),PE(.45,y,-i*SR)]);q4('msteel',[PE(-.45,y,-(i+1)*SR+.0),PE(.45,y,-(i+1)*SR),PE(.45,y+ST,-(i+1)*SR),PE(-.45,y+ST,-(i+1)*SR)]);q4('yellowm',[PE(-.45,y-.03,-i*SR+.004),PE(.45,y-.03,-i*SR+.004),PE(.45,y,-i*SR+.004),PE(-.45,y,-i*SR+.004)])
Y_=((-.0,0),(SL,-SR*SN),(SL+.8,-SR*SN))
for s in(-1,1):
    for (y0,z0),(y1,z1) in zip(Y_,Y_[1:]):
        for o in(-1,1):
            x=s*.58+o*.13;P=[PE(x,y0,z0-.45),PE(x,y1,z1-(.45 if y1<=SL-.1 else 0)),PE(x,y1,z1+.22),PE(x,y0,z0+.22)];P[1][2]=max(P[1][2],ZP);P[0][2]=max(P[0][2],ZP);q4('msteel',P if o<0 else P[::-1],sub=(6,1));x=s*.58+o*.012;P=[PE(x,y0,z0+.22),PE(x,y1,z1+.22),PE(x,y1,z1+.86),PE(x,y0,z0+.86)];q4('kglasst',P if o<0 else P[::-1],sub=(4,1))
        q4('steel',[PE(s*.58-.13,y0,z0+.22),PE(s*.58+.13,y0,z0+.22),PE(s*.58+.13,y1,z1+.22),PE(s*.58-.13,y1,z1+.22)],sub=(1,6))
    B.tube('rubber',[PE(s*.58,y,z+.88) for y,z in Y_]+[PE(s*.58,SL+1.0,-SR*SN+.75),PE(s*.58,SL+.98,-SR*SN+.45),PE(s*.58,SL+.8,-SR*SN+.3)],.034,8);wcol((UE1,s*EM),(UE2-1.05,s*EM),-1,4.6)
wcol((UE2-1.05,-EM),(UE2-1.05,EM),-1,2.4);wcol((UE1,-EM),(UE1,EM),0,4.6);wq('msteel',[(UE2-.95,-.45,.006),(UE2,-.45,.006),(UE2,.45,.006),(UE2-.95,.45,.006)],sub=(2,2))
F=wfrm(UE2-1.0,0,'u');F.box('redm',-.44,.44,-.02,.02,.55,.95,'xXyYzZ');F.box('zm_doorw',-.38,.38,-.024,.024,.60,.90,'yY')
# ---------- 승강기(동쪽 끝, 자리는 실내지도 B2의 개찰구 안 튀어나온 곳)
ue,ve=Winv(66.9,296.2);wbox('zm_doorw',ue-1.25,ue+1.25,ve-1.25,ve+1.25,0,PCH,'uUvV',res=.12,collide=True);F=wfrm(ue-1.25,ve,'u');ZPL.lift(F,.96,2.08);zsign(F,.95,1.45,.36,.38,'ev')
Q_=[W3(ue+a*1.25,ve+b*1.25,0)[:2] for a,b in((-1,1),(-1,-1),(1,-1),(1,1))]                # 승강기 탑: 판 이음매, 걸레받이, 모서리 쇠테. 휜 좌표라 실제 모서리에서 잰다
for i in range(4):
    p,q=Q_[i],Q_[(i+1)%4];L=np.hypot(*(q-p))/2;d=(q-p)/L/2;F=PR.Fr(B,(p+q)/2,(d[1],-d[0]),ZP)
    [ZPL.seams(F,a,b,0,PCH,1.25,(1.25,2.20),.10,'mbase',True) for a,b in(((-L,-.62),(.62,L)) if i==0 else ((-L,L),))];[F.box('msteel',min(t*L,t*(L-.04)),max(t*L,t*(L-.04)),-.012,0,0,PCH,'xXy') for t in(-1,1)]
SOLIDZ.append(np.array(wpoly(ue-1.25,ue+1.25,ve-1.25,ve+1.25).exterior.coords)[:-1])
# ---------- 선로 벽의 역 이름 띠, 광고판, 어두운 창
for s in(-1,1):
    f='v' if s>0 else 'V'
    for i,u in enumerate(np.arange(UP0+4,UP1-2,4.3)):
        F=wfrm(u,s*(VT-.015),f);k=i%5
        if k in(0,3):zsign(F,0,1.30,1.7,.17,'eki',True,None)
        elif k==1:zsign(F,0,1.33,1.30,.95,('wide','wide2')[i//5%2],False,'steel')
        elif k==2:F.box('blackm',-.72,.72,-.07,0,1.25,2.25,'xXyzZ');F.box('gloss2',-.6,.6,-.074,-.07,1.38,2.12,'y')
        else:F.box('mnavy',-.30,.30,-.02,0,.75,1.45,'xXyzZ');F.quad('zm_at',(-.27,-.024,.78),(.54,0,0),(0,0,.64),uv=ZA['note'])
    for u in np.arange(UP0+2,UP1,8.6):F=wfrm(u,s*(VT-.014),f);F.quad('zm_at',(-.2,-.002,1.63),(.40,0,0),(0,0,.12),uv=(ZA['eki'][0]+.155,ZA['eki'][1],ZA['eki'][0]+.215,ZA['eki'][3]-.02))
# ---------- 매단 안내, 의자, 화면, 카메라
for i,u in enumerate((-19.0,2.5,32.5,52.5,75.5,104.)):
    F=wfrm(u,-3.9,'u');zhang(F,1.75,.27,2.08,'nv1','nv1',PCH);F=wfrm(u,3.9,'u');zhang(F,1.75,.27,2.08,'nv2','nv2',PCH);F=wfrm(u+2.2,0,'u');zhang(F,2.6,.30,2.06,'yex','yex',PCH,'yellowm')
def bench(u,v=0.,n=5):
    F=wfrm(u,v,'v');L=n*.55
    for s in(-1,1):
        for k in range(n):
            x=-L/2+.275+k*.55;F.box('zm_seat',x-.24,x+.24,min(s*.10,s*.56),max(s*.10,s*.56),.40,.44,'xXyYzZ');F.box('blackm',x-.24,x+.24,min(s*.05,s*.09),max(s*.05,s*.09),.46,.86,'xXyYZz');F.box('zm_seat',x-.20,x+.20,min(s*.09,s*.095),max(s*.09,s*.095),.52,.80,'yY')
        for k in range(n+1):x=-L/2+k*.55;F.box('blackm',x-.02,x+.02,min(s*.12,s*.54),max(s*.12,s*.54),.60,.64,'xXyYzZ')
    F.box('blackm',-L/2,L/2,-.05,.05,.34,.40,'xXyYzZ')
    for x in(-L/2+.3,L/2-.3):F.box('blackm',x-.04,x+.04,-.04,.04,0,.36,'xXyY');F.box('blackm',x-.05,x+.05,-.36,.36,0,.03,'xXyYZ')
    for x in(-L/2-.12,L/2+.12):F.tube('steel',[(x,-.5,0),(x,-.5,1.05),(x,.5,1.05),(x,.5,0)],.022,8)
    F.box('blackm',-.62,.62,-.06,.06,1.12,1.90,'xXyYzZ');F.quad('zm_atlit',(-.57,-.064,1.17),(1.14,0,0),(0,0,.68),uv=ZA['lcd'],sub=(3,2));F.quad('zm_atlit',(.57,.064,1.17),(-1.14,0,0),(0,0,.68),uv=ZA['lcd'],sub=(3,2));[F.box('steel',x-.02,x+.02,-.02,.02,.4,1.12,'xXyY') for x in(-.5,.5)]
    F.box('steel',-L/2-.14,L/2+.14,-.6,.6,0,1.2,'',collide=True);P=np.array([F.p((x,y,0))[:2] for x,y in((-L/2-.14,-.6),(L/2+.14,-.6),(L/2+.14,.6),(-L/2-.14,.6))]);SOLIDZ.append(P)
for u in(9.5,28.,34.0,47.5,68.5,102.):bench(u)
for i,u in enumerate((-12.5,54.,79.)):
    for k,nm in enumerate(('vending_white','vending_red')):
        F=wfrm(u+k*1.15,.35,'v');I=PP.INFO[nm];p=F.o[:2];PP.place(B,nm,*p,PP.facing(*(-F.ey[:2])),ZP)
    F=wfrm(u+.57,0,'v');P=np.array([F.p((x,y,0))[:2] for x,y in((-1.15,-.55),(1.15,-.55),(1.15,.75),(-1.15,.75))]);SOLIDZ.append(P);F.box('msteel',-1.12,1.12,-.02 if 0 else .72,.75,0,1.95,'xXyYZ');F.box('steel',-1.15,1.15,-.55,.75,0,2.,'',collide=True);zsign(PR.Fr(B,F.p((0,.75,0))[:2],F.ey[:2],ZP),0,.55,1.9,1.1,'board')
for u in np.arange(-15,UP1-4,15.):
    for v,k in((4.4,'cctv'),(-4.4,'speaker'),(1.2,'smoke')):
        if not(UE2-1<u<UE1+1 and abs(v)<3.2):p=W3(u,v,PCH);PP.place(B,k,p[0],p[1],0.,p[2])
# ---------- 걷는 구역
OUTZ=unary_union([wpoly(UP0,UP1,-VG,VG,1.93),wpoly(UW1,UP0+.05,WV0,WV1)]).buffer(.004,join_style=2).buffer(-.004,join_style=2)
B.col.append(np.array([[W3(*p,0) for p in((UE2-.5,-3),(UE1,-3),(UE1,3))],[W3(*p,0) for p in((UE2-.5,-3),(UE1,3),(UE2-.5,3))]]))      # 계단 밑이 비지 않게
SW,SE=wpoly(UW1,UP0,WV0,WV1),wpoly(UE2,UE1,-EV,EV)
SOLIDZ.append(np.array([W3(u,v,0)[:2] for u,v in((UE1,-EV*1.045),(UE1+.12,-EV*1.045),(UE1+.12,EV*1.045),(UE1,EV*1.045))]))
SOLIDZ+=[np.array(wpoly(UE2-1.05,UE1,-EM,EM).exterior.coords)[:-1]]
RAISEDZ+=[(ZP,False,OUTZ),(ZU,True,SW),(ZU,True,SE)]
g=lambda u,v,h=0.:[*W3(u,v,h)[:2].round(3).tolist(),round(ZP+h,3)]
sw=[g(UW1+.5,-.9,zt-.3),g(UW1+3,-.9,zt/2),g(UP0+1,-.9)];se=[g(UE2-1.6,1.8),g(UE1-3,1.8,zt/2),g(UE1-.5,1.8,zt-.3)];sf=[g(UE2-1.6,-1.8),g(UE1-3,-1.8,zt/2),g(UE1-.5,-1.8,zt-.3)]
ZJ['route']=[g(2.5,2.)]+[g(-6.6,2.0),g(-16,2.3),g(-24,1.5)]+sw[::-1]+sw+[g(-24,-4.6),g(-26,-5.),g(-24,-4.6),g(0,-4.7),g(30,-4.7),g(60,-4.7),g(83,-4.6),g(UE2-2,-2.2)]+sf+sf[::-1]+[g(UE2-2,2.2)]+se+se[::-1]+[g(UE2-2,2.2),g(UE2-3,4.6),g(UE1+1.5,4.5),g(UE1+3,1.),g(UP1-1,4.0),g(UP1-1.,-4.),g(UE1+3,-1.),g(UE1+1.5,-4.5),g(UE2-3,-4.6),g(62,-2.1),g(62,2.1),g(62,4.7),g(26,4.7),g(0,4.7),g(-24,4.7),g(-26,5.),g(-20,4.7),g(-12,2.0),g(2.5,2.)]
json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('W: 서쪽 계단 위',UW1.round(2),'동쪽 계단 위',UE1.round(2),W3(UE1,0,0),'기둥',len(KP))
P_=np.array([(46.7,294.8,ZP-.004),(48.0,294.8,ZP-.004),(48.0,295.9,ZP-.004),(46.7,295.9,ZP-.004)]);B.addfix('zm_step',P_,np.tile([0,0,1.],(4,1)),P_[:,:2],[[0,1,2],[0,2,3]])      # 서쪽 에스컬레이터 아래쪽 끝의 빈 바닥
