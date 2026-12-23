# 중앙 통로로 내려가는 계단. 디딤판 30단과 참은 다른 승강장 계단과 같다(추정). 발치는 z 0
F=SF;hw=HW;y=0.;CZ=-.42;CH=2.75
def prof(y):return -R_*min(y/T_,14) if y<14*T_ else (-R_*14 if y<YL else -R_*(14+min((y-YL)/T_,16)))
for i in range(1,31):
    F.quad('zv_step',(hw,y,-i*R_),(-2*hw,0,0),(0,0,R_),res=.12,uvm=1.2);dy=LD if i==14 else T_
    if i==30:break
    F.quad('zv_step',(-hw,y,-i*R_),(2*hw,0,0),(0,dy,0),res=.12,uvm=1.2);y+=dy
    F.quad('zv_ymark',(-hw+.03,y-.055,-i*R_+.004),(2*hw-.06,0,0),(0,.05,0),sub=(4,1));F.quad('zv_ymark',(hw-.03,y+.004,-i*R_-.05),(-2*hw+.06,0,0),(0,0,.05),sub=(4,1))
ye=y+(0 if JOIN else .62)
if ye>y:F.quad('zv_step',(-hw,y,-5.10),(2*hw,0,0),(0,ye-y,0),res=.12,uvm=1.2)
c=[F.p(q) for q in((-hw,0,0),(hw,0,0),(hw,14*T_,-14*R_),(-hw,14*T_,-14*R_),(hw,YL,-14*R_),(-hw,YL,-14*R_),(hw,min(SYF+T_,ye),-5.10),(-hw,min(SYF+T_,ye),-5.10),(hw,ye,-5.10),(-hw,ye,-5.10))]
for a,b,e,f in((0,1,2,3),(3,2,4,5),(5,4,6,7),(7,6,8,9)):B.col.append(np.array([[c[a],c[b],c[e]],[c[a],c[e],c[f]]]))
if JOIN:q_=[F.p(q) for q in((-hw,ye-.06,-5.105),(hw,ye-.06,-5.105),(hw,ye+.15,-5.105),(-hw,ye+.15,-5.105))];B.col.append(np.array([[q_[0],q_[1],q_[2]],[q_[0],q_[2],q_[3]]]))      # 아래 통로 바닥과 만나는 실금을 충돌면으로 막음
top=[(0,CH),(14*T_,CH-14*R_),(YL,CH-14*R_),(SL,CZ),(ye,CZ)]             # 비스듬한 천장(사진)
for s in(-1,1):
    G=PR.Fr(B,W2p(F,s*hw,0),-s*F.ex[:2],Z0);sg=1 if G.ex[:2]@F.ey[:2]>0 else -1;wpoly(G,'zv_white',Polygon([(sg*a,z) for a,z in [(yy,prof(yy)-.4) for yy in(0,14*T_,YL,SYF,ye)]+top[::-1]]).buffer(0),0,3.2,.12)
    for h in(.62,.86):
        p=[(sg*yy,-.07,prof(yy)+h) for yy in(.15,14*T_,YL,SYF)]+[(sg*(SYF+.45),-.07,prof(SYF+.45)+h)];G.tube('zv_steel',p,.019,8)
        for a,c_ in zip(p,p[1:]):
            for t in(.2,.8):q=np.array(a)*(1-t)+np.array(c_)*t;G.tube('zv_steel',[(q[0],0,q[2]-.05),(q[0],-.07,q[2]-.05),(q[0],-.07,q[2])],.008,6)
    ccl([W2p(F,s*hw,a) for a in(0,SL)],Z0-5.3,Z0+3.3);ccl([W2p(F,s*hw,a) for a in(SL,ye)],Z0-5.3,Z0+CZ)
    x0,x1=(hw,hw+WT) if s>0 else(-hw-WT,-hw);F.box('zv_wall',x0,x1,0,SL+WT,0,3.3,'yYX' if s>0 else 'yYx',res=.12,uvm=3.2);F.quad('zv_steel',(x0,-.004,0),(WT,0,0),(0,0,3.3));block(F,x0,x1,0,SL+WT,3.3)
