math_c,math_s=np.cos,np.sin
# tex4.py가 읽어 들이는 글씨와 그림. 이름, 크기, 그리는 법. 상표와 상호는 쓰지 않고 물건 이름만 적거나 지어낸 이름을 쓴다.
CR=lambda *q:tuple(q)
# ---------- 상자, 통, 병
for k,t,b,c in(('cr0','麦酒',(196,150,24),(150,20,18)),('cr1','生ビール',(150,26,24),W),('cr2','清酒',(34,84,60),W),('cr3','酒類容器',(30,66,120),W)):pic(k,300,100,b,lambda d,w,h,t=t,c=c:T(d,w/2,h/2,t,64,c,'d',270),.5)
pic('kegl',300,200,(236,232,220),lambda d,w,h:(d.rectangle([0,0,w,60],fill=(176,30,28)),T(d,w/2,30,'生ビール 樽',38,W,'g'),T(d,w/2,104,'19L',60,K,'d'),lines(d,20,150,120,3,12),d.rectangle([200,140,280,186],fill=(40,60,120))),.5)
BL=[('純米','b',W,K),('本醸造','m',(236,226,196),R),('麦焼酎','b',(214,190,130),K),('芋焼酎','p',(120,24,26),Y),('梅酒','y',(206,214,130),(60,80,30)),('黒糖酒','b',(40,32,30),(222,190,110)),('泡盛','p',(30,60,110),W),('にごり','m',(240,240,238),N),('麦酒','d',(240,226,180),(160,24,22)),('辛口','b',(196,206,210),K),('原酒','b',(150,40,30),W),('古酒','a',(70,48,30),(226,200,140))]
for i,(t,f,b,c) in enumerate(BL):
    def g(d,w,h,t=t,f=f,c=c,i=i):
        d.rectangle([5,5,w-6,h-6],outline=c,width=2)
        if i==8:d.ellipse([30,18,w-30,w-42],outline=c,width=5);T(d,w/2,w/2-12,'生',40,c,'d');T(d,w/2,h-34,t,34,c,'d')
        else:V(d,w/2,14,h-40,t,c,f,60);T(d,w/2,h-22,('一升','720ml','25度')[i%3],15,c)
        for x in(20,w-20):d.rectangle([x-2,24,x+2,h-60],fill=c) if i%2 else None
    pic(f'bl{i}',128,170,b,g,.2)
for i,(t,b,c) in enumerate((('生ごみ',W,R),('燃える\nゴミ',(250,236,160),K),('ビン・缶',(200,224,240),N),('一番奥',W,K),('私物\n捨てるな',(250,220,80),R))):
    pic(f'tag{i}',170,120,b,lambda d,w,h,t=t,c=c:[T(d,w/2,h*(j+.5)/len(t.split('\n')),q,48,c,'y',w-14) for j,q in enumerate(t.split('\n'))],.7)
for i,(t,b,c) in enumerate((('玉ねぎ',(186,146,100),(120,40,26)),('キャベツ',(190,150,104),(30,90,50)),('国産炭',(182,140,94),K),('冷凍 鶏もも',(196,158,112),(30,60,120)))):
    pic(f'cb{i}',300,170,b,lambda d,w,h,t=t,c=c,i=i:(T(d,w/2,70,t,64,c,'d',w-30),T(d,20,140,('10kg','8玉入','15kg','2kg×6')[i],28,c,'g',0,'lm'),[d.rectangle([w-110+j*30,122,w-90+j*30,156],outline=c,width=3) for j in range(3)]),.35)
for i,(t,b,c,f) in enumerate((('寿',(232,222,196),(168,30,28),'b'),('福酒',(226,214,180),(30,44,90),'b'),('祭',(238,230,210),K,'p'))):
    def g(d,w,h,t=t,c=c,f=f,i=i):
        for o in(0,w/2):
            d.ellipse([o+w/4-92,h/2-92,o+w/4+92,h/2+92],outline=c,width=9);T(d,o+w/4,h/2,t,120 if len(t)<2 else 72,c,f)
            for j in range(6):x=o+8+j*8;d.line([x,20,x,h-20],fill=c,width=2) if i==1 else None
            for a in range(5):d.ellipse([o+w/2-30,24+a*54,o+w/2+14,68+a*54],outline=(176,120,40),width=4)
    pic(f'komo{i}',760,300,b,g,.3)
# ---------- 계량기, 기계
def dial(d,w,h):
    d.rectangle([0,0,w,h],fill=(70,72,72));d.ellipse([6,6,w-6,h-6],fill=(226,224,212));d.rectangle([34,46,w-34,80],fill=(20,20,22))
    for i,q in enumerate('04817'):d.rectangle([38+i*19,50,54+i*19,76],fill=(238,236,226) if i<4 else (190,40,34));T(d,46+i*19,63,q,20,K if i<4 else W)
    T(d,w/2,36,'kWh',14);d.rectangle([28,104,w-28,116],fill=(150,150,146));d.rectangle([70,104,80,116],fill=(180,30,30));T(d,w/2,132,'30A 100V',13)
