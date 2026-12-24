"""골목 소품 1: 물통, 술 상자, 기름통, 맥주통, 자전거, 자루와 상자, 게시판."""
from pv import *
# ================= 물통과 쓰레기통 (사진: 뚜껑 덮인 파랑·회색·흰 통이 둑을 따라 늘어섬)
def tub(p,m,H_,R,ribs=2,hd=1,r0=.80):
    """둥근 플라스틱 통. 위쪽 테두리 안은 어둡다"""
    n=seg(R);f=lambda t:R*(r0+(1-r0)*t);pr=[(0,.012),(f(0)-.02,.012),(f(0)-.012,0),(f(0),.008)]
    for i in range(ribs):
        t=.62+.13*i;z=H_*t;pr+=[(f(t),z-.012),(f(t)+.007,z-.007),(f(t)+.007,z+.007),(f(t),z+.012)]
    pr+=[(f(.93),H_*.93),(f(.93)+.014,H_*.935),(R+.016,H_-.004),(R+.012,H_),(R+.002,H_),(R-.004,H_-.02),(f(.35)-.006,H_*.35),(0,H_*.35)]
    p.lathe(m,pr,n,hard=40)
    if hd:
        for s in(-1,1):p.pipe(m,[(s*(R-.002),-.06,H_*.87),(s*(R+.045),-.055,H_*.86),(s*(R+.045),.055,H_*.86),(s*(R-.002),.06,H_*.87)],.009,.02,8)
def lid(p,m,R,z=0,kind=0):
    n=seg(R);p.lathe(m,[(R+.004,z-.022),(R+.024,z-.020),(R+.024,z+.004),(R+.012,z+.012),(R*.90,z+.014),(R*.86,z+.030),(R*.45,z+.044),(0,z+.048)],n)
    if kind==0:p.pipe(m,[(-.055,0,z+.040),(-.05,0,z+.078),(.05,0,z+.078),(.055,0,z+.040)],.010,.02,8)
    if kind==1:
        for s in(-1,1):p.box(m,s*(R+.018)-.012,s*(R+.018)+.012,-.045,.045,z-.055,z+.02,.004)
        p.disc(m,(0,0,z+.046),.05,.022,'z')
    if kind==2:p.box(m,-.10,.10,-.022,.022,z+.040,z+.066,.008)
def drum(p,R,H_):p.solid(-R,R,-R,R,0,H_)
@prop('물통','floor','파란 통, 뚜껑과 손잡이. 앞에 "生ごみ" 종이','사진')
def pv_tub_blue(p):tub(p,'b_blu',.60,.245);lid(p,'b_blu',.245,.60);p.lab('tag0',.2145,.18,.30,-112,-72,r1=.2240);drum(p,.25,.62)
@prop('물통','floor','회색 큰 통, 뚜껑이 비뚤게 얹힘','사진')
def pv_tub_gray(p):
    tub(p,'b_gry',.68,.27,3)
    with p.tilt(.05,-.03,.70,20,-7,6):lid(p,'b_lblu',.27,0,2)
    drum(p,.27,.7)
@prop('물통','floor','흰 큰 통, 양쪽 걸쇠로 잠근 뚜껑','사진')
def pv_tub_white(p):tub(p,'b_crm',.74,.30,1);lid(p,'b_wht',.30,.74,1);p.lab('tag3',.2745,.36,.47,-118,-86,r1=.2840);drum(p,.30,.78)
@prop('물통','floor','찌그러진 하늘색 통. 테두리가 휘고 뚜껑이 없어 봉지가 보임','사진')
def pv_tub_dent(p):
    with p.warp(chain(dent((-.16,-.24,.40),.20,(.045,.075,0)),dent((.27,.04,.62),.16,(-.055,0,-.03)),bump(5,.010,5))):tub(p,'b_lblu',.60,.245,2)
    bagk(p,'bag_k',.02,.05,.36,.30,.34,3);drum(p,.24,.6)
@prop('물통','floor','모난 큰 통(90리터쯤), 가운데가 솟은 뚜껑과 옆 손잡이','사진')
def pv_tub_square(p):
    p.rbox('b_blu',.40,.36,0,.62,.05,.52,.46,cap='b');p.rbox('b_blu',.55,.49,.58,.625,.06,e=.008,cap='');p.rbox('b_blk',.50,.44,.60,.605,.05,e=0,cap='t')
    p.loft('b_lblu',[np.c_[rr(w,d,.06),np.full(20,z)] for w,d,z in((.55,.49,.625),(.57,.51,.628),(.57,.51,.655),(.55,.49,.668),(.46,.40,.690),(.42,.36,.692),(.40,.34,.676),(.1,.08,.676))]);p.box('b_blu',-.09,.09,-.018,.018,.67,.700,.006)
    for s in(-1,1):p.box('b_blu',s*.27-.03,s*.27+.03,-.09,.09,.50,.53,.008)
    p.pic('tag1',0,-.2195,.36,.17);p.solid(-.27,.27,-.24,.24,0,.69)
@prop('물통','floor','녹슨 양철 물통, 세로 골과 양철 뚜껑','추정')
def pv_tub_zinc(p):
    n=48;a=np.linspace(0,TAU,n+1)[:-1];w=.006*np.cos(a*24)
    with p.warp(bump(9,.007,5)):
        R=[(.205,0,0),(.21,.01,0),(.212,.05,0),(.214,.08,1),(.238,.46,1),(.240,.50,0),(.246,.505,0),(.246,.525,0),(.240,.53,0),(.236,.52,0),(.22,.2,0)]
        p.loft('zinc',[np.c_[(q+w*k)*np.cos(a),(q+w*k)*np.sin(a),np.full(n,z)] for q,z,k in R],cap='bt')
    with p.tilt(.01,0,.535,40,3,0):p.lathe('zinc',[(.252,-.02),(.258,-.018),(.258,.004),(.22,.012),(.20,.028),(.06,.046),(0,.048)],40);p.pipe('rust',[(-.05,0,.04),(-.045,0,.085),(.045,0,.085),(.05,0,.04)],.006,.02,7)
    for s in(-1,1):p.pipe('rust',[(s*.236,-.05,.40),(s*.275,-.045,.385),(s*.275,.045,.385),(s*.236,.05,.40)],.006,.02,7)
    drum(p,.24,.56)
@prop('물통','floor','검은 봉지가 넘쳐 뚜껑이 들린 회색 통','사진')
def pv_tub_full(p):
    tub(p,'b_gry',.60,.25);bagk(p,'bag_k',-.02,.0,.34,.46,.40,12);bagk(p,'bag_w',.09,-.06,.42,.30,.30,13)
    with p.tilt(-.11,.05,.80,0,14,-24):lid(p,'b_gry',.25,0)
    drum(p,.25,.84)
@prop('물통','floor','겹쳐 놓은 빈 통 셋, 뚜껑은 옆에 기댐','사진')
def pv_tub_nest(p):
    for i,(m,dz) in enumerate((('b_lblu',0),('b_blu',.14),('b_crm',.27))):
        with p.tilt(-.10+i*.006,.004*i,dz,i*50,0,i*.8):tub(p,m,.58,.24)
    with p.tilt(.26,-.02,.262,0,0,75):lid(p,'b_blu',.24,0)
    p.solid(-.35,.36,-.25,.25,0,.85)
