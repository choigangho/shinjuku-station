# 서쪽 지하광장 남서쪽 복도와 도청 방향 지하 보행로(남쪽 줄), 서쪽 출입구
# 근거: 벽선과 광장 쪽 기둥은 국교성 실내지도, 서쪽 선형은 점군과 OSM(계산), 단면의 치수는 사진 각도로 계산, 나머지는 추정. 자세한 구분은 NOTES.md
from ztw_line import *
LN=TW;exec(compile(open(ZDIR+'/ztw_kit.py').read(),'ztw_kit','exec'))
W34=(2.6,3.4);W33=(3.3,3.4);CC=(2.6,2.6)
def colw(u0,u1,t0,t1,z0,z1,f='xXyY',mat='ztw_col',res=.10):bx(mat,u0,u1,t0,t1,z0,z1,f,res,W34)
def flatz(mat,u0,u1,t0,t1,h,uvm=2.6,res=.13,down=False,col=False):flat(mat,u0,u1,t0,t1,h,res,uvm,col,not down)
CAP=6.4                                                                    # 기둥 둘레의 폭 1.15(계산)
# ---------- 보행로 바닥, 벽, 천장
OPEN=[(*ST[0],'st'),(*ST[1],'st'),(*R1,'r1'),(*R2,'r2')]
flatz('ztw_floor',0,7.,0,T1,0.,col=True);Lz=[(6.,A0),(A1,B0),(B1,T1)]
for a,b in Lz:flatz('ztw_floor',7.,10.,a,b,0.,col=True)
flatz('ztw_floor',6.99,7.,0,6.,0.)
def swall(a,b):
    if b-a>.05:wall('ztw_wall',0.,a,b,.15,H,'E',.12,W34);wall('ztw_base',.012,a,b,0,.15,'E',.15);flat('ztw_base',0,.012,a,b,.15,None,1.,False);cwu(0.,a,b,0,3.)
q=0.
for a,b,_ in sorted(OPEN)+[(T1,T1,'')]:swall(q,a);q=b
wall('ztw_mw',10.,6.,T1,.12,HM+.02,'W',.12,W33);wall('ztw_base',9.988,6.,T1,0,.12,'W',.15);cwu(10.,6.,T1,0,3.)
sb=[(-1e9,-1e9)]+[(C0+PI/2*j-.65,C0+PI/2*j+.65) for j in range(-4,130) if C0+PI/2*j<T1+2 and C0+PI/2*j>-1.]
sb=[(max(a,0.),min(b,T1)) for a,b in sb[1:] if b>0 and a<T1]
for a,b in sb:flat('ztw_ceil',0.,7.,a,b,H,.13,2.6,False,False)
gaps=[(a[1],b[0]) for a,b in zip([(0,0.)]+sb,sb+[(T1,0)]) if b[0]-a[1]>.02]
for a,b in gaps:                                                           # 등이 있는 홈: 가운데 어두운 줄과 작은 등
    m=(a+b)/2;w=.11
    flat('ztw_ceil',0.,7.,a,m-w,HC,.13,2.6,False,False);flat('ztw_ceil',0.,7.,m+w,b,HC,.13,2.6,False,False)
    cross('ztw_plain',0,7,a,H,HC,'N',.13);cross('ztw_plain',0,7,b,H,HC,'S',.13)
    wall('ztw_plain',7.,a,b,H,HC,'W',.13);wall('ztw_plain',0.,a,b,H,HC,'E',.13)
    if m-w>a and m+w<b:
        bx('ztw_slot',.25,6.75,m-w,m+w,HC,HC+.07,'',None);flat('ztw_slot',.0,7.,m-w,m+w,HC+.05,None,1.,False,False);cross('ztw_slot',0,7,m-w,HC,HC+.05,'N',None);cross('ztw_slot',0,7,m+w,HC,HC+.05,'S',None)
        for u in np.arange(.75,6.8,1.1):
            bx('ztw_led',u-.13,u+.13,m-.035,m+.035,HC+.01,HC+.03,'z');
        for u in(1.3,3.5,5.7):lamp(u,m,HC-.02,1)
