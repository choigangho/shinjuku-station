# 북쪽 끝에서 지하 1층 연결 통로(z_jr56link)로 내려가는 계단. 자리는 국교성 실내지도 지하 1층의 계단 칸(확인), 단 수와 참·난간·지붕의 모양은 7~16번선 계단을 따른 추정
R6,T6,LD6,L6,CZ6=.17,.31,1.40,7.4,-.42;YL6=13*T6+LD6;Y6=YL6+15*T6;hw,WS6=1.50,.15        # 단 높이, 단 너비, 참, 뚫린 길이, 그 뒤의 낮은 천장
F=SF6;dirt=lambda y:-R6*min(y/T6,14) if y<14*T6 else(-R6*14 if y<YL6 else -R6*(14+min((y-YL6)/T6,16)));y=0.
for i in range(1,31):                                                    # 30단, 14단 뒤에 참
    F.quad('zp_step',(hw,y,-i*R6),(-2*hw,0,0),(0,0,R6),res=.12,uvm=1.2);dy=LD6 if i==14 else T6
    if i==30:break
    F.quad('zp_step',(-hw,y,-i*R6),(2*hw,0,0),(0,dy,0),res=.12,uvm=1.2);y+=dy
    F.quad('zp_ymark',(-hw+.03,y-.055,-i*R6+.004),(2*hw-.06,0,0),(0,.05,0),sub=(4,1));F.quad('zp_ymark',(hw-.03,y+.004,-i*R6-.05),(-2*hw+.06,0,0),(0,0,.05),sub=(4,1))
c=[F.p(q) for q in((-hw,0,0),(hw,0,0),(hw,14*T6,-14*R6),(-hw,14*T6,-14*R6),(hw,YL6,-14*R6),(-hw,YL6,-14*R6),(hw,Y6,-5.10),(-hw,Y6,-5.10),(hw,Y6+.15,-5.105),(-hw,Y6+.15,-5.105))]
for a,b,e,f in((0,1,2,3),(3,2,4,5),(5,4,6,7),(7,6,8,9)):B.col.append(np.array([[c[a],c[b],c[e]],[c[a],c[e],c[f]]]))
bt=[(q,dirt(q)-.4) for q in(0,14*T6,YL6,Y6)];ph,zb=1.10,ZB-Z0-.02
for s in(-1,1):
    G=PR.Fr(B,W2p(F,s*hw,0),-s*F.ex[:2],Z0);sg=1 if G.ex[:2]@F.ey[:2]>0 else -1;wpoly(G,'zq_white',Polygon([(sg*a,z) for a,z in bt+[(Y6,CZ6),(L6,CZ6),(L6,ph),(0,ph)]]).buffer(0),0,3.2,.12)
    for h in(.62,.86):
        p=[(sg*q,-.07,dirt(q)+h) for q in(.15,14*T6,YL6,Y6)]+[(sg*(Y6+.45),-.07,-5.1+h)];G.tube('zq_steel',p,.019,8)
        for a,e in zip(p,p[1:]):
            for t in(.2,.8):q=np.array(a)*(1-t)+np.array(e)*t;G.tube('zq_steel',[(q[0],0,q[2]-.05),(q[0],-.07,q[2]-.05),(q[0],-.07,q[2])],.008,6)
    ccl([W2p(F,s*hw,a) for a in(0,L6)],Z0-5.3,Z0+1.3);ccl([W2p(F,s*hw,a) for a in(L6,Y6)],Z0-5.3,Z0+CZ6)
    x0,x1=(hw,hw+WS6) if s>0 else(-hw-WS6,-hw);xo='X' if s>0 else 'x'         # 난간벽의 바깥쪽: 승강장 위와, 승강장이 끝난 뒤에는 자갈까지
    F.box('zq_white',x0,x1,0,L6+WS6,0,ph,xo+'y',res=.12,uvm=1.4);F.box('zq_conc',x0,x1,2.5,L6+WS6,zb,0,xo,res=.2,uvm=1.6);F.box('zq_conc',x0,x1,L6+WS6,Y6+WS6,zb,CZ6+.15,xo,res=.2,uvm=1.6)
    F.box('zq_steel',x0-.03,x1+.03,-.03,L6+WS6,ph,ph+.05,'xXyYZz');block(F,x0,x1,0,L6+WS6,1.3)
F.box('zq_white',-hw,hw,L6,L6+WS6,CZ6,ph,'yY',res=.12,uvm=1.4);F.box('zq_steel',-hw-WS6,hw+WS6,L6-.03,L6+WS6+.03,ph,ph+.05,'yYxXZz');block(F,-hw-WS6,hw+WS6,L6,L6+WS6,1.3)
F.quad('zq_white',(-hw,Y6,CZ6),(2*hw,0,0),(0,L6-Y6,0),res=.12);F.box('zq_conc',-hw-WS6,hw+WS6,L6+WS6,Y6+WS6,CZ6,CZ6+.15,'Z',res=.2,uvm=1.6);F.box('zq_conc',-hw-WS6,hw+WS6,Y6,Y6+WS6,zb,CZ6+.15,'Y',res=.2,uvm=1.6)      # 낮은 천장과 지붕, 북쪽 바깥면
for u in(L6+.5,Y6-.5):F.box('zq_white',-.75,.75,u-.07,u+.07,CZ6-.06,CZ6,'xXyYz');F.tube('tube',[(-.7,u,CZ6-.08),(.7,u,CZ6-.08)],.018,8);lamp(*F.p((0,u,CZ6-.12)),3)
for x in(-.7,.7):[lamp(*F.p((x,Y6+a,-5.10+h)),3) for a,h in((.6,2.3),(1.8,2.6))]                                    # 아래 통로에서 넘어오는 빛(추정)
for i,a in enumerate((1.6,3.9)):
    for s in(-1,1):G=PR.Fr(B,W2p(F,s*hw,a+(.5 if s>0 else 0)),-s*F.ex[:2],Z0);z=dirt(a)+1.25;pic(G,f'ad{(i*2+(s>0))%6+1}',0,-.006,z,1.1,.69) if z+.72<ph else None
F1.put('zq_tac',sq(F,-hw,hw,-.62,-.30),.3,'xy',.003);hang('o56',None,*W2p(F,0,-1.4),2.6,.244,2.85,d=F.ey[:2]) if 0 else None
RAISEDZ.append((Z0,True,HOLE6))
