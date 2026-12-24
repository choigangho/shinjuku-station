"""북쪽 길에 더 필요한 것: 자전거, 배달 스쿠터, 신호등 머리, 표지, 말뚝, 은행나무, 생울타리, 가게 앞, 물통. 새 그림 없음. 글과 숫자는 지어낸 것."""
from pv import *
from alley1 import tub,lid as lid0,drum
from street1 import lamph,lpost
def lid(p,m,R,z=0,kind=0):
    """안쪽도 보이는 뚜껑"""
    lid0(p,m,R,z,kind);p.lathe(m,[(0,z+.036),(R*.45,z+.032),(R*.86,z+.018),(R*.90,z+.004),(R+.004,z+.002),(R+.006,z-.022)],24)
# ================= 자전거(가벼운 판, 2천 안팎). +x가 앞
def wheel2(p,x,y,z,R,sp=8,rim='alu',flat=0):
    p.torus('rub',(x,y,z),R-.018,.018,'y',22,5);p.torus(rim,(x,y,z),R-.043,.009,'y',22,3)
    for i in range(sp):a=TAU*i/sp;b=a+.5*(1 if i%2 else -1);p.tube('alu',[(x+.02*np.cos(b),y+(.02 if i%2 else -.02),z+.02*np.sin(b)),(x+(R-.045)*np.cos(a),y,z+(R-.045)*np.sin(a))],.0017,3,False)
    p.rod('alu',(x,y-.05,z),(x,y+.05,z),.014,6)
def bk(p,m,R=.335,fold=0,batt=0,bas=1,low=1,sad='v_blk',steer=0,rackc=0,bent=0):
    xr,xf=(-.55,.55) if not fold else(-.50,.50);bb=V3(-.10,0,.28);st=V3(-.27,0,.70 if not fold else .52);hd=V3(xf-.20,0,.80 if not fold else .62);h0=V3(xf-.13,0,R*2-.03 if not fold else .46)
    wheel2(p,xr,0,R,R,8 if not fold else 6)
    if low:p.pipe(m,[h0,(.18,0,.40 if not fold else .36),bb],.022,.10,7);p.rod(m,(.10,0,.40 if not fold else .36),st-V3(-.02,0,.16),.013,6)
    else:p.rod(m,h0,bb,.019,7);p.rod(m,st-V3(0,0,.05),hd-V3(0,0,.03),.016,7)
    p.rod(m,bb,st,.016,7);p.rod(m,h0,hd,.020,7)
    for s in(-1,1):p.rod(m,(xr,s*.05,R),bb+V3(0,s*.02,0),.008,5);p.rod(m,(xr,s*.05,R),st+V3(0,s*.012,-.06),.007,5)
    p.rod('chrome',st,st+V3(-.05,0,.17 if not fold else .30),.012,6);q=st+V3(-.06,0,.18 if not fold else .31)
    p.loft(sad,[np.c_[q[0]+np.array([-.13,-.10,.02,.13,.13,.02,-.10,-.13])*k,q[1]+np.array([-.06,-.085,-.035,-.012,.012,.035,.085,.06])*k,np.full(8,q[2]+z)] for k,z in((.9,-.02),(1,.01),(.85,.045))][:3],hard=70)
    if batt:p.rbox('b_blk',.075,.09,.36,.70,.02,e=.006) if 0 else (p.push((-.32,0,.36),ry=-14),p.rbox('b_blk',.085,.09,0,.36,.025,e=.008),p.box('x_grn',-.02,.02,-.047,-.044,.28,.30,0),p.pop());p.lathe('g_blk',[(0,0)],6) if 0 else None;p.push(bb,rx=90);p.lathe('b_gry',[(0,-.05),(.085,-.05),(.09,.0),(.085,.05),(0,.05)],14);p.pop()
    p.box('b_blk',xr-.02,.0,-.058,-.045,.245,.33,.010)
    for s,a in((-1,-40),(1,140)):c=bb+V3(.16*np.cos(np.radians(a)),s*.075,.16*np.sin(np.radians(a)));p.rod('alu',bb+V3(0,s*.066,0),c,.008,5);p.box('rub',c[0]-.045,c[0]+.045,*sorted((c[1],c[1]+s*.08)),c[2]-.01,c[2]+.01,0)
    with p.push((h0[0],0,0),rz=steer):
        o=h0[0];f=xf-o;wheel2(p,f,0,R,R,8 if not fold else 6);t=hd[0]-o-.02;z=hd[2]+(.13 if not fold else .36)
        for s in(-1,1):p.pipe(m,[(f,s*.05,R),(f-.04,s*.046,R+.17),(.01,s*.03,h0[2]-.02)],.009,.08,5)
        p.rod('chrome',(hd[0]-o,0,hd[2]),(t,0,z),.012,6);p.pipe('chrome',[(t-.17,-.26,z+.03),(t+.0,-.22,z+.05),(t+.03,0,z),(t+.0,.22,z+.05),(t-.17,.26,z+.03)] if not fold else[(t-.03,-.27,z+.02),(t+.01,0,z),(t-.03,.27,z+.02)],.011,.08,6)
        for s in(-1,1):p.rod('g_blk',(t-.18,s*.262,z+.029),(t-.07,s*.24,z+.042),.017,7) if not fold else p.rod('g_blk',(t-.032,s*.28,z+.02),(t-.018,s*.17,z+.015),.017,7)
        if bas:p.push((f-.02,0,z-.25),ry=0);w='g_blk' if bas==1 else 'w_lt';[p.box(w,*a,.002) for a in((-.14,.14,-.17,-.163,.18,.20),(-.14,.14,.163,.17,.18,.20),(-.14,-.133,-.17,.17,.18,.20),(.133,.14,-.17,.17,.18,.20))];[p.box(w,x-.003,x+.003,*sorted((s*.158,s*.164)),0,.19,0) for x in np.linspace(-.12,.12,7) for s in(-1,1)];[p.box(w,s*.133-.003,s*.133+.003,y-.003,y+.003,0,.19,0) for y in np.linspace(-.14,.14,7) for s in(-1,1)];p.box(w,-.13,.13,-.16,.16,0,.006,0);[p.box(w,-.136,.136,s*.162-.003,s*.162+.003,.09,.10,0) for s in(-1,1)];p.pop()
        an=np.radians(np.linspace(5,150,10));X=np.stack([np.c_[f+(R+.018)*np.cos(an),np.full(10,y),R+(R+.018)*np.sin(an)] for y in(-.028,.028)]);N=np.stack([np.c_[np.cos(an),0*an,np.sin(an)]]*2);U=np.stack([np.c_[an*R,0*an],np.c_[an*R,0*an+.056]]);[p.grid('sus' if m!='p_yel' else 'g_blk',X+N*.001*s,N*s,U) for s in(1,-1)]
    an=np.radians(np.linspace(20,185,11));X=np.stack([np.c_[xr+(R+.018)*np.cos(an),np.full(11,y),R+(R+.018)*np.sin(an)] for y in(-.028,.028)]);N=np.stack([np.c_[np.cos(an),0*an,np.sin(an)]]*2);U=np.stack([np.c_[an*R,0*an],np.c_[an*R,0*an+.056]]);[p.grid('sus' if m!='p_yel' else 'g_blk',X+N*.001*s,N*s,U) for s in(1,-1)]
    if not fold:
        z=2*R+.05;[p.rod('alu',(xr-.18,y,z),(xr+.15,y,z),.005,4) for y in(-.06,0,.06)];[p.rod('alu',(xr,s*.055,R),(xr+q,s*.06,z),.005,4) for s in(-1,1) for q in(-.12,.10)];p.box('x_red',xr-.20,xr-.19,-.03,.03,z-.05,z-.02,.003)
    p.rod('alu',(xr,.05,R-.01),(xr+.06,.16,.01),.008,5)