@prop('물통','floor','넘어져 누운 파란 통과 떨어진 뚜껑','추정')
def pv_tub_fallen(p):
    with p.tilt(-.30,.04,.266,-14,0,86):tub(p,'b_blu',.60,.245,2)
    with p.tilt(.52,-.18,.034,30,4,2):lid(p,'b_blu',.245,0)
    p.solid(-.32,.33,-.24,.28,0,.48)
@prop('물통','floor','벽돌로 눌러 놓은 낮은 흰 통. 끈으로 감음','추정')
def pv_tub_brick(p):
    tub(p,'b_wht',.46,.25,1);lid(p,'b_gry',.25,.46,3);p.box('k_clay:v',-.10,.11,-.05,.05,.505,.565,.004);p.box('concr',-.03,.17,-.085,.015,.565,.625,.004)
    for s in(-.08,.08):p.pipe('blue_rope',[(s,-.262,.30),(s,-.272,.47),(s*.8,-.12,.56 if 0 else .51),(s*.8,.12,.51),(s,.272,.47),(s,.262,.30)],.005,.03,6)
    drum(p,.25,.62)
@prop('물통','floor','청소용 양동이와 대걸레 짜개, 걸쳐 둔 대걸레','추정')
def pv_mop_bucket(p):
    p.rbox('b_blu',.28,.24,.03,.32,.05,.36,.30,cap='b');p.rbox('b_blu',.38,.32,.30,.325,.06,e=.006,cap='');p.rbox('g_dark',.33,.27,.20,.205,.05,e=0,cap='t');p.rbox('b_yel',.18,.26,.26,.36,.03,.2,.28,e=.004)
    for x in(-.11,.11):
        for y in(-.09,.09):p.torus('rub',(x,y,.022),.014,.009,'x',12,6)
    p.pipe('chrome',[(-.19,0,.31),(-.20,-.10,.42),(.20,-.10,.42),(.19,0,.31)],.004,.05,6);p.rod('w_lt',(.03,.02,.24),(.26,.20,1.28),.012,9)
    for i in range(22):a=i*.7;p.wire('c_wht',(.03,.02,.36),(.03+.075*np.cos(a),.02+.07*np.sin(a),.22+.02*(i%3)),-.02,.006,4,4)
    p.solid(-.2,.2,-.17,.17,0,.4)
@prop('물통','floor','작은 물 뿌리개 통과 바가지(打ち水)','추정')
def pv_ladle_pail(p):
    n=12
    for i in range(n):
        a=TAU*i/n
        with p.push((.142*np.cos(a),.142*np.sin(a),0),rz=np.degrees(a)+90):p.box('w_red' if i%2 else 'w_lt',-.0385,.0385,-.006,.006,0,.24,.002)
    for z in(.05,.18):p.torus('brass',(0,0,z),.151,.004,'z',28,6)
    p.disc('g_dark',(0,0,.17),.137,.002,'z');p.box('w_lt',-.157,-.140,-.03,.03,.20,.34,.004);p.box('w_lt',.140,.157,-.03,.03,.20,.34,.004);p.rod('w_lt',(-.16,0,.32),(.16,0,.32),.011,8)
    with p.tilt(.02,.02,.19,30,-62):p.rod('bamb',(0,0,0),(0,0,.42),.008,8);p.push((0,-.02,-.03),rx=62);p.lathe('w_lt',[(0,0),(.05,0),(.055,.06),(.050,.06),(.046,.01),(0,.01)],18);p.pop()
    drum(p,.15,.33)
@prop('물통','floor','쓰레기봉지 더미에 까마귀 막는 그물을 씌움','사진')
def pv_bags_net(p):
    L=[(-.42,.02,.46,.44,'bag_k'),(.02,-.05,.50,.46,'bag_w'),(.44,.03,.44,.42,'bag_k'),(-.16,.24,.44,.40,'bag_y'),(.24,.26,.42,.44,'bag_k'),(.10,.06,.36,.34,'bag_w')]
    for i,(x,y,w,h,m) in enumerate(L):bagk(p,m,x,y,.34 if i==5 else 0,w,h,40+i)
    f=lambda x,y:max(.012,.60*np.exp(-((x/.72)**4+((y-.10)/.46)**4)*1.1)+.03*np.sin(x*7)*np.cos(y*6))
    for x in np.linspace(-.86,.86,27):p.tube('net',[(x+.01*np.sin(t*9),t,f(x,t)) for t in np.linspace(-.50,.62,13)],.0028,3,False)
    for y in np.linspace(-.50,.62,18):p.tube('net',[(t,y+.01*np.sin(t*8),f(t,y)) for t in np.linspace(-.86,.86,19)],.0028,3,False)
    p.tube('blue_rope',[(.86*np.sign(np.cos(a))*abs(np.cos(a))**.5,.06+.56*np.sign(np.sin(a))*abs(np.sin(a))**.5,.012) for a in np.linspace(0,TAU,41)],.007,6,False);p.solid(-.6,.6,-.3,.45,0,.5)
@prop('물통','floor','병과 캔을 나눠 담는 통 두 개, 투명 봉지를 씌움','추정')
def pv_recycle_pair(p):
    for i,(x,m,t) in enumerate(((-.27,'b_yel','tag2'),(.27,'b_grn','tag2'))):
        with p.push((x,0,0),rz=(-4,6)[i]):
            p.rbox(m,.38,.34,0,.50,.04,.46,.40,cap='b');p.rbox('bag_w',.475,.415,.44,.508,.045,e=.004,cap='');p.rbox('g_dark',.42,.37,.36,.362,.04,e=0,cap='t');p.pic(t,0,-.187,.27,.17)
            for j in range(12):
                u,v=p.r.uniform(-.15,.15),p.r.uniform(-.12,.12)
                with p.tilt(u,v,.40+.03*(j%3),p.r.uniform(0,360),p.r.uniform(30,95)):p.lathe('g_brn' if i==0 and j%2 else 'g_grn' if i==0 else('alu' if j%3 else 'x_red'),[(0,-.06),(.031,-.06),(.031,.05),(.013,.08),(.013,.12),(0,.12)] if i==0 else[(0,-.06),(.028,-.06),(.033,-.05),(.033,.05),(.027,.06),(0,.058)],12)
    p.solid(-.5,.5,-.2,.2,0,.52)
