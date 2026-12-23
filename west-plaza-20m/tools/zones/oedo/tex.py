"""오에도선 구역의 그림: 바닥, 파란 법랑판, 선로 벽판, 천장판, 콩코스 벽판과 z_oedo_atlas.png. 사진을 잘라 쓰지 않고 광고는 모두 지어낸 것."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np,json
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
from zo_atlas import W,H,P,AO,W2,H2,AO2
def tile(n=2048,C=6):
    """잔돌이 섞인 회색 인조석. 0.6m 판 여섯 장 = 3.6m"""
    rg=np.random.default_rng(3);k=n//C;n=k*C;a=np.zeros((n,n,3),'f4')+np.array([124,127,133.]);a+=np.kron(rg.normal(0,2.4,(C,C)),np.ones((k,k)))[...,None]
    s1=noise(n,2.6);s2=noise(n,2.);s3=noise(n,3.6);a[s1>.62]=(176,178,180);a[s2>.95]=(70,76,92);a[s3>1.35]=(206,206,204);a[noise(n,1.6)>1.7]=(44,48,58);a=np.stack([G(a[...,i],.8,mode='wrap') for i in range(3)],-1)+(noise(n,1.)*5+noise(n,70)*2)[...,None]
    m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(4):m[(q+o)%n]=1;m[:,(q+o)%n]=1
    m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.6)+np.array([64,66,70])*m[...,None]*.6;save('zo_floor',a);nrm('zo_floor_n',-m*.8+noise(n,60)*.35,1.)
def seams(name,base,nx,ny,c,wx=.004,wy=.004,var=1.2,n=1024,light=None):
    """이음매가 있는 판. nx, ny는 한 장 안의 판 수"""
    a=np.zeros((n,n,3),'f4')+np.array(base,float)+(noise(n,90)*var+noise(n,2)*.5)[...,None];x=(np.arange(n)+.5)/n
    f=lambda k,w:np.zeros(n) if not k else np.clip(1.6-np.minimum(np.mod(x*k,1),1-np.mod(x*k,1))/k/w*1.6,0,1)
    m=np.maximum(f(nx,wx)[None,:],f(ny,wy)[:,None])[...,None];a=a*(1-m)+np.array(c,float)*m;save(name,a)
def atlas():
    im=Image.new('RGB',(W,H),(240,240,238));d=ImageDraw.Draw(im);K=(24,24,26);MG=(182,0,82);Y=(250,206,20);GR=(20,96,62);NV=(16,40,120);r=np.random.default_rng(5)
    B=lambda k:[round(q) for q in(AO[k][0]*W,AO[k][1]*H,(AO[k][2]-AO[k][0])*W,(AO[k][3]-AO[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def ring(cx,cy,R,s=1.):d.ellipse([cx-R,cy-R,cx+R,cy+R],fill='white',outline=MG,width=int(R*.17));bold(d,(cx,cy-R*.34),'E',int(R*.5),K,'mm',2);bold(d,(cx,cy+R*.26),'27',int(R*.72),K,'mm',3)
    for k,l,ro in(('name6',('都庁前','とちょうまえ','Tochomae'),('代々木','よよぎ','Yoyogi')),('name7',('代々木','よよぎ','Yoyogi'),('都庁前','とちょうまえ','Tochomae'))):       # 화살표는 타는 방향(오른쪽)
        x,y,w,h=bg(k,(252,252,252));d.rectangle([x,y,x+w,y+54],fill=MG);ring(x+w*.40,y+160,74);bold(d,(x+w*.50,y+150),'新 宿',120,K,'lm',4);text(d,(x+w*.52,y+246),'しんじゅく  Shinjuku',38,K)
        d.rectangle([x,y+288,x+w,y+h],fill=(40,42,48));bold(d,(x+40,y+344),f'{l[0]}  {l[2]}',44,(180,180,184),'lm',1);bold(d,(x+w-120,y+344),f'{ro[0]}  {ro[2]}',50,'white','rm',2);arrow(d,x+w-64,y+344,40,0,(255,255,255))
    x,y,w,h=bg('nameV',(250,250,248));ring(x+w/2,y+130,96);[bold(d,(x+w/2,y+350+i*230),c,150,K,'mm',4) for i,c in enumerate('新宿')];text(d,(x+w/2,y+750),'しんじゅく',42,MG,'mm');text(d,(x+w/2,y+810),'Shinjuku',42,K,'mm')
    for k,n_,t,e in(('dir6','6','六本木・大門・両国 方面','for Roppongi, Daimon, Ryogoku'),('dir7','7','都庁前・光が丘・飯田橋 方面','for Tochomae, Hikarigaoka, Iidabashi')):
        x,y,w,h=bg(k,(248,246,232));left=k=='dir6';q=x+90 if left else x+w-90;d.rectangle([x,y,x+36,y+h] if left else [x+w-36,y,x+w,y+h],fill=(220,90,60));bold(d,(q+20*(1 if left else -1),y+96),n_,150,K,'mm',4);bold(d,(x+(230 if left else 60),y+74),t,80,K,'lm',2);text(d,(x+(230 if left else 60),y+150),e,42,K)
    for k,t in(('time6','六本木・大門 方面'),('time7','都庁前・光が丘 方面')):
        x,y,w,h=bg(k,(204,24,60));d.rectangle([x+22,y+22,x+w-22,y+h-22],fill=(250,250,248));d.rectangle([x+22,y+22,x+w-22,y+96],fill=MG);bold(d,(x+w/2,y+60),t,36,'white','mm',1)
        for i in range(20):
            z=y+116+i*37;c=((222,242,226),(250,226,226),(250,250,240))[i%3];d.rectangle([x+30,z-15,x+w-30,z+17],fill=c);bold(d,(x+48,z),f'{(5+i)%24:02d}',24,K,'mm',1)
            for j in range(3 if i in(0,19) else 11):text(d,(x+84+j*28,z),f'{(j*5+i*3)%60:02d}',17,((60,60,64),(190,30,50))[(i+j)%5==0],'mm')
    for k,s in(('line6',1),('line7',-1)):
        x,y,w,h=bg(k,(250,250,250));bold(d,(x+w/2,y+54),'大江戸線 停車駅',40,K,'mm',2);d.line([x+110,y+130,x+110,y+480,x+110,y+840],fill=MG,width=20);d.rounded_rectangle([x+110,y+130,x+320,y+480],60,outline=MG,width=20)
        for i in range(15):z=y+150+i*48;q=x+110;d.ellipse([q-14,z-14,q+14,z+14],fill='white',outline=K,width=4);d.line([q+34,z,q+34+60+r.integers(60),z],fill=(70,70,76),width=9)
        d.ellipse([x+88,y+494,x+132,y+538],fill=(230,40,40))
    for k,t in(('n6','6'),('n7','7')):x,y,w,h=bg(k,(250,250,250));bold(d,(x+w/2,y+h/2),t,240,K,'mm',5)
    x,y,w,h=bg('exit',Y);d.rectangle([x,y,x+w,y+250],fill=(28,40,62));arrow(d,x+110,y+125,80,-90,Y);bold(d,(x+350,y+90),'出口',120,Y,'mm',3);text(d,(x+350,y+190),'Exit',60,Y,'mm');bold(d,(x+40,y+320),'A1',90,K,'lm',3);bold(d,(x+180,y+320),'南方面出口',62,K,'lm',2)
    d.rectangle([x,y+400,x+w,y+700],fill=(250,250,248));[(d.ellipse([x+36,y+430+i*88,x+96,y+490+i*88],outline=c,width=12),bold(d,(x+120,y+460+i*88),t,46,K,'lm',1)) for i,(t,c) in enumerate((('都営新宿線',(110,190,60)),('京王新線',(220,0,120)),('JR線・小田急線',(60,60,64))))];bold(d,(x+40,y+780),'2-8',80,K,'lm',3);bold(d,(x+210,y+780),'西口方面',60,K,'lm',2);arrow(d,x+w/2,y+910,64,-90,K)
    x,y,w,h=bg('xfer',(250,250,248));arrow(d,x+90,y+110,66,-90,K);bold(d,(x+190,y+76),'のりかえ',70,K,'lm',2);text(d,(x+500,y+80),'Transfer',44,K)
    for i,(t,e,c) in enumerate((('都営新宿線','Shinjuku Line',(110,190,60)),('京王新線','Keio New Line',(220,0,120)))):d.ellipse([x+190,y+150+i*112,x+270,y+230+i*112],outline=c,width=16);bold(d,(x+300,y+176+i*112),t,60,K,'lm',2);text(d,(x+302,y+226+i*112),e,34,K)
    x,y,w,h=bg('guideh',(18,62,50));bold(d,(x+40,y+84),'出口・施設のご案内',72,'white','lm',2);d.rectangle([x+w-330,y,x+w,y+h],fill=Y);bold(d,(x+w-250,y+84),'出口',84,K,'lm',2);arrow(d,x+w-45,y+84,38,0,K)
    x,y,w,h=bg('map',(236,240,230))
    for i in range(16):
        a,b=x+30+(i%4)*165,y+30+(i//4)*160;d.rectangle([a,b,a+90+r.integers(50),b+80+r.integers(60)],fill=((214,226,206),(246,226,196),(214,220,236),(250,250,246))[r.integers(4)],outline=(160,170,160),width=3)
    d.line([x,y+400,x+w,y+300],fill=(250,216,120),width=26);d.line([x+300,y,x+380,y+h],fill=MG,width=12);d.line([x,y+520,x+w,y+430],fill=(110,190,60),width=12);d.ellipse([x+320,y+440,x+372,y+492],fill=(220,30,40))
    x,y,w,h=bg('info',Y)
    for i in range(15):bold(d,(x+24,y+34+i*44),('A1','2','3','4','5','6','7','8')[i%8],30,K,'lm',1);d.line([x+100,y+34+i*44,x+170+r.integers(230),y+34+i*44],fill=(60,56,30),width=9)
    x,y,w,h=bg('guidef',(18,62,50));[(d.ellipse([x+40+i*290,y+44,x+124+i*290,y+128],fill='white',outline=c,width=14),bold(d,(x+140+i*290,y+86),t,42,'white','lm',1)) for i,(t,c) in enumerate((('新宿線',(110,190,60)),('京王新線',(220,0,120)),('JR線',(60,60,64)),('小田急',(30,90,190))))]
    x,y,w,h=bg('net',(250,250,250));[d.line([(x+20+j*60,y+20+(i*31+j*j*7)%130) for j in range(10)],fill=c,width=7) for i,c in enumerate((MG,(110,190,60),(230,130,30),(40,110,190),(150,120,200)))]
    x,y,w,h=bg('note',(250,250,250));d.rectangle([x,y,x+w,y+60],fill=GR);bold(d,(x+w/2,y+30),'お知らせ',38,'white','mm',1);[d.line([x+24,y+90+i*24,x+120+r.integers(150),y+90+i*24],fill=(96,96,100),width=7) for i in range(8)]
    for i,k in enumerate(('ad1','ad2','ad3','ad4')):x,y,w,h=B(k);q=Image.new('RGB',(w,h));land(ImageDraw.Draw(q),q,(0,0,w,h),(i+1)%4);im.paste(q,(x,y))
    x,y,w,h=bg('decal',(236,236,232));bold(d,(x+16,y+34),'5号車 3番ドア',34,NV,'lm',1);[(d.ellipse([x+16+i*94,y+70,x+100+i*94,y+154],outline=(210,30,40),width=10),d.line([x+30+i*94,y+84,x+86+i*94,y+140],fill=(210,30,40),width=10)) for i in range(3)]
    x,y,w,h=bg('ban',Y);bold(d,(x+w/2,y+44),'非常停止ボタン',34,(200,20,30),'mm',2);d.ellipse([x+w/2-44,y+72,x+w/2+44,y+160],fill=(214,24,34));bold(d,(x+w/2,y+116),'SOS',32,'white','mm',1)
    x,y,w,h=bg('sos',(246,190,40));bold(d,(x+90,y+70),'SOS',54,K,'mm',2);arrow(d,x+190,y+80,44,0,K);d.ellipse([x+60,y+130,x+190,y+260],fill=(210,30,40))
    x,y,w,h=bg('ev',NV);bold(d,(x+w/2,y+56),'エレベーター',38,'white','mm',1);d.rectangle([x+66,y+96,x+204,y+226],outline='white',width=8);[d.ellipse([x+88+i*38,y+124,x+110+i*38,y+146],fill='white') for i in range(3)];[d.rectangle([x+86+i*38,y+152,x+112+i*38,y+212],fill='white') for i in range(3)];text(d,(x+w/2,y+254),'Elevator',30,'white','mm')
    for k,t in(('led6','両国 大門方面'),('led7','光が丘')):x,y,w,h=bg(k,(12,12,14));bold(d,(x+14,y+40),'各停 '+t.split()[0],34,(255,150,40),'lm',1);bold(d,(x+14,y+94),'0:0'+('4' if k=='led6' else '6')+' 発車',34,(120,230,120),'lm',1)
    x,y,w,h=bg('door',(200,200,198));bold(d,(x+w/2,y+44),'機械室',46,K,'mm',1);text(d,(x+w/2,y+92),'関係者以外立入禁止',24,(190,30,30),'mm')
    x,y,w,h=bg('esc',(250,250,250));d.line([(x+40,y+220),(x+90,y+220),(x+180,y+100),(x+226,y+100)],fill=K,width=20);d.ellipse([x+120,y+40,x+150,y+70],fill=K);bold(d,(x+w/2,y+266),'手すりにおつかまりください',19,K,'mm',1)
    x,y,w,h=B('poster');q=Image.new('RGB',(620,740));land(ImageDraw.Draw(q),q,(0,0,620,740),3);im.paste(q.resize((w,h),Image.LANCZOS),(x,y))
    im.save(O+'z_oedo_atlas.png')
def atlas2():
    """개찰구 쪽 안내판. 건물과 가게 이름은 넣지 않는다"""
    im=Image.new('RGB',(W2,H2),(240,240,238));d=ImageDraw.Draw(im);K=(24,24,26);MG=(182,0,82);Y=(250,206,20);GR=(20,96,62);DG=(24,62,52);LG=(120,196,40);PK=(220,0,120);WH=(250,250,250);r=np.random.default_rng(8)
    B=lambda k:[round(q) for q in(AO2[k][0]*W2,AO2[k][1]*H2,(AO2[k][2]-AO2[k][0])*W2,(AO2[k][3]-AO2[k][1])*H2)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def ring(cx,cy,R,c,t,n=None):
        d.ellipse([cx-R,cy-R,cx+R,cy+R],fill='white',outline=c,width=max(4,int(R*.18)))
        if n:bold(d,(cx,cy-R*.34),t,int(R*.5),K,'mm',2);bold(d,(cx,cy+R*.26),n,int(R*.72),K,'mm',3)
        else:bold(d,(cx,cy),t,int(R*.95),K,'mm',2)
    def lines(x,y,s,col,L=(('E',MG,'都営大江戸線','Oedo Line'),('S',LG,'都営新宿線','Shinjuku Line'),('KO',PK,'京王新線','Keio New Line')),dx=9.2):
        for i,(t,c,j,e) in enumerate(L):q=x+i*s*dx;ring(q,y,s*.95,c,t);bold(d,(q+s*1.3,y-s*.32),j,int(s*1.02),col,'lm',2);text(d,(q+s*1.3,y+s*.62),e,int(s*.52),col)
    for k,t,e,L in(('gateS','新宿駅 南方面改札','Shinjuku Sta. South Gate',3),('gateN','新宿駅 JR線方面改札','Shinjuku Sta. JR Lines Gate',1)):
        x,y,w,h=bg(k,WH);d.rectangle([x,y+h-20,x+w,y+h],fill=(0,160,90));d.ellipse([x+30,y+40,x+130,y+140],fill=(0,160,90));bold(d,(x+160,y+66),t,62,K,'lm',2);text(d,(x+160,y+126),e,40,K);lines(x+930 if L==3 else x+1250,y+84,62,K,(('E',MG,'都営大江戸線','Oedo Line'),('S',LG,'都営新宿線','Shinjuku Line'),('KO',PK,'京王新線','Keio New Line'))[:L],9.8)
    x,y,w,h=bg('face',WH);d.rectangle([x,y,x+w,y+36],fill=DG);bold(d,(x+90,y+180),'都営大江戸線',150,K,'lm',4);text(d,(x+96,y+310),'Oedo Line',84,K);ring(x+1290,y+210,140,MG,'E','27');bold(d,(x+1580,y+180),'新宿駅',160,K,'lm',4);text(d,(x+1586,y+310),'Shinjuku Sta.',84,K)
    x,y,w,h=bg('dirp',(30,36,36));arrow(d,x+90,y+95,56,180,WH);d.rectangle([x+170,y+36,x+280,y+154],outline='white',width=6);[d.ellipse([x+188+i*30,y+54,x+206+i*30,y+72],fill='white') for i in range(3)];[d.rectangle([x+187+i*30,y+78,x+207+i*30,y+138],fill='white') for i in range(3)];d.line([x+320,y+24,x+320,y+166],fill='white',width=5);arrow(d,x+400,y+95,56,-90,WH);lines(x+540,y+90,48,'white')
    x,y,w,h=bg('dirt',(30,36,36));arrow(d,x+100,y+95,56,-90,WH);lines(x+260,y+90,52,'white')
    x,y,w,h=bg('exits',Y);arrow(d,x+90,y+100,60,-90,K);bold(d,(x+190,y+80),'A1 出口',96,K,'lm',3);text(d,(x+194,y+160),'Exit A1',44,K);bold(d,(x+680,y+80),'南方面 地上',72,K,'lm',2);text(d,(x+684,y+160),'South, Street level',40,K)
    x,y,w,h=bg('bulk',DG);d.line([x,y+166,x+w,y+166],fill='white',width=5);arrow(d,x+110,y+84,60,-90,WH);lines(x+290,y+80,50,'white',(('S',LG,'都営新宿線','Shinjuku Line'),('KO',PK,'京王新線','Keio New Line')),10.);arrow(d,x+110,y+250,60,135,WH);lines(x+290,y+248,50,'white',(('E',MG,'都営大江戸線','Oedo Line'),))
    x,y,w,h=bg('left',DG);arrow(d,x+90,y+95,56,180,WH);lines(x+240,y+90,50,'white',(('S',LG,'都営新宿線','Shinjuku Line'),('KO',PK,'京王新線','Keio New Line')),10.)
    x,y,w,h=bg('fare',(246,246,244));d.rectangle([x,y,x+w,y+50],fill=GR);bold(d,(x+w/2,y+26),'きっぷ 運賃表',36,'white','mm',1)
    for c,P_ in(((MG),[(80,150),(520,150),(520,420),(80,420),(80,150)]),((LG),[(30,290),(900,250),(1250,330)]),((40,110,190),[(300,70),(330,300),(820,490)]),((230,130,30),[(700,80),(640,300),(1180,460)]),((150,120,200),[(60,480),(600,360),(1230,120)])):
        d.line([(x+a,y+b) for a,b in P_],fill=c,width=12)
        for (a,b),(e,f) in zip(P_,P_[1:]):
            n=max(2,int(np.hypot(e-a,f-b)/62))
            for i in range(n):q=(x+a+(e-a)*i/n,y+b+(f-b)*i/n);d.rectangle([q[0]-16,q[1]-13,q[0]+16,q[1]+13],fill='white',outline=(90,90,94),width=2);text(d,q,str(180+40*int(r.integers(7))),14,K,'mm')
    d.ellipse([x+500,y+270,x+540,y+310],fill=(230,40,40))
    for k in('pilS','pilN'):
        x,y,w,h=bg(k,WH);d.ellipse([x+w/2-60,y+50,x+w/2+60,y+170],fill=(0,160,90));bold(d,(x+w/2,y+270),'新宿駅',96,K,'mm',3);text(d,(x+w/2,y+350),'Shinjuku Sta.',46,K,'mm');bold(d,(x+w/2,y+480),'都営大江戸線',68,K,'mm',2);text(d,(x+w/2,y+540),'Oedo Line',40,K,'mm');ring(x+w/2,y+720,150,MG,'E','27')
        if k=='pilS':
            for i,(t,n,c,j,e) in enumerate((('S','01',LG,'都営新宿線','Shinjuku Line'),('KO','01',PK,'京王新線','Keio New Line'))):q=x+w*(.27+.46*i);ring(q,y+980,66,c,t,n);bold(d,(q,y+1086),j,36,K,'mm',1);text(d,(q,y+1130),e,26,K,'mm')
        z=y+h-420;d.rectangle([x+30,z,x+w-30,z+180],outline=(200,40,40),width=5);bold(d,(x+w/2,z+60),'JR線の改札へは',38,K,'mm',1);bold(d,(x+w/2,z+116),'通り抜けできません' if k=='pilS' else 'まっすぐお進みください',34,K,'mm',1);d.rectangle([x+30,z+210,x+w-30,z+390],fill=(206,30,44));bold(d,(x+w/2,z+280),'危険物品持込み厳禁',42,'white','mm',1);text(d,(x+w/2,z+340),'NO DANGEROUS GOODS',28,'white','mm')
    x,y,w,h=bg('mapy',Y);bold(d,(x+30,y+44),'駅周辺案内図',46,K,'lm',2);bold(d,(x+w-30,y+44),'A1',50,K,'rm',2);d.rectangle([x+20,y+84,x+300,y+h-20],fill=(226,230,246));d.rectangle([x+320,y+84,x+w-20,y+h-20],fill=(244,248,226))
    for i in range(14):a,b=x+30+(i%3)*90,y+96+(i//3)*74;d.rectangle([a,b,a+50+r.integers(30),b+40+r.integers(24)],fill=((196,210,236),(236,214,196),(206,226,200))[r.integers(3)])
    d.line([x+20,y+330,x+300,y+210],fill=MG,width=9)
    for i in range(18):a=x+340+(i%2)*220;b=y+110+(i//2)*38;d.ellipse([a,b-8,a+16,b+8],fill=(60,120,70));d.line([a+30,b,a+90+r.integers(90),b],fill=(80,84,70),width=7)
    x,y,w,h=bg('slip',(248,246,238));bold(d,(x+w/2,y+50),'お客様へ',46,K,'mm',2);[bold(d,(x+w-50-i*62,y+110+j*44),ch,36,((40,40,44),(200,30,40))[i==2],'mm',1) for i,t in enumerate(('窓口は優先通','路です自動改','札をご利用く','ださい駅係員')) for j,ch in enumerate(t)]
    x,y,w,h=bg('lost',WH);d.rectangle([x,y,x+w,y+90],fill=K);bold(d,(x+w/2,y+46),'駅事務室',58,'white','mm',2);bold(d,(x+w/2,y+160),'お忘れもの承り所',46,K,'mm',1);text(d,(x+w/2,y+230),'Lost & Found',40,K,'mm')
    x,y,w,h=bg('wind',(20,62,176));bold(d,(x+w/2,y+90),'ご案内',90,'white','mm',3);text(d,(x+w/2,y+190),'Station Office',46,'white','mm')
    x,y,w,h=bg('screen',(20,36,120));d.rectangle([x+20,y+20,x+w-20,y+100],fill=(236,240,250));bold(d,(x+w/2,y+60),'運行情報',56,K,'mm',2);[(d.rectangle([x+30,y+130+i*62,x+90,y+170+i*62],fill=(MG,LG,PK,(60,130,200))[i]),bold(d,(x+120,y+150+i*62),'平常どおり運転しています',34,'white','lm',1)) for i in range(4)]
    x,y,w,h=bg('tick',GR);bold(d,(x+w/2,y+80),'きっぷうりば',62,'white','mm',2);text(d,(x+w/2,y+150),'Tickets',50,'white','mm');[d.rectangle([x+40+i*105,y+220,x+125+i*105,y+380],fill=(236,238,240)) for i in range(4)]
    x,y,w,h=bg('stop',K);d.ellipse([x+40,y+40,x+210,y+210],fill=(220,30,40));d.rectangle([x+70,y+108,x+180,y+142],fill='white')
    x,y,w,h=bg('go',K);arrow(d,x+125,y+125,84,180,(40,230,150))
    x,y,w,h=bg('ic',(200,30,70));bold(d,(x+w/2,y+110),'IC',110,'white','mm',3)
    x,y,w,h=bg('exitn',Y);arrow(d,x+58,y+61,38,-90,K);bold(d,(x+118,y+46),'出口',58,K,'lm',2);text(d,(x+120,y+97),'Exit',28,K);bold(d,(x+330,y+46),'JR線・西口 方面',44,K,'lm',1);text(d,(x+332,y+97),'JR Lines, West',26,K)
    x,y,w,h=bg('dirn',(30,36,36));arrow(d,x+45,y+40,26,-90,WH);lines(x+120,y+38,29,'white',(('E',MG,'都営大江戸線','Oedo Line'),));bold(d,(x+450,y+40),'ホーム  Platforms',30,'white','lm',1)
    im.save(O+'z_oedo_atlas2.png')
if __name__=='__main__':
    tile();seams('zo_blue',(20,62,176),1,0,(150,156,164),wx=.0035,var=1.);seams('zo_wall',(150,152,160),2,1,(70,72,78),.004,.006);seams('zo_ceil',(214,216,212),1,0,(70,70,70),wx=.0022,var=1.6);seams('zo_white',(222,222,220),2,2,(150,150,150),.002,.003);seams('zo_slat',(206,208,206),0,3,(66,66,66),.003,.003);atlas();atlas2();seams('zo_slatv',(206,208,206),3,0,(66,66,66),.004,.004);seams('zo_tilew',(226,226,224),4,2,(176,176,176),.002,.003)
