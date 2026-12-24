"""골목 물통 더미 곁에 섞는 잡동사니. 새 그림 없음. 낮고 작은 것이 많아 벽 밑과 물통 사이에 끼워 놓는다."""
from pv import *
from alley1 import bc,can18,bagk,btl,tub,lid
from alley3 import bowl,plate,seat
def floppy(p,m,w,d,z,seed,amp=.012,n=9):
    """바닥에 깔린 얇고 구겨진 판"""
    x=np.linspace(-w/2,w/2,n);y=np.linspace(-d/2,d/2,n);r=np.random.default_rng(seed);K=r.normal(0,9,(5,2));f=r.uniform(0,TAU,5);X=np.array([[(a,b,z+amp+amp*.45*sum(np.sin(K[i]@(a,b)+f[i]) for i in range(5))/1.6) for a in x] for b in y]);X[...,2]=np.maximum(X[...,2],.003);N=np.cross(np.gradient(X,axis=1),np.gradient(X,axis=0));N/=np.linalg.norm(N,axis=-1,keepdims=True);p.grid(m,X,N,np.stack(np.broadcast_arrays(x[None],y[:,None]),-1));return X
@prop('더미 곁','floor','젖어 납작해진 골판지와 신문, 밟은 자국','추정')
def pj_flat_card(p):
    for i,(m,w,d,x,y,a) in enumerate((('card',.62,.44,0,0,8),('card',.40,.34,.16,-.10,-24),('paper',.30,.40,-.16,-.06,38))):
        with p.push((x,y,i*.012),rz=a):floppy(p,m,w,d,0,i+3,.008)
    p.push((-.17,-.07,.045),rz=38);p.quad('prop_pv',(-.12,-.13,0),(.24,0,0),(0,.24,0),p.uv('news'));p.pop()
@prop('더미 곁','floor','겹친 양동이 셋과 걸친 고무장갑','추정')
def pj_buckets(p):
    for j,m in enumerate(('b_blu','b_red','b_gry')):z=j*.055;p.lathe(m,[(0,z+.003),(.105,z),(.110,z+.01),(.140,z+.25),(.150,z+.255),(.150,z+.27),(.136,z+.265),(.108,z+.02),(0,z+.02)],26)
    a=np.linspace(0,np.pi,13);p.tube('zinc',np.c_[.150*np.cos(a),-.150*np.sin(a)*.92,.375-.06*np.sin(a)],.003,5)
    for s in(-1,1):p.push((s*.05-.02,-.148,.37),rz=s*14);p.rbox('b_org',.07,.014,-.14,.01,.006,e=.002);[p.rod('b_org',(-.026+k*.017,0,-.135),(-.032+k*.021,-.004,-.20+.012*abs(k-1.5)),.008,6) for k in range(4)];p.rod('b_org',(.03,0,-.07),(.060,-.004,-.12),.008,6);p.pop()
    p.solid(-.15,.15,-.15,.15,0,.38)
@prop('더미 곁','floor','벽에 기댄 빗자루 둘, 쓰레받기, 밀대','추정')
def pj_brooms(p):
    with p.tilt(-.20,-.20,0,0,-9,4):p.rod('w_raw',(0,0,.20),(0,0,1.25),.012,8);p.loft('dry',[np.c_[rr(w,.05,.02),np.full(20,z)] for w,z in((.26,0),(.22,.12),(.08,.24))]);p.box('x_red',-.05,.05,-.027,.027,.19,.21,.002)
    with p.tilt(.0,-.24,0,0,-11,-3):p.rod('b_grn',(0,0,.12),(0,0,1.18),.011,8);p.box('b_grn',-.16,.16,-.025,.025,.08,.13,.006);p.box('b_blk',-.155,.155,-.022,.022,0,.08,.002)
    with p.tilt(.24,-.17,0,6,-10,2):p.rod('b_blu',(0,0,.02),(0,0,.86),.010,8);p.ext('b_blu',[(-.13,0),(.02,0),(.02,.16),(.0,.16),(-.012,.012),(-.13,.006)],-.13,.13)
    p.solid(-.34,.38,-.26,0,0,1.1)