def bsolid(p,h=1.0):p.solid(-.9,.9,-.2,.2,0,h)
@prop('자전거','floor','바구니 달린 하늘색 생활 자전거(가벼운 판)','사진')
def st_bike_city(p):
    with p.push(rx=-6):bk(p,'b_lblu',steer=14)
    bsolid(p)
@prop('자전거','floor','전동 자전거: 안장 밑 배터리, 등나무 바구니, 작은 바퀴','사진')
def st_bike_electric(p):
    with p.push(rx=-5):bk(p,'b_brn',R=.29,batt=1,bas=2,sad='v_brn',steer=-12)
    bsolid(p)
@prop('자전거','floor','접이식 자전거: 작은 바퀴, 긴 안장대','사진')
def st_bike_folding(p):
    with p.push(rx=-6):bk(p,'b_red',R=.215,fold=1,bas=0,steer=10)
    bsolid(p)
@prop('자전거','floor','옆으로 넘어진 자전거, 손잡이가 꺾임','사진')
def st_bike_fallen(p):
    with p.push((0,.38,.145),ry=-9),p.push(rx=80):bk(p,'b_navy',steer=10,low=0)
    p.solid(-.9,.9,-.75,.4,0,.35)
# ================= 배달 스쿠터
@prop('자전거','floor','배달 스쿠터: 지붕과 앞 유리, 뒤에 빨간 짐통. 길이 1.9, 앞이 -x','사진')
def st_scooter_box(p):
    m='b_red'
    for x in(-.66,.52):p.torus('rub',(x,0,.215),.165,.050,'y',26,8);p.push((x,0,.215),rx=90);p.lathe('alu',[(0,-.03),(.125,-.03),(.125,.03),(0,.03)],18);p.pop()
    p.loft('b_wht',[np.c_[rr(a,b,.05,4)+[c,0],np.full(20,z)] for a,b,c,z in((.62,.24,.42,.33),(.72,.30,.42,.45),(.70,.30,.42,.60),(.58,.25,.36,.70))],hard=60)
    p.loft('v_blk',[np.c_[rr(a,.25,.07,4)+[.26,0],np.full(20,z)] for a,z in((.44,.69),(.48,.72),(.44,.77))],hard=60);p.box('g_blk',-.42,.14,-.15,.15,.25,.31,.02);p.box('b_wht',-.40,.12,-.16,.16,.20,.25,.02)
    p.loft('b_wht',[np.c_[rr(a,b,.04,4)+[c,0],np.full(20,z)] for a,b,c,z in((.08,.36,-.42,.24),(.11,.42,-.47,.48),(.10,.38,-.45,.80),(.12,.26,-.40,.95))],hard=60)
    p.push((-.66,0,.215));an=np.radians(np.linspace(20,170,12));X=np.stack([np.c_[.24*np.cos(an),np.full(12,y),.24*np.sin(an)] for y in(-.065,.065)]);N=np.stack([np.c_[np.cos(an),0*an,np.sin(an)]]*2);U=np.stack([np.c_[an*.24,0*an],np.c_[an*.24,0*an+.13]]);[p.grid('b_wht',X+N*.002*s,N*s,U) for s in(1,-1)];p.pop()
    for s in(-1,1):p.rod('alu',(-.66,s*.07,.215),(-.50,s*.06,.66),.015,7)
    p.push((-.50,0,.72),rz=-90);p.disc('prop_headlamp',(0,-.0,0),.075,.02);p.torus('chrome',(0,-.012,0),.078,.008,'y',18,5);p.pop()
    p.pipe('chrome',[(-.34,-.33,1.02),(-.40,-.12,1.0),(-.40,.12,1.0),(-.34,.33,1.02)],.011,.06,7);[p.rod('g_blk',(-.355,s*.23,1.012),(-.335,s*.35,1.022),.018,8) for s in(-1,1)]
    # 앞 유리와 지붕: 투명한 재질이 없어 테만 두고 유리는 비움
    for s in(-1,1):p.pipe('b_blk',[(-.46,s*.22,.90),(-.50,s*.26,1.20),(-.30,s*.27,1.78),(.35,s*.24,1.84),(.62,s*.20,1.52),(.66,s*.18,.98)],.016,.14,8);p.rod('g_blk',(-.44,s*.24,1.18),(-.46,s*.40,1.26),.006,5);p.box('g_blk',-.47,-.455,*sorted((s*.36,s*.50)),1.22,1.33,.005)
    Y=np.linspace(-.27,.27,7);xs=np.array([-.36,-.20,.0,.20,.36,.44]);zs=np.array([1.70,1.82,1.865,1.865,1.845,1.80]);X=np.array([[(x,y*(1-.05*i),z+.02-.25*y*y) for y in Y] for i,(x,z) in enumerate(zip(xs,zs))]);N=np.cross(np.gradient(X,axis=0),np.gradient(X,axis=1));N/=np.linalg.norm(N,axis=-1,keepdims=True);[p.grid('b_wht',X+N*.004*s,N*s,X[...,:2]) for s in(1,-1)];p.rod('b_blk',(-.50,-.26,1.20),(-.50,.26,1.20),.012,6)
    p.rbox(m,.46,.44,.80,1.22,.04,e=.01) if 0 else (p.push((.70,0,0)),p.rbox(m,.44,.44,.82,1.24,.04,.46,.46),p.rbox(m,.49,.49,1.24,1.30,.05,e=.015),p.box('chrome',-.04,.04,-.25,-.24,1.17,1.25,.004),p.pic('af1',0,-.2235,1.02,.19,.29,'g'),p.pop())
    p.box('b_blk',.45,.94,-.17,.17,.77,.82,.01);p.rod('b_blk',(.62,-.12,.60),(.80,-.12,.78),.012,5);p.rod('b_blk',(.62,.12,.60),(.80,.12,.78),.012,5);p.box('b_red',.775,.80,-.09,.09,.52,.60,.008);p.push((.80,0,.42),rz=90);p.box('q_wht',-.09,.09,-.004,.004,-.05,.05,.002);p.pic('lk_n',0,-.0052,-.005,.12,.07,'v',(3/8+.02,.06,4/8-.02,.44));p.pop()
    p.rod('chrome',(.30,.18,.26),(.80,.18,.30),.036,10);p.pipe('g_blk',[(.18,-.12,.26),(.20,-.20,.0),(.20,.20,.0),(.18,.12,.26)] if 0 else [(.18,-.10,.26),(.24,-.21,.02)],.011,n=6);p.solid(-.9,.95,-.27,.27,0,1.3)
