"""소품을 만들어 npz로 저장. 원점: 바닥 소품은 바닥면 중심, 벽걸이는 뒷면 중심, 천장 설비는 부착면 중심(z=0이 천장). 정면 -y."""
import numpy as np,sys,os,json
from pm import P,A,sub
rg=np.random.default_rng(3);PROPS={};INFO={}
WH,DO,GR,DK,BK,ST,RD,BL,GN,OR,YE,WO,RB,CR,PR,LI,GO=[('prop_'+k) for k in 'white door grey dark black steel red blue green orange yellow wood rubber cream print lit goods'.split()]
def prop(kind,note=''):
    def f(fn):PROPS[fn.__name__]=(fn,kind,note);return fn
    return f
def cell(rows):
    j=rg.integers(*rows);i=rg.integers(16);e=.0009;return(i/32+e,j/32+e,(i+1)/32-e,(j+1)/32-e)
# ================= 로커: 폭 0.36 한 줄, 문 크기는 공개된 역 로커 치수(소 33, 중 55, 대 87cm 높이) 범위
LW,LD,LH=.36,.62,1.83
def lockcol(p,x,hs):
    """문 한 줄. x는 왼쪽 끝"""
    z=.10;y=-LD/2
    for h in hs:
        g=.004;t=.018;x0,x1,z0,z1=x+g,x+LW-g,z+g,z+h-g
        p.box(DO,x0,x1,y,y+t,z0,z1,.004,skip='Y')
        hx=x1-.048;k=z+h/2;free=rg.random()<.55
        p.box(BK,hx-.026,hx+.026,y-.003,y+.002,k-.075,k+.075,.002,skip='Y')              # 손잡이 판
        p.box(ST,hx-.018,hx+.018,y-.016,y-.003,k+.012,k+.062,.004,skip='Y')
        with p.push((hx,y-.003,k-.035),rx=90):p.lathe(ST,[(.013,0),(.013,.006),(.011,.008),(0,.008)],12)
        if free:p.box(OR,hx-.008,hx+.008,y-.032,y-.010,k-.047,k-.023,.003);p.box(OR,hx-.012,hx+.012,y-.030,y-.026,k-.085,k-.045,.002)
        i=rg.integers(4);p.quad(PR,(x0+.018,y-.0012,z1-.068),(.052,0,0),(0,0,.052),sub(A['lock_num'],i/4+.01,.5,i/4+.24,.99));p.quad(PR,(x0+.074,y-.0012,z1-.068),(.052,0,0),(0,0,.052),sub(A['lock_num'],(3 if free else i%3)/4+.01,.01,(3 if free else i%3)/4+.24,.49))
        z+=h
def lockbody(p,W,head=True):
    y=-LD/2;p.box(BK,-W/2+.01,W/2-.01,y+.03,LD/2-.01,0,.09,0,skip='zZ');p.box(BK,-W/2+.004,W/2-.004,y+.012,y+.03,.10,LH,0,skip='xXYzZ')
    p.box(WH,-W/2,W/2,y+.02,LD/2,.09,LH+.02,.004,skip='zy');n=round(W/LW)
    for i in range(n+1):p.box(WH,-W/2+i*LW-.0035,-W/2+i*LW+.0035,y+.004,y+.02,.09,LH,0,skip='YzZ')
    if head:
        p.box(WH,-W/2,W/2,y,LD/2,LH+.004,2.05,.006);w=min(W-.1,1.02);p.quad(PR,(-w/2,y-.0015,LH+.115-w*.083),(w,0,0),(0,0,w*.166),A['lock_head'])
    p.solid(-W/2,W/2,y,LD/2,0,2.05 if head else LH)
MIX=[[.29]*6,[.58]*3,[.87,.87],[.29,.29,.58,.58],[.29]*6,[.87,.58,.29]]
for n in(1,4,6,8,11):
    def f(p,n=n):
        W=n*LW;lockbody(p,W)
        for i in range(n):
            if n>=4 and i==n//2:lockpay(p,-W/2+i*LW)
            else:lockcol(p,-W/2+i*LW,MIX[(i*5+n)%6])
    PROPS[f'locker_{n}']=(f,'floor',f'흰 로커 {n}줄, 폭 {n*LW:.2f}'+('' if n<4 else ' (가운데 요금 기계)'))
def lockpay(p,x):
    y=-LD/2;p.box(GR,x+.004,x+LW-.004,y-.004,y+.018,.104,LH-.004,.004,skip='Y');p.quad(PR,(x+.02,y-.006,.86),(LW-.04,0,0),(0,0,(LW-.04)*760/420),A['lock_pay'])
    p.box(ST,x+.012,x+LW-.012,y-.022,y-.004,.835,.852,.004);p.box(ST,x+.012,x+LW-.012,y-.022,y-.004,1.444,1.461,.004);p.box(BK,x+.10,x+.27,y-.020,y-.003,.895,.955,.004)
@prop('floor','로커 줄의 끝 막음판. 세로 글씨 "コインロッカー"')
def locker_end(p):p.box(WH,-.66,.66,-.03,.03,0,2.05,.004);p.quad(PR,(-.62,-.0315,.42),(.42,0,0),(0,0,1.54),A['lock_side']);p.solid(-.66,.66,-.03,.03,0,2.05)
@prop('floor','계단 옆 세로 로커 안내판(폭 0.54)')
def locker_sign(p):
    p.box(WH,-.27,.27,-.03,.03,0,2.0,.004)
    for s in(0,180):
        with p.push(rz=s):p.quad(PR,(-.255,-.0315,.09),(.51,0,0),(0,0,1.87),A['lock_side'])
    p.solid(-.27,.27,-.03,.03,0,2.)
# ================= 상품
def bag(p,x,y,z,w,h,d,uv):
    """부푼 과자 봉지"""
    a=np.linspace(0,1,4);X,Z=np.meshgrid(a,a);b=np.sin(np.pi*X)**.7*np.sin(np.pi*Z)**.5
    for s in(-1,1):
        Q=np.stack([x+X*w,y+s*(b*d/2+.002),z+Z*h],-1);n=np.stack([-(.5-X)*.9*d/w*4*b.clip(.2),np.full_like(X,s*1.),-(.5-Z)*.9*d/h*4*b.clip(.2)],-1);U=np.stack([uv[0]+(X if s<0 else 1-X)*(uv[2]-uv[0]),uv[3]+Z*(uv[1]-uv[3])],-1);p.grid(GO,Q,n,U)
def carton(p,x,y,z,w,h,d,uv):
    p.quad(GO,(x,y,z),(w,0,0),(0,0,h),uv);e=sub(uv,.02,.9,.1,.98)
    for o,u,v in(((x+w,y,z),(0,d,0),(0,0,h)),((x,y+d,z),(0,-d,0),(0,0,h)),((x,y,z+h),(w,0,0),(0,d,0))):p.quad(GO,o,u,v,e)
def bottle(p,x,y,z,s=1.,uv=None,seg=8,cap=1):
    uv=uv or cell((10,13));r=.0325*s
    with p.push((x,y,z),rz=rg.uniform(0,360)):p.lathe(GO,[(r*.9,0),(r,.008),(r,.135*s),(r*.82,.160*s),(.0135*s,.192*s)],seg,uv,hard=50);p.lathe([WH,RD,BL,GN][rg.integers(4)],[(.015*s,.190*s),(.015*s,.210*s),(0,.210*s)][:3 if cap else 0],6) if cap else None
def can(p,x,y,z,s=1.,seg=9):
    with p.push((x,y,z),rz=rg.uniform(0,360)):p.lathe(GO,[(.026*s,0),(.033*s,.007),(.033*s,.110*s),(.027*s,.121*s)],seg,cell((13,14)));p.lathe(ST,[(.027*s,.121*s),(0,.119*s)],seg)
def cup(p,x,y,z):p.push((x,y,z),rz=rg.uniform(0,360));p.lathe(GO,[(.036,0),(.048,.10)],10,cell((14,15)));p.lathe(WH,[(.048,.10),(.050,.104),(0,.105)],10);p.pop()
def row(p,kind,x0,x1,y0,dep,z,hmax):
    """한 칸을 종류대로 채운다"""
    x=x0
    while x<x1-.05:
        if kind=='bag':
            w=rg.uniform(.13,.17);h=min(hmax,rg.uniform(.17,.22));
            if x+w>x1:break
            uv=cell((0,6))
            for r in range(2):bag(p,x+rg.uniform(0,.006),y0+.045+r*.09+rg.uniform(-.006,.006),z,w-.008,h,.07,uv)
        elif kind=='box':
            w=rg.uniform(.10,.18);h=min(hmax,rg.uniform(.09,.18));d=rg.uniform(.05,.09)
            if x+w>x1:break
            uv=cell((6,10));m=1+(2*h<hmax and rg.random()<.6)
            for r in range(2):
                for q in range(m):carton(p,x+rg.uniform(0,.004),y0+.01+r*(d+.012)+rg.uniform(0,.006),z+q*h,w-.008,h-.001,d,uv)
        elif kind=='bottle':
            w=.074;uv=cell((10,13)) if rg.random()<.4 or x==x0 else uv
            if x+w>x1:break
            for r in range(2 if dep>.25 else 1):bottle(p,x+w/2,y0+.04+r*.078,z,min(1.1,hmax/.215),uv,8 if r==0 else 5,r==0)
        elif kind=='can':
            w=.074
            for r in range(2):can(p,x+w/2,y0+.04+r*.076,z,1.,9 if r==0 else 5)
        elif kind=='cup':
            w=.104
            if x+w>x1:break
            for q in range(1+(hmax>.22)):cup(p,x+w/2,y0+.055,z+q*.106)
        elif kind=='mag':
            w=rg.uniform(.19,.22)
            if x+w>x1:break
            uv=cell((15,16));p.box(GO,x,x+w-.012,y0+.02,y0+.034,z,z+min(hmax,.27),0,uv=uv,mats={});p.box(GO,x+.004,x+w-.008,y0+.036,y0+.05,z,z+min(hmax,.27)+.006,0,uv=uv)
        x+=w
def pricestrip(p,x0,x1,y,z):
    x=x0
    while x<x1-.02:w=min(.93,x1-x);o=0 if rg.random()<.5 else .0;p.quad(PR,(x,y,z),(w,0,0),(0,0,.032),sub(A['price'],o,0,o+w/.93,1));x+=w
def shelf(p,W,H,D,kinds,back=True,top=None):
    y=-D/2;n=len(kinds);z0=.13;lh=(H-z0-.03)/n
    for x in(-W/2,W/2-.022):p.box(WH,x,x+.022,y+.05,D/2,0,H,.003)
    p.box(GR,-W/2+.02,W/2-.02,y+.04,y+.05,.0,z0-.03,0,skip='xXzZY')
    if back:p.quad(WH,(-W/2+.02,D/2-.012,.1),(W-.04,0,0),(0,0,H-.1));p.quad(WH,(W/2-.0,D/2,0),(-W,0,0),(0,0,H))
    for i,k in enumerate(kinds):
        z=z0+i*lh;yy=y if i==0 else y+.05;p.box(WH,-W/2+.022,W/2-.022,yy,D/2-.012,z-.022,z,.003,skip='xXY');pricestrip(p,-W/2+.025,W/2-.025,yy-.002,z-.030);row(p,k,-W/2+.03,W/2-.03,yy+.004,D-.06,z,lh-.05)
    if top:p.box(PR,-W/2,W/2,y+.03,y+.05,H,H+.20,.0,uv=None);p.quad(PR,(-W/2,y+.029,H),(W,0,0),(0,0,.20),A[top])
    p.solid(-W/2,W/2,y,D/2,0,H)
