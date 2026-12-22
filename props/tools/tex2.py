"""둘째 그림판 prop_atlas2.png(4096x2816): 개찰구 쪽 소품. 문구와 상표는 지어낸 것, 역 이름만 실제."""
import tex as X,numpy as np,json
from tex import *
OLD=set(ART);rg=X.rg=np.random.default_rng(77);NV=(24,34,78);GR_=(0,140,70)
def named(k,w,h,fn):
    im=Image.new('RGB',(w,h),W);r=fn(im,ImageDraw.Draw(im),w,h);ART[k]=r or im
# ---------- LED: 16점 글자를 점으로 찍는다
def led(rows,w=822,dot=3):
    n=w//dot;a=np.zeros((len(rows)*17+1,n,3),'f4')
    for j,parts in enumerate(rows):
        for x,t,c in parts:
            m=Image.new('L',(n,17));ImageDraw.Draw(m).text((x,1),t,font=fnt(15),fill=255);a[j*17:j*17+17]+=((np.asarray(m)>105)[...,None]*np.array(c,'f4'))
    y,x=np.mgrid[0:dot,0:dot];k=(np.hypot(x-1,y-1)<1.2)*1.;b=np.kron(np.clip(a,0,255).max(2)>0,np.ones((dot,dot)));o=np.repeat(np.repeat(a,dot,0),dot,1)*np.tile(k,(a.shape[0],n))[...,None]
    return Image.fromarray(np.clip(o+9+np.tile(k,(a.shape[0],n))[...,None]*9,0,255).astype('u1'))
RE,GE,OG,CY,WT=(255,60,40),(90,240,110),(255,160,40),(90,200,255),(235,235,225)
LINES=[('中央線（快速）','Chuo Line Rapid','東京方面',(240,90,30),'快速','東京'),('中央線（快速）','Chuo Line Rapid','高尾方面',(240,90,30),'快速','高尾'),('中央本線（特急）','Limited Express','松本方面',(60,60,200),'特急','松本'),('中央・総武線','Chuo-Sobu Line','千葉方面',(250,210,30),'各停','千葉'),('山手線（内回り）','Yamanote Line','渋谷方面',(140,200,60),'各停','品川'),('山手線（外回り）','Yamanote Line','池袋方面',(140,200,60),'各停','上野'),('湘南新宿ライン','Shonan-Shinjuku','横浜方面',(230,60,40),'快速','小田原'),('埼京線','Saikyo Line','大宮方面',(30,150,100),'通快','川越'),('宇都宮線','Utsunomiya Line','大宮方面',(240,130,40),'普通','宇都宮'),('成田方面（特急）','Airport Express','成田空港',(200,40,50),'特急','成田空港')]
TRK=[8,12,10,13,14,15,2,4,1,6]
for i in range(5):
    def plate(im,d,w,h,i=i):
        im.paste(grad(w,h,(128,130,134),(112,114,118)),(0,0))
        for k in(0,1):
            a,b,c,col,_,_=LINES[i*2+k];y=k*h//2;T(d,(20,y+38),a,40,W,'lm',1);T(d,(22,y+82),b,24,(232,232,234),'lm');x=560;d.rectangle([x,y+14,x+26,y+94],fill=col);T(d,(x+44,y+38),c,34,W,'lm');T(d,(x+46,y+80),f'Track {TRK[i*2+k]}',24,(232,232,234),'lm')
    named(f'brd_{i}',1200,550,plate)
    for k in(0,1):
        q=LINES[i*2+k];h0=6;r=[]
        for j in(0,1):
            mm=int(rg.integers(2,28))+j*30;r.append([(4,q[4],[RE,CY,OG][(i+k)%3]),(76,f'{h0+j}:{mm:02d}',GE),(136,q[5],OG),(230,str(TRK[i*2+k]),GE)])
        ART[f'led_{i}{k}']=led(r)