# ================= 신호등과 등 머리(기둥 없음). 원점은 기둥 쪽 붙는 자리
def visor(p,x,z,r,l=.20):
    a=np.radians(np.linspace(-15,195,15));X=np.stack([np.c_[x+r*np.cos(a),np.full(15,y),z+r*np.sin(a)] for y in(0,-l)]);N=np.stack([np.c_[np.cos(a),0*a,np.sin(a)]]*2);U=np.stack([np.c_[a*r,0*a],np.c_[a*r,0*a+l]]);[p.grid('q_dk',X+N*.002*s,N*s,U) for s in(1,-1)]
def leds(p,c,x,y,z,r):
    """알갱이가 보이는 LED 등"""
    p.disc('g_dark',(x,y,z),r,.006)
    for k,n in((0,1),(.27,6),(.54,12),(.82,18)):
        for i in range(n):a=TAU*i/n+k;p.push((x+r*k*np.cos(a),y-.0065,z+r*k*np.sin(a)),rx=90);p.lathe(c,[(r*.115,0),(0,.004)],6);p.pop()
@prop('신호등','wall','차 신호등 머리: 가로 세 등 LED와 팔 1.6m. y=0이 기둥 면, 정면 -x가 아니라 팔이 -y로 뻗고 등은 -x를 봄','사진')
def st_head_car(p):
    p.box('q_dk',-.10,.10,-.02,0,-.16,.16,.004);p.pipe('q_dk',[(0,-.02,.08),(0,-1.75,.20)],.032,n=10);p.rod('q_dk',(0,-.02,-.12),(0,-.80,.115),.018,7);[p.rod('sus',(x,-.02,z),(x,-.03,z),.010,6) for x in(-.07,.07) for z in(-.12,.12)]
    with p.push((-.09,-1.25,.17),rz=-90):
        p.box('q_dk',-.56,.56,-.05,.06,-.17,.17,.02);[p.box('q_dk',x-.03,x+.03,.05,.12,-.03,.04,.004) for x in(-.3,.3)]
        for i,c in enumerate(('l_grn','x_yel:g','x_red:g')):x=-.36+i*.36;leds(p,c,x,-.05,0,.125);visor(p,x,0,.143)
@prop('신호등','wall','보행자 신호등 머리: 빨강이 켜짐, 남은 시간 막대. y=0이 기둥 면','사진')
def st_head_ped(p):
    for z in(-.16,.16):p.rod('q_dk',(0,0,z),(0,-.12,z),.022,8);p.box('sus',-.05,.05,-.012,0,z-.03,z+.03,.002)
    p.box('q_dk',-.17,.17,-.27,-.11,-.33,.33,.016)
    for z,c,on in((.16,'l_red',1),(-.16,'g_dark',0)):
        p.box(c,-.125,.125,-.274,-.268,z-.125,z+.125,.002);f='g_dark' if on else 'x_grn';p.disc(f,(0,-.274,z+.082),.022,.003)
        q=[(-.030,.052),(.030,.052),(.030,-.02),(.016,-.02),(.016,-.105),(.003,-.105),(.003,-.03),(-.003,-.03),(-.003,-.105),(-.016,-.105),(-.016,-.02),(-.030,-.02)] if on else [(-.028,.052),(.022,.052),(.060,-.002),(.050,-.010),(.022,.018),(.020,-.022),(.052,-.098),(.036,-.105),(.0,-.040),(-.040,-.105),(-.056,-.096),(-.016,-.02),(-.018,.018),(-.046,-.012),(-.056,-.004)]
        with p.push((0,-.2745,z),rz=-90):p.ext(f,[(a,b) for a,b in q],-.002,.002) if 0 else p.ext(f,q,0,.003)
        [p.box('l_red' if on and i<3 else 'g_blk',s*.145-.006,s*.145+.006,-.274,-.269,z-.10+i*.042,z-.07+i*.042,0) for s in(-1,1) for i in range(5)];p.box('q_dk',-.15,.15,-.36,-.27,z+.13,z+.138,.001);[p.box('q_dk',*sorted((s*.142,s*.150)),-.34,-.27,z-.03,z+.135,.001) for s in(-1,1)]
@prop('신호등','wall','보행자 누름 단추 상자: 노란 몸통, 빨간 단추, 표시창. 0.14x0.30','사진')
def st_head_button(p):
    p.box('sus',-.05,.05,-.02,0,-.12,.12,.002);p.box('b_yel',-.07,.07,-.10,-.015,-.15,.15,.012);p.push((0,-.10,-.06),rx=90);p.lathe('g_blk',[(.045,0),(.042,.008),(.034,.010),(.034,.004),(0,.004)],22);p.lathe('b_red',[(.030,.004),(.028,.018),(.015,.023),(0,.024)],18);p.pop();p.box('g_blk',-.055,.055,-.103,-.099,.035,.115,.002);p.box('l_red',-.045,.045,-.1045,-.1025,.055,.075,0);p.box('x_wht',-.045,.045,-.1035,-.1025,.012,.026,0);p.pipe('g_blk',[(0,-.05,-.15),(0,-.05,-.24),(0,-.01,-.30)],.008,.03,6)
@prop('신호등','wall','도로등 머리와 굽은 팔 1.5m(배너 없음). y=0이 기둥 면','사진')
def st_head_road(p):
    p.box('q_gry',-.06,.06,-.02,0,-.12,.12,.004);p.pipe('q_gry',[(0,-.02,0),(0,-.45,.28),(0,-1.25,.36)],.030,.30,10)
    with p.push((0,-1.25,.36),rx=-4):p.loft('q_gry',[np.c_[rr(.20*k,.62*k2,.08*k,4)+[0,-.28],np.full(20,z)] for k,k2,z in((1,1,-.045),(1.06,1.03,-.01),(.8,.9,.05),(.4,.6,.075))],hard=50);p.box('l_wht',-.075,.075,-.52,-.06,-.054,-.046,.002);[p.box('g_clr',x-.003,x+.003,-.52,-.06,-.058,-.054,0) for x in(-.025,.025)]
