# 7·8번선 승강장에만 있는 것: 안내판, 매점, 특급권 방, 엘리베이터, 사무실, 양 끝. 자리는 사진 각도로 계산
PF5=(WE5,EE5)
def hang5(*a,**k):hang(*a,**{**k,'PE':PF5})
for q,o_ in COLY5:coldress(WE5,EE5,q,o_,'hira2',2)
for y in(55.6,95.,134.,162.):
    c=float(M5(y));d=DR(y);o_=2.9 if y<150 else 1.7;hang5('n8','n8',c-o_,y,2.05,.47,2.82,.14);hang5('n7','n7',c+o_,y,2.05,.47,2.82,.14);hang5('clock','clock',c,y+.8,.52,.52,2.90,.12)
for y in(66.,97.5,137.,170.):d=DR(y);hang5('sta4','sta3',float(M5(y)),y,1.9,.463,2.8,.12,d=(-d[1],d[0]))
for y in(68.6,107.4,139.5):hang5('o78','o78',float(M5(y)),y,4.0,.35,2.9)
for y in(53.5,76.,90.,112.,128.,145.,165.):
    for e,s,k in((WE5,1,'b8'),(EE5,-1,'b7')):x=float(e(y))+s*1.9;hang5(k,k,x,y,1.7,.196,2.62,.09)
for y in(94.,132.5):hang5('ex_s','ex_n',float(M5(y)),y,4.2,.34,2.9)
hang5('up','ex_n',float(M5(53.2)),53.2,3.8,.42,2.95)
for k,ks,kn in(('D5','dn','ex_s'),('N5','dn','ex_s'),('C5','ex_n','dn')):F=SF[k];c=W2p(F,0,-.9);hang5(kn,ks,c[0],c[1],3.2,.29,2.95,.10,d=F.ey[:2] if F.ey[1]>0 else -F.ey[:2])
def room5(y0,y1,a,b):
    ym=(y0+y1)/2;g=(float(M5(ym+1))-float(M5(ym-1)))/2;d=np.array([g,1.])/np.hypot(g,1);F=PR.Fr(B,(float(M5(ym)),ym),-d,Z0);return PR.Fr(B,F.p(((a+b)/2,-(y1-y0)/2,0))[:2],-d,Z0),(b-a)/2,y1-y0
def seams5(G,h,z,st=1.2):[G.quad('zp_steel',(x,-.003,0),(.012,0,0),(0,0,z)) for x in np.arange(-h+st,h-.2,st)]
# 남쪽 계단 벽: 흰 판, 광고, 알림
for a,b in((SB5.exterior.coords[0],SB5.exterior.coords[3]),(SB5.exterior.coords[2],SB5.exterior.coords[1])):
    a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));n_=np.array([d[1],-d[0]]);G=PR.Fr(B,(a+b)/2,n_,Z0);n_=n_ if (G.p((0,-1,0))-G.p((0,0,0)))[:2]@((a+b)/2-np.array(SB5.centroid.coords[0]))>0 else -n_;G=PR.Fr(B,(a+b)/2,n_,Z0);seams5(G,6.6,3.5,1.65)
    for x,k,w_,h_ in((-4.9,'ad2',2.4,1.49),(-1.9,'ad6',2.,1.24),(3.4,'ad0',2.4,1.49)):pic(G,k,x,-.02,.85,w_,h_);[G.box('zp_steel',*q,'xXyzZ') for q in((x-w_/2-.05,x+w_/2+.05,-.018,0,.80,.85),(x-w_/2-.05,x+w_/2+.05,-.018,0,.85+h_,.90+h_))]
    pic(G,'nosm',.6,-.01,1.25,.40,.50);pic(G,'hira2',5.9,-.01,.8,.25,1.17);pic(G,'hazard',1.6,-.01,2.2,.5,.6)
# 매점(지어낸 이름)
F,w,D_=room5(59.8,63.4,-1.5,2.1);block(F,-w,w,0,D_,2.6);F.box('zp_pink',-w,w,0,D_,0,2.16,'xXyY',res=.12);F.box('zp_white',-w-.06,w+.06,-.06,D_+.06,2.16,2.52,'xXyYzZ',res=.12)
for i,(G,h) in enumerate(faces(F,w,D_)):
    pic(G,'kiosk3',0,-.066,2.18,1.6,.32,'zp_lit')
    if i!=1:G.box('zp_shut',-h+.2,h-.2,-.03,0,.06,2.12,'xXyzZ',res=.12);[G.quad('zp_steel',(-h+.2,-.034,z),(2*h-.4,0,0),(0,0,.012)) for z in np.arange(.15,2.1,.09)]
    else:pic(G,'ad2',-.9,-.006,.7,1.5,.93);G.quad('zp_steel',(.55,-.003,0),(.02,0,0),(0,0,2.1))