@prop('더미 곁','floor','채소 상자(나무)와 시든 배춧잎, 파 다발','추정')
def pj_veg_crate(p):
    for z in(.02,.10,.18):[p.box('w_raw',-.25,.25,s*.17-.006,s*.17+.006,z,z+.06,.002) for s in(-1,1)];[p.box('w_raw',s*.25-.006,s*.25+.006,-.17,.17,z,z+.06,.002) for s in(-1,1)]
    [p.box('w_raw',x-.015,x+.015,y-.015,y+.015,0,.25,.002) for x in(-.232,.232) for y in(-.152,.152)];p.quad('w_raw',(-.24,-.16,.02),(.48,0,0),(0,.32,0));plantb(p,-.08,0,.10,.17,.17,46,('leaf2','leaf1'),.17,3,.9)
    for i in range(9):y=-.08+i*.018;p.rod('x_wht:v',(.02,y,.18+.01*(i%3)),(.18,y+.01,.21+.01*(i%2)),.010,6);p.rod('leaf1',(.18,y+.01,.21+.01*(i%2)),(.40+.02*(i%4),y+.03,.24-.02*(i%3)),.008,5)
    p.torus('rope',(.13,0,.205),.055,.004,'x',14,5);p.push((-.34,-.12,0),rz=30);floppy(p,'leaf2:v',.15,.10,0,8,.010,6);p.pop();p.solid(-.26,.26,-.18,.18,0,.25)
@prop('더미 곁','floor','쌀 포대 셋과 밀가루 포대(처진 종이 자루)','추정')
def pj_rice_sacks(p):
    for i,(x,y,z,a,m,k) in enumerate(((-.0,0,0,3,'paper','cb1'),(.03,.01,.135,-6,'paper','cb2'),(-.02,-.01,.27,9,'styro','cb0'))):
        with p.push((x,y,z),rz=a):
            with p.warp(chain(bump(i+20,.012,9),lambda V:V-np.c_[0*V[:,0],0*V[:,0],.35*np.clip(np.abs(V[:,0])-.18,0,1)**1.3*np.clip(V[:,2]/.14,0,1)])):p.rbox(m,.56,.38,0,.145,.09,.54,.36,e=.03,n=5)
            p.box(('b_red','b_grn','b_blu')[i],-.16,.16,-.1965,-.194,.055,.085,0);p.box(('b_red','b_grn','b_blu')[i],-.10,.10,-.1965,-.194,.035,.045,0)
    with p.tilt(.40,.02,0,-14,-12):
        with p.warp(bump(31,.012,8)):p.rbox('paper',.30,.16,0,.44,.05,.28,.10,e=.02,n=5)
    p.solid(-.29,.56,-.2,.2,0,.42)
@prop('더미 곁','floor','숯 자루 둘과 쏟아진 숯','추정')
def pj_charcoal(p):
    for x,a,h in((-.17,8,.46),(.16,-12,.40)):
        with p.push((x,0,0),rz=a),p.warp(bump(int(h*100),.014,9)):p.rbox('card',.30,.20,0,h,.05,.26,.14,e=.02,n=5)
        p.push((x,0,0),rz=a);p.pic('cb2',0,-.108,h*.45,.20,.113);p.torus('rope',(0,0,h-.04),.06,.006,'z',16,5);p.pop()
    for i in range(16):
        x,y=p.r.uniform(-.1,.42),p.r.uniform(-.34,-.12)
        with p.push((x,y,.015),rz=p.r.uniform(0,180),ry=90):p.lathe('f_char',[(0,-.04),(.014,-.038),(.015,.035),(0,.04)],7)
    p.solid(-.33,.32,-.11,.11,0,.45)