for nm,W,H,ks,no in(('shelf_snack',1.2,1.8,['box','bag','bag','box','cup','bag'],'과자 선반'),('shelf_drink',1.2,1.8,['bottle','bottle','can','bottle','can'],'음료 선반'),('shelf_mix',1.8,1.8,['bag','box','cup','box','bag'],'넓은 상품 선반'),('shelf_low',1.2,1.25,['box','bag','box','can'],'낮은 선반')):
    PROPS[nm]=((lambda p,W=W,H=H,ks=ks:shelf(p,W,H,.45,ks)),'floor',f'{no} {W}x0.45x{H}')
@prop('floor','잡지 꽂이 0.9x0.42x1.5')
def rack_mag(p):shelf(p,.9,1.5,.42,['mag']*4)
@prop('floor','양면 진열대(통로용) 1.2x0.8x1.4')
def gondola(p):
    q=P();shelf(q,1.2,1.4,.40,['box','bag','cup','box'],False);p.push((0,-.2,0));p.merge(q);p.pop();q=P();shelf(q,1.2,1.4,.40,['bag','can','box','bag'],False);p.push((0,.2,0),rz=180);p.merge(q);p.pop();p.box(WH,-.59,.59,-.012,.012,.1,1.4,.002)
def popcard(p,x,y,z,k,w=.26):p.tube(ST,[(x,y,z),(x,y,z+.42)],.005,6);p.box(WH,x-w/2,x+w/2,y-.004,y+.002,z+.36,z+.36+w*.7,.0);p.quad(PR,(x-w/2,y-.0055,z+.36),(w,0,0),(0,0,w*.7),A[k])
def wagon(p,W,fill,k,col):
    D=.65;H=.80
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=sx*(W/2-.03),sy*(D/2-.03);p.tube(ST,[(x,y,.09),(x,y,H)],.013,8)
            with p.push((x,y,.04)):
                with p.push(ry=90):p.lathe(RB,[(0,-.012),(.036,-.012),(.04,-.006),(.04,.006),(.036,.012),(0,.012)],14)
            p.box(ST,x-.02,x+.02,y-.022,y+.022,.06,.092,.004)
    p.box(WH,-W/2+.02,W/2-.02,-D/2+.02,D/2-.02,.24,.262,.004);p.box(WH,-W/2+.01,W/2-.01,-D/2+.01,D/2-.01,.56,.58,.003)
    for a in((-W/2,W/2,-D/2,-D/2+.012),(-W/2,W/2,D/2-.012,D/2),(-W/2,-W/2+.012,-D/2,D/2),(W/2-.012,W/2,-D/2,D/2)):p.box(col,*a,.56,H,.004)
    pricestrip(p,-W/2+.02,W/2-.02,-D/2-.0015,.70)
    if fill=='bag':
        for i in range(int(W/.15)):
            for j in range(4):
                for l in range(2):
                    with p.push((-W/2+.10+i*.147+rg.uniform(-.02,.02),-D/2+.12+j*.135,.64+l*.075+rg.uniform(0,.03)),rz=rg.uniform(-30,30),rx=-60+rg.uniform(-14,14)):bag(p,-.075,0,-.09,.15,.19,.06,cell((0,6)))
    else:
        x=-W/2+.03
        while x<W/2-.15:
            w=rg.uniform(.11,.16);uv=cell((6,10));h=rg.uniform(.07,.11)
            for j in range(4):
                for l in range(rg.integers(2,4)):carton(p,x+rg.uniform(-.004,.004),-D/2+.03+j*.15,.58+l*h,w-.006,h-.002,.138,uv)
            x+=w
    for i in range(3):p.box(CR,-W/2+.06+i*.33,-W/2+.36+i*.33,-.24,.22,.263,.263+rg.uniform(.16,.26),.004,skip='z') if -W/2+.36+i*.33<W/2 else None
    popcard(p,W*.18,D/2-.04,H-.02,k,.34);p.solid(-W/2,W/2,-D/2,D/2,0,.95)
PROPS['wagon_a']=(lambda p:wagon(p,1.1,'bag','pop_a',RD),'floor','봉지 과자 특가 매대 1.1x0.65');PROPS['wagon_b']=(lambda p:wagon(p,1.1,'box','pop_b',YE),'floor','상자 과자 특가 매대 1.1x0.65');PROPS['wagon_c']=(lambda p:wagon(p,.8,'bag','pop_c',WH),'floor','작은 매대 0.8x0.65')
@prop('floor','음료 냉장 진열장(앞이 트임, 안쪽 조명) 1.2x0.7x1.9')
def cooler(p):
    W,D,H=1.2,.7,1.9;y=-D/2
    for s in(-1,1):p.box(WH,s*W/2-(.04 if s>0 else 0),s*W/2+(.04 if s<0 else 0),y,D/2,.0,H,.008)
    p.box(WH,-W/2+.04,W/2-.04,y,D/2,.0,.36,.01);p.box(WH,-W/2+.04,W/2-.04,D/2-.05,D/2,.36,H,.0);p.box(WH,-W/2+.04,W/2-.04,y+.02,D/2,H-.16,H,.008);p.quad(LI,(-W/2+.06,y+.0185,H-.145),(W-.12,0,0),(0,0,.13),A['vend_top']);p.box('prop_tube',-W/2+.08,W/2-.08,y+.06,y+.09,H-.185,H-.165,.004)
    p.box(DK,-W/2+.10,W/2-.10,y-.002,y+.002,.06,.24,0,skip='Y')
    for i in range(5):p.box(GR,-W/2+.10,W/2-.10,y-.006,y-.002,.075+i*.034,.09+i*.034,.002,skip='Y')
    for i,k in enumerate(['bottle','bottle','bottle','can','bottle']):
        z=.40+i*.265;yy=y+.05+i*.035;p.box(WH,-W/2+.04,W/2-.04,yy,D/2-.05,z-.018,z,.002,skip='xXY');pricestrip(p,-W/2+.05,W/2-.05,yy-.0015,z-.03);row(p,k,-W/2+.05,W/2-.05,yy+.004,.3,z,.235)
    p.solid(-W/2,W/2,y,D/2,0,H)
@prop('floor','계산대(포스 기계, 비닐봉투, 작은 진열) 1.2x0.6x0.95')
def register(p):
    p.box(WH,-.6,.6,-.28,.30,.08,.90,.006);p.box(BK,-.58,.58,-.25,.28,0,.08,0,skip='zZ');p.box(CR,-.62,.62,-.31,.32,.90,.935,.006);p.box('prop_blue',-.6,.6,-.284,-.28,.62,.80,0,skip='Y')
    with p.push((.28,.02,.935)):
        p.box(DK,-.13,.13,-.10,.14,0,.07,.012);p.box(DK,-.02,.02,.0,.04,.07,.16,.004)
        for s,k in((0,'pos'),(180,'pos')):
            with p.push((0,.02,.26),rz=s,rx=-14):p.box(DK,-.17,.17,-.022,.0,-.12,.12,.006);p.quad(LI,(-.155,-.0235,-.105),(.31,0,0),(0,0,.21),A[k])
    with p.push((-.08,-.18,.935)):p.box(DK,-.045,.045,-.07,.07,0,.03,.008);p.quad(LI,(-.035,-.05,.0315),(.07,0,0),(0,.07,0),A['gate_ic'])
    p.box(ST,-.32,-.14,-.27,-.10,.935,.95,.004);p.box(BL,-.31,-.15,-.26,-.11,.95,.953,0)
    for k in range(3):p.box(WH,-.58,-.36,.06+k*.004,.10,.935,1.16-k*.02,.004)
    row(p,'box',-.58,-.34,-.28,.2,.935,.12);p.solid(-.62,.62,-.31,.32,0,.95)
# ================= 자판기: 공개 제원 1030x738x1830
def vending(p,k,mat,m2):
    W,D,H=1.03,.738,1.83;y=-D/2;x0=-W/2
    p.box(BK,x0+.03,-x0-.03,y+.06,D/2-.03,0,.07,0,skip='zZ')
    p.box(mat,x0,-x0,y+.05,D/2,.07,H,.012,skip='y');zw0,zw1=.86,1.66;a=.045
    for b in((x0,x0+a,.07,H),(-x0-a,-x0,.07,H),(x0+a,-x0-a,zw1,H),(x0+a,-x0-a,.07,zw0)):p.box(mat,b[0],b[1],y,y+.06,b[2],b[3],.008,skip='Y')
    p.quad(LI,(x0+a,y-.0012,zw1+.02),(W-2*a,0,0),(0,0,H-zw1-.04),A['vend_top'] if mat==RD else sub(A['store_sign'],.02,.2,.16,.8)) if mat==RD else None
    X0,X1=x0+a,-x0-a;p.quad('prop_glow',(X0,y+.15,zw0),(X1-X0,0,0),(0,0,zw1-zw0))
    for o,u,v in(((X0,y+.02,zw0),(0,.13,0),(0,0,zw1-zw0)),((X1,y+.15,zw0),(0,-.13,0),(0,0,zw1-zw0)),((X0,y+.02,zw0),(X1-X0,0,0),(0,.13,0)),((X0,y+.15,zw1),(X1-X0,0,0),(0,-.13,0))):p.quad(WH,o,u,v)
    for r in range(3):
        z=zw0+.055+r*.265;p.box(WH,X0,X1,y+.03,y+.15,z-.05,z,.002,skip='xXY');n=10;w=(X1-X0)/n;p.quad(LI,(X0,y+.0285,z-.048),(X1-X0,0,0),(0,0,.046),sub(A['vend_btn'],.01,0,.99,1))
        for i in range(n):
            x=X0+w*(i+.5);q=(i+r)%4
            if q<3 and r<2:bottle(p,x,y+.095,z,.92,None,12)
            else:can(p,x,y+.09,z,1.05)
            p.box(OR if i>6 else BL,x-.022,x+.022,y+.018,y+.029,z-.038,z-.02,.003,skip='Y')
    for z in(zw0-.004,zw1-.008):p.box(ST,X0-.012,X1+.012,y-.012,y+.004,z,z+.012,.004)
    for x in(X0-.012,X1):p.box(ST,x,x+.012,y-.012,y+.004,zw0,zw1,.004)
    p.quad(PR,(X0,y-.0012,.335),(W-2*a,0,0),(0,0,.51),A[k]);u=lambda px:X0+px/520*(W-2*a);v=lambda py:.845-py/380*.51
    p.box(ST,u(292),u(498),y-.012,y,v(218),v(22),.005,skip='Yy');p.box(BK,u(312),u(482),y-.016,y-.012,v(114),v(98),.0,skip='Y')
    p.quad(PR,(u(292),y-.0125,v(218)),(u(498)-u(292),0,0),(0,0,v(22)-v(218)),sub(A[k],292/520,22/380,498/520,218/380))
    # 꺼내는 곳: 안으로 파인 검은 칸과 투명 덮개
    p.box(BK,-.36,.18,y-.010,y+.002,.13,.31,.006,skip='Y');p.box(DK,-.34,.16,y-.020,y-.010,.15,.295,.006,skip='Y');p.box(ST,-.36,.18,y-.026,y-.008,.305,.322,.005);p.box(BK,.27,.37,y-.012,y,.17,.26,.004,skip='Y')
    p.solid(x0,-x0,y,D/2,0,H)