# ---------- 매단 안내판
def s1(im,d,w,h):im.paste(grad(w,h,(24,160,84),(6,128,62)),(0,0));T(d,(620,82),'新宿駅  西口改札',112,W,'lm',3);T(d,(624,178),'Shinjuku Sta.  West Gate',48,W,'lm',1);d.rounded_rectangle([420,40,560,180],16,fill=W);[d.rounded_rectangle([446+q*36,80,464+q*36,160],5,fill=(10,132,66)) for q in range(3)];d.ellipse([474,52,500,76],fill=(10,132,66))
named('sg_gate',2000,210,s1)
def s2(im,d,w,h):im.paste(grad(w,h,(255,206,24),(246,186,6)),(0,0));arrow(d,130,112,82,-90,K);T(d,(270,82),'西新宿方面   高層ビル街方面',100,K,'lm',2);T(d,(274,180),'for Nishi-Shinjuku   for Skyscraper District',46,K,'lm');T(d,(1660,82),'西口広場',72,K,'lm',1);T(d,(1662,180),'West Plaza',40,K,'lm')
named('sg_dir',2000,225,s2)
# ---------- 발매기
def hd(t,e,c,n):
    def f(im,d,w,h):im.paste(grad(w,h,c,tuple(int(q*.86) for q in c)),(0,0));fit(d,(w/2-34,58),t,60,w-130,W,w=1);T(d,(w/2-34,118),e,28,W);d.rounded_rectangle([w-92,28,w-18,112],8,fill=W);T(d,(w-55,70),n,46,K,w=1)
    return f
named('tk_hd_g',560,150,hd('指定席・自由席','Reserved / Non-reserved',(8,140,70),'24'));named('tk_hd_p',560,150,hd('定期券','Commuter Pass',(206,30,120),'27'));named('tk_hd_k',560,150,hd('きっぷ・チャージ','Tickets / IC Charge',(26,28,34),'31'))
def sg(im,d,w,h):
    im.paste(grad(w,h,(44,38,104),(28,22,70)),(0,0));d.rectangle([0,0,w,50],fill=(70,60,150));T(d,(w/2,26),'行き先をえらんでください',28,W)
    for q in range(5):d.line([30,90+q*52,w-30,80+q*56],fill=[(230,60,90),(250,150,60),(90,180,240),(230,60,90),(160,220,110)][q],width=6)
    for q in range(26):x,y=int(rg.integers(30,w-60)),int(rg.integers(74,h-50));d.rounded_rectangle([x,y,x+40,y+22],4,fill=(240,236,250),outline=(200,40,80),width=2)
