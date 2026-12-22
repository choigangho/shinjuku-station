"""소품 그림. 전부 코드로 그린다(사진을 쓰지 않음). 상표·상품·광고는 모두 지어낸 것.
prop_atlas.png 4096x4096 한 장 + 금속·나무 결. 자리표는 atlas.json (u0,v0,u1,v1)."""
import numpy as np,json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tex/')
FONT='/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf'
rg=np.random.default_rng(5);ART={};K=(26,26,30);W=(250,250,248)
fnt=lambda s:ImageFont.truetype(FONT,int(s))
def T(d,xy,t,s,fill=K,a='mm',w=0):d.text(xy,t,font=fnt(s),fill=fill,anchor=a,stroke_width=w,stroke_fill=fill)
def fit(d,xy,t,s,mw,fill=K,a='mm',w=0):
    while fnt(s).getlength(t)+2*w>mw and s>8:s-=1
    T(d,xy,t,s,fill,a,w)
def art(w,h):
    def f(fn):
        im=Image.new('RGB',(w,h),W);d=ImageDraw.Draw(im);r=fn(im,d,w,h);ART[fn.__name__]=r if r is not None else im;return fn
    return f
def grad(w,h,a,b,hor=False):
    t=np.linspace(0,1,w if hor else h);t=t[None,:,None] if hor else t[:,None,None]
    return Image.fromarray(np.broadcast_to((np.array(a)*(1-t)+np.array(b)*t),(h,w,3)).astype('u1'))
def noise(n,m,s):
    a=G(rg.standard_normal((n,m)).astype('f4'),s,mode='wrap');return a/a.std()
def arrow(d,x,y,r,ang,c):
    a=np.radians(ang);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    for P in([(-1,-.13),(.7,-.13),(.7,.13),(-1,.13)],[(1,0),(.2,-.85),(-.12,-.85),(.62,0)],[(1,0),(.2,.85),(-.12,.85),(.62,0)]):d.polygon([tuple(np.array([x,y])+r*(R@np.array(p))) for p in P],fill=c)
