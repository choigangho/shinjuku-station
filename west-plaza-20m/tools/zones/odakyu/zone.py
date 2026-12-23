# 오다큐 신주쿠역 지하 1층: 개찰구 안쪽 콩코스와 지하 승강장(7~10번)
# 근거: 승강장 끝선·선로·계단 자리는 OSM(ODbL), 천장·기둥·계단 단수·판 크기는 2016-12 사진의 각도로 계산, 남쪽 끝과 막아 둔 계단은 추정. 자세한 구분은 NOTES.md
from zd_line import *
LN=UG;exec(compile(open(ZDIR+'/common.py').read(),'common','exec'))
C0,CL,CT=2.5,LOW+2.70,2.80                                                 # 콩코스 천장, 승강장 천장, 선로 위 천장(z)
TS,TB,TT=-132.,54.55,57.0                                                  # 승강장 남쪽 끝, 계단 아래와 위
B1,B2=48.2,51.0                                                            # 9·10번, 7·8번 선로 끝의 곧은 부분
UW,UJ,TJ=-7.4,-11.98,61.0;UE=19.0;UG_=15.6;TGS,TGN=57.4,66.0                # 콩코스 서쪽 벽, 셔터 쪽 벽, 셔터 줄, 동쪽 벽, 연락 개찰구 줄과 남북 끝
R0,R1,RU=45.0,57.6,-10.35                                                   # 경사로 아래, 위, 동쪽 가장자리
BK=(-.4,3.9,53.2,58.0)                                                     # 흰 방(9번과 8번 계단 사이)
tN=lambda u:84.8-.11*np.asarray(u,float)                                    # y=84 선
sl,ss=Sci('L'),Sci('S');BL,BS=[(float(a(75.)),float(b(75.)),c,d) for a,_,b,c,d in(scibox(UG,'L'),scibox(UG,'S'))]
W1=lambda t:S1(t)-SW;E1=lambda t:S1(t)+SW;W2=lambda t:S2(t)-SW;E2=lambda t:S2(t)+SW
# ---------- 콩코스 바닥과 천장
REC=[(UJ,UW,TT,TJ),(UW,BL[0],TT,79.),(BL[0],BL[1],58.,BL[2]),(BL[1],BS[0],58.,79.),(BS[0],BS[1],58.,BS[2]),(BS[1],UE,58.,79.),(UW,BL[0],79.,83.),(BL[1],BS[0],79.,83.),(BS[0],BS[1],BS[3],82.9),(BS[1],UE,79.,82.9),(BL[0],BL[1],BL[3],84.),(BL[0],BK[0],TT,58.),(BK[1],UE,TT,58.)]
for a,b,c,d in REC:flat('zd_plank',a,b,c,d,0.,.10)
for a,b,c in((UW,BL[0],83.),(BL[0],BL[1],84.),(BL[1],BS[0],83.),(BS[0],17.27,82.9)):
    if float(tN(a))>c+.01:
        q=[(a,c),(b,c),(b,float(tN(b))),(a,float(tN(a)))];P4('zd_plank',[XP(u,t,0.) for u,t in q],.1,uv=[(u/3.6,-t/3.6) for u,t in q],col=True);P4('zd_rib',[XP(u,t,C0) for u,t in(q[3],q[2],q[1],q[0])],.14,uv=[(u,-t) for u,t in(q[3],q[2],q[1],q[0])])
for a,b,c,d in REC+[(UJ,BK[0],54.3,TT),(BK[1],14.38,54.3,TT),(14.38,UE,TT,TT+.01)]:
    if d-c>.1:flat('zd_rib',a,b,c,d,C0,.14,1.,False,False)
# ---------- 계단과 경사로
for a,b in((RU,BK[0]),(BK[1],14.38)):
    for i in range(7):
        t=TT-i*.35;z=-i*.15;cross('zd_step',a,b,t,z-.15,z,'S',.12,(1.2,1.2))
        if i<6:flat('zd_step',a,b,t-.35,t,z-.15,.12,1.2,False);flat('zd_nose',a,b,t-.35,t-.305,z-.147,None,1.,False)
        flat('zd_nose',a,b,t,t+.045,z+.003,None,1.,False) if i==0 else None
    P=[XP(a,TB,LOW),XP(b,TB,LOW),XP(b,TT,0.),XP(a,TT,0.)];B.col.append(np.array([[P[0],P[1],P[2]],[P[0],P[2],P[3]]]));RAISEDZ.append((0.,True,rz(a,b,TB,TT)))
    flat('zd_tile',a,b,TB,TT-2.1,LOW,.12)
    tac(a+.25,b-.25,TB-.75,TB-.15,LOW);tac(a+.25,b-.25,TT+.15,TT+.75,0.)
