"""셋째 그림판 prop_atlas3.png(4096x2304): 오다큐 입구·서쪽 지하 개찰구 소품. 상호, 광고, 매장 이름은 모두 지어낸 것."""
import tex as X,numpy as np,json
from tex import *
OLD=set(ART);rg=X.rg=np.random.default_rng(123)
def named(k,w,h,fn):
    im=Image.new('RGB',(w,h),W);r=fn(im,ImageDraw.Draw(im),w,h);ART[k]=r or im
R_=lambda a,b:int(rg.integers(a,b))
# ---------- 발매기 뒤 색 판: 왼쪽 띠와 위쪽 띠에 색, 번호와 이름표
def back(c,n,t,e,tc,nc):
    def f(im,d,w,h):
        d.rectangle([0,0,w,h],fill=(236,238,240))
        if c:im.paste(grad(w,196,c,tuple(int(q*.9) for q in c)),(0,0));d.rectangle([0,0,132,h],fill=c)
        T(d,(68,104),n,132,nc,w=2);d.rounded_rectangle([160,36,w-24,164],8,fill=tc[0]);fit(d,((w+136)/2,82),t,66,w-230,tc[1],w=1);T(d,((w+136)/2,138),e,28,tc[1])
        for y,q in((236,'IC'),(352,'¥')):d.rounded_rectangle([24,y,108,y+92],8,fill=W);T(d,(66,y+34),q,38,(200,30,50) if q=='IC' else (20,70,170),w=1);[d.rectangle([34,y+62+i*10,98-R_(0,20),y+66+i*10],fill=(120,124,134)) for i in range(2)]
        d.rounded_rectangle([20,520,112,760],6,fill=(250,250,248));T(d,(66,544),'ご案内',24,K)
        for i in range(13):d.rectangle([30,566+i*14,102-R_(0,30),571+i*14],fill=(130,134,144))
    return f
named('oq_bk_b',560,840,back((24,84,184),'4','きっぷ','Tickets',(W,(20,60,150)),W));named('oq_bk_c',560,840,back((24,84,184),'5','きっぷ','Tickets',(W,(20,60,150)),W));named('oq_bk_w',560,840,back(None,'3','定期券','Commuter Pass',((52,44,130),W),(40,44,60)));named('oq_bk_p',560,840,back((214,34,84),'6','チャージ専用','IC Charge Only',(W,(200,24,74)),W))
def top(c):
    def f(im,d,w,h):
        im.paste(grad(w,h,(222,224,226),(206,208,212)),(0,0))
        for i,(t,q) in enumerate((('1000',(60,110,190)),('5000',(130,80,160)),('IC',(230,120,40)),('硬貨',(110,114,124)),('¥',c))):x=30+i*106;d.rounded_rectangle([x,24,x+88,84],8,fill=q);T(d,(x+44,54),t,30,W,w=1);d.rectangle([x+8,96,x+80,101],fill=(130,134,144));d.rectangle([x+8,108,x+60,113],fill=(130,134,144))
    return f
named('oq_tp',560,130,top((214,34,84)))
def ct(im,d,w,h):
    im.paste(grad(w,h,(196,198,200),(176,178,182)),(0,0))
    for x,y,t in((24,20,'おさつ'),(200,20,'カード'),(24,142,'硬貨'),(380,142,'きっぷ')):T(d,(x,y),t,22,(40,42,50),'lm')
    d.rounded_rectangle([392,14,536,58],8,fill=(200,40,40));T(d,(464,37),'とりけし',24,W)