# 계단 난간: 굵은 스테인리스 관과 큰 그림
for k in('D5','C5','N5'):
    F=SF[k];hw=STR[k][2];L=STR[k][3];z=1.14
    F.tube('zp_steel',[(-hw-WT/2,-.02,z),(-hw-WT/2,L+WT/2,z)],.11,14);F.tube('zp_steel',[(hw+WT/2,-.02,z),(hw+WT/2,L+WT/2,z)],.11,14);F.tube('zp_steel',[(-hw-WT/2,L+WT/2,z),(hw+WT/2,L+WT/2,z)],.11,14)
    for s in(-1,1):
        G=PR.Fr(B,W2p(F,s*(hw+WT),L/2),s*F.ex[:2],Z0);n=int((L-.6)/1.5)
        for i in range(n):pic(G,('bus' if k=='D5' and i in(1,4) else f'ad{(i*3+len(k)+(s>0)*2+ord(k[0]))%8}'),-L/2+.3+(i+.5)*(L-.6)/n,-.006,.10 if not(k=='D5' and i in(1,4)) else .35,1.36,.844 if not(k=='D5' and i in(1,4)) else .218)
# 특급권 방: 남쪽 계단 북쪽 끝
F,w,D_=room5(84.12,90.4,-2.0,2.0);F.box('zp_white',-w,w,0,D_,0,2.45,'xXyY',res=.12);block(F,-w,w,0,D_,3.4);q=SOLIDZ.pop();SOLIDZ.append(np.concatenate([[a+(b-a)*i/n_ for i in range(n_)] for a,b in zip(q,np.roll(q,-1,0)) for n_ in(8 if np.hypot(*(b-a))<5 else 7,)]))      # 남쪽 면 앞이 계단이라 밀어 보기 검사에서 뺀다
S_=faces(F,w,D_)
for G,h in S_:
    seams5(G,h,2.45);[G.box('zp_white',-h,h,-.01,.05,z,z+.06,'yYzZ') for z in np.arange(2.5,3.46,.10)]
F.box('zp_tarp',-w+.06,w-.06,.06,D_-.06,2.45,3.49,'xXyY');G,h=S_[0];pic(G,'ticket',-.7,-.012,2.50,1.7,.378,'zp_lit');G.box('zp_steel',-1.35,1.35,-.04,0,1.12,2.32,'xXyzZ');pic(G,'ad1',0,-.045,1.17,1.76,1.10,'zp_lit')
G,h=S_[1];pic(G,'ticket',0,-.012,2.50,1.7,.378,'zp_lit')
for x in(-1.15,0.,1.15):G.box('zp_slate',x-.42,x+.42,-.10,0,.0,1.85,'xXyZ',res=.12);G.quad('zp_blue',(x-.30,-.104,1.05),(.60,0,0),(0,0,.45));G.box('zp_steel',x-.30,x+.30,-.16,-.10,.92,.98,'xXyzZ')
G,h=S_[2];[G.quad('zp_steel',(x,-.004,0),(.02,0,0),(0,0,2.1)) for x in(-.5,.45)];pic(G,'nosm',1.6,-.006,1.2,.36,.45)
# 엘리베이터: 유리 상자
F,w,D_=room5(101.9,105.4,-2.1,.45);block(F,-w,w,0,D_,3.4);F.box('zp_conc',-w-.05,w+.05,-.05,D_+.05,0,.16,'xXyYZ',res=.12)
for x in(-w,w):[F.box('zp_steel',x-.05,x+.05,y-.05,y+.05,.16,4.4,'xXyY') for y in(0,D_/2,D_)]
for z in(1.15,2.35,3.45):F.box('zp_steel',-w,w,-.03,.03,z,z+.07,'yYzZ');F.box('zp_steel',-w,w,D_-.03,D_+.03,z,z+.07,'yYzZ');[F.box('zp_steel',x-.03,x+.03,0,D_,z,z+.07,'xXzZ') for x in(-w,w)]
for G,h in faces(F,w,D_):G.quad('kglasst',(-h,0,.16),(2*h,0,0),(0,0,4.2));G.quad('kglasst',(h,.01,.16),(-2*h,0,0),(0,0,4.2))
F.box('zp_white',-w+.35,w-.35,.45,D_-.35,.02,2.42,'xXyY',res=.14);F.box('zp_steel',-.62,.62,-.07,-.0,0,2.28,'xXyZ',res=.12);F.quad('zp_dark',(-.006,-.075,.05),(.012,0,0),(0,0,2.1));[F.quad('zp_glow',(x-.1,-.076,.9),(.2,0,0),(0,0,.95)) for x in(-.32,.32)] if 0 else [F.quad('zp_dark',(x-.12,-.076,.85),(.24,0,0),(0,0,1.05)) for x in(-.32,.32)];pic(F,'lift',0,-.08,2.42,1.7,.227,'zp_lit')
F.box('zp_slate',.78,.96,-.08,-.03,.9,1.35,'xXyzZ')
# 사무실: 흰 벽, 동쪽의 낮은 창
F,w,D_=room5(109.,122.4,-1.9,1.45);F.box('zp_white',-w,w,0,D_,0,2.95,'xXyY',res=.13);F.box('zp_steel',-w-.03,w+.03,-.03,D_+.03,2.95,3.02,'xXyYzZ');F.quad('zp_dark',(-w,0,3.02),(2*w,0,0),(0,D_,0));block(F,-w,w,0,D_,3.)
S_=faces(F,w,D_)
for i,(G,h) in enumerate(S_):
    seams5(G,h,2.95,1.25)
    if i>1:
        s=1 if G.ex[1]>0 else -1
        for y in(-3.4,2.6):G.box('zp_steel',s*y-1.25,s*y+1.25,-.03,0,1.75,2.15,'xXyzZ');[G.quad('zp_dark',(s*y+x,-.034,1.80),(1.12,0,0),(0,0,.30)) for x in(-1.19,.07)]
        G.box('zp_blue',s*-5.2-.45,s*-5.2+.45,-.02,0,0,2.05,'xXyZ',res=.12);pic(G,'yel',s*4.5,-.006,1.05,.25,1.17);pic(G,'ad6',s*-.4,-.006,1.0,1.3,.81)
