# 서쪽 출입구와 바깥 풍경. 지붕과 옹벽, 도로 가운데 띠의 자리와 높이는 점군, 모양은 2025-12 사진 참고, 나무와 먼 건물은 추정
TE=T1+17.;MOUTH=rz(-3.2,9.9,T1-.02,TE);TX=T1+100.                               # 걷는 곳의 서쪽 끝, 보이는 끝
flatz('ztw_pave',-9.5,9.9,T1,TX,0.,1.5,.2,col=False);[B.col.append(np.array([[XP(-3.3,a,0),XP(10.,a,0),XP(10.,b,0)],[XP(-3.3,a,0),XP(10.,b,0),XP(-3.3,b,0)]])) for a,b in br(T1,TE+.3)]                                                # 걷는 바닥(충돌면만)
for u0,u1 in((10.3,17.2),(19.6,26.6)):flatz('zg_asph',u0,u1,T1-26,TX,-.06,3.,.25)
for u in(13.75,23.1):
    for t in np.arange(T1-24,TX,10.):flat('zg_line',u-.075,u+.075,t,t+5.,-.054,None,1.,False)
for u0,u1 in((9.9,10.3),(17.2,17.6),(19.2,19.6),(26.6,27.)):bx('zg_kerb',u0,u1,T1-26,TX,-.06,.08,'xXZ',.25,(1.,1.),st=8.)
flat('zg_soil',17.6,19.2,T1,TX,.06,.25,1.,False)
# 다리 앞면과 아래
bx('ztw_lconc',-14.,48.,T1-.0,T1+.7,4.0,6.9,'yYzZ',.2,(3.,3.));bx('ztw_lconc',-14.,10.1,T1,T1+.7,H-.05,4.0,'Yz',.2,(3.,3.));cross('ztw_conc',0,10.1,T1,H,4.2,'S',None);cross('ztw_lconc',-14.,-3.4,T1+.7,0.,4.,'N',.2,(3.,3.));cross('ztw_lconc',37.4,48.,T1+.7,0.,4.,'N',.2,(3.,3.));bx('ztw_lconc',26.6,27.4,T1,T1+.7,0.,4.,'xXY',.2,(3.,3.));bx('ztw_lconc',10.,10.35,T1,T1+.7,0.,4.,'xXY',.2,(3.,3.));wall('ztw_lconc',37.4,T1,T1+.7,0,4.,'W',.2,(3.,3.));wall('ztw_lconc',-3.4,T1,T1+.7,0,4.,'E',.2,(3.,3.));bx('ztw_lconc',27.4,37.4,T1,T1+.7,H-.05,4.,'Yz',.2,(3.,3.));flat('ztw_dconc',17.2,19.6,T1-26,T1,.0,.3,3.,False);[wall('ztw_dconc',u,T1-26,T1,-.06,.0,f,None) for u,f in((17.2,'W'),(19.6,'E'))]
bx('ztw_post',-14.,48.,T1+.25,T1+.33,6.9,6.98,'xXyYZ')
for u in np.arange(-13.6,48,1.6):B.tube('ztw_post',[XP(u,T1+.3,6.9),XP(u,T1+.3,7.95)],.03,6)
for h in(7.2,7.45,7.7,7.95):B.tube('ztw_post',[XP(-14,T1+.3,h),XP(48,T1+.3,h)],.025,6)
panel(13.7,T1+.7,'N','hcap',3.2,.58,4.05,frm='ztw_post',th=.05);panel(5.,T1+.7,'N','ekio',4.6,.44,3.46,lit=True,frm='ztw_post',th=.08)
# 찻길 터널 안(26m만)
flat('ztw_dconc',10.1,26.8,T1-26,T1+.02,4.0,.3,3.,False,False);wall('ztw_dconc',26.8,T1-26,T1,-.06,4.0,'W',.2,(3.,3.));wall('ztw_dconc',10.1,T1-26,T1,-.06,4.0,'E',.2,(3.,3.));cross('ztw_slot',10.1,26.8,T1-26,-.06,4.,'N',None)
for t in np.arange(T1-24,T1,4.):bx('ztw_dconc',10.1,26.8,t-.25,t+.25,3.55,4.0,'yYz',.3,(3.,3.));bx('ztw_dconc',17.9,18.9,t-.4,t+.4,-.06,3.6,'xXyY',.2,(3.,3.))
for t in(T1-6,T1-14,T1-22):lamp(13.7,t,3.5,5);lamp(23.,t,3.5,5)
# 북쪽 보행로의 입구(보이기만 함)
bx('ztw_wall',27.,37.4,T1-14,T1,0,H,'',None);flatz('ztw_floor',27.,37.4,T1-14,T1,0.,2.6,.2);flat('ztw_ceil',27.,37.4,T1-14,T1,H,.2,2.6,False,False);wall('ztw_wall',27.4,T1-14,T1,0,H,'E',.2,W34);wall('ztw_wall',37.4,T1-14,T1,0,H,'W',.2,W34);cross('ztw_glow',27.4,37.4,T1-14,0,H,'N',.3)
for t in(T1-3.,T1-8.2):colw(29.4,30.5,t-.575,t+.575,0,H)
for t in(T1-2,T1-6,T1-10):lamp(32.,t,H-.05,5)
flatz('ztw_pave',27.,46.,T1,TX,0.,1.5,.25)
# 물결 지붕(높이는 점군: 4.7, 6.2, 7.0, 6.2, 4.8m)
_rt=np.array([-1.,3.,6.,8.,9.,11.,14.,18.5]);_rz=np.array([4.75,4.85,5.5,6.6,7.05,6.5,5.4,4.75]);rf=PchipInterpolator(_rt,_rz)
def roof(u0,u1,s):
    k=np.linspace(-.6,18.4,28)
    for a,b in zip(k,k[1:]):
        za,zb=float(rf(a)),float(rf(b));a,b=T1+.7+a,T1+.7+b;p=lambda u,t,z:XP(u,t,z)
        P4('ztw_can',[p(u0,a,za-.22),p(u0,b,zb-.22),p(u1,b,zb-.22),p(u1,a,za-.22)],.16);P4('ztw_can',[p(u0,a,za),p(u1,a,za),p(u1,b,zb),p(u0,b,zb)],.3)
        for u,f in((u0,-1),(u1,1)):q=[p(u,a,za-.24),p(u,b,zb-.24),p(u,b,zb+.02),p(u,a,za+.02)];P4('ztw_post',q if f<0 else [q[1],q[0],q[3],q[2]],None)
    for t in np.arange(1.2,18,4.3):
        z=float(rf(t));B.tube('ztw_can',[XP(u0+.05,T1+.7+t,z-.25),XP(u1-.05,T1+.7+t,z-.25)],.05,8)
        for u in(u0+.35,u1-.35):bx('ztw_post',u-.12,u+.12,T1+.7+t-.12,T1+.7+t+.12,0,z-.2,'xXyY',.12);s and (colbox(u-.12,u+.12,T1+.7+t-.12,T1+.7+t+.12,0,2.4),solidbox(u-.12,u+.12,T1+.7+t-.12,T1+.7+t+.12))