# ================= 표지: 기둥까지 있는 것
def disk(p,z,R=.30,m='q_wht',rz=0,y=-.045):
    """둥근 표지판 바탕. 앞면 y"""
    p.push((0,y,z),rx=90);p.lathe('alu',[(0,-.004),(R,-.004),(R+.002,0)],36);p.lathe(m,[(R,0),(0,.0012)],36);p.pop()
def rng(p,z,r0,r1,m,y=-.0475):p.push((0,y,z),rx=90);p.lathe(m,[(r1,0),(r0,.0002)],36);p.pop()
def bar(p,z,w,h,a,m,y=-.0488):
    with p.push((0,y,z),ry=a):p.quad(m,(-w/2,0,-h/2),(w,0,0),(0,0,h))
def spole(p,H_):p.cyl('sus_g',(0,0),.030,0,H_,14,.004);p.lathe('concr',[(.10,0),(.10,.012),(.03,.03)],16);p.solid(-.04,.04,-.04,.04,0,H_)
def clampz(p,z):[p.box('sus',-.045,.045,-.042,.034,z+q-.012,z+q+.012,.002) for q in(-.12,.12)]
@prop('표지','floor','주차 금지 둥근 표지(파란 바탕, 빨간 테와 빗금)와 보조판. 높이 2.6','사진')
def st_sign_nopark(p):
    spole(p,2.6);clampz(p,2.28);disk(p,2.28,.30,'q_blu');rng(p,2.28,.235,.30,'q_red');bar(p,2.28,.50,.06,45,'q_red');p.box('q_wht',-.20,.20,-.049,-.043,1.78,1.92,.002);p.box('sus',-.045,.045,-.042,.034,1.84,1.86,.002);p.box('x_red',-.15,-.06,-.0500,-.049,1.843,1.857,0);p.box('x_red',.06,.15,-.05,-.049,1.843,1.857,0);p.pic('lk_n',0,-.0502,1.85,.09,.09,'v',(2/8+.01,.02,3/8-.01,.48))
@prop('표지','floor','일방통행 네모 표지(파란 바탕, 흰 화살표). 높이 2.5','사진')
def st_sign_oneway(p):
    spole(p,2.5);clampz(p,2.24);p.box('q_blu',-.34,.34,-.050,-.044,2.10,2.38,.002);p.box('alu',-.34,.34,-.043,-.041,2.10,2.38,0)
    with p.push((0,-.0503,2.24),rz=-90):p.ext('q_wht',[(-.27,-.035),(.08,-.035),(.08,-.095),(.27,0),(.08,.095),(.08,.035),(-.27,.035)],0,.001)
    p.box('q_wht',-.24,.24,-.049,-.043,1.90,2.02,.002);p.box('sus',-.045,.045,-.042,.034,1.95,1.97,.002);[p.box('x_blk',a,b,-.0502,-.049,1.95,1.97,0) for a,b in((-.18,-.10),(-.07,.0),(.04,.17))]
@prop('표지','floor','빨간 진입 금지 둥근 표지와 멈춤 역삼각. 높이 2.7, 스티커 자국','사진')
def st_sign_noentry(p):
    spole(p,2.7);clampz(p,2.40);disk(p,2.40,.30,'q_red');bar(p,2.40,.42,.10,0,'q_wht');clampz(p,1.80)
    with p.push((0,-.048,1.82),rz=-90):
        for m,k,x in(('q_wht',1,0),('q_red',.88,.0012)):p.ext(m,[(-.36*k,.22*k),(0,-.40*k),(.36*k,.22*k)],x-.002,x)
    p.box('q_wht',-.13,.13,-.0502,-.0492,1.875,1.935,0);p.pic('tag4',.10,-.0502,2.55,.07,.05)
@prop('표지','floor','파란 길 안내 표지(観光案内所)와 초록 방향 화살. 높이 2.9','추정')
def st_sign_street(p):
    spole(p,2.9);clampz(p,2.62);p.box('q_blu',-.46,.46,-.052,-.044,2.46,2.78,.004);p.pic('hd_t',0,-.0535,2.62,.86,.155,'v',(0,0,1,1));p.box('q_grn',-.30,.30,-.052,-.044,2.22,2.38,.004);p.box('sus',-.045,.045,-.044,.034,2.29,2.31,.002)
    with p.push((0,-.0525,2.30),rz=-90):p.ext('q_wht',[(-.22,-.02),(.10,-.02),(.10,-.055),(.21,0),(.10,.055),(.10,.02),(-.22,.02)],0,.001)
@prop('표지','floor','소화전 표지: 빨간 둥근 판과 아래 세로 판. 높이 2.6','사진')
def st_sign_hydrant(p):
    p.cyl('p_red',(0,0),.032,0,2.6,16,.004);p.lathe('concr',[(.10,0),(.10,.012),(.03,.03)],16);p.solid(-.04,.04,-.04,.04,0,2.6);disk(p,2.28,.29,'q_red');rng(p,2.28,.262,.29,'q_wht');p.pic('wn5',0,-.0492,2.28,.25,.25,'v') if 0 else None
    # 물방울과 호스 그림
    p.push((0,-.0492,2.27),rx=90);p.lathe('q_wht',[(.10,0),(0,.0003)],24);p.pop();p.push((0,-.0498,2.27),rx=90);p.lathe('q_red',[(.055,0),(0,.0003)],20);p.pop();bar(p,2.43,.05,.09,0,'q_wht',-.0496);[bar(p,2.27,.30,.035,a,'q_wht',-.0490) for a in(0,)]
    p.box('q_red',-.10,.10,-.050,-.044,1.42,1.90,.003);p.pic('wn1',0,-.0512,1.72,.16,.16);p.box('q_wht',-.075,.075,-.0512,-.05,1.47,1.58,0);p.pic('lk_n',0,-.0524,1.525,.09,.09,'v',(4/8+.01,.02,5/8-.01,.48))
@prop('도로기둥','floor','스테인리스 말뚝, 빨간 반사 띠 둘. 높이 0.85','사진')
def st_bollard_sus(p):
    p.lathe('sus',[(.075,0),(.075,.008),(.058,.012),(.0575,.80),(.050,.83),(.030,.845),(0,.85)],24);[p.lathe('q_red' if i else 'q_yel',[(.0585,z),(.0585,z+.05)],24) for i,z in enumerate((.56,.68))];[bolt(p,.066*np.cos(a),-.0,.0,.001) for a in()];p.solid(-.06,.06,-.06,.06,0,.85)