# ================= 술 상자 (20병들이 0.45x0.37x0.31쯤. 흔한 병 상자의 눈대중)
def bc(p,m,k,W=.445,D=.365,H_=.305,n=(5,4),bot=0,z0=0,fill=None):
    """병 상자. 옆면에 손잡이 구멍과 창살"""
    t=.012;y=D/2;x=W/2
    for sx,sy in((-1,-1),(1,-1),(-1,1),(1,1)):p.box(m,sx*x-(.03 if sx>0 else 0),sx*x+(0 if sx>0 else .03),sy*y-(.03 if sy>0 else 0),sy*y+(0 if sy>0 else .03),z0,z0+H_,.004)
    for a,b in((0,.035),(.105,.20),(H_-.035,H_)):
        for s in(-1,1):p.box(m,-x+.03,x-.03,s*y-(t if s>0 else 0),s*y+(0 if s>0 else t),z0+a,z0+b,.003);p.box(m,s*x-(t if s>0 else 0),s*x+(0 if s>0 else t),-y+.03,y-.03,z0+a,z0+b,.003)
    for i in range(1,7):
        for s in(-1,1):u=-x+W*i/7;p.box(m,u-.005,u+.005,s*(y-.010)-.003,s*(y-.010)+.003,z0+.03,z0+.11,0,skip='zZ')
    for s in(-1,1):
        with p.push((0,0,0),rz=0 if s<0 else 180):p.pic(k,0,-y-.0012,z0+.1525,.24,.08)
    p.box(m,-x+.01,x-.01,-y+.01,y-.01,z0+.004,z0+.014,0,skip='xXyY')
    for i in range(1,n[0]):u=-x+W*i/n[0];p.box(m,u-.002,u+.002,-y+.012,y-.012,z0+.014,z0+.16,0,skip='z')
    for j in range(1,n[1]):u=-y+D*j/n[1];p.box(m,-x+.012,x-.012,u-.002,u+.002,z0+.014,z0+.16,0,skip='z')
    if fill is not None:
        for i in range(n[0]):
            for j in range(n[1]):
                if p.r.random()<fill[0]:
                    with p.push((-x+W*(i+.5)/n[0]+p.r.normal(0,.003),-y+D*(j+.5)/n[1],z0+.016),rz=p.r.uniform(0,360)):(btl if fill[1]!='sho' else sho)(p,fill[1],near=i in(0,n[0]-1) or j==0)
def btl(p,g='g_brn',lb=None,near=True,cap=True,s=1.):
    """맥주병 크기 0.29"""
    n=16 if near else 10;p.lathe(g,[(0,.004*s),(.030*s,0),(.0365*s,.008*s),(.0365*s,.150*s),(.032*s,.178*s),(.017*s,.215*s),(.0135*s,.262*s),(.0155*s,.264*s),(.0155*s,.272*s),(.013*s,.276*s)]+([] if cap else[(.008*s,.276*s),(.008*s,.26*s)]),n,hard=50)
    if cap:p.lathe('brass',[(.0165*s,.266*s),(.0165*s,.276*s),(.012*s,.281*s),(0,.282*s)],n)
    p.lab(lb or 'bl8',.0371*s,.050*s,.132*s,-140,-40,'g',6)
def sho(p,g='g_grn',lb='bl0',near=True,h=.395):
    """한 되들이 병"""
    n=20 if near else 12;p.lathe(g if g!='sho' else 'g_grn',[(.044,0),(.0525,.010),(.0525,h*.60),(.046,h*.69),(.021,h*.80),(.0165,h*.945),(.0185,h*.95),(.0185,h*.965),(.016,h*.97)],n,hard=50);p.lathe(('x_wht','x_red','brass')[int(p.r.integers(3))],[(.0195,h*.955),(.0195,h*.99),(.016,h),(0,h)],n);p.lab(lb,.0531,h*.14,h*.52,-150,-30,'g',10)
@prop('술상자','floor','노란 맥주 상자, 빈 병이 군데군데','사진')
def pv_crate_yel(p):bc(p,'b_yel','cr0',fill=(.75,'g_brn'));p.solid(-.225,.225,-.185,.185,0,.32)
@prop('술상자','floor','비뚤게 쌓은 노란 상자 넷','사진')
def pv_crate_stack4(p):
    for i,(a,m) in enumerate(((0,'b_yel'),(5,'b_yel'),(-3,'b_yel'),(11,'b_yel'))):
        with p.push((.012*(i%2),.01*(i%3),i*.309),rz=a):bc(p,m,'cr1' if i==1 else 'cr0',fill=(.8,'g_brn') if i==3 else None)
    p.solid(-.24,.24,-.2,.2,0,1.25)
@prop('술상자','floor','빨강과 파랑 상자를 엇갈려 쌓고 위에 병을 몇 개 세움','사진')
def pv_crate_mix(p):
    bc(p,'b_red','cr1');
    with p.push((.03,-.01,.309),rz=90):bc(p,'b_blu','cr3')
    p.box('card',-.17,.18,-.2,.18,.614,.620,.001)
    for x,y,g,k in((-.09,-.08,'g_grn','bl0'),(.05,-.03,'g_brn','bl2'),(-.02,.09,'g_clr','bl6'),(.12,.10,'g_grn','bl1')):
        with p.push((x,y,.62),rz=p.r.uniform(-30,30)):sho(p,g,k)
    p.solid(-.23,.23,-.23,.23,0,.65)
@prop('술상자','floor','옆으로 세운 상자를 선반처럼 씀. 안에 걸레와 세제','추정')
def pv_crate_side(p):
    with p.push((0,-.0,.2225),ry=90):
        with p.push((0,0,-.0),rx=0):bc(p,'b_red','cr1',n=(1,1))
    p.box('w_pl',-.20,.20,-.20,.20,.447,.462,.003)
    with p.push((-.08,0,.462)):p.lathe('b_grn',[(.03,0),(.034,.01),(.034,.15),(.014,.18),(.014,.20),(0,.20)],16)
    p.rbox('b_wht',.10,.06,.462,.62,.015,e=.004)
    with p.warp(bump(3,.02,14)):p.rbox('c_gry',.16,.12,.462,.50,.03)
    p.solid(-.17,.17,-.2,.2,0,.47)
@prop('의자','floor','맥주 상자 둘에 방석을 얹은 걸상','추정')
def pv_crate_seat(p):
    bc(p,'b_yel','cr0');
    with p.warp(lambda V:V-np.c_[V[:,0]*0,V[:,0]*0,.018*np.exp(-(V[:,0]**2+V[:,1]**2)/.02)*(V[:,2]>.33)]):p.rbox('c_red',.42,.36,.305,.365,.06,e=.024,n=5)
    p.torus('rope',(0,0,.335),.0,.0,'z',8,3) if 0 else None;p.solid(-.225,.225,-.185,.185,0,.36)
@prop('의자','floor','상자 넷 위에 널판을 걸친 긴 걸상','추정')
def pv_crate_bench(p):
    for x in(-.55,.55):
        with p.push((x,0,0),rz=90):bc(p,'b_blu' if x<0 else 'b_red','cr3' if x<0 else 'cr1')
    p.box('w_pl',-.80,.80,-.165,-.005,.305,.337,.004);p.box('w_raw',-.78,.82,.002,.16,.305,.335,.004);p.solid(-.8,.8,-.18,.18,0,.34)