roof(4.3,9.8,True);roof(27.2,32.6,False)
# 남쪽 벽 옆 지붕(점군: 4.6m, u -4~4)
flat('ztw_can',-3.6,4.25,T1+.7,T1+4.6,4.55,.16,1.,False,False);bx('ztw_post',-3.6,4.25,T1+.7,T1+4.6,4.55,4.85,'xXyYZ')
for u in(-3.3,3.95):bx('ztw_post',u-.11,u+.11,T1+4.1,T1+4.32,0,4.55,'xXyY',.12);colbox(u-.11,u+.11,T1+4.1,T1+4.32,0,2.4);u>-3 and solidbox(u-.11,u+.11,T1+4.1,T1+4.32)
# 찻길 옆 스테인리스 난간
def guard(u,a,b):
    for t in np.arange(a,b-1.4,1.75):B.tube('ztw_ss',[XP(u,t,0),XP(u,t,.72),XP(u,t+.08,.80),XP(u,t+1.42,.80),XP(u,t+1.5,.72),XP(u,t+1.5,0)],.030,10);B.tube('ztw_ss',[XP(u,t,.40),XP(u,t+1.5,.40)],.022,8)
guard(9.75,T1+1.,T1+9.6);guard(27.25,T1+1.,T1+8.8);guard(9.75,T1+25,T1+60);guard(27.25,T1+35,T1+60)
# 흰 정사각 판을 비스듬히 붙인 삼각 벽(지상으로 오르는 계단의 옆벽)
def gable(u0,u1,a,m,b,zt):
    p=[(a,0.),(b,0.),(m,zt)]
    for u,s in((u0,-1),(u1,1)):
        P=np.array([XP(u,t,z) for t,z in p]);n=np.r_[LN.E(a)*s,0.];d=(LN.p(0,b)-LN.p(0,a))/(b-a)
        poly3('ztw_out',P,n,lambda q:((lambda x,y:((x*.80+y*.60),(-x*.60+y*.80)))(np.dot(q[:2]-P[0][:2],d),-q[2])))
        for w in(-1.1,.9):                                                 # 어두운 작은 네모 창
            c=XP(u+s*.006,m+w,2.2);D3=np.r_[d,0.];h=np.array([0,0,1.]);x=(D3*.8+h*.6)*.36;y=(h*.8-D3*.6)*.36;q=[c-x-y,c+x-y,c+x+y,c-x+y];P4('ztw_base',q if s>0 else q[::-1],None)
    P4('ztw_out',[XP(u1,a,0),XP(u0,a,0),XP(u0,m,zt),XP(u1,m,zt)],.2,uvm=(2.,2.));P4('ztw_out',[XP(u0,b,0),XP(u1,b,0),XP(u1,m,zt),XP(u0,m,zt)],.2,uvm=(2.,2.))