named('oq_ct',560,260,ct)
def sp(im,d,w,h):
    im.paste(grad(w,h,(255,240,246),(250,214,228)),(0,0));d.rectangle([0,0,w,58],fill=(206,30,80));T(d,(w/2,30),'IC カードへチャージ',34,W,w=1)
    for q,t in enumerate(('1,000円','2,000円','3,000円','5,000円','10,000円','English')):x,y=24+(q%2)*262,78+(q//2)*102;d.rounded_rectangle([x,y,x+246,y+88],10,fill=(206,30,80) if q<5 else (110,114,124));T(d,(x+123,y+46),t,40,W,w=1)
named('oq_sc_p',560,390,sp)
def sb(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(226,236,250));d.rectangle([0,0,w,56],fill=(24,84,184));T(d,(w/2,30),'きっぷを買う',34,W,w=1)
    for q in range(16):x,y=20+(q%4)*131,74+(q//4)*60;d.rounded_rectangle([x,y,x+120,y+50],7,fill=(40,104,200));T(d,(x+60,y+26),str(130+q*30+(q//5)*20),32,W,w=1)
    for x,t,c in((20,'IC チャージ',(230,120,30)),(290,'English',(90,96,110))):d.rounded_rectangle([x,322,x+250,376],8,fill=c);T(d,(x+125,350),t,30,W,w=1)
named('oq_sc_b',560,390,sb)
# ---------- 백화점 층별 안내
BR=(164,58,60)
def sd(im,d,w,h):
    im.paste(grad(w,h,(172,62,64),(156,52,56)),(0,0));T(d,(60,78),'みどり野百貨店のご案内',74,W,'lm',2);T(d,(w-50,84),'Floor Guide',38,(250,226,220),'rm');d.rectangle([50,136,w-50,141],fill=(250,232,226))
    FL=[('8','レストラン街','Restaurants'),('7','催し物会場・美術','Event Hall'),('6','紳士服・スポーツ','Menswear'),('5','こども・おもちゃ','Kids & Toys'),('4','インテリア・家具','Living'),('3','婦人服','Womenswear'),('2','婦人靴・バッグ','Shoes & Bags'),('1','化粧品・アクセサリー','Cosmetics'),('B1','和洋菓子・お惣菜','Sweets & Deli'),('B2','生鮮食品・ワイン','Food Market')]
    for i,(n,t,e) in enumerate(FL):
        y=166+i*62;d.rectangle([50,y,620,y+56],fill=(250,246,240) if i%2 else (244,234,226));d.rectangle([50,y,136,y+56],fill=(120,30,38) if n[0]!='B' else (190,130,40));T(d,(93,y+29),n,38,W,w=1);T(d,(152,y+20),t,27,(60,24,28),'lm');T(d,(152,y+44),e,17,(130,90,90),'lm')
        for q in range(3):d.ellipse([506+q*36,y+14,534+q*36,y+42],fill=PAL[(i*3+q)%6])
    d.rectangle([50,790,620,848],fill=(120,30,38));T(d,(335,820),'営業時間  10:00-20:30',34,W,w=1)
    for i in range(3):                                                        # 사진 세 장 자리
        x=650+i*182;d.rectangle([x-5,161,x+171,301],fill=(200,150,70));im.paste(grad(166,130,PAL[(i*4+3)%7],PAL[(i*2+1)%7]),(x,166))
        for q in range(9):u,v=R_(x+4,x+130),R_(170,268);d.ellipse([u,v,u+R_(14,34),v+R_(12,26)],fill=PAL[R_(0,13)])
    for x,t,c in((650,'本館のご案内',(196,30,44)),(924,'別館のご案内',(40,44,140))):
        d.rectangle([x,326,x+256,756],fill=(250,250,248));d.rectangle([x,326,x+256,392],fill=(40,44,140));T(d,(x+128,360),t,34,W,w=1)
        d.rectangle([x+14,406,x+242,470],fill=c);T(d,(x+128,439),'春の味めぐり' if x<700 else '会員カード',32,W,w=1)
        for q in range(13):d.rectangle([x+20,488+q*17,x+236-R_(0,90),494+q*17],fill=(120,124,134) if q%4 else c)
        d.rectangle([x,716,x+256,756],fill=(40,44,140))
    T(d,(650,790),'いらっしゃいませ。ごゆっくりお買い物ください。',22,(255,240,236),'lm');T(d,(650,826),'Welcome to Midorino Department Store',24,(255,240,236),'lm')
named('sd_main',1200,900,sd)
# ---------- 기둥 포스터 두 장
def p1(im,d,w,h):
    im.paste(grad(w,h,(120,18,34),(46,8,20)),(0,0))
    for q in range(70):
        a=rg.uniform(0,6.28);r=rg.uniform(20,250);x,y=w/2+r*np.cos(a),h*.50+r*.98*np.sin(a);s=R_(16,46)
        for k in range(5):b=k*1.2566+a;d.ellipse([x+s*.5*np.cos(b)-s*.42,y+s*.5*np.sin(b)-s*.42,x+s*.5*np.cos(b)+s*.42,y+s*.5*np.sin(b)+s*.42],fill=[(250,206,212),(240,150,166),(255,236,232),(220,80,104)][q%4])
        d.ellipse([x-s*.16,y-s*.16,x+s*.16,y+s*.16],fill=(250,206,60))
    T(d,(w/2,90),'冬の贈りもの',78,W,w=2);T(d,(w/2,160),'WINTER GIFT',38,(250,206,120),w=1);d.rectangle([0,h-140,w,h],fill=(250,244,236));T(d,(w/2,h-92),'みどり野百貨店',50,(120,18,34),w=1);T(d,(w/2,h-38),'本館 7階 催し物会場',30,(80,40,44))
def p2(im,d,w,h):
    im.paste(grad(w,h,(30,70,120),(200,216,226)),(0,0));d.ellipse([70,210,180,320],fill=(255,240,200))
    for q,c in enumerate(((110,140,170),(70,104,140),(40,72,104))):
        y=430+q*100;d.polygon([(0,h)]+[(x,y+60*np.sin(x/(70-q*12)+q*2)+R_(-16,16)) for x in range(0,w+20,20)]+[(w,h)],fill=c)
    d.polygon([(200,h-140),(290,560),(320,560),(480,h-140)],fill=(170,150,120));T(d,(w/2,86),'湖のまちへ',84,W,w=2);T(d,(w/2,150),'特急で 80分',44,W,w=1)
    d.rectangle([0,h-140,w,h],fill=(20,40,80));T(d,(w/2,h-92),'みずうみ観光協会',48,W,w=1);T(d,(w/2,h-38),'日帰りきっぷ 発売中',30,(250,220,120))
named('pl_a',640,905,p1);named('pl_b',640,905,p2)                                  # B0 비율
def ar(im,d,w,h):d.rectangle([0,0,w,h],fill=(236,240,255));c=(40,70,220);d.line([w/2,30,w/2,h-14],fill=c,width=22);d.line([22,h*.56,w/2,24,w-22,h*.56],fill=c,width=22,joint='curve')
def ic(im,d,w,h):d.rectangle([0,0,w,h],fill=(236,240,255));T(d,(w/2,h/2+4),'IC',104,(40,70,220),w=5)
named('oq_ar',128,152,ar);named('oq_ic',128,152,ic)
# ---------- 에스컬레이터: 발판 한 칸(폭 1.0 x 깊이 0.4), 승강판, 주의 표시
def tr(im,d,w,h):
    x=np.arange(w);g=np.where(x%8<4,150,46)[None,:,None]*np.ones((h,1,3));g=g+rg.normal(0,4,(h,w,1));Y=np.array([232,186,20.]);k=np.where(x%8<4,1.,.55)[None,:,None]
    g[:,:26]=(Y*k)[:,:26];g[:,-26:]=(Y*k)[:,-26:];g[-14:]=Y*k;g[:5]=24;return Image.fromarray(np.clip(g,0,255).astype('u1'))
named('es_tr',800,320,tr)
def pl(im,d,w,h):
    g=np.full((h,w,3),158.)+rg.normal(0,3,(h,w,1));y=np.arange(h);g[y%14<5]*=.72;g[:10]=90;g[-10:]=90;return Image.fromarray(np.clip(g,0,255).astype('u1'))
named('es_pl',800,560,pl)
def cb(im,d,w,h):x=np.arange(w);return Image.fromarray(np.where((x%8<4)[None,:,None],[[[238,192,24]]],[[[150,116,10]]]).repeat(h,0).astype('u1'))
named('es_cb',800,40,cb)
def ca(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(214,34,40));T(d,(w/2,40),'ご注意',46,W,w=2);d.rectangle([14,78,w-14,h-14],fill=W)
    for q,t in enumerate(('手すりにつかまる','黄色い線の内側に','歩かず 立ちどまる')):T(d,(w/2,112+q*42),t,27,K)
named('es_ca',300,240,ca)
def save3():
    N,M=4096,2304;im=Image.new('RGB',(N,M),(128,128,128));A={};x=y=8;sh=0
    for k in sorted((k for k in ART if k not in OLD),key=lambda k:-ART[k].size[1]):
        a=ART[k];w,h=a.size
        if x+w+16>N:x=8;y+=sh+8;sh=0
        assert y+h+12<=M,(k,y,h)
        im.paste(a.resize((w+8,h+8)),(x,y));im.paste(a,(x+4,y+4));A[k]=[(x+5)/N,(y+5)/M,(x+w+3)/N,(y+h+3)/M];x+=w+12;sh=max(sh,h+4)
    im.save(O+'prop_atlas3.png');json.dump(A,open(O+'atlas3.json','w'),indent=0)
if __name__=='__main__':save3()