for a,b in zip(top,top[1:]):F.quad('zv_white',(-hw,b[0],b[1]),(2*hw,0,0),(0,a[0]-b[0],a[1]-b[1]),res=.14)
F.quad('zv_white',(-hw,0,CH),(2*hw,0,0),(0,0,3.3-CH),res=.12);F.quad('zv_dark',(-hw-WT,0,3.3),(2*hw+2*WT,0,0),(0,SL+WT,0));F.box('zv_wall',-hw,hw,SL,SL+WT,0,3.3,'Y',res=.14,uvm=3.2)
ccl([W2p(F,-hw,SL),W2p(F,hw,SL)],Z0+CZ,Z0+3.3)
# 울타리 뒤로는 들어갈 수 없다(걷기 검사에서 뺀다)
for s,e in((-1,WE),(1,EE)):SOLIDZ.append(np.array([W2p(F,s*(hw+WT),.3),W2p(F,s*(hw+WT),12.5),(float(e(PY1)),PY1),(float(e(98.)),98.),(float(e(W2p(F,s*(hw+WT),.25)[1])),W2p(F,s*(hw+WT),.25)[1])]))
SOLIDZ.append(np.array([W2p(F,-hw-WT,SL+WT-.02),W2p(F,hw+WT,SL+WT-.02),W2p(F,hw+WT,12.5),W2p(F,-hw-WT,12.5)]))      # 계단 벽 뒤의 닫힌 바닥
for yy,z in((1.5,CH-1.5/T_*R_),(3.6,CH-3.6/T_*R_),(YL+.6,CH-14*R_-.6/T_*R_*.98),(8.2,CZ),(9.9,CZ)):
    for x in(-1.6,0.,1.6):F.box('zv_white',x-.07,x+.07,yy-.6,yy+.6,z-.14,z-.09,'xXyYzZ') if 0 else None;F.tube('tube',[(x-.5,yy,z-.09),(x+.5,yy,z-.09)],.018,8);F.box('zv_white',x-.55,x+.55,yy-.06,yy+.06,z-.07,z-.03,'xXyYz');lamp(*F.p((x,yy,z-.12)),3)
if not JOIN:F.box('zv_shut',-hw,hw,ye,ye+.05,-5.10,CZ,'y',res=.12,uvm=1.);ccl([W2p(F,-hw,ye),W2p(F,hw,ye)],Z0-5.2,Z0+CZ);pic(F,'noti',0,ye-.01,-4.35,1.3,1.3)
for a in(1.9,4.7):
    for s in(-1,1):G=PR.Fr(B,W2p(F,s*hw,a),-s*F.ex[:2],Z0);z=prof(a)+1.2;G.box('zv_steel',-.58,.58,-.025,0,z-.03,z+.72,'xXyzZ');pic(G,f'ad{int(a)+(s>0)*3}',0,-.03,z,1.1,.69)
F1.put('zv_tac',sq(F,-hw,hw,-.62,-.30),.3,'xy',.004)
F.box('zv_dark',-2.45,2.45,-.10,0,2.72,3.24,'xXyzZ');pic(F,'exits',0,-.105,2.75,4.8,.44,'zv_lit');json.dump(dict(D=dict(o=[float(q) for q in SO],d=[float(q) for q in SD],hw=HW,L=float(YL+15*T_+.25))),open(os.environ.get('WORK','/tmp/w')+'/stairs.json','w'))

for s in(-1,1):
    for h in(.62,.86):p=[(s*.03,yy,prof(yy)+h) for yy in(.15,14*T_,YL,SYF-.1)];F.tube('zv_steel',p,.019,8) if s>0 else None
for yy in(.2,1.6,3.0,4.3,5.4,6.8,8.2,9.6):F.tube('zv_steel',[(.03,yy,prof(yy)-.1),(.03,yy,prof(yy)+.86)],.018,8)
ccl([W2p(F,.03,a) for a in(.15,SYF-.3)],Z0-5.1,Z0+.9)