gable(9.92,10.27,T1+10.,T1+12.5,T1+24.,6.8);gable(26.63,27.,T1+9.,T1+15.,T1+34.,6.8);bx('ztw_conc',-3.9,-3.2,T1,T1+40,0,.85,'xXYZ',.15,(3.,3.),st=8.);bx('ztw_hedge',-3.85,-3.3,T1+4.7,T1+39.8,.85,1.35,'xXyYZ',.3,(1.,1.),st=6.)
cwu(-3.2,T1,TE,0,3.);cwu(9.75,T1,TE,0,2.4);cwt(-3.4,10.,TE,0,2.4);cwt(-3.4,0.,T1,0,3.);cross('ztw_wall',-3.6,0.,T1+.0,0,4.2,'N',.15,W34)
# 막음: 공사용 가로대 줄(이쪽 서쪽은 다음 구역)
for i,u in enumerate(np.arange(-1.6,9.,2.15)):put('cone_bar',u,TE+.35,'S',0.,False)
# 옹벽과 심은 나무
for u,f in((-9.5,'E'),(46.,'W')):
    wall('ztw_conc',u,T1,TX,0,6.6,f,.3,(3.,3.),st=10.);s=-1 if f=='E' else 1;flat('zg_soil',min(u,u+s*14),max(u,u+s*14),T1,TX,6.6,.6,1.,False,st=10.);B.tube('ztw_post',[XP(u,t,7.6) for t in np.linspace(T1,TX,12)],.03,6);[B.tube('ztw_post',[XP(u,t,6.6),XP(u,t,7.6)],.025,6) for t in np.arange(T1+1,TX,2.5)]