named('tk_sc_g',560,390,sg)
def sp(im,d,w,h):
    im.paste(grad(w,h,(250,232,242),(240,206,226)),(0,0));d.rectangle([0,0,w,58],fill=(200,40,120));T(d,(w/2,30),'定期券のご購入',34,W,w=1)
    for q,t in enumerate(('新しく買う','続けて買う','学生定期','区間変更')):x,y=30+(q%2)*260,86+(q//2)*110;d.rounded_rectangle([x,y,x+240,y+90],12,fill=(255,255,255),outline=(200,40,120),width=5);T(d,(x+120,y+46),t,38,(120,20,70),w=1)
    d.rounded_rectangle([30,318,300,372],10,fill=(120,124,134));T(d,(165,345),'English',30,W)
named('tk_sc_p',560,390,sp)
def sk(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(18,22,34));T(d,(w/2,28),'きっぷ  おとな 1枚',30,(250,220,100))
    for q in range(15):x,y=22+(q%5)*106,60+(q//5)*78;d.rounded_rectangle([x,y,x+96,y+66],8,fill=(36,110,190));T(d,(x+48,y+34),str(140+q*20+(q//4)*10),36,W,w=1)
    d.rounded_rectangle([22,304,270,372],10,fill=(230,130,30));T(d,(146,338),'IC チャージ',34,W,w=1);d.rounded_rectangle([290,304,538,372],10,fill=(60,150,90));T(d,(414,338),'English',34,W,w=1)
named('tk_sc_k',560,390,sk)
def ct(im,d,w,h):
    im.paste(grad(w,h,(188,190,194),(166,168,173)),(0,0))
    for x,y,t in((28,34,'おさつ'),(28,150,'カード'),(300,34,'硬貨'),(300,150,'きっぷ・おつり')):T(d,(x,y),t,24,(40,42,50),'lm')
    d.rounded_rectangle([440,20,540,62],8,fill=(200,40,40));T(d,(490,41),'とりけし',22,W)
named('tk_ct',560,300,ct)
def st(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(246,246,242));d.rectangle([0,0,w,44],fill=(250,206,40));T(d,(w/2,24),'ご案内',28,K,w=1);d.ellipse([20,60,w-20,60+w-40],fill=(210,40,50));T(d,(w/2,60+(w-40)/2),'IC',44,W,w=1)
    for q in range(7):d.rectangle([14,178+q*16,w-14-int(rg.integers(40)),184+q*16],fill=(110,112,120))
named('tk_st',140,300,st)
def bl(im,d,w,h):im.paste(grad(w,h,(252,252,252),(226,228,232)),(0,0));T(d,(w/2,h/2),'領収書は購入時にお取りください',28,(50,60,110))
named('tk_bl',560,64,bl)
# ---------- 현금인출기
def ah(t,c):
    def f(im,d,w,h):im.paste(grad(w,h,c,tuple(int(q*.8) for q in c)),(0,0));T(d,(150,h/2),'ATM',104,W,w=4);T(d,(300,66),t,58,W,'lm',1);T(d,(302,124),'お引き出し・お預け入れ',30,W,'lm')
    return f
named('atm_hr',760,190,ah('みやこ銀行',(206,20,34)));named('atm_hb',760,190,ah('カードセンター',(20,84,190)))
def asc(c):
    def f(im,d,w,h):
        im.paste(grad(w,h,(236,242,250),(206,220,240)),(0,0));d.rectangle([0,0,w,60],fill=c);T(d,(w/2,31),'お取引をえらんでください',32,W)
        for q,t in enumerate(('お引き出し','お預け入れ','残高照会','お振り込み','通帳記入','English')):x,y=24+(q%2)*262,80+(q//2)*98;d.rounded_rectangle([x,y,x+246,y+84],10,fill=c);T(d,(x+123,y+43),t,36,W,w=1)
    return f
named('atm_sr',560,390,asc((190,24,36)));named('atm_sb',560,390,asc((24,84,180)))
def anote(c):
    def f(im,d,w,h):
        d.rectangle([0,0,w,h],fill=W);d.rectangle([0,0,w,56],fill=c);T(d,(w/2,29),'ご利用時間',32,W,w=1);T(d,(w/2,92),'5:30-24:00',38,K,w=1)
        for q in range(12):x,y=20+(q%3)*88,130+(q//3)*58;d.rounded_rectangle([x,y,x+78,y+46],6,fill=PAL[int(rg.integers(6))]);d.rectangle([x+8,y+18,x+70,y+28],fill=W)
    return f
named('atm_nr',300,380,anote((190,24,36)));named('atm_nb',300,380,anote((24,84,180)))
def kp(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(70,74,82))
    for q in range(12):x,y=10+(q%3)*48,8+(q//3)*34;d.rounded_rectangle([x,y,x+42,y+28],5,fill=(214,216,220));T(d,(x+21,y+14),'123456789*0#'[q],22,K)
named('atm_kp',160,148,kp)
# ---------- 지도 기둥 네 면
def fr(t,e,c,bg):
    def f(im,d,w,h):d.rectangle([0,0,w,h],fill=bg);d.rectangle([0,0,w,80],fill=c);T(d,(24,42),t,42,W,'lm',1);T(d,(w-24,44),e,24,W,'rm')
    return f
def pa(im,d,w,h):
    fr('新宿駅周辺図','Area Map',(60,62,70),(206,208,206))(im,d,w,h)
    for q in range(190):u,v=int(rg.integers(10,w-70)),int(rg.integers(90,h-60));d.rectangle([u,v,u+int(rg.integers(14,60)),v+int(rg.integers(12,46))],fill=[(176,180,184),(228,228,222),(190,204,186),(214,196,196)][q%4],outline=(130,132,136))
    for q in range(12):x=int(rg.integers(w));bez(d,[(x,82),(x+int(rg.integers(-50,50)),h//2),(x+int(rg.integers(-80,80)),h)],(246,246,244),10)
    for q in range(9):y=int(rg.integers(100,h));bez(d,[(0,y),(w//2,y+int(rg.integers(-24,24))),(w,y+int(rg.integers(-30,30)))],(246,246,244),10)
    bez(d,[(400,82),(380,400),(420,h)],(90,92,98),26);d.rounded_rectangle([340,380,430,450],8,fill=(20,130,70));T(d,(385,415),'新宿駅',26,W);d.ellipse([318,404,336,422],fill=(230,30,40))
named('mp_a',700,990,pa)
def pb(im,d,w,h):
    d.rectangle([0,0,w,h],fill=(250,206,30));T(d,(24,46),'出口のご案内',46,K,'lm',2);T(d,(w-24,50),'Exit Guide',28,K,'rm')
    for q in range(20):
        y=92+q*44;d.rectangle([20,y,w-20,y+2],fill=(150,120,10));T(d,(50,y+23),f'{"ABC"[q%3]}{q//3+1}',26,K,w=1)
        T(d,(110,y+23),['都庁','中央公園','郵便局','バスのりば','区役所','ホテル街','病院','図書館','文化センター'][q%9]+' 方面',26,K,'lm');T(d,(w-40,y+23),f'{int(rg.integers(2,15))}分',24,K,'rm')
named('mp_b',700,990,pb)
def pc(im,d,w,h):
    fr('路線図','Railway Map',(40,70,140),(226,234,246))(im,d,w,h);C=[(140,200,60),(240,90,30),(250,206,30),(30,150,100),(60,90,200),(200,50,130),(120,190,230)]
    d.ellipse([200,280,500,640],outline=C[0],width=14)
    for q in range(1,7):y=130+q*95;bez(d,[(20,y),(230,y+int(rg.integers(-40,40))),(350,460),(480,y+int(rg.integers(-60,60))),(w-20,y+int(rg.integers(-40,40)))],C[q],10)
    for q in range(70):
        a=rg.uniform(0,6.28);r=rg.uniform(.9,2.1);x,y=350+150*r*np.cos(a),460+180*r*np.sin(a)
        if 20<x<w-40 and 95<y<h-20:d.ellipse([x-6,y-6,x+6,y+6],fill=W,outline=K,width=2);d.rectangle([x+9,y-4,x+30,y+3],fill=(90,96,110))
    d.ellipse([336,446,364,474],fill=(230,30,40))
named('mp_c',700,990,pc)
def pd(im,d,w,h):
    fr('駅構内図','Station Map',(20,120,66),(244,244,238))(im,d,w,h)
    for k in range(3):
        y=130+k*285;d.polygon([(70,y+200),(200,y+30),(w-20,y+30),(w-140,y+200)],fill=(224,228,232),outline=(150,154,160));T(d,(20,y+20),['1F','B1','B2'][k],38,(20,90,50),'lm',1)
        for q in range(14):u=int(rg.integers(190,w-230));v=y+int(rg.integers(46,150));d.polygon([(u,v+26),(u+22,v),(u+76,v),(u+54,v+26)],fill=[(250,206,140),(190,222,196),(180,204,240),(244,190,200)][q%4])
        d.line([130,y+170,w-150,y+110],fill=(250,190,20),width=6)
named('mp_d',700,990,pd)
def save2():
    N,M=4096,2816;im=Image.new('RGB',(N,M),(128,128,128));A={};x=y=8;sh=0
    for k in ART:
        q=.66 if k[:4]=='brd_' else .86 if k[:3]=='mp_' else 1
        if k not in OLD and q<1:ART[k]=ART[k].resize([int(z*q) for z in ART[k].size],Image.LANCZOS)
    for k in sorted((k for k in ART if k not in OLD),key=lambda k:-ART[k].size[1]):
        a=ART[k];w,h=a.size
        if x+w+16>N:x=8;y+=sh+8;sh=0
        assert y+h+12<=M,k
        im.paste(a.resize((w+8,h+8)),(x,y));im.paste(a,(x+4,y+4));A[k]=[(x+5)/N,(y+5)/M,(x+w+3)/N,(y+h+3)/M];x+=w+12;sh=max(sh,h+4)
    im.save(O+'prop_atlas2.png');json.dump(A,open(O+'atlas2.json','w'),indent=0)
if __name__=='__main__':save2()