PROPS['vending_red']=(lambda p:vending(p,'vend_a',RD,WH),'floor','빨간 음료 자판기 1.03x0.738x1.83(공개 제원)');PROPS['vending_white']=(lambda p:vending(p,'vend_b',WH,BL),'floor','흰 음료 자판기 1.03x0.738x1.83')
# ================= 안내대·쓰레기통
@prop('floor','회색 안내대, 기울어진 지도 윗판(사진: 초록 기둥 앞) 0.72x0.5x1.05')
def info_stand(p):
    p.box(ST,-.30,.30,-.17,.19,.04,.94,.008);p.box(DK,-.28,.28,-.15,.17,0,.04,0,skip='zZ')
    with p.push((0,0,.985),rx=16):p.box(ST,-.37,.37,-.26,.26,-.025,.025,.008);p.quad(PR,(-.35,-.24,.0265),(.70,0,0),(0,.48,0),A['info_map'])
    p.ext(ST,[(-.17,.93),(.19,.93),(.19,1.03),(-.17,.925)],-.30,.30);p.quad(PR,(-.07,-.1715,.50),(.14,0,0),(0,0,.182),A['info_i']);p.solid(-.37,.37,-.26,.26,0,1.05)
def binu(p,ks):
    n=len(ks);w=.46
    for i,k in enumerate(ks):
        x=(i-(n-1)/2)*w;y=-.24;p.box(DK,x-.20,x+.20,y+.02,.22,0,.05,0,skip='zZ');p.box(ST,x-.228,x+.228,y,.24,.05,.80,.008);p.box(ST,x-.228,x+.228,y,.24,.80,1.06,.008,skip='z')
        p.quad(PR,(x-.20,y-.0015,.86),(.40,0,0),(0,0,.16),A[k]);p.box(ST,x-.205,x+.205,y-.005,y,.10,.76,.004,skip='Y')
        if k=='bin_b':
            for s in(-1,1):
                with p.push((x+s*.09,y-.005,.62),rx=90):p.lathe(ST,[(.072,0),(.072,.008),(.060,.008)],20);p.lathe(BK,[(.060,.003),(0,.003)],20)
        else:p.box(ST,x-.165,x+.165,y-.012,y-.005,.55,.70,.004,skip='Yy');p.quad(BK,(x-.155,y-.0125,.56),(.31,0,0),(0,0,.13))
        p.cyl(BK,(x+.17,y-.004),.012,.45,.46,8)
    p.solid(-n*w/2,n*w/2,-.24,.24,0,1.06)
PROPS['bins_3']=(lambda p:binu(p,['bin_a','bin_b','bin_c']),'floor','분리 쓰레기통 3칸 1.38x0.48x1.06');PROPS['bins_2']=(lambda p:binu(p,['bin_a','bin_b']),'floor','분리 쓰레기통 2칸')
# ================= 소방·벽걸이 (원점 뒷면 중심, z=0은 물건의 아래 끝이 아니라 바닥으로 둔다)
@prop('wall','소화전 상자. z=0이 바닥(상자 아래 0.35m, 위 1.75m), 폭 0.75 두께 0.18')
def hydrant(p):
    y=-.18;p.box(RD,-.375,.375,y,0,.35,1.75,.008);p.box(RD,-.345,.345,y-.010,y,.38,1.36,.005,skip='Y');p.quad(PR,(-.25,y-.0115,.80),(.50,0,0),(0,0,.30),A['hydrant']);p.box(ST,.24,.30,y-.024,y-.010,.64,.76,.005);p.box(BK,.255,.285,y-.028,y-.024,.67,.73,.003)
    with p.push((-.19,y,1.56),rx=90):p.lathe(ST,[(.068,0),(.068,.010),(.056,.012)],24);p.lathe('prop_ledr',[(.055,.008),(.050,.035),(.032,.052),(0,.057)],20)
    p.quad(PR,(-.07,y-.0015,1.49),(.14,0,0),(0,0,.14),A['alarm_btn'])
    with p.push((.19,y,1.56),rx=90):p.lathe(RD,[(.075,0),(.075,.012),(.060,.030),(.02,.034),(0,.034)],24)
    p.solid(-.375,.375,y,0,.35,1.75)
@prop('wall','소화기와 받침, 표지. z=0이 바닥. 소화기는 공개 제원(높이 0.467, 통 지름 0.12)')
def extinguisher(p):
    with p.push((0,-.13,.045)):
        p.lathe(RD,[(0,0),(.052,0),(.060,.012),(.060,.33),(.054,.362),(.036,.386),(.020,.392),(.020,.412)],24,hard=45);p.cyl(ST,(0,0),.022,.40,.425,12);p.quad(PR,(-.03,-.0615,.13),(.06,0,0),(0,0,.10),sub(A['notice'],.36,.04,.65,.92))
        p.box(BK,-.014,.014,-.055,.075,.425,.439,.003);p.box(BK,-.014,.014,-.04,.085,.452,.466,.003);p.tube(BK,[(0,-.02,.41),(.05,-.03,.41),(.075,-.02,.36),(.076,0,.25),(.074,0,.12)],.009,8);p.lathe(YE,[(0,.44),(.011,.44),(.011,.446),(0,.446)],8)
    p.box(RD,-.12,.12,-.24,-.02,0,.035,.006);p.box(RD,-.12,.12,-.03,0,0,.30,.006);p.box(RD,-.06,.06,-.012,0,.85,1.27,.002);p.quad(PR,(-.058,-.0135,.852),(.116,0,0),(0,0,.406),A['ext_sign']);p.solid(-.12,.12,-.24,0,0,.55)
def frame(p,w,h,z,k,lit,d=.05,mat=ST,t=.035):
    p.box(mat,-w/2-t,w/2+t,-d,0,z-t,z,.004);p.box(mat,-w/2-t,w/2+t,-d,0,z+h,z+h+t,.004)
    for x in(-w/2-t,w/2):p.box(mat,x,x+t,-d,0,z,z+h,.004,skip='zZ')
    p.quad(LI if lit else PR,(-w/2,-d+.003,z),(w,0,0),(0,0,h),A[k])
for nm,w,h,z,k,l,no in(('poster_curry_a',1.0,1.5,.55,'curry_a',1,'카레 포스터(발광)'),('poster_curry_b',1.0,1.5,.55,'curry_b',1,'정식 포스터(발광)'),('map_board',1.0,1.42,.75,'map_board',1,'층 안내판(발광)'),('notice_board',1.1,.81,1.05,'notice',0,'게시판'),('flyer_board',.6,1.08,.7,'flyers',0,'전단지 벽걸이'),('no_smoking',.26,.26,1.6,'no_smoke',0,'금연 표지')):
    PROPS[nm]=((lambda p,a=(w,h,z,k,l):frame(p,*a,d=.05 if a[0]>.3 else .012,t=.035 if a[0]>.3 else .008)),'wall',f'{no}. z=0이 바닥, 그림 {w}x{h}, 아래 끝 {z}')
@prop('wall','노란 식당 앞면(노란 벽, 포스터 창 둘, 흰 간판). z=0이 바닥, 폭 3.0 높이 2.72')
def curry_front(p):
    YL='prop_yellowlit';w,h,z,g=.74,1.11,1.00,.03;c=.68;xs=[-1.44,-c-w/2-g,-c+w/2+g,c-w/2-g,c+w/2+g,1.44];zs=[.10,z-g,z+h+g,2.30]
    p.box(YL,-1.44,1.44,-.08,0,.10,2.30,0,skip='yY')
    for i in range(5):                                                     # 창 뒤에 정점이 숨지 않게 나눔
        for k in range(3):
            if k==1 and i%2:continue
            p.quad(YL,(xs[i],-.08,zs[k]),(xs[i+1]-xs[i],0,0),(0,0,zs[k+1]-zs[k]))
    for x,a in((-1.44,(180,270)),(1.44,(270,360))):                         # 둥근 모서리
        with p.push((x,-.02,0)):p.lathe(YL,[(.06,.10),(.06,2.30)],8,arc=a)
    p.quad(DK,(-1.44,-.0815,.868),(2.88,0,0),(0,0,.008))        # 가로 이음선
    for x,k in((-c,'curry_a'),(c,'curry_b')):
        p.quad(LI,(x-w/2,-.074,z),(w,0,0),(0,0,h),A[k])
        for b in((x-w/2-g,x+w/2+g,z-g,z),(x-w/2-g,x+w/2+g,z+h,z+h+g),(x-w/2-g,x-w/2,z,z+h),(x+w/2,x+w/2+g,z,z+h)):p.box(ST,b[0],b[1],-.090,-.06,b[2],b[3],.004,skip='Y')
    p.box(DK,-1.46,1.46,-.06,0,0,.10,0,skip='zZY')
    p.box(WH,-1.5,1.5,-.16,0,2.30,2.72,.008);p.quad(LI,(-1.46,-.1615,2.34),(2.92,0,0),(0,0,.34),A['curry_sign']);p.solid(-1.5,1.5,-.16,0,0,2.72)
@prop('wall','AED 상자. z=0이 바닥, 상자 0.42x0.18x0.55, 아래 끝 0.95')
def aed_box(p):
    p.box(WH,-.21,.21,-.18,0,.95,1.50,.010);p.box(DK,-.165,.165,-.184,-.18,.985,1.24,.003,skip='Y');p.box(OR,-.12,.12,-.1865,-.184,1.02,1.20,.004,skip='Y');p.quad(PR,(-.10,-.1815,1.27),(.20,0,0),(0,0,.20),A['aed']);p.box(ST,.17,.19,-.196,-.18,1.06,1.16,.004)
    p.box(WH,-.15,.15,-.30,-.0,1.62,1.632,.002)
    for s in(-1,1):p.box(WH,s*.004-.004,s*.004+.004,-.30,0,1.632,1.93,.001);
    p.quad(PR,(.0095,-.29,1.64),(0,.28,0),(0,0,.28),A['aed']);p.quad(PR,(-.0095,-.01,1.64),(0,-.28,0),(0,0,.28),A['aed']);p.solid(-.21,.21,-.18,0,.95,1.5)