bx('ztw_hedge',17.65,19.15,T1+2.,TX,.05,1.25,'xXyZ',.3,(1.,1.),st=6.)
g=np.random.default_rng(4)
for t in np.arange(T1+2.4,TX,.9):blob('ztw_hedge',XP(18.4+g.uniform(-.25,.25),t,1.15),.55,.7,int(t*10),.3)
for i,t in enumerate(np.arange(T1+27.,TX,14.)):
    for u in(18.4,):q=LN.p(u,t);tree(q[0],q[1],0.,8.5+(i%3),2.5,i+10)
for i,t in enumerate(np.arange(T1+5.,TX,8.)):
    for j,u in enumerate((-13.,50.)):q=LN.p(u+g.uniform(-1.5,1.5),t);tree(q[0],q[1],6.5,9.+(i*3+j)%4,3.0,i*2+j+40)
for i,t in enumerate(np.arange(T1+46.,TX-4,9.)):
    for j,u in enumerate((3.,33.)):q=LN.p(u,t);tree(q[0],q[1],0.,7.5+(i+j)%3,2.6,i*2+j+80)
# 서쪽 끝을 건너는 다리(점군: 위 길 높이)
bx('ztw_conc',-24.,62.,TX,TX+14.,4.9,6.9,'yzZ',.4,(3.,3.));bx('ztw_post',-24.,62.,TX+.2,TX+.28,7.8,7.9,'xXyYZz')
for u in np.arange(-24,62,1.9):B.tube('ztw_post',[XP(u,TX+.24,6.9),XP(u,TX+.24,7.8)],.025,5)
for u in(-9.,9.,18.4,28.,45.):bx('ztw_conc',u-.8,u+.8,TX+.5,TX+13.,0,4.9,'xXyY',.4,(3.,3.))
for u0,u1 in((-9.5,46.),):flatz('ztw_pave',u0,u1,TX,TX+60,-.02,1.5,.6);bx('ztw_hedge',u0,u1,TX+58,TX+59,0,5.,'y',.5)
# 먼 건물(상자에 창 무늬)
def tower(u,t,w,d,h,mat,uvm=(30.,30.)):bx(mat,u-w/2,u+w/2,t-d/2,t+d/2,0,h,'xXy',1.6,uvm,st=1e9)
for a in((-34.,T1+12,30,46,60,'zg_b1'),(-42.,T1+54,30,30,95,'zg_b0'),(72.,T1+30,34,50,110,'zg_b2'),(100.,T1+46,30,36,84,'zg_b4'),(-58.,T1+30,26,36,120,'zg_b3')):tower(*a)
B.addfix('ztw_veil',np.array([[-171.,130.,0],[-171.,152.,0],[-171.,152.,3.2],[-171.,130.,3.2]]),np.tile([-1.,0,0],(4,1)),np.zeros((4,2)),[[0,2,1],[0,3,2]])   # 옆 구역의 밝기를 흉내 내는 막. 굽고 나서 뺌
# 빛 계산에 쓰는 하늘(굽고 나서 strip.py로 뺌. 보이는 하늘은 서쪽 지상 광장 구역의 것)
nu,nv=36,10;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-.05,np.pi/2,nv+1);T_h,P_h=np.meshgrid(th,ph);D_=np.stack([np.cos(P_h)*np.cos(T_h),np.cos(P_h)*np.sin(T_h),np.sin(P_h)],-1).reshape(-1,3);c_=XP(14.,120.,0.)
B.addfix('zg_sky',c_+D_*420,-D_,np.c_[T_h.ravel()/(2*np.pi)*2,np.clip(1-P_h.ravel()/(np.pi/2),.002,.998)],[f for j in range(nv) for i in range(nu) for q in[j*(nu+1)+i] for f in([q,q+1,q+nu+2],[q,q+nu+2,q+nu+1])])
