"""메트로 쪽 그림: 10cm 타일 바닥, 줄눈 천장, 흰 판 벽과 atlas6.png. 가게 이름과 광고는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W6,H6=4096,2048
P6=lambda x,y,w,h:(x/W6,y/H6,(x+w)/W6,(y+h)/H6)
A6=dict(gate=P6(0,0,4096,225),navy=P6(0,232,1900,200),tix=P6(1908,232,1400,200),navy2=P6(3316,232,780,200),yA=P6(0,440,1500,170),yB=P6(1508,440,1500,170),east=P6(3016,440,540,170),purp=P6(3564,440,530,170),
 board=P6(0,618,2200,960),fare=P6(2208,618,1888,330),s0=P6(2208,956,940,150),s1=P6(3156,956,940,150),s2=P6(2208,1114,940,150),s3=P6(3156,1114,940,150),s4=P6(2208,1272,940,150),s5=P6(3156,1272,940,150),
 band=P6(2208,1430,940,120),mural=P6(3156,1430,940,610),b14=P6(2208,1558,230,484),eat=P6(2446,1558,340,484),lost=P6(2794,1558,354,484),p0=P6(0,1586,330,456),p1=P6(338,1586,330,456),p2=P6(676,1586,330,456),p3=P6(1014,1586,330,456),wide=P6(1352,1586,848,456))
def mfloor(n=2048,C=16):
    """0.1m 정사각 크림색 타일과 검은 줄눈(크기는 점자블록 30cm와 견주어 계산). 한 장 1.6m"""
    r=np.random.default_rng(21);k=n//C;t=r.normal(0,5,(C,C));t[r.random((C,C))<.14]-=12;t=np.kron(t,np.ones((k,k)));a=np.array([206,203,192.])[None,None]+(t+noise(n,1)*5+noise(n,30)*3)[...,None]
    m=np.zeros((n,n),'f4');i=np.arange(0,n,k)
    for q in range(-4,4):m[(i+q)%n]=1;m[:,(i+q)%n]=1
    m=G(m,1.,mode='wrap');save('mfloor',a*(1-m[...,None])+np.array([64,60,54])*m[...,None]);nrm('mfloor_n',-m*1.5+noise(n,40)*.4,1.)
def mceil(name,N,g,n=1024):
    """크림색 금속 띠와 어두운 홈. 띠가 세로로 뻗는다. 한 장에 띠 N개"""
    a=np.array([226,221,203.])[None,None]+(noise(n,80)*2)[...,None]+np.zeros((n,n,1));k=n/N
    for i in range(N):
        x=int(i*k);a[:,x:x+g]=(92,84,66);a[:,(x+g)%n]=(238,234,220)
    save(name,a)
def mwall(n=1024):
    """흰 광택 판. 세로 줄눈 1.3m, 가로 줄눈 0.87m(사진 각도로 계산). 한 장 2.6 x 1.74m"""
    a=np.array([232,232,226.])[None,None]+(noise(n,90)*1.6)[...,None]+np.zeros((n,n,1))
    for q in(0,n//2):
        a[q:q+4]=(120,120,114);a[:,q:q+3]=(120,120,114)
    save('mwall',a)
def atlas():
    im=Image.new('RGB',(W6,H6),(236,236,230));d=ImageDraw.Draw(im);K=(24,24,26);Y=(247,226,60);N=(38,44,92);S=(120,196,232)
    B=lambda k:[round(q) for q in(A6[k][0]*W6,A6[k][1]*H6,(A6[k][2]-A6[k][0])*W6,(A6[k][3]-A6[k][1])*H6)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def sym(x,y,r,c,t):d.rounded_rectangle([x-r-8,y-r-8,x+r+8,y+r+8],18,fill='white');d.ellipse([x-r,y-r,x+r,y+r],outline=c,width=int(r*.3));bold(d,(x,y+2),t,int(r*.95),K,'mm',2)
    x,y,w,h=bg('gate',Y);bold(d,(x+90,y+92),'西改札',104,K,'lm',3);text(d,(x+442,y+92),'West Gate',72,K);arrow(d,x+1520,y+110,64,-90,K);bold(d,(x+1640,y+84),'JR線・小田急線・京王線',78,K,'lm',2);text(d,(x+1644,y+162),'JR / Odakyu / Keio Lines',42,K);arrow(d,x+2920,y+110,64,-90,K);bold(d,(x+3040,y+84),'出口 A10･A11',78,K,'lm',2);text(d,(x+3044,y+162),'Exits A10 - A11',42,K)
    x,y,w,h=bg('navy',N);arrow(d,x+110,y+100,64,-90,'white');sym(x+290,y+100,66,(226,40,40),'M');bold(d,(x+400,y+76),'丸ノ内線',84,'white','lm',2);text(d,(x+404,y+152),'Marunouchi Line',46,'white');sym(x+1090,y+100,66,(214,0,120),'E');bold(d,(x+1200,y+76),'都営大江戸線',84,'white','lm',2);text(d,(x+1204,y+152),'Oedo Line',46,'white')
    x,y,w,h=bg('tix',(206,232,244));arrow(d,x+90,y+100,58,-90,N);d.rectangle([x+180,y+26,x+330,y+174],fill=(20,120,190));bold(d,(x+255,y+100),'¥',110,'white','mm',4);bold(d,(x+370,y+72),'地下鉄 きっぷうりば',80,K,'lm',2);text(d,(x+374,y+150),'Subway Tickets',46,K)
    x,y,w,h=bg('navy2',N);arrow(d,x+80,y+100,54,180,'white');sym(x+220,y+100,58,(214,0,120),'E');bold(d,(x+310,y+76),'都営大江戸線',64,'white','lm',2);text(d,(x+314,y+146),'Oedo Line',40,'white')
    x,y,w,h=bg('yA',Y);arrow(d,x+90,y+85,56,-90,K);text(d,(x+180,y+58),'出口',42,K);text(d,(x+180,y+112),'Exit',32,K);bold(d,(x+290,y+86),'A11･A12',98,K,'lm',3);bold(d,(x+840,y+60),'JR線・小田急線・京王線',52,K,'lm',1);text(d,(x+842,y+122),'JR / Odakyu / Keio',36,K)
    x,y,w,h=bg('yB',Y);bold(d,(x+50,y+60),'地下食堂街',72,K,'lm',2);text(d,(x+54,y+130),'Restaurant Arcade',38,K);arrow(d,x+610,y+85,54,-45,K);text(d,(x+740,y+58),'出口',42,K);text(d,(x+740,y+112),'Exit',32,K);bold(d,(x+850,y+86),'B14･B15',98,K,'lm',3);arrow(d,x+1400,y+85,54,0,K)
    x,y,w,h=bg('east',Y);bold(d,(x+40,y+60),'東口方面',66,K,'lm',2);text(d,(x+42,y+126),'for East Side',36,K);arrow(d,x+450,y+85,52,0,K)
    x,y,w,h=bg('purp',(78,58,176));bold(d,(x+30,y+60),'百貨店 地下食品',56,'white','lm',2);text(d,(x+32,y+122),'Department Store Food Hall',30,'white');arrow(d,x+480,y+110,34,-45,'white')
    x,y,w,h=bg('board',(246,246,244));R_=(190,28,44);d.rectangle([x,y,x+w,y+110],fill=R_);bold(d,(x+40,y+56),'Welcome!',54,'white','lm',2);bold(d,(x+720,y+56),'Subway Tourist Information Board',62,'white','lm',2);d.rectangle([x,y+780,x+w,y+h],fill=R_);bold(d,(x+50,y+840),'Subway Tourist Information Board',62,'white','lm',2);r=np.random.default_rng(5)
    for i in range(40):p,q=x+1500+r.integers(680),y+790+r.integers(160);[d.ellipse([p+12*np.cos(a)-8,q+12*np.sin(a)-8,p+12*np.cos(a)+8,q+12*np.sin(a)+8],fill=(240,196,204)) for a in np.arange(5)*1.257]
    for i in range(2):
        for j in range(3):
            p,q=x+60+i*330,y+150+j*205;d.rectangle([p,q,p+300,q+34],fill=(40,90,170));text(d,(p+12,q+17),('How to use','Fares','Day pass','Transfer','Wi-Fi','Lost items')[i*3+j],24,'white')
            for l in range(6):d.line([p,q+56+l*20,p+120+r.integers(180),q+56+l*20],fill=(120,120,126),width=5)
    for j in range(17):d.rectangle([x+760,y+160+j*34,x+1330,y+186+j*34],fill=(248,214,170) if j%3 else (236,238,240));d.line([x+790,y+173+j*34,x+1000+r.integers(300),y+173+j*34],fill=(150,80,60),width=6)
    def net(x0,y0,w,h,n,rg):
        cs=[(226,40,40),(150,150,156),(0,150,210),(0,160,90),(230,150,20),(130,110,190),(0,180,170),(190,150,80),(150,90,60)]
        for i in range(n):
            a=np.cumsum(np.r_[[[rg.uniform(0,w*.3),rg.uniform(0,h)]],np.c_[np.full(5,w*.14),rg.choice([-1,0,1],5)*h*.17]],0);a[:,1]=np.clip(a[:,1],10,h-10);a[:,0]=np.clip(a[:,0],8,w-8);P=[(x0+p,y0+q) for p,q in a];d.line(P,fill=cs[i%9],width=9,joint='curve')
            for p,q in zip(P,P[1:]):
                for t in(0,.33,.66):u=(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t);d.ellipse([u[0]-8,u[1]-8,u[0]+8,u[1]+8],fill='white',outline=K,width=2)
    d.rectangle([x+1380,y+140,x+2160,y+480],outline=(170,170,176),width=4);net(x+1390,y+150,760,320,9,r);d.rectangle([x+1500,y+520,x+2100,y+750],fill=R_);d.rectangle([x+1530,y+560,x+2070,y+735],fill=(30,34,38))
    x,y,w,h=bg('fare',(248,250,250));d.rectangle([x,y,x+w,y+40],fill=(20,120,190));bold(d,(x+20,y+20),'地下鉄 運賃表  Fare Map',26,'white','lm',1);net(x+20,y+60,w-40,h-80,18,r)
    for k,c,t,e,fc in(('s0',(44,46,56),'シュークリームの しろくも','SHIROKUMO CREAM PUFF','white'),('s1',(196,30,44),'果汁スタンド みずたま','MIZUTAMA JUICE','white'),('s2',(48,50,60),'チーズ菓子 つきのふね','TSUKINOFUNE CHEESECAKE','white'),('s3',(250,248,240),'パン工房 こむぎ坂','KOMUGIZAKA BAKERY',(120,60,20)),('s4',(66,68,76),'喫茶 こもれび坂','KOMOREBIZAKA COFFEE','white'),('s5',(60,150,210),'くつ・かぎ なおし堂','NAOSHIDO REPAIR','white')):x,y,w,h=bg(k,c);bold(d,(x+34,y+62),t,60,fc,'lm',2);text(d,(x+36,y+122),e,28,fc)
    x,y,w,h=bg('band',(240,140,24));d.rectangle([x+w-330,y+12,x+w-14,y+h-12],fill=(222,84,20),outline='white',width=4);bold(d,(x+w-172,y+60),'CHIKA PLAZA',36,'white','mm',1)
    x,y,w,h=bg('mural',(232,220,196))
    for i in range(26):
        cx,cy=x+70+r.integers(w-140),y+70+r.integers(h-140);R1=int(r.integers(44,92));d.ellipse([cx-R1,cy-R1*.7,cx+R1,cy+R1*.7],fill=(246,244,238),outline=(170,160,150),width=4);c=[(190,80,30),(226,170,50),(110,140,50),(150,50,40),(240,210,150)][i%5];d.ellipse([cx-R1*.75,cy-R1*.5,cx+R1*.75,cy+R1*.5],fill=c)
        for _ in range(7):p,q=cx+r.normal(0,R1*.3),cy+r.normal(0,R1*.2);d.ellipse([p-9,q-7,p+9,q+7],fill=[(80,150,60),(230,60,40),(250,230,170)][_%3])
    x,y,w,h=bg('b14',Y);bold(d,(x+30,y+60),'B14',58,K,'lm',2);bold(d,(x+30,y+126),'B15',58,K,'lm',2);arrow(d,x+176,y+92,34,-45,K)
    for i,t in enumerate(('百貨店 本館','地下食堂街','大ガード西','青梅街道','西新宿1･7丁目','西口商店街')):bold(d,(x+30,y+196+i*46),t,24,K,'lm',1);text(d,(x+30,y+220+i*46),'Nishi-Shinjuku side',13,K)
    x,y,w,h=bg('eat',(226,110,30))
    for i,t in enumerate('地下食堂街'):bold(d,(x+170,y+56+i*84),t,74,'white','mm',3)
    text(d,(x+170,y+h-22),'10:00-22:30',26,'white','mm')
    x,y,w,h=bg('lost',N);arrow(d,x+177,y+90,60,0,'white');d.rectangle([x+90,y+170,x+264,y+350],outline='white',width=12);d.rectangle([x+120,y+200,x+234,y+280],fill='white');bold(d,(x+177,y+400),'コインロッカー',42,'white','mm',1);text(d,(x+177,y+446),'Coin Lockers',30,'white','mm')
    for k in range(4):
        x,y,w,h=B(f'p{k}');t=Image.new('RGB',(600,830));land(ImageDraw.Draw(t),t,(0,0,600,830),(k+1)%4);im.paste(t.resize((w,h),Image.LANCZOS),(x,y))
    x,y,w,h=B('wide');t=Image.new('RGB',(1000,538));land(ImageDraw.Draw(t),t,(0,0,1000,538),2);im.paste(t.resize((w,h),Image.LANCZOS),(x,y));im.save(O+'atlas6.png')
if __name__=='__main__':mfloor();mceil('mceil',8,4);mceil('mceil2',4,12);mwall();atlas()