@prop('wall','벽 콘센트·점검구 뚜껑 0.45x0.45, 아래 끝 0.3')
def hatch(p):p.box(ST,-.225,.225,-.010,0,.30,.75,.003);p.box(ST,-.205,.205,-.013,-.010,.32,.73,.002,skip='Y');p.cyl(DK,(.17,-.0135),.010,.52,.522,8);p.box(DK,.155,.18,-.0145,-.013,.51,.54,.001,skip='Y')
# ================= 화면 기둥, 전단지 받침
@prop('floor','유리로 감싼 화면 기둥(사진: 오다큐 앞) 1.3x1.3x2.75. 앞뒤 화면, 옆은 유리 지도')
def screen_pillar(p):
    s=.65;H=2.75;p.box('prop_tile',-.50,.50,-.50,.50,.12,H,.0,skip='zZ');p.box(DK,-s,s,-s,s,0,.12,.01);p.box(ST,-s-.01,s+.01,-s-.01,s+.01,.12,.17,.006);p.box(ST,-s-.01,s+.01,-s-.01,s+.01,H-.05,H,.006)
    for r in range(4):
        with p.push(rz=90*r):
            p.box('prop_glassedge',s-.012,s,-s,-s+.012,.17,H-.05,.002,skip='zZ')
            for z in(.55,2.2):p.box(ST,s-.05,s+.012,-s-.012,-s+.05,z,z+.07,.006)
            if r%2==0:
                p.box(BK,-.40,.40,-s-.012,-s+.10,.17,2.30,.004);p.quad('prop_screen',(-.36,-s-.0135,.78),(.72,0,0),(0,0,1.277),A['screen_a' if r==0 else 'screen_b']);p.box(GR,-.37,.37,-s-.016,-s-.012,.22,.70,.002,skip='Y')
                for sg in(-1,1):p.quad('prop_glass',(-s+.012 if sg<0 else .40,-s-.002,.17),(s-.412,0,0),(0,0,H-.22))
                p.quad('prop_glass',(-.40,-s-.002,2.30),(.80,0,0),(0,0,H-.35-2.0))
            else:
                p.quad('prop_glass',(-s+.012,-s-.002,.17),(2*s-.024,0,0),(0,0,H-.22));p.quad(PR,(-.52,-s-.0035,1.0),(1.04,0,0),(0,0,.582),A['pillar_map'])
    p.solid(-s,s,-s,s,0,H)
@prop('floor','매표소 옆 전단지 받침(나무 옆판) 0.66x0.5x1.3')
def flyer_stand(p):
    for x in(-.33,.305):p.ext(WO,[(-.25,0),(.25,0),(.25,1.30),(.12,1.30),(-.25,.72)],x,x+.025)
    p.ext(CR,[(-.24,.70),(.12,1.26),(.24,1.26),(.24,.66)],-.305,.305)
    n=np.array([0,-.56,.36]);n/=np.linalg.norm(n);p.quad(PR,(-.295,-.232+n[1]*.003,.712+n[2]*.003+.0),(.59,0,0),(0,.345,.537),sub(A['flyers'],0,.0,1,.70));p.box(WO,-.305,.305,-.2,.22,.30,.32,.002)
    for i in range(4):
        for l in range(rg.integers(2,6)):p.box(GO,-.29+i*.15,-.16+i*.15,-.17,.02,.32+l*.012,.331+l*.012,0,uv=cell((15,16)))
    p.quad(WO,(-.305,.235,0),(.61,0,0),(0,0,.66));p.quad(WO,(.305,.245,0),(-.61,0,0),(0,0,1.26));p.solid(-.33,.33,-.25,.25,0,1.3)
@prop('floor','서서 쓰는 안내 화면(가늘고 검은) 0.62x0.45x1.85')
def kiosk_screen(p):p.box(DK,-.31,.31,-.225,.225,0,.03,.008);p.box(DK,-.29,.29,-.05,.05,.03,1.85,.012);p.quad('prop_screen',(-.255,-.0515,.80),(.51,0,0),(0,0,.905),A['screen_b']);p.quad(ST,(-.255,-.0515,.12),(.51,0,0),(0,0,.60));p.solid(-.31,.31,-.225,.225,0,1.85)
# ================= 개찰기: 원점은 기계 중심, 길이는 y. 통로는 오른쪽(+x)
GW,GL,GH=.20,1.75,1.0
PROPS['gate']=(lambda p:gate(p),'floor','개찰기 한 대. 폭 0.20 길이 1.75 높이 1.0(추정). 문짝은 +x 쪽. 옆으로 0.75 간격 권장(통로 0.55)');PROPS['gate_mid']=(lambda p:gate(p,1,1),'floor','개찰기(양쪽 문짝)');PROPS['gate_end']=(lambda p:gate(p,0,0),'floor','개찰기(문짝 없음, 줄의 끝)')
@prop('floor','스테인리스 난간 1.2m(개찰구 옆, 사진 2018)')
def rail(p):
    a=np.linspace(0,np.pi/2,6);r=.09;path=[(-.6,0,0),(-.6,0,1.0-r)]+[(-.6+r-r*np.cos(t),0,1.0-r+r*np.sin(t)) for t in a[1:]]+[(.6-r+r*np.sin(t),0,1.0-r+r*np.cos(t)) for t in a]+[(.6,0,0)];p.tube(ST,path,.024,12)
    for x in np.linspace(-.48,.48,7):p.tube(ST,[(x,0,.10),(x,0,.98)],.010,8)
    p.tube(ST,[(-.6,0,.10),(.6,0,.10)],.012,8)
    for x in(-.6,.6):p.cyl(ST,(x,0),.05,0,.008,16)
    p.solid(-.62,.62,-.03,.03,0,1.02)
# ================= 천장 설비 (z=0이 천장, 아래로 -z)
def down(p,mat,prof,seg=20):p.lathe(mat,[(r,-z) for r,z in prof][::-1],seg)
@prop('ceil','둥근 천장 스피커 지름 0.24')
def speaker(p):
    down(p,WH,[(.12,0),(.12,.006),(.112,.012),(.098,.012)],28);down(p,DK,[(.098,.006),(0,.006)],24)
    for r in(.085,.066,.047,.028):down(p,WH,[(r+.0045,.008),(r+.0045,.012),(r-.0045,.012),(r-.0045,.008)],24)
@prop('ceil','연기 감지기')
def smoke(p):down(p,WH,[(.052,0),(.052,.014),(.046,.020),(.040,.022)],24);down(p,DK,[(.036,.022),(.036,.034)],20);down(p,WH,[(.042,.034),(.040,.040),(.028,.048),(0,.050)],24)
@prop('ceil','스프링클러')
def sprinkler(p):
    down(p,ST,[(.032,0),(.030,.005),(.012,.007),(.009,.007),(.009,.022),(.004,.024),(.004,.042)],16);down(p,ST,[(.016,.042),(.017,.044),(0,.0445)],12)
    for s in(-1,1):p.tube(ST,[(s*.008,0,-.02),(s*.012,0,-.032),(s*.003,0,-.043)],.0018,5)
@prop('ceil','반구 감시 카메라')
def cctv(p):down(p,WH,[(.072,0),(.075,.012),(.075,.035),(.066,.048),(.056,.050)],28);down(p,'prop_glassblack',[(.056,.048),(.054,.066),(.044,.086),(.026,.100),(0,.106)],28)
@prop('ceil','둥근 공조 확산구 지름 0.5(사진: 콘코스)')
def diffuser(p):
    down(p,WH,[(.25,0),(.25,.008),(.225,.022)],36);down(p,DK,[(.225,.006),(0,.006)],36)
    for r in(.20,.15,.10):down(p,WH,[(r+.022,.004),(r+.026,.020),(r+.020,.024),(r-.006,.008)],32)
    down(p,WH,[(.052,.004),(.058,.020),(.045,.026),(0,.028)],24)
@prop('ceil','점검구 0.45')
def ceil_hatch(p):p.box(WH,-.235,.235,-.235,.235,-.006,0,.002,skip='Z');p.box(WH,-.215,.215,-.215,.215,-.008,-.006,.001,skip='Z');p.box(ST,-.03,.03,-.205,-.19,-.010,-.008,.001,skip='Z')
def hang(p,w,h,dr,k,d=.07,both=True,n=2):
    p.box(WH,-w/2-.02,w/2+.02,-d/2,d/2,-dr-h-.02,-dr+.02,.006)
    for r in((0,180) if both else(0,)):
        with p.push(rz=r):p.quad(LI,(-w/2,-d/2-.0015,-dr-h),(w,0,0),(0,0,h),A[k])
    for x in([0] if n==1 else(-w*.36,w*.36)):p.tube(ST,[(x,0,-dr+.02),(x,0,0)],.010,8);p.cyl(ST,(x,0),.03,-.012,0,12)
PROPS['exit_sign']=(lambda p:hang(p,.72,.24,.12,'exit_g'),'ceil','매달린 비상구 표지 0.76x0.28, 아래 끝 천장에서 0.38');PROPS['stair_sign']=(lambda p:hang(p,.36,.624,.10,'stair_v',.09,True,1),'ceil','계단 위 세로 안내등 0.40x0.66(사진: 북쪽·남쪽 계단)')
@prop('ceil','기울여 단 화면 상자(북동쪽, 회색 화면). 화면은 시판 43형 제원 0.968x0.559x0.060, 기울기 15도(눈대중), 아래로 갈수록 안쪽')
def ceiling_screen(p):
    t,b=np.array([-.21,-.045]),np.array([-.21+.559*np.sin(np.radians(15)),-.045-.559*np.cos(np.radians(15))]);d=(b-t)/np.hypot(*(b-t));n=np.array([d[1],-d[0]]);k=.060      # 화면판: 앞면 선과 두께
    p.ext('prop_offscreen',[tuple(t),tuple(b),tuple(b-n*k),tuple(t-n*k)],-.484,.484)
    q0,q1=t-n*k+d*.015,b-n*k-d*.03;p.ext(CR,[tuple(q0),tuple(q1),(.21,-.465),(.21,-.055)],-.46,.46)                # 옆판이 보이는 몸통
    for x,s in((-.46,-1),(.46,1)):
        p.box(CR,min(x,x+s*.006),max(x,x+s*.006),.175,.21,-.462,-.058,.002)                                          # 뒤쪽 세로 테
        p.box(DK,min(x,x+s*.003),max(x,x+s*.003),.03,.045,-.20,-.185,0)
    p.box(GR,-.44,.44,-.13,.20,-.055,-.020,.002);p.box(DK,-.42,.42,-.06,.16,-.020,0,0,skip='Z')                       # 천장과의 틈에 숨은 받침
@prop('ceil','한 줄 형광등 1.24m')
def tube_light(p):p.box(WH,-.63,.63,-.075,.075,-.03,0,.006,skip='Z');p.ext(WH,[(-.075,-.03),(-.02,-.055),(.02,-.055),(.075,-.03)],-.63,.63);p.tube('prop_tube',[(-.585,0,-.075),(.585,0,-.075)],.016,10);[p.box(WH,x-.012,x+.012,-.016,.016,-.095,-.05,.004) for x in(-.6,.6)]
# ================= 바닥의 작은 것
@prop('floor','안전 고깔 0.70m')
def cone(p):
    p.box(RD,-.19,.19,-.19,.19,0,.028,.010);r=lambda z:.135-.108*(z-.028)/.672
    for m,a,b in((RD,.028,.24),(WH,.24,.36),(RD,.36,.47),(WH,.47,.57),(RD,.57,.70)):p.lathe(m,[(r(a),a),(r(b),b)],24)
    p.lathe(RD,[(.027,.70),(.020,.704),(.018,.69)],16);p.lathe(BK,[(.018,.69),(0,.69)],12);p.solid(-.13,.13,-.13,.13,0,.7)
@prop('floor','고깔 둘과 노란 검정 막대 2.0m')
def cone_bar(p):
    q=P();cone(q)
    for x in(-1,1):p.push((x,0,0));p.merge(q);p.pop();p.lathe if 0 else None
    n=10
    for i in range(n):p.tube(YE if i%2 else BK,[(-.98+i*1.96/n,0,.62),(-.98+(i+1)*1.96/n,0,.62)],.017,10,cap=False)
