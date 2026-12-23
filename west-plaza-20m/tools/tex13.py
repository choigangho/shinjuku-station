"""게이오 승강장 남쪽의 그림: 거친 콘크리트, atlas13.png. 포스터와 광고는 모두 지어낸 것. 노선과 역 이름만 실제."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise
W13,H13=4096,2048
P13=lambda x,y,w,h:(x/W13,y/H13,(x+w)/W13,(y+h)/H13)
A13=dict(ex=P13(0,0,2700,300),n45=P13(2710,0,560,700),n3=P13(3280,0,400,900),hom=P13(3690,0,406,900),tr=P13(0,310,1900,300),gate=P13(1910,310,790,300),pr=P13(0,620,2600,560),line=P13(2710,710,400,560),run=P13(3120,910,480,480),emg=P13(3610,910,150,700),fire=P13(3770,910,150,700),
 red=P13(0,1190,1300,560),pale=P13(1310,1190,1300,560),art=P13(0,1760,1000,280),icons=P13(1010,1760,1100,280),tt=P13(2120,1760,620,280),info=P13(2750,1400,840,640),cau=P13(3600,1620,490,420))
for i in range(12):A13[f'no{i}']=P13(2620+(i%2)*40,1190+i//2*60,40,56)
K=(28,28,30);MG=(200,30,105);Y=(252,208,20);GR=(110,170,40);PU=(180,30,80);BL=(26,60,140)
def speck(n=1024):
    """뿜어 붙인 흰 콘크리트(계단 밑)"""
    r=np.random.default_rng(13);g=noise(n,(8,4,2),13) if False else r.normal(0,1,(n,n));f=np.fft.rfft2(g);k=np.hypot(np.fft.fftfreq(n)[:,None],np.fft.rfftfreq(n)[None]);h=np.fft.irfft2(f*np.exp(-(k/.07)**2),(n,n));h/=h.std();c=214+7*h-46*np.clip(h-1.35,0,1)-20*np.clip(-h-1.6,0,1);Image.fromarray(np.clip(np.stack([c,c,c*.985],-1),0,255).astype('u1')).save(O+'speck.png')
def hceil(n=1024):
    """위층 홀 천장: 폭 0.3m의 흰 금속판. 한 장 1.2m"""
    a=np.full((n,n,3),232.);[a.__setitem__((slice(i*n//4,i*n//4+7),slice(None)),(120,120,118)) for i in range(4)];[a.__setitem__((slice(i*n//4+7,i*n//4+12),slice(None)),(246,246,246)) for i in range(4)];Image.fromarray(a.astype('u1')).save(O+'hceil.png')
def atlas():
    im=Image.new('RGB',(W13,H13),(240,240,236));d=ImageDraw.Draw(im);r=np.random.default_rng(13)
    def bg(k,c=(250,250,248)):x,y,w,h=[round(q) for q in(A13[k][0]*W13,A13[k][1]*H13,(A13[k][2]-A13[k][0])*W13,(A13[k][3]-A13[k][1])*H13)];d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    def lines(x,y,s=1.):
        d.rectangle([x,y+60,x+100*s,y+160],fill=MG);bold(d,(x+120*s,y+96),'京王新線',76,K,'lm',2);text(d,(x+124*s,y+170),'Keio New Line',40,K);text(d,(x+124*s,y+220),'初台・幡ヶ谷方面',34,K)
        for i,(t,e,c,l) in enumerate((('都営新宿線','Shinjuku Line',GR,'S'),('都営大江戸線','Oedo Line',PU,'E'))):
            a=x+(500+i*580)*s;d.ellipse([a,y+58,a+100,y+158],outline=c,width=18);bold(d,(a+50,y+110),l,56,K,'mm',2);bold(d,(a+120,y+96),t,72,K,'lm',2);text(d,(a+124,y+170),e,40,K)
    x,y,w,h=bg('ex');arrow(d,x+110,y+150,90,-90,K);d.rectangle([x+230,y+20,x+560,y+280],fill=Y);bold(d,(x+395,y+110),'出口',120,K,'mm',4);text(d,(x+395,y+222),'Exit',64,K,'mm');bold(d,(x+600,y+110),'南改札',92,K,'lm',3);text(d,(x+604,y+200),'South Gate',50,K);arrow(d,x+1040,y+150,80,-90,K);lines(x+1130,y+10,.92)
    x,y,w,h=bg('tr');arrow(d,x+110,y+150,90,-90,K);lines(x+220,y+10)
    x,y,w,h=bg('gate',(252,208,20));bold(d,(x+w/2,y+120),'改札口',130,K,'mm',4);text(d,(x+w/2,y+235),'Ticket Gate',62,K,'mm')
    x,y,w,h=bg('n45');bold(d,(x+w/2,y+60),'のりかえ',64,(200,40,40),'mm',2)
    for i,(n,t) in enumerate((('4','京王新線'),('5','都営新宿線'))):b=y+130+i*180;d.rounded_rectangle([x+30,b,x+170,b+140],16,outline=K,width=8);bold(d,(x+100,b+74),n,100,K,'mm',3);d.rectangle([x+200,b+40,x+250,b+90],fill=MG if i==0 else GR);bold(d,(x+270,b+66),t,52,K,'lm',2)
    [d.rectangle([x+40,y+520+i*44,x+500-i*50,y+532+i*44],fill=(150,150,154)) for i in range(4)]
    x,y,w,h=bg('n3',BL);bold(d,(x+w/2,y+70),'京王線',64,'white','mm',2);bold(d,(x+w/2,y+230),'3',230,'white','mm',5);text(d,(x+w/2,y+380),'Track',54,'white','mm');[bold(d,(x+w/2,y+480+i*84),t,58,'white','mm',2) for i,t in enumerate(('明大前','調布・府中','京王八王子','高尾山口','橋本 方面'))]
    x,y,w,h=bg('hom');[d.line([(x+80+i*110,y+70),(x+190+i*110,y+170),(x+80+i*110,y+270)],fill=K,width=30) for i in range(2)];d.rectangle([x,y+340,x+w,y+620],fill=(240,150,20));[bold(d,(x+w/2,y+410+i*86),t,56,K,'mm',2) for i,t in enumerate(('ホームの中程を','お通りください'))];d.ellipse([x+40,y+680,x+170,y+810],outline=(210,30,30),width=18);d.line([(x+60,y+700),(x+150,y+790)],fill=(210,30,30),width=16);bold(d,(x+195,y+745),'危険です',46,(210,30,30),'lm',2)
    x,y,w,h=bg('pr',(24,40,96));bold(d,(x+w/2,y+36),'沿線ニュースボード',46,'white','mm',2)
    a,b=x+20,y+76;W_=1240
    for j in range(460):t=j/460;d.line([(a,b+j),(a+W_,b+j)],fill=tuple(int(p+(q-p)*t) for p,q in zip((22,40,110),(150,120,130))))
    d.polygon([(a+120,b+460),(a+560,b+190),(a+640,b+176),(a+720,b+200),(a+1200,b+460)],fill=(54,50,72));d.polygon([(a+500,b+226),(a+560,b+190),(a+640,b+176),(a+720,b+200),(a+790,b+240),(a+700,b+226),(a+620,b+250)],fill=(240,236,236));bold(d,(a+60,b+90),'夕暮れの山を見に行く。',64,'white','lm',2);bold(d,(a+60,b+170),'各駅停車で、ひと息。',48,(230,230,240),'lm',1)
    for i,(c,t) in enumerate((((20,90,160),'沿線マップ'),((240,220,190),'駅前の市'),((240,120,150),'ゆずりあい'))):
        a=x+1290+i*435;d.rectangle([a,b,a+415,b+460],fill=c);bold(d,(a+208,b+410),t,56,'white' if i!=1 else K,'mm',2)
        if i==0:
            for k in range(5):q=[(a+20+j*75,b+60+int(r.integers(0,280))) for j in range(6)];d.line(q,fill=(200,230,250),width=7)
        elif i==1:[d.rectangle([a+30+(k%4)*92,b+60+(k//4)*110,a+100+(k%4)*92,b+140+(k//4)*110],fill=((200,90,60),(90,140,80),(230,180,70),(120,90,70))[k*7%4]) for k in range(12)]
        else:d.ellipse([a+120,b+70,a+300,b+250],fill=(250,210,90));d.ellipse([a+90,b+230,a+330,b+370],fill=(250,240,240))
    x,y,w,h=bg('line',(40,96,190));[(d.ellipse([x+100+i*70,y+90,x+140+i*70,y+130],fill='white'),d.rounded_rectangle([x+96+i*70,y+136,x+144+i*70,y+260],14,fill='white')) for i in range(3)];d.ellipse([x+60,y+40,x+340,y+300],outline='white',width=10);bold(d,(x+w/2,y+390),'整列乗車に',62,'white','mm',2);bold(d,(x+w/2,y+470),'ご協力ください',52,'white','mm',2)
    x,y,w,h=bg('run',(210,60,50));bold(d,(x+w/2,y+60),'かけこみ乗車は',50,'white','mm',2);bold(d,(x+w/2,y+124),'おやめください',50,'white','mm',2);d.rectangle([x+14,y+170,x+w-14,y+h-14],fill='white');d.ellipse([x+130,y+200,x+350,y+420],outline=(210,30,30),width=24);d.line([(x+165,y+235),(x+315,y+385)],fill=(210,30,30),width=22)
    x,y,w,h=bg('emg',(250,196,20));d.rectangle([x+16,y+16,x+w-16,y+330],fill='white');[text(d,(x+w/2,y+50+i*50),c,42,(210,30,30),'mm') for i,c in enumerate('非常停止')];d.ellipse([x+30,y+400,x+120,y+490],fill=(220,30,30),outline=(120,20,20),width=6);[d.rectangle([x+30,y+540+i*30,x+120-i*14,y+548+i*30],fill=K) for i in range(4)]
    x,y,w,h=bg('fire',(250,250,250))
    for i in range(-2,18):d.polygon([(x,y+i*50),(x+w,y+i*50-60),(x+w,y+i*50-35),(x,y+i*50+25)],fill=(220,40,40)) if 40<i*50<h-40 else None
    d.rectangle([x+32,y+60,x+w-32,y+h-60],fill='white');[bold(d,(x+w/2,y+110+i*64),c,52,(210,30,30),'mm',1) for i,c in enumerate('非常通報器')]
    for k,c0,cs in(('red',(206,28,36),((244,220,190),(250,200,60),(255,255,255))),('pale',(226,232,220),((196,176,120),(120,130,100),(90,60,50)))):
        x,y,w,h=bg(k,c0)
        for j in range(2):
            for i in range(4):
                a,b=x+12+i*322,y+10+j*274;d.rectangle([a,b,a+310,b+264],fill=c0,outline=cs[0],width=5)
                if k=='red':d.pieslice([a+60,b+50,a+250,b+240],180,360,fill=cs[0]);d.ellipse([a+118,b+90,a+192,b+160],fill=cs[1]);bold(d,(a+155,b+206),'冬の味めぐり',42,'white','mm',2);d.rectangle([a+20,b+232,a+290,b+242],fill=cs[2])
                else:
                    q=[(a+30+t*26,b+130+70*np.sin(t*.9+i+j)) for t in range(10)];d.line(q,fill=cs[0],width=46,joint='curve');[d.ellipse([a+int(p)-14,b+int(z)-14,a+int(p)+14,b+int(z)+14],fill=cs[1+m%2]) for m,(p,z) in enumerate(r.integers(40,230,(5,2)))];text(d,(a+155,b+238),'甲州みちの珈琲',28,cs[2],'mm')
    x,y,w,h=bg('art',(30,40,120))
    for i in range(4):
        a=x+8+i*248;d.rectangle([a,y+8,a+240,y+h-8],fill=((250,210,40),(40,60,150))[i%2])
        for m in range(9):p,q=r.integers(10,150),r.integers(10,180);c=((220,50,40),(30,60,150),(20,120,80),(250,240,220),(240,120,40))[m%5];d.ellipse([a+p,y+q,a+p+60,y+q+70],fill=c) if m%2 else d.polygon([(a+p,y+q),(a+p+80,y+q+20),(a+p+30,y+q+80)],fill=c)
        d.rectangle([a,y+h-62,a+240,y+h-8],fill='white');bold(d,(a+120,y+h-36),'色と線の展覧会',30,K,'mm',1)
    x,y,w,h=bg('icons',(236,240,240));d.rectangle([x,y,x+w,y+h],outline=(120,130,150),width=10)
    for i in range(4*20):a,b=x+36+(i%20)*52,y+28+(i//20)*62;d.rectangle([a,b,a+34,b+30],fill=(60,70,90) if r.random()<.6 else (170,190,190));d.rectangle([a,b+36,a+30,b+40],fill=(150,150,150))
    x,y,w,h=bg('tt',(196,40,60));bold(d,(x+20,y+30),'京王線 時刻表',38,'white','lm',1)
    for q in range(2):
        a=x+14+q*300;d.rectangle([a,y+58,a+290,y+h-12],fill=(252,246,240))
        for i in range(14):d.rectangle([a+6,y+64+i*14,a+30,y+74+i*14],fill=(60,60,70));d.rectangle([a+38,y+66+i*14,a+38+int(r.integers(60,240)),y+72+i*14],fill=(150,120,120))
    x,y,w,h=bg('info');d.rectangle([x,y,x+w,y+90],fill=(30,60,150));bold(d,(x+30,y+46),'駅からのお知らせ',58,'white','lm',2)
    for i in range(3):a=x+20+i*272;d.rectangle([a,y+110,a+256,y+620],fill=((252,252,250),(250,214,226),(244,248,240))[i],outline=(180,180,190),width=4);d.rectangle([a+16,y+130,a+240,y+230],fill=((60,90,170),(230,70,130),(80,150,90))[i]);[d.rectangle([a+20,y+260+k*34,a+230-(k*37)%90,y+270+k*34],fill=(140,140,150)) for k in range(9)]
    x,y,w,h=bg('cau');d.rectangle([x+10,y+10,x+w-10,y+130],fill=(250,196,20));bold(d,(x+w/2,y+72),'係員専用',64,K,'mm',2);text(d,(x+w/2,y+200),'関係者以外',48,K,'mm');text(d,(x+w/2,y+270),'立入禁止',48,(210,30,30),'mm')
    for i in range(12):x,y,w,h=bg(f'no{i}');bold(d,(x+w/2,y+h/2),str(16+i),28,K,'mm',1)
    im.save(O+'atlas13.png')
if __name__=='__main__':speck();hceil();atlas()
