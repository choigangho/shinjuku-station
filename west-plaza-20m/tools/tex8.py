"""게이오 승강장의 그림: 바닥 두 가지와 atlas8.png. 광고는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W8,H8=4096,2048
P8=lambda x,y,w,h:(x/W8,y/H8,(x+w)/W8,(y+h)/H8)
A8=dict(name=P8(0,0,1500,340),wname=P8(1510,0,1100,300),dep3=P8(0,350,1300,560),dep12=P8(1310,350,1300,560),p1=P8(2620,0,1470,260),p2=P8(2620,270,1470,260),p3=P8(2620,540,1470,260),p0=P8(2620,810,1470,260),
 exit=P8(0,920,1900,250),wc=P8(1910,920,700,250),caution=P8(0,1180,700,190),decal=P8(710,1180,420,420),note=P8(1140,1180,360,420),qb=P8(1510,1180,190,560),qo=P8(1710,1180,190,560),nori=P8(1910,1180,330,560),
 sup=P8(2250,1180,1840,380),vend=P8(2250,1570,900,470),lock=P8(3160,1570,930,470),guide=P8(0,1610,560,430),guide2=P8(570,1610,560,430),wcw=P8(1140,1610,360,430),wcm=P8(1510,1750,360,290),fare=P8(1880,1750,360,290),stairs=P8(0,1380,700,220))
def tiles(name,base,n=2048,C=12,var=2.2,extra=None):
    """0.3m 정사각 판, 한 장 3.6m"""
    rg=np.random.default_rng(len(name));k=n//C;n=k*C;b=np.array(base,float)+np.zeros((C,C,3));t=rg.normal(0,var,(C,C))
    if extra:extra(b)
    a=np.kron(b+t[...,None],np.ones((k,k,1)))+(noise(n,.9)*8+noise(n,2.)*5+noise(n,60)*2.5)[...,None];a[noise(n,1.4)>2.0]-=22
    m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(5):m[(q+o)%n]=1;m[:,(q+o)%n]=1
    m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.75)+np.array([84,82,76])*m[...,None]*.75;save(name,a);nrm(name+'_n',-m+noise(n,60)*.4,1.)
def hallmix(b):
    """서쪽 홀: 밝은 판 사이에 짙은 회색과 붉은 갈색 판(사진)"""
    for i,j,c in((1,2,0),(3,7,1),(4,10,0),(6,4,2),(8,1,1),(9,8,0),(11,5,2),(6,11,0)):b[i,j]=((74,74,76),(140,70,58),(118,112,104))[c]
def ribs(n=512):
    """승강장 끝의 홈 파인 판. 한 장 0.6m"""
    y=np.arange(n)/n*12;s=(np.mod(y,1)<.42)*1.;s=G(s,2);save('edgerib',(np.array([176,174,166.])*(1-.72*s[:,None]))[:,None]*np.ones((1,n,1))+(noise(n,1.)*5)[...,None])
def dots(n=512):
    """점 돌기 블록 한 장 0.3m(5x5)"""
    y,x=np.mgrid[:n,:n]/n*5;r=np.hypot(np.mod(x,1)-.5,np.mod(y,1)-.5);h=np.clip((.30-r)/.10,0,1);a=np.array([222,168,40.])+(h*34-14*np.exp(-((r-.33)/.05)**2)+noise(n,1.2)*5+noise(n,30)*4)[...,None];a[:4]*=.7;a[:,:4]*=.7;save('bdots',a)
def atlas():
    im=Image.new('RGB',(W8,H8),(238,238,234));d=ImageDraw.Draw(im);K=(24,24,26);Y=(252,206,20);MG=(200,30,110);N=(24,24,70);r=np.random.default_rng(8)
    B=lambda k:[round(q) for q in(A8[k][0]*W8,A8[k][1]*H8,(A8[k][2]-A8[k][0])*W8,(A8[k][3]-A8[k][1])*H8)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    for k,s in(('name',1.),('wname',.80)):
        x,y,w,h=bg(k,(252,252,252));q=lambda v:int(v*s);d.ellipse([x+w//2-q(330),y+q(24),x+w//2-q(190),y+q(164)],outline=MG,width=q(12));bold(d,(x+w/2-q(260),y+q(74)),'KO',q(44),N,'mm',2);bold(d,(x+w/2-q(260),y+q(120)),'01',q(50),N,'mm',2)
        bold(d,(x+w/2+q(40),y+q(94)),'新 宿',q(130),K,'mm',4);text(d,(x+w/2+q(20),y+q(190)),'しんじゅく  Shinjuku',q(42),K,'mm');d.rectangle([x,y+h-q(100),x+w,y+h-q(80)],fill=MG);d.rectangle([x,y+h-q(74),x+w,y+h-q(58)],fill=N);d.rectangle([x+w-q(180),y+h-q(130),x+w-q(140),y+h-q(50)],fill=MG);text(d,(x+w-q(300),y+q(60)),'笹塚',q(46),K,'mm');text(d,(x+w-q(300),y+q(106)),'Sasazuka',q(30),K,'mm');arrow(d,x+w-q(150),y+q(70),q(44),0,N)
    for k,t in(('dep3',('3','')),('dep12',('2','1'))):
        x,y,w,h=bg(k,(58,62,68));bold(d,(x+70,y+60),t[0],84,'white','mm',3);bold(d,(x+130,y+58),'発車案内',56,'white','lm',2);text(d,(x+400,y+62),'Departure Information',34,(210,210,210));d.ellipse([x+w-330,y+14,x+w-240,y+104],outline=(240,190,40),width=8);d.line([x+w-285,y+58,x+w-285,y+28],fill=(240,190,40),width=6);d.line([x+w-285,y+58,x+w-262,y+66],fill=(240,190,40),width=6)
        if t[1]:bold(d,(x+w-70,y+60),t[1],84,'white','mm',3)
        for i in range(4):d.rectangle([x+20,y+130+i*106,x+w-20,y+222+i*106],fill=(20,20,22))
        for i in range(4):
            c=((255,90,60),(120,230,120),(255,190,70),(120,230,120))[i];bold(d,(x+50,y+176+i*106),('特急','各停','準特急','快速')[i],50,c,'lm',1);bold(d,(x+330,y+176+i*106),f'{9+i//2}:{(5+i*7):02d}',50,(255,190,70),'lm',1);bold(d,(x+560,y+176+i*106),('高尾山口','調布','京王八王子','橋本')[i],50,(255,190,70),'lm',1);bold(d,(x+w-60,y+176+i*106),'10両',46,(120,230,120),'rm',1)
    for k,n_,c in(('p1','1',(120,40,30)),('p2','2',(60,130,40)),('p3','3',(26,26,30)),('p0','',(26,26,30))):
        x,y,w,h=bg(k,(250,250,248))
        if n_:
            d.rounded_rectangle([x+40,y+30,x+240,y+230],16,fill=c);bold(d,(x+140,y+130),n_,170,'white','mm',4)
            bold(d,(x+290,y+80),'笹塚・明大前・調布・府中',74,K,'lm',2);bold(d,(x+290,y+162),'京王八王子・高尾山口・橋本 方面',60,K,'lm',1);text(d,(x+292,y+224),'for Meidaimae, Chofu, Keio-hachioji, Hashimoto',36,K)
        else:bold(d,(x+w/2,y+90),'降車専用ホーム',100,(200,30,30),'mm',3);text(d,(x+w/2,y+190),'Arrivals only  /  乗車はできません',52,K,'mm')
    x,y,w,h=bg('exit',(250,250,248));arrow(d,x+110,y+125,74,-90,K);d.rectangle([x+230,y+20,x+560,y+230],fill=Y);bold(d,(x+395,y+90),'出口',110,K,'mm',3);text(d,(x+395,y+186),'Exit',58,K,'mm');bold(d,(x+610,y+76),'京王西口・百貨店口',76,K,'lm',2);bold(d,(x+610,y+160),'JR線連絡口・地下鉄線',62,K,'lm',1);text(d,(x+612,y+218),'West Gate / JR Transfer Gate',38,K);arrow(d,x+1700,y+125,74,-90,K)
    x,y,w,h=bg('wc',(250,250,248))
    for i,c in enumerate(((200,30,40),(30,90,190))):
        d.rectangle([x+30+i*170,y+30,x+180+i*170,y+220],fill=c);cx=x+105+i*170;d.ellipse([cx-18,y+52,cx+18,y+88],fill='white');d.polygon([(cx,y+92),(cx-42,y+160),(cx+42,y+160)] if i==0 else [(cx-34,y+94),(cx+34,y+94),(cx+22,y+160),(cx-22,y+160)],fill='white');d.rectangle([cx-16,y+158,cx+16,y+206],fill='white')
    bold(d,(x+390,y+90),'お手洗',66,K,'lm',2);text(d,(x+392,y+160),'Toilets',42,K);arrow(d,x+630,y+130,50,0,K)
    x,y,w,h=bg('caution',(248,248,246));bold(d,(x+w/2,y+66),'注  意',84,(214,30,40),'mm',3);text(d,(x+w/2,y+146),'荷物を立て掛けないでください。',42,K,'mm')
    x,y,w,h=bg('decal',(232,232,228))
    for i,t in enumerate(('8両','10両')):bold(d,(x+30,y+50+i*70),t,56,K,'lm',2);d.rectangle([x+190,y+30+i*70,x+390,y+68+i*70],fill=(230,120,30))
    for i in range(3):d.ellipse([x+30+i*130,y+200,x+130+i*130,y+300],outline=(210,30,40),width=12);d.line([x+46+i*130,y+216,x+114+i*130,y+284],fill=(210,30,40),width=12);d.ellipse([x+66+i*130,y+224,x+94+i*130,y+252],fill=K)
    for i in range(3):d.line([x+30,y+330+i*28,x+360-i*50,y+330+i*28],fill=(110,110,112),width=8)
    x,y,w,h=bg('note',(248,248,248));d.rectangle([x,y,x+w,y+90],fill=(30,110,70));bold(d,(x+w/2,y+44),'ご案内',56,'white','mm',2)
    for i in range(9):d.line([x+30,y+130+i*30,x+150+r.integers(180),y+130+i*30],fill=(90,90,96),width=7)
    for k,c in(('qb',(60,56,160)),('qo',(226,120,40))):
        x,y,w,h=bg(k,(214,216,214));d.rectangle([x,y,x+w,y+110],fill=c);bold(d,(x+w/2,y+54),'先発',66,'white','mm',2);d.rectangle([x,y+h-110,x+w,y+h],fill=c);arrow(d,x+w/2,y+h/2,72,-90,K);bold(d,(x+w/2,y+h-56),'2列',62,'white','mm',2)
    x,y,w,h=B('nori')
    for i,c in enumerate(((226,60,110),(150,190,50),(236,236,230))):d.rectangle([x+i*110,y,x+110+i*110,y+h],fill=c)
    d.rectangle([x,y+20,x+w,y+230],fill=(244,244,240));bold(d,(x+w/2,y+60),'のりかえ',62,K,'mm',2);arrow(d,x+w/2,y+155,60,-90,K);[bold(d,(x+55+i*110,y+400),t,54,'white' if i<2 else K,'mm',2) for i,t in enumerate('地S京')]
    x,y,w,h=B('sup');d.rectangle([x,y,x+w,y+h],fill=(206,24,44));bold(d,(x+w/2,y+36),'駅まるごと展覧会  STATION GALLERY',44,'white','mm',2)
    for i in range(8):q=Image.new('RGB',(600,830));land(ImageDraw.Draw(q),q,(0,0,600,830),i%4);im.paste(q.resize((200,276),Image.LANCZOS),(x+30+i*225,y+84))
    x,y,w,h=bg('vend',(20,46,120));bold(d,(x+w/2,y+80),'おかえりなさい',90,'white','mm',3);d.ellipse([x+300,y+170,x+600,y+470],fill=(240,196,80));text(d,(x+w/2,y+150),'Welcome back',44,'white','mm')
    x,y,w,h=bg('lock',(244,150,30));bold(d,(x+w/2,y+90),'コインロッカー',96,'white','mm',3);text(d,(x+w/2,y+190),'Coin Lockers',60,'white','mm');arrow(d,x+w/2,y+330,90,180,'white')
    for k,t in(('guide','構内のご案内'),('guide2','乗車位置のご案内')):
        x,y,w,h=bg(k,(250,250,250));d.rectangle([x,y,x+w,y+70],fill=(30,110,70));bold(d,(x+w/2,y+36),t,46,'white','mm',2)
        for i in range(12):d.rectangle([x+30+(i%4)*130,y+100+(i//4)*105,x+30+(i%4)*130+60+r.integers(50),y+170+(i//4)*105],outline=(120,150,130),width=5,fill=(226,238,228) if r.random()<.6 else (250,226,190))
    for k,c in(('wcw',(214,60,80)),('wcm',(60,110,190))):
        x,y,w,h=bg(k,(150,186,180));cx=x+w/2;s=h/430;d.ellipse([cx-34*s,y+50*s,cx+34*s,y+118*s],fill=c);d.polygon([(cx,y+124*s),(cx-84*s,y+290*s),(cx+84*s,y+290*s)] if k=='wcw' else [(cx-70*s,y+128*s),(cx+70*s,y+128*s),(cx+44*s,y+290*s),(cx-44*s,y+290*s)],fill=c);d.rectangle([cx-30*s,y+286*s,cx+30*s,y+390*s],fill=c)
    x,y,w,h=bg('fare',(250,250,250));d.rectangle([x,y,x+w,y+50],fill=MG);bold(d,(x+w/2,y+26),'時刻表',40,'white','mm',2)
    for i in range(8):text(d,(x+16,y+72+i*26),f'{5+i:02d}',20,K);d.line([x+60,y+72+i*26,x+120+r.integers(220),y+72+i*26],fill=(100,100,104),width=6)
    x,y,w,h=bg('stairs',(150,40,120));bold(d,(x+w/2,y+76),'のぼり優先',84,'white','mm',2);text(d,(x+w/2,y+166),'UP only',54,'white','mm')
    im.save(O+'atlas8.png')
if __name__=='__main__':tiles('bfloor',(176,172,162));tiles('bhall',(196,186,166),var=2.6,extra=hallmix);ribs();dots();atlas()
