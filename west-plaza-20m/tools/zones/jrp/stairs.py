# 아래 통로로 내려가는 계단 다섯. D는 11차에서 만든 JR 서쪽 통로의 15·16번선 계단과 같은 자리로 이어진다
R_,T_,LD,K1,K2=.17,.31,1.40,14,16;YL=13*T_+LD;SYF=YL+15*T_                # 디딤판 30단, 참 1.4m
def prof(y):
    """계단 앞코를 잇는 선의 높이(위 끝 기준)"""
    return -R_*min(y/T_,14) if y<14*T_ else (-R_*14 if y<YL else -R_*(14+min((y-YL)/T_,16)))
JK_=set((os.environ.get('JOINK') or 'D,D2,D3,D4,D5,C5,B').split(',')) if JOIN else set()                   # 아래 통로와 이을 계단: 발치 판과 막음을 뺀다
def stair(k):
    o,d,hw,L,ph,pm=STR[k];F=SF[k];y=0.
    for i in range(1,31):
        F.quad('zp_step',(hw,y,-i*R_),(-2*hw,0,0),(0,0,R_),res=.12,uvm=1.2);dy=LD if i==14 else T_
        if i==30:break
        F.quad('zp_step',(-hw,y,-i*R_),(2*hw,0,0),(0,dy,0),res=.12,uvm=1.2);y+=dy
        F.quad('zp_ymark',(-hw+.03,y-.055,-i*R_+.004),(2*hw-.06,0,0),(0,.05,0),sub=(4,1));F.quad('zp_ymark',(hw-.03,y+.004,-i*R_-.05),(-2*hw+.06,0,0),(0,0,.05),sub=(4,1))
    ye=y+(0 if k in JK_ else .62)
    if ye>y:F.quad('zp_step',(-hw,y,-5.10),(2*hw,0,0),(0,ye-y,0),res=.12,uvm=1.2)
    c=[F.p(q) for q in((-hw,0,0),(hw,0,0),(hw,14*T_,-14*R_),(-hw,14*T_,-14*R_),(hw,YL,-14*R_),(-hw,YL,-14*R_),(hw,min(SYF+T_,ye),-5.10),(-hw,min(SYF+T_,ye),-5.10),(hw,ye,-5.10),(-hw,ye,-5.10))]
    for a,b,e,f in((0,1,2,3),(3,2,4,5),(5,4,6,7),(7,6,8,9)):B.col.append(np.array([[c[a],c[b],c[e]],[c[a],c[e],c[f]]]))
    if k in JK_:q_=[F.p(q) for q in((-hw,ye-.06,-5.105),(hw,ye-.06,-5.105),(hw,ye+.15,-5.105),(-hw,ye+.15,-5.105))];B.col.append(np.array([[q_[0],q_[1],q_[2]],[q_[0],q_[2],q_[3]]]))      # 아래 통로 바닥과 만나는 실금을 충돌면으로 막음
    CZ=-.42;b=[(yy,prof(yy)-.4) for yy in(0,14*T_,YL,SYF,ye)];top=[(ye,CZ),(L,CZ),(L,ph),(0,ph)]
    for s in(-1,1):                                                      # 안쪽 옆벽. 붉은 벽 띠 대신 밝은 벽과 손잡이 두 줄
        G=PR.Fr(B,W2p(F,s*hw,0),-s*F.ex[:2],Z0);sg=1 if G.ex[:2]@F.ey[:2]>0 else -1;wpoly(G,'zp_wall' if k=='D' else 'zp_white',Polygon([(sg*a,z) for a,z in b+top]).buffer(0),0,3.2,.12)
        for h in(.62,.86):
            p=[(sg*yy,-.07,prof(yy)+h) for yy in(.15,14*T_,YL,SYF)]+[(sg*(SYF+.45),-.07,prof(SYF+.45)+h)];G.tube('zp_steel',p,.019,8)
            for a,c_ in zip(p,p[1:]):
                for t in(.2,.8):q=np.array(a)*(1-t)+np.array(c_)*t;G.tube('zp_steel',[(q[0],0,q[2]-.05),(q[0],-.07,q[2]-.05),(q[0],-.07,q[2])],.008,6)
        ccl([W2p(F,s*hw,a) for a in(0,L)],Z0-5.3,Z0+ph);ccl([W2p(F,s*hw,a) for a in(L,ye)],Z0-5.3,Z0+CZ)
        if ph<2:                                                         # 난간벽: 바깥면과 스테인리스 덮개
            x0,x1=(hw,hw+WT) if s>0 else(-hw-WT,-hw);F.box(pm,x0,x1,0,L+WT,0,ph,'xXyY'.replace('x' if s>0 else 'X',''),res=.12,uvm=1.4);F.box('zp_steel',x0-.03,x1+.03,-.03,L+WT,ph,ph+.05,'xXyYZz');F.tube('zp_steel',[((x0+x1)/2,-.02,ph+.10),((x0+x1)/2,L+WT,ph+.10)],.035,10)
        block(F,*((hw,hw+WT) if s>0 else(-hw-WT,-hw)),0,L+WT,ph)
    if ph<2:F.box(pm,-hw,hw,L,L+WT,CZ,ph,'yY',res=.12,uvm=1.4);F.box('zp_steel',-hw,hw,L-.03,L+WT+.03,ph,ph+.05,'yYZz')
    else:F.quad(pm,(-hw,L,CZ),(2*hw,0,0),(0,0,ph-CZ),res=.12)
    block(F,-hw,hw,L,L+WT,ph);SOLIDZ.pop();ccl([W2p(F,-hw,L),W2p(F,hw,L)],Z0+CZ,Z0+ph)
    F.quad('zp_white',(-hw,ye,CZ),(2*hw,0,0),(0,L-ye,0),res=.2) if ye>L+.02 else None                   # 낮은 천장
    if ye>L:
        for u in(L+.4,(L+ye)/2,ye-.45):
            for x in(-hw*.5,hw*.5):F.box('zp_white',x-.6,x+.6,u-.07,u+.07,CZ-.06,CZ,'xXyYz');F.tube('tube',[(x-.55,u,CZ-.08),(x+.55,u,CZ-.08)],.018,8);c=F.p((x,u,CZ-.10));lamp(*c,3)
    if k not in JK_:                                             # 아래 끝의 임시 막음
        F.box('zp_shut',-hw,hw,ye,ye+.05,-5.10,CZ,'y',res=.12,uvm=1.);ccl([W2p(F,-hw,ye),W2p(F,hw,ye)],Z0-5.2,Z0+CZ);pic(F,'noti',0,ye-.01,-4.35,1.3,1.3)
    for i,a in enumerate(np.arange(1.2,min(L,ye)-1.2,2.2)):              # 벽 광고
        s=1 if i%2 else -1;G=PR.Fr(B,W2p(F,s*hw,a),-s*F.ex[:2],Z0);z=prof(a)+1.25
        if z+.75<ph-.05 and ph<2:G.box('zp_steel',-.58,.58,-.025,0,z-.03,z+.72,'xXyzZ');pic(G,f'ad{(i*3+len(k)+ord(k[0]))%8}',0,-.03,z,1.1,.69)
    G=PR.Fr(B,W2p(F,0,0),-F.ey[:2],Z0)                                   # 위 끝의 점자 블록
    p=sq(F,-hw,hw,-.62,-.30);(F2 if k[-1]=='2' else F3 if k[-1]=='3' else F4 if k[-1]=='4' else F5 if k[-1]=='5' else FL).put('zp_tac',p,.3,'xy',.003)