flat('ztw_ceil',7.,8.05,6.,T1,H,.13,2.6,False,False);wall('ztw_slot',8.05,6.,T1,H,HM+.12,'E',None);flat('ztw_slot',8.05,8.17,6.,T1,HM+.12,None,1.,False,False);wall('ztw_plain',8.17,6.,T1,HM,HM+.12,'W',None);flat('ztw_ceil',8.17,10.,6.,T1,HM,.13,2.6,False,False)
flat('ztw_ceil',7.,7.001,0,6.,H,None,1.,False,False)
for t in np.arange(6.05,T1-.3,1.1):down(9.72,t,HM,.055,1,'ztw_disc')                 # 벽 가까이의 작은 등. 벽에 지는 빛 무늬(1.1m마다)는 그림에 들어 있음
cross('ztw_rc',0,10,0.,2.9,HC+.1,'S',.2)                                    # 광장 쪽에서 보이는 내림벽
cross('ztw_plain',0,5.75,0.,2.9,HC+.1,'N',.2)
# ---------- 기둥, 낮은 벽, 손잡이
def ncol(k,z0=0.):
    t=KC[k];colw(7.,8.05,t-.575,t+.575,.15,H);bx('ztw_base',7.012,8.038,t-.563,t+.563,0,.15,'xXyY',.2);colbox(7.,8.05,t-.575,t+.575,0,2.4)
    if k%2==0 and k<len(KC)-2:
        i=(k//2)%9;panel(7.,t,'W',f'a{i}',.86,1.12,1.33,lit=False,frm='ztw_post',th=.012)
        if k%4==0:panel(7.52,t-.575,'S',f'a{(i+4)%9}',.72,.95,1.42,frm='ztw_post',th=.012)
for k in range(len(KC)):ncol(k)
def parapet(a,b):
    """기둥 사이 낮은 벽: 검은 밑단, 흰 판, 움직이는 보도 쪽으로 기울어 올라가는 흰 윗면"""
    wall('ztw_base',7.03,a,b,0,.32,'W',.15);wall('ztw_col',7.,a,b,.32,.62,'W',.12,W34);flat('ztw_base',7.,7.03,a,b,.32,None,1.,False,False)
    for p,q in br(a,b):P4('ztw_plain',[XP(7.,q,.62),XP(7.,p,.62),XP(7.92,p,1.02),XP(7.92,q,1.02)],.10)
    flat('ztw_plain',7.92,8.05,a,b,1.02,.12,1.,False);wall('ztw_plain',8.05,a,b,0,1.02,'E',.15)
def walkway(a,b,east_in):
    """움직이는 보도 한 구간. a, b는 양끝 기둥 가운데"""
    ks=[k for k in range(len(KC)) if a-.1<=KC[k]<=b+.1]
    for k,l in zip(ks,ks[1:]):parapet(KC[k]+.575,KC[l]-.575)
    cwu(7.,a,b,0,1.6);cwu(8.05,a,b,0,1.6);p,q=a+RL,b-RL;L0,L1=8.25,8.45;Q0,Q1=9.45,9.65;bz=.10
    z=lambda t:MZ*np.clip(min(t-a,b-t)/RL,0,1)
    # 앞뒤 경사
    for r,s in((a,p),(q,b)):
        P=[XP(8.05,r,z(r)),XP(9.62,r,z(r)),XP(9.62,s,z(s)),XP(8.05,s,z(s))]
        P4('ztw_ramp',[P[0],P[1],P[2],P[3]],.12,uv=[(0,-r/2.6),(.6,-r/2.6),(.6,-s/2.6),(0,-s/2.6)],col=True)
        RAISEDZ.append((MZ,True,rz(8.05,9.62,r,s)))
        P4('ztw_col',[XP(9.62,s,0),XP(9.62,r,0),XP(9.62,r,z(r)+.001),XP(9.62,s,z(s))] if z(r)<z(s) else [XP(9.62,s,0),XP(9.62,r,0),XP(9.62,r,z(r)),XP(9.62,s,z(s)+.001)],.15,uvm=W34)
        e=1 if z(r)<z(s) else -1;f=r if e>0 else s                          # 아래쪽 끝
        tacq=(f+.06,f+.36) if e>0 else (f-.36,f-.06);flat('zd_tacd',8.2,9.5,*tacq,.012+MZ*.2/RL,None,.3,False)
        for u,sg in((9.58,-1),):
            for h in(.85,.62):B.tube('ztw_ss',[XP(u,t,z(t)+h) for t in np.linspace(r,s,6)],.019,10)
            for t in np.linspace(r+.15,s-.15,4):B.tube('ztw_ss',[XP(u,t,z(t)),XP(u,t,z(t)+.85)],.016,8)
        for h in(.85,.62):
            B.tube('ztw_ss',[XP(8.14,t,max(z(t)+h,0)) for t in np.linspace(r,s,6)],.019,10)
        cwu(9.6,r,s,0,1.6)
        for u in(8.2,9.6):                                                 # 들어가는 곳의 둥근 기둥과 표시등
            c=LN.p(u,f-e*.12);B.lathe('ztw_ss',c[0],c[1],[(.085,0),(.085,1.0),(.06,1.05),(.001,1.06)],18);obsz=c;panel(u,f-e*.21 if e>0 else f+.21,'S' if e>0 else 'N','mwin' if (e>0)==east_in else 'mwout',.09,.12,.74,frm=None,lit=True,th=0.);SOLIDZ.append(soft(Point(*c).buffer(.12,quad_segs=3)));colbox(u-.085,u+.085,f-e*.12-.085,f-e*.12+.085,0,1.2)
        # 들어가는 곳 위의 내림벽과 표지
        g=f+e*.30;bx('ztw_plain',8.05,10.,min(g,g+e*.45),max(g,g+e*.45),2.75,HM,'yYz',.12);k='eki' if e<0 else 'tocho';hang_(9.02,g,'S' if e>0 else 'N',k,1.55,.19,2.95)
        flat('ztw_comb',L1,Q0,*((s-.75,s) if e>0 else (r,r+.75)),MZ+.004,.12,1.,False)
    for r,s in((a,p),(q,b)):flat('ztw_floor',9.62,10.,r,s,0.,.13,2.6,False);flat('ztw_floor',8.05,8.2,r,s,0.,.13,2.6,False)
    # 벨트와 난간
    flat('ztw_belt',L1+bz,Q0-bz,p,q,MZ,.14,1.,True,True)
    for u0,u1 in((L1,L1+bz),(Q0-bz,Q0)):flat('ztw_comb',u0,u1,p,q,MZ+.012,.15,1.,False);B.col.append(np.concatenate([[np.stack([XP(u0,s,MZ),XP(u1,s,MZ),XP(u1,e,MZ)]),np.stack([XP(u0,s,MZ),XP(u1,e,MZ),XP(u0,e,MZ)])] for s,e in br(p,q)]))
    for u0,u1,s in((L0,L1,1),(Q0,Q1,-1)):
        f='X' if s>0 else 'x';um=(u0+u1)/2;x=u1-.05 if s>0 else u0+.05
        wall('ztw_comb',u1 if s>0 else u0,p-.4,q+.4,MZ,MZ+.13,'E' if s>0 else 'W',.13);wall('ztw_bal',x,p-.45,q+.45,MZ+.13,MZ+.84,'E' if s>0 else 'W',.13);wall('ztw_bal',u0+.05 if s>0 else u1-.05,p-.45,q+.45,MZ,MZ+.84,'W' if s>0 else 'E',.13);flat('ztw_comb',min(x,u1 if s>0 else u0),max(x,u1 if s>0 else u0),p-.4,q+.4,MZ+.13,None,1.,False)
        for t in np.arange(p+1.3,q,2.6):wall('ztw_base',x+.002*s,t-.006,t+.006,MZ+.13,MZ+.84,'E' if s>0 else 'W',None)
        T_=np.r_[np.arange(p-.45,q+.45,2.5),q+.45];c=[XP(um,p-.45,MZ+.35),XP(um,p-.62,MZ+.5),XP(um,p-.62,MZ+.72),XP(um,p-.45,MZ+.88)]+[XP(um,t,MZ+.90) for t in T_]+[XP(um,q+.45,MZ+.88),XP(um,q+.62,MZ+.72),XP(um,q+.62,MZ+.5),XP(um,q+.45,MZ+.35)]
        B.tube('ztw_green',c,.052,10);flat('ztw_slot',um-.09,um+.09,p-.4,q+.4,MZ+.845,None,1.,False)
        cwu(u1 if s>0 else u0,p-.55,q+.55,0,2.2);[cwt(u0,u1,t,0,2.2) for t in(p-.6,q+.6)]
    flat('ztw_comb',Q1-.05,10.,p-.5,q+.5,MZ+.05,.15,1.,False);flat('ztw_comb',8.05,L0+.05,p-.5,q+.5,MZ+.3,.15,1.,False)
    for t,f in((p-.5,'S'),(q+.5,'N')):cross('ztw_plain',Q1-.05,10.,t,0,MZ+.05,f,.15);cwt(Q1-.05,10.,t,0,2.2)
    # 격자에서 빼는 곳: 낮은 벽과 난간, 벽 쪽 틈
    solid2(7.,8.05,a-.575,b+.575);solid2(8.05,L1+.0,p-.62,q+.62);solid2(Q0-.0,10.,p-.62,q+.62);[solid2(9.6,10.,r,s) for r,s in((a,p-.62),(q+.62,b))]
    RAISEDZ.append((MZ,False,rz(L1,Q0,p,q)))
    # 옆 벽의 노란 주의 그림과 벽 등
def solid2(u0,u1,a,b):SOLIDZ.append(soft(rz(u0,u1,a,b)))
def hang_(u,t,f,k,w,h,z):panel(u,t,f,k,w,h,z,lit=True,frm='ztw_post',th=.03)
walkway(A0,A1,False);walkway(B0,B1,False)
for k in range(len(KC)):
    if not(27.5>k or 30.5<k<len(KC)-3.5):solidbox(7.,8.05,KC[k]-.575,KC[k]+.575)
for a,b in((A0-.575,A1+.575),(B0-.575,B1+.575)):                              # 보행로 쪽 두 줄 손잡이
    for h in(.86,.64):B.tube('ztw_ss',[XP(6.93,t,h) for t in np.r_[np.arange(a,b,2.6),b]],.019,10)
    for t in np.arange(a+.3,b,1.3):B.tube('ztw_ss',[XP(6.93,t,.86),XP(6.955,t,.84),XP(7.0,t,.80)],.009,6);B.tube('ztw_ss',[XP(6.93,t,.64),XP(6.955,t,.62),XP(7.0,t,.58)],.009,6)
# ---------- 점자블록과 바닥의 이음 줄
for a,b in br(-3.,T1+8.,2.6):flat('zd_tacl',1.40,1.70,a,b,.004,None,.3,False)
for k in range(-1,len(KC)):
    if 0<KC[0]+PI*k+2.6<T1:t=KC[0]+PI*k+2.6;flat('ztw_slot',0.,7.,t-.008,t+.008,.002,None,1.,False)
# ---------- 남쪽 벽의 포스터와 표지
for i,t in enumerate(np.arange(18.,T1-6,10.4)):
    if all(not(a-1.6<t<b+1.6) for a,b,_ in OPEN):
        if i%5==2:panel(0.,t,'E','map',1.5,.92,1.15,frm='ztw_post',th=.02)
        elif i%5==4:panel(0.,t,'E','dir',.62,.90,1.25,frm='ztw_post',th=.02)
        else:panel(0.,t,'E',f'a{(i*2+1)%9}',.80,1.04,1.10,frm='ztw_post',th=.025)
for t,k,k2 in((14.,'eki','tocho'),(70.,'eki','tocho'),(140.,'eki','tocho'),(190.,'eki','tocho'),(250.,'eki','tocho'),(299.,'eki','tocho')):hang(3.6,t,k,2.6,.31,2.66,H,'SN',True,'ztw_post',k2)
for t in(40.,96.,220.,285.):hang(5.6,t,'exitn',.55,.35,2.75,H,'SN',True,'ztw_post','exitn')
for t in(33.,75.7,132.7,215.,262.):put('extinguisher',.0,t,'E',0.,False)
# ---------- 지상 계단(보이기만 함)
def stairs(a,b,n):
    w=b-a;r,tr=.165,.30;N=24;zt=N*r;U1=-.5-N*tr
    for i in range(N):
        u=-.5-i*tr;wall('zg_step',u,a,b,i*r,(i+1)*r,'E',.12,(1.2,1.2));flat('zg_step',u-tr,u,a,b,(i+1)*r,.12,1.2,False);wall('zd_tacl' if False else 'ztw_slot',u+.002,a,b,(i+1)*r-.03,(i+1)*r,'E',None)
    flat('ztw_floor',-.5,0,a,b,0.,.12,2.6,True);flat('ztw_floor',U1-2.,U1,a,b,zt,.13,2.6,False);wall('ztw_day',U1-2.,a,b,zt,zt+2.9,'E',None)
    for t,f in((a,'N'),(b,'S')):
        q=[(0.,0.),(U1-2.,0.),(U1-2.,zt+2.9),(U1,zt+2.9),(-1.6,2.6),(0.,2.6)];P=np.array([XP(u,t,z) for u,z in q]);tri_=[(0,1,4),(0,4,5),(1,2,3),(1,3,4)];n=LN.E(t);n=np.array([-n[1],n[0],0.])*(1 if f=='N' else -1)
        for i,j,k in tri_:poly3('ztw_wall',P[[i,j,k]],n,lambda p:((np.dot(p[:2]-P[0][:2],-LN.E(t)))/2.6,-p[2]/3.4))
        for h in(.85,):B.tube('ztw_ss',[XP(0.1,t+(.07 if f=='N' else -.07),h),XP(-.5,t+(.07 if f=='N' else -.07),h+.05),XP(U1,t+(.07 if f=='N' else -.07),zt+h)],.02,10)
    P4('ztw_ceil',[XP(-1.6,a,2.6),XP(-1.6,b,2.6),XP(U1,b,zt+2.9),XP(U1,a,zt+2.9)],.14,uvm=CC);flat('ztw_ceil',-1.6,0,a,b,2.6,.13,2.6,False,False);flat('ztw_ceil',U1-2.,U1,a,b,zt+2.9,.2,2.6,False,False)
    wall('ztw_plain',0.,a,b,2.6,H,'E',.12);hang_(0.,(a+b)/2,'E','stairs',1.75,.37,2.72);[lamp(u,(a+b)/2,z,1) for u,z in((-.9,2.55),(-4.,4.2),(-7.2,6.3))];down(-.9,(a+b)/2,2.6,.07,1,'ztw_disc')
    cwu(-.12,a,b,0,2.4);solid2(-.5,0.02,a,b) if False else None
    put('cone_bar',-.02-.32,(a+b)/2-.55,'E',0.,False);put('cone',-.34,(a+b)/2+1.15,'E',0.,False)
def poly3(mat,P,n,uv):
    """빛 그림이 있는 삼각형 하나"""
    a=P[1]-P[0];b=P[2]-P[0];w,h=max(3,int(np.linalg.norm(a)/.16)),max(3,int(np.linalg.norm(b)/.16));A,Q=np.meshgrid(np.linspace(0.02,.98,w),np.linspace(.02,.98,h));k=np.minimum(1.,.97/np.maximum(A+Q,1e-6));A2_,Q2=A*k,Q*k
    c=B.chart(P[0]+A2_[...,None]*a+Q2[...,None]*b+n*.004,np.broadcast_to(n,(h,w,3)));B.addfix(mat,P,np.tile(n,(3,1)),np.array([uv(p) for p in P]),[[0,1,2]],B.cuv(c,np.array([0,1,0.]),np.array([0,0,1.])))
for i,(a,b) in enumerate(ST):stairs(a,b,i)
# ---------- 들어간 곳 1: 셔터, 편의점, 건물 입구
a,b=R1;D=-2.95;ZR=2.95;K0=[t for t in KC if a<t<b]
flatz('ztw_floor',D,0.,a,b,0.,col=True);flat('ztw_wood',D,-.6,a,b,ZR,.13,1.,False,False)
for t0,t1 in zip([a]+[t+.6 for t in K0],[t-.6 for t in K0]+[b]):flat('ztw_wood',-.6,0.,t0,t1,ZR,.13,1.,False,False)
wall('ztw_plain',0.,a,b,ZR,H,'E',.12);[lamp(-1.6,t,ZR-.03,1) or down(-1.6,t,ZR,.08,1,'ztw_disc') for t in np.arange(a+1.3,b,2.6)]
for t in K0:
    colw(-.6,.6,t-.6,t+.6,.15,H);bx('ztw_base',-.588,.588,t-.588,t+.588,0,.15,'xXyY',.2);colbox(-.6,.6,t-.6,t+.6,0,2.4);solidbox(-.6,.6,t-.6,t+.6)
for t,f in((a,'N'),(b,'S')):cross('ztw_wall',D,0,t,.0,ZR,f,.12,W34);cwt(D,0,t,0,2.4)
cwu(D,a,b,0,2.4)
S0,S1_,S2_,S3_=a,K0[2]-1.25,K0[2]-.35,K0[3]+1.7                               # 셔터 | 기둥 | 편의점 | 건물 입구
wall('ztw_shut',D,S0+.1,S1_-.12,0,2.45,'E',.12,(1.,1.));bx('ztw_post',D,D+.06,S0,S0+.1,0,2.45,'yYX');bx('ztw_post',D,D+.06,S1_-.12,S1_,0,2.45,'yYX');bx('ztw_can',D,D+.35,S0,S1_,2.45,ZR,'Xyz' if False else 'XYz',.13);bx('ztw_conc',D,D+.10,S1_,S2_,0,ZR,'XyY',.12,(2.,2.))
def store(t0,t1,dp=5.):
    u=D;wall('ztw_plain',u,t0,t1,2.45,ZR,'E',.12);F=fr(u,(t0+t1)/2,'E');pan(F,'shop',t1-t0-.3,.40,2.49,lit=True,frm='ztw_post',th=.10)
    flat('ztw_plain',u-dp,u,t0,t1,0.,.13,1.,False);flat('ztw_rc',u-dp,u,t0,t1,2.7,.15,1.,False,False);wall('ztw_rc',u-dp,t0,t1,0,2.7,'E',.15);[cross('ztw_rc',u-dp,u,t,0,2.7,f,.15) for t,f in((t0,'N'),(t1,'S'))]
    for t in np.arange(t0+.9,t1-.4,1.6):line_lamp(lambda q:np.full(np.shape(q),u-1.6) if np.ndim(q) else u-1.6,t-.55,t+.55,2.68,.14,8);line_lamp(lambda q:u-3.6 if not np.ndim(q) else np.full(np.shape(q),u-3.6),t-.55,t+.55,2.68,.14,8)
    n=t0+.8
    for i,nm in enumerate(('shelf_drink','shelf_snack','shelf_drink','shelf_snack','shelf_mix')):
        if n+.6<t1:put(nm,u-dp+.3,n,'E',0.,False);n+=1.25
    put('gondola',u-2.7,t0+1.6,'N',0.,False);put('gondola',u-2.7,t0+3.2,'N',0.,False);put('register',u-1.3,t1-1.2,'S',0.,False)
    for x in np.arange(t0,t1+.01,(t1-t0)/4):bx('ztw_post',u,u+.05,x-.025,x+.025,0,2.45,'xXyY')
    wall('kglasst' if False else 'ztw_post',u+.02,t0,t1,2.38,2.45,'E',None)
store(S2_,S3_)
def doors(t0,t1,u,zt=2.45,top=ZR):
    n=max(2,int(round((t1-t0)/1.5)));w=(t1-t0)/n;wall('ztw_glass',u,t0,t1,0.05,zt,'E',None);wall('ztw_plain',u,t0,t1,zt,top,'E',.12);bx('ztw_post',u,u+.06,t0,t1,zt-.08,zt,'XzZ')
    for i in range(n+1):bx('ztw_post',u,u+.06,min(max(t0+i*w-.03,t0),t1-.06),min(max(t0+i*w-.03,t0),t1-.06)+.06,0,zt,'XyY')
    for i in range(n):bx('ztw_ss',u+.05,u+.08,t0+(i+.5)*w-.02,t0+(i+.5)*w+.02,.9,1.35,'XyYzZ')
    wall('ztw_base',u+.003,t0,t1,0,.06,'E',None)
doors(S3_,b,D);panel(D,(S3_+b)/2,'E','bldg',1.6,.34,2.53,lit=True,frm='ztw_post',th=.05);put('vending_white',D,S1_-.6,'E',0.,True) if False else None
hang(3.2,(a+b)/2+4.,'bldg',1.9,.40,2.72,H,'SN',True,'ztw_post','bldg')
# ---------- 들어간 곳 2: 서쪽 건물 입구
a,b=R2;D2=-1.6;flatz('ztw_floor',D2,0,a,b,0.,col=True);flat('ztw_ceil',D2,0,a,b,2.9,.13,2.6,False,False);wall('ztw_plain',0.,a,b,2.9,H,'E',.12)
for t,f in((a,'N'),(b,'S')):cross('ztw_wall',D2,0,t,0,2.9,f,.12,W34);cwt(D2,0,t,0,2.4)
doors(a,b,D2,2.4,2.9);cwu(D2,a,b,0,2.4);[down(-.8,t,2.9,.08,1,'ztw_disc') for t in np.arange(a+1.05,b,2.1)]
for w_ in OPEN:                                                            # 들어간 곳 옆 세로 모서리의 뒤쪽 막기
    pass
exec(compile(open(ZDIR+'/ring.py').read(),'ring','exec'))
exec(compile(open(ZDIR+'/mouth.py').read(),'mouth','exec'))
SPOTS=[rz(0,10,0.,T1)]
OUTZ=max(polys(unary_union([rz(0,7.02,-.02,T1+.02),rz(7,10,6.,T1+.02),rz(D-.0,.02,*R1),rz(D2,.02,*R2),*[rz(-.12,.02,x,y) for x,y in ST],RING,MOUTH]).buffer(.001)),key=lambda q:q.area)