@prop('더미 곁','floor','그을린 냄비와 큰 솥, 포갠 체와 웍','추정')
def pj_pots(p):
    p.lathe('sus',[(0,.0),(.17,0),(.18,.01),(.18,.26),(.187,.262),(.187,.268),(.172,.266),(.170,.02),(0,.02)],34);[p.push((0,0,0),rz=s).pipe('sus',[(.178,-.05,.20),(.215,-.05,.205),(.215,.05,.205),(.178,.05,.20)],.006,.02,6) or p.pop() for s in(0,180)]
    with p.push((.0,.0,.27),rx=6,ry=5):p.lathe('g_dark:v' if 0 else 'rust',[(0,.004),(.06,0),(.14,.04),(.20,.095),(.206,.095),(.145,.034),(.06,-.006)][::1][:4]+[(.196,.095),(.135,.046),(.06,.008),(0,.010)],34);p.rod('w_dk',(.19,0,.09),(.42,0,.13),.013,8)
    with p.push((-.36,.02,0)):p.lathe('alu',[(0,0),(.12,0),(.13,.01),(.135,.15),(.142,.152),(.13,.152),(.122,.015),(0,.015)],28);p.lathe('alu',[(.138,.153),(.10,.172),(.02,.18),(0,.18)],28);p.lathe('g_blk',[(.010,.18),(.018,.20),(0,.206)],12);p.rod('g_blk',(-.13,0,.12),(-.30,0,.14),.011,8)
    p.solid(-.5,.21,-.2,.2,0,.36)
@prop('더미 곁','floor','부러진 비닐우산과 접힌 우산이 물통 옆에 쓰러짐','추정')
def pj_broken_umbrella(p):
    with p.push((0,0,.30),rz=20,rx=74):
        p.rod('chrome',(0,0,-.1),(0,0,.62),.005,6);p.pipe('g_blk',[(0,0,-.10),(0,0,-.17),(.05,0,-.20),(.07,0,-.13)],.010,.04,8)
        for i in range(8):
            a=TAU*i/8;b=TAU*(i+1)/8;k=1. if i not in(2,3) else .45;L=lambda q,t,kk:V3(.42*t*np.cos(q)*kk,.42*t*np.sin(q),.60-.20*t*t);p.tube('chrome',[L(a,t,1 if i!=3 else .5) for t in(0,.5,1)],.0025,4,False)
            if i!=6:
                X=np.array([[L(a+(b-a)*u,t,k) for u in(0,.5,1)] for t in(.02,.35,.7,1)]);N=np.cross(np.gradient(X,axis=1),np.gradient(X,axis=0));N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9);N*=np.sign(N[...,2:]+1e-9);[p.grid('bag_w',X+N*.0012*s,N*s,np.stack([X[...,0],X[...,1]],-1)) for s in(1,-1)]
    with p.push((-.40,-.24,.032),rz=64,rx=90):umb(p,0,0,-.4,0,0,'b_navy')
@prop('더미 곁','floor','고양이 막는 물병(페트병) 다섯','추정')
def pj_pet_water(p):
    for i in range(5):
        with p.push((-.24+i*.12,(i%2)*.03,0),rz=i*50):p.lathe('g_clr',[(0,.004),(.040,0),(.045,.012),(.045,.09),(.041,.10),(.045,.11),(.045,.205),(.030,.255),(.013,.285),(.013,.30)],16);p.lathe(('b_wht','b_blu','x_red')[i%3],[(.0155,.292),(.0155,.312),(0,.313)],10);p.lab('bl11' if i%2 else 'bl10',.0455,.115,.18,-170,10,'g') if i!=3 else None
    p.solid(-.29,.29,-.05,.08,0,.3)
@prop('더미 곁','floor','깨진 화분과 흙, 벽돌 셋','추정')
def pj_broken_pot(p):
    a0=(-200,95);p.lathe('k_clay:v',[(0,.004),(.09,0),(.095,.01),(.125,.20),(.138,.20),(.138,.235),(.124,.235)],26,arc=a0);p.lathe('k_clay:v',[(.124,.235),(.115,.20),(.085,.02),(0,.02)],26,arc=a0);p.push((0,0,.02));p.lathe('soil',[(.088,0),(.10,.09),(0,.13)],20);p.pop()
    [p.push((x,y,.012),rz=a,rx=12).box('k_clay:v',-w,w,-.03,.03,-.006,.006,.002) or p.pop() for x,y,a,w in((.20,-.12,30,.05),(.13,-.21,80,.035),(.27,-.04,140,.03))];p.push((.12,-.10,0));p.lathe('soil',[(.13,.002),(.07,.025),(0,.035)],16);p.pop();[p.push((x,y,z),rz=a).box(m,-.105,.105,-.05,.05,0,.06,.004) or p.pop() for x,y,z,a,m in((-.32,.0,0,8,'k_clay:v'),(-.31,.01,.061,-20,'concr'),(-.33,-.14,0,50,'k_clay:v'))];plantb(p,.02,0,.12,.05,.16,8,('dry','dry'),.12,4,1.)
