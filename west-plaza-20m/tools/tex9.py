"""JR 북쪽 통로와 동쪽 개찰구의 그림: 천장 두 가지, 덮어씌운 천, atlas9.png. 광고와 가게는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W9,H9=4096,3072
P9=lambda x,y,w,h:(x/W9,y/H9,(x+w)/W9,(y+h)/H9)
A9=dict(e1=P9(0,0,2800,200),west=P9(2810,0,1280,200),e2=P9(0,210,2800,200),jf=P9(2810,210,1280,200),east=P9(0,420,1900,220),kabuki=P9(1910,420,1100,220),adj=P9(3020,420,1070,220),
 jrs=P9(0,650,3000,240),wc=P9(3010,650,700,240),shop=P9(0,900,1800,130),kiosk=P9(1810,900,900,130),dep=P9(2720,900,1370,300),out=P9(0,1040,2700,150),
 lit=P9(0,1210,520,900),yel=P9(530,1210,620,900),fare=P9(1160,1210,900,560),mach=P9(2070,1210,460,560),note=P9(2540,1210,380,520),plea=P9(2930,1210,330,480),noti=P9(3270,1210,820,520),
 menu=P9(1160,1780,600,330),red=P9(1770,1780,900,330),map=P9(2680,1740,560,370),br=P9(3250,1740,840,370),arrow=P9(2540,1700,130,60),
 a0=P9(0,2120,1360,470),a1=P9(1370,2120,1360,470),a2=P9(2740,2120,1350,470),a3=P9(0,2600,900,460),a4=P9(910,2600,900,460),a5=P9(1820,2600,900,460),a6=P9(2730,2600,440,460))
A9.update(w13=P9(3725,655,176,226),w14=P9(3907,655,176,226))
for i,n in enumerate(('7','8','9','10','11','12','13','14','15')):A9['n'+n]=P9(3180+(i%5)*182,2600+(i//5)*232,176,226)
def slat(n=1024):
    """길게 이은 금속 천장판: 폭 0.45m, 한 장 1.8m"""
    a=np.array([188,188,184.])+np.zeros((n,n,3))+(noise(n,60)*2.2)[...,None];x=np.arange(n)/n*4;f=np.mod(x,1);a*=(1-.62*np.exp(-(np.minimum(f,1-f)/.012)**2)-.10*np.exp(-(f/.05)**2))[None,:,None];save('j9slat',a)
def panel(n=1024):
    """정사각 천장판 1.2m, 한 장 2.4m"""
    a=np.array([190,190,186.])+np.zeros((n,n,3))+(noise(n,70)*2.5)[...,None];x=np.arange(n)/n*2;f=np.mod(x,1);k=1-.6*np.exp(-(np.minimum(f,1-f)/.006)**2);a*=np.minimum(k[None,:],k[:,None])[...,None];save('j9panel',a)
def sheet(n=1024):
    """공사 때 덮어씌운 흰 천: 접힌 주름"""
    h=noise(n,38)*.8+noise(n,14)*.35;h2=np.abs(noise(n,24));dx=np.roll(h,-3,1)-np.roll(h,3,1);dy=np.roll(h,-3,0)-np.roll(h,3,0)
    a=np.array([176,176,170.])+(np.clip(dx*62+dy*40,-46,40)-22*np.exp(-(h2/.05)**2)+noise(n,1.5)*2)[...,None];save('j9sheet',a)
LC={'1·2':(0,150,110),'1~4':(0,150,110),'1·4':(200,30,50),'5·6':(40,70,190),'5·6 ':(240,110,30),'7·8·11·12':(240,80,30),'9·10':(40,80,200),'13':(240,190,20),'14':(130,190,40),'15·14':(130,190,40),'16·13':(240,200,20),'12·11':(220,40,40),'10·9':(40,80,200)}
def atlas():
    im=Image.new('RGB',(W9,H9),(236,236,232));d=ImageDraw.Draw(im);K=(24,24,26);Y=(252,196,16);GR=(24,150,66);r=np.random.default_rng(9)
    B=lambda k:[round(q) for q in(A9[k][0]*W9,A9[k][1]*H9,(A9[k][2]-A9[k][0])*W9,(A9[k][3]-A9[k][1])*H9)]
    def bg(k,c=(248,248,246)):x,y,w,h=B(k);d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    def lines(x,y,L):
        for t,s in L:
            d.rectangle([x,y+26,x+34,y+174],fill=LC[t]);bold(d,(x+50,y+70),t.strip(),92,K,'lm',2);text(d,(x+52,y+146),s,34,K);x+=max(290,54+52*len(t))+60
        return x
    x,y,w,h=bg('e1');arrow(d,x+90,y+100,70,-90,K);q=lines(x+200,y,[('1·2','埼京線'),('1~4','湘南新宿'),('5·6','特急'),('5·6 ','中央線(特急)')]);arrow(d,x+q+70,y+100,70,-90,K);lines(x+q+180,y,[('7·8·11·12','中央線(快速)'),('9·10','中央本線(特急)')])
    x,y,w,h=bg('west');arrow(d,x+90,y+100,70,-90,K);d.rectangle([x+190,y+14,x+500,y+186],fill=Y);bold(d,(x+345,y+72),'西口',92,K,'mm',3);text(d,(x+345,y+148),'West Exit',44,K,'mm');[ (d.rectangle([x+540+i//3*330,y+22+i%3*56,x+580+i//3*330,y+62+i%3*56],fill=(60,60,64)),text(d,(x+594+i//3*330,y+42+i%3*56),t,34,K)) for i,t in enumerate(('小田急線','京王線','地下鉄','バスのりば','西口広場','タクシー'))]
    x,y,w,h=bg('e2');arrow(d,x+90,y+100,70,180,K);bold(d,(x+190,y+70),'精算所 きっぷうりば',70,K,'lm',2);text(d,(x+192,y+140),'Fare Adjustment / Tickets',38,K);d.rectangle([x+960,y+14,x+1240,y+186],fill=Y);bold(d,(x+1100,y+72),'東口',88,K,'mm',3);text(d,(x+1100,y+148),'East Exit',42,K,'mm');arrow(d,x+880,y+100,64,-90,K);lines(x+1300,y,[('13','中央・総武線'),('14','山手線')]);d.rectangle([x+2050,y+14,x+2780,y+186],fill=(240,120,40));bold(d,(x+2110,y+72),'11 12 中央線（快速）',64,'white','lm',2);text(d,(x+2112,y+140),'Chuo Line (Rapid)',40,'white')
    x,y,w,h=bg('jf');arrow(d,x+80,y+100,60,180,K);d.rectangle([x+160,y+14,x+400,y+186],fill=Y);bold(d,(x+280,y+72),'西口',76,K,'mm',2);text(d,(x+280,y+146),'West Exit',38,K,'mm');lines(x+430,y,[('16·13',''),('15·14','')])
    x,y,w,h=bg('east',Y);arrow(d,x+110,y+110,80,-90,K);bold(d,(x+230,y+76),'東口',104,K,'lm',3);text(d,(x+234,y+170),'East Exit',56,K);bold(d,(x+640,y+76),'歌舞伎町方面',88,K,'lm',2);text(d,(x+644,y+166),'for Kabukicho',50,K);d.rectangle([x+1330,y+14,x+w-14,y+h-14],fill=(248,248,246));[text(d,(x+1360,y+54+i*56),t,42,K) for i,t in enumerate(('地下鉄 丸ノ内線','西武新宿線','バスのりば'))]
    x,y,w,h=bg('kabuki',(120,122,120));bold(d,(x+60,y+76),'お忘れ物承り所',76,'white','lm',2);text(d,(x+62,y+160),'Lost & Found',50,'white')
    x,y,w,h=bg('adj');arrow(d,x+90,y+110,70,180,K);bold(d,(x+210,y+74),'精算機',92,K,'lm',2);text(d,(x+214,y+164),'Fare Adjustment Machine',50,K)
    x,y,w,h=bg('jrs',(30,160,76));[d.line([x,y+t,x+w,y+t],fill=(60,186,104),width=3) for t in(30,h-30)];bold(d,(x+w/2-420,y+92),'新宿駅',130,'white','mm',4);text(d,(x+w/2-420,y+190),'Shinjuku Station',54,'white','mm');bold(d,(x+w/2+420,y+92),'東口',120,'white','mm',3);text(d,(x+w/2+420,y+190),'East Entrance',54,'white','mm')
    x,y,w,h=bg('wc')
    for i,c in enumerate(((200,30,40),(30,90,190))):
        d.rectangle([x+30+i*160,y+40,x+170+i*160,y+200],fill=(40,40,44));cx=x+100+i*160;d.ellipse([cx-16,y+54,cx+16,y+86],fill='white');d.polygon([(cx,y+90),(cx-38,y+150),(cx+38,y+150)] if i==0 else [(cx-30,y+92),(cx+30,y+92),(cx+20,y+150),(cx-20,y+150)],fill='white');d.rectangle([cx-14,y+146,cx+14,y+190],fill='white')
    bold(d,(x+370,y+90),'お手洗',70,K,'lm',2);text(d,(x+372,y+170),'Toilets',46,K)
    x,y,w,h=bg('shop',(40,164,84));d.rectangle([x,y+h-26,x+w,y+h],fill=(226,232,90));d.rectangle([x,y,x+w,y+10],fill=(150,214,160));bold(d,(x+80,y+54),'駅の売店',84,'white','lm',3);text(d,(x+520,y+58),'STATION SHOP',66,'white')
    x,y,w,h=bg('kiosk',(214,34,40));bold(d,(x+w/2,y+h/2),'売 店',90,'white','mm',3)
    x,y,w,h=bg('dep',(52,54,58));bold(d,(x+40,y+42),'13・14',56,'white','lm',2);text(d,(x+290,y+44),'発車案内  Departures',40,(210,210,210))
    for i in range(3):
        d.rectangle([x+16,y+82+i*72,x+w-16,y+146+i*72],fill=(14,14,15));c=((255,90,60),(120,230,120),(255,190,70))[i];bold(d,(x+40,y+114+i*72),('快速','各停','特急')[i],44,c,'lm',1);bold(d,(x+260,y+114+i*72),f'{7+i}:{(8+i*17)%60:02d}',44,(255,190,70),'lm',1);bold(d,(x+500,y+114+i*72),('東京','池袋','甲府')[i],44,(255,190,70),'lm',1);text(d,(x+860,y+114+i*72),f'{8+i*2}両',40,(255,190,70))
    x,y,w,h=bg('out');arrow(d,x+80,y+76,56,180,K);d.rectangle([x+160,y+12,x+840,y+138],fill=Y);bold(d,(x+190,y+54),'西口方面連絡通路',62,K,'lm',2);text(d,(x+192,y+112),'Passage to West Exit',34,K);[d.ellipse([x+880,y+20+i*60,x+930,y+70+i*60],outline=(220,40,60),width=12) for i in(0,1)];text(d,(x+950,y+46),'丸ノ内線',40,K);text(d,(x+950,y+106),'大江戸線',40,K);arrow(d,x+1260,y+76,56,-135,K);d.rectangle([x+1340,y+12,x+1900,y+138],fill=Y);bold(d,(x+1370,y+54),'歌舞伎町方面',62,K,'lm',2);text(d,(x+1372,y+112),'for Kabukicho',34,K);bold(d,(x+1950,y+54),'ご案内',60,K,'lm',2);text(d,(x+1952,y+112),'Information',36,K);arrow(d,x+2620,y+76,56,0,K)
    x,y,w,h=bg('lit',(250,252,250));d.rectangle([x+50,y+30,x+w-50,y+340],fill=(34,166,84));bold(d,(x+w/2,y+90),'新宿駅',76,'white','mm',2);bold(d,(x+w/2,y+190),'東口',120,'white','mm',3);text(d,(x+w/2,y+286),'East Entrance',48,'white','mm');d.rectangle([x+70,y+380,x+w-70,y+860],fill=(250,220,60),outline=(60,60,60),width=8);bold(d,(x+w/2,y+440),'お知らせ',60,K,'mm',2);[d.line([x+110,y+520+i*44,x+w-110-r.integers(120),y+520+i*44],fill=(80,80,84),width=10) for i in range(7)]
    x,y,w,h=bg('yel',(244,184,30));bold(d,(x+w/2,y+50),'お乗り場のご案内',54,K,'mm',2)
    for i in range(2):
        for j in range(16):d.rectangle([x+30+i*300,y+100+j*48,x+80+i*300,y+136+j*48],fill=list(LC.values())[(i*5+j)%13]);d.line([x+94+i*300,y+118+j*48,x+170+i*300+r.integers(110),y+118+j*48],fill=(70,54,10),width=9)
    x,y,w,h=bg('fare');[d.line([(x+30,y+60+k*46)]+[(x+30+(i+1)*105,y+60+k*46+int(r.choice([-20,0,20]))) for i in range(8)],fill=list(LC.values())[k%13],width=9) for k in range(10)];[d.rectangle([a-9,b-7,a+9,b+7],fill='white',outline=(70,70,70),width=2) for a,b in zip(x+r.integers(30,w-30,120),y+60+46*r.integers(0,10,120))]
    x,y,w,h=bg('mach',(220,222,220));d.rectangle([x,y,x+w,y+110],fill=(240,214,20));bold(d,(x+w/2,y+56),'のりこし精算',56,K,'mm',2);d.polygon([(x+50,y+150),(x+w-50,y+150),(x+w-30,y+390),(x+30,y+390)],fill=(244,220,30));d.polygon([(x+90,y+180),(x+w-90,y+180),(x+w-76,y+360),(x+76,y+360)],fill=(24,30,40));bold(d,(x+w/2,y+270),'タッチ',50,(150,220,240),'mm',2);d.rectangle([x+40,y+430,x+180,y+490],fill=K);d.rectangle([x+220,y+430,x+w-40,y+460],fill=K);d.rectangle([x+120,y+505,x+w-120,y+545],fill=(70,72,76))
    x,y,w,h=bg('note');d.rectangle([x,y,x+w,y+80],fill=(200,40,50));bold(d,(x+w/2,y+40),'お知らせ',50,'white','mm',2);[d.line([x+30,y+120+i*30,x+150+r.integers(190),y+120+i*30],fill=(90,90,96),width=7) for i in range(12)]
    x,y,w,h=bg('plea',(28,66,140));bold(d,(x+w/2,y+70),'お願い',64,(250,220,60),'mm',2);[d.line([x+40,y+140+i*46,x+w-40-r.integers(90),y+140+i*46],fill='white',width=10) for i in range(5)];d.line([x+40,y+400,x+w-40,y+400],fill=(200,214,240),width=8);text(d,(x+w/2,y+440),'新宿駅',40,'white','mm')
    x,y,w,h=bg('noti',(250,250,250));d.rectangle([x,y,x+w,y+90],fill=(206,40,50));bold(d,(x+w/2,y+46),'工事のお知らせ',60,'white','mm',2)
    for i in range(5):
        for j in range(3):d.rectangle([x+30+j*262,y+120+i*78,x+274+j*262,y+186+i*78],outline=(200,120,124),width=4);d.line([x+44+j*262,y+152+i*78,x+120+j*262+r.integers(130),y+152+i*78],fill=(110,90,92),width=8)
    x,y,w,h=bg('menu',(236,230,214))
    for i in range(8):cx,cy=x+80+(i%4)*146,y+90+(i//4)*160;d.ellipse([cx-60,cy-46,cx+60,cy+46],fill='white',outline=(150,120,90),width=4);d.ellipse([cx-42,cy-30,cx+42,cy+30],fill=((190,90,30),(220,170,60),(120,60,30),(200,60,40))[i%4]);d.line([cx-40,cy+60,cx+40,cy+60],fill=(90,60,40),width=8)
    x,y,w,h=bg('red',(196,28,36))
    for i in range(3):cx=x+150+i*300;d.ellipse([cx-120,y+60,cx+120,y+270],fill='white');d.ellipse([cx-92,y+84,cx+92,y+246],fill=((214,120,30),(236,190,80),(170,80,30))[i]);[d.ellipse([a-14,b-10,a+14,b+10],fill=((250,220,120),(90,140,60),(230,60,40))[k%3]) for k,(a,b) in enumerate(zip(cx+r.integers(-60,60,9),y+165+r.integers(-50,50,9)))]
    x,y,w,h=bg('map',(232,228,214));[d.rectangle([a,b,a+24+c,b+18+c//2],fill=((206,192,170),(190,208,188),(200,205,220),(228,206,160))[k%4]) for k,(a,b,c) in enumerate(zip(x+r.integers(0,w-80,80),y+60+r.integers(0,h-110,80),r.integers(0,50,80)))];d.rectangle([x,y,x+w,y+50],fill=(60,64,70));bold(d,(x+20,y+26),'駅構内図',34,'white','lm',1)
    x,y,w,h=bg('br',(90,150,190))
    for i in range(24):
        a,b=x+16+(i%8)*103,y+14+(i//8)*120;c=((236,220,90),(230,120,120),(120,190,150),(240,240,236),(100,140,210),(240,170,70))[(i*5+i//8)%6];d.rectangle([a,b,a+84,b+104],fill=c);d.rectangle([a+8,b+8,a+76,b+44],fill=tuple(int(q*.7) for q in c));d.line([a+10,b+64,a+60,b+64],fill=(60,60,64),width=5)
    for k,(i,sz) in enumerate(((0,2),(1,2),(3,2))):x,y,w,h=B(f'a{k}');q=Image.new('RGB',(1360,846));land(ImageDraw.Draw(q),q,(0,0,1360,846),i);im.paste(q.crop((0,190,1360,660)).resize((w,h)),(x,y))
    C=((220,50,70),(40,120,180),(240,170,40))
    for k,(t,s) in enumerate((('ひと駅ぶんの散歩','WALK ONE STATION'),('朝のパンと珈琲','MORNING BREAD & COFFEE'),('冬のあかり展','WINTER LIGHTS'))):
        x,y,w,h=bg(f'a{3+k}',C[k]);[d.ellipse([a-c,b-c,a+c,b+c],fill=tuple(min(255,int(v*1.18)+14) for v in C[k])) for a,b,c in zip(x+120+r.integers(0,w-240,6),y+120+r.integers(0,h-240,6),r.integers(40,110,6))];bold(d,(x+w/2,y+190),t,88,'white','mm',3);text(d,(x+w/2,y+300),s,52,'white','mm')
    x,y,w,h=bg('a6',(236,232,220));d.ellipse([x+90,y+60,x+350,y+320],fill=(120,160,90));d.ellipse([x+150,y+100,x+260,y+200],fill=(170,200,130));bold(d,(x+w/2,y+390),'くだもの便り',60,(70,60,40),'mm',2)
    for n in('7','8','9','10','11','12','13','14','15'):
        x,y,w,h=bg('n'+n,(206,206,202));bold(d,(x+w/2,y+h/2),n,150 if len(n)<2 else 128,(30,30,34),'mm',4)
    for n in('13','14'):x,y,w,h=bg('w'+n,(40,42,46));bold(d,(x+w/2,y+h/2),n,128,'white','mm',4)
    im.save(O+'atlas9.png')
if __name__=='__main__':slat();panel();sheet();atlas()
