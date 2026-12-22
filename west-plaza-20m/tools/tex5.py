"""게이오 쪽 그림: 바닥·천장·골판 벽과 atlas5.png. 가게 이름과 광고는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W5,H5=4096,2048
P5=lambda x,y,w,h:(x/W5,y/H5,(x+w)/W5,(y+h)/H5)
A5=dict(gateL=P5(0,0,2000,220),gateR=P5(2010,0,2080,220),fare=P5(0,230,3000,230),n3=P5(3010,230,420,300),n12=P5(3440,230,640,300),led=P5(0,470,1200,90),curry=P5(0,570,1400,200),red1=P5(1410,570,1300,130),red2=P5(1410,710,1300,130),tour=P5(2720,570,1360,130),kiosk=P5(2720,710,1360,130),
 info=P5(0,850,900,760),menu=P5(910,850,520,760),big=P5(1440,850,1100,560),up=P5(2550,850,1500,170),wifi=P5(2550,1030,360,560),toilet=P5(2920,1030,1100,230),clock=P5(2920,1270,300,300),ind=P5(3230,1270,860,130),yel=P5(1440,1420,1100,190),yel2=P5(3250,1620,840,146),
 s0=P5(0,1620,300,420),s1=P5(310,1620,300,420),s2=P5(620,1620,300,420),s3=P5(930,1620,300,420),wall=P5(1240,1620,2000,300),stop=P5(3230,1410,860,200))
RED=(176,14,36)
def kfloor(n=2048,C=8):
    """0.45m 정사각 푸른 회색 화강석 판(크기는 사진 각도로 계산). 한 장 3.6m"""
    rg=np.random.default_rng(9);t=np.kron(rg.normal(0,2.4,(C,C)),np.ones((n//C,n//C)));a=np.array([168,174,180.])[None,None]+(t+noise(n,.9)*8+noise(n,2.)*5+noise(n,60)*2.5)[...,None]
    a[noise(n,1.3)>1.9]-=26;m=np.zeros((n,n),'f4');k=np.arange(0,n,n//C)
    for q in range(5):m[(k+q)%n]=1;m[:,(k+q)%n]=1
    m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.75)+np.array([74,76,80])*m[...,None]*.75;save('kfloor',a);nrm('kfloor_n',-m+noise(n,60)*.4,1.)
def kceil(n=1024):
    """옅은 회색 금속판. 세로 1.2m마다 가로 줄눈(사진 각도로 계산). 한 장 2.4m"""
    a=np.array([226,228,228.])[None,None]+(noise(n,70)*2+noise(n,1)*.8)[...,None]
    for k in(0,n//2):a[k:k+4]=(96,98,100)
    save('kceil',a)
def ribs(n=512):
    """크림색 골판 벽: 가로 골 간격 0.1m. 한 장 0.8m"""
    y=np.arange(n)/n*8;s=.5+.5*np.cos(y*2*np.pi);save('ribs',(np.array([238,226,186.])*(.72+.28*s[:,None]))[:,None]*np.ones((1,n,1))+(noise(n,20)*1.5)[...,None])
def atlas():
    im=Image.new('RGB',(W5,H5),(238,238,234));d=ImageDraw.Draw(im);K=(24,24,26);Y=(252,212,20)
    B=lambda k:[round(q) for q in(A5[k][0]*W5,A5[k][1]*H5,(A5[k][2]-A5[k][0])*W5,(A5[k][3]-A5[k][1])*H5)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    x,y,w,h=bg('gateL',RED)
    for i,(a,b) in enumerate((('JR線','JR Lines'),('小田急線','Odakyu Line'),('丸ノ内線','Marunouchi Line'))):bold(d,(x+90+i*400,y+90),a,62,'white','lm',2);text(d,(x+92+i*400,y+155),b,34,'white')
    d.rectangle([x+1340,y+50,x+1460,y+170],outline='white',width=6);d.ellipse([x+1374,y+92,x+1424,y+142],outline='white',width=7);bold(d,(x+1490,y+90),'スロープ',58,'white','lm',2);text(d,(x+1492,y+155),'Ramp',34,'white')
    x,y,w,h=bg('gateR',RED);arrow(d,x+100,y+110,56,180,'white');bold(d,(x+200,y+76),'都庁方面・バスのりば',50,'white','lm',2);text(d,(x+202,y+146),'Metropolitan Gov. / Bus Terminal',32,'white');d.rectangle([x+840,y+46,x+1050,y+174],fill=Y);bold(d,(x+945,y+92),'出口',74,K,'mm',3);text(d,(x+945,y+150),'Exit',30,K,'mm');bold(d,(x+1090,y+92),'（京王西口）',70,'white','lm',3);text(d,(x+1120,y+156),'Keio West Exit',34,'white');arrow(d,x+1680,y+110,56,-90,'white');bold(d,(x+1780,y+90),'地下広場',56,'white','lm',2)
    x,y,w,h=bg('fare',(250,250,250));r=np.random.default_rng(14);d.rectangle([x,y,x+w,y+34],fill=(200,20,60));bold(d,(x+20,y+18),'京王線 運賃表  Fare Map',24,'white','lm',1)
    for yy,x0,x1 in((130,60,2900),(80,1200,1800),(190,1500,2500)):
        d.line([x+x0,y+yy,x+x1,y+yy],fill=(214,0,110),width=7)
        for q in range(x0,x1,34):d.rectangle([x+q-8,y+yy-13,x+q+8,y+yy+13],fill='white',outline=(90,60,70));text(d,(x+q-10,y+yy+24),str(140+10*int(r.integers(40))),13,K)
    for k,t in(('n3','3'),('n12','1･2')):x,y,w,h=bg(k,(232,233,232));bold(d,(x+w/2,y+h/2),t,250,(28,28,30),'mm',2)
    x,y,w,h=bg('led',(22,20,20))
    for i in range(6):
        c=(226,120,30) if i%2 else (60,200,90);bold(d,(x+30+i*200,y+46),('急行','特急','各停','特急','区急','快速')[i],40,c,'lm',1);text(d,(x+120+i*200,y+46),f'{5+i//3}:{(7+i*9)%60:02d}',30,(240,160,60))
    x,y,w,h=bg('curry',(44,46,54));d.ellipse([x+50,y+30,x+190,y+170],fill=(246,190,30));bold(d,(x+120,y+100),'辛',84,(44,46,54),'mm',3);bold(d,(x+230,y+92),'カレーのまるたけ',110,'white','lm',3);text(d,(x+236,y+166),'MARUTAKE CURRY STAND',38,'white')
    for k,c,t,e in(('red1',(170,24,30),'花とみどり つゆくさ','TSUYUKUSA FLOWERS'),('red2',(170,24,30),'新宿名店街','SHINJUKU MEITENGAI'),('tour',(24,50,150),'旅の窓口 こみち','KOMICHI TRAVEL'),('kiosk',(196,20,36),'駅売店 つきみそう','TSUKIMISOU STATION SHOP')):x,y,w,h=bg(k,c);bold(d,(x+50,y+66),t,76,'white','lm',2);text(d,(x+w-40,y+70),e,34,'white','rm')
    x,y,w,h=bg('info',(214,216,212));d.ellipse([x+70,y+70,x+410,y+410],outline=K,width=16);bold(d,(x+240,y+240),'?',290,K,'mm',8);d.rounded_rectangle([x+500,y+80,x+830,y+400],24,outline=K,width=14);d.rectangle([x+540,y+130,x+640,y+350],outline=K,width=10);d.ellipse([x+710,y+120,x+770,y+180],fill=K);d.polygon([(x+690,y+350),(x+700,y+200),(x+790,y+200),(x+800,y+350)],fill=K);bold(d,(x+240,y+500),'案内所',100,K,'mm',3);bold(d,(x+665,y+500),'精算所',100,K,'mm',3);text(d,(x+240,y+600),'Information',52,K,'mm');text(d,(x+665,y+600),'Fare Adjustment',44,K,'mm')
    x,y,w,h=bg('menu',(246,246,242));d.rectangle([x+20,y+20,x+w-20,y+h-20],outline=(60,60,64),width=12);bold(d,(x+w/2,y+70),'お品書き',44,K,'mm',1)
    for i in range(12):
        cx,cy=x+100+(i%3)*160,y+160+(i//3)*150;d.ellipse([cx-58,cy-34,cx+58,cy+40],fill=(236,236,232),outline=(180,180,176),width=3);d.pieslice([cx-48,cy-26,cx+48,cy+32],20,220,fill=(120,58,24));d.pieslice([cx-48,cy-26,cx+48,cy+32],220,380,fill=(250,246,232));text(d,(cx,cy+60),f'{450+i*30}円',26,(150,30,30),'mm')
    x,y,w,h=bg('big',(250,250,250));land(d,im,(x+20,y+20,620,h-40),0);d.rectangle([x+660,y+20,x+w-20,y+h-20],fill=(206,24,70));bold(d,(x+870,y+180),'沿線さんぽ',66,'white','mm',3);bold(d,(x+870,y+290),'秋の山へ',72,'white','mm',3);text(d,(x+870,y+390),'ハイキング案内 配布中',34,'white','mm')
    x,y,w,h=bg('up',(236,238,236));arrow(d,x+90,y+85,54,-60,K);bold(d,(x+190,y+62),'地上出口・京王百貨店方面',66,K,'lm',2);text(d,(x+194,y+132),'Ground Level / Department Store',38,K)
    x,y,w,h=bg('wifi',(244,244,244));d.rounded_rectangle([x+8,y+8,x+w-8,y+h-8],30,outline=(70,80,120),width=8)
    for r_ in(130,90,50):d.arc([x+180-r_,y+180-r_,x+180+r_,y+180+r_],215,325,fill=RED,width=22)
    d.ellipse([x+164,y+176,x+196,y+208],fill=RED)
    for i,t in enumerate(('STATION','FREE','Wi-Fi')):bold(d,(x+180,y+300+i*80),t,62,(50,60,100),'mm',2)
    x,y,w,h=bg('toilet',(246,246,246));d.rectangle([x+20,y+24,x+80,y+110],fill=(200,50,70));d.rectangle([x+90,y+24,x+150,y+110],fill=(40,120,200));bold(d,(x+180,y+70),'お手洗  Toilets',74,K,'lm',2);bold(d,(x+30,y+175),'3番線ホームにあります',62,(170,30,40),'lm',2);arrow(d,x+w-110,y+110,70,0,K)
    x,y,w,h=bg('clock',(250,250,246));c=np.array([x+150,y+150])
    for i in range(12):a=i*np.pi/6;p=c+np.array([np.sin(a),-np.cos(a)])*120;d.ellipse([*(p-7),*(p+7)],fill=K)
    for a,L,wd in((.55,70,14),(3.3,105,9)):p=c+np.array([np.sin(a),-np.cos(a)])*L;d.line([*c,*p],fill=K,width=wd)
    x,y,w,h=bg('ind',(54,56,60));d.rectangle([x+230,y+14,x+630,y+116],fill=(16,16,18));d.ellipse([x+390,y+25,x+470,y+105],fill=(60,210,110));bold(d,(x+430,y+65),'↑',60,(16,16,18),'mm',4);text(d,(x+110,y+64),'IC専用',44,'white','mm');text(d,(x+740,y+64),'入出場',44,'white','mm')
    x,y,w,h=bg('yel',(22,22,24));arrow(d,x+90,y+95,56,180,Y);bold(d,(x+190,y+64),'西新宿・都庁方面',62,Y,'lm',2);text(d,(x+194,y+140),'Nishi-Shinjuku',44,Y)
    x,y,w,h=bg('yel2',(22,22,24));arrow(d,x+70,y+74,44,-90,Y);bold(d,(x+140,y+50),'JR線・小田急線・丸ノ内線',46,Y,'lm',1);text(d,(x+144,y+110),'JR / Odakyu / Marunouchi',34,Y)
    def pic(box,k,W,top=0):                                  # 큰 종이에 그려 줄임(제목이 칸을 넘지 않게). top이 있으면 제목 없는 윗부분만
        x,y,w,h=box;H=round(W*h/w);t=Image.new('RGB',(W,H+top));land(ImageDraw.Draw(t),t,(0,0,W,H+top),k);im.paste(t.crop((0,0,W,H)).resize((w,h),Image.LANCZOS),(x,y))
    for k in range(4):bg(f's{k}',(120,120,120));pic(B(f's{k}'),k,600)
    x,y,w,h=bg('wall',(120,176,90));pic((x,y,w,h),0,w,200);bold(d,(x+120,y+110),'高尾山・多摩の自然',120,'white','lm',4)
    x,y,w,h=bg('stop',(246,246,246));d.rectangle([x,y+h-16,x+w,y+h],fill=(200,30,40));d.ellipse([x+30,y+40,x+150,y+160],fill=(200,30,40));d.rectangle([x+50,y+90,x+130,y+110],fill='white');bold(d,(x+190,y+80),'降車専用ホーム',72,(180,30,40),'lm',2);text(d,(x+192,y+150),'Arrivals only',42,K)
    im.save(O+'atlas5.png')
if __name__=='__main__':kfloor();kceil();ribs();atlas()