pic('m_dial',160,160,K,dial,.4)
pic('m_smart',180,150,(206,206,198),lambda d,w,h:(d.rectangle([20,16,w-20,70],fill=(150,164,140)),T(d,w/2,44,'018 264.7',34,(30,40,34),'o'),T(d,w/2,88,'電力量計',18),lines(d,30,104,110,3,12)),.5)
pic('m_gas',180,120,(202,204,200),lambda d,w,h:(d.rectangle([24,14,w-24,56],fill=(24,24,26)),[T(d,44+i*22,35,q,28,W if i<4 else (240,90,80),'o') for i,q in enumerate('190286')],T(d,w/2,76,'都市ガス用',17),d.rectangle([20,92,80,110],fill=(196,40,34)),T(d,130,101,'16号',16)),.5)
pic('m_water',150,150,(60,74,96),lambda d,w,h:(d.ellipse([8,8,w-8,h-8],fill=(224,226,222)),d.rectangle([36,44,114,70],fill=K),T(d,75,57,'00738',26,W,'o'),[d.ellipse([28+j*36,86,50+j*36,108],outline=R,width=3) for j in range(3)]),.5)
pic('plate',180,110,(196,196,188),lambda d,w,h:(T(d,w/2,18,'室外機 R410A',18),lines(d,12,38,150,6,11)),.5)
def brk(d,w,h):
    d.rectangle([0,0,w,h],fill=(208,206,196));d.rectangle([14,14,w-14,70],fill=(60,62,64));T(d,60,42,'主幹',20,W)
    for j in range(2):
        for i in range(6):x=18+i*37;y=84+j*70;d.rectangle([x,y,x+31,y+58],fill=(44,46,48));d.rectangle([x+9,y+(8 if (i+j)%5 else 30),x+22,y+(28 if (i+j)%5 else 50)],fill=(226,226,220));T(d,x+15,y-4,'20',9)
    for i in range(6):T(d,34+i*37,h-14,('灯','冷','扇','外','看','予')[i],16)
pic('brk',256,240,K,brk,.5)
for i,(t,b,c) in enumerate((('高電圧\n危険',(248,204,30),K),('火気\n厳禁',R,W),('禁煙',W,R),('防犯\nカメラ\n作動中',(248,220,60),K),('駐輪\n禁止',W,R),('猫に\nエサを\nやらないで',(236,240,220),GN),('LPガス',(196,196,190),R),('水道\n使用中',(200,220,236),N))):
    pic(f'wn{i}',130,130,b,lambda d,w,h,t=t,c=c:(d.rectangle([4,4,w-5,h-5],outline=c,width=4),[T(d,w/2,h*(j+.5)/len(t.split('\n')),q,44,c,'g',w-20) for j,q in enumerate(t.split('\n'))]),.7)
def news(d,w,h):
    r=np.random.default_rng(8);V(d,w-24,8,110,'夕刊',K,'a',44)
    for j in range(5):
        y=6+j*62
        if j%2==0:d.rectangle([8,y,70+j*10,y+44],fill=(150,146,138))
        T(d,w/2+10,y+12,('値上がり続く','雨の週末に','路地の灯り守る','終電の行方','商店街の一年')[j],24,K,'g',150)
        for x in range(84,w-54,9):d.line([x,y+28,x,y+56+r.integers(-8,0)],fill=(110,106,98),width=3)