@prop('도로기둥','floor','고리 달린 스테인리스 말뚝(빼는 것), 자물쇠. 높이 0.80, 긁힌 자국','추정')
def st_bollard_lock(p):
    p.box('sus_g',-.11,.11,-.11,.11,0,.012,.003);p.lathe('sus_g',[(.045,.012),(.038,.02),(.038,.74),(.045,.75),(.045,.79),(.03,.80),(0,.80)],20);p.lathe('x_wht:v',[(.0388,.50),(.0388,.60)],20);p.lathe('q_red',[(.0390,.52),(.0390,.58)],20);p.torus('sus',(0,-.055,.66),.026,.006,'x',14,6);p.box('brass',-.022,.022,-.085,-.055,.035,.075,.004);p.pipe('chrome',[(-.012,-.07,.07),(-.012,-.07,.10),(.012,-.07,.10),(.012,-.07,.07)],.004,.01,5);p.solid(-.05,.05,-.05,.05,0,.8)
@prop('거리등','floor','상점가 가로등: 등 둘, 양쪽으로 늘어뜨린 천 배너(남색, 흰 띠와 등 무늬). 높이 5','사진')
def st_lamp_banner(p):
    p.box('q_dk',-.13,.13,-.13,.13,0,.05,.006);p.box('q_dk',-.10,.10,-.10,.10,.05,.55,.010);p.lathe('q_dk',[(.075,.55),(.06,.62),(.055,4.7),(.03,4.78),(.045,4.82),(.02,4.90),(0,4.95)],18);p.pipe('q_dk',[(-.42,0,4.52),(-.42,0,4.72),(.42,0,4.72),(.42,0,4.52)],.024,.12,10);[lamph(p,x,4.42) for x in(-.42,.42)]
    for s,m in((-1,'c_navy'),(1,'c_red')):
        for z in(2.35,3.85):p.rod('q_dk',(s*.04,0,z),(s*.56,0,z),.012,7);p.push((s*.56,0,z));p.lathe('brass',[(0,-.02),(.018,0),(0,.02)],8);p.pop()
        a,b=sorted((s*.09,s*.52));xx=np.linspace(a,b,9);zz=np.linspace(2.37,3.84,13);bw=lambda x,z:.035*np.sin((z-2.35)/1.5*np.pi)*np.sin((x-a)/(b-a)*np.pi)*s;X=np.array([[(x,bw(x,z),z) for x in xx] for z in zz]);N=np.cross(np.gradient(X,axis=1),np.gradient(X,axis=0));N/=np.linalg.norm(N,axis=-1,keepdims=True);[p.grid(m,X+N*.001*q,N*q,np.stack([X[...,0],-X[...,2]],-1)) for q in(1,-1)]
        for q in(0,180):
            with p.push(rz=q):
                x0=(a+b)/2*(1 if q==0 else -1);y=-.040;p.pic('pq2' if s<0 else 'pq4',x0,y-.004,3.12,.24,.88) if 0 else None
                for z0,z1 in((2.48,2.52),(3.68,3.72)):X2=np.array([[(x*(1 if q==0 else -1),(bw(x,z)*(1 if q==0 else -1))-.004,z) for x in np.linspace(a+.03,b-.03,8)] for z in(z0,z1)]);p.grid('c_wht',X2,np.array([0,-1.,0]),np.stack([X2[...,0],-X2[...,2]],-1))
                zc=np.linspace(2.62,3.58,9);xc=np.linspace(-.115,.115,6);X2=np.array([[(x0+x,(bw((x0+x)*(1 if q==0 else -1),z)*(1 if q==0 else -1))-.005,z) for x in xc] for z in zc]);u=p.uv('pq2' if s<0 else 'pq4');UV=np.array([[(u[0]+(u[2]-u[0])*(x+.115)/.23,u[3]+(u[1]-u[3])*(z-2.62)/.96) for x in xc] for z in zc]);p.grid('prop_pv',X2,np.array([0,-1.,0]),UV)
    p.solid(-.13,.13,-.13,.13,0,4.8)