zr=lambda t:LOW*np.clip((R1-np.asarray(t,float))/(R1-R0),0,1)
for a,b in br(R0,R1):P4('zd_grip',[XP(UJ,a,zr(a)),XP(RU,a,zr(a)),XP(RU,b,zr(b)),XP(UJ,b,zr(b))],.12,uv=[(0,-a/.6),(1.6/.6,-a/.6),(1.6/.6,-b/.6),(0,-b/.6)],col=True)
RAISEDZ.append((0.,True,rz(UJ,RU,R0,R1)));flat('zd_plank',UJ,RU,R1,R1+.01,0.)
P4('zd_step',[XP(RU,t,z) for t,z in((R0,LOW),(TB,LOW),(TB,zr(TB)+.06),(R0,LOW+.06))],.13,uvm=(1.2,1.2));P4('zd_step',[XP(RU,t,z) for t,z in((TB,LOW),(R1,LOW),(R1,.002),(TB,zr(TB)+.06))],.13,uvm=(1.2,1.2));cwu(RU,R0,R1,LOW,1.3)
for t in np.arange(R0,R1+.1,.14):B.tube('steel',[XP(RU+.03,t,zr(t)+.06),XP(RU+.03,t,zr(t)+1.)],.008,5)
B.tube('steel',[XP(RU+.03,t,zr(t)+1.02) for t in(R0-.05,R0,51.,R1)],.024,10)
for u,w in((RU-.05,-1),(UJ+.07,-1)):
    for h in(.85,.65):rail([XP(u,t,zr(t)+h) for t in(R0-.3,R0,51.,R1,R1+.3)],wall_=LN.E(50.)*(1 if u>-11 else -1))
for u,f in((RU+.12,1),(BK[0]-.07,-1),(BK[1]+.07,1),(14.31,-1)):
    for h in(.85,.65):rail([XP(u,t,z+h) for t,z in((TB-.3,LOW),(TB,LOW),(TT,0.),(TT+.3,0.))],wall_=LN.E(55.)*(-f if u!=RU+.12 else -1))
# ---------- 콩코스 벽
wall('zd_tilew',UW,TJ,83.,0,C0,'E',.12,(1.2,1.2));P4('zd_tilew',[XP(UW,83.,0),XP(UW,float(tN(UW)),0),XP(UW,float(tN(UW)),C0),XP(UW,83.,C0)],.12,(1.2,1.2));q=float(tN(UW));q2=float(tN(-5.));P4('zd_tilew',[XP(UW,q,0),XP(-5.,q2,0),XP(-5.,q2,C0),XP(UW,q,C0)],.12,(1.2,1.2));cwu(UW,TJ,83.,0,2.4);cw(LN.p(UW,q),LN.p(-5.,q2),0,2.4);cw(LN.p(UW,83.),LN.p(UW,q),0,2.4)
cross('zd_blue',UJ,UW,TJ,0,2.1,'S');cross('zd_cream',UJ,UW,TJ,2.1,C0,'S');cwt(UJ,UW,TJ,0,2.4);panel(-10.6,TJ,'S','works',1.35,1.95,.08,frm=None,th=.01);panel(-8.9,TJ,'S','a0',.8,1.6,.25,frm='trim')
for x in np.arange(UJ+.15,UW,.18):bx('zd_navy',x,x+.02,TJ-.012,TJ,0,2.1,'xXy')
wall('zd_tilew',UJ,TB-.2,TJ,LOW,C0,'E',.12,(1.2,1.2));cwu(UJ,TB-.2,TJ,-.6,2.4)
wall('zd_tilew',WW,TS,48.,LOW,CL,'E',.12,(1.2,1.2));wall('zd_tilew',WW,48.,TB-.2,LOW,C0,'E',.12,(1.2,1.2));cwu(WW,TS,TB-.2,LOW,LOW+2.4)
# 동쪽: 북쪽 끝, 매표기 벽, 유리 사무실, 연락 개찰구, 7번 승강장 벽
q=float(tN(17.27));P4('zd_tilew',[XP(17.27,q,0),XP(UE,q-.0,0),XP(UE,q,C0),XP(17.27,q,C0)],.12,(1.2,1.2));cw(LN.p(17.27,q),LN.p(UE,q),0,2.4);wall('zd_tilew',UE,73.6,q,0,C0,'W',.12,(1.2,1.2));cwu(UE,73.6,q,0,2.4)
OF=(17.4,UE,TGN,73.6)
bx('zd_cream',*OF,0,.95,'xyY',.12);bx('zd_cream',*OF,2.05,C0,'xyY',.12);bx('zd_win',OF[0]+.02,OF[1],OF[2]+.02,OF[3]-.02,.95,2.05,'xyY',.15);colbox(*OF,0,2.4);solidbox(*OF)
for t in np.arange(OF[2],OF[3]+.1,(OF[3]-OF[2])/4):bx('steel',OF[0]-.01,OF[0]+.04,t-.02,t+.02,.95,2.05,'xyY')
panel(OF[0],71.1,'W','lost',.8,.42,2.07,lit=True);bx('steel',OF[0]-.35,OF[0],69.,73.2,.92,.96,'xyYzZ')
for k,n in enumerate(('odq_ticket_white','odq_ticket_blue','odq_ticket_blue2','odq_ticket_pink','odq_ticket_white')):put(n,UE-.012,75.2+k*1.0,'W',0.)
panel(UE,77.2,'W','fare',2.6,.45,2.04,lit=True);panel(UE,80.9,'W','ticket',1.3,.28,2.1,lit=True)
wall('zd_tilew',UE,TGS-.42,TGN,0,C0,'W',.12,(1.2,1.2));cwu(UE,TGS,TGN,0,2.4);cross('zd_tilew',14.38,UE,TGS-.4,0,C0,'N',.12,(1.2,1.2));cwt(14.38,UE,TGS-.4,0,2.4)
cross('zd_grey',OF[0],UE,TGN-.02,0,C0,'S',.13);cross('zd_grey',UG_,OF[0],TGN,0,C0,'S',.13);cross('zd_tilew',UG_,OF[0],TGN+.12,0,C0,'N',.12,(1.2,1.2));wall('zd_tilew',UG_-.1,TGN-.1,TGN+.12,0,C0,'W',.12,(1.2,1.2));colbox(UG_-.1,OF[0],TGN,TGN+.12,0,2.4);solidbox(UG_-.1,OF[0]+.05,TGN,TGN+.12)
for a in(58.0,61.2):bx('zd_grey',UE-.05,UE,a,a+3.1,0,2.2,'xyYZ',.13);[bx('mbase',UE-.056,UE-.05,a,a+3.1,z,z+.012,'x') for z in np.arange(.12,2.2,.12)]
wall('zd_tilew',WE,TS,TB,LOW,CL,'W',.12,(1.2,1.2));cwu(WE,TS,TB,LOW,LOW+2.4);wall('zd_tilew',14.38,TB-.2,TGS-.4,LOW,C0,'W',.12,(1.2,1.2));cwu(14.38,TB-.2,TGS-.4,LOW,2.4)
for k,t in enumerate((78.4,80.)):put(('vending_white','vending_red')[k],UW+.42,t,'E',0.)
for k,(t,a) in enumerate(((63.4,'a1'),(65.6,'a2'),(68.6,'a3'),(71.,'a0'),(76.,'mapv'))):panel(UW,t,'E',a,.75,1.1 if a!='mapv' else 1.55,.85 if a!='mapv' else .6,lit=k%2==0)
bx('zd_cream',UW,UW+.03,72.6,73.9,0,2.0,'XyYZ',.13);panel(UW+.03,73.25,'E','fdoor',.5,.14,1.5,frm=None,th=.003)
# 연락 개찰구
g0,g1=58.6,65.4
for k,t in enumerate(np.arange(g0,g1,.8)):
    nm=('zdg_b','zdg_y','zdg_b','zdg_p')[k%4]+('_end' if k==len(np.arange(g0,g1,.8))-1 else '')
    base='odq_gate'+('_end' if nm.endswith('_end') else '');PP._C[nm]={q_.replace('prop_salmon',{'b':'bluem','y':'yellowm','p':'orange'}[nm[4]]):v for q_,v in PP.load(base).items()};put(nm,UG_+.9,t,'W',0.)
