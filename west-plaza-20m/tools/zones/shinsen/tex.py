"""게이오신선 구역의 그림을 전부 코드로 그린다. 사진을 잘라 쓰지 않는다. 광고는 모두 지어낸 것."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import bold,text,arrow,save,noise,nrm,G
from tex3 import land
W_,H_=4096,2048
P=lambda x,y,w,h:(x/W_,y/H_,(x+w)/W_,(y+h)/H_)
AZ=dict(name=P(0,0,1700,310),oedo=P(1710,0,1500,262),exit=P(0,320,1900,297),dep4=P(1910,270,1100,470),dep5=P(3020,270,1070,470),
 colE=P(0,630,300,1200),pB=P(310,630,520,720),bC=P(840,630,520,720),l4=P(1370,630,250,860),l5=P(1630,630,250,860),stick=P(1890,750,1200,250),up=P(3220,0,400,100),ic=P(3630,0,440,220),tk=P(3220,110,400,150),
 noent=P(3100,750,200,200),kaisatsu=P(3310,750,780,130),map=P(1890,1010,900,620),note=P(2800,1010,360,480),exitg=P(3170,960,420,190),led=P(3170,1160,900,190),danger=P(1370,1500,130,520),
 p0=P(310,1360,340,480),p1=P(660,1360,340,480),p2=P(1010,1360,340,480),p3=P(3600,890,240,260),info=P(1510,1500,370,520),go=P(1890,1640,440,220),plat=P(2340,1640,1500,200),fire=P(2340,1850,160,190),station=P(2510,1850,900,190),stop=P(3420,1850,190,190),staff=P(3620,1850,460,190),up2=P(3170,1360,420,260),wc=P(3600,1360,480,180))
def tiles(name,base,C,m_,n,var=2.,spk=1.,extra=None,joint=4,jc=(84,82,78)):
    """C x C장, 한 장 m_ 미터. 줄눈과 알갱이"""
    rg=np.random.default_rng(len(name)+C);k=n//C;n=k*C;b=np.array(base,float)+np.zeros((C,C,3))+rg.normal(0,var,(C,C))[...,None]
    if extra:extra(b,rg)
    a=np.kron(b,np.ones((k,k,1)))+(noise(n,.9)*6*spk+noise(n,2.)*4*spk+noise(n,60)*2.)[...,None];a[noise(n,1.4)>2.1]-=20*spk;a[noise(n,1.3)>2.2]+=16*spk
    m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(joint):m[(q+o)%n]=1;m[:,(q+o)%n]=1
    m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.8)+np.array(jc)*m[...,None]*.8;save(name,a);nrm(name+'_n',-m+noise(n,60)*.4,1.)
def checker(b,rg):
    """지하 1층: 흰 판 사이에 짙은 갈색 판을 서너 장씩 엇갈려 놓은 무늬(사진)"""
    C=len(b)
    for i,j in((2,3),(3,9),(7,1),(8,13),(11,6),(13,11),(14,2),(6,8)):
        for di,dj in((0,0),(1,1),(0,2),(1,3))[:rg.integers(2,5)]:b[(i+di)%C,(j+dj)%C]=(92+rg.normal(0,4),66,58)
def vbrick(name,n=2048,wd=1.8,ht=2.8,band=True):
    """세로로 긴 흰 타일(약 9 x 20cm, 계산), 이웃 줄과 반 장씩 어긋남. band: 바닥에서 1.15~1.26m에 붉은 갈색 띠"""
    nc=20;nr=int(round(ht/.20));H=int(n*ht/wd);W=n;y=np.arange(H)/H*ht;x=np.arange(W)/W*nc;c=np.floor(x).astype(int);rg=np.random.default_rng(5)
    zz=ht-y;R_=zz[:,None]/.20+(c%2)[None]*.5;r=np.floor(R_).astype(int);t=rg.normal(0,4,(nr+2,nc));a=np.array([212,211,201.])[None,None]+t[r%(nr if not band else nr+2),c[None]][...,None]*np.array([1,1,1.05])
    fx=np.mod(x,1)*.09;fy=np.mod(R_,1)*.20;j=np.minimum(np.minimum(fx,.09-fx)[None],np.minimum(fy,.20-fy));m=np.clip((.0042-j)/.0022,0,1)
    if band:
        q=(zz>1.15)&(zz<1.265);c2=np.floor(x*1.).astype(int);a[q]=np.array([150,66,44.])+rg.normal(0,6,nc)[c2][None,:,None];f=np.minimum(np.minimum(fx,.09-fx)[None],np.minimum(np.abs(zz-1.15),np.abs(zz-1.265))[:,None]);mm=np.clip((.0042-f)/.0022,0,1);m=np.where((np.abs(zz-1.2075)<.0605)[:,None],mm,m)
    a=a+(noise(H,40,W)*2.5+noise(H,1.,W)*2)[...,None];a=a*(1-m[...,None])+np.array([112,104,90.])*m[...,None];save(name,a)
def slats(name,n=1024,k=8,base=(146,143,131)):
    """폭 15cm 금속 살 천장, 틈은 어둡게. 한 장 1.2m"""
    x=np.mod(np.arange(n)/n*k,1);g=np.clip((.042-np.minimum(x,1-x))/.02,0,1);rg=np.random.default_rng(2);t=np.repeat(rg.normal(0,2.4,k),n//k);b=np.array(base,float)[None]+t[:,None]+(6*np.cos((x-.5)*np.pi))[:,None]
    a=(b*(1-g[:,None]*.74))[None]*np.ones((n,1,1))+(noise(n,40)*1.6+G(np.random.default_rng(3).standard_normal((n,n)),(30,.6),mode='wrap')*18)[...,None];save(name,a)
def ribs(name,k,base,n=1024):
    """세로로 접은 청동빛 금속판. k장, 이음매마다 어두운 홈과 밝은 모서리"""
    x=np.mod(np.arange(n)/n*k,1);g=np.exp(-((np.minimum(x,1-x))/.028)**2);h=np.exp(-((x-.075)/.02)**2)+.6*np.exp(-((x-.925)/.02)**2);rg=np.random.default_rng(4);t=np.repeat(rg.normal(0,3,k),n//k)
    b=(np.array(base,float)[None]+t[:,None]+h[:,None]*20)*(1-.85*g[:,None]);a=b[None]*np.ones((n,1,1))+(noise(n,60)*3+G(np.random.default_rng(6).standard_normal((n,n)),(40,1.),mode='wrap')*26)[...,None];save(name,a)
def track(n=1024):
    """선로 건너 벽: 폭 0.9m 크림색 판 네 장(3.6m), 높이 -0.5~2.73m. 가운데 갈색 띠 1.37~1.66m(계산)"""
    W=n*2;H=int(W*3.23/3.6);z=2.73-np.arange(H)/H*3.23;x=np.mod(np.arange(W)/W*4,1);rg=np.random.default_rng(8);t=np.repeat(rg.normal(0,3,4),W//4);a=np.array([214,208,184.])[None,None]+t[None,:,None]+np.zeros((H,W,1));q=(z>1.37)&(z<1.66);a[q]=np.array([122,110,86.])
    a+=(noise(H,60,W)*3+np.clip(noise(H,30,W)-1.4,0,2)*-9)[...,None];a[(z<-.2)]*=.92;g=(np.minimum(x,1-x)<.006);a[:,g]*=.35;a[np.abs(z-1.37)<.006]*=.4;a[np.abs(z-1.66)<.006]*=.4;save('zn_track',a)
def dirt(n=1024):
    s=G(np.random.default_rng(9).standard_normal((n,n)),(70,2.2),mode='wrap');s/=s.std();a=np.array([92,74,58.])[None,None]+(noise(n,50)*9+s*8+noise(n,1.2)*6)[...,None]*np.array([1.1,1,.9]);r=np.clip(noise(n,40)-.7,0,1.5)[...,None];a+=r*np.array([34,8,-8.]);save('zn_dirt',a)
    a=np.array([104,82,68.])[None,None]+(noise(n,60)*8+noise(n,5)*4+noise(n,1.2)*6)[...,None];a[::n//2]*=.6;a[1::n//2]*=.6;save('zn_bed',a)
def obrick(n=1024):
    """주황빛 갈색 벽돌(지하 1층 동쪽). 21 x 6cm, 한 장 1.26 x 1.2m"""
    nr=20;nc=6;y=np.arange(n)/n*nr;r=np.floor(y).astype(int);x=np.arange(n)[None]/n*nc+(r%2)[:,None]*.5;c=np.floor(x).astype(int)%nc;rg=np.random.default_rng(10);t=rg.normal(0,1,(nr,nc));a=np.array([172,106,58.])[None,None]+t[r[:,None],c][...,None]*np.array([15,13,9]);fx=np.mod(x,1);fy=np.mod(y,1)[:,None];m=(np.minimum(fx,1-fx)*.21<.004)|(np.minimum(fy,1-fy)*.06<.0035);a+=(noise(n,1.2)*6+noise(n,8)*3)[...,None];a[m]=(96,78,60);save('zn_obrick',a)
def relief(n=1024):
    """에스컬레이터 옆벽의 요철 유리(사진): 검은 틀에 칸마다 거친 무늬. 한 장 2.4 x .95m"""
    H=n*95//240;a=np.array([146,152,146.])[None,None]+(noise(H,1.6,n)*20+noise(H,5,n)*12)[...,None];x=np.mod(np.arange(n)/n*8,1);y=np.arange(H)/H;a[:,np.minimum(x,1-x)<.055]=(30,30,30);a[(y<.05)|(y>.95)|(np.abs(y-.62)<.035)]=(30,30,30);save('zn_relief',a)
def plate(n=512):
    """승강구 앞의 금속 발판: 작은 돌기"""
    y,x=np.mgrid[:n,:n]/n*20;r=np.hypot(np.mod(x,1)-.5,np.mod(y,1)-.5);a=np.array([112,116,122.])+((r<.28)*26-(np.abs(r-.33)<.05)*30+noise(n,20)*4)[...,None];save('zn_plate',a)
def atlas():
    im=Image.new('RGB',(W_,H_),(240,240,236));d=ImageDraw.Draw(im);K=(28,26,26);PK=(206,84,122);HP=(214,24,104);Y=(250,190,20);N=(40,36,84);MG=(206,30,110);LG=(170,200,40);r=np.random.default_rng(8)
    B=lambda k:[round(q) for q in(AZ[k][0]*W_,AZ[k][1]*H_,(AZ[k][2]-AZ[k][0])*W_,(AZ[k][3]-AZ[k][1])*H_)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    def ring(x,y,q,c,a,b,kc=K,f=(252,250,244)):
        d.ellipse([x-q,y-q,x+q,y+q],fill=f,outline=c,width=max(3,q//6))
        if b:bold(d,(x,y-q*.34),a,int(q*.62),kc,'mm',1);bold(d,(x,y+q*.34),b,int(q*.74),kc,'mm',2)
        else:bold(d,(x,y),a,int(q*1.0),kc,'mm',2)
    def dbl(x,y,q,ang,c):arrow(d,x,y,q,ang,c)
    x,y,w,h=bg('name',(252,246,232));cy=y+92;ring(x+560,cy,54,MG,'KO','01');ring(x+690,cy,54,LG,'S','01');bold(d,(x+930,cy-14),'新　宿',104,(60,28,24),'mm',3);text(d,(x+930,cy+68),'しんじゅく  Shinjuku',38,(60,28,24),'mm')
    d.rectangle([x+60,y+176,x+w,y+202],fill=(206,54,86));d.rectangle([x+30,y+212,x+w,y+226],fill=N)
    for cx,a,b,t,e,c in((190,'S','02','新宿三丁目','Shinjuku-sanchome',LG),(1500,'KO','02','初　台','Hatsudai',MG)):d.rectangle([x+cx-20,y+166,x+cx+20,y+236],fill=(60,24,26));ring(x+cx-140,y+118,32,c,a,b);bold(d,(x+cx+10,y+104),t,38,(60,28,24),'mm',1);text(d,(x+cx+10,y+146),e,24,(60,28,24),'mm');text(d,(x+cx,y+264),t.replace('　',''),26,(60,28,24),'mm')
    text(d,(x+870,y+266),'新　宿',36,(60,28,24),'mm')
    x,y,w,h=bg('oedo',(248,248,244));dbl(x+110,y+130,70,180,K);d.ellipse([x+240,y+66,x+366,y+192],outline=(204,40,100),width=24);bold(d,(x+420,y+100),'都営大江戸線のりば',110,K,'lm',3);text(d,(x+424,y+206),'Toei Oedo Line',56,K)
    x,y,w,h=bg('exit',Y);dbl(x+250,y+150,96,-90,K);bold(d,(x+410,y+110),'出口',118,K,'lm',4);text(d,(x+412,y+226),'Exit',56,K);bold(d,(x+660,y+150),'（京王新線口）',60,K,'lm',1);text(d,(x+690,y+226),'Keio Shinsen Gate',40,K);d.line([x+1090,y+6,x+1090,y+h-6],fill=(150,110,10),width=4)
    bold(d,(x+1130,y+72),'のりかえ',66,K,'lm',2);text(d,(x+1420,y+78),'Transfer',40,K)
    for i,(t,e) in enumerate((('JR線','JR Line'),('小田急線','Odakyu Line'),('丸ノ内線','Marunouchi Line'))):q=x+1130+(0,190,470)[i];bold(d,(q,y+160),t,62,K,'lm',2);text(d,(q,y+224),e,30,K)
    for k,n_,dst,cs in(('dep4','4',('橋　本','笹　塚','京王多摩ｾﾝﾀｰ'),('快速','各停','区急')),('dep5','5',('本八幡','本八幡','大　島'),('急行','各停','各停'))):
        x,y,w,h=bg(k,(52,54,58));d.rounded_rectangle([x+26,y+22,x+96,y+92],8,outline='white',width=5);bold(d,(x+61,y+58),n_,60,'white','mm',2);bold(d,(x+124,y+58),'発車案内',58,'white','lm',2);text(d,(x+390,y+64),'Departure Information',36,(200,202,206));text(d,(x+50,y+124),'発車時刻     種別        行先              両数',34,(200,202,206));d.rectangle([x+16,y+150,x+w-16,y+h-18],fill=(8,8,10))
        for i in range(3):yy=y+202+i*96;bold(d,(x+44,yy),f'{14+i//2}:{(24+i*11)%60:02d}',70,(250,250,250),'lm',1);d.rectangle([x+262,yy-38,x+470,yy+38],fill=((40,50,190),(20,110,60),(150,40,40))[i]);bold(d,(x+366,yy),cs[i],62,'white','mm',1);bold(d,(x+520,yy),dst[i],66 if len(dst[i])<6 else 50,(250,250,250),'lm',1);bold(d,(x+w-40,yy),'10両',50,(110,230,120),'rm',1)
    def vt(t,x,y,s,c,w=2,g=1.02):
        for i,ch in enumerate(t):
            if ch=='の' or 1:bold(d,(x,y+i*s*g),ch,s,c,'mm',w)
    x,y,w,h=bg('colE',(204,92,124));d.rounded_rectangle([x+40,y+60,x+260,y+230],14,fill=(246,240,232));dbl(x+150,y+146,66,0,K);ring(x+150,y+320,54,(180,20,80),'E','');vt('都営大江戸線のりば',x+150,y+430,66,'white',2);text(d,(x+150,y+1050),'Toei Oedo Line',38,'white','mm');d.rectangle([x,y+1090,x+w,y+h],fill=(236,234,228))
    def esc(x,y,q,c):d.rounded_rectangle([x,y,x+q,y+q],10,fill=(246,244,240));d.line([x+q*.12,y+q*.8,x+q*.32,y+q*.8,x+q*.68,y+q*.36,x+q*.9,y+q*.36],fill=c,width=q//12);d.ellipse([x+q*.36,y+q*.14,x+q*.5,y+q*.28],fill=c);d.line([x+q*.43,y+q*.3,x+q*.43,y+q*.6],fill=c,width=q//11)
    def dest(x,y,w,h):
        d.rectangle([x,y,x+w,y+h],fill=(248,248,246))
        for i,(n_,c,a,t,e) in enumerate((('4',MG,'KO','京王 新線','初台・幡ヶ谷 方面'),('5',LG,'S','都営 新宿線','岩本町・本八幡 方面'))):
            q=y+h*(.27+.48*i);d.rounded_rectangle([x+30,q-34,x+92,q+34],10,fill=K);bold(d,(x+61,q),n_,56,'white','mm',2);ring(x+140,q,32,c,a,'');bold(d,(x+190,q-10),t,48,K,'lm',1);text(d,(x+194,q+36),e,24,K)
    for k,c,l,ang in(('pB',HP,'B',0),('bC',(24,70,170),'C',0)):
        x,y,w,h=bg(k,c);esc(x+40,y+30,120,K);bold(d,(x+205,y+110),l,84,'white','mm',3);dbl(x+410,y+90,72,ang,'white');bold(d,(x+40,y+190),'エスカレーター',46,'white','lm',2);text(d,(x+42,y+232),'Escalator',26,'white');d.rectangle([x,y+260,x+w,y+480],fill=(222,112,152) if k=='pB' else (204,92,124));ring(x+80,y+370,42,(180,20,80),'E','');bold(d,(x+146,y+330),'都営',38,'white','lm',1);bold(d,(x+146,y+384),'大江戸線のりば',48,'white','lm',2);text(d,(x+148,y+434),'Toei Oedo Line',26,'white');dest(x,y+480,w,240)
    for k,n_,t,c in(('l4','4','初台 幡ヶ谷 方面',(200,40,50)),('l5','5','新宿三丁目 方面',(90,140,30))):
        x,y,w,h=bg(k,(248,248,244));bold(d,(x+40,y+66),n_,84,K,'mm',3);text(d,(x+78,y+60),t,21,K);d.rectangle([x+64,y+150,x+82,y+h-40],fill=(20,70,70));d.rectangle([x+16,y+250,x+w-20,y+266],fill=c)
        for i in range(22):q=y+162+i*30;d.ellipse([x+66,q-6,x+80,q+6],fill='white');d.line([x+96,q,x+96+r.integers(50,110),q],fill=(70,70,76),width=8);d.line([x+30,q,x+50,q],fill=(120,120,126),width=6)
    x,y,w,h=bg('stick',(206,92,126));d.rectangle([x+20,y+24,x+260,y+h-24],fill=(244,240,236));dbl(x+140,y+100,64,180,K);bold(d,(x+140,y+196),'のりかえ',44,K,'mm',1);ring(x+350,y+125,60,(180,20,80),'E','');bold(d,(x+440,y+106),'都営大江戸線',112,'white','lm',3);text(d,(x+444,y+206),'Toei Oedo Line',44,'white')
    x,y,w,h=bg('up',(196,64,110));dbl(x+60,y+50,34,-90,'white');bold(d,(x+120,y+52),'上り',62,'white','lm',2);text(d,(x+270,y+56),'Up',44,'white')
    x,y,w,h=bg('ic',(222,84,136));d.rounded_rectangle([x+40,y+50,x+210,y+170],14,fill='white');bold(d,(x+125,y+112),'IC',84,K,'mm',4);bold(d,(x+240,y+112),'専用',78,K,'lm',2)
    x,y,w,h=bg('tk',(246,246,244));d.rounded_rectangle([x+20,y+26,x+190,y+124],12,outline=K,width=6);bold(d,(x+105,y+76),'IC',70,K,'mm',4);d.rounded_rectangle([x+210,y+26,x+386,y+124],12,fill=K);bold(d,(x+298,y+56),'きっぷ',46,'white','mm',1);text(d,(x+298,y+100),'Ticket',34,'white','mm')
    x,y,w,h=bg('noent',(246,244,240));d.ellipse([x+16,y+16,x+w-16,y+h-16],fill=(206,30,26));d.rectangle([x+42,y+84,x+w-42,y+116],fill='white')
    x,y,w,h=bg('stop',(20,20,22));d.ellipse([x+14,y+14,x+w-14,y+h-14],fill=(236,24,30));d.rectangle([x+40,y+80,x+w-40,y+110],fill='white')
    x,y,w,h=bg('go',(20,20,22));dbl(x+w/2,y+h/2,86,180,(60,250,120))
    x,y,w,h=bg('kaisatsu',(246,246,244));bold(d,(x+30,y+56),'京王新線口　改札',72,K,'lm',2);text(d,(x+36,y+110),'Keio Shinsen Gate',30,K)
    x,y,w,h=bg('station',(246,246,244));ring(x+70,y+95,46,LG,'S','01');ring(x+180,y+95,46,(204,40,100),'E','27');ring(x+290,y+95,46,MG,'KO','01');bold(d,(x+380,y+72),'新宿駅　京王新線口',52,K,'lm',2);text(d,(x+384,y+136),'Shinjuku Station',40,K)
    x,y,w,h=bg('map',(250,248,240));d.rectangle([x,y,x+w,y+70],fill=(170,40,90));bold(d,(x+w/2,y+36),'駅のご案内図',50,'white','mm',2)
    for i in range(26):a,b=x+40+r.integers(w-260),y+100+r.integers(h-220);d.rectangle([a,b,a+r.integers(60,200),b+r.integers(30,100)],fill=((236,206,160),(214,196,222),(200,220,196),(232,226,210))[i%4],outline=(150,140,130),width=3)
    for i in range(12):a,b=x+60+r.integers(w-150),y+110+r.integers(h-180);d.rectangle([a,b,a+34,b+34],fill=((30,90,180),(30,140,80),(200,40,60))[i%3])
    x,y,w,h=bg('note',(248,248,246));d.rectangle([x,y,x+w,y+84],fill=(30,60,140));bold(d,(x+w/2,y+44),'お知らせ',56,'white','mm',2);[d.line([x+30,y+126+i*30,x+150+r.integers(180),y+126+i*30],fill=(90,90,96),width=8) for i in range(11)]
    x,y,w,h=bg('info',(120,24,60));bold(d,(x+w/2,y+44),'ごあんない',50,'white','mm',2);d.rectangle([x+16,y+84,x+w-16,y+h-16],fill=(248,248,244));[d.line([x+30+(i%4)*84,y+112+(i//4)*26,x+90+(i%4)*84,y+112+(i//4)*26],fill=(100,100,106),width=9) for i in range(56)]
    x,y,w,h=bg('exitg',(20,150,90));d.rectangle([x+150,y+20,x+270,y+170],fill=(240,250,244));d.ellipse([x+196,y+36,x+222,y+62],fill=(10,100,60));d.line([x+208,y+66,x+200,y+110,x+176,y+150],fill=(10,100,60),width=14);d.line([x+200,y+108,x+232,y+146],fill=(10,100,60),width=14);d.line([x+176,y+82,x+240,y+92],fill=(10,100,60),width=12);dbl(x+345,y+95,48,0,'white')
    x,y,w,h=B('led');gx=np.linspace(0,1,w)[None,:,None];gy=np.linspace(0,1,h)[:,None,None];im.paste(Image.fromarray(np.clip(np.array([90,40,190])*(1-gx)+np.array([240,120,170])*gx+gy*30*np.ones((1,w,1)),0,255).astype('u1')),(x,y));bold(d,(x+w/2,y+76),'冬の星めぐり列車',84,'white','mm',2);text(d,(x+w/2,y+150),'十二月の土曜の夜に',40,'white','mm')
    for i in range(30):a,b=x+r.integers(w),y+r.integers(h);d.ellipse([a,b,a+7,b+7],fill=(255,240,200))
    x,y,w,h=bg('danger',(236,228,204));d.rectangle([x+28,y+36,x+w-28,y+110],fill=(24,20,20));d.ellipse([x+34,y+40,x+w-34,y+106],outline=(210,40,30),width=6);bold(d,(x+w/2,y+74),'危',40,(210,40,30),'mm',2);vt('かけ込み乗車は危険',x+w/2,y+150,38,K,1)
    for i,k in enumerate(('p0','p1','p2')):q=Image.new('RGB',(600,847));land(ImageDraw.Draw(q),q,(0,0,600,847),i);x,y,w,h=B(k);im.paste(q.resize((w,h),Image.LANCZOS),(x,y))
    x,y,w,h=bg('p3',(250,220,70));bold(d,(x+w/2,y+90),'古本市',66,(170,30,30),'mm',2);text(d,(x+w/2,y+170),'駅の広場で',36,K,'mm')
    x,y,w,h=bg('plat',(248,248,246));bold(d,(x+90,y+100),'4',130,K,'mm',4);ring(x+230,y+100,56,MG,'KO','');bold(d,(x+310,y+74),'京王新線',74,K,'lm',2);text(d,(x+314,y+146),'初台・笹塚・橋本 方面',44,K);d.line([x+770,y+14,x+770,y+h-14],fill=(160,160,160),width=4);bold(d,(x+840,y+100),'5',130,K,'mm',4);ring(x+980,y+100,56,LG,'S','');bold(d,(x+1060,y+74),'都営新宿線',74,K,'lm',2);text(d,(x+1064,y+146),'神保町・本八幡 方面',44,K)
    x,y,w,h=bg('fire',(190,24,30));bold(d,(x+w/2,y+h/2),'消火器',46,'white','mm',2)
    x,y,w,h=bg('staff',(248,248,246));bold(d,(x+w/2,y+70),'改札係員',76,K,'mm',2);text(d,(x+w/2,y+142),'Station Staff',46,K,'mm')
    x,y,w,h=bg('up2',(246,238,120));bold(d,(x+w/2,y+100),'昇り専用',84,(170,30,60),'mm',3);text(d,(x+w/2,y+190),'エスカレーター',46,K,'mm')
    x,y,w,h=bg('wc',(248,248,246));bold(d,(x+40,y+70),'お手洗い',76,K,'lm',2);text(d,(x+44,y+136),'Toilets',46,K)
    from tex import O;im.save(O+'zn_atlas.png')
if __name__=='__main__':
    tiles('zn_tile',(208,208,204),10,.40,2000,2.2,.45);tiles('zn_tile4',(190,184,166),10,.40,2000,2.6,1.35);tiles('zn_tile1',(222,221,214),16,.40,2048,2.,.4,checker,3);tiles('zn_tmpf',(206,198,194),12,.30,2040,2.,.9)
    vbrick('zn_brick');vbrick('zn_brickp',2048,1.8,1.8,False);slats('zn_slat');slats('zn_slat1',base=(184,181,168));ribs('zn_rib',2,(134,128,111));track();dirt();obrick();relief();plate();atlas();print('그림 완료')
