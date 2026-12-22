"""소품용 그림: goods.png(상품 포장 256칸), atlas2.png(가게 간판·자판기·표지). 상표와 상품은 모두 지어낸 것."""
import numpy as np,os
from PIL import Image,ImageDraw
from tex import O,FONT,bold,text,arrow,save,noise,R
rg=np.random.default_rng(21)
W2,H2=4096,2048
P2=lambda a,b,c,e:(a/W2,b/H2,c/W2,e/H2)
A2=dict(sweets=P2(2,2,1534,254),store=P2(1538,2,3582,254),gallery=P2(2,262,2558,510),odq=P2(2,518,2046,674),met=P2(2050,518,4094,674),ticket=P2(2,682,2046,834),gates=P2(2050,682,4094,834),
 led=P2(2,842,2046,1090),vend=P2(2050,842,2558,1854),vend2=P2(2562,842,3070,1854),curry=P2(3074,842,3582,1546),curry2=P2(3586,842,4094,1546),notice=P2(2,1098,766,1602),map2=P2(770,1098,1406,1978),
 hydrant=P2(1410,1098,1790,1602),aed=P2(1794,1098,2046,1350),exitg=P2(1410,1610,1914,1858),lockh=P2(2,1610,766,1730),acc=P2(2,1738,190,1926),info=P2(194,1738,382,1926),phone=P2(386,1738,574,1926),taxi=P2(578,1738,766,1818),
 stairv=P2(1794,1358,2046,1602),bank=P2(2562,262,3582,382),flyer=P2(3074,1558,3582,2046),flyer2=P2(3586,1558,4094,2046),plate=P2(578,1826,766,1920),screen2=P2(2050,1862,2558,2046),kiosk=P2(3586,2,4094,510))
def goods():
    n=2048;c=128;im=Image.new('RGB',(n,n));d=ImageDraw.Draw(im)
    pal=[(214,40,44),(236,120,30),(244,196,40),(70,150,70),(40,110,180),(120,60,140),(240,236,224),(235,170,185),(60,50,44),(150,100,60),(20,150,150),(250,250,250)]
    words=['おこめ','せんべい','緑茶','みかん','ラムネ','塩味','珈琲','抹茶','あんぱん','のり','牛乳','カレー','いちご','チョコ','だんご','おにぎり','新宿','弁当','クッキー','ほうじ茶','最中','羊羹','ゼリー','飴']
    for j in range(16):
        for i in range(16):
            x,y=i*c,j*c;a,b,e=[pal[k] for k in rg.choice(len(pal),3,replace=False)];d.rectangle([x,y,x+c,y+c],fill=a);k=rg.integers(5)
            if k==0:d.rectangle([x,y+70,x+c,y+c],fill=b)
            if k==1:d.ellipse([x+20,y+16,x+108,y+104],fill=b)
            if k==2:d.polygon([(x,y+c),(x+c,y+30),(x+c,y+c)],fill=b)
            if k==3:
                for q in range(0,c,24):d.rectangle([x+q,y,x+q+11,y+c],fill=b)
            if k==4:d.rectangle([x+12,y+12,x+c-12,y+c-12],fill=b);d.ellipse([x+36,y+60,x+92,y+112],fill=e)
            w=words[rg.integers(len(words))];s=min(40,int(112/len(w)));d.rectangle([x+8,y+34,x+c-8,y+34+s+10],fill=(250,248,240) if sum(e)>380 else e)
            bold(d,(x+c/2,y+39+s/2),w,s,(40,30,30) if sum(e)>380 else 'white','mm',1)
    im.save(O+'goods.png')