bx('zd_grey',UG_-.02,UG_+.30,TGS-.4,TGN,2.02,C0,'xXz',.13)
F=fr(UG_-.02,(g0+g1)/2,'W',0.);pan(F,'ban_g',3.5,.39,2.06,-1.75,True,None,.02);pan(F,'cgate',2.7,.38,2.06,1.6,True,None,.02)
for t in(TGS-.4,TGN):bx('zd_cream',UG_-.1,UG_+.4,t-(0 if t<60 else .5),t+(.5 if t<60 else 0),0,2.02,'xXyY',.12);colbox(UG_-.1,UG_+.4,t-(0 if t<60 else .5),t+(.5 if t<60 else 0),0,2.02)
SOLIDZ+=[np.array(rz(UG_-.1,UG_+.4,TGS-.4,TGS+.1).exterior.coords)]
# ---------- 흰 방과 기둥
u0,u1,t0,t1=BK
bx('zd_wp',*BK,LOW,C0,'xXyY',.12,(3.,2.7));colbox(*BK,LOW,1.4);colbox(*BK,0,2.4);solidbox(*BK)
put('bins_3',1.9,t1+.3,'N',0.);panel(3.2,t1,'N','lost',.62,.46,1.45,frm=None,th=.003);panel(u1,56.6,'E','a1',.62,.9,.75,frm=None,th=.003);panel(.4,t1,'N','mapv',.7,1.45,.55)
PC=[(3.4,62.3,'pil','pil2'),(9.7,62.3,'pil','pil2'),(-3.7,62.3,'pil2','pil'),(4.9,70.,'pil','map'),(9.9,70.2,'pil2','pil'),(4.9,78.,'map','pil'),(9.9,78.,'pil','map')]
for u,t,k1,k2 in PC:
    pillar(u,t,.45,0.,C0)
    for f,du,dt,k in(('S',0,-.45,k1),('N',0,.45,k1),('E',.45,0,k2),('W',-.45,0,k2)):
        if k=='map':panel(u+du,t+dt,f,k,.78,.76,1.0,frm='steel',th=.02)
        else:panel(u+du,t+dt,f,k,.78,1.98,.14,frm='steel',th=.02)
for t in np.arange(43.5,-30.,-7.5):
    for s in(-1,1):
        u=float(E1(t)+W2(t))/2+s*1.85;pillar(u,t,.46,LOW,CL,'zd_cream');panel(u+s*.46,t,'E' if s>0 else 'W','nameV',.26,1.02,LOW+.75,frm=None,th=.012) if int(round((43.5-t)/7.5))%2==0 else panel(u+s*.46,t,'E' if s>0 else 'W','notice',.5,.38,LOW+1.25,frm=None,th=.004)
        panel(u,t-.46,'S','pil2' if s>0 else 'timeb',.62,1.5 if s>0 else 1.2,LOW+.55,frm='steel',th=.02)
    u=float(E2(t))+2.75;pillar(u,t,.42,LOW,CL);panel(u-.42,t,'W','nameV',.26,1.02,LOW+.75,frm=None,th=.012)