for k in STR:stair(k)
for k in JK_&set(STR):                                                    # 아래 통로에서 넘어오는 빛: 발치 앞의 보이지 않는 등(옆 구역은 따로 굽기 때문. 밝기는 추정)
    for x in(-STR[k][2]*.45,STR[k][2]*.45):
        for a,h in((.5,2.3),(1.6,2.4),(-2.,3.3)):lamp(*SF[k].p((x,SYF+T_+a,-5.10+h)),3)
RAISEDZ=[(Z0,False,strip(WE,EE,PY0,PY1)),(Z0,False,strip(WE2,EE2,PY2,PY3)),(Z0,False,strip(WE3,EE3,PY4,PY5)),(Z0,False,strip(WE4,EE4,PY6,PY7)),(Z0,False,strip(WE5,EE5,PY8,PY9))]+[(Z0,True,HOLE[k]) for k in STR]
# 남쪽 출구로 오르는 계단의 바깥면과 임시 막음
def side(a,b):d=(b-a)/np.hypot(*(b-a));return PR.Fr(B,(a+b)/2,(d[1],-d[0]),Z0),float(np.hypot(*(b-a)))
def southbox(SB,wm='zp_wall',south=False):
    c=[np.array(p) for p in SB.exterior.coords[:-1]];E0,E1,T1,T0=c
    for a,b in((E0,T0),(T1,E1)):F,L=side(a,b);wpoly(F,wm,box(-L/2,0,L/2,6.4),0,3.2,.14);F.box('zp_dark',-L/2,L/2,-.02,0,0,.12,'yZ')
    F,L=side(E1,E0);wpoly(F,wm,box(-L/2,3.2,L/2,6.3),0,3.2,.14)       # 계단 입구 위
    if not JOIN:F.box('zp_shut',-L/2,L/2,.0,.03,0,3.2,'y',res=.12);ccl([E0,E1],Z0,Z0+3.3);pic(F,'noti',-.0,-.01,.9,1.4,1.4)
    if south:F,L=side(T0,T1);wpoly(F,wm,box(-L/2,0,L/2,6.2),0,3.2,.14)          # 남쪽 끝 막음(승강장이 더 남쪽까지 이어짐)
    ccl([E1,T1,T0,E0],Z0,Z0+6);SOLIDZ.append(np.array(c) if not JOIN else np.concatenate([[a_+(b_-a_)*i/20 for i in range(20)] for a_,b_ in zip(c,np.roll(np.array(c),-1,0))]))      # 트인 입구가 밀어 보기 검사에 걸리지 않게 잘게 나눔
for _b in(SB,SB2,SB3,SB4):southbox(_b,south=bool(SOUTH))
southbox(SB5,'zp_white',True)
json.dump({k:dict(o=[float(q) for q in v[0]],d=[float(q) for q in v[1]/np.hypot(*v[1])],hw=v[2],L=float(YL+15*T_+.25)) for k,v in STR.items()},open(os.environ.get('WORK','/tmp/w')+'/stairs.json','w'))