@prop('floor','차막이 말뚝 0.85m(스테인리스)')
def bollard(p):p.lathe(ST,[(.085,0),(.085,.012),(.060,.014),(.060,.80),(.055,.83),(.035,.848),(0,.853)],28);p.lathe(YE,[(.0608,.62),(.0608,.68)],28);p.solid(-.06,.06,-.06,.06,0,.85)
@prop('floor','접이식 미끄럼 주의 표지 0.6m')
def wet_sign(p):
    for s in(0,180):
        with p.push((0,0,0),rz=s):
            with p.push((0,-.13,0),rx=-13):p.box(YE,-.14,.14,-.008,.008,0,.60,.004);p.quad(PR,(-.11,-.0095,.18),(.22,0,0),(0,0,.33),sub(A['notice'],.68,.04,.97,.92))
@prop('floor','골판지 상자 더미(가게 앞) 0.9x0.5x0.95')
def boxes(p):
    for x,y,z,w,d,h,a in((-.22,0,0,.44,.36,.30,3),(.23,.02,0,.42,.34,.30,-4),(-.20,.01,.302,.42,.34,.28,-3),(.24,0,.302,.36,.30,.22,6),(-.18,0,.584,.38,.30,.24,8)):
        with p.push((x,y,z),rz=a):p.box('prop_card',-w/2,w/2,-d/2,d/2,0,h,.003);p.quad('prop_tape',(-w/2,-.025,h+.0012),(w,0,0),(0,.05,0));p.quad('prop_tape',(-w/2-.0012,.025,h-.08),(0,-.05,0),(0,0,.08));p.quad(PR,(-.06,-d/2-.0012,h*.3),(.12,0,0),(0,0,.09),sub(A['notice'],.36,.04,.65,.5))
    p.solid(-.45,.45,-.2,.2,0,.85)