@prop('더미 곁','floor','벽에 기댄 나무 팔레트, 널판 하나가 부러짐. 폭 1.1','추정')
def pj_pallet(p):
    with p.tilt(0,-.34,.022,0,-13):
        for x in(-.50,0,.50):p.box('w_gr',x-.045,x+.045,.022,.10,0,1.1,.003)
        for i in range(7):
            z=.0+i*.166
            if i==4:p.box('w_gr',-.55,.12,0,.022,z,z+.10,.002);p.push((.14,.0,z),ry=16);p.box('w_gr',0,.30,-.004,.018,-.04,.06,.002);p.pop()
            else:p.box('w_gr',-.55,.55,0,.022,z,z+.10,.002)
        for i in range(3):p.box('w_gr',-.55,.55,.10,.122,.02+i*.48,.12+i*.48,.002)
    p.solid(-.55,.55,-.36,-.0,0,1.05)
@prop('더미 곁','floor','방수포를 씌우고 벽돌로 누른 짐 더미. 폭 1.1','추정')
def pj_tarp_heap(p):
    n,m=30,22;u=np.linspace(-1,1,n);v=np.linspace(-1,1,m);r=np.random.default_rng(6);K=r.normal(0,7,(7,2));f=r.uniform(0,TAU,7)
    def h(a,b):q=max(abs(a),abs(b));t=np.clip((1-q)/.30,0,1);return .52*t**.55*(1+.16*np.sin(a*3+1)-.10*b)
    X=np.array([[(.55*a*(1+.06*np.sin(b*9)),.36*b*(1+.05*np.sin(a*11)),max(.004,h(a,b)+(.016*sum(np.sin(K[i]@(a,b)+f[i]) for i in range(7))/2 if max(abs(a),abs(b))<.97 else 0))) for a in u] for b in v]);N=np.cross(np.gradient(X,axis=1),np.gradient(X,axis=0));N/=np.linalg.norm(N,axis=-1,keepdims=True);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X[m//2],axis=0),axis=1))];M=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X[:,n//2],axis=0),axis=1))];p.grid('tarp',X,N,np.stack(np.broadcast_arrays(L[None],M[:,None]),-1))
    for x,y,z,a in((-.25,-.02,.50,14),(.24,.05,.51,-30),(-.62,-.30,0,40),(.60,-.28,0,-10)):p.push((x,y,z),rz=a);p.box('concr' if x>0 else 'k_clay:v',-.10,.10,-.05,.05,0,.06,.004);p.pop()
    p.solid(-.55,.55,-.36,.36,0,.55)
@prop('더미 곁','floor','빨간 등유 통과 손 펌프','추정')
def pj_kerosene(p):
    p.rbox('b_red',.32,.18,0,.31,.03,e=.012,cap='b');p.rbox('b_red',.32,.18,.298,.35,.03,.22,.12,e=0);p.push((.09,0,.33));p.lathe('b_red',[(.028,0),(.028,.03)],16);p.lathe('b_wht',[(.032,.02),(.032,.045),(0,.046)],16);p.pop();p.pipe('b_red',[(-.08,0,.34),(-.08,0,.40),(.03,0,.40),(.03,0,.34)],.012,.03,8);p.box('b_red',-.12,.12,-.094,-.088,.05,.24,.004);p.pic('wn1',0,-.0952,.15,.12)
    with p.push((.24,-.02,0),ry=-6):p.rod('b_wht',(0,0,0),(0,0,.42),.010,8);p.push((0,0,.42));p.lathe('b_red',[(.012,0),(.032,.02),(.034,.05),(.026,.08),(.01,.09),(0,.09)],16);p.pop();p.pipe('b_wht',[(0,0,.41),(.06,-.02,.44),(.12,-.04,.30),(.13,-.06,.05)],.009,.06,7)
    p.solid(-.16,.16,-.09,.09,0,.4)
@prop('더미 곁','floor','빈 병과 캔을 담은 비닐봉지, 굴러 나온 병','추정')
def pj_bottle_bag(p):
    bagk(p,'bag_w',0,0,0,.40,.30,12,False)
    for i,(x,y,a) in enumerate(((.02,.02,18),(-.06,.05,-22),(.08,-.03,30))):p.push((x,y,.16),rx=a,ry=a*.6);btl(p,('g_brn','g_grn','g_brn')[i]);p.pop()
    p.push((.30,-.12,.037),rz=35,rx=90);btl(p,'g_brn');p.pop();[p.push((x,y,.033),rz=a,rx=90) .lathe(k,[(0,0),(.028,.0),(.033,.01),(.033,.11),(.027,.12),(0,.118)],14) or p.pop() for x,y,a,k in((-.26,-.10,70,'alu'),(-.18,-.24,10,'x_red'))]
@prop('더미 곁','floor','뒤집어 벽에 기댄 낡은 간판(뒷면 각목)','추정')
def pj_sign_back(p):
    with p.tilt(0,-.24,0,0,-12,0):
        p.box('p_old',-.45,.45,.018,.03,0,1.15,.002);[p.box('w_dk',x-.02,x+.02,-.012,.018,0,1.15,.003) for x in(-.43,0,.43)];[p.box('w_dk',-.41,.41,-.010,.018,z,z+.04,.003) for z in(.05,.55,1.08)];p.pipe('g_blk',[(.2,.0,1.1),(.22,-.02,.7),(.30,-.02,.45),(.24,-.03,.1)],.005,.08,6)
    p.solid(-.45,.45,-.26,0,0,1.1)
@prop('더미 곁','wall','걸어 말리는 걸레와 행주, 빨래집게. 폭 0.8, z=0이 줄','추정')
def pj_rag_line(p):
    for x in(-.40,.40):p.box('rust',x-.012,x+.012,-.10,0,-.01,.01,.002)
    p.wire('b_blu',(-.40,-.09,0),(.40,-.09,0),.03,.003,5,12)
    for i,(x,w,h,m) in enumerate(((-.25,.18,.26,'c_wht'),(-.02,.20,.20,'c_gry'),(.23,.16,.30,'c_wht'))):
        z0=-.026+.10*x*x;a=np.linspace(-w/2,w/2,8);b=np.linspace(0,h,7);X=np.array([[(x+q*(1-.08*t/h),-.09+.012*np.sin(q*50+i*2)*t/h-.004,z0-t-.03*abs(q)*(t/h)) for q in a] for t in b]);N=np.cross(np.gradient(X,axis=1),np.gradient(X,axis=0));N*=-np.sign(N[...,1:2]);N/=np.linalg.norm(N,axis=-1,keepdims=True);[p.grid(m,X+N*.0012*s,N*s,np.stack(np.broadcast_arrays(a[None],b[:,None]),-1)) for s in(1,-1)]
        for s in(-1,1):p.box(('b_red','b_yel','b_grn')[i],x+s*w*.36-.006,x+s*w*.36+.006,-.104,-.080,z0-.035,z0+.018,.002)
@prop('더미 곁','floor','낮은 접이 발판과 위에 둔 화분, 담배꽁초 깡통','추정')
def pj_step(p):
    for x in(-.20,.20):
        for y0,y1 in((-.20,-.08),(.20,.08)):p.rod('alu',(x,y0,0),(x*.92,y1,.45),.012,8)
    p.box('alu',-.21,.21,-.10,.10,.44,.465,.004);p.box('alu',-.20,.20,-.17,-.09,.21,.23,.003);[p.box('b_blk',-.19,.19,-.08+i*.04,-.065+i*.04,.465,.468,0) for i in range(5)];p.push((-.08,0,.466));p.lathe('k_clay:v',[(0,0),(.05,0),(.065,.09),(.072,.09),(.072,.11),(.06,.11),(.056,.09),(0,.09)],20);plantb(p,0,0,.09,.05,.14,16,('leaf1','dry'),.09,5,.6);p.pop();p.push((.10,-.02,.466));p.lathe('alu',[(0,0),(.034,0),(.034,.07),(.031,.07),(.030,.05),(0,.05)],14);[p.rod('x_wht:v',(0,0,.045),(.022*np.cos(a),.022*np.sin(a),.08),.004,5) for a in(0,1.7,4)];p.pop();p.solid(-.22,.22,-.2,.2,0,.47)