def man(d,x,y,s,c):d.ellipse([x-.17*s,y-s,x+.17*s,y-.66*s],fill=c);d.rounded_rectangle([x-.26*s,y-.62*s,x+.26*s,y+.1*s],.1*s,fill=c);d.rectangle([x-.2*s,y,x-.03*s,y+.8*s],fill=c);d.rectangle([x+.03*s,y,x+.2*s,y+.8*s],fill=c)
# ---------- 상품 16x16칸(칸 128). 0~5행 봉지, 6~9행 상자, 10~12행 병, 13행 캔, 14행 컵, 15행 잡지
PAL=[(206,38,42),(232,112,28),(244,196,44),(62,146,72),(34,98,172),(112,58,138),(238,232,216),(232,160,178),(64,48,42),(148,98,58),(24,146,146),(248,248,246),(150,190,60),(20,40,90)]
WD=['せんべい','みかん','ラムネ','塩味','珈琲','抹茶','のり','牛乳','カレー','いちご','チョコ','だんご','新宿','クッキー','ほうじ茶','最中','羊羹','うすしお','ポテト','こんぶ','あられ','のど飴','グミ','焼菓子','黒糖','柿の種']
def cellart(i,j):
    c=128;im=Image.new('RGB',(c,c));d=ImageDraw.Draw(im);k=rg.choice(len(PAL),3,replace=False);a,b,e=[PAL[q] for q in k];w=WD[rg.integers(len(WD))]
    lum=lambda q:q[0]*.3+q[1]*.6+q[2]*.1;tx=lambda q:(40,28,26) if lum(q)>140 else (252,250,244)
    if 10<=j<14:w=['緑茶','ほうじ茶','水','麦茶','コーラ','珈琲','オレンジ','ソーダ','紅茶','ぶどう','微糖','カフェオレ'][rg.integers(12)]
    if j<10:
        im.paste(grad(c,c,a,tuple(int(q*.78) for q in a)),(0,0));q=rg.integers(5)
        if q==0:d.ellipse([14,50,114,140],fill=b)
        if q==1:d.polygon([(0,128),(0,80),(128,46),(128,128)],fill=b)
        if q==2:d.rectangle([0,30,128,72],fill=b)
        if q==3:
            for z in range(-128,128,26):d.polygon([(z,128),(z+13,128),(z+141,0),(z+128,0)],fill=b)
        if q==4:d.rounded_rectangle([14,20,114,112],14,fill=b)
        for _ in range(rg.integers(3,8)):u,v,r=rg.integers(20,108),rg.integers(80,116),rg.integers(6,13);d.ellipse([u-r,v-r*.7,u+r,v+r*.7],fill=e,outline=tuple(int(z*.7) for z in e))
        d.rounded_rectangle([12,34,116,70],8,fill=W if lum(b)<150 else (60,30,34));fit(d,(64,52),w,30,96,(170,30,36) if lum(b)<150 else W,w=1)
        fit(d,(64,20),['新発売','期間限定','お徳用','国産素材','東京みやげ'][rg.integers(5)],15,90,tx(a));T(d,(100,118),f'{rg.integers(4,20)*10}g',11,tx(a))
        if j<6:
            for z in(3,7,121,125):d.line([0,z,c,z],fill=tuple(int(q*.6) for q in a))
        else:d.rectangle([0,0,127,127],outline=tuple(int(q*.7) for q in a),width=2)
    elif j<14:
        liq=[(196,120,30),(120,150,40),(236,238,240),(90,46,20),(240,150,30),(214,226,234),(200,40,44)][rg.integers(7)]
        x=np.linspace(0,1,c)[None,:,None];sh=.72+.28*np.abs(np.sin(x*np.pi*4+.6));base=np.ones((c,c,1))*np.array(liq if j<13 else a)*sh;im=Image.fromarray(np.clip(base,0,255).astype('u1'));d=ImageDraw.Draw(im)
        if j<13:
            d.rectangle([0,0,c,12],fill=[W,(210,40,40),(40,110,60),(30,80,170)][rg.integers(4)]);d.rectangle([0,50,c,100],fill=b)
            for z in(32,96):fit(d,(z,75),w,26,58,tx(b),w=1)
            d.line([0,52,c,52],fill=e,width=3);d.line([0,97,c,97],fill=e,width=3)
        else:
            d.rectangle([0,0,c,6],fill=(190,190,194));d.rectangle([0,121,c,128],fill=(190,190,194))
            for z in(32,96):d.ellipse([z-24,30,z+24,92],fill=b);fit(d,(z,61),w,24,44,tx(b),w=1)
    elif j==14:
        im.paste(grad(c,c,(250,248,240),(226,222,210)),(0,0));d.rectangle([0,40,c,104],fill=a)
        for z in(32,96):fit(d,(z,72),w,26,58,tx(a),w=1)
    else:
        im.paste(grad(c,c,b,a),(0,0));fit(d,(64,20),['週刊新宿','旅と街','東京散歩','駅の本','暮らし'][rg.integers(5)],30,118,tx(b),w=1);man(d,84,84,38,e)
        for z in range(4):d.rectangle([8,50+z*16,8+rg.integers(20,48),57+z*16],fill=W)
    return im
@art(2048,2048)
def goods(im,d,w,h):
    for j in range(16):
        for i in range(16):im.paste(cellart(i,j),(i*128,j*128))
def bez(d,p,c,w):d.line([tuple(q) for q in p],fill=c,width=w,joint='curve')
# ---------- 로커
@art(1024,170)
def lock_head(im,d,w,h):
    im.paste(grad(w,h,(246,246,243),(228,228,224)),(0,0));d.rounded_rectangle([30,26,150,146],12,fill=(38,70,150));d.rectangle([62,46,118,92],outline='white',width=7);d.rectangle([84,96,96,132],fill='white');d.rectangle([96,118,110,126],fill='white')
    T(d,(180,66),'コインロッカー',62,(34,50,110),'lm',1);T(d,(184,126),'Coin Lockers   Small / Medium / Large',30,(70,74,90),'lm');T(d,(990,60),'ご利用は3日以内',26,(90,90,96),'rm')