# ================= 차: 길이는 x(앞이 -x), 옆면이 -y
def car(p,paint,van=False,taxi=False):
    if van:L,Wd,H=4.7,1.69,1.98;body=[(0,.34,.72,.74),(.08,.26,.86,.81),(.55,.24,1.0,.835),(1.0,.24,1.03,.845),(3.0,.24,1.03,.845),(4.45,.26,1.03,.84),(4.62,.30,1.0,.81),(4.70,.36,.90,.76)];cab=[(.52,1.0),(1.22,1.90),(1.6,1.97),(4.2,1.97),(4.52,1.90),(4.64,1.0)];wh=(.78,3.55);pil=[(1.42,1.50),(2.55,2.63),(3.75,3.85)]
    else:L,Wd,H=4.70,1.70,1.50;body=[(0,.36,.68,.74),(.05,.29,.77,.80),(.30,.22,.83,.835),(1.35,.20,.92,.848),(2.4,.20,.95,.85),(3.6,.21,.95,.845),(4.45,.25,.94,.835),(4.65,.30,.91,.80),(4.70,.37,.82,.74)];cab=[(1.22,.92),(1.86,1.40),(2.15,1.475),(3.15,1.475),(3.42,1.42),(3.95,.94)];wh=(.86,3.62);pil=[(2.58,2.68)]
    x0=-L/2
    # 몸통: 길이 방향 단면을 이어 붙임
    def sec(z0,z1,w):m=z0+(z1-z0)*.42;return[(-w*.93,z0),(-w,z0+.08),(-w*1.0,m),(-w*.985,z1-.07),(-w*.955,z1-.015),(-w*.88,z1),(0,z1+.015),(w*.88,z1),(w*.955,z1-.015),(w*.985,z1-.07),(w,m),(w,z0+.08),(w*.93,z0)]
    xs=np.array([b[0] for b in body]);xx=np.unique(np.r_[xs,np.arange(.2,L,.3)]);Q=np.array([[(x0+x,*q) for q in sec(*[np.interp(x,xs,[b[i] for b in body]) for i in(1,2,3)])] for x in xx])
    dx=np.gradient(Q,axis=0);dy=np.gradient(Q,axis=1);N=np.cross(dy,dx);N/=np.linalg.norm(N,axis=-1,keepdims=True);ctr=Q.mean(1,keepdims=True);N*=np.sign((N*(Q-ctr)).sum(-1,keepdims=True)+1e-9);p.grid(paint,Q,N,np.zeros(Q.shape[:2]+(2,)))
    for i,s in((0,-1),(-1,1)):V=np.r_[Q[i],[Q[i].mean(0)]];n=len(Q[i]);p.tri(paint,V,[s,0,0],np.zeros((n+1,2)),[[k,(k+1)%n,n] for k in range(n)])
    # 유리와 지붕
    c=np.array(cab);w0,w1=(Wd/2*.955,Wd/2*.87) if van else(Wd/2*.93,Wd/2*.72);zb,zt=c[:,1].min(),c[:,1].max();wd=lambda z:w0+(w1-w0)*(z-zb)/(zt-zb)
    for i in range(len(c)-1):
        a,b=c[i],c[i+1];roof=min(a[1],b[1])>zt-.09
        p.quad(paint if roof else'prop_carglass',(x0+a[0],wd(a[1]),a[1]),(0,-2*wd(a[1]),0),(b[0]-a[0],0,b[1]-a[1])) if abs(wd(a[1])-wd(b[1]))<.02 else p.tri(paint if roof else'prop_carglass',[(x0+a[0],wd(a[1]),a[1]),(x0+a[0],-wd(a[1]),a[1]),(x0+b[0],-wd(b[1]),b[1]),(x0+b[0],wd(b[1]),b[1])],np.cross([0,-1,0],[b[0]-a[0],0,b[1]-a[1]]),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    xg=np.unique(np.r_[c[:,0],np.linspace(c[0,0],c[-1,0],12)]);zg=np.interp(xg,c[:,0],c[:,1])
    for s in(-1,1):
        V=np.array([[(x0+x,s*wd(zb),zb),(x0+x,s*wd(z),z)] for x,z in zip(xg,zg)]);p.grid('prop_carglass',V,np.array([0,s,.2]),np.zeros(V.shape[:2]+(2,)))
        def strip(x_,z_,t,m=paint,o=.004):
            P0=np.array([[x0+x_[k],s*(wd(z_[k])+o),z_[k]] for k in range(len(x_))]);d=np.gradient(P0,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);n=np.cross(d,[0,s,0]);p.grid(m,np.stack([P0-n*t/2,P0+n*t/2]),np.array([0,s,.2]),np.zeros((2,len(x_),2)))
        strip(c[:,0],c[:,1]-.02,.075);strip(np.linspace(c[0,0]+.05,c[-1,0]-.05,8),np.full(8,zb+.012),.018,ST,.012)
        for a,b in pil:h=np.interp((a+b)/2,c[:,0],c[:,1]);strip([(a+b)/2]*2,[zb,h],b-a)
        for wx in wh:                                                            # 바퀴집, 타이어, 휠
            y=s*(Wd/2-.005)
            with p.push((x0+wx,y,.31),rx=90 if s<0 else -90):p.lathe(BK,[(.36,.006),(0,.006)],28);p.lathe(RB,[(.31,-.16),(.31,.004),(.295,.016),(.20,.018)],28);p.lathe(GR,[(.20,.018),(.185,.006),(.09,.016),(.075,.012)],24);p.lathe(ST,[(.075,.012),(.05,.030),(0,.031)],16)
        p.box(BK,x0+.95 if van else x0+1.55,(x0+.95 if van else x0+1.55)+.10,s*(Wd/2+.09)-.09,s*(Wd/2+.09)+.09,.98,1.11,.02)
        for dx_ in((1.35,2.55) if van else(2.5,3.35)):p.box(ST,x0+dx_,x0+dx_+.15,s*(Wd/2+.003)-.01,s*(Wd/2+.003)+.01,.80,.825,.004)
        p.box(BK,x0+wh[0]+.40,x0+wh[1]-.40,s*(Wd/2)-.012,s*(Wd/2)+.012,.42,.47,.006)
        p.box('prop_headlamp',x0-.005,x0+.12,s*.60-.15,s*.60+.15,.56,.70,.03);p.box('prop_ledr',x0+L-.09,x0+L+.008,s*.66-.10,s*.66+.10,.70 if not van else .75,.86 if not van else 1.05,.02)
    p.box(BK,x0-.012,x0+.05,-.42,.42,.58,.69,.01);p.box(ST,x0-.016,x0-.010,-.40,.40,.64,.65,.002);p.box(BK,x0-.02,x0+.1,-.72,.72,.30,.42,.03);p.box(BK,x0+L-.1,x0+L+.02,-.72,.72,.34,.46,.03)
    for s in(0,1):
        with p.push((x0-.022 if s==0 else x0+L+.022,0,0),rz=-90 if s==0 else 90):p.box(WH,-.165,.165,-.002,.004,.44,.605,.001);p.quad(PR,(-.165,-.0035,.44),(.33,0,0),(0,0,.165),A['plate'])
    if taxi:
        with p.push((x0+2.35,0,1.485)):p.box(WH,-.07,.07,-.20,.20,0,.13,.03);[(p.push(rz=r),p.quad(LI,(-.15,-.0715,.018),(.30,0,0),(0,0,.095),A['taxi']),p.pop()) for r in(-90,90)]
        with p.push((x0+1.80,.45,1.12),rz=-90):p.box(BK,-.10,.10,-.02,.02,0,.08,.004);p.quad(LI,(-.095,-.0215,.004),(.19,0,0),(0,0,.072),A['vacant'])
    p.solid(x0,x0+L,-Wd/2,Wd/2,0,H)
for nm,m,v,t in(('taxi_yellow','prop_paint_yellow',0,1),('taxi_green','prop_paint_green',0,1),('taxi_black','prop_paint_black',0,1),('van_white','prop_paint_white',1,0)):PROPS[nm]=((lambda p,m=m,v=v,t=t:car(p,m,v,t)),'floor',('밴' if v else '택시')+' 길이 4.7. 앞이 -x, 옆면이 -y')
# ================= JR 서쪽 개찰구 쪽 (사진: 2016년)
P2,L2,LE='prop_print2','prop_lit2','prop_led'
def scaled(p,fn,sx,sz,z0,z1,sy=1.):
    """만든 소품의 폭을 sx배, 높이를 sz배로 바꾸고 z0을 z1로 옮긴다"""
    q=P();fn(q);k=np.array([sx,sy,sz]);t=np.array([0,0,z1-z0*sz])
    for m,g in q.g.items():
        if g[4]:p.tri(m,np.concatenate(g[0])*k+t,np.concatenate(g[1])/k,np.concatenate(g[2]),np.concatenate(g[3]))
    S=np.diag([*k,1.]);S[:3,3]=t
    for b,m in q.col:p.col.append((b,p.M[-1]@S@m))
# 고미자와 VTQ·MCV·ITR 제원: 본체 폭 500, 위 끝 1500, 접객부 아래 끝 750mm. 위의 머리판과 옆 틈은 눈대중
def ticket(p,k,body,side):
    """벽 매립형 발매기. z=0이 바닥, 0.75~1.95. 아랫면이 0.24 나오고 화면 면이 12.4도 뒤로 기운다"""
    w=.36;sec=[(0,.75),(-.225,.75),(-.24,.765),(-.24,.80),(-.06,1.62),(-.06,1.95),(0,1.95)];p.ext(body,sec,-w,w,mats=[body]*3+[None]+[body]*3)          # 기운 면은 판이 덮지 않는 자리만 따로
    for x in(-w,w-.012):p.ext(side,[(0,.752),(-.247,.752),(-.247,.803),(-.067,1.623),(-.067,1.948),(0,1.948)],x,x+.012)      # 이웃 기계와의 경계 띠
    p.box(WH,-w+.014,w-.014,-.078,-.06,1.66,1.905,.004,skip='Y');p.quad(L2,(-w+.022,-.0795,1.69),(.676,0,0),(0,0,.181),A['tk_hd_'+k])
    with p.push((0,-.24,.80),rx=-12.38):
        X0,X1=-.315,.225
        for a,b,c,d in((-w+.0125,X0,.003,.8395),(X1,w-.0125,.003,.8395),(X0,X1,.003,.015),(X0,X1,.315,.33),(X0,X1,.70,.725),(X0,X1,.79,.8395)):p.quad(body,(a,0,c),(b-a,0,0),(0,0,d-c))
        p.box(GR,X0,X1,-.022,.004,.015,.315,.008,skip='Y');p.quad(P2,(X0+.012,-.0232,.022),(X1-X0-.024,0,0),(0,0,.276),A['tk_ct']);u=lambda q:X0+.012+q/560*(X1-X0-.024);v=lambda q:.298-q/300*.276
        for a,b,c,d,m in((30,250,52,96,BK),(30,250,166,206,BK),(300,420,56,120,ST),(300,530,170,270,BK)):p.box(GR if m==BK else ST,u(a),u(b),-.032,-.022,v(d),v(c),.004,skip='Y');p.box(m if m==BK else DK,u(a)+.012,u(b)-.012,-.0335,-.032,v(d)+.010,v(c)-.010,.0,skip='Y') if m==BK else p.box(BK,u(352),u(366),-.0335,-.032,v(112),v(64),0,skip='Y')
        p.box(OR if k=='k' else GN if k=='g' else BL,u(44),u(236),-.037,-.0335,v(100),v(94),.001,skip='Y')
        p.box(DK,X0,X1,-.030,.004,.330,.700,.010,skip='Y');p.quad(L2,(X0+.030,-.0315,.349),(X1-X0-.06,0,0),(0,0,.334),A['tk_sc_'+k])
        p.ext(WH,[(-.004,.725),(-.045,.722),(-.048,.730),(-.030,.785),(-.004,.79)],X0-.01,X1+.01);p.quad(P2,(X0,-.0478-.0012,.7305),(X1-X0,0,0),(0,.0175,.0535),A['tk_bl'],n=(0,-.95,.31))
        p.box(WH,.245,.337,-.004,.002,.33,.53,.001,skip='Y');p.quad(P2,(.248,-.0052,.334),(.086,0,0),(0,0,.184),A['tk_st']);p.box(BL,.25,.332,-.016,.002,.20,.29,.006,skip='Y');p.quad(LI,(.257,-.0172,.21),(.068,0,0),(0,0,.068),A['gate_ic'])
        with p.push((.291,-.0,.62),rx=90):p.lathe(ST,[(.026,0),(.026,.006),(.022,.008)],16);p.lathe(DK,[(.022,.005),(0,.005)],16)
    p.solid(-w,w,-.24,0,.75,1.95)
for k,b,s,no in(('g',GN,WH,'초록 지정석용'),('p','prop_pink','prop_magenta','분홍 정기권용'),('k','prop_gate',DK,'검정 일반용')):PROPS['ticket_'+dict(g='green',p='pink',k='black')[k]]=((lambda p,a=(k,b,s):scaled(p,lambda q:ticket(q,*a),.5/.54,.75/.87,.75,.75)),'wall',f'벽 매립형 승차권 발매기, {no}. 폭 0.667(기계 0.50), z=0이 바닥(0.75~1.78), 돌출 0.26. 0.72 간격으로 붙임')
def atm(p,m,k):
    w,D=.475,.45;p.box(m,-w,w,.36,D,.0,2.10,.004,skip='z')
    for x in(-w,w-.03):p.ext(m,[(.36,0),(-.06,0),(-.06,1.02),(-.02,1.16),(.02,1.80),(.36,1.80)],x,x+.03)
    p.box(m,-w,w,-.10,.36,1.80,2.10,.012,skip='Y');p.quad(L2,(-w+.02,-.1015,1.84),(2*w-.04,0,0),(0,0,.2275),A['atm_h'+k]);p.quad('prop_glow',(-w+.06,.30,1.798),(2*w-.12,0,0),(0,-.34,0));p.box(DK,-w+.03,w-.03,-.05,.36,0,.03,0,skip='zY')
    s=.30;b=[(.36,.03),(-.22,.03),(-.22,.70),(-.26,.76),(-.41,.80),(-.44,.84),(-.44,.89),(-.42,.91),(-.19,.98),(-.02,1.42),(.03,1.46),(.36,1.46)];p.ext('prop_gate',b,-s,s,smooth=50)
    for x in(-s-.02,s):p.ext(WH,[(.36,.0),(-.235,.0),(-.235,.70),(-.275,.755),(-.425,.79),(-.46,.84),(-.46,.90),(-.42,.945),(-.215,1.0),(-.045,1.45),(.02,1.49),(.36,1.49)],x,x+.02,smooth=50)
    a=np.degrees(np.arctan2(.17,.44))
    with p.push((0,-.19,.98),rx=-a):p.box(DK,-.235,.235,-.014,.004,.07,.43,.008,skip='Y');p.quad(L2,(-.215,-.0152,.10),(.43,0,0),(0,0,.30),A['atm_s'+k])
    a=np.degrees(np.arctan2(.07,.23))
    with p.push((0,-.42,.91),rx=a):p.box(GR,-.26,-.02,.03,.20,-.004,.008,.003,skip='z');p.box(BK,-.24,-.04,.05,.18,.008,.0095,0,skip='z');p.quad(P2,(.04,.035,.0025),(.17,0,0),(0,.157,0),A['atm_kp'])
    for x0,x1,z in((-.24,-.06,1.02-.40),(.06,.20,1.02-.40)):p.box(GR,x0,x1,-.232,-.22,z-.03,z+.03,.004,skip='Y');p.box(BK,x0+.015,x1-.015,-.234,-.232,z-.008,z+.008,0,skip='Y')
    p.quad(P2,(-.13,-.2215,.16),(.26,0,0),(0,0,.33),A['atm_n'+k]);p.box(WH,.325,.435,.345,.36,1.10,1.25,.002,skip='Y');p.quad(P2,(.33,.3435,1.105),(.10,0,0),(0,0,.127),A['atm_n'+k])
    p.box(DK,-.05,.05,.30,.36,1.60,1.66,.01);p.solid(-w,w,-.10,D,0,2.1);p.solid(-s,s,-.45,.36,0,1.4)
PROPS['atm_red']=(lambda p:atm(p,RD,'r'),'floor','빨간 현금인출기 부스 0.95x0.91x2.10');PROPS['atm_blue']=(lambda p:atm(p,'prop_blue','b'),'floor','파란 현금인출기 부스 0.95x0.91x2.10')
def board(p,i):
    W,H,D=2.4,1.1,.2;p.box('prop_boardgrey',-W/2,W/2,-D,0,0,H,.004,skip='y');pass
    for k in(0,1):
        z=H-(k+1)*H/2+.028;p.box(BK,-W/2+.03,W/2-.03,-D-.006,-D+.002,z,z+.305,.003,skip='Y');p.quad(LE,(-W/2+.04,-D-.0075,z+.004),(W-.08,0,0),(0,0,.296),A[f'led_{i}{k}'])
        for a,b in((z-.028,z),(z+.305,z-.028+H/2)):p.quad(P2,(-W/2+.002,-D-.0075,a),(W-.004,0,0),(0,0,b-a),sub(A[f'brd_{i}'],0,1-b/H,1,1-a/H))
    p.box(DK,-W/2,W/2,-D-.0088,-D+.001,H/2-.003,H/2+.003,0,skip='Y');p.box(ST,-W/2,W/2,-D-.0085,0,-.02,0,.003);p.box(ST,-W/2,W/2,-D-.0085,0,H,H+.02,.003)
for i in range(5):PROPS[f'train_board_{i+1}']=((lambda p,i=i:scaled(p,lambda q:board(q,i),.6875,.6875,0,0,.75)),'wall',f'열차 안내 전광판 5칸 중 {i+1}번째. 1.65x0.15x0.756(글자 한 자 약 96mm), z=0이 판의 아래 끝')
def hang2(p,w,h,dr,k,n):
    d=.12;p.box(DK,-w/2-.02,w/2+.02,-d/2,d/2,-dr-h-.02,-dr+.02,.006)
    for r in(0,180):
        with p.push(rz=r):p.quad(L2,(-w/2,-d/2-.0015,-dr-h),(w,0,0),(0,0,h),A[k])
    for x in np.linspace(-w*.42,w*.42,n):p.tube(ST,[(x,0,-dr+.02),(x,0,0)],.012,8);p.cyl(ST,(x,0),.035,-.012,0,14)
PROPS['sign_west_gate']=(lambda p:hang2(p,3.,.315,.25,'sg_gate',3),'ceil','초록 매단 안내판 "新宿駅 西口改札" 3.0x0.315, 양면. 봉 0.25, 아래 끝은 천장에서 0.585');PROPS['sign_direction']=(lambda p:hang2(p,3.,.3375,.25,'sg_dir',3),'ceil','노란 매단 방향 안내판 3.0x0.34, 양면. 봉 0.25, 아래 끝은 천장에서 0.61')
@prop('floor','어두운 틀의 지도 기둥 1.4x1.4x2.0, 옆면마다 B0 한 장 네 장(지도, 노란 출구 안내, 노선도, 구내도)')
def map_pillar(p):
    s,H=.70,2.0;F='prop_slate';a=.515;z0,z1=.40,1.856;e=a+.015
    for r,k in enumerate('abcd'):
        with p.push(rz=90*r):
            p.quad(F,(-s,-s,0),(2*s,0,0),(0,0,z0-.015));p.quad(F,(-s,-s,z1+.015),(2*s,0,0),(0,0,H-z1-.015))
            for x in(-s,e):p.quad(F,(x,-s,z0-.015),(s-e,0,0),(0,0,z1-z0+.03))
            for b in((-e,e,z0-.015,z0),(-e,e,z1,z1+.015),(-e,-a,z0,z1),(a,e,z0,z1)):p.box(ST,b[0],b[1],-s-.008,-s+.01,b[2],b[3],.003,skip='Y')
            p.quad(P2,(-a,-s-.0095,z0),(2*a,0,0),(0,0,z1-z0),A['mp_'+k]);p.box(DK,-s-.012,s+.012,-s-.012,-s+.0,0,.09,.004,skip='zY')
    p.quad(F,(-s,-s,H),(2*s,0,0),(0,2*s,0));p.solid(-s,s,-s,s,0,H)
# 개찰기(사진 2016): 스테인리스 옆판, 연두 테두리와 문짝, 양 끝이 둥글고 가운데가 낮은 윗면
def gate(p,flap=1,end=0):
    L=GL/2;w=GW/2;c=np.radians(np.linspace(0,90,6));r=.13;E,Lo='prop_gategreen',.86
    top=[(-L,.03)]+[(-L+r-r*np.cos(t),GH-r+r*np.sin(t)) for t in c]+[(-L+.40,GH),(-L+.56,Lo),(L-.56,Lo),(L-.40,GH)]+[(L-r+r*np.sin(t),GH-r+r*np.cos(t)) for t in c]+[(L,.03)]
    p.ext(ST,top[::-1],-w+.012,w-.012,smooth=30);q=np.array(top);T=np.gradient(q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);n=np.stack([-T[:,1],T[:,0]],1);n[:,0]*=1;inn=q-n*.035
    for sg in(-1,1):                                                         # 옆판 가장자리를 따라가는 연두 테두리
        x0,x1=sorted((sg*(w-.012),sg*w));X=[]
        for a,b,N in((q,q,None),):
            V=np.array([[(x0,*u),(x1,*u)] for u in q+n*.004]);p.grid(E,V,np.array([[(0,*m)]*2 for m in n]),np.zeros(V.shape[:2]+(2,)))
            V=np.array([[(sg*w,*u),(sg*w,*m)] for u,m in zip(q+n*.004,inn)]);p.grid(E,V,np.array([sg,0,0.]),np.zeros(V.shape[:2]+(2,)))
            V=np.array([[(sg*w,*m),(sg*(w-.012),*m)] for m in inn]);p.grid(E,V,np.array([[(0,*(-m))]*2 for m in n]),np.zeros(V.shape[:2]+(2,)))
        ys=np.unique(np.r_[inn[1:-1,0],np.linspace(-L+.04,L-.04,9)]);o=np.argsort(inn[1:-1,0],kind='stable');zt=np.interp(ys,inn[1:-1,0][o],inn[1:-1,1][o]);xx=sg*(w-.0112)
        V=np.array([[(xx,y,.03+(z-.03)*t) for t in(0,.06,.35,.65,.93,1)] for y,z in zip(ys,zt)]);p.grid(ST,V,np.array([sg,0,0.]),np.stack([V[...,1]*.8,V[...,2]*.8],-1))
        for y in(-L+.42,0,L-.42):p.box(DK,min(sg*(w-.012),sg*(w-.010)),max(sg*(w-.012),sg*(w-.010)),y-.002,y+.002,.06,Lo-.06,0)
    p.box(DK,-w+.02,w-.02,-L+.02,L-.02,0,.03,0,skip='zZ');V=np.array([[(-w+.014,*u),(w-.014,*u)] for u in(q+n*.0025)[3:-3]]);p.grid(BK,V,np.array([[(0,*m)]*2 for m in n[3:-3]]),np.zeros(V.shape[:2]+(2,)))
    for r_ in(0,180):
        with p.push(rz=r_):
            p.box(BK,-.08,.08,-L+.15,-L+.36,GH,GH+.014,.005,skip='z');p.quad(LI,(-.066,-L+.165,GH+.0152),(.132,0,0),(0,.132,0),A['gate_ic']);p.quad(LI,(-.066,-L+.303,GH+.0152),(.132,0,0),(0,.05,0),A['gate_led'])
            p.box(ST,-.05,.05,-.25,-.13,Lo,Lo+.006,.002,skip='z');p.box(BK,-.034,.034,-.20,-.18,Lo+.006,Lo+.0068,0,skip='z');p.box(DK,-.075,.075,-L-.004,-L+.002,.50,.74,.002,skip='Y');p.quad(LI,(-.06,-L-.0055,.56),(.12,0,0),(0,0,.12),A['gate_ok' if r_==0 else 'gate_no'])
    for on,sg in((flap,1),(end,-1)):
        if on:
            for y in(-.42,.42):a,b=sorted((sg*(w-.01),sg*(w+.02)));p.box(DK,a,b,y-.05,y+.05,.52,.82,.006);a,b=sorted((sg*(w+.02),sg*(w+.27)));p.box(E,a,b,y-.012,y+.012,.56,.80,.010)
    p.solid(-w,w,-L,L,0,GH)
# ================= 오다큐 백화점 입구와 서쪽 지하 개찰구 (사진: 2016년)
P3,L3,TR='prop_print3','prop_lit3','prop_tread'
def odq(p,cl,cr,flap=0):
    """개찰기(공개 사진 153: 서쪽 지하 개찰구, 2022년). 좌우 반쪽의 색이 다르고, 앞면은 아래로 갈수록 안으로 휜다. 원점·간격은 gate와 같다"""
    L=GL/2;w=GW/2;yi=L-.17;zt=.87;CY='prop_cyan'
    pr=np.array([(.09,.075),(.09,.16),(.078,.25),(.045,.34),(.014,.42),(0,.50),(0,.62),(0,.725)]);tp=np.array([(0,.725),(.004,.775),(.022,.820),(.058,.850),(.10,.864),(.17,zt)])
    def skin(m,pts,x0,x1,o=.003):                                              # 앞면 곡선을 따라가는 얇은 껍질
        T=np.gradient(pts,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);n=np.stack([-T[:,1],T[:,0]],1);q=pts+n*o;V=np.array([[(x,-L+a,z) for x in(x0,x1)] for a,z in q]);p.grid(m,V,np.array([[(0,*m_)]*2 for m_ in n]),np.stack([V[...,0],V[...,2]],-1))
    for q in(0,180):
        c=(cl,cr) if q==0 else(cr,cl)
        with p.push(rz=q):
            full=np.r_[pr,tp[1:]];V=np.array([[(w,-L+a+(L-yi-a)*t,z) for t in(0,.5,1)] for a,z in full])
            for sg in(1,-1):p.grid(ST,V*[sg,1,1],np.array([sg,0,0.]),np.stack([V[...,1],V[...,2]],-1))
            for s,k in((-1,c[0]),(1,c[1])):
                x0,x1=sorted((s*.0015,s*w));skin(k,pr,x0,x1);skin(WH if s<0 and k==BL else k,tp,x0,x1)
                p.box(ST,*sorted((s*(w-.004),s*(w+.001))),-L-.004,-L+.004,.45,.725,.001)
            p.box(BK,-w,w,-L-.0036,-L+.002,.7225,.7275,0,skip='Y');p.box(GR,-.0015,.0015,-L-.0036,-L+.002,.50,.7225,0,skip='Y')
            p.box(BK,-.088,-.014,-L-.006,-L,.575,.665,.002,skip='Y');p.quad(L3,(-.083,-L-.0072,.582),(.064,0,0),(0,0,.076),A['oq_ar' if c[0]==BL else 'oq_ic'])
            p.box(ST,-w+.001,w-.001,-L+.083,-L+.10,.062,.078,.002,skip='Y')
            ya,yb=-yi+.012,-yi+.235                                            # 접힌 문짝(하늘색) 자리
            for u0,u1,z0,z1 in((-yi,yi,.075,.42),(-yi,yi,.715,zt),(-yi,ya,.42,.715),(yb,-yb,.42,.715),(-ya,yi,.42,.715)):p.quad(ST,(w,u0,z0),(0,u1-u0,0),(0,0,z1-z0))
            for y in(ya,-yb):p.box(CY,w-.001,w+.008,y,y+yb-ya,.42,.715,.004,skip='x');p.box(ST,w,w+.010,y+(yb-ya if y<0 else -.012),y+(yb-ya+.012 if y<0 else 0),.41,.725,.003,skip='x')
            for a,b in((.4195,.4205),(.7145,.7155)):p.box(DK,w,w+.0008,yb+.013,-yb-.013,a,b,0,skip='x')
            for y in(-.02,.36):
                for z in(.775,.805):p.box(WH,w,w+.0015,y-.30,y-.18,z,z+.014,0,skip='x')
            for s in(-1,1):p.quad(WH,(min(s*.036,s*w),-yi,zt),(w-.036,0,0),(0,2*yi,0)) if q==0 else None
            y=-yi+.0;p.box(BK,-.094,-.042,y,y+.13,zt,zt+.010,.003,skip='z');p.quad(LI,(-.092,y+.02,zt+.0112),(.048,0,0),(0,.048,0),A['gate_ic']);p.box(BK,-.090,-.046,y+.30,y+.62,zt,zt+.004,.001,skip='z')
            t=np.radians(np.linspace(0,90,7));R=.115;arc=np.stack([.105+R-R*np.cos(t),zt+.015+R*np.sin(t)],1);skin(c[0],arc,-.0355,-.0005,.0015);skin(c[1],arc,.0005,.0355,.0015);skin(YE,arc[2:6],-.031,-.020,.0025)
            p.box(BK,.034,.0362,-L+.30,L-.30,.905,.932,0,skip='x')
    b=L-.105;t=np.radians(np.linspace(0,90,7));e=[(b-.115+.115*np.cos(a),zt+.015+.115*np.sin(a)) for a in t];p.ext(ST,[(-b,zt),(b,zt)]+e+[(-y,z) for y,z in e[::-1]],-.0345,.0345,smooth=30)
    p.box(DK,-w+.012,w-.012,-L+.10,L-.10,0,.075,0,skip='zZ')
    if flap:
        for y in(-.30,.30):p.box(ST,w,w+.02,y-.02,y+.02,.44,.72,.004);p.box(CY,w+.02,w+.27,y-.012,y+.012,.47,.70,.010)
    p.solid(-w,w,-L,L,0,GH)
SA='prop_salmon'
for n,a,b,f,t in(('gate',BL,SA,1,'파랑·분홍'),('gate_bb',BL,BL,1,'파랑·파랑'),('gate_pp',SA,SA,1,'분홍·분홍'),('gate_pb',SA,BL,1,'분홍·파랑'),('gate_end',BL,BL,0,'파랑·파랑, 문짝 없음(줄 끝)')):PROPS['odq_'+n]=((lambda p,v=(a,b,f):odq(p,*v)),'floor',f'오다큐식 개찰기, 앞머리 {t}. gate와 원점·크기가 같음'+(', 문짝은 +x 쪽' if f else ''))
def oticket(p,k,sc):
    """발매기. z=0이 바닥, 0.80~2.00. 뒤 색 판 위에 기울어진 기계가 붙는다"""
    w=.40;x0,x1=-.225,.365;d=.012;q=A['oq_bk_'+k];BZ='prop_magenta' if k=='p' else WH;zt=1.735
    for a,b,z0,z1 in((-w,x0,.80,2.),(x0,w,zt,2.),(x1,w,.80,zt)):p.quad(P3,(a,-d,z0),(b-a,0,0),(0,0,z1-z0),sub(q,(a+w)/.8,(2-z1)/1.2,(b+w)/.8,(2-z0)/1.2))
    p.quad(WH,(-w,0,.80),(0,-d,0),(0,0,1.2),n=(-1,0,0));p.quad(WH,(w,-d,.80),(0,d,0),(0,0,1.2),n=(1,0,0));p.quad(WH,(-w,-d,2.),(2*w,0,0),(0,d,0))
    p.ext(WH,[(0,.80),(-.255,.80),(-.268,.812),(-.268,.86),(-.045,1.70),(-.03,zt),(0,zt)],x0,x1,mats=[WH]*3+[None]+[WH]*3)
    H=np.hypot(.223,.84);c=(x0+x1)/2;W2=(x1-x0)/2
    with p.push((c,-.268,.86),rx=-np.degrees(np.arctan2(.223,.84))):
        a=W2-.03
        for u in((-W2,-a,0,H),(a,W2,0,H),(-a,a,0,.012),(-a,a,.272,.29),(-a,a,.664,.69),(-a,a,.80,H)):p.quad(WH,(u[0],0,u[2]),(u[1]-u[0],0,0),(0,0,u[3]-u[2]))
        p.box(GR,-a,a,-.010,.004,.012,.272,.004,skip='Y');p.quad(P3,(-a+.008,-.0112,.018),(2*a-.016,0,0),(0,0,.248),A['oq_ct'])
        for u0,u1,z0,z1 in((-.225,-.115,.17,.232),(-.080,.025,.17,.232),(-.225,-.03,.045,.115)):p.box(ST,u0,u1,-.020,-.010,z0,z1,.004,skip='Y');p.box(BK,u0+.012,u1-.012,-.0215,-.020,z0+.012,z1-.012,0,skip='Y')
        p.box(WH,.085,.225,-.028,-.010,.035,.118,.010,skip='Y');p.box(BK,.10,.21,-.0295,-.028,.055,.10,0,skip='Y')
        p.box(BZ,-a+.0,a,-.030,.004,.29,.664,.014,skip='Y');p.box(DK,-.195,.195,-.033,-.030,.325,.632,.002,skip='Y');p.quad(L2 if sc[:2]=='tk' else L3,(-.187,-.0345,.333),(.374,0,0),(0,0,.291),A[sc])
        p.box(GR,.212,.245,-.034,-.030,.42,.52,.002,skip='Y');p.box(GR,-.245,-.212,-.034,-.030,.42,.52,.002,skip='Y')
        p.box(GR,-a,a,-.006,.004,.69,.80,.003,skip='Y');p.quad(P3,(-a+.02,-.0072,.692),(2*a-.04,0,0),(0,0,.106),A['oq_tp'])
    p.solid(-w,w,-.29,0,.80,2.)
for k,n,s,t in(('b','blue','oq_sc_b','파랑, 4번 きっぷ'),('c','blue2','oq_sc_b','파랑, 5번 きっぷ'),('w','white','tk_sc_p','흰색, 3번 定期券'),('p','pink','oq_sc_p','분홍, 6번 チャージ専用')):PROPS['odq_ticket_'+n]=((lambda p,k=k,s=s:scaled(p,lambda q:oticket(q,k,s),.5/.59,.75/.935,.80,.75)),'wall',f'오다큐 승차권 발매기, {t}. 폭 0.678(기계 0.50), z=0이 바닥(0.75~1.71), 돌출 0.29')
@prop('floor','내려가는 에스컬레이터 두 대. 폭 3.1, 길이 7.0. 원점은 입구 쪽 끝의 바닥 가운데이고 +y로 내려간다. 끝에서 발판 z=-2.4')
def escalator_down(p):
    Y1,R,T=2.4,1.2,np.tan(np.radians(30));y2=Y1+R/2;z2=-(R-np.sqrt(R*R-R*R/4))
    f=lambda y:np.where(y<Y1,0,np.where(y<y2,-(R-np.sqrt(np.maximum(R*R-(np.clip(y,Y1,y2)-Y1)**2,0))),z2-(y-y2)*T))
    fl=lambda a,b,s=.3:np.unique(np.r_[np.arange(a,b,s),np.linspace(Y1,y2,6) if a<Y1<b else a,a,b].round(5))
    def strip(m,a,b,ys,n):                                                     # 발판 선 f(y)를 따라가는 띠. a, b는 (x, f에서의 높이)
        k=max(1,int(np.ceil(np.hypot(a[0]-b[0],a[1]-b[1])/.3)));t=np.linspace(0,1,k+1);a,b=np.array(a,float),np.array(b,float);z=f(ys);g=np.gradient(z,ys)
        V=np.array([[(*(a+(b-a)*q)[:1],y,h+(a+(b-a)*q)[1]) for q in t] for y,h in zip(ys,z)]);N=np.array([[(0,-s,1.) if n=='u' else (n,0,0)]*(k+1) for s in g],float);N/=np.linalg.norm(N,axis=-1,keepdims=True)
        p.grid(m,V,N,np.stack([V[...,1],V[...,0]+V[...,2]],-1))
    E0,C0,END=.42,1.0,7.0;DZ=.13
    p.quad(P3,(-1.55,0,.004),(3.1,0,0),(0,E0,0),sub(A['es_pl'],0,.4,1,1))
    for cx in(-.775,.775):
        with p.push((cx,0,0)):
            p.quad(P3,(-.50,E0,.004),(1.,0,0),(0,C0-.05-E0,0),sub(A['es_pl'],0,0,1,.6));p.quad(P3,(-.50,C0-.05,.006),(1.,0,0),(0,.05,0),A['es_cb'])
            for k in range(15):
                y=C0+.4*k;z=float(f(np.array(y+.2)))-.004;p.quad(TR,(-.497,y,z),(.994,0,0),(0,.4,0),A['es_tr'],div=(3,2))
                if k<14:
                    zn=float(f(np.array(y+.6)))-.004
                    if z-zn>.004:p.quad(TR,(.497,y+.4,zn),(-.994,0,0),(0,0,z-zn),sub(A['es_tr'],0,.1,1,.55))
            for s in(-1,1):
                ys=fl(E0,END);out=s*.775;strip(ST,(s*.50,DZ),(s*.50,-.24),ys,-s);strip(BK,(s*.499,.075),(s*.499,.055),fl(C0,END),-s)
                strip(ST,(s*.50,DZ),(s*.595,DZ),ys,'u');strip(DK,(s*.595,DZ+.002),(s*.645,DZ+.002),ys,'u');strip(ST,(s*.645,DZ),(out,DZ),ys,'u')
                a,b=sorted((s*.50,out));p.quad(ST,(a,E0,0),(b-a,0,0),(0,0,DZ))
                if s*cx>0:strip(ST,(out,DZ),(out,-.30),ys,s)
                # 손잡이: 아래 되돌림 -> 반원 -> 위쪽 직선 -> 경사
                zc,rr=.60,.35;yc=E0+rr+.02;h=zc+rr;th=np.radians(np.linspace(-90,90,15));g=lambda o:[(s*.62,y,z) for y,z in[(yc+.30,zc-rr+o)]+[(yc-(rr-o)*np.cos(t),zc+(rr-o)*np.sin(t)) for t in th]+[(y,float(f(np.array(y)))+h-o) for y in fl(yc+.2,END)]]
                p.tube(RB,g(0),.034,10);p.tube(ST,g(.040),.014,6)
                p.box(BK,s*.62-.055,s*.62+.055,yc+.26,yc+.50,DZ,zc-rr+.07,.012,skip='z')
                # 유리: 투명 재질이 없어 판은 비우고 모서리와 고정쇠만 만든다
                for y in(1.35,2.45,3.55,4.65,5.75,6.85):zz=float(f(np.array(y)));p.box('prop_glassedge',s*.62-.005,s*.62+.005,y-.004,y+.004,zz+DZ,zz+h-.05,0,skip='zZ')
                for y in(1.0,1.9,3.0,4.1,5.2,6.3):
                    zz=float(f(np.array(y)))
                    with p.push((s*.62,y,zz+DZ),rx=0 if y<Y1 else -30):p.box(ST,-.016,.016,-.06,.06,-.01,.05,.004,skip='z')
            with p.push((-.62,E0+.02,0)):p.box(WH,-.075,.075,-.03,-.022,.44,.56,.002);p.quad(P3,(-.072,-.0315,.443),(.144,0,0),(0,0,.114),A['es_ca'])
    for x0,x1 in((-1.55,-1.275),(-.275,.275),(1.275,1.55)):
        p.solid(x0,x1,E0,y2,-.3,.98)
        with p.push((0,y2,z2),rx=-30):p.solid(x0,x1,0,(END-y2)/np.cos(np.radians(30)),-.2,.85)
    p.solid(-1.275,1.275,0,Y1+.2,-.15,0)
    with p.push((0,Y1+.2,0),rx=-30):p.solid(-1.275,1.275,0,(END-Y1-.2)/np.cos(np.radians(30)),-.15,0)
@prop('floor','어두운 회색 사각 기둥 감싸개 1.5x1.5. 높이 3.6은 천장 위로 묻히게 잡은 것. 앞(-y)과 뒤(+y)에 B0 포스터 틀, 옆면에 빨간 표시등')
def pillar_dark(p):
    s,H=.75,3.6;F='prop_charcoal';a,z0,z1=.55,.70,2.226
    for q,k in((0,'pl_a'),(180,'pl_b')):
        with p.push(rz=q):
            for u in((-s,s,0,z0),(-s,s,z1,H),(-s,-a,z0,z1),(a,s,z0,z1)):p.quad(F,(u[0],-s,u[2]),(u[1]-u[0],0,0),(0,0,u[3]-u[2]))
            for b in((-a,a,z0,z0+.035),(-a,a,z1-.035,z1),(-a,-a+.035,z0+.035,z1-.035),(a-.035,a,z0+.035,z1-.035)):p.box(BK,b[0],b[1],-s-.022,-s,b[2],b[3],.004,skip='Y')
            p.quad(P3,(-a+.035,-s-.0235,z0+.035),(2*a-.07,0,0),(0,0,z1-z0-.07),A[k])
            p.box(WH,-a-.11,-a-.05,-s-.012,-s,1.02,1.12,.003,skip='Y');p.box(BK,-a-.095,-a-.065,-s-.0135,-s-.012,1.04,1.07,0,skip='Y')
            for x in(-.70,.70):p.box(BK,x-.002,x+.002,-s-.0008,-s+.002,.08,H,0,skip='Y')
        with p.push(rz=90+q):
            p.quad(F,(-s,-s,0),(2*s,0,0),(0,0,H));p.box(BK,-.002,.002,-s-.0008,-s+.002,.08,H,0,skip='Y')
        with p.push(rz=q):p.box(DK,-s-.006,s+.006,-s-.006,-s,0,.08,.002,skip='zY')
        with p.push(rz=90+q):p.box(DK,-s-.006,s+.006,-s-.006,-s,0,.08,.002,skip='zY')
    with p.push((s,-.45,1.55),rz=90):
        with p.push(rx=90):p.lathe(RD,[(.055,0),(.055,.012),(.045,.040),(.02,.055),(0,.058)],20)
        p.box(GR,-.11,.11,-.006,0,-.42,-.18,.003,skip='Y');p.box(WH,-.07,.07,-.0075,-.006,-.27,-.235,0,skip='Y')
    p.quad(F,(-s,-s,H),(2*s,0,0),(0,2*s,0));p.solid(-s,s,-s,s,0,H)
@prop('wall','백화점 층별 안내판(상호는 지어냄). 폭 2.0 높이 1.5, z=0이 바닥(0.70~2.20)')
def store_directory(p):
    p.box('prop_brick',-1.,1.,-.035,0,.70,2.20,.004,skip='Y');p.quad(P3,(-.994,-.0365,.706),(1.988,0,0),(0,0,1.488),A['sd_main']);p.solid(-1.,1.,-.035,0,.7,2.2)
if __name__=='__main__':
    O=os.path.dirname(os.path.abspath(__file__))+'/../npz/';man={}
    for k,(fn,kind,note) in PROPS.items():
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        rg=np.random.default_rng(sum(map(ord,k)));p=P();fn(p);d=p.out();np.savez_compressed(O+k+'.npz',**d);V=np.concatenate([d[q] for q in d if q.endswith('/v')]);t=sum(len(d[q]) for q in d if q.endswith('/f'));man[k]=dict(kind=kind,note=note,tris=int(t),min=np.round(V.min(0),3).tolist(),max=np.round(V.max(0),3).tolist(),mats=[q[:-2] for q in d if q.endswith('/v')])
        print(f'{k:16s}{kind:6s}{t:7d}',np.round(V.max(0)-V.min(0),2),flush=True)
    if len(sys.argv)<2:json.dump(man,open(O+'../props.json','w'),ensure_ascii=False,indent=1)
