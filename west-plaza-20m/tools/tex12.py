"""동쪽 콘코스의 그림: 살구색 쪽매 바닥, atlas12.png. 광고, 가게, 상품은 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise
W12,H12=4096,2048
P12=lambda x,y,w,h:(x/W12,y/H12,(x+w)/W12,(y+h)/H12)
A12=dict(tic=P12(0,0,1500,220),info=P12(1510,0,1700,220),plan=P12(3220,0,860,520),dirn=P12(0,230,3200,200),kb=P12(0,230,1080,200),ml=P12(1080,230,1240,200),tk=P12(2300,230,900,200),exit=P12(430,1560,110,95),jrce=P12(0,440,2400,200),marus=P12(2410,440,790,200),wel=P12(0,650,420,1000),elev=P12(430,650,460,900),
 win0=P12(900,650,1600,760),win1=P12(2510,650,1570,760),rack=P12(900,1420,900,520),route=P12(1810,1420,2280,300),mach2=P12(1810,1730,1000,300),scr=P12(2820,1730,560,310),kio=P12(3390,1730,690,310),hours=P12(0,1660,890,280),disp=P12(3220,530,400,110),men=P12(3630,530,450,110))
Y,G,OR,BL,RD=(250,190,20),(20,150,72),(240,100,30),(40,80,200),(220,40,40);K=(28,28,30)
def person(d,x,y,h,c1,c2,skin,head=True):
    """쇼윈도의 마네킹"""
    w=h*.135;d.rounded_rectangle([x-w,y-h*.80,x+w,y-h*.40],w*.5,fill=c1);d.polygon([(x-w,y-h*.46),(x+w,y-h*.46),(x+w*1.25,y-h*.16),(x-w*1.25,y-h*.16)],fill=c2)
    for s in(-1,1):d.rectangle([x+s*w*.5-w*.22,y-h*.17,x+s*w*.5+w*.22,y],fill=skin);d.line([(x+s*w,y-h*.76),(x+s*w*1.5,y-h*.42)],fill=c1,width=int(w*.45))
    d.rectangle([x-w*.2,y-h*.86,x+w*.2,y-h*.79],fill=skin);d.ellipse([x-w*.55,y-h,x+w*.55,y-h*.84],fill=skin)
def atlas():
    im=Image.new('RGB',(W12,H12),(238,238,234));d=ImageDraw.Draw(im);r=np.random.default_rng(12)
    def bg(k,c=(250,250,248)):x,y,w,h=[round(q) for q in(A12[k][0]*W12,A12[k][1]*H12,(A12[k][2]-A12[k][0])*W12,(A12[k][3]-A12[k][1])*H12)];d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    x,y,w,h=bg('tic');d.rounded_rectangle([x+40,y+40,x+180,y+180],20,fill=G);d.rectangle([x+75,y+85,x+145,y+135],fill='white');bold(d,(x+220,y+110),'きっぷうりば',130,K,'lm',3);bold(d,(x+1060,y+80),'Ticket Office',52,K,'lm',1);text(d,(x+1060,y+150),'指定席・定期券',44,K)
    x,y,w,h=bg('info',(74,80,88));d.ellipse([x+50,y+40,x+190,y+180],fill='white');bold(d,(x+120,y+112),'i',120,(74,80,88),'mm',3);bold(d,(x+240,y+112),'Information',120,'white','lm',2);bold(d,(x+1010,y+112),'駅のご案内',100,'white','lm',2)
    x,y,w,h=bg('plan',(232,236,238));d.rectangle([x,y,x+w,y+60],fill=(74,80,88));bold(d,(x+20,y+30),'構内図・周辺図',40,'white','lm',1)
    for i in range(90):a,b=x+r.integers(10,w-110),y+r.integers(70,h-60);d.rectangle([a,b,a+r.integers(20,100),b+r.integers(12,50)],fill=((250,214,140),(206,222,236),(214,232,208),(240,240,244),(236,200,196))[i%5])
    for i in range(6):a=x+r.integers(0,w);d.line([(a,y+62),(a+r.integers(-200,200),y+h)],fill='white',width=9)
    x,y,w,h=bg('dirn');arrow(d,x+110,y+100,76,-90,K);d.rectangle([x+240,y,x+1040,y+h],fill=Y);bold(d,(x+270,y+80),'歌舞伎町方面',110,K,'lm',3);text(d,(x+274,y+165),'for Kabukicho',48,K);d.ellipse([x+1100,y+30,x+1180,y+110],outline=RD,width=18);bold(d,(x+1210,y+74),'丸ノ内線',84,K,'lm',2);text(d,(x+1214,y+155),'Marunouchi Line',44,K);bold(d,(x+1750,y+74),'バスのりば',84,K,'lm',2);text(d,(x+1754,y+155),'Bus',44,K);bold(d,(x+2350,y+74),'きっぷうりば',84,K,'lm',2);text(d,(x+2354,y+155),'Ticket Office',44,K);arrow(d,x+3090,y+100,70,0,K)
    x,y,w,h=bg('jrce');arrow(d,x+110,y+100,76,-90,K);d.rectangle([x+230,y+8,x+1150,y+h-8],fill=G);bold(d,(x+270,y+80),'中央東口',120,'white','lm',3);text(d,(x+274,y+168),'Central East Entrance',46,'white');bold(d,(x+780,y+70),'改札',70,'white','lm',2);d.ellipse([x+1230,y+30,x+1310,y+110],outline=RD,width=18);bold(d,(x+1340,y+74),'丸ノ内線',84,K,'lm',2);text(d,(x+1344,y+155),'Marunouchi Line',44,K);d.ellipse([x+1800,y+30,x+1880,y+110],outline=(200,40,120),width=18);bold(d,(x+1910,y+74),'大江戸線',80,K,'lm',2);arrow(d,x+2310,y+130,56,0,K)
    x,y,w,h=bg('marus');d.ellipse([x+30,y+40,x+150,y+160],outline=RD,width=26);bold(d,(x+190,y+80),'丸ノ内線',100,K,'lm',2);text(d,(x+194,y+160),'Marunouchi Line',44,K);arrow(d,x+710,y+100,60,0,K)
    x,y,w,h=bg('wel',(228,52,110));bold(d,(x+30,y+90),'ようこそ',92,'white','lm',3);bold(d,(x+30,y+200),'Welcome',80,'white','lm',2);[text(d,(x+34,y+290+i*60),t,44,'white') for i,t in enumerate(('B1 地下の街へ','B1 Shops & Food'))]
    for i in range(10):a,b=x+30+(i%4)*94,y+420+(i//4)*94;d.rounded_rectangle([a,b,a+78,b+78],12,outline='white',width=5);d.ellipse([a+22,b+22,a+56,b+56],fill='white')
    d.rectangle([x,y+720,x+w,y+h],fill=(48,46,66));bold(d,(x+30,y+790),'免税のご案内',52,'white','lm',2);[d.rectangle([x+30,y+850+i*34,x+350-i*30,y+858+i*34],fill=(200,200,214)) for i in range(4)]
    x,y,w,h=bg('elev',(148,150,150));d.line([(x+w/2,y),(x+w/2,y+h)],fill=(96,98,98),width=6);d.ellipse([x+70,y+260,x+390,y+580],fill=(226,226,224));bold(d,(x+w/2,y+424),'B1',150,(120,122,122),'mm',4);bold(d,(x+w/2,y+660),'South',72,(230,230,228),'mm',2);d.rectangle([x+20,y+20,x+w-20,y+110],outline=(180,182,182),width=4)
    for k,cs in(('win0',((58,48,44),(150,120,90),(92,90,110),(70,96,84),(170,150,128))),('win1',((40,40,46),(190,170,150),(120,60,56),(90,100,130),(60,60,60)))):
        x,y,w,h=bg(k,(62,66,54));L=Image.new('RGB',(w,h),(62,66,54));e=ImageDraw.Draw(L)
        for i in range(60):a=r.integers(0,w);e.line([(a,0),(a+r.integers(-60,60),r.integers(120,420))],fill=((120,104,70),(150,136,96),(92,98,70))[i%3],width=3)
        e.rectangle([0,h-90,w,h],fill=(118,40,44))
        for i in range(7):person(e,120+i*(w-200)/6,h-70,500+(i*37)%60,cs[i%5],cs[(i+2)%5],(222,206,190) if i%3 else (236,234,228))
        for i in range(5):a=200+i*(w-300)/4;e.rectangle([a,h-250,a+70,h-160],fill=(244,240,230))
        bold(e,(w-330,h-45),'冬の装い',50,(240,220,210),'lm',2);im.paste(L,(x,y))
    x,y,w,h=bg('rack',(236,234,230))
    for j in range(4):
        for i in range(9):
            a,b=x+12+i*98,y+10+j*128;c=((240,150,170),(90,170,220),(250,200,80),(120,190,120),(230,110,70),(170,140,210),(70,120,170))[(i*3+j*5)%7];d.rectangle([a,b,a+86,b+112],fill=c);d.rectangle([a+6,b+6,a+80,b+30],fill='white');d.ellipse([a+20,b+44,a+66,b+90],fill=((250,250,240),(60,90,60),(250,230,180))[(i+j)%3])
    x,y,w,h=bg('route',(250,250,250))
    for i in range(14):
        c=((20,150,72),RD,BL,OR,(150,90,170),(0,160,200),(150,190,40))[i%7];q=[(x+20+j*w/9,y+40+(i*37+j*61*(1 if i%2 else -1))%(h-70)) for j in range(10)];d.line(q,fill=c,width=6,joint='curve');[d.rectangle([a-7,b-7,a+7,b+7],fill='white',outline=K,width=2) for a,b in q]
    x,y,w,h=bg('mach2',(226,228,228))
    for i in range(5):a=x+10+i*198;d.rectangle([a,y+8,a+186,y+70],fill=((232,90,150),(250,210,40),G,G,(120,120,124))[i]);d.rectangle([a+16,y+88,a+120,y+180],fill=(30,40,60));d.rectangle([a+24,y+96,a+112,y+172],fill=(120,190,220));d.rectangle([a+130,y+90,a+176,y+190],fill=(60,64,70));d.rectangle([a+16,y+206,a+176,y+280],fill=(196,198,200));d.rectangle([a+40,y+226,a+150,y+242],fill=K)
    x,y,w,h=bg('scr',(20,24,34));d.rectangle([x+14,y+14,x+w//2-7,y+h-14],fill=(236,240,248));d.rectangle([x+w//2+7,y+14,x+w-14,y+h-14],fill=(236,240,248));d.polygon([(x+320,y+240),(x+430,y+90),(x+530,y+240)],fill=(90,130,190));bold(d,(x+150,y+150),'お知らせ',46,(40,60,110),'mm',2)
    x,y,w,h=bg('kio',(224,226,214));[d.line([(x,y+i*22),(x+w,y+i*22)],fill=(188,190,180),width=4) for i in range(12)];d.rectangle([x,y+230,x+w,y+h],fill=(250,250,246));bold(d,(x+20,y+270),'焼き菓子とお茶',48,(180,60,40),'lm',2);bold(d,(x+420,y+270),'本日は終了',40,K,'lm',1)
    x,y,w,h=bg('hours',(240,246,242));bold(d,(x+30,y+80),'6:00-22:00',110,(30,60,50),'lm',3);text(d,(x+34,y+190),'きっぷうりば営業時間',58,(30,60,50))
    x,y,w,h=bg('disp',(230,40,40));bold(d,(x+w/2,y+h/2),'火気厳禁',60,'white','mm',2)
    x,y,w,h=bg('men');bold(d,(x+20,y+h/2),'終日禁煙',70,K,'lm',2);d.ellipse([x+340,y+12,x+426,y+98],outline=RD,width=12);d.line([(x+354,y+26),(x+412,y+84)],fill=RD,width=12)
    x,y,w,h=bg('exit',(20,150,80));d.ellipse([x+52,y+10,x+68,y+26],fill='white');d.line([(x+56,y+30),(x+48,y+54)],fill='white',width=13);d.line([(x+48,y+54),(x+66,y+64),(x+62,y+84)],fill='white',width=9);d.line([(x+48,y+54),(x+36,y+70),(x+20,y+74)],fill='white',width=9);d.line([(x+40,y+44),(x+44,y+32),(x+58,y+34),(x+74,y+46)],fill='white',width=7);d.rectangle([x+86,y+12,x+100,y+84],fill='white')
    im.save(O+'atlas12.png')
def par(n=2048):
    """살구색 돌 쪽매: 0.9 x 0.3m 판 석 장씩 방향을 바꿔 깐 무늬, 한 장 3.6m"""
    r=np.random.default_rng(5);a=np.zeros((n,n,3));g=np.array([196,172,140.]);t=n//4;s=t//3;m=np.ones((n,n))
    for i in range(4):
        for j in range(4):
            for k in range(3):
                c=g+r.normal(0,5)+np.array([0,r.normal(0,2),r.normal(0,4)])
                if (i+j)%2:Y0,Y1,X0,X1=i*t+k*s,i*t+(k+1)*s if k<2 else (i+1)*t,j*t,(j+1)*t
                else:Y0,Y1,X0,X1=i*t,(i+1)*t,j*t+k*s,j*t+(k+1)*s if k<2 else (j+1)*t
                a[Y0:Y1,X0:X1]=c;m[Y0:Y0+3,X0:X1]=.55;m[Y0:Y1,X0:X0+3]=.55
    a=a*m[...,None]+(noise(n,1.4)*5+noise(n,50)*4)[...,None];save('j12par',a);save('j12par_n',np.zeros((n,n,3))+[128,128,255.])
if __name__=='__main__':atlas();par()