pic('news',320,320,(214,208,188),news,.3)
# ---------- 게시판 종이
PO=[('町会だより','g',(250,248,238),GN),('夏まつり','p',(246,196,60),R),('防火週間','d',(250,240,236),R),('落とし物','y',(222,234,246),N),('のど自慢','r',(248,210,220),(130,30,80)),('ゴミの出し方','g',(226,240,214),GN),('アルバイト募集','d',(250,226,90),K),('猫さがして\nいます','y',W,K),('貸店舗','d',W,R),('献血','g',(250,220,216),R),('歳末夜回り','b',(30,40,76),Y),('工事のお知らせ','g',(246,240,200),K)]
for i,(t,f,b,c) in enumerate(PO):
    def g(d,w,h,t=t,f=f,c=c,i=i):
        L=t.split('\n');[T(d,w/2,34+38*j,q,40,c,f,w-20) for j,q in enumerate(L)];r=np.random.default_rng(i)
        if i in(1,4,10):
            for _ in range(14):x,y=r.uniform(20,w-20),r.uniform(90,190);s=r.uniform(8,26);d.ellipse([x-s,y-s,x+s,y+s],fill=tuple(int(q) for q in r.integers(60,250,3)))
        elif i==7:d.ellipse([w/2-46,110,w/2+46,196],fill=(150,120,90));d.polygon([(w/2-44,140),(w/2-36,92),(w/2-10,116)],fill=(150,120,90));d.polygon([(w/2+44,140),(w/2+36,92),(w/2+10,116)],fill=(150,120,90));[d.ellipse([w/2+s*20-6,142,w/2+s*20+6,156],fill=K) for s in(-1,1)]
        elif i in(5,11):[d.rectangle([16+(j%3)*58,84+(j//3)*52,66+(j%3)*58,130+(j//3)*52],outline=c,width=3) for j in range(6)]
        else:d.rectangle([18,80,w-18,180],fill=tuple(int(q*.7+60) for q in b_(c)))
        lines(d,18,206,w-36,6,13,tuple(int(q*.6+70) for q in b_(c)))
    b_=lambda q:q
    pic(f'po{i}',200,290,b,g,.3)
pic('cal',200,300,W,lambda d,w,h:(d.rectangle([0,0,w,110],fill=(60,110,150)),d.polygon([(20,110),(90,30),(160,110)],fill=(226,232,238)),T(d,w/2,136,'十二月',30,R,'m'),[T(d,22+(j%7)*26,170+(j//7)*24,str(j+1),17,R if j%7==0 else K) for j in range(31)]),.3)
# 법랑 간판풍(지어낸 물건 이름)
for i,(t,s,b,c) in enumerate((('蚊取線香','夏の夜に',(30,60,120),W),('清涼粒','旅の友',(170,30,28),Y),('学生服','丈夫で長持ち',(236,214,150),N),('氷','配達いたします',W,(20,90,170)))):
    pic(f'en{i}',240,350,b,lambda d,w,h,t=t,s=s,c=c:(d.rectangle([8,8,w-9,h-9],outline=c,width=5),V(d,w/2,28,h-70,t,c,'a',100),T(d,w/2,h-38,s,28,c,'g',w-30)),.9)
# ---------- 칠판, 입간판
def chalk(k,L,b=(38,54,46)):
    def g(d,w,h):
        for x,y,t,s,c,f in L:T(d,x,y,t,s,c,f,w-20)
        d.line([24,96,w-24,100],fill=(220,216,200),width=3)
    pic(k,360,520,b,g,.35)
cw,cy,cp,cb=(236,234,224),(246,220,110),(244,160,170),(150,206,236)
chalk('ch0',[(180,54,'本日のおすすめ',46,cy,'y')]+[(180,140+i*56,t,38,(cw,cw,cp,cw,cb,cw)[i],'y') for i,t in enumerate(('牛すじ煮込み 480','ポテサラ 350','白子ポン酢 680','あじフライ 420','冷やしトマト 300','〆のそうめん 400'))])
chalk('ch1',[(180,54,'昼のみ やってます',44,cp,'p')]+[(180,150+i*84,t,48,(cw,cy,cw,cb)[i],'y') for i,t in enumerate(('串5本 600円','生中 390円','セット 950円','二名様より'))],(34,34,36))
chalk('ch2',[(180,54,'おでん',64,cy,'b')]+[(180,150+i*52,t,40,cw,'b') for i,t in enumerate(('大根  百八十円','玉子  百五十円','ちくわ 百二十円','牛すじ 三百円','はんぺん 二百円','つみれ 二百円'))],(28,38,48))
def ss(k,b,fn,w=300,h=700,wear=.25):pic(k,w,h,b,fn,wear)
ss('ss0',W,lambda d,w,h:(d.rectangle([0,0,w,150],fill=R),T(d,w/2,76,'炭火焼',84,W,'b',w-20),V(d,w/2,170,h-130,'もつ焼き',K,'b',150),d.rectangle([0,h-110,w,h],fill=K),T(d,w/2,h-56,'地下へどうぞ',42,Y,'g',w-20)))
ss('ss1',Y,lambda d,w,h:(V(d,w/2,24,h-190,'生中',R,'d',240),d.rounded_rectangle([20,h-170,w-20,h-24],20,fill=R),T(d,w/2,h-96,'390円',84,W,'d',w-50)))
ss('ss2',(26,34,70),lambda d,w,h:(d.ellipse([60,30,w-60,210],fill=(248,226,140)),V(d,w/2,230,h-40,'月見の段',W,'b',110)))
ss('ss3',W,lambda d,w,h:(d.rectangle([0,0,60,h],fill=GN),d.rectangle([w-60,0,w,h],fill=GN),V(d,w/2,30,h-30,'おでん',K,'p',200)))
ss('ss4',(60,20,24),lambda d,w,h:(V(d,w*.66,30,h-40,'夕凪ろじ',(250,226,180),'a',130),V(d,w*.24,60,h-160,'酒と肴',(240,150,110),'m',70)))
ss('ss5',(240,120,40),lambda d,w,h:(T(d,w/2,80,'喫茶',96,W,'r'),d.ellipse([70,180,w-70,340],fill=W),d.ellipse([90,196,w-90,300],fill=(90,50,30)),V(d,w/2,370,h-30,'モーニング',W,'r',70)))
def af(k,b,fn):pic(k,360,560,b,fn,.4)
af('af0',(246,240,220),lambda d,w,h:(d.rectangle([0,0,w,90],fill=R),T(d,w/2,46,'営業中',72,W,'b'),[T(d,30,140+i*62,t,38,K,'m',0,'lm') for i,t in enumerate(('やきとり','もつ煮','どて焼き','お茶漬け'))],[T(d,w-30,140+i*62,t,38,R,'m',0,'rm') for i,t in enumerate(('百二十円','四百円','三百八十円','三百円'))],d.rectangle([20,h-150,w-20,h-24],fill=(248,204,50)),T(d,w/2,h-86,'お一人様歓迎',44,K,'d',w-60)))
af('af1',(24,24,26),lambda d,w,h:([d.ellipse([w/2+math_c(a)*150-9,190+math_s(a)*150-9,w/2+math_c(a)*150+9,190+math_s(a)*150+9],fill=(250,214,110)) for a in np.linspace(0,6.28,22)[:-1]],T(d,w/2,190,'立呑',110,W,'b'),T(d,w/2,400,'みなと風',64,Y,'b'),T(d,w/2,490,'17:00-24:00',40,W,'g')))
af('af2',(236,236,230),lambda d,w,h:(d.polygon([(40,130),(230,130),(230,70),(330,170),(230,270),(230,210),(40,210)],fill=R),T(d,w/2,330,'この奥',96,K,'d'),T(d,w/2,430,'徒歩十歩',64,K,'y'),T(d,w/2,510,'串処 雨どい',36,R,'b',w-20)))
af('af3',(250,226,90),lambda d,w,h:(T(d,w/2,60,'お持ち帰り',60,R,'d',w-20),d.ellipse([50,130,w-50,330],fill=W,outline=K,width=5),[d.rounded_rectangle([96+i*44,160,126+i*44,300],10,fill=(150,80,40)) for i in range(4)],T(d,w/2,390,'串十本',74,K,'p'),T(d,w/2,490,'千円',90,R,'d')))
for i,(t,b,c,f) in enumerate((('もつ煮込み',R,W,'p'),('生ビール',(24,60,130),W,'d'),('ラーメン',(246,196,30),R,'p'))):pic(f'nb{i}',220,760,b,lambda d,w,h,t=t,c=c,f=f:(V(d,w/2,40,h-120,t,c,f,170),T(d,w/2,h-60,'営業中',54,c,f)),.35)
for i,(t,b,c) in enumerate((('酒',W,R),('串',R,W),('質',(30,30,34),Y),('酔',(24,60,110),W))):pic(f'rd{i}',256,256,b,lambda d,w,h,t=t,c=c:(d.ellipse([10,10,246,246],outline=c,width=9),T(d,w/2,h/2,t,150,c,'b')),.25)
# 등롱 몸통(두 번 되풀이): 골이 진 종이 위의 글
for i,(sw,t,c,f) in enumerate((('n_red','焼鳥',W,'b'),('n_red','もつ焼',K,'p'),('n_wht','居酒屋',K,'b'),('n_wht','串',R,'b'),('n_yel','生',R,'d'),('n_yel','おでん',K,'b'),('n_org','酒',W,'p'),('n_wht','御祭礼',R,'m'))):
    q=np.tile(S[sw],(1,2,1));im=Image.fromarray((q.clip(0,1)*255).astype('u1'));d=ImageDraw.Draw(im);d._image=im
    if i==4:[d.polygon([(x+12,0),(x+32,0),(x-12,256),(x-32,256)],fill=(226,120,30)) for x in(64+64,320+64)]
    [V(d,x,26,230,t,c,f,104) for x in(128,384)]
    if i==3:[d.rectangle([0,y,512,y+12],fill=R) for y in(18,226)]
    rib=(.84+.16*np.abs(np.sin(np.linspace(0,1,256)*np.pi*16))**.6)[:,None,None];A[f'ln{i}']=np.asarray(im)/255.*rib
MN=['やきとり','もつ煮込','冷奴','板わさ','生ビール','熱燗','お新香','割材','げそ焼き','雑炊','梅サワー','枝豆']
for i,t in enumerate(MN):pic(f'mn{i}',74,330,((250,244,224),(252,236,150),(250,214,206),(236,244,226))[i%4],lambda d,w,h,t=t,i=i:(V(d,w/2,12,h-96,t,K if i%3 else R,('b','m','y')[i%3],58),V(d,w/2,h-90,h-8,('百八十','四百円','三百円','五百円')[i%4],R if i%3 else K,'b',26)),.4)
PL=['煙のゆくえ','とんぼ返り','雨宿り七番','あかり屋','狸の提灯','灯ともし']
for i,t in enumerate(PL):pic(f'pq{i}',110,400,((190,146,96),(60,40,28),(170,40,34),(228,220,200),(40,60,52),(150,104,64))[i],lambda d,w,h,t=t,i=i:V(d,w/2,14,h-14,t,(K,(230,200,130),W,K,(236,226,200),W)[i],('b','p','b','m','a','p')[i],84),.6)
pic('bike',220,130,(240,240,232),lambda d,w,h:(T(d,w/2,36,'警告',44,R,'d'),T(d,w/2,78,'放置自転車',30,K,'g'),lines(d,16,100,180,2,12)),.5)
pic('pcard',200,130,(252,246,210),lambda d,w,h:(T(d,w/2,38,'一皿',40,K,'y'),T(d,w/2,90,'350円',54,R,'d')),.2)
pic('menu',260,360,(60,30,26),lambda d,w,h:(d.rectangle([14,14,w-14,h-14],outline=(214,180,100),width=3),V(d,w/2,50,h-90,'お品書き',(236,214,150),'b',66)),.3)
# ================= 서쪽 지하광장
_al=set(A)
G0,GL,LM=(20,70,58),(0,122,84),(196,222,40)
def ln(d,x,y,s,c,t):d.ellipse([x-s,y-s,x+s,y+s],fill=W,outline=c,width=max(3,s//4));T(d,x,y,t,s*1.05,K)
def hd(d,w,h,t,e,c=G0,q=96):d.rectangle([0,0,w,q],fill=c);T(d,20,q*.40,t,q*.42,W,'g',w-40,'lm');T(d,20,q*.76,e,q*.22,W,'g',w-40,'lm')
LN=[('M',(230,30,40),'丸ノ内線','Marunouchi Line'),('S',(120,180,50),'新宿線','Shinjuku Line'),('E',(200,30,110),'大江戸線','Oedo Line'),('KO',(220,30,100),'京王線','Keio Line'),('OH',(30,110,200),'小田急線','Odakyu Line'),('JR',(20,140,70),'JR線','JR Lines')]
def guide(k,rows,t,e):
    def g(d,w,h):
        hd(d,w,h,t,e,G0,120)
        for i,(a,j,s) in enumerate(rows):
            y=150+i*112;d.line([16,y+104,w-16,y+104],fill=(190,192,188),width=2)
            if isinstance(a,int):ln(d,56,y+48,32,LN[a][1],LN[a][0]);u,v=LN[a][2:4]
            else:d.rounded_rectangle([24,y+16,88,y+80],10,fill=(250,200,30));T(d,56,y+48,a,34,K);u,v=j.split('|')
            T(d,108,y+34,u,36,K,'g',w-190,'lm');T(d,108,y+74,v,21,(90,92,92),'g',w-190,'lm');T(d,w-44,y+48,s,54,K,'g')
    pic(k,420,1050,(246,247,243),g,.08)
guide('gd0',[(0,'','→'),(1,'','↑'),(2,'','←'),(3,'','→'),(4,'','→'),('A5','地上出口|Exit to street','↑'),('WC','お手洗い|Toilets','←'),('i','案内所|Information','→')],'西口地下広場','West Underground Plaza')
guide('gd1',[(5,'','→'),(4,'','→'),(3,'','↓'),('BUS','バスのりば|Bus Terminal','↑'),('TAXI','タクシーのりば|Taxi','↑'),('LOC','コインロッカー|Coin Lockers','←'),('ATM','現金自動預払機|ATM','→'),('A16','都庁方面|Metropolitan Govt.','↑')],'のりかえ・出口','Transfer / Exits')
def mp(d,w,h):
    r=np.random.default_rng(3);d.rectangle([0,0,w,h],fill=(206,204,192));C=[(196,180,140),(150,176,140),(204,160,130),(140,162,190),(186,176,166)];X=[0,96,196,300,372,470,560,668,780,w];Y_=[70,150,236,318,410,486,h-52]
    for a in range(9):
        for b in range(6):
            x0,x1,y0,y1=X[a]+7,X[a+1]-7,Y_[b]+6,Y_[b+1]-6
            if a in(3,4):continue
            n=int(r.integers(1,4));q=np.linspace(x0,x1,n+1)
            for u in range(n):d.rectangle([q[u]+2,y0+r.integers(0,14),q[u+1]-3,y1-r.integers(0,14)],fill=C[r.integers(5)],outline=(120,114,100))
    for x in(196,560):d.rectangle([x-9,70,x+9,h-52],fill=(246,240,214))
    for y in(236,410):d.rectangle([0,y-8,w,y+8],fill=(246,240,214))
    for a,c in enumerate(((30,140,70),(30,120,190),(200,30,120),(90,90,96))):d.line([392+a*18,70,404+a*18,300,392+a*18,h-52],fill=c,width=9)
    d.rounded_rectangle([372,250,474,396],10,fill=(232,196,70),outline=(150,110,20),width=3);T(d,423,323,'新宿駅',28,K,'g',96);d.rounded_rectangle([286,268,364,380],10,fill=(240,226,160),outline=(150,110,20),width=3)
    d.ellipse([606,84,654,132],fill=(96,140,88));[d.ellipse([20+a*19,440+a%2*14,48+a*19,468+a%2*14],fill=(80,126,74)) for a in range(8)]
    for x,y,t in((140,190,'西1'),(700,190,'東3'),(140,366,'西2'),(700,366,'南4')):d.rounded_rectangle([x-30,y-17,x+30,y+17],6,fill=W,outline=(90,90,90));T(d,x,y,t,24,K)
    for x,y,t in((240,276,'A5'),(240,372,'A8'),(512,290,'B3'),(512,372,'B7'),(250,480,'A16'),(610,452,'C2')):d.rectangle([x-19,y-12,x+19,y+12],fill=(236,190,20));T(d,x,y,t,17,K)
    d.polygon([(325,318),(310,286),(340,286)],fill=R);T(d,325,342,'現在地',22,R)
    d.rectangle([0,h-50,w,h],fill=(238,236,226));[(d.rectangle([20+a*200,h-36,50+a*200,h-16],fill=c),T(d,58+a*200,h-26,t,20,K,'g',130,'lm')) for a,(c,t) in enumerate((((236,190,20),'地上出口'),((232,196,70),'駅の建物'),((96,140,88),'公園・緑地'),((30,120,190),'線路')))]
    hd(d,w,h,'駅周辺案内図','Area Map',(40,46,54),70)
pic('map0',880,600,(244,243,236),mp,.08)
def mp2(d,w,h):
    hd(d,w,h,'避難経路図','Evacuation Route',GL,64);d.rectangle([40,96,w-40,h-60],outline=K,width=5);[d.line([x,96,x,h-60],fill=(120,120,120),width=3) for x in(150,280)];d.line([80,220,w-90,220],fill=GL,width=9);d.polygon([(w-60,220),(w-100,200),(w-100,240)],fill=GL);T(d,70,190,'現在地',18,R);lines(d,40,h-46,300,3,12)
pic('evac',420,330,W,mp2,.1)
AD=[('はる色、\nまとう。',(244,170,190),W,'a','春の装い展'),('朝の一杯で、\n歩き出す。',(70,44,30),(250,226,180),'a','深煎り缶 新発売'),('旅する\n週末。',(40,130,190),W,'r','各駅停車の旅 2,980円'),('泡、\nはじける。',(196,222,40),(20,90,60),'p','果汁ソーダ'),('本を\n持って帰ろう',(236,230,214),(150,40,34),'b','秋の文庫まつり'),('肌、\nうるおう。',(214,236,240),(30,90,130),'m','化粧水 新処方')]
for i,(t,b,c,f,s) in enumerate(AD):
    def g(d,w,h,t=t,c=c,f=f,s=s,i=i,b=b):
        r=np.random.default_rng(40+i)
        d._image.paste(Image.fromarray((np.linspace(1.,.72,h)[:,None,None]*np.array(b)*np.ones((h,w,1))).clip(0,255).astype('u1')))
        cx,cy=w*.5,h*.66
        if i==0:
            for _ in range(60):x,y=r.uniform(0,w),r.uniform(h*.38,h*.9);q=r.uniform(6,30);[d.ellipse([x+q*.6*np.cos(a)-q*.5,y+q*.6*np.sin(a)-q*.5,x+q*.6*np.cos(a)+q*.5,y+q*.6*np.sin(a)+q*.5],fill=[(255,226,232),(236,110,140),(255,244,240)][_%3]) for a in np.arange(5)*1.2566]
        if i==1:d.rounded_rectangle([cx-66,cy-130,cx+66,cy+130],16,fill=(200,150,70));d.rectangle([cx-66,cy-60,cx+66,cy+60],fill=(40,24,18));T(d,cx,cy,'珈琲',54,Y,'a')
        if i==2:d.polygon([(0,h*.78),(w*.3,h*.46),(w*.55,h*.72),(w*.75,h*.52),(w,h*.8),(w,h*.9),(0,h*.9)],fill=(30,90,80));d.rounded_rectangle([w*.12,h*.72,w*.92,h*.82],14,fill=(236,236,228));[d.rectangle([w*.16+j*w*.13,h*.74,w*.24+j*w*.13,h*.78],fill=(50,70,90)) for j in range(6)]
        if i==3:[d.ellipse([x-q,y-q,x+q,y+q],outline=W,width=4) for x,y,q in zip(r.uniform(0,w,40),r.uniform(h*.35,h*.9,40),r.uniform(5,34,40))];d.rounded_rectangle([cx-44,cy-120,cx+44,cy+130],24,fill=(60,160,90))
        if i==4:[d.rectangle([w*.14+j*w*.09,h*.88-q,w*.14+(j+.86)*w*.09,h*.88],fill=tuple(int(z) for z in r.integers(50,220,3))) for j,q in enumerate(r.uniform(h*.2,h*.36,8))]
        if i==5:d.rounded_rectangle([cx-54,cy-90,cx+54,cy+130],18,fill=(240,250,252));d.rectangle([cx-24,cy-140,cx+24,cy-90],fill=(60,120,160));[d.ellipse([x-9,y-12,x+9,y+12],fill=(170,214,232)) for x,y in zip(r.uniform(0,w,26),r.uniform(h*.4,h*.9,26))]
        [T(d,w/2,h*.12+j*h*.105,q,w*.17,c,f,w-30) for j,q in enumerate(t.split('\n'))];d.rectangle([0,h*.91,w,h],fill=W);T(d,w/2,h*.955,s,h*.036,K,'g',w-20)
    pic(f'ad{i}',420,640,b,g,.0)
def wide(k,b,t,s,c,f):
    def g(d,w,h):
        r=np.random.default_rng(len(t));[d.ellipse([x-q,y-q,x+q,y+q],fill=tuple(int(b[j]*(1-m)+255*m) for j in range(3))) for x,y,q,m in zip(r.uniform(w*.5,w,30),r.uniform(0,h,30),r.uniform(10,90,30),r.uniform(.05,.4,30))];T(d,w*.06,h*.42,t,h*.34,c,f,w*.86,'lm');T(d,w*.06,h*.76,s,h*.13,c,'g',w*.8,'lm')
    pic(k,960,340,b,g,.0)
wide('wd0',(18,60,120),'眠らない街の、朝。','都市と暮らしの写真展  12.20 - 1.31',W,'a');wide('wd1',(230,90,30),'冬のあったか鍋フェア','地下食品街にて開催中',W,'d')
def sg(k,L,w=960,b=(248,249,246)):
    def g(d,w,h):
        x=20
        for a,j,e in L:
            if a in('→','←','↑','↓'):T(d,x+44,h/2,a,92,K,'g');x+=100;continue
            if isinstance(a,int):ln(d,x+44,h/2,38,LN[a][1],LN[a][0]);j,e=LN[a][2:4]
            else:d.rounded_rectangle([x+6,h/2-38,x+82,h/2+38],10,fill=Y);T(d,x+44,h/2,a,34,K)
            T(d,x+96,h*.38,j,42,K,'g',0,'lm');T(d,x+96,h*.72,e,22,(80,82,84),'g',0,'lm');x+=120+max(ft('g',42).getlength(j),ft('g',22).getlength(e))
    pic(k,w,130,b,g,.05)
sg('sg0',[('←','',''),(0,'',''),(1,'',''),('A8','地上','Street')]);sg('sg1',[(4,'',''),(3,'',''),('→','','')]);sg('sg2',[('↑','',''),('TAXI','タクシー','Taxi'),('BUS','バス','Bus')],960,(250,206,40))
def tt(d,w,h):
    hd(d,w,h,'バスのりば 発車時刻表','Timetable',(30,60,120),64)
    for i in range(16):y=74+i*24;d.rectangle([8,y,46,y+20],fill=(30,60,120));T(d,27,y+10,str(6+i),16,W);[T(d,62+j*28,y+10,f'{(j*9+i*3)%60:02d}',15,K if (i+j)%5 else R) for j in range(12)]
pic('ttb',420,470,W,tt,.12)
# 보관함
pic('lk_h',620,110,(30,64,120),lambda d,w,h:(T(d,20,42,'コインロッカー',50,W,'g',0,'lm'),T(d,20,88,'Coin Lockers  3日以内',24,W,'g',0,'lm'),d.rounded_rectangle([w-110,16,w-20,94],10,fill=W),d.rectangle([w-86,44,w-44,80],fill=(30,64,120)),d.arc([w-80,24,w-50,60],180,360,fill=(30,64,120),width=6)),.15)
pic('lk_h2',620,110,(236,190,40),lambda d,w,h:(T(d,20,42,'荷物あずかり',54,K,'d',0,'lm'),T(d,20,88,'Luggage Lockers / IC',24,K,'g',0,'lm')),.15)
pic('lk_i',260,360,W,lambda d,w,h:(d.rectangle([0,0,w,54],fill=R),T(d,w/2,28,'ご利用方法',32,W),[ (d.rounded_rectangle([14,70+i*70,72,128+i*70],8,fill=(230,232,236)),T(d,43,99+i*70,str(i+1),34,(30,64,120)),T(d,84,88+i*70,('荷物を入れる','扉を閉める','お金を入れる','鍵を抜く')[i],24,K,'g',165,'lm'),lines(d,84,106+i*70,150,2,10)) for i in range(4)]),.15)
pic('lk_s',300,230,(20,50,90),lambda d,w,h:(T(d,w/2,30,'空き状況',30,W),[d.rectangle([20+(j%8)*33,60+(j//8)*30,48+(j%8)*33,84+(j//8)*30],fill=(70,200,120) if (j*7)%5<2 else (210,60,60)) for j in range(32)],T(d,w/2,206,'画面にタッチしてください',20,Y)),0)
def lkn(d,w,h):
    for i in range(16):x,y=(i%8)*64,(i//8)*64;d.rectangle([x+2,y+2,x+61,y+61],fill=W if i<8 else (30,64,120));T(d,x+32,y+32,str(101+i*7),26,K if i<8 else W)
pic('lk_n',512,128,W,lkn,.1)
for i,(t,p,b) in enumerate((('小','400円',(50,130,80)),('中','500円',(40,90,170)),('大','700円',(190,50,40)))):pic(f'lk_p{i}',120,120,b,lambda d,w,h,t=t,p=p:(T(d,w/2,44,t,58,W,'d'),T(d,w/2,96,p,28,W,'g')),.1)
# 매점: 상품 64칸, 잡지 32칸, 신문 4, 과자 상자 6
def goods(d,w,h):
    r=np.random.default_rng(12);P=[(206,38,42),(232,112,28),(244,196,44),(62,146,72),(34,98,172),(112,58,138),(238,232,216),(232,160,178),(64,48,42),(24,146,146)];N_=['塩せんべい','のど飴','チョコ','グミ','あんぱん','おにぎり','ガム','焼菓子','マスク','電池','ティッシュ','黒飴','柿の種','ラムネ','羊羹','珈琲豆']
    for i in range(64):
        x,y=(i%8)*96,(i//8)*96;a,b,c=[P[q] for q in r.choice(10,3,replace=False)];d.rectangle([x,y,x+95,y+95],fill=a)
        if i%3==0:d.ellipse([x+14,y+40,x+82,y+104],fill=b)
        elif i%3==1:d.polygon([(x,y+95),(x,y+60),(x+95,y+30),(x+95,y+95)],fill=b)
        else:d.rectangle([x,y+58,x+95,y+80],fill=b)
        d.rounded_rectangle([x+6,y+18,x+89,y+50],6,fill=W);T(d,x+48,y+34,N_[r.integers(16)],24,tuple(int(q*.6) for q in c),('g','p','d','r')[i%4],78)
pic('goods',768,768,W,goods,.0)
def mags(d,w,h):
    r=np.random.default_rng(21);N_=['週刊まちかど','汽車日和','勝手口だより','山歩き','光と影帖','酒場日和','時刻表','料理帖','園芸の友','路地裏','商い週報','釣り場','盤上通信','着こなし','クロス語','猫だより']
    for i in range(32):
        x,y=(i%8)*96,(i//8)*128;a=tuple(int(q) for q in r.integers(50,245,3));b=tuple(int(q) for q in r.integers(50,245,3));d.rectangle([x,y,x+95,y+127],fill=a);d.ellipse([x+r.integers(0,30),y+40,x+r.integers(56,95),y+118],fill=b);d.rectangle([x,y,x+95,y+30],fill=W if i%2 else K);T(d,x+48,y+15,N_[i%16],24,R if i%2 else Y,'d',88);[T(d,x+48,y+92+j*14,('特集 冬の宿','全国版','保存版','付録つき')[(i+j)%4],12,W,'g') for j in range(2)]
pic('mags',768,512,W,mags,.0)
for i,(t,c) in enumerate((('夕刊まちの声',R),('スポーツ朝報',(20,80,170)),('日々経済',K),('競技速報',(20,120,60)))):pic(f'np{i}',170,230,(232,228,214),lambda d,w,h,t=t,c=c,i=i:(d.rectangle([0,0,w,46],fill=c),T(d,w/2,23,t,30,W,'d',w-8),T(d,w/2,78,('値上げ延期','逆転勝利','株価続伸','大金星')[i],40,c if c!=K else R,'d',w-8),d.rectangle([10,106,90,180],fill=(140,138,132)),[d.line([x,108,x,220],fill=(130,126,118),width=3) for x in range(100,w-6,8)]),.1)
for i,(t,b,c) in enumerate((('麦畑\nサブレ',(246,226,170),(150,60,30)),('地下街\nまんじゅう',(70,30,40),(240,210,150)),('抹茶\nクッキー',(60,110,60),W),('江戸の\n米菓',(200,40,34),Y),('栗ようかん',(40,30,46),(236,200,110)),('珈琲\nゴーフル',(120,80,50),W))):pic(f'om{i}',220,150,b,lambda d,w,h,t=t,c=c:(d.rectangle([8,8,w-9,h-9],outline=c,width=3),[T(d,w/2,h*(j+.6)/(len(t.split('\n'))+.2),q,42,c,'b',w-30) for j,q in enumerate(t.split('\n'))]),0)
for k,t,e,b,c in(('hd_k','売店','KIOSK',(20,110,80),W),('hd_i','総合案内','Information',(30,64,130),W),('hd_l','宝くじ','LOTTERY',(230,60,40),(255,236,120)),('hd_f','花','FLOWERS',(236,240,226),(50,110,60)),('hd_t','観光案内所','Tourist Information',(190,30,60),W),('hd_b','パン','BAKERY',(110,66,36),(250,230,190))):pic(k,720,130,b,lambda d,w,h,t=t,e=e,c=c:(T(d,30,h/2,t,88,c,'g',430,'lm'),T(d,w-30,h/2,e,46,c,'g',240,'rm')),.1)
for i in range(8):pic(f'br{i}',110,230,[(236,240,244),(250,214,90),(60,130,170),(196,60,60),(70,140,90),(240,170,190),(40,50,90),(240,236,220)][i],lambda d,w,h,i=i:(T(d,w/2,28,('庭園','美術館','温泉','夜景','下町','歴史','水辺','散歩')[i],34,K if i in(0,1,5,7) else W,'a'),d.ellipse([12,60+i*4,98,150],fill=[(90,140,90),(180,60,40),(230,240,244),(30,30,60),(240,200,120),(120,40,60),(90,170,210),(150,190,110)][i]),lines(d,10,170,90,5,11,(240,240,236) if i in(2,3,4,6) else (100,100,98))),0)
pic('lot',360,480,(250,236,90),lambda d,w,h:(T(d,w/2,60,'年末大くじ',64,R,'d',w-20),T(d,w/2,170,'一等',70,K,'p'),T(d,w/2,270,'7億円',110,R,'d',w-20),d.rectangle([20,350,w-20,460],fill=R),T(d,w/2,405,'発売中',72,Y,'d')),.1)
pic('clock',256,256,(248,248,244),lambda d,w,h:([d.line([128+100*np.sin(a),128-100*np.cos(a),128+(116)*np.sin(a),128-116*np.cos(a)],fill=K,width=7 if j%3==0 else 4) for j,a in enumerate(np.arange(12)*np.pi/6)],d.line([128,128,128-50,128-44],fill=K,width=9),d.line([128,128,128+20,128-92],fill=K,width=6),d.ellipse([120,120,136,136],fill=R)),0)
pic('phb',360,560,(248,190,210),lambda d,w,h:(T(d,w/2,54,'証明写真',70,(196,30,90),'d',w-20),[ (d.rectangle([40+(j%2)*150,120+(j//2)*150,170+(j%2)*150,250+(j//2)*150],fill=(170,200,226)),d.ellipse([80+(j%2)*150,140+(j//2)*150,130+(j%2)*150,196+(j//2)*150],fill=(236,206,180)),d.pieslice([60+(j%2)*150,196+(j//2)*150,150+(j%2)*150,300+(j//2)*150],180,360,fill=(40,50,80))) for j in range(4)],d.rectangle([0,440,w,h],fill=(230,70,120)),T(d,w/2,500,'800円',80,W,'d')),.1)
pic('chg',300,460,(26,30,40),lambda d,w,h:(d.polygon([(170,60),(90,220),(145,220),(120,350),(215,180),(160,180)],fill=Y),T(d,w/2,400,'充電スポット',42,W,'g',w-20)),0)
pic('koji',360,240,(250,196,20),lambda d,w,h:(T(d,w/2,56,'工事中',66,K,'d'),T(d,w/2,120,'ご迷惑をおかけします',28,K,'g',w-20),d.rectangle([0,150,w,h],fill=W),lines(d,20,166,w-40,4,17)),.35)
pic('wet',240,420,(250,206,20),lambda d,w,h:(T(d,w/2,60,'足元注意',52,K,'d',w-16),d.polygon([(120,110),(210,270),(30,270)],outline=K,width=8),T(d,120,220,'！',90,K,'d'),T(d,w/2,320,'すべります',40,K,'g'),T(d,w/2,370,'WET FLOOR',32,R)),.3)
pic('tax',300,300,(30,90,60),lambda d,w,h:(d.rounded_rectangle([50,120,250,200],16,fill=W),d.polygon([(90,120),(116,70),(188,70),(214,120)],fill=W),[d.ellipse([x-22,180,x+22,224],fill=K,outline=W,width=4) for x in(96,204)],T(d,150,40,'タクシーのりば',36,W,'g',w-16),T(d,150,262,'TAXI',44,Y,'d')),.15)
pic('dsk',420,300,(236,242,246),lambda d,w,h:(d.ellipse([150,30,270,150],fill=(30,64,130)),T(d,210,90,'i',90,W,'g'),T(d,w/2,190,'ご案内いたします',38,K,'g'),T(d,w/2,236,'English / 中文',26,(80,84,90))),.05)
pic('uprice',290,188,(250,226,60),lambda d,w,h:(T(d,w/2,48,'ビニール傘',46,K,'d',w-16),T(d,w/2,126,'500円',84,R,'d',w-16)),.1)
_pl=set(A)-_al