def signs2():
    im=Image.new('RGB',(W2,H2),(240,240,240));d=ImageDraw.Draw(im);K=(25,25,28)
    B=lambda k:(int(A2[k][0]*W2)-2,int(A2[k][1]*H2)-2,int(A2[k][2]*W2)+2,int(A2[k][3]*H2)+2)
    def bg(k,c):b=B(k);d.rectangle(b,fill=c);return b
    x,y,a,b=bg('sweets',(24,20,20));bold(d,((x+a)/2,y+95),'甘味処 ことり',120,(226,206,160),'mm');text(d,((x+a)/2,y+200),'KOTORI SWEETS  since 1968',52,(200,180,140),'mm')
    x,y,a,b=bg('store',(246,244,250));d.rectangle([x,y,a,y+26],fill=(120,70,170));d.rectangle([x,b-26,a,b],fill=(120,70,170));bold(d,((x+a)/2,y+128),'まちなかストア  お菓子・飲料',118,(96,50,150),'mm')
    x,y,a,b=bg('gallery',(120,184,190));bold(d,((x+a)/2,y+110),'WEST GALLERY',120,(30,50,56),'mm',1);text(d,((x+a)/2,y+200),'時計と宝飾の店',52,(30,50,56),'mm')
    x,y,a,b=bg('odq',(38,52,150));bold(d,(x+60,y+60),'小田急線 西口地下改札',72,'white');text(d,(x+64,y+126),'Odakyu Line  West Underground Gate',44,'white');arrow(d,a-150,y+80,62,0,'white')
    x,y,a,b=bg('met',(250,250,250));d.rectangle([x+1200,y,a,b],fill=(250,205,20));arrow(d,x+90,y+80,60,-90,K);bold(d,(x+190,y+60),'JR線  丸ノ内線',72,K);text(d,(x+194,y+126),'JR Lines  Marunouchi Line',44,K);arrow(d,x+1290,y+80,60,180,K);bold(d,(x+1390,y+60),'西口地下広場',72,K);text(d,(x+1394,y+126),'West Underground Plaza',44,K)
    x,y,a,b=bg('ticket',(248,250,248));d.rectangle([x,b-22,a,b],fill=(20,140,80));bold(d,(x+60,y+66),'きっぷうりば  Ticket Office',84,(30,90,60));bold(d,(x+1450,y+66),'当日分',84,(20,140,80))
    x,y,a,b=bg('gates',(20,140,70));bold(d,(x+70,y+76),'新宿駅 西口改札',92,'white');text(d,(x+960,y+80),'Shinjuku Sta. West Gate',64,'white')
    x,y,a,b=bg('led',(10,10,12))
    for i in range(4):
        d.rectangle([x+i*512+6,y+6,x+i*512+506,b-6],outline=(70,70,74),width=4)
        for j in range(3):bold(d,(x+i*512+24,y+46+j*74),f'{14+(i+j)%2}:{(7+i*11+j*17)%60:02d}  {["東京","渋谷","池袋","中野"][(i+j)%4]}  {1+(i*3+j)%16}番線',50,[(240,150,40),(90,220,110),(235,90,70)][j])
    for k,c,cc in(('vend',(196,24,30),(235,235,238)),('vend2',(232,236,242),(40,90,170))):
        x,y,a,b=bg(k,c);d.rectangle([x+30,y+40,a-30,y+590],fill=(250,250,252))
        for r in range(3):
            for q in range(8):
                u=x+44+q*54;v=y+60+r*178;cl=[(200,40,40),(40,110,60),(40,80,170),(230,170,40),(90,50,30),(230,230,230),(120,170,60)][rg.integers(7)]
                d.rounded_rectangle([u,v+16,u+40,v+124],9,fill=cl);d.rectangle([u+12,v+2,u+28,v+18],fill=(240,240,240));d.rectangle([u+4,v+50,u+36,v+84],fill=(250,250,245));d.rectangle([u,v+134,u+40,v+152],fill=(60,120,210) if (q+r)%3 else (210,60,50))
        d.rectangle([x+30,y+620,x+250,y+720],fill=(40,42,48));bold(d,(x+140,y+670),'つめた〜い',38,(120,190,255),'mm',1);d.rectangle([a-190,y+620,a-60,y+760],fill=(180,182,186));d.rectangle([a-150,y+650,a-100,y+660],fill=(20,20,20))
        d.rectangle([x+50,y+830,a-50,y+950],fill=(24,24,26));bold(d,((x+a)/2,y+790),'DRINK',54,cc,'mm')
    for k,t,c in(('curry','カレー',(240,206,30)),('curry2','定食',(240,206,30))):
        x,y,a,b=bg(k,c);d.ellipse([x+60,y+210,a-60,y+580],fill=(250,248,240));d.pieslice([x+90,y+240,a-90,y+550],20,200,fill=(130,64,20) if k=='curry' else (190,120,60));d.pieslice([x+90,y+240,a-90,y+550],200,380,fill=(252,250,244));bold(d,((x+a)/2,y+100),t,130,(130,20,20),'mm',4);bold(d,((x+a)/2,b-60),'一皿 480円',64,(130,20,20),'mm')
    x,y,a,b=bg('notice',(236,236,230))
    for i in range(3):
        u=x+24+i*248;d.rectangle([u,y+24,u+220,b-24],fill=(252,252,250),outline=(200,200,196));bold(d,(u+110,y+70),['お知らせ','工事案内','ご注意'][i],44,[(30,60,140),(180,90,20),(190,30,30)][i],'mm')
        for q in range(9):d.rectangle([u+20,y+120+q*34,u+200-rg.integers(70),y+130+q*34],fill=(120,120,120))
        d.rectangle([u+30,b-120,u+190,b-50],fill=[(190,210,230),(240,210,160),(230,190,190)][i])
    x,y,a,b=bg('map2',(232,236,226));d.rectangle([x,y,a,y+70],fill=(50,110,60));bold(d,(x+24,y+36),'駅周辺案内図',46,'white')
    for q in range(46):u=x+16+rg.integers(480);v=y+90+rg.integers(720);d.rectangle([u,v,u+30+rg.integers(80),v+24+rg.integers(60)],fill=[(214,204,184),(198,216,196),(206,212,226),(236,214,170)][q%4])
    for q in range(6):d.line([x+rg.integers(630),y+80,x+rg.integers(630),b],fill='white',width=12);v=y+120+q*130;d.line([x,v,a,v+rg.integers(-40,40)],fill='white',width=12)
    d.ellipse([x+290,y+430,x+330,y+470],fill=(220,30,30))
    x,y,a,b=bg('hydrant',(196,30,30));d.rectangle([x+20,y+20,a-20,b-20],outline=(150,20,20),width=6);bold(d,((x+a)/2,y+330),'消火栓',96,'white','mm');text(d,((x+a)/2,y+420),'FIRE HYDRANT',38,'white','mm')
    x,y,a,b=bg('aed',(250,250,250));bold(d,((x+a)/2,y+186),'AED',86,(200,30,40),'mm');d.pieslice([x+70,y+26,x+140,y+96],180,360,fill=(200,30,40));d.pieslice([x+118,y+26,x+188,y+96],180,360,fill=(200,30,40));d.polygon([(x+72,y+62),(x+186,y+62),(x+129,y+130)],fill=(200,30,40))
    x,y,a,b=bg('exitg',(245,252,246));d.rectangle([x+14,y+14,x+230,b-14],fill=(20,150,70));d.ellipse([x+130,y+40,x+164,y+74],fill='white');d.line([x+140,y+80,x+112,y+150,x+150,y+176,x+140,y+226],fill='white',width=20);d.line([x+112,y+150,x+84,y+204,x+50,y+206],fill='white',width=20);d.line([x+136,y+92,x+180,y+116,x+200,y+104],fill='white',width=14);d.line([x+134,y+92,x+92,y+100,x+76,y+136],fill='white',width=14);bold(d,(x+368,y+96),'非常口',72,(20,150,70),'mm');text(d,(x+368,y+180),'EXIT',60,(20,150,70),'mm')
    x,y,a,b=bg('lockh',(238,238,234));bold(d,((x+a)/2,y+62),'コインロッカー  Coin Lockers',50,(40,60,140),'mm',1)
    for k,t in(('acc','EV'),('info','i'),('phone','WC')):x,y,a,b=bg(k,(44,74,150));bold(d,((x+a)/2,(y+b)/2),t,100,'white','mm')
    x,y,a,b=bg('taxi',(250,180,30));bold(d,((x+a)/2,(y+b)/2),'TAXI',62,(120,20,20),'mm')
    x,y,a,b=bg('plate',(30,120,60));bold(d,((x+a)/2,(y+b)/2),'新宿 5 12-34',30,'white','mm',1)
    x,y,a,b=bg('stairv',(252,252,252));d.rectangle([x,y,a,y+90],fill=(250,205,20));bold(d,((x+a)/2,y+46),'地上',64,K,'mm');arrow(d,(x+a)/2,y+170,58,-60,K)
    x,y,a,b=bg('bank',(250,250,250));d.rectangle([x+300,y,x+720,b],fill=(206,30,40));bold(d,(x+510,y+62),'エスカレーター',50,'white','mm');text(d,(x+30,y+62),'2F 連絡口',48,K);text(d,(x+750,y+62),'点検中',48,(180,30,30))
    for k in('flyer','flyer2'):
        x,y,a,b=bg(k,(232,228,220))
        for j in range(3):
            for i in range(4):u=x+14+i*124;v=y+12+j*162;c=[int(q) for q in rg.integers(90,240,3)];d.rectangle([u,v,u+110,v+148],fill=(252,252,252));d.rectangle([u,v,u+110,v+60],fill=tuple(c));[d.rectangle([u+10,v+74+q*16,u+96-int(rg.integers(30)),v+80+q*16],fill=(130,130,130)) for q in range(4)]
    x,y,a,b=bg('screen2',(20,40,60));bold(d,((x+a)/2,(y+b)/2),'改札 →',90,(150,230,255),'mm')
    x,y,a,b=bg('kiosk',(70,60,160));bold(d,((x+a)/2,y+150),'お土産',130,'white','mm');bold(d,((x+a)/2,y+320),'焼菓子・銘菓',64,(250,220,120),'mm')
    im.save(O+'atlas2.png')
def shutter():
    n=1024;y=np.arange(n)/n*24%1;h=np.where(y<.12,.35,np.where(y<.2,.7,1.))+.06*np.cos(y*6.28);a=(np.array([196,192,182.])[None,None]*h[:,None,None]*np.ones((1,n,1))+(noise(n,40)*4+noise(n,1)*1.5)[...,None]);save('shutter',a)
if __name__=='__main__':goods();signs2();shutter()