pic(S_[0][0],'timet',0,-.006,1.0,1.5,1.0)
# 북쪽 계단 뒤의 상자
F,w,D_=room5(153.72,156.3,-1.45,2.05);F.box('zp_white',-w,w,0,D_,0,2.7,'xXyYZ',res=.13);block(F,-w,w,0,D_,3.);q=SOLIDZ.pop();SOLIDZ.append(np.concatenate([[a+(b-a)*i/n_ for i in range(n_)] for a,b in zip(q,np.roll(q,-1,0)) for n_ in(8 if np.hypot(*(b-a))<5 else 7,)]))
S_=faces(F,w,D_);[seams5(G,h,2.7,.9) for G,h in S_];G,h=S_[1];pic(G,'noti',.6,-.006,1.0,.8,.8);pic(G,'nosm',-.6,-.006,1.3,.4,.5);pic(S_[0][0],'ad5',0,-.006,1.2,2.1,1.30)
# 양 끝
if not SOUTH:fence([(float(WE5(PY8)),PY8),(float(EE5(PY8)),PY8)]);F=PR.Fr(B,(float(M5(PY8)),PY8+.03),(0,1),Z0);pic(F,'danger',0,-.03,.45,.8,.47)
fence([(float(WE5(PY9)),PY9),(float(EE5(PY9)),PY9)]);F=PR.Fr(B,(float(M5(PY9)),PY9-.03),(0,-1),Z0);pic(F,'danger',0,-.03,.45,.8,.47)
# 의자, 시각표, 자판기
def bench5(y,x0=0.):
    global M15
    m=M15;M15=sh(M5,x0);bench(y);M15=m
for y in(69.6,99.,136.,171.5):bench5(y) if y!=69.6 else None
_m=M15;M15=M5;ttable(65.2);ttable(164.);M15=_m
furn('bins_3',float(M5(91.3)),91.6,0,1,1.3,.6) if 0 else None;furn('vending_white',float(M5(107.9))-.9,108.35,0,-1,1.2,.85);furn('vending_red',float(M5(107.9))+.45,108.35,0,-1,1.2,.85);furn('bins_3',float(M5(157.))+.3,157.0,0,1,1.3,.6)
# 바닥 표시: 줄 서는 자리와 계단 앞 점자 블록
for y in np.arange(54.,182.,5.):
    for m,e,s in(('A',WE5,1),('C',EE5,-1)):
        for q in(-.55,.55):
            P=Polygon([(float(e(y+q))+s*a,y+q+b) for a,b in((1.55,0),(2.1,0),(2.1,.05),(1.55,.05))]).buffer(0).difference(ALLH5.buffer(.2))
            if P.area>.02:F5.put('zp_red',P,1.,'xy',.003)
for k in('D5','C5','N5'):
    F=SF[k];hw=STR[k][2]
    for e in(WE5,EE5):
        c=W2p(F,0,-.46);n=1 if e is WE5 else -1;x=float(e(c[1]));P=box(min(c[0]-n*hw,x+n*1.42),c[1]-.15,max(c[0]-n*hw,x+n*1.42),c[1]+.15).difference(ALLH5).difference(sq(F,-hw,hw,-.62,-.30));F5.put('zp_tac',P,.3,'xy',.003)