# ================= 나무
def ginkgo(p,H_,seed,n=3300,R=1.7,lean=.0):
    """가지를 뻗고 그 끝에 부채꼴 잎을 뿌린다. 잎 하나가 세모 둘(앞뒤 따로)"""
    r=np.random.default_rng(seed);th=lambda z:np.array([lean*z*z/H_+.05*np.sin(z*1.3+seed),.05*np.cos(z*1.1),z]);Z=np.linspace(0,H_*.93,14);rad=.15*(1-Z/H_)**.8+.012;rad[0]*=1.5;R_=[]
    for z,q in zip(Z,rad):a=np.linspace(0,TAU,11)[:-1];R_.append(th(z)+np.c_[q*(1+.10*np.sin(a*3+z))*np.cos(a),q*(1+.10*np.sin(a*4))*np.sin(a),0*a])
    p.loft('w_gr',R_,hard=80,cap='');tips=[]
    for i in range(46):
        z=H_*(.27+.64*(i/45)**.9);a=i*2.4+r.normal(0,.3);l=R*(1-((z/H_-.42)/.62)**2*(.95 if z/H_>.42 else .5))*r.uniform(.7,1.1);l=max(l,.35);o=th(z);d=np.array([np.cos(a),np.sin(a),.42+r.normal(0,.1)]);m=o+d*l*.5-[0,0,.03];e=o+d*l+[0,0,.10*l];p.tube('w_gr',[o,m,e],.022*(1-z/H_)+.006,4,False)
        for t in np.linspace(.25,1,7):
            q=o+(e-o)*t;tips.append((q,.20+.28*l*(.4+t*.4)*.7))
            if t>.4 and i%2:s=q+r.normal(0,.28,3)*[1,1,.5];p.tube('w_gr',[q,s],.005,3,False);tips.append((s,.26))
    tips.append((th(H_*.97),.35));T=np.array([t[0] for t in tips]);S=np.array([t[1] for t in tips]);w=S**1.5;k=r.choice(len(T),n,p=w/w.sum());C=T[k]+r.normal(0,1,(n,3))*S[k][:,None]*[.62,.62,.42]
    ax=th(H_*.55);nn=C-ax;nn/=np.linalg.norm(nn,axis=1,keepdims=True);nn=nn+r.normal(0,.55,(n,3))+[0,0,.35];nn/=np.linalg.norm(nn,axis=1,keepdims=True);u=np.cross(nn,r.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(nn,u);sz=r.uniform(.060,.105,n)[:,None]
    V=np.stack([C-v*sz*.75,C+u*sz*.85+v*sz*.45,C-u*sz*.85+v*sz*.45],1);sh=C-ax;sh/=np.linalg.norm(sh,axis=1,keepdims=True);col=r.choice(6,n,p=(.34,.26,.16,.12,.08,.04))
    for c,m in enumerate(('q_yel','b_yel:v','x_yel','n_yel:v','leaf2','dry')):
        q=np.where(col==c)[0]
        if not len(q):continue
        W=V[q].reshape(-1,3);uv=np.tile([[.05,0],[.1,.1],[0,.1]],(len(q),1))+np.repeat(r.random((len(q),2))*.25,3,0);F=np.arange(len(W)).reshape(-1,3)
        for s in(1,-1):N=np.repeat(nn[q]*s*.45+sh[q]*.75+[0,0,.15],3,0);G=np.cross(W[F[:,1]]-W[F[:,0]],W[F[:,2]]-W[F[:,0]]);G/=np.linalg.norm(G,axis=1,keepdims=True);G=np.repeat(G*np.sign((G*nn[q]).sum(1,keepdims=True))*s,3,0);bad=(N*G).sum(1)<.05;N[bad]=N[bad]-G[bad]*((N[bad]*G[bad]).sum(1,keepdims=True)-.3);p.tri(m,W+G*.0015,N,uv,F)
    p.solid(-.16,.16,-.16,.16,0,3)
def fallen(p,x0,x1,y0,y1,n,seed,z=.004,hole=0):
    r=np.random.default_rng(seed);C=np.c_[r.uniform(x0,x1,n),r.uniform(y0,y1,n),z+r.uniform(0,.012,n)];a=r.uniform(0,TAU,n);s=r.uniform(.026,.046,n)
    if hole:C=C[np.hypot(C[:,0],C[:,1])>hole];n=len(C);a=a[:n];s=s[:n]
    o=lambda b,k:np.c_[np.cos(a+b)*s*k,np.sin(a+b)*s*k,r.uniform(0,.014,n)];V=np.stack([C-o(0,.8),C+o(.6,1),C+o(-.6,1)],1);c=r.choice(4,n,p=(.4,.3,.15,.15))
    for i,m in enumerate(('q_yel','b_yel:v','dry','n_yel:v')):
        q=np.where(c==i)[0]
        if len(q):p.tri(m,V[q].reshape(-1,3),(0,0,1),np.tile([[.0,0],[.05,.05],[0,.05]],(len(q),1)),np.arange(len(q)*3).reshape(-1,3))
@prop('나무','floor','노란 은행나무, 높이 8.2. 잎이 무성함','사진')
def st_ginkgo_tall(p):ginkgo(p,8.2,3,7000,1.9)
@prop('나무','floor','노란 은행나무, 높이 7.0. 가지치기해 좁고 잎이 덜 참, 조금 기움','사진')
def st_ginkgo_slim(p):ginkgo(p,7.0,8,5200,1.25,.05)
@prop('나무','floor','나무 밑 흙 네모(돌 테두리)와 낙엽, 말라 죽은 풀. 1.3x1.0, 가운데는 비움','사진')
def st_tree_pit(p):
    for a in((-.65,.65,-.50,-.40),(-.65,.65,.40,.50),(-.65,-.55,-.40,.40),(.55,.65,-.40,.40)):p.box('concr',*a,0,.12,.008)
    x=np.linspace(-.55,.55,12);y=np.linspace(-.40,.40,9);X=np.array([[(a,b,.07+.03*np.sin(a*7+b*3)*np.cos(b*8)+.03*np.exp(-(a*a+b*b)/.06)) for a in x] for b in y]);N=np.cross(np.gradient(X,axis=1),np.gradient(X,axis=0));N/=np.linalg.norm(N,axis=-1,keepdims=True);p.grid('soil',X,N,X[...,:2]);fallen(p,-.53,.53,-.38,.38,300,4,.10,.17);plantb(p,-.36,.2,.07,.10,.16,16,('leaf1','dry'),.10,5);plantb(p,.38,-.22,.07,.08,.12,12,('dry','leaf2'),.09,6);p.push((.30,.24,.105),rz=30,rx=90);p.lathe('alu',[(0,-.06),(.03,-.06),(.033,-.05),(.033,.05),(0,.06)],12);p.pop()
@prop('나무','floor','길바닥에 흩어진 은행잎. 2.4x1.2','사진')
def st_leaves_patch(p):
    fallen(p,-1.2,1.2,-.6,.6,260,12,.003);fallen(p,-.9,.3,.0,.45,240,13,.004);fallen(p,-.5,1.0,-.2,.2,150,14,.004)
def hedge(p,W,D,H_,seed,n=1900,thin=0):
    r=np.random.default_rng(seed);p.box('soil',-W/2+.05,W/2-.05,-D/2+.05,D/2-.05,.10,H_-.05,.05);[p.rod('w_gr',(x,r.uniform(-.1,.1)*D,0),(x+.03,0,.2),.012,5) for x in np.linspace(-W/2+.12,W/2-.12,8)]
    A=np.array([W*D,W*H_*.9,W*H_*.9,D*H_*.9,D*H_*.9]);f=r.choice(5,n,p=A/A.sum());a,b=r.random((2,n))-.5;z=.10+(b+.5)*(H_-.10);C=np.where((f==0)[:,None],np.c_[a*W,b*D,np.full(n,H_)],np.where((f<3)[:,None],np.c_[a*W,np.where(f==1,-D/2,D/2),z],np.c_[np.where(f==3,-W/2,W/2),a*D,z]));nn=np.array([[0,0,1],[0,-1,0],[0,1,0],[-1,0,0],[1,0,0]],float)[f]
    if thin:k=~((np.abs(C[:,0]-.25*W)<.16)&(r.random(n)<.75));C,nn,f=C[k],nn[k],f[k];n=len(C)
    C=C+nn*r.normal(-.015,.022,(n,1));d=nn+r.normal(0,.6,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);u=np.cross(d,r.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(d,u);s=r.uniform(.040,.066,n)[:,None];V=np.stack([C-u*s,C+v*s*.55,C+u*s,C-v*s*.55],1);c=r.choice(3,n,p=(.62,.33,.05))
    for i,m in enumerate(('leaf1','leaf2','dry')):
        q=np.where(c==i)[0]
        if len(q):F=np.arange(len(q))[:,None]*4;p.tri(m,V[q].reshape(-1,3),np.repeat(d[q]*.5+nn[q],4,0),np.tile([[0,.03],[.04,0],[.08,.03],[.04,.06]],(len(q),1))+np.repeat(r.random((len(q),2))*.3,4,0),np.concatenate([F+[0,1,2],F+[0,2,3]]))
    p.solid(-W/2,W/2,-D/2,D/2,0,H_)
@prop('나무','floor','네모나게 깎은 생울타리 토막. 1.5x0.5x0.85','사진')
def st_hedge(p):hedge(p,1.5,.50,.85,3)
@prop('나무','floor','낮은 생울타리 토막: 군데가 성기고 낮은 파이프 울타리와 끼인 쓰레기. 1.5x0.45x0.6','사진')
def st_hedge_thin(p):
    hedge(p,1.5,.42,.58,9,1500,1);p.pipe('sus_g',[(-.74,-.30,0),(-.74,-.30,.40),(.74,-.30,.40),(.74,-.30,0)],.017,.10,9);p.push((.36,-.12,.53),rz=20,rx=70);p.lathe('x_wht:v',[(0,-.05),(.028,-.05),(.038,.05),(.034,.05),(.026,-.04),(0,-.04)],14);p.pop();p.push((-.35,.02,.585),rz=30);p.box('bag_w',-.10,.10,-.05,.05,0,.02,.008);p.pop()
# ================= 가게 앞
def abd(p,k,w,h,m='b_blk',lean=9,s2=None,foot=0):
    """접어 세우는 간판(앞뒤 두 장)"""
    d=h*np.sin(np.radians(lean))
    for q,s in((k,0),(s2 or k,180)):
        with p.push(rz=s),p.push((0,-d,0),rx=-lean):
            p.panel('q_wht',-w/2+.025,w/2-.025,.10,h-.025,-.004,.12)
            for a in((-w/2,w/2,-.014,.010,h-.03,h),(-w/2,w/2,-.014,.010,.075,.105),(-w/2,-w/2+.03,-.014,.010,0,h),(w/2-.03,w/2,-.014,.010,0,h)):p.box(m,*a,.003)
            yield p,s
    for x in(-w/2+.02,w/2-.02):p.rod('sus',(x,-d*.62,h*.38),(x,d*.62,h*.38),.004,4)
    p.solid(-w/2,w/2,-d,d,0,h)
def dish(p,x,z,R,kind,y=-.006):
    """간판 위의 음식 그림(얇은 원판을 겹침)"""
    def dc(m,r,yy,dx=0,dz=0):p.push((x+dx,y-yy,z+dz),rx=90);p.lathe(m,[(r,0),(0,.0008)],max(8,int(22*r/R)));p.pop()
    if kind==0:   # 국수
        dc('k_blk',R,0);dc('k_wht',R*.93,.0009);dc('f_bro',R*.86,.0018);dc('f_nood',R*.60,.0027,-.1*R,.05*R);[dc('f_meat',R*.27,.0036+.0008*i,R*(.15+.2*i),R*(.35-.25*i)) for i in range(3)];dc('k_wht',R*.24,.006,-R*.4,-R*.35);dc('q_yel',R*.12,.0068,-R*.4,-R*.35);[dc('f_leek',R*.09,.006+.0005*i,R*.5*np.cos(i*1.3)-.1*R,R*.4*np.sin(i*2.1)-.25*R) for i in range(6)]
    if kind==1:   # 덮밥
        dc('k_ind',R,0);dc('f_rice',R*.88,.0009);[dc('f_meat',R*.36,.0018+.0008*i,R*.45*np.cos(i*TAU/5),R*.42*np.sin(i*TAU/5)) for i in range(5)];dc('q_yel',R*.22,.006);[dc('f_leek',R*.08,.007,R*.3*np.cos(i*2.2),R*.35*np.sin(i*1.7)) for i in range(6)];dc('f_pink',R*.15,.0066,-R*.62,R*.1)
    if kind==2:   # 꼬치 접시
        dc('k_wht',R,0);dc('k_cel',R*.80,.0009)
        for i in range(4):
            with p.push((x+(-.45+i*.3)*R,y-.002,z),ry=8):p.quad('w_lt',(-.006,0,-R*.75),(.012,0,0),(0,0,R*1.4));[p.push((0,-.0009,-R*.35+j*R*.27),rx=90).lathe('f_meat' if j%2==0 else 'f_leek',[(R*.13,0),(0,.0008)],8) or p.pop() for j in range(4)]
def price(p,x,z,i,w=.13,m='x_red'):
    p.quad(m,(x-w/2,-.0065,z-.022),(w,0,0),(0,0,.044));[p.quad('x_wht',(x-w*.38+k*w*.2,-.0072,z-.012),(w*.12,0,0),(0,0,.024)) for k in range(4)] if 0 else p.pic('phb',x,-.0072,z,w*.94,.040,'v',(0,.79,1,1))
@prop('가게 앞','floor','음식 사진 세움 간판: 국수 큰 사진 하나와 값. 0.6x1.15','사진')
def st_food_ramen(p):
    for q,s in abd(p,None,.60,1.15,'b_red'):q.panel('x_blk',-.27,.27,.46,1.12,-.0045,.06);dish(q,0,.80,.235,0);q.panel('q_red',-.27,.27,.12,.45,-.0045,.06);q.pic('ch2' if 0 else 'menu',0,-.0062,.285,.21,.29)
@prop('가게 앞','floor','음식 사진 세움 간판: 여섯 칸 차림. 0.6x1.2','사진')
def st_food_grid(p):
    for q,s in abd(p,None,.62,1.20,'b_blk'):
        q.panel('q_yel',-.285,.285,1.03,1.17,-.0045,.06);q.pic('hd_k',0,-.006,1.10,.50,.10)
        for i in range(6):x,z=-.145+.29*(i%2),.87-.31*(i//2);q.panel('q_crm',x-.135,x+.135,z-.145,z+.145,-.0045,.06);dish(q,x,z+.035,.095,(i*2+i//2)%3);price(q,x,z-.10,i)
@prop('가게 앞','floor','음식 사진 세움 간판: 꼬치와 덮밥, 세로 글씨. 나무 틀 0.55x1.0','사진')
def st_food_kushi(p):
    for q,s in abd(p,None,.56,1.02,'w_dk'):q.panel('q_crm',-.25,.25,.12,.99,-.0045,.06);dish(q,-.07,.76,.165,2);dish(q,-.07,.38,.165,1);q.pic('pq1',.185,-.006,.60,.10,.366);price(q,-.07,.555,0,.15);price(q,-.07,.17,1,.15)
@prop('가게 앞','floor','노란·검은 봉투 더미에 파란 그물을 덮음, 벽돌로 누름. 폭 1.5','사진')
def st_trash_net(p):
    B_=[(-.45,.05,.44,.40,'bag_y'),(-.02,.10,.50,.46,'bag_w'),(.42,.04,.46,.40,'bag_y'),(-.22,-.20,.42,.34,'bag_w'),(.22,-.20,.44,.36,'bag_k')]
    for i,(x,y,w,h,m) in enumerate(B_):bagk(p,m,x,y,0,w,h,30+i)
    def h(x,y):return max(.006,max((H_+.045)*max(0,1-((x-a)**2+(y-b)**2)/(w*.68)**2)**.5 for a,b,w,H_,_ in B_))
    X=np.linspace(-.80,.80,24);Y=np.linspace(-.52,.42,15);Z=np.array([[h(x,y) for x in X] for y in Y])
    for _ in range(2):Z=np.maximum(Z,(np.pad(Z,1,'edge')[:-2,1:-1]+np.pad(Z,1,'edge')[2:,1:-1]+np.pad(Z,1,'edge')[1:-1,:-2]+np.pad(Z,1,'edge')[1:-1,2:])/4)
    for j,y in enumerate(Y):p.tube('b_blu',[(x,y,z) for x,z in zip(X,Z[j])],.0045,3,False)
    for i,x in enumerate(X):p.tube('b_blu',[(x,y,z) for y,z in zip(Y,Z[:,i])],.0045,3,False)
    [p.push((x,y,0),rz=a).box('concr',-.10,.10,-.05,.05,0,.06,.004) or p.pop() for x,y,a in((-.74,-.46,20),(.74,-.44,-30),(.05,-.50,5))];p.solid(-.75,.75,-.45,.35,0,.5)
@prop('가게 앞','floor','납작하게 접어 끈으로 묶은 골판지 묶음, 벽에 기댐. 폭 0.8','사진')
def st_card_bundle(p):
    with p.tilt(0,-.17,.027,0,-12):
        for i in range(9):w,h=.72-.05*(i%3),.56-.04*(i%4);x=.02*np.sin(i*2);p.box('card',x-w/2,x+w/2,i*.014,i*.014+.010,.0,h,.002)
        for x in(-.18,.18):p.box('x_wht:v',x-.006,x+.006,-.003,.128,-.0,.003,0);p.box('x_wht:v',x-.006,x+.006,-.0035,-.001,0,.53,0)
        p.box('x_wht:v',-.35,.35,-.0035,-.001,.26,.272,0);p.pic('cb0',.05,-.0026,.41,.20,.113)
    with p.push((.12,-.42,0),rz=14):[p.box('card',-.33+.02*(i%2),.33-.03*(i%3),-.20,.20-.02*(i%2),i*.013,i*.013+.009,.002) for i in range(6)];p.box('x_wht:v',-.006,.006,-.203,.203,.074,.077,0);p.box('x_wht:v',-.333,.333,-.006,.006,.075,.078,0)
    p.solid(-.38,.45,-.62,0,0,.5)
# ================= 골목용 물통 여섯
@prop('물통','floor','파란 물통, 뚜껑이 뒤로 기대어 열림, 안에 검은 봉투','사진')
def st_tub_open(p):
    tub(p,'b_blu',.62,.25);p.push((0,0,.40));bagk(p,'bag_k',0,0,0,.40,.18,3,False);p.pop()
    with p.push((.05,.30,.27),rz=8,rx=76):lid(p,'b_blu',.25)
    drum(p,.27,.62)
@prop('물통','floor','회색 물통, 흰 봉투가 부풀어 뚜껑이 떠 있음','사진')
def st_tub_overflow(p):
    tub(p,'b_gry',.66,.26);p.push((0,0,.60));bagk(p,'bag_w',0,0,0,.45,.19,7,False);p.pop()
    with p.push((-.02,.0,.785),rx=9,ry=-11):lid(p,'b_gry',.26)
    drum(p,.28,.8)
@prop('물통','floor','빈 물통 둘을 겹침, 위의 것은 초록, 뚜껑 둘은 옆에 세움','사진')
def st_tub_nested(p):
    tub(p,'b_blu',.60,.25)
    with p.push((0,0,.16),rx=1.5,ry=1):tub(p,'b_grn',.60,.228)
    for i,m in enumerate(('b_blu','b_grn')):
        with p.push((.34+i*.05,-.04+i*.03,.265),rz=0,ry=78):lid(p,m,.245)
    drum(p,.27,.76)
@prop('물통','floor','붙어 선 물통 셋(파랑 크고 작은 것, 회색), 하나는 상자를 얹음. 폭 1.1','사진')
def st_tub_trio(p):
    for x,y,m,h,R,k,a in((-.33,.02,'b_blu',.68,.265,0,20),(.17,.08,'b_gry',.58,.235,1,70),(.10,-.36,'b_lblu',.46,.20,0,-30)):
        with p.push((x,y,0),rz=a):tub(p,m,h,R);lid(p,m,R,h,k)
    with p.push((.18,.08,.632),rz=12):p.box('card',-.19,.19,-.14,.14,0,.20,.003,skip='Z');[p.push((x,y,.20),rx=a,ry=b).box('card',-c,c,-d,d,0,.004,0) or p.pop() for x,y,a,b,c,d in((0,-.19,24,0,.19,.055),(0,.19,-30,0,.19,.055))];p.box('x_blk',-.186,.186,-.136,.136,.10,.102,0)
    p.solid(-.6,.42,-.57,.33,0,.7)
@prop('물통','floor','네모난 하늘색 통(손잡이 잠금)과 뚜껑 위의 벽돌, 옆에 쓰러진 작은 통. 폭 1.0','추정')
def st_tub_square(p):
    p.push((-.22,.04,0));p.rbox('b_lblu',.40,.40,0,.60,.06,.48,.48,e=.01);p.rbox('b_lblu',.52,.52,.60,.655,.07,.48,.48,e=.012);[p.box('b_wht',*sorted((s*.245,s*.268)),-.05,.05,.50,.63,.006) for s in(-1,1)];p.push((.02,.03,.655),rz=25);p.box('k_clay:v',-.105,.105,-.05,.05,0,.06,.004);p.pop();p.lab('wn2',0,0,0) if 0 else p.pic('tag2',0,-.232,.34,.17,.12) if 0 else None;p.pop()
    with p.push((.36,-.10,.185),rz=-35,rx=88):p.push((0,0,-.2));tub(p,'b_red',.44,.18);p.pop()
    with p.push((.30,-.46,0),rz=30):lid(p,'b_red',.18,.024)
    p.solid(-.48,.04,-.22,.3,0,.65)
@prop('물통','floor','바퀴 받침 위 큰 초록 통, 검은 봉투를 씌워 끈으로 묶음, 옆에 걸친 집게','추정')
def st_tub_bagged(p):
    for x,y in((-.16,-.16),(.16,-.16),(-.16,.16),(.16,.16)):p.push((x,y,.032),rz=30*x);p.torus('rub',(0,0,0),.022,.010,'x',12,5);p.pop()
    p.box('b_blk',-.20,.20,-.20,.20,.062,.085,.01);p.push((0,0,.083));tub(p,'b_grn',.72,.27)
    a=np.linspace(0,TAU,37)[:-1];r=np.random.default_rng(3);f=[r.normal(0,1,36)*.006 for _ in range(6)];p.loft('bag_k',[np.c_[(q+f[i])*np.cos(a),(q+f[i])*np.sin(a),z+3*f[i]] for i,(q,z) in enumerate(((.275,.46),(.292,.52),(.296,.66),(.300,.735),(.270,.745),(.235,.60)))],hard=80,cap='');p.torus('blue_rope',(0,0,.60),.300,.006,'z',30,5);p.lathe('g_dark',[(.24,.60),(0,.59)],20) if 0 else None;p.pop()
    p.push((.385,-.10,.13),rx=0,ry=-13);[p.rod('sus',(0,s*.006,.42),(.02*s,s*.03,-.12),.006,5) for s in(-1,1)];p.rod('rust',(0,-.01,.42),(0,.01,.42),.012,6);p.pop();drum(p,.29,.8)