@art(300,1100)
def lock_side(im,d,w,h):
    im.paste(grad(w,h,(244,243,240),(236,235,231)),(0,0));d.rounded_rectangle([75,50,225,200],14,fill=(38,70,150));d.rectangle([112,76,188,136],outline='white',width=9);d.rectangle([143,140,157,184],fill='white');d.rectangle([157,166,174,176],fill='white')
    for i,c in enumerate('コインロッカ'):T(d,(150,290+i*108),c,96,K,w=1)
    d.line([150,896,150,966],fill=K,width=10);T(d,(150,1030),'Coin Lockers',34,K)
@art(420,760)
def lock_pay(im,d,w,h):
    im.paste(grad(w,h,(58,62,70),(34,37,44)),(0,0));d.rectangle([40,40,380,300],fill=(16,20,28));d.rectangle([52,52,368,288],fill=(28,86,160));T(d,(210,96),'ご希望の操作を',30,'white');T(d,(210,134),'選んでください',30,'white')
    for i,(t,c) in enumerate((('預ける',(240,150,30)),('取り出す',(40,160,90)))):d.rounded_rectangle([70+i*146,170,204+i*146,264],10,fill=c);T(d,(137+i*146,217),t,28,'white',w=1)
    d.rounded_rectangle([50,340,230,470],10,fill=(20,130,190));T(d,(140,386),'IC',50,'white',w=1);T(d,(140,436),'カードをタッチ',22,'white')
    d.rounded_rectangle([260,340,372,400],6,fill=(150,152,156));d.rectangle([312,350,320,390],fill=(12,12,12));T(d,(316,424),'100円硬貨',20,'white');d.rectangle([260,450,372,462],fill=(10,10,10));d.rectangle([50,520,370,560],fill=(12,12,14));T(d,(210,590),'領収書・暗証番号票',22,(210,210,214));d.rounded_rectangle([120,630,300,720],8,fill=(18,18,20))
@art(256,128)
def lock_num(im,d,w,h):
    im.paste((244,196,60),[0,0,w,h])
    for i in range(4):
        x=i*64;d.rectangle([x,0,x+63,63],fill=(248,248,246),outline=(170,170,168));T(d,(x+32,32),['400','600','800','空'][i],28,[(30,50,120)]*3+[(20,130,60)] and [(30,50,120),(30,50,120),(30,50,120),(20,130,60)][i],w=1)
        d.rectangle([x,64,x+63,127],fill=(34,48,104));T(d,(x+32,96),f'{12+i*7:02d}',34,'white',w=1)
# ---------- 자판기
def vend(name,c,c2):
    @art(520,380)
    def f(im,d,w,h):
        im.paste(grad(w,h,c,tuple(int(q*.85) for q in c)),(0,0))
        d.rounded_rectangle([20,24,250,200],10,fill=c2);T(d,(135,80),'つめた〜い',38,(30,110,200),w=1);T(d,(135,146),'あったか〜い',36,(210,50,40),w=1)
        d.rounded_rectangle([290,20,500,220],10,fill=(176,178,182));d.rectangle([310,36,410,76],fill=(18,24,18));T(d,(360,56),'130',32,(90,240,110));d.rounded_rectangle([430,36,484,76],5,fill=(120,122,126));d.rectangle([454,42,460,70],fill=(8,8,8))
        d.rectangle([310,96,484,116],fill=(16,16,18));T(d,(397,136),'千円札',20);d.rounded_rectangle([310,152,400,208],8,fill=(24,120,190));T(d,(355,180),'IC',34,'white',w=1);d.ellipse([430,154,476,200],fill=(200,40,40))
        d.rounded_rectangle([20,236,500,360],14,fill=c2);T(d,(260,284),['まいにち ごくごく','ひとやすみ、ひとやすみ'][name=='vend_b'],40,tuple(int(q*.8) for q in c) if sum(c)<600 else (30,80,160),w=1);T(d,(260,334),'TOKYO DRINK STAND',26,(100,100,104))
    ART[name]=ART.pop('f')