pillar(-9.8,TT+.75,.32,0.,C0);panel(-9.8,TT+.43,'S','nosm',.3,.42,1.2,frm=None,th=.003)
for t in np.arange(-48.,TS+4,-7.5):pu=float(WE(t));bx('zd_cream',pu-.35,WE,t-.45,t+.45,LOW,CL,'xyY',.10);colbox(pu-.35,WE,t-.45,t+.45,LOW,LOW+2.4);solidbox(pu-.35,lambda q:WE(q)+.05,t-.45,t+.45);panel(pu-.35,t,'W','nameV',.26,1.02,LOW+.75,frm=None,th=.012)
# 8·9번 가운데의 흰 벽 덩어리와 둥근 문
mid=lambda t:(E1(t)+W2(t))/2;hwf=lambda t:np.clip((W2(t)-E1(t))/2-2.35,.3,1.85);BLK=[]
for t1 in np.arange(-47.5,-100.,-10.):
    t0=t1-7.4;BLK.append((t0,t1));a,b=(lambda t:mid(t)-hwf(t)),(lambda t:mid(t)+hwf(t))
    bx('zd_wp',a,b,t0,t1,LOW,CL,'xXyY',.11,(3.7,2.7));colbox(a,b,t0,t1,LOW,LOW+2.4);solidbox(a,b,t0,t1);bx('zd_base',lambda t:mid(t)-hwf(t)-.012,lambda t:mid(t)+hwf(t)+.012,t0-.012,t1+.012,LOW,LOW+.17,'xXyYZ')
    for f,fn_ in(('W',a),('E',b)):
        for k,(o,kk,w,h) in enumerate(((1.6,'timeb',.68,1.3),(4.4,'mapv',.62,1.28),(6.3,'notice',.5,.38))):panel(fn_,t0+o,f,kk,w,h,LOW+(.62 if h>1 else 1.3),lit=kk=='mapv')
        for o in(1.2,3.7,6.2):u=float(fn_(t0+o))+(.32 if f=='E' else -.32);down(u,t0+o,CL,.09,2)
    if t0-2.6>-97:                                                          # 덩어리 사이의 둥근 문
        k=np.linspace(0,np.pi,13);tt=t0-1.3+1.3*np.cos(k);hh=LOW+1.55+.95*np.sin(k)
        for f,fn_ in(('W',a),('E',b)):
            for i in range(12):
                q=[(tt[i],hh[i]),(tt[i],CL),(tt[i+1],CL),(tt[i+1],hh[i+1])];P=[XP(float(fn_(x)),x,z) for x,z in q];e=LN.E(t0);n_=np.r_[e if f=='E' else -e,0];B.addfix('zd_white',P,np.tile(n_,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        for i in range(12):
            P=[XP(float(a(tt[i])),tt[i],hh[i]),XP(float(b(tt[i])),tt[i],hh[i]),XP(float(b(tt[i+1])),tt[i+1],hh[i+1]),XP(float(a(tt[i+1])),tt[i+1],hh[i+1])];P4('zd_white',P[::-1],.13)
# ---------- 승강장 바닥, 끝, 천장, 선로
flat('zd_tile',RU,14.38,52.7,TB,LOW,.10);flat('zd_tile',WW,W1,TS,R0,LOW,.10);flat('zd_tile',RU,W1,R0,52.7,LOW,.10);flat('zd_tile',E1,W2,TS,52.7,LOW,.10);flat('zd_tile',E2,WE,TS,52.7,LOW,.10)
for f,t,o in((S1,B1,1),(S2,B2,1)):                                              # 선로 끝의 둥근 막이
    q=np.linspace(np.pi,0,17);IN=[(float(f(t))+SW*np.cos(a),t+SW*np.sin(a)) for a in q];flat('zd_bed',lambda x:f(x)-SW,lambda x:f(x)+SW,t,t+SW,LOW-1.1,.3,2.)
    for (a,b),(c,d) in zip(IN,IN[1:]):
        P4('steel',[XP(a,b,LOW-1.1),XP(c,d,LOW-1.1),XP(c,d,LOW+.86),XP(a,b,LOW+.86)],.12)
        g=lambda u_,t_,k_:(float(f(t))+(u_-float(f(t)))*k_,t+(t_-t)*k_);A,D=g(a,b,1.075),g(c,d,1.075);P4('steel',[XP(*D,LOW),XP(*A,LOW),XP(*A,LOW+.86),XP(*D,LOW+.86)],.12);P4('steel',[XP(a,b,LOW+.86),XP(c,d,LOW+.86),XP(*D,LOW+.86),XP(*A,LOW+.86)],.12);cw(LN.p(*A),LN.p(*D),LOW,LOW+2.4)
    for s in(-1,1):                                                             # 막이의 곧은 부분(선로 양옆 3m)
        x=lambda q,o_=0:f(q)+s*(SW+o_);wall('steel',lambda q:x(q,.12),t-3.,t,LOW,LOW+.86,'E' if s>0 else 'W',.12);wall('steel',x,t-3.,t,LOW-.30,LOW+.86,'W' if s>0 else 'E',.12);flat('steel',*((x,lambda q:x(q,.12)) if s>0 else (lambda q:x(q,.12),x)),t-3.,t,LOW+.86,.12,1.,False);cross('steel',*sorted((float(x(t-3.)),float(x(t-3.,.12)))),t-3.,LOW,LOW+.86,'S',.12)
flat('zd_tile',lambda t:S1(t)-SW,lambda t:S1(t)+SW,B1+SW,52.7,LOW,.10)
def fan(f,t):
    """둥근 막이 옆의 바닥 모서리"""
    for s in(-1,1):
        q=np.linspace(0,np.pi/2,9);c=(float(f(t))+s*SW,t+SW);V=[XP(*c,LOW)]+[XP(float(f(t))+s*SW*np.cos(a),t+SW*np.sin(a),LOW) for a in q];B.addfix('zd_tile',V,np.tile([0,0,1.],(len(V),1)),np.array([(0.,0.)]+[(s*SW*np.cos(a)/3.6,-SW*np.sin(a)/3.6) for a in q]),[[0,i+1,i+2] for i in range(8)],None,True)
fan(S1,B1);fan(S2,B2);flat('zd_tile',lambda t:S2(t)-SW,lambda t:S2(t)+SW,52.6,52.7,LOW,.1)
TX=TS-9.
for u,s,tb in((W1,1,B1-3),(E1,-1,B1-3),(W2,1,B2-3),(E2,-1,B2-3)):
    edge(u,TS,tb,LOW,s);o=lambda q,u=u,s=s:u(q)-s*.15
    wall('zd_rib',o,TX,tb+3,CL,CT,'E' if s>0 else 'W',.16,(1.,1.));line_lamp(lambda q,u=u,s=s:u(q)-s*.50,TS+.5,tb+2.5,CL,.16,8,.05,1.5);wall('bwall',u,TX,TS,LOW-.3,CL+.02,'E' if s>0 else 'W',.3,(2.,2.))      # 남쪽 끝 너머 터널의 옆벽(추정)
def ceil(a,b,t0,t1):flat('zd_rib',a,b,t0,t1,CL,.14,1.,False,False)
SA,SB=-41.,-33.6                                                                # 막아 둔 계단의 자리
stA=lambda t:mid(t)-1.35;stB=lambda t:mid(t)+1.35;pA=lambda t:WE(t)-2.5
ceil(WW,lambda t:W1(t)-.15,TS,48.);ceil(RU,lambda t:W1(t)-.15,48.,B1);ceil(RU,BK[0],B1,54.3);ceil(lambda t:E1(t)+.15,lambda t:W2(t)-.15,TS,SA);ceil(lambda t:E1(t)+.15,stA,SA,SB);ceil(stB,lambda t:W2(t)-.15,SA,SB);ceil(lambda t:E1(t)+.15,lambda t:W2(t)-.15,SB,B1);ceil(BK[0],lambda t:W2(t)-.15,B1,B2);ceil(BK[0],14.38,B2,54.3);ceil(lambda t:E2(t)+.15,WE,TS,SA);ceil(lambda t:E2(t)+.15,pA,SA,SB);ceil(lambda t:E2(t)+.15,WE,SB,B2)
flat('zd_rib',UJ,RU,48.,54.3,C0,.14,1.,False,False);cross('zd_rib',UJ,RU,48.,CL,C0,'N',.13);wall('zd_rib',RU,48.,54.3,CL,C0,'W',.13)
for a,b in((RU,BK[0]),(BK[1],14.38)):                                           # 콩코스와 승강장 천장이 만나는 턱과 연기 막이 유리
    cross('zd_rib',a,b,54.3,CL,C0,'N',.13);bx('steel',a,b,54.27,54.31,CL-.34,CL-.30,'yYzZ');cross('kglasst',a,b,54.29,CL-.30,CL,'N',None);[bx('steel',x-.015,x+.015,54.27,54.31,CL-.30,CL,'xXyY') for x in np.arange(a+.02,b,1.5)]
for f,t in((S1,B1),(S2,B2)):
    flat('zd_tceil',lambda q:f(q)-SW-.15,lambda q:f(q)+SW+.15,TX,t,CT,.25,2.,False,False);cross('zd_rib',float(f(t))-SW-.15,float(f(t))+SW+.15,t,CL,CT,'S',.2);track(f,TX,t-.6,LOW,SW);flat('zd_bed',lambda q:f(q)-SW,lambda q:f(q)+SW,t-.61,t+.01,LOW-1.1,.25,2.,False);[wall('zd_pit',(lambda q,s=s:f(q)+s*SW),t-.61,t+.01,LOW-1.1,LOW-.28,'E' if s<0 else 'W',.2,(2.,2.)) for s in(-1,1)];cross('blackm',float(f(TX))-SW-.2,float(f(TX))+SW+.2,TX,LOW-1.1,CT,'N',None)
    bx('zd_dark',lambda q:f(q)-.03,lambda q:f(q)+.03,TX,t-1.,CT-.32,CT-.26,'xXz')
    for q in np.arange(TS+2,t-1,5.):bx('zd_dark',float(f(q))-.09,float(f(q))+.09,q-.16,q+.16,CT-.26,CT-.02,'xXyY')
    bx('zd_dark',float(f(t-2.))-.55,float(f(t-2.))+.55,t-2.2,t-1.4,LOW-1.1,LOW-.25,'xXyYZ',.2);[lamp(f,q,CT-.06,2) for q in np.arange(TS,t,6.)]
# ---------- 두 층을 잇는 계단: 겉벽
for S_,(a,b,c,d) in((sl,BL),(ss,BS)):
    S_.build()
    wall('zd_tilew',a,c,d,0,C0,'W',.12,(1.2,1.2));wall('zd_tilew',b,c,d,0,C0,'E',.12,(1.2,1.2))
    m=(a+b)/2;cross('zd_tilew',m,b,d,0,C0,'N',.12,(1.2,1.2));cross('zd_tilew',a,m,c,0,C0,'S',.12,(1.2,1.2))
    for x0,x1 in((a,a+.14),(b-.14,b)):cross('zd_tilew',x0,x1,c,0,C0,'S',.12,(1.2,1.2));cross('zd_tilew',x0,x1,d,0,C0,'N',.12,(1.2,1.2))
    for u,t,f in((m+1.1,c-.02,'S'),(m-1.1,d+.02,'N')):panel(u,t,f,'d45' if S_.k=='L' else 'd23',1.5,.21,2.26,lit=True,frm='trim',th=.05)
    cwu(a,c,d,0,2.4);cwu(b,c,d,0,2.4);cwt(m-.12,b,d,0,2.4);cwt(a,m+.12,c,0,2.4)
    for x,w in((a+.07,.07),(m,.12),(b-.07,.07)):SOLIDZ.append(soft(rz(x-w,x+w,c,d)))
    panel(b,(c+d)/2-3,'E','b0',2.4,1.1,.8,lit=True);panel(b,(c+d)/2+2.4,'E','a2',.8,1.15,.8);panel(a,(c+d)/2+2.,'W','b1',2.4,1.1,.8,lit=True);panel(a,(c+d)/2-3.,'W','map',1.2,1.16,.8)
    tac(m+.2,b-.2,c-.75,c-.15,0.);tac(a+.2,m-.2,d+.15,d+.75,0.)
    for t in(c+2.5,(c+d)/2,d-2.5):lamp(m-1.1,t,8.0,3);lamp(m+1.1,t,8.0,3)            # 위층 천장등의 빛(보이는 등은 지상 구역에 있음)
# ---------- 남쪽 개찰구로 가는 막아 둔 계단(8·9번 가운데, 7번 벽 쪽)
def upst(a,b,t0,wl):
    """북쪽으로 오르는 계단. 계단참에서 셔터로 막음"""
    n=17;r=.15;t1=t0+n*.35;L0=LOW;Z=LOW+n*r;ZC=3.75;te=SB
    for i in range(n):
        t=t0+i*.35;cross('zd_step',a(t),b(t),t,L0+i*r,L0+(i+1)*r,'S',.12,(1.2,1.2));flat('zd_step',a,b,t,t+.35,L0+(i+1)*r,.12,1.2,False);flat('zd_nose',a,b,t,t+.045,L0+(i+1)*r+.003,None,1.,False)
    flat('zd_step',a,b,t1,te,Z,.12,1.2,False);cross('shutterw',float(a(te)),float(b(te)),te-.02,Z,ZC,'S',.12,(1.9,1.9));cross('zd_tilew',float(a(te)),float(b(te)),te,LOW,CL,'N',.12,(1.2,1.2));flat('zd_rib',a,b,t0,te,ZC,.14,1.,False,False);cross('zd_tilew',float(a(t0)),float(b(t0)),t0,CL,ZC,'N',.13,(1.2,1.2))
    hs=lambda t:L0+np.clip((t-t0)*r/.35,0,n*r)
    for u,f,g in((a,'E','W'),(b,'W','E')):
        wall('zd_yel',u,t0,te,LOW,ZC,f,.12,(1.6,1.6))
        if u is WE:continue
        K=[t0]+[t0+2.,t0+4.,te]
        for p,q in zip(K,K[1:]):                                                 # 겉벽: 위쪽은 비스듬한 유리
            zp,zq=min(float(hs(p))+.75,CL),min(float(hs(q))+.75,CL)
            w=[(p,LOW),(q,LOW),(q,CL),(p,CL)];w=w if g=='E' else [w[1],w[0],w[3],w[2]];o=(.05 if g=='E' else -.05)
            P4('zd_tilew',[XP(float(u(t))+o,t,z) for t,z in w],.12,uv=[(t/1.2,-z/1.2) for t,z in w])
        cross('steel',*sorted((float(u(t0)),float(u(t0))+(.05 if g=='E' else -.05))),t0,LOW,CL,'S')
        for h_ in(.85,.62):rail([XP(float(u(t))+(.07 if f=='E' else -.07),t,float(hs(t))+h_) for t in(t0-.2,t0,t1,te-.2)],wall_=LN.E(t0)*(-1 if f=='E' else 1))
    cwu(a,t0,te,LOW,LOW+2.4);cwu(b,t0,te,LOW,LOW+2.4);cwt(float(a(t0)),float(b(t0)),t0,LOW,LOW+2.4);cwt(float(a(te)),float(b(te)),te,LOW,LOW+2.4);SOLIDZ.append(np.array(rz(a,(lambda t:WE(t)+.05) if b is WE else b,t0,te).exterior.coords))
    for t in(t0+2.,t0+5.5):lamp(lambda q:(a(q)+b(q))/2,t,ZC-.1,3);bx('tube',lambda q:(a(q)+b(q))/2-.6,lambda q:(a(q)+b(q))/2+.6,t-.05,t+.05,ZC-.06,ZC,'xXyYz')
    m=float((a(t0)+b(t0))/2);PP.place(B,'cone_bar',*LN.p(m,t0-.35),PP.facing(*np.array([LN.E(t0)[1],-LN.E(t0)[0]])),LOW,False);hang(m,t0-.05,'south',1.5,.31,CL-.42,CL,'S')
upst(stA,stB,SA,0);upst(pA,WE,SA,1)
panel(lambda t:stB(t)+.05,-36.5,'E','b2',2.2,1.05,LOW+.75,lit=True);panel(lambda t:stA(t)-.05,-36.5,'W','b3',2.2,1.05,LOW+.75,lit=True);panel(lambda t:pA(t)-.05,-36.8,'W','map',1.1,1.06,LOW+.75)
# ---------- 남쪽 끝
for a,b in((UJ,W1),(E1,W2),(E2,WE)):
    a_,b_=float(V_(a,TS)) if a is not UJ else float(WW(TS)),float(b(TS));cross('zd_tilew',a_,b_,TS,LOW,CL,'N',.12,(1.2,1.2));cwt(a_,b_,TS,LOW,LOW+2.4);[B.tube('steel',[XP(a_+.05,TS+.5,LOW+h),XP(b_-.05,TS+.5,LOW+h)],.02,8) for h in(.4,.75,1.1)];cwt(a_,b_,TS+.5,LOW,LOW+2.4)
    for x in np.linspace(a_+.05,b_-.05,4):B.tube('steel',[XP(x,TS+.5,LOW),XP(x,TS+.5,LOW+1.1)],.02,8)
# 선로 쪽으로 떨어지지 않게 막는 보이지 않는 벽
for u,tb in((W1,B1-3),(E1,B1-3),(W2,B2-3),(E2,B2-3)):cwu(u,TS,tb,LOW,LOW+2.4)
for f,t in((S1,B1),(S2,B2)):[cwu(lambda q,s=s:f(q)+s*(SW+.12),t-3,t,LOW,LOW+2.4) for s in(-1,1)]
# ---------- 등
for u in np.arange(-10.5,18.6,3.2):
    for t in np.arange(59.4,83.,3.2):
        if t>TJ-.3 and u<UW+.4 or BL[0]-.3<u<BL[1]+.3 and BL[2]-.3<t<BL[3]+.3 or BS[0]-.3<u<BS[1]+.3 and BS[2]-.3<t<BS[3]+.3 or OF[0]-.2<u and OF[2]-.2<t<OF[3]+.2 or abs(u-UG_)<.35 and t<69:continue
        down(u,t,C0,.12,5)
for u in(-9.,-5.8,-2.6,5.6,8.8,12.):down(u,56.,C0,.12,5)
down(-11.1,51.,C0,.12,5)
for t in np.arange(45.,TS,-3.75):
    if not SA-.5<t<SB+.5:
        if t>-46:down(mid,t,CL,.10,2)
        down(lambda q:WE(q)-.7,t,CL,.09,2)
    down(lambda q:WW(q)+.8,t,CL,.09,2)
# ---------- 안내
hang(-3.6,64.6,'d89',2.4,.335,2.08,C0,'NS',k2='west');hang(7.3,60.6,'west',2.9,.405,2.04,C0,'SN',k2='d89');hang(7.3,73.6,'west',2.9,.405,2.04,C0,'SN',k2='cgate');hang(-5.,71.,'west',2.4,.335,2.06,C0,'SN',k2='d89')
hang(-7.6,54.9,'d89',1.8,.25,2.2,C0,'N');hang(9.1,54.9,'n7',1.8,.25,2.2,C0,'N')
for t in(40.,18.,-8.,-54.,-78.):
    for u,k in((lambda q:E1(q)+1.05,'n9'),(lambda q:W2(q)-1.05,'n8'),(lambda q:W1(q)-1.15,'n10'),(lambda q:E2(q)+1.15,'n7')):hang(u,t,k,1.45,.20,CL-.42,CL,'SN')
for t in(30.,-18.,-66.,-92.):
    for u in(lambda q:E1(q)+1.0,lambda q:W2(q)-1.0):hang(u,t,'led',.95,.30,CL-.44,CL,'NS')
for t in(33.,8.,-22.,-60.,-95.):hang(lambda q:E1(q)+1.9,t,'west',1.6,.22,CL-.40,CL,'S')
for t in np.arange(38.,-125.,-14.):                                              # 벽의 광고와 역명판
    k=int(round((38-t)/14));panel(WW,t,'E',('b0','b1','b2','b3')[k%4],2.0,.98,LOW+.95,lit=k%3!=1);panel(WW,t-5.,'E','nameH',1.5,.40,LOW+1.35,lit=True);panel(WW,t-9.5,'E',('a0','a2','a1','a3')[k%4],.72,1.03,LOW+.85)
    if not(-44<t<-30):panel(WE,t,'W',('b2','b0','b3','b1')[k%4],1.7,.83,LOW+1.05,lit=k%3==0)
    if not(-44<t-5.5<-30):panel(WE,t-5.5,'W','nameH',1.5,.40,LOW+1.35,lit=True)
    if not(-44<t-8.6<-30):panel(WE,t-8.6,'W',('a3','a1','a0','a2')[k%4],.62,.89,LOW+.9)
    put('speaker',float(mid(t+3)),t+3,'S',CL) if not SA-1<t+3<SB+1 else None;put('smoke',float(WW(t))+1.6,t+2,'S',CL);put('cctv',float(E1(t))+1.6,t+5,'S',CL)
for t in(45.,-20.,-62.,-100.):put('hydrant',float(WW(t)),t,'E',LOW)
for t in(12.,-52.,-110.):put('exit_sign',float(mid(t)),t,'S',CL)
put('vending_white',float(mid(5.))-.55,5.,'S',LOW);put('vending_red',float(mid(5.))+.55,5.,'S',LOW);put('bins_2',float(mid(6.6)),6.6,'N',LOW)
for t in(22.,-14.):F=fr(mid,t,'E',LOW);[F.box('zd_brown',-1.3,1.3,-.42 if s<0 else .02,-.02 if s<0 else .42,.40,.45,'xXyYzZ',res=.15) for s in(-1,1)];F.box('steel',-1.25,1.25,-.03,.03,0,.75,'xXyYZ');[F.box('steel',x-.03,x+.03,-.38,.38,0,.40,'xXyY') for x in(-1.1,0,1.1)];F.box('steel',-1.3,1.3,-.42,.42,0,1.0,'',collide=True)
put('exit_sign',6.6,66.,'S',C0);put('exit_sign',-4.6,60.,'S',C0);put('smoke',5.,60.,'S',C0);put('speaker',7.4,66.4,'S',C0);put('diffuser',0.,62.5,'S',C0);put('diffuser',6.5,75.,'S',C0);put('smoke',-5.4,74.,'S',C0);put('cctv',12.6,60.4,'S',C0)
# ---------- 점자블록
for p,q in(((7.3,57.9),(7.3,82.6)),((7.3,59.6),(15.2,59.6)),((-5.2,59.6),(7.,59.6)),((-5.2,59.9),(-5.2,84.)),((-11.15,59.6),(-5.5,59.6)),((1.9,65.),(7.,65.)),((1.9,65.),(1.9,67.4)),((14.2,59.9),(14.2,66.3))):tacw(p,q,0.)
for u,t in((7.3,59.6),(-5.2,59.6),(7.3,65.),(1.9,65.),(14.2,59.6)):tac(u-.3,u+.3,t-.3,t+.3,.002)
tac(UJ+.3,RU-.3,R1+.2,R1+.8,0.)
# ---------- 걷는 구역
co=unary_union([rz(UJ,UW,TT,TJ),rz(UW,UE,58.,82.6),rz(UW,BK[0],TT,58.1),rz(BK[1],14.38,TT,58.1),rz(BK[0],14.38,58.,58.1),rz(14.38,UE,TGS-.4,58.1),Polygon([LN.p(u,t) for u,t in((UW,82.5),(17.27,82.5),(17.27,82.9),(-5.,float(tN(-5.))),(UW,float(tN(UW))))])]).buffer(.02,join_style=2).buffer(-.02,join_style=2)
lo=unary_union([rz(UJ,14.38,B1-3,TT+.1),rz(WW,W1,TS+.5,B1),rz(E1,W2,TS+.5,B1),rz(E2,WE,TS+.5,B2)]).buffer(.02,join_style=2).buffer(-.02,join_style=2)
def slot(f,t):
    q=np.linspace(np.pi,0,9);r=SW+.12;return Polygon([LN.p(float(f(TS-2))-SW,TS-2),*[LN.p(float(f(x))-SW,x) for x in np.arange(TS,t-3,5.)],LN.p(float(f(t-3))-SW,t-3),LN.p(float(f(t-3))-r,t-3),*[LN.p(float(f(t))+r*np.cos(a),t+r*np.sin(a)) for a in q],LN.p(float(f(t-3))+r,t-3),LN.p(float(f(t-3))+SW,t-3),*[LN.p(float(f(x))+SW,x) for x in np.arange(TS,t-3,5.)[::-1]],LN.p(float(f(TS-2))+SW,TS-2)])
OUTZ=unary_union([co,lo]).difference(unary_union([slot(S1,B1),slot(S2,B2)])).difference(rz(OF[0],UE+1,OF[2],OF[3])).difference(rz(BK[0],BK[1],BK[2],BK[3]));OUTZ=max(polys(OUTZ),key=lambda g:g.area);OUTZ=Polygon(OUTZ.exterior)
SOLIDZ=[q for q in SOLIDZ if len(q)>3]
co2=max(polys(co),key=lambda g:g.area);RAISEDZ=[(LOW,False,OUTZ),(0.,False,Polygon(co2.exterior))]+RAISEDZ