@prop('술상자','floor','한 되 병 여섯이 든 초록 상자','사진')
def pv_crate_sake(p):
    bc(p,'b_grn','cr2',.40,.28,.30,(3,2))
    for i in range(6):
        with p.push((-.133+(i%3)*.133,-.07+(i//3)*.14,.016),rz=p.r.uniform(-60,60)):sho(p,('g_grn','g_brn','g_clr')[i%3],f'bl{(i*5)%8}')
    p.solid(-.2,.2,-.14,.14,0,.4)
@prop('술상자','floor','우산과 신문을 꽂아 둔 상자','사진')
def pv_crate_umb(p):
    bc(p,'b_blk','cr3',n=(3,2))
    for i,(k,h) in enumerate((('g_clr',1),('b_navy',1),('c_red',0),('b_blk',1),('g_clr',1))):umb(p,-.15+i*.075,-.05+.05*(i%3),.02,p.r.uniform(-9,9),p.r.uniform(-12,12),k,.84,h)
    p.solid(-.22,.22,-.18,.18,0,.45)
@prop('술상자','floor','접이식 파란 운반 상자를 포개고 맨 위는 접음','사진')
def pv_container_blue(p):
    z=0
    for i in range(3):
        h=.24
        with p.push((.008*i,.006*i,z),rz=(0,2,-3)[i]):
            p.box('b_blu',-.25,.25,-.17,.17,0,h,.006,skip='Z');p.box('b_blk',-.235,.235,-.155,.155,h-.03,h-.028,0,skip='xXyYz')
            for s in(-1,1):
                for u in np.linspace(-.2,.2,6):p.box('b_lblu',u-.005,u+.005,s*.173-.004,s*.173+.004,.02,h-.04,.002)
                p.box('b_lblu',-.255,.255,s*.172-.006,s*.172+.006,h-.032,h,.003);p.box('b_lblu',s*.253-.006,s*.253+.006,-.175,.175,h-.032,h,.003);p.box('g_dark',s*.2505-.001,s*.2505+.001,-.05,.05,h-.075,h-.045,0)
        z+=h-.008
    for j in range(2):p.box('b_lblu',-.25,.25,-.17,.17,z+j*.045,z+j*.045+.04,.006)
    p.solid(-.26,.26,-.18,.18,0,.8)
@prop('술상자','floor','스티로폼 생선 상자 더미. 테이프와 얼음물 자국','사진')
def pv_styro_stack(p):
    z=0
    for i,(w,d,h,a) in enumerate(((.58,.38,.24,0),(.54,.36,.20,4),(.46,.32,.18,-7))):
        with p.push((0,.01*i,z),rz=a):
            p.rbox('styro',w-.03,d-.03,0,h-.04,.02,w-.01,d-.01,e=.004);p.rbox('styro',w,d,h-.038,h,.02,e=.006);p.box('x_tape',-.026,.026,-d/2-.002,d/2+.002,h-.001,h+.001,0);p.box('x_tape',-.026,.026,-d/2-.0015,-d/2+.004,h-.12,h+.0005,0)
            if i!=1:p.pic('tag1' if i else 'cb3',(.14,0,-.12)[i],-d/2+.0045,h*.45,.17,.10)
        z+=h
    p.solid(-.29,.29,-.2,.2,0,z)
@prop('술상자','floor','뚜껑을 연 스티로폼 상자. 얼음과 배추','추정')
def pv_styro_open(p):
    w,d,h=.60,.40,.28
    for s in(-1,1):p.box('styro',-w/2,w/2,s*(d/2-.0125)-.0125,s*(d/2-.0125)+.0125,0,h,.004);p.box('styro',s*(w/2-.0125)-.0125,s*(w/2-.0125)+.0125,-d/2+.02,d/2-.02,0,h,.004)
    p.box('bag_w',-w/2+.02,w/2-.02,-d/2+.02,d/2-.02,.15,.16,0,skip='xXyYz')
    for i in range(5):
        with p.push((-.2+i*.1,.03*(-1)**i,.17),rz=i*40),p.warp(bump(i,.018,16)):p.lathe('f_cab',[(0,-.05),(.05,-.04),(.075,0),(.06,.05),(.02,.075),(0,.078)],16)
    with p.tilt(.0,d/2+.05,.17,0,-14):p.rbox('styro',w,.05,-.17,.22,.012,e=.005)
    p.solid(-.3,.3,-.2,.25,0,.3)
@prop('술상자','floor','젖어 내려앉은 골판지 상자 셋. 채소 이름','추정')
def pv_carton_stack(p):
    for i,(x,y,z,w,d,h,a,k) in enumerate(((-.0,0,0,.46,.34,.30,2,'cb0'),(.02,.01,.29,.42,.32,.26,-5,'cb1'),(-.03,0,.545,.36,.28,.20,9,'cb3'))):
        with p.push((x,y,z),rz=a),p.warp(chain(bump(20+i,.008,6),lambda V,h=h:V-np.c_[0*V[:,:2],.02*(V[:,2]/h).clip(0,1)*(1-(V[:,0]/.2)**2).clip(0,1)])):
            p.box('card',-w/2,w/2,-d/2,d/2,0,h,.004);p.box('x_tape',-w/2-.001,w/2+.001,-.024,.024,h,h+.0012,0);p.pic(k,0,-d/2-.0015,h*.5,.27,.153,div=(3,2))
            p.box('g_dark',-w/2-.001,-w/2+.001,-.045,.045,h*.66,h*.66+.03,0)
    p.solid(-.23,.23,-.17,.17,0,.74)
@prop('술상자','floor','끈으로 묶어 세워 둔 납작한 골판지 묶음','추정')
def pv_carton_flat(p):
    with p.tilt(0,.04,0,0,-9):
        for i in range(9):h,w=p.r.uniform(.62,.86),p.r.uniform(.46,.60);u=p.r.uniform(-.03,.03);p.box('card',u-w/2,u+w/2,i*.011-.05,i*.011-.043,0,h,0);p.pic('cb%d'%(i%4),u,-.0505,h*.6,.25) if i==0 else None
        for x in(-.12,.13):
            p.box('x_wht',x-.004,x+.004,-.054,-.051,0,.70,0);p.box('x_wht',x-.004,x+.004,-.05,.05,.86,.863,0) if 0 else None
        p.box('x_wht',-.31,.31,-.0545,-.0515,.30,.306,0)
    p.solid(-.3,.3,-.06,.16,0,.8)
@prop('술상자','floor','상자를 실은 손수레(접는 손잡이)','추정')
def pv_handcart(p):
    p.box('alu',-.22,.22,-.30,.02,.06,.07,.003)
    for x in(-.18,.18):p.torus('rub',(x,.05,.065),.048,.017,'x',20,8);p.disc('b_gry',(x-.012,.05,.065),.034,.024,'x')
    p.pipe('alu',[(-.17,.04,.07),(-.17,.12,1.02),(.17,.12,1.02),(.17,.04,.07)],.011,.06,8)
    for z in(.35,.68):p.rod('alu',(-.17,.04+.08*z,z),(.17,.04+.08*z,z),.008,8)
    with p.push((0,-.14,.07),rz=90):bc(p,'b_yel','cr0',.36,.30,.28)
    p.rbox('styro',.30,.34,.352,.55,.02,e=.005) if 0 else None
    with p.push((0,-.14,.352)):p.box('card',-.16,.16,-.15,.14,0,.24,.003);p.pic('cb2',0,-.1515,.12,.22)
    for z in(.30,.52):p.pipe('b_red:v',[(-.17,.075,z),(-.172,-.295,z),(.172,-.295,z),(.17,.075,z)],.004,.02,5)
    p.solid(-.22,.22,-.3,.13,0,.65)
# ================= 기름통(一斗缶, 0.238 x 0.238 x 0.35)
def can18(p,m,k,op=0,w=.238,h=.349,seed=0,rot=0):
    """네모난 기름통. 옆면에 눌린 네모와 위아래 테"""
    a=w/2
    def body(q):
        q.box(m,-a,a,-a,a,.008,h-.006,.006,skip='Z' if op else '');[q.rbox('zinc',w+.006,w+.006,z,z+.009,.008,e=.002,cap='',n=2) for z in(0,h-.010)]
        for r_ in range(4):
            with q.push(rz=r_*90):
                for z0,z1 in((.03,.045),(h-.05,h-.035)):q.box(m,-a+.02,a-.02,-a-.003,-a+.001,z0,z1,.002,skip='Y')
        if not op:q.disc('zinc',(.06,.06,h-.004),.022,.012,'z');q.pipe('rust',[(-.06,0,h-.006),(-.05,0,h+.022),(.03,0,h+.022),(.04,0,h-.006)],.0025,.01,5)
        else:q.box('rust',-a+.004,a-.004,-a+.004,a-.004,h*op,h*op+.002,0,skip='xXyYz')
    if seed:
        with p.warp(chain(dent((-.08,-.12,.2),.12,(.012,.035,0)),bump(seed,.006,8))):body(p);p.pic(k,0,-a-.0022,h*.52,.16,div=(5,4)) if k else None
    else:body(p);p.pic(k,0,-a-.0022,h*.52,.16) if k else None
@prop('기름통','floor','식용유 네모 깡통 한 개, 옆이 찌그러짐','추정')
def pv_can18(p):can18(p,'p_yel','en3' if 0 else 'cr3',seed=4);p.solid(-.12,.12,-.12,.12,0,.35)
@prop('기름통','floor','네모 깡통 다섯을 쌓음. 색과 녹이 다름','추정')
def pv_can18_pile(p):
    for x,y,z,a,m,k,s in((-.13,0,0,2,'zinc','kegl',2),(.13,.01,0,-4,'p_grn','cr2',0),(-.13,.26,0,0,'rust',None,5),(.12,.26,0,6,'p_yel','cr0',0),(-.02,.06,.352,14,'p_crm','cr1',7)):
        with p.push((x,y-.13,z),rz=a):can18(p,m,k,seed=s)
    p.solid(-.26,.26,-.26,.26,0,.36)
@prop('기름통','floor','위를 딴 깡통 재떨이. 모래와 꽁초','추정')
def pv_can18_ash(p):
    can18(p,'rust',None,.80,seed=11);p.pic('wn1',0,-.1235,.18,.12);p.disc('concr',(0,0,.283),.1,.004,'z',12)
    for i in range(16):
        with p.tilt(p.r.uniform(-.08,.08),p.r.uniform(-.08,.08),.288,p.r.uniform(0,360),p.r.uniform(20,88)):p.rod('butt' if i%2 else 'x_wht',(0,0,0),(0,0,p.r.uniform(.02,.04)),.004,6)
    p.solid(-.12,.12,-.12,.12,0,.35)
@prop('기름통','floor','빗자루와 쓰레받기를 꽂은 깡통','추정')
def pv_can18_broom(p):
    can18(p,'p_blu','cr3',.3)
    with p.tilt(-.03,.03,.10,0,-5,-6):
        p.rod('bamb',(0,0,0),(0,0,.95),.011,8)
        for i in range(40):a=p.r.uniform(0,TAU);q=p.r.uniform(.02,.10);p.tube('dry',[(0,0,.93),(q*.4*np.cos(a),q*.4*np.sin(a),1.05),(q*np.cos(a),q*np.sin(a),1.30+p.r.uniform(-.06,.05))],.0028,3,False)
        p.torus('rope',(0,0,.96),.013,.004,'z',12,5)
    with p.tilt(.05,-.05,.10,20,0,8):p.rod('b_red',(0,0,.0),(0,0,.52),.009,8);p.box('b_red',-.11,.11,-.012,-.004,.50,.72,.003);p.box('b_red',-.11,.11,-.05,-.008,.50,.508,.002)
    p.solid(-.12,.12,-.12,.12,0,.35)
# ================= 맥주통, 가스통
def keg(p,z=0,m='sus_g',h=.40,R=.145):
    with p.push((0,0,z)):
        p.lathe(m,[(R*.86,.012),(R*.96,0),(R,.008),(R,.030),(R*.95,.045),(R*.97,.075),(R*1.02,.10),(R*1.02,.112),(R*.99,.125),(R*.99,h*.62),(R*1.02,h*.65),(R*1.02,h*.68),(R*.97,h*.74),(R*.93,h*.80),(R*.60,h*.86),(.035,h*.875),(.035,h*.90),(.026,h*.905),(.026,h*.93),(0,h*.93)],28,hard=40)
        a=np.radians(np.linspace(0,360,29));p.lathe(m,[(R*.95,h*.76),(R*.97,h*.99),(R*.94,h),(R*.91,h*.99),(R*.89,h*.78)],28,hard=40)
        for s in(0,180):
            with p.push(rz=s):p.box('g_dark',-.05,.05,-R*.985,-R*.95,h*.86,h*.935,.004)
@prop('맥주통','floor','스테인리스 생맥주통 한 개','사진')
def pv_keg(p):keg(p,h=.52,R=.15);p.lab('kegl',.1492,.20,.31,-115,-65,'g');drum(p,.15,.52)
@prop('맥주통','floor','맥주통 셋, 하나는 위에 얹음','추정')
def pv_keg_three(p):
    for x,y,z,h in((-.16,0,0,.40),(.16,.02,0,.40),(-.02,.03,.40,.40)):
        with p.push((x,y,0),rz=p.r.uniform(0,90)):keg(p,z,('sus_g','sus')[x>0],h);p.lab('kegl',.1445,z+.15,z+.235,-130+x*60,-86+x*60,'g')
    p.solid(-.31,.31,-.15,.17,0,.42)
@prop('맥주통','floor','맥주통과 탄산가스통, 굽은 호스와 압력계','추정')
def pv_keg_co2(p):
    with p.push((-.12,0,0)):keg(p,h=.52);p.lathe('chrome',[(.028,.48),(.028,.55),(.018,.56),(.018,.62),(0,.62)],14);p.rod('g_blk',(0,0,.60),(.09,-.05,.63),.008,8);p.lab('kegl',.1445,.20,.29,-120,-74,'g')
    with p.push((.15,.02,0)):p.lathe('p_grn',[(.05,.006),(.066,0),(.070,.01),(.070,.50),(.055,.55),(.026,.575),(.026,.60),(0,.60)],22);p.box('brass',-.018,.018,-.018,.018,.60,.66,.004);p.disc('x_wht',(-.03,-.018,.655),.024,.012);p.disc('chrome',(0,0,.66),.024,.012,'z',10)
    p.pipe('g_blk',[(.13,-.02,.64),(.05,-.12,.72),(-.04,-.06,.70),(-.10,0,.61)],.006,.06,7);p.pipe('g_clr',[(-.12,0,.62),(-.12,.02,.78),(-.24,.10,.70),(-.27,.14,.02)],.006,.07,7)
    with p.push((-.12,0,0)):drum(p,.15,.52)
    p.solid(.08,.22,-.05,.09,0,.6)
def lpg(p,h=1.18,R=.155,m='p_gry'):
    p.lathe('rust',[(R*.82,.0),(R*.84,.0),(R*.84,.06),(R*.80,.075)],26);p.lathe(m,[(R*.75,.045),(R*.93,.07),(R,.12),(R,h*.80),(R*.93,h*.86),(R*.68,h*.905),(.04,h*.925),(.04,h*.94),(0,h*.94)],26,hard=50);p.box('brass',-.02,.02,-.02,.02,h*.93,h*.985,.004);p.disc('p_red',(0,0,h*.985),.028,.014,'z',9);p.lathe(m,[(R*.52,h*.87),(R*.56,h*1.0),(R*.53,h*1.0),(R*.49,h*.87)],22,arc=(-40,220));p.lab('wn6',R+.001,h*.50,h*.63,-112,-66)
@prop('맥주통','floor','LP 가스통 둘, 사슬로 묶고 조정기와 고무 호스','추정')
def pv_lpg_pair(p):
    for x,m in((-.18,'p_gry'),(.18,'p_old')):
        with p.push((x,0,0),rz=x*30):lpg(p,1.18 if x<0 else 1.14,m=m)
    p.pipe('b_org:v',[(-.18,-.02,1.14),(-.12,-.10,1.24),(0,.08,1.32),(.0,.155,1.34)],.007,.08,7);p.pipe('b_org:v',[(.18,-.02,1.10),(.12,-.08,1.22),(.05,.08,1.30),(.0,.155,1.34)],.007,.08,7);p.disc('p_gry',(0,.16,1.34),.05,.05);p.rod('p_yel',(.0,.15,1.34),(.0,.15,1.6),.011,8)
    for z in(.42,.86):
        n=46
        for i in range(n):
            u=-.36+.72*i/(n-1);y=-.158 if abs(abs(u)-.18)<.05 else -.158+min(.09,((abs(abs(u)-.18)-.05)*.75));y=min(y,.10)
            with p.push((u,y,z-.012*np.sin(np.pi*(i%23)/22)),rx=90*(i%2)):p.torus('rust',(0,0,0),.0085,.0022,'z',8,4)
    p.solid(-.34,.34,-.16,.16,0,1.2)
# ================= 자전거: +x가 앞. 바퀴 26인치(바깥지름 0.66)
def wheel(p,x,R,sp=28,flat=0,rim='alu',ti='rub'):
    with p.push((x,0,R)):
        wf=(lambda V:np.c_[V[:,0],V[:,1]*(1+1.2*np.exp(-((V[:,2]+R)/.03)**2)),np.maximum(V[:,2],-R+.022)]) if flat else(lambda V:V)
        with p.warp(wf) if flat else p.push():p.torus(ti,(0,0,0),R-.018,.018,'y',36,8)
        p.torus(rim,(0,0,0),R-.044,.010,'y',36,6);p.rod('chrome',(0,-.05,0),(0,.05,0),.007,8);p.disc('alu',(0,.03,0),.020,.060,n=12)
        for i in range(sp):a=TAU*i/sp;b=a+(.5 if i%2 else -.5);s=.026*(1 if i%4<2 else -1);p.tube('chrome',[(.018*np.cos(b),s,.018*np.sin(b)),((R-.05)*np.cos(a),0,(R-.05)*np.sin(a))],.0011,3,False)
def fender(p,m,x,R,a0,a1,w=.028):
    a=np.radians(np.linspace(a0,a1,16));q=np.linspace(-1,1,5);r=R+.016+.012*(1-q**2)
    for sg in(1,-1):
        X=np.array([[(x+(k-(sg<0)*.002)*np.cos(t),w*u,R+(k-(sg<0)*.002)*np.sin(t)) for u,k in zip(q,r)] for t in a]);N=np.array([[(np.cos(t)*sg,.6*u*sg,np.sin(t)*sg) for u in q] for t in a]);p.grid(m,X,N,np.stack(np.broadcast_arrays(q[None]*w,a[:,None]*R),-1))
def lattice(p,m,x0,x1,w0,w1,z0,z1,nx=8,nz=5,r=.0018):
    """철망 바구니. 아래는 w0, 위는 w1"""
    f=lambda t:np.array([(x0+(1-t)*.03,-(w0+(w1-w0)*t)/2),(x1,-(w0+(w1-w0)*t)/2),(x1+t*.03,(w0+(w1-w0)*t)/2),(x0+(1-t)*.03,(w0+(w1-w0)*t)/2)])
    for i in range(nz):t=i/(nz-1);q=f(t);[p.rod(m,(*q[j],z0+(z1-z0)*t),(*q[(j+1)%4],z0+(z1-z0)*t),r*(2 if i==nz-1 else 1),5 if i==nz-1 else 3,False) for j in range(4)]
    a,b=f(0),f(1)
    for j in range(4):
        for i in range(nx):u=i/nx;A=a[j]+(a[(j+1)%4]-a[j])*u;B=b[j]+(b[(j+1)%4]-b[j])*u;p.rod(m,(*A,z0),(*B,z1),r,3,False)
    for i in range(nx+1):u=i/nx;p.rod(m,(*(a[0]+(a[1]-a[0])*u),z0),(*(a[3]+(a[2]-a[3])*u),z0),r,3,False)
def bike(p,m='p_blk',kind='mama',basket=1,rack=1,flat=0,box=0,child=0,steer=12,R=.33,old=0,front=True,lean=-6):
    """원점은 두 바퀴 사이 바닥. 받침다리로 조금 기울어 선다"""
    wb=1.10 if R>.3 else .98;xr,xf=-wb*.47,wb*.53;met='rust' if old else 'chrome'
    with p.push(rx=lean):
        wheel(p,xr,R,28,flat,'rust' if old else 'alu');fender(p,met if kind!='sport' else 'g_blk',xr,R,20,215)
        bb=V3(xr+.44,0,.27);hd=V3(xf-.20,0,.86 if R>.3 else .74);h0=V3(xf-.145,0,.62 if R>.3 else .50);st=V3(xr+.27,0,.74 if R>.3 else .62)
        if kind=='mama':p.pipe(m,[hd*.35+h0*.65,(xr+.62,0,.40),bb],.017,.12,10);p.pipe(m,[h0,(xr+.64,0,.32),bb],.014,.12,10)
        elif kind=='sport':p.rod(m,h0,bb,.018,12);p.rod(m,st+V3(.01,0,-.06),hd+V3(.02,0,-.05),.015,12)
        else:p.pipe(m,[h0,(xr+.52,0,.33),bb],.024,.08,10)
        p.rod(m,bb,st,.016,12);p.rod(m,h0+V3(.012,0,-.05),hd+V3(-.012,0,.03),.020,12);p.disc(m,bb+V3(0,.034,0),.024,.068)
        for s in(-1,1):p.rod(m,(xr,s*.055,R),bb+V3(-.03,s*.03,0),.008,8);p.rod(m,(xr,s*.055,R),st+V3(-.0,s*.02,-.09),.007,8)
        p.rod('chrome',st,st+V3(-.035,0,.13),.012,10);sx=st+V3(-.05,0,.15)
        with p.push(sx),p.warp(lambda V:V+np.c_[0*V[:,0],V[:,1]*(-.62*(V[:,0]>.0)*(V[:,0].clip(0,.13)/.13)),.012*np.cos(V[:,0]*14)]):p.rbox('v_brn' if old else 'v_blk',.25,.17,-.02,.05,.07,e=.02,n=6)
        if kind=='mama':p.torus(met,sx+V3(-.05,-.05,-.03),.022,.004,'z',12,5);p.torus(met,sx+V3(-.05,.05,-.03),.022,.004,'z',12,5)
        # 크랭크, 발판, 체인 덮개
        p.disc(met,bb+V3(0,-.045,0),.075,.004);p.box('b_blk' if kind!='mama' else m,xr-.03,bb[0]+.09,-.062,-.050,.235,.345,.012) if kind!='sport' else p.torus('rub',bb+V3(0,-.048,0),.075,.004,'y',24,4)
        for s,a in((-1,-35),(1,145)):q=bb+V3(.165*np.cos(np.radians(a)),s*.075,.165*np.sin(np.radians(a)));p.rod(met,bb+V3(0,s*.066,0),q,.008,8);p.box('rub',q[0]-.045,q[0]+.045,min(q[1],q[1]+s*.085),max(q[1],q[1]+s*.085),q[2]-.011,q[2]+.011,.004)
        if front:
            with p.push((h0[0],0,0),rz=steer):
                o=h0[0];f=xf-o;p.push((f,0,0));wheel(p,0,R,28,0,'rust' if old else 'alu');fender(p,met if kind!='sport' else 'g_blk',0,R,-10,150);p.pop()
                for s in(-1,1):p.pipe(m if kind!='mama' else met,[(f,s*.052,R),(f-.045,s*.050,R+.16),(.012,s*.038,h0[2]-.06)],.009,.10,9)
                p.box(met,-.01,.035,-.05,.05,h0[2]-.075,h0[2]-.05,.006);t=hd[0]-o;z=hd[2];p.rod(met,(t,0,z),(t-.02,0,z+.13),.011,10);z+=.12;t-=.02
                p.pipe(met,[(t-.20,-.27,z+.04),(t-.06,-.25,z+.07),(t+.05,-.05,z),(t+.05,.05,z),(t-.06,.25,z+.07),(t-.20,.27,z+.04)] if kind!='sport' else[(t-.02,-.29,z),(t+.02,-.05,z),(t+.02,.05,z),(t-.02,.29,z)],.011,.09,9)
                for s in(-1,1):
                    a,b=(V3(t-.21,s*.272,z+.038),V3(t-.10,s*.258,z+.060)) if kind!='sport' else(V3(t-.021,s*.30,z),V3(t-.012,s*.19,z));p.rod('g_blk',a,b,.0165,10);p.pipe(met,[b+V3(0,0,-.01),b+V3(.03,s*.0,-.03),a+V3(.02,0,-.045)],.004,.02,5);p.pipe('g_blk',[b+V3(.02,-s*.01,-.01),(t+.10,s*.09,z+.02),(t+.07,s*.02,z-.18),(.02,s*.02,h0[2]-.02)],.0028,.08,5)
                p.lathe(met,[(.0,0)],8) if 0 else None;p.push((t-.05,-.17,z+(.075 if kind!='sport' else .013)));p.lathe('chrome',[(.022,0),(.022,.010),(.014,.020),(0,.023)],14);p.pop()
                if basket:
                    bx=f-.17;lattice(p,'g_blk' if basket==1 else 'sus',bx+.02,bx+.27,.24,.36,z-.27,z-.03);p.rod(met,(bx+.05,-.09,z-.27),(f,-.06,R),.004,5);p.rod(met,(bx+.05,.09,z-.27),(f,.06,R),.004,5)
                    if basket==1:p.rbox('c_gry',.20,.24,z-.26,z-.12,.04) if 0 else None
                with p.push((f-.03,.075,R+.10),rz=90):p.disc('b_blk',(0,0,0),.028,.05);p.disc('g_clr',(0,-.05,0),.026,.004)
        else:p.rod(m,(xf,.05,.03),h0,.010,8);p.rod(m,(xf,-.05,.03),h0+V3(0,-.03,0),.010,8)
        if rack:
            z=2*R+.045
            for y in(-.055,0,.055):p.rod(met,(xr-.20,y,z),(xr+.17,y,z),.005,6)
            for x in(-.19,-.05,.14):p.rod(met,(xr+x,-.06,z),(xr+x,.06,z),.005,6)
            for s in(-1,1):p.rod(met,(xr,s*.062,R),(xr-.13,s*.06,z),.005,6);p.rod(met,(xr,s*.062,R),(xr+.10,s*.06,z),.004,6)
            p.box('x_red',xr-.225,xr-.212,-.03,.03,z-.05,z-.02,.003)
        if box:p.rbox('b_red' if box==1 else 'b_blu',.36,.34,2*R+.06,2*R+.34,.03,.38,.36);p.rbox('b_red' if box==1 else 'b_blu',.40,.38,2*R+.33,2*R+.38,.03,e=.012);p.push((xr,0,0)) if 0 else None
        if child:
            z=2*R+.06
            with p.push((xr-.01,0,z)):p.rbox('b_gry',.26,.26,0,.12,.05,.30,.30);p.box('b_gry',-.17,-.13,-.15,.15,.08,.46,.016);p.rbox('v_blk',.20,.22,.12,.15,.04);p.box('v_blk',-.128,-.112,-.10,.10,.18,.40,.008);[p.box('b_gry',-.12,.10,s*.15-.012,s*.15+.012,.12,.24,.010) for s in(-1,1)];p.pipe('g_blk',[(.09,-.15,.22),(.16,-.12,.26),(.16,.12,.26),(.09,.15,.22)],.011,.05,8)
        # 받침다리, 자물쇠
        for s in(-1,1) if kind=='mama' else(1,):p.pipe(met,[(xr,s*.06,R-.01),(xr+.03,s*.11,.03),(xr+.05,s*.13,.012)],.007,.02,7)
        p.torus('g_blk',(xr,.0,R),R-.02,.0,'y',3,3) if 0 else None;p.torus(met,(xr+.17,0,2*R-.12),.042,.005,'x',18,6)
    p.solid(xr-R,xf+R,-.18,.18,0,.95)
@prop('자전거','floor','검은 생활 자전거, 앞 바구니와 뒤 짐받이. 길이 1.8, +x가 앞','사진')
def pv_bike_black(p):bike(p)
@prop('자전거','floor','은색 자전거, 뒤에 빨간 배달 상자','추정')
def pv_bike_deliver(p):
    bike(p,'p_gry',basket=2,box=0,steer=-20)
    with p.push(rx=-6),p.push((-.517,0,.72)):p.rbox('b_red',.36,.36,0,.30,.03,.38,.38);p.rbox('b_red',.40,.40,.30,.35,.04,e=.014);p.pic('bl8',0,-.1945,.16,.12,.16,'g');p.box('chrome',-.03,.03,-.206,-.196,.27,.32,.004)
@prop('자전거','floor','오래 버려진 녹슨 자전거. 바람 빠진 뒷바퀴, 경고 딱지','추정')
def pv_bike_rust(p):
    bike(p,'rust',basket=2,flat=1,old=1,steer=38,lean=-9)
    with p.push(rx=-9):p.pic('bike',-.165,-.0175,.52,.10,rz=0)
    plantb(p,-.45,.05,0,.18,.30,26,('leaf1','dry'),.11,5)
@prop('자전거','floor','아이 태우는 자리를 얹은 자전거','추정')
def pv_bike_child(p):bike(p,'p_navy',child=1,steer=18)
@prop('자전거','floor','작은 바퀴 접이식 자전거(20인치)','추정')
def pv_bike_fold(p):bike(p,'p_yel',kind='fold',basket=0,rack=1,R=.245,steer=-15)
@prop('자전거','floor','일자 손잡이 자전거, 안장에 비닐봉지를 씌움','추정')
def pv_bike_sport(p):
    bike(p,'p_teal',kind='sport',basket=0,rack=0,steer=8)
    with p.push(rx=-6),p.push((-.297,0,.86)),p.warp(bump(4,.010,18)):p.rbox('bag_w',.30,.215,-.012,.09,.09,e=.03,n=6)
# ================= 게시판
def sheets(p,y,x0,x1,z0,z1,n,seed,w=.155,pins=True):
    """종이를 겹쳐 붙인다. 모서리가 들린다"""
    r=np.random.default_rng(seed);ks=r.permutation(12)
    for i in range(n):
        s=w*r.uniform(.85,1.2);h=s*1.45;x=r.uniform(x0+s/2,x1-s/2) if n>8 else x0+(x1-x0)*((i%max(1,(n+1)//2))+.5)/max(1,(n+1)//2)+r.normal(0,.012);z=r.uniform(z0+h/2,z1-h/2) if n>8 else z0+(z1-z0)*(.27 if i>=(n+1)//2 else .74)+r.normal(0,.015);lift=r.uniform(.002,.02);yy=y-.0015-.0006*i
        with p.push((x,yy,z),rx=0),p.push(ry=r.normal(0,2.2)),p.warp(lambda V,L=lift,s=s,h=h:V-np.c_[0*V[:,0],L*((V[:,0]/s+.5).clip(0,1)*(.5-V[:,2]/h).clip(0,1))**2,0*V[:,0]]):p.pic(f'po{ks[i%12]}',0,0,0,s,h,div=(4,5))
        if pins:p.disc(('x_red','x_yel','x_wht')[i%3],(x,yy-.001,z+h/2-.010),.005,.005,n=8)
@prop('게시판','floor','다리 달린 초록 게시판, 검은 테와 처마. 폭 1.5','사진')
def pv_board_green(p):
    for x in(-.72,.72):p.box('p_blk',x-.03,x+.03,-.03,.03,0,1.92,.004)
    p.panel('p_grn',-.69,.69,.82,1.76,0);p.box('p_grn',-.69,.69,.004,.02,.82,1.76,0,skip='yxXzZ');[p.box('p_blk',*q,.003) for q in((-.75,.75,-.035,.03,.76,.82),(-.75,.75,-.035,.03,1.76,1.83))];p.box('p_blk',-.80,.80,-.12,.06,1.90,1.925,.004);sheets(p,0,-.62,.62,.86,1.72,7,3,.17);p.box('p_blk',-.008,.008,-.012,0,.82,1.76,.002);p.solid(-.78,.78,-.04,.04,0,1.9)
@prop('게시판','wall','벽에 건 유리문 게시판, 알루미늄 테. 폭 0.9','추정')
def pv_board_case(p):
    p.panel('w_lt',-.43,.43,-.31,.31,-.012);sheets(p,-.012,-.40,.40,-.28,.28,5,8,.14)
    for a in((-.45,.45,-.06,0,-.335,-.31),(-.45,.45,-.06,0,.31,.335),(-.45,-.425,-.06,0,-.31,.31),(.425,.45,-.06,0,-.31,.31),(-.012,.012,-.06,-.045,-.31,.31)):p.box('alu',*a,.003)
    for x in(-.03,.03):p.disc('chrome',(x,-.06,0),.012,.006)
@prop('게시판','floor','기와풍 나무 지붕을 올린 옛 게시판','추정')
def pv_board_roof(p):
    for x in(-.55,.55):p.box('w_dk',x-.045,x+.045,-.045,.045,0,2.0,.006)
    for i in range(6):p.box('w_pl',-.505,.505,.0,.022,.80+i*.15,.946+i*.15,.003)
    p.box('w_dk',-.60,.60,-.04,.04,.735,.795,.004);p.box('w_dk',-.60,.60,-.04,.04,1.70,1.76,.004);sheets(p,0,-.48,.48,.84,1.68,10,15,.16)
    for s in(-1,1):
        with p.push((0,s*.13,2.03),rx=-s*28 if s<0 else 28*-1*s):
            p.box('w_raw',-.72,.72,-.17,.17,-.012,.012,.003)
            for i in range(5):p.box('w_dk',-.72,.72,-.17+i*.07,-.165+i*.07+.012,.012,.022,.002)
    p.box('w_dk',-.74,.74,-.03,.03,2.085,2.125,.006);p.solid(-.6,.6,-.05,.05,0,1.95)
@prop('게시판','wall','코르크 판에 겹겹이 붙은 전단. 폭 0.7','추정')
def pv_board_cork(p):
    p.panel('w_lt',-.33,.33,-.43,.43,-.014);[p.box('w_red',*a,.003) for a in((-.35,.35,-.03,0,.43,.46),(-.35,.35,-.03,0,-.46,-.43),(-.35,-.33,-.03,0,-.43,.43),(.33,.35,-.03,0,-.43,.43))];sheets(p,-.014,-.32,.32,-.42,.42,15,21,.16)
@prop('게시판','wall','칠이 벗겨진 흰 철판에 종이와 테이프 자국','추정')
def pv_board_tin(p):
    with p.warp(bump(3,.004,7)):p.box('p_wht',-.30,.30,-.012,-.004,-.22,.22,.002,skip='')
    sheets(p,-.0135,-.27,.27,-.20,.20,4,33,.13,False)
    for x,z in((-.27,.19),(.27,.19),(-.27,-.19),(.27,-.19)):bolt(p,x,-.012,z)
    for i in range(6):
        with p.push((p.r.uniform(-.25,.25),-.0146,p.r.uniform(-.18,.18)),ry=p.r.uniform(-40,40)):p.quad('x_tape:v',(-.02,0,-.008),(.04,0,0),(0,0,.016))