vend('vend_a',(206,22,30),(250,248,244));vend('vend_b',(238,240,244),(214,230,246))
@art(1024,96)
def vend_btn(im,d,w,h):
    im.paste(grad(w,h,(236,236,240),(208,208,214)),(0,0))
    for i in range(10):
        x=8+i*102;hot=i>6;T(d,(x+44,24),['130円','150円','160円'][i%3],26,K,w=1);d.rounded_rectangle([x+4,44,x+84,86],8,fill=(220,60,50) if hot else (40,120,210),outline='white',width=3);T(d,(x+44,65),'あったか' if hot else 'つめたい',17,'white')
@art(1024,150)
def vend_top(im,d,w,h):im.paste(grad(w,h,(214,24,34),(170,10,20)),(0,0));T(d,(512,76),'飲みもの  DRINKS',84,'white',w=2)
# ---------- 안내
@art(1000,560)
def info_map(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(238,238,230))
    for q in range(70):
        u,v=rg.integers(0,w-60),rg.integers(60,h-40);d.rectangle([u,v,u+rg.integers(26,120),v+rg.integers(20,76)],fill=[(216,206,188),(200,216,198),(206,212,226),(236,216,176),(226,196,196)][q%5],outline=(180,176,166))
    for q in range(9):x=int(rg.integers(w));bez(d,[(x,60),(x+rg.integers(-60,60),h//2),(x+rg.integers(-90,90),h)],'white',14)
    for q in range(5):y=int(rg.integers(80,h));bez(d,[(0,y),(w//2,y+rg.integers(-30,30)),(w,y+rg.integers(-40,40))],'white',14)
    bez(d,[(430,60),(470,300),(440,h)],(120,124,130),34);bez(d,[(430,60),(470,300),(440,h)],W,4)
    d.rectangle([0,0,w,58],fill=(44,96,60));T(d,(24,30),'駅周辺案内図   Station Area Map',34,'white','lm',1);d.ellipse([388,276,424,312],fill=(222,30,34));T(d,(380,294),'現在地',26,(200,20,26),'rm',1)
@art(200,260)
def info_i(im,d,w,h):d.rectangle([0,0,w,h],fill=(36,84,160));d.ellipse([78,34,122,78],fill='white');d.rounded_rectangle([82,96,118,204],6,fill='white');T(d,(100,234),'案内 Info',26,'white')
@art(760,1080)
def map_board(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(240,242,236));d.rectangle([0,0,w,96],fill=(30,36,60));T(d,(30,48),'西口地下 フロアマップ',48,'white','lm',1)
    for k in range(3):
        y=130+k*290;d.rounded_rectangle([24,y,w-24,y+262],10,fill=(252,252,250),outline=(200,200,196),width=3);T(d,(60,y+36),f'B{k+1}',44,(30,60,150),'lm',1)
        for q in range(26):u=rg.integers(130,w-130);v=rg.integers(y+18,y+200);d.rectangle([u,v,u+rg.integers(24,90),v+rg.integers(18,56)],fill=[(248,206,150),(190,222,196),(196,210,238),(240,196,206)][q%4],outline=(255,255,255),width=2)
        d.line([140,y+230,w-60,y+230-rg.integers(80)],fill=(230,170,40),width=8)
    for q in range(6):d.rectangle([40+q*118,1016,66+q*118,1042],fill=[(248,206,150),(190,222,196),(196,210,238),(240,196,206),(230,170,40),(222,30,34)][q]);T(d,(72+q*118,1029),['食品','売店','改札','衣料','点字','現在地'][q],22,K,'lm')
# ---------- 식당 포스터
def dish(im,cx,cy,r,kind):
    S=np.asarray(im).astype('f4');h,w=S.shape[:2];y,x=np.mgrid[0:h,0:w];X=(x-cx)/r;Y=(y-cy)/(r*.62);q=np.hypot(X,Y);n1,n2=noise(h,w,3),noise(h,w,12)
    def put(m,c,sh):S[:]=np.where(m[...,None],np.clip(np.array(c)*sh[...,None],0,255),S)
    sdw=np.exp(-np.clip(np.hypot(X,(Y-.12))-.96,0,9)*7)*.35;S*= (1-sdw)[...,None]
    put(q<1,(246,243,236),.93+.07*np.cos(q*3)-.12*(q>.94));put(q<.80,(238,234,226),.95+.05*q)
    sauce=(q<.77+.02*n2)&(X>-.12+.08*np.sin(Y*5))
    if kind=='set':
        put((np.hypot(X+.35,Y-.1)<.36),(60,34,26),1+0*q);put((np.hypot(X+.35,Y-.1)<.31),(252,250,244),.90+.06*n1);put((np.hypot(X-.38,(Y-.22)*1.1)<.33),(52,30,24),1+0*q);put((np.hypot(X-.38,(Y-.22)*1.1)<.28),(186,130,62),.95+.1*n2)
        put((np.abs(X-.2)<.45)&(np.abs(Y+.42)<.19+.02*n2),(170,96,38),.9+.16*n1);[put((np.hypot(X-.2-t,(Y+.42)*.8)<.05),(230,190,110),1+.1*n1) for t in(-.3,-.1,.1,.3)]
    else:
        put((q<.76+.02*n2)&~sauce,(252,250,240),.93+.055*n1);put(sauce,(112,52,16),1+.10*n2+.07*n1);put(sauce&(n2>1.35),(170,96,40),1+.05*n1)
        for t in range(6):
            a=X*np.cos(.25)+Y*.62*np.sin(.25);b=-X*np.sin(.25)+Y*np.cos(.25);u=a+.42-t*.155;m=(np.abs(u)<.068)&(np.abs(b+.08)<.40-.03*abs(t-2.5));put(m,(206,136,56),.88+.13*n1+.2*(u<-.03));put(m&(np.abs(u)<.03)&(np.abs(b+.08)<.33),(244,222,184),.95+.05*n1)
        for t in range(9):put(np.hypot(X-.52-rg.normal(0,.08),Y+.2-rg.normal(0,.12))<.035,[(200,40,30),(90,150,50)][t%2],1+0*q)
    return Image.fromarray(np.clip(S,0,255).astype('u1'))
def food(name,kind,t1,t2,pr):
    @art(600,900)
    def f(im,d,w,h):
        im.paste(grad(w,h,(252,214,30),(244,186,12)),(0,0));d.rectangle([0,0,w,150],fill=(176,24,22));fit(d,(300,76),t1,92,560,(255,236,150),w=3);im2=dish(im,300,470,262,kind);d=ImageDraw.Draw(im2)
        d.rounded_rectangle([30,690,570,790],16,fill=(120,20,16));fit(d,(300,740),t2,54,500,'white',w=1);T(d,(330,846),pr,86,(176,24,22),w=3);T(d,(500,862),'円(税込)',30,(120,20,16));T(d,(120,846),'大盛無料',34,(120,20,16),w=1);return im2
    ART[name]=ART.pop('f')
food('curry_a','curry','カツカレー','揚げたて ロースかつ','680');food('curry_b','set','日替わり定食','ごはん・味噌汁つき','750')
@art(1400,130)
def curry_sign(im,d,w,h):im.paste(grad(w,h,(236,238,242),(214,217,224)),(0,0));T(d,(700,66),'カレーと定食  みなみ屋',78,(28,38,84),w=2)
@art(760,560)
def notice(im,d,w,h):
    im.paste(Image.fromarray(np.clip(np.array([92,120,96])+noise(h,w,1)[...,None]*5,0,255).astype('u1')),(0,0))
    for i in range(3):
        u=22+i*244;d.rectangle([u+4,28,u+232,h-20],fill=(60,80,64));d.rectangle([u,22,u+228,h-28],fill=(252,252,250));c=[(30,60,140),(190,96,20),(180,30,34)][i];d.rectangle([u,22,u+228,84],fill=c);T(d,(u+114,53),['お知らせ','工事のご案内','ご注意'][i],34,'white',w=1)
        for q in range(9):d.rectangle([u+18,108+q*24,u+206-rg.integers(70),114+q*24],fill=(110,110,112))
        d.rectangle([u+24,340,u+204,480],fill=[(196,214,234),(244,216,168),(236,196,196)][i]);man(d,u+114,420,62,c);[d.ellipse([u+k-5,28,u+k+5,38],fill=(200,40,40)) for k in(14,214)]
# ---------- 소방·AED·비상구
@art(500,300)
def hydrant(im,d,w,h):d.rectangle([0,0,w,h],fill=(186,20,24));T(d,(250,120),'消 火 栓',96,'white',w=2);T(d,(250,220),'FIRE HYDRANT',44,'white')
@art(200,200)
def alarm_btn(im,d,w,h):d.rectangle([0,0,w,h],fill=(186,20,24));d.ellipse([20,20,180,180],fill=(214,214,210));d.ellipse([34,34,166,166],fill=(200,22,26));d.ellipse([66,66,134,134],fill=(236,236,232));T(d,(100,152),'強く押す',20,'white')
@art(120,420)
def ext_sign(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(200,22,26))
    for i,c in enumerate('消火器'):T(d,(60,80+i*128),c,96,'white',w=2)
@art(300,300)
def aed(im,d,w,h):
    r=(214,30,40);d.rectangle([0,0,w,h],fill=(250,250,248));d.pieslice([60,20,154,114],180,360,fill=r);d.pieslice([146,20,240,114],180,360,fill=r);d.polygon([(61,66),(239,66),(150,170)],fill=r);d.polygon([(158,44),(126,100),(150,100),(140,142),(176,86),(152,86)],fill=W);T(d,(150,222),'AED',84,r,w=2);T(d,(150,280),'自動体外式除細動器',26,K)
@art(720,240)
def exit_g(im,d,w,h):
    g=(8,140,70);d.rectangle([0,0,w,h],fill=(246,252,246));d.rectangle([20,20,250,220],fill=g);d.rectangle([180,44,236,220],fill=(246,252,246))
    c=(246,252,246);d.ellipse([122,36,156,70],fill=c);bez(d,[(130,80),(112,138)],c,34);bez(d,[(112,138),(150,164),(140,210)],c,18);bez(d,[(110,138),(84,176),(44,180)],c,18);bez(d,[(136,84),(168,112),(186,100)],c,13);bez(d,[(120,84),(84,98),(76,128)],c,13)
    T(d,(270,92),'非常口',104,g,'lm',3);T(d,(276,186),'EXIT',66,g,'lm',2);arrow(d,640,120,58,0,g)
@art(300,520)
def stair_v(im,d,w,h):d.rectangle([0,0,w,h],fill=(250,250,248));d.rectangle([0,0,w,190],fill=(250,204,20));T(d,(150,70),'地上',92,K,w=2);T(d,(150,146),'Ground Level',36,K);arrow(d,150,300,78,-55,K);T(d,(150,430),'バス・タクシー',36,K,w=1);T(d,(150,480),'Bus / Taxi',32,K)
@art(300,300)
def no_smoke(im,d,w,h):d.ellipse([24,14,276,266],outline=(210,24,30),width=30);d.rectangle([80,126,190,152],fill=K);d.rectangle([196,126,214,152],fill=(230,120,40));bez(d,[(66,58),(234,222)],(210,24,30),28);T(d,(150,284),'禁煙',26,K,w=1)
# ---------- 화면(가상 광고)
@art(620,1100)
def screen_a(im,d,w,h):
    im.paste(grad(w,h,(6,60,84),(18,150,140)),(0,0));a=np.asarray(im).astype('f4');a+=np.clip(noise(h,w,34),0,3)[...,None]*np.array([10,34,30]);im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
    for q in range(60):x,y,r=rg.integers(w),rg.integers(200,h),rg.integers(4,22);d.ellipse([x-r,y-r,x+r,y+r],outline=(170,240,236),width=2)
    d.rounded_rectangle([230,420,390,960],50,fill=(206,240,240));d.rectangle([272,340,348,430],fill=(206,240,240));d.rectangle([264,310,356,350],fill=(250,250,250));d.rectangle([230,600,390,790],fill=(20,96,160));T(d,(310,670),'みず',66,'white',w=2);T(d,(310,740),'TOKYO WATER',20,'white')
    T(d,(310,110),'すきとおる、',72,'white',w=2);T(d,(310,204),'ひとくち。',72,'white',w=2);T(d,(310,1040),'天然水 550ml  新発売',38,'white');return im
@art(620,1100)
def screen_b(im,d,w,h):
    im.paste(grad(w,h,(18,16,46),(150,60,110)),(0,0));x=0
    while x<w:
        b=rg.integers(36,90);t=rg.integers(420,860);d.rectangle([x,t,x+b,h],fill=(16,14,34))
        for u in range(x+6,x+b-8,13):
            for v in range(t+10,h-240,18):
                if rg.random()<.5:d.rectangle([u,v,u+6,v+9],fill=(250,216,140))
        x+=b
    d.ellipse([400,250,500,350],fill=(252,236,200));T(d,(310,120),'夜の新宿さんぽ',74,'white',w=2);T(d,(310,204),'Shinjuku Night Walk',42,(250,220,160));d.rectangle([0,900,w,h],fill=(240,236,226));T(d,(310,960),'まち歩きマップ 配布中',46,K,w=1);T(d,(310,1040),'観光案内所にて',38,(150,40,80))
@art(1000,560)
def pillar_map(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(222,232,226));bez(d,[(40,470),(960,430)],(120,160,150),6)
    for q in range(16):x=50+q*58;b=rg.integers(60,240);d.rectangle([x,440-b,x+46,440],outline=(90,140,130),width=4);[d.line([x,440-z,x+46,440-z],fill=(150,186,176),width=2) for z in range(20,b,22)]
    T(d,(500,520),'新宿駅西口 まちの地図',42,(60,100,92),w=1)
# ---------- 가게
@art(1600,150)
def store_sign(im,d,w,h):
    im.paste(grad(w,h,(250,248,255),(232,224,248)),(0,0));d.rectangle([0,0,w,16],fill=(112,62,164));d.rectangle([0,h-16,w,h],fill=(112,62,164));T(d,(800,76),'まちなかストア  くすり・お菓子・飲料',86,(92,44,146),w=2)
def pop(name,bg,t1,t2,c):
    @art(360,250)
    def f(im,d,w,h):d.rectangle([0,0,w,h],fill=bg);d.rounded_rectangle([10,10,w-10,h-10],16,outline=c,width=8);fit(d,(180,70),t1,58,310,c,w=2);T(d,(170,168),t2,100,(210,20,30),w=4);T(d,(306,200),'円',44,(210,20,30),w=1)
    ART[name]=ART.pop('f')
pop('pop_a',(255,240,60),'本日の特価','98',(30,30,34));pop('pop_b',(255,255,250),'よりどり3点','300',(200,30,40));pop('pop_c',(255,150,170),'新商品','158',(110,20,60))
@art(1024,40)
def price(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(236,236,230))
    for i in range(11):x=6+i*93;d.rectangle([x,3,x+70,37],fill=[(255,250,120),(252,252,250),(252,252,250)][rg.integers(3)],outline=(190,190,186));T(d,(x+35,20),f'¥{rg.integers(9,40)*10+8}',22,(190,20,26) if rg.random()<.4 else K,w=1)
@art(420,300)
def pos(im,d,w,h):d.rectangle([0,0,w,h],fill=(20,60,110));T(d,(30,50),'お買上点数  3',34,'white','lm');T(d,(30,110),'合計',44,'white','lm',1);T(d,(390,110),'¥486',64,(250,230,90),'rm',2);[d.rounded_rectangle([24+i*130,190,140+i*130,270],8,fill=[(40,150,90),(200,110,30),(150,40,60)][i]) for i in range(3)]
@art(500,900)
def flyers(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(120,96,72))
    for j in range(4):
        for i in range(3):
            u,v=14+i*162,10+j*222;c=PAL[rg.integers(len(PAL))];d.rectangle([u,v,u+148,v+206],fill=W);d.rectangle([u,v,u+148,v+84],fill=c);fit(d,(u+74,v+42),['箱根','温泉','日帰り旅','きっぷ','紅葉','美術館','江の島','まつり'][rg.integers(8)],40,130,W if sum(c)<500 else K,w=1)
            for q in range(5):d.rectangle([u+12,v+104+q*18,u+134-rg.integers(50),v+110+q*18],fill=(130,130,134))
        d.rectangle([0,j*222+190,w,j*222+222],fill=(96,74,54))
# ---------- 개찰기·쓰레기통·차
@art(260,260)
def gate_ic(im,d,w,h):im.paste(grad(w,h,(20,96,210),(10,60,160)),(0,0));d.rounded_rectangle([20,20,240,240],20,outline='white',width=6);T(d,(130,100),'IC',96,'white',w=3);T(d,(130,196),'タッチ',44,'white',w=1)
@art(200,200)
def gate_ok(im,d,w,h):d.rectangle([0,0,w,h],fill=(8,20,12));arrow(d,100,100,78,-90,(70,250,120))
@art(200,200)
def gate_no(im,d,w,h):d.rectangle([0,0,w,h],fill=(20,6,8));d.ellipse([16,16,184,184],fill=(236,40,44));d.rectangle([42,84,158,116],fill=W)
@art(320,120)
def gate_led(im,d,w,h):d.rectangle([0,0,w,h],fill=(6,14,10));T(d,(160,40),'ご利用ありがとう',32,(110,250,150));T(d,(160,86),'残額  1,240円',32,(110,250,150))
for nm,t,e,c in(('bin_a','もえるごみ','Burnable',(200,40,40)),('bin_b','ペットボトル・かん','PET / Cans',(30,90,180)),('bin_c','新聞・雑誌','Papers',(40,130,70))):
    @art(400,160)
    def f(im,d,w,h,t=t,e=e,c=c):d.rectangle([0,0,w,h],fill=c);fit(d,(200,60),t,52,380,'white',w=1);T(d,(200,122),e,40,'white')
    ART[nm]=ART.pop('f')
@art(330,166)
def plate(im,d,w,h):d.rectangle([0,0,w,h],fill=(24,104,56));T(d,(165,40),'新宿 500',36,'white');T(d,(180,110),'・・12',84,'white',w=2);T(d,(34,112),'あ',36,'white')
@art(300,110)
def taxi(im,d,w,h):d.rectangle([0,0,w,h],fill=(252,214,90));T(d,(150,56),'TAXI',76,(150,20,20),w=3)
@art(220,90)
def vacant(im,d,w,h):d.rectangle([0,0,w,h],fill=(14,8,8));T(d,(110,46),'空車',62,(250,70,50),w=2)
def save():
    os.makedirs(O,exist_ok=True);N=4096;im=Image.new('RGB',(N,N),(128,128,128));A={};p=8
    for k,q in dict(curry_a=.8,curry_b=.8,map_board=.8,flyers=.8,pillar_map=.75,screen_a=.85,screen_b=.85,lock_side=.7,info_map=.85,store_sign=.9,curry_sign=.8).items():ART[k]=ART[k].resize([int(z*q) for z in ART[k].size],Image.LANCZOS)
    im.paste(ART['goods'],(0,0));A['goods']=[0,0,.5,.5];rest=sorted((k for k in ART if k!='goods'),key=lambda k:-ART[k].size[1]);reg=[[2048+p,0,N,2048],[0,2048+p,N,N]];cur=[[g[0],g[1],0] for g in reg]
    for k in rest:
        a=ART[k];w,h=a.size
        for g,c in zip(reg,cur):
            if c[0]+w+p>g[2]:nx,ny,ns=g[0],c[1]+c[2]+p,0
            else:nx,ny,ns=c
            if nx+w+p<=g[2] and ny+h+p<=g[3]:break
        else:raise SystemExit('자리 부족 '+k)
        c[:]=[nx+w+p+4,ny,max(ns,h+4)];x,y=nx,ny
        im.paste(a.resize((w+8,h+8)),(x,y));im.paste(a,(x+4,y+4));A[k]=[(x+5)/N,(y+5)/N,(x+w+3)/N,(y+h+3)/N]
    im.save(O+'prop_atlas.png');json.dump(A,open(O+'atlas.json','w'),indent=0)
    b=G(rg.standard_normal((512,512)),(.4,50),mode='wrap');b/=b.std();Image.fromarray(np.clip(np.array([176,176,175.])+(b*6)[...,None],0,255).astype('u1')).save(O+'prop_steel.png')
    b=G(rg.standard_normal((512,512)),(40,1.4),mode='wrap');b/=b.std();Image.fromarray(np.clip(np.array([112,66,42.])+(b*9+noise(512,512,30)*5)[...,None],0,255).astype('u1')).save(O+'prop_wood.png')
if __name__=='__main__':save()
