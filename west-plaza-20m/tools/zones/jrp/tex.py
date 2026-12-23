"""JR 15·16번선 승강장의 그림. 전부 코드로 그린다. 광고, 가게, 상품 이름은 모두 지어낸 것."""
import os,sys,json,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
from PIL import Image,ImageDraw
from tex import O,noise,save,nrm,bold,text,arrow
from scipy.ndimage import gaussian_filter as G
sys.path.insert(1,os.path.dirname(os.path.abspath(__file__)));from zp_atlas import W,H,A,W2,H2,A2
GR,YE,OR=(128,194,65),(255,212,0),(241,90,34);K=(28,28,30);YB=(252,196,16)
def atlas():
    im=Image.new('RGB',(W,H),(230,230,228));d=ImageDraw.Draw(im);r=np.random.default_rng(15)
    R=lambda k:[round(v) for v in(A[k][0]*W,A[k][1]*H,(A[k][2]-A[k][0])*W,(A[k][3]-A[k][1])*H)]
    def bg(k,c):x,y,w,h=R(k);d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    for k,L in(('sta',(('おおくぼ','Okubo'),('よよぎ','Yoyogi'))),('sta2',(('よよぎ','Yoyogi'),('おおくぼ','Okubo')))):                 # 보는 쪽에 따라 이웃 역의 좌우가 바뀐다
        x,y,w,h=bg(k,(248,249,250));d.rectangle([x,y+h*.62,x+w,y+h*.80],fill=(0,132,64));d.rectangle([x+w*.47,y+h*.62,x+w*.53,y+h*.80],fill=GR);bold(d,(x+w/2,y+104),'新 宿',150,K,'mm',3);text(d,(x+w/2,y+218),'しんじゅく',44,K,'mm');text(d,(x+w/2,y+h*.90),'Shinjuku',46,K,'mm')
        text(d,(x+40,y+h*.71),L[0][0],50,'white');text(d,(x+w-40,y+h*.71),L[1][0],50,'white','rm');text(d,(x+40,y+h*.90),L[0][1],36,K);text(d,(x+w-40,y+h*.90),L[1][1],36,K,'rm');d.rounded_rectangle([x+500,y+44,x+610,y+154],20,outline=K,width=8);bold(d,(x+555,y+100),'JY',50,K,'mm',1)
    for k,an,L in(('ex_n',-90,(('東口','East Exit'),('西口','West Exit'),('中央東口','Central East'),('中央西口','Central West'))),('ex_s',-90,(('南口','South Exit'),('東南口','Southeast'),('甲州街道','Koshu-kaido'),('新南口','New South')))):
        x,y,w,h=bg(k,YB);arrow(d,x+100,y+h/2,66,an,K)
        for i,(a,b) in enumerate(L):q=x+230+i*556;bold(d,(q,y+76),a,84,K,'lm',2);text(d,(q+2,y+156),b,40,K);d.line([(q-26,y+20),(q-26,y+h-20)],fill=(190,140,10),width=4)
    for k,c,l,e,t1,t2 in(('n15',GR,'山手線(外回り)','Yamanote Line','池袋・上野方面','for Ikebukuro, Ueno'),('n16',YE,'中央・総武線(各駅停車)','Chuo-Sobu Line','中野・三鷹方面','for Nakano, Mitaka'),('n13',YE,'中央・総武線(各駅停車)','Chuo-Sobu Line','千葉方面','for Chiba'),('n14',GR,'山手線(内回り)','Yamanote Line','渋谷・品川方面','for Shibuya, Shinagawa')):
        x,y,w,h=bg(k,(22,23,26));lf=k in('n15','n13');bold(d,(x+(86 if lf else w-86),y+h/2),k[1:],118,'white','mm',3);q=x+(190 if lf else 20);d.rectangle([q,y+22,q+16,y+h-22],fill=c)
        bold(d,(q+40,y+54),l,46,'white','lm',1);text(d,(q+42,y+98),e,30,(210,210,210));bold(d,(q+40,y+148),t1,48,c,'lm',1);text(d,(q+42,y+196),t2,30,(210,210,210))
    for k,an in(('dn',90),('up',-90)):
        x,y,w,h=bg(k,(250,250,250));arrow(d,x+90,y+h/2,64,an,K);s=x+180
        for a,b,c in((('お手洗い','Toilets',(60,90,190)),('中央線','Chuo Line',OR),('埼京線','Saikyo Line',(0,150,90))) if k=='dn' else (('南口','South Exit',(250,190,20)),('バスのりば','Bus Terminal',(250,190,20)),('小田急線','Odakyu Line',(0,110,190)))):
            d.rectangle([s,y+42,s+34,y+h-42],fill=c);bold(d,(s+52,y+76),a,62,K,'lm',2);text(d,(s+54,y+150),b,36,K);s+=400
        d.rectangle([x+w-420,y,x+w,y+h],fill=YB);bold(d,(x+w-390,y+76),('東口・西口' if k=='dn' else '東南口'),62,K,'lm',2);text(d,(x+w-388,y+150),('East / West Exit' if k=='dn' else 'Southeast'),36,K)
    for k,c,t,e in(('b15',GR,'15  山手線  池袋・上野方面','Yamanote Line'),('b16',YE,'16  中央・総武線  中野・三鷹方面','Chuo-Sobu Line')):x,y,w,h=bg(k,c);bold(d,(x+40,y+60),t,64,K,'lm',2);text(d,(x+150,y+122),e,36,K)
    x,y,w,h=bg('nosm',(250,250,250));d.ellipse([x+40,y+40,x+200,y+200],outline=(214,30,40),width=20);d.rectangle([x+70,y+112,x+170,y+128],fill=K);d.line([(x+66,y+66),(x+174,y+174)],fill=(214,30,40),width=18);bold(d,(x+w/2,y+250),'禁煙',48,(214,30,40),'mm',1)
    x,y,w,h=bg('danger',(250,250,248));bold(d,(x+w/2,y+70),'危険です!',80,(214,30,40),'mm',2);[bold(d,(x+w/2,y+150+i*44),t,34,(30,60,140),'mm',1) for i,t in enumerate(('柵によりかからないで','ください。','ご協力をお願いします'))]
    x,y,w,h=bg('emg',(250,250,250));d.rectangle([x+20,y+20,x+w-20,y+150],outline=(220,30,40),width=10);d.ellipse([x+70,y+56,x+130,y+116],fill=(220,30,40));[bold(d,(x+w/2,y+190+i*44),t,34,(220,30,40),'mm',1) for i,t in enumerate(('非常停止','ボタン'))];arrow(d,x+w/2,y+310,34,90,(220,30,40))
    x,y,w,h=bg('hira',(250,250,250));[bold(d,(x+w/2,y+70+i*92),t,84,K,'mm',2) for i,t in enumerate('しんじゅく')];d.rounded_rectangle([x+22,y+560,x+w-22,y+670],14,outline=GR,width=10);bold(d,(x+w/2,y+616),'JY17',40,K,'mm',1)
    x,y,w,h=bg('yel',(244,206,30));[bold(d,(x+w/2,y+60+i*74),t,56,K,'mm',1) for i,t in enumerate('西口東口方面')];arrow(d,x+w/2,y+600,56,-90,K)
    x,y,w,h=bg('kiosk',(150,196,30));bold(d,(x+w/2,y+108),'くだもの みどり屋',140,'white','mm',4);text(d,(x+w/2,y+214),'FRESH JUICE  MIDORIYA',54,(250,250,230),'mm')
    x,y,w,h=bg('menu',(252,250,240))
    for i in range(10):
        a,b=x+110+i%5*216,y+130+i//5*250;c=((240,150,20),(230,60,50),(140,190,50),(250,220,60),(150,60,130),(240,120,140),(120,60,30),(250,240,220),(90,170,120),(236,96,40))[i];d.polygon([(a-52,b-80),(a+52,b-80),(a+38,b+66),(a-38,b+66)],fill=c);d.ellipse([a-52,b-94,a+52,b-66],fill=tuple(min(255,v+40) for v in c));d.line([(a+10,b-80),(a+30,b-120)],fill=(230,230,230),width=8);bold(d,(a,b+96),f'{r.integers(20,42)*10}円',36,K,'mm',1)
    x,y,w,h=bg('clock',(196,226,40));d.ellipse([x+8,y+8,x+w-8,y+h-8],fill=(206,234,60),outline=K,width=5);[d.line([(x+100+78*np.sin(q),y+100-78*np.cos(q)),(x+100+90*np.sin(q),y+100-90*np.cos(q))],fill=K,width=6) for q in np.arange(12)*np.pi/6];d.line([(x+100,y+100),(x+60,y+76)],fill=K,width=11);d.line([(x+100,y+100),(x+132,y+36)],fill=K,width=8)
    x,y,w,h=bg('noti',(252,252,250));d.rectangle([x,y,x+w,y+120],fill=(206,34,40));bold(d,(x+w/2,y+60),'お知らせ',84,'white','mm',2);[bold(d,(x+w/2,y+190+i*70),t,46,K,'mm',1) for i,t in enumerate(('駅改良工事に伴い、','仮囲いを設置しています。'))]
    d.rectangle([x+230,y+350,x+670,y+560],outline=K,width=6);d.rectangle([x+330,y+400,x+600,y+510],fill=(225,225,225));text(d,(x+465,y+455),'工事用仮囲い',36,K,'mm');arrow(d,x+160,y+455,60,180,(240,180,20));arrow(d,x+740,y+455,60,0,(240,180,20));[bold(d,(x+w/2,y+640+i*84),t,60,(206,34,40),'mm',2) for i,t in enumerate(('階段のご利用は、','裏側へお回りください。'))]
    d.ellipse([x+400,y+800,x+440,y+840],fill=(40,60,120));d.ellipse([x+470,y+800,x+510,y+840],fill=(240,190,160))
    x,y,w,h=bg('bus',YB);arrow(d,x+110,y+h/2,80,180,K);bold(d,(x+260,y+94),'高速バスのりば',120,K,'lm',3);text(d,(x+264,y+196),'Highway Bus Terminal',56,K)
    x,y,w,h=bg('inside',(214,196,160))                                    # 옆 승강장 안쪽(창 너머로 보이는 것)
    for i in range(h):v=i/h;d.line([(x,y+i),(x+w,y+i)],fill=tuple(int(q) for q in(np.array([236,218,180])*(1-v)+np.array([170,150,120])*v)))
    for i in range(26):
        for j in range(3):a,b=x+50+i*100+j*30,y+40+j*46;d.ellipse([a-9+j*2,b-4,a+9-j*2,b+4],fill='white')
    d.rectangle([x,y+300,x+w,y+430],fill=(150,150,146));[d.rectangle([x+i*200+20,y+250,x+i*200+34,y+430],fill=(226,222,212)) for i in range(13)];[d.rectangle([x+i*330+60,y+262,x+i*330+240,y+300],fill=((246,246,246),(40,90,160),(250,200,60))[i%3]) for i in range(8)];d.rectangle([x,y+430,x+w,y+h],fill=(126,118,106));d.rectangle([x,y+426,x+w,y+440],fill=(240,190,30))
    x,y,w,h=bg('tm',(238,238,240));bold(d,(x+w/2,y+60),'時刻表',64,K,'mm',1)
    for i in range(19):yy=y+110+i*23;d.rectangle([x+20,yy,x+70,yy+18],fill=GR if i%2 else (90,150,40));[text(d,(x+90+q*42,yy+9),f'{(q*5+i*3)%60:02d}',18,K) for q in range(int(r.integers(6,11)))]
    AD=[((26,60,120),(240,240,250),'星降る温泉郷','HOSHIFURU ONSEN'),((236,226,206),(150,40,40),'手しごと陶器市','CERAMICS FAIR'),((190,30,40),(255,240,220),'炭火の丼 かがり','DONBURI KAGARI'),((230,238,246),(20,80,150),'冬の語学講座','WINTER LANGUAGES'),((40,42,46),(230,200,120),'時計店 ミナト','MINATO WATCHES'),((250,214,224),(120,40,90),'花の写真展','FLOWER PHOTOS'),((216,236,214),(30,110,60),'森の眼科','MORI EYE CLINIC'),((250,236,150),(60,50,40),'冬の文学全集','WINTER BOOKS')]
    for i,(c,t,a,b) in enumerate(AD):
        x,y,w,h=bg(f'ad{i}',c)
        for q in range(22):e=r.uniform(30,190);u,v=x+w*.42+r.uniform(0,.58)*(w-e*1.7),y+r.uniform(0,1)*(h-e);f=r.uniform(.15,.8);cc=tuple(int(c[j]*(1-f*.6)+t[j]*f*.6) for j in range(3));(d.ellipse if i%2 else d.rectangle)([u,v,u+e,v+e],fill=cc)
        bold(d,(x+44,y+h*.36),a,int(min(108,w*.62/len(a))),t,'lm',3);text(d,(x+48,y+h*.55),b,44,t);d.rectangle([x+44,y+h*.68,x+w*.44,y+h*.69],fill=t);text(d,(x+48,y+h*.80),('新宿駅より徒歩5分','毎日 10:00 - 20:00','ご予約受付中','冬のキャンペーン')[i%4],40,t)
    x,y,w,h=R('hazard');t=Image.new('RGB',(w+6,h+6),(236,234,226));q2=ImageDraw.Draw(t);[q2.polygon([(0,q*110),(w+6,q*110-130),(w+6,q*110-75),(0,q*110+55)],fill=(196,34,36)) for q in range(-1,8)];im.paste(t,(x-3,y-3))
    x,y,w,h=bg('timet',(248,248,248));d.rectangle([x,y,x+w,y+70],fill=(30,90,60));bold(d,(x+w/2,y+35),'乗車位置のご案内',44,'white','mm',1);[d.rounded_rectangle([x+30+i*84,y+130,x+104+i*84,y+210],8,fill=GR if i%3 else YE) for i in range(10)];[d.rectangle([x+30,y+260+i*40,x+w-40-r.uniform(0,300),y+274+i*40],fill=(150,150,150)) for i in range(8)]
    im.save(O+'z_jrp_atlas.png')
LINES={**{i:((0,150,90),'埼京線・湘南新宿ライン','Saikyo / Shonan-Shinjuku','','') for i in(1,2,3,4)},5:(OR,'特急・臨時','Ltd. Express','',''),6:(OR,'特急・臨時','Ltd. Express','',''),7:(OR,'中央線(快速)','Chuo Line (Rapid)','東京方面','for Tokyo'),8:(OR,'中央線(快速)','Chuo Line (Rapid)','東京方面','for Tokyo'),
 9:((60,80,180),'中央本線(特急)','Chuo Line Ltd. Express','松本・甲府方面','for Matsumoto, Kofu'),10:((60,80,180),'中央本線(特急)','Chuo Line Ltd. Express','松本・甲府方面','for Matsumoto, Kofu'),11:(OR,'中央線(快速)','Chuo Line (Rapid)','中野・三鷹方面','for Nakano, Mitaka'),12:(OR,'中央線(快速)','Chuo Line (Rapid)','中野・三鷹方面','for Nakano, Mitaka')}
def atlas2():
    im=Image.new('RGB',(W2,H2),(230,230,228));d=ImageDraw.Draw(im)
    def bg(k,c):a=A2[k];x,y,w,h=[round(v) for v in(a[0]*W2,a[1]*H2,(a[2]-a[0])*W2,(a[3]-a[1])*H2)];d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    for i,(c,l,e,t1,t2) in LINES.items():
        x,y,w,h=bg(f'n{i}',(22,23,26));lf=i%2==1;bold(d,(x+(96 if lf else w-96),y+h/2),str(i),118,'white','mm',3);q=x+(200 if lf else 20);d.rectangle([q,y+22,q+16,y+h-22],fill=c);bold(d,(q+40,y+54),l,46,'white','lm',1);text(d,(q+42,y+98),e,30,(210,210,210));bold(d,(q+40,y+148),t1,48,tuple(min(255,v+50) for v in c),'lm',1);text(d,(q+42,y+196),t2,30,(210,210,210))
        x,y,w,h=bg(f'b{i}',c);bold(d,(x+40,y+60),f'{i}  {l}  {t1}',56,'white','lm',2);text(d,(x+150,y+122),e,36,'white')
    x,y,w,h=bg('kiosk2',(0,150,170));bold(d,(x+w/2,y+100),'売店 あおぞら',150,'white','mm',4);text(d,(x+w/2,y+214),'AOZORA  STAND',54,(230,250,250),'mm')
    x,y,w,h=bg('o1112',OR);d.line([(x+w/2,y+10),(x+w/2,y+h-10)],fill='white',width=8)
    for q,n,al in((x+130,'12',1),(x+w-130,'11',-1)):bold(d,(q,y+h/2),n,190,'white','mm',5);s=x+290 if al>0 else x+w/2+50;bold(d,(s,y+90),'中央線(快速)',92,'white','lm',2);text(d,(s+4,y+190),'Chuo Line (Rapid)  for Nakano, Mitaka',44,'white')
    for k,L in(('sta3',(('なかの','Nakano'),('よつや','Yotsuya'))),('sta4',(('よつや','Yotsuya'),('なかの','Nakano')))):
        x,y,w,h=bg(k,(248,249,250));d.rectangle([x,y+h*.62,x+w,y+h*.80],fill=(0,132,64));d.rectangle([x+w*.47,y+h*.62,x+w*.53,y+h*.80],fill=OR);bold(d,(x+w/2,y+104),'新 宿',150,K,'mm',3);text(d,(x+w/2,y+218),'しんじゅく',44,K,'mm');text(d,(x+w/2,y+h*.90),'Shinjuku',46,K,'mm')
        text(d,(x+40,y+h*.71),L[0][0],50,'white');text(d,(x+w-40,y+h*.71),L[1][0],50,'white','rm');text(d,(x+40,y+h*.90),L[0][1],36,K);text(d,(x+w-40,y+h*.90),L[1][1],36,K,'rm');d.rounded_rectangle([x+500,y+44,x+610,y+154],20,outline=OR,width=10);bold(d,(x+555,y+100),'JC',50,K,'mm',1)
    x,y,w,h=bg('kiosk3',(196,238,206));bold(d,(x+w/2,y+100),'売店 わかば',130,(20,90,60),'mm',4);text(d,(x+w/2,y+210),'WAKABA  STAND',52,(20,90,60),'mm')
    x,y,w,h=bg('shop4',(222,96,30));bold(d,(x+w/2,y+100),'駅弁 ひので屋',130,'white','mm',4);text(d,(x+w/2,y+210),'HINODEYA  BENTO',52,'white','mm')
    x,y,w,h=bg('o910',(64,52,170));d.line([(x+w/2,y+10),(x+w/2,y+h-10)],fill='white',width=8)
    for q,n,al in((x+130,'10',1),(x+w-130,'9',-1)):bold(d,(q,y+h/2),n,180,'white','mm',5);s=x+290 if al>0 else x+w/2+50;bold(d,(s,y+90),'中央本線(特急)',88,'white','lm',2);text(d,(s+4,y+190),'Ltd. Express for Matsumoto, Kofu',44,'white')
    x,y,w,h=bg('room',(250,250,248));bold(d,(x+w/2,y+76),'待合室',96,K,'mm',3);text(d,(x+w/2,y+164),'Waiting Room',44,K,'mm')
    x,y,w,h=bg('staff',(60,62,66));bold(d,(x+w/2,y+76),'喫煙所',96,'white','mm',3);text(d,(x+w/2,y+164),'Smoking Area',44,'white','mm')
    x,y,w,h=bg('o78',OR);d.line([(x+w/2,y+10),(x+w/2,y+h-10)],fill='white',width=8)
    for q,n,al in((x+110,'8',1),(x+w-110,'7',-1)):bold(d,(q,y+h/2),n,170,'white','mm',5);s=x+230 if al>0 else x+w/2+50;bold(d,(s,y+74),'中央線(快速)  東京方面',76,'white','lm',2);text(d,(s+4,y+158),'Chuo Line (Rapid)  for Tokyo',44,'white')
    x,y,w,h=bg('ticket',(232,232,230));bold(d,(x+w/2,y+76),'特急券売機',92,(90,60,120),'mm',3);text(d,(x+w/2,y+160),'Ltd. Express Tickets',44,K,'mm')
    x,y,w,h=bg('lift',YB);bold(d,(x+w/2,y+60),'エレベーター  Elevator',64,K,'mm',2)
    x,y,w,h=bg('hira2',(250,250,250));d.rectangle([x,y,x+w,y+34],fill=OR);[bold(d,(x+w/2,y+90+i*92),t,84,K,'mm',2) for i,t in enumerate('しんじゅく')];d.rounded_rectangle([x+22,y+570,x+w-22,y+680],14,outline=OR,width=10);bold(d,(x+w/2,y+626),'JC05',40,K,'mm',1)
    x,y,w,h=bg('board',(84,88,92));[(bold(d,(x+24,y+48+i*78),t,50,'white','lm',1),d.line([(x+20,y+82+i*78),(x+w-20,y+82+i*78)],fill=(190,190,190),width=4)) for i,t in enumerate(('Bento','Sandwich','Drink','Onigiri','お弁当'))]
    x,y,w,h=bg('icons',(238,238,234));[(d.ellipse if i%2==0 else d.rectangle)([x+20+i*110,y+20,x+100+i*110,y+100],fill=c) for i,c in enumerate(((60,110,150),(200,70,60),(130,50,110),(60,90,140)))]
    x,y,w,h=bg('bus2',YB);bold(d,(x+w/2,y+60),'バスのりば',64,K,'mm',2);[arrow(d,x+90+i*130,y+170,50,180,K) for i in range(3)]
    im.save(O+'z_jrp_atlas2.png')
def tiles():
    n=1024;r=np.random.default_rng(3)
    a=np.array([92,94,98.])[None,None]+(noise(n,1)*7+noise(n,2.5)*4+noise(n,60)*3+(noise(n,1.4)>2.)*26)[...,None];save('z_jrp_floor',a);nrm('z_jrp_floor_n',noise(n,1.4)*.10+noise(n,60)*.6,1.)
    a=np.array([84,87,92.])[None,None]+(noise(n,1)*3+noise(n,50)*3)[...,None];y,x=np.mgrid[:n,:n];q=((x+y)//32%2==0)&(((x-y)%64)<14)&(((x+y)%32)<24);a[q]+=9                      # 임시 바닥: 무늬 강판
    for k in range(0,n,512):a[k:k+34]=a[k:k+34]*.35+np.array([150,150,148])*.65;a[:,k:k+34]=a[:,k:k+34]*.35+np.array([150,150,148])*.65
    save('z_jrp_plate',a);nrm('z_jrp_plate_n',G(q.astype('f4'),1.)*.5,1.)
    a=np.array([178,178,172.])[None,None]+(noise(n,1)*6+noise(n,40)*6)[...,None]                     # 승강장 끝: 줄 구멍 난 판(한 장 0.5m)
    for i in range(8):
        for j in range(4):y0,x0=i*128+30,j*256+18+(i%2)*0;a[y0:y0+44,x0:x0+216]=np.array([96,97,96])+noise(n,1)[y0:y0+44,x0:x0+216,None]*5
    a[:5]*=.55;a[:,:5]*=.55;save('z_jrp_perf',a);nrm('z_jrp_perf_n',G((a[...,0]>140).astype('f4'),1.5)*2,1.)
    a=np.array([172,174,177.])[None,None]+(noise(n,1)*6+noise(n,40)*4+(noise(n,1.4)>1.9)*-22)[...,None]                 # 7·8번선의 밝은 돌바닥(한 장 0.4m)
    for k in range(0,n,256):a[k:k+4]*=.72;a[:,k:k+4]*=.72
    save('z_jrp_tile',a);b=np.array([176,178,176.])[None,None]+(noise(n,60)*4)[...,None]+np.zeros((n,n,1));b[np.arange(n)%16<6]*=.60;b[:,np.arange(n)%256<6]*=.7;b[:70]=np.array([150,152,150.]);b[78:150]=np.array([70,80,90.])+(noise(n,30)[78:150]*8)[...,None];save('z_jrp_louv',b);a=np.array([208,208,205.])[None,None]+(noise(n,60)*3)[...,None]+np.zeros((n,n,1));a[:,np.arange(n)%64<7]*=.72;save('z_jrp_ceil',a)
    n=512;a=np.array([222,170,34.])[None,None]+(noise(n,1)*5+noise(n,30)*9)[...,None];y,x=np.mgrid[:n,:n];h=np.zeros((n,n),'f4')
    for i in range(6):
        for j in range(6):h=np.maximum(h,np.clip((26-np.hypot(x-(j+.5)*n/6,y-(i+.5)*n/6))/8,0,1))
    a+=(h*22-G(h,5,mode='wrap')*16)[...,None];a[:4]*=.6;a[:,:4]*=.6;save('z_jrp_tac',a);nrm('z_jrp_tac_n',h*3,1.)
    n=1024;v=G(r.standard_normal((n,n)),2.2,mode='wrap');v/=v.std();e=G(r.standard_normal((n,n)),5,mode='wrap');e/=e.std();a=np.array([118,110,100.])[None,None]+(v*24+e*10+noise(n,1)*8)[...,None]*np.array([1,.97,.92]);save('z_jrp_ballast',a)
    a=np.array([112,108,102.])[None,None]+np.zeros((n,n,1));a=a+(np.cos(np.arange(n)/n*2*np.pi*16)*26)[None,:,None]+(noise(n,30)*6+noise(n,2)*4)[...,None];a+=np.array([-16,-24,-34])*np.clip(noise(n,24)-1.,0,1)[...,None];save('z_jrp_corr',a)
    a=np.array([190,180,160.])[None,None]+(noise(n,2)*3+noise(n,70)*6+G(r.standard_normal((n,n)),(60,2),mode='wrap')*60)[...,None];a[:4]*=.7;a[:,:4]*=.7;save('z_jrp_wall',a)
    a=np.array([150,146,138.])[None,None]+(noise(n,2)*4+noise(n,60)*7)[...,None];[a.__setitem__((slice(i*128,i*128+5),slice(None)),a[i*128:i*128+5]*.6) for i in range(8)]
    for i in range(8):o=128*(i%2);[a.__setitem__((slice(i*128,i*128+128),slice(o+j*256,o+j*256+5)),a[i*128:i*128+128,o+j*256:o+j*256+5]*.65) for j in range(4)]
    save('z_jrp_block',a)
    a=np.array([196,192,184.])[None,None]+(noise(n,60)*4+noise(n,2)*2)[...,None]                     # 먼 건물 벽: 창 줄
    for i in range(8):
        for j in range(8):y0,x0=i*128+36,j*128+16;c=r.uniform(.5,1.);a[y0:y0+64,x0:x0+96]=np.array([92,106,120])*c+np.linspace(26,0,64)[:,None,None]
    save('z_jrp_bldg',a)
    a=np.array([226,232,238.])[None,None]+(np.cos(np.arange(n)/n*2*np.pi*16)*13)[None,:,None]+(noise(n,40)*7+noise(n,3)*3)[...,None];a[:26]*=.55;a[n//2:n//2+26]*=.55;save('z_jrp_skl',a)   # 반투명 골판 천창
def mats():
    def m(tint,albedo,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.,**k):return dict(tex=tex,tint=list(tint),albedo=list(albedo),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
    Z='z_jrp_';M=dict(zp_floor=m((.95,.95,.95),(.11,.115,.12),Z+'floor',gloss=.75,blur=3,planar=1,blur_px=.35,bump=.05),zp_plate=m((.95,.95,.95),(.12,.125,.13),Z+'plate',gloss=.7,blur=3,planar=1,blur_px=.30,bump=.04),zp_perf=m((.95,.95,.95),(.36,.36,.34),Z+'perf',gloss=.4),zp_tac=m((1,1,1),(.70,.40,.02),Z+'tac',gloss=.4),
     zp_ballast=m((.95,.95,.95),(.17,.15,.125),Z+'ballast',gloss=.05),zp_corr=m((.80,.77,.72),(.12,.11,.09),Z+'corr',gloss=.15),zp_wall=m((1.04,1.0,.92),(.50,.45,.35),Z+'wall',gloss=.2),zp_block=m((.9,.9,.9),(.27,.25,.22),Z+'block',gloss=.1),zp_bldg=m((1,1,1),(.45,.43,.40),Z+'bldg',gloss=.2),
     zp_at=m((1,1,1),(.5,.48,.45),Z+'atlas',gloss=.35),zp_lit=m((1,1,1),(.1,.1,.1),Z+'atlas',1.,(1.1,1.08,1.),.5,.04,2.5),zp_at2=m((1,1,1),(.5,.48,.45),Z+'atlas2',gloss=.35),zp_lit2=m((1,1,1),(.1,.1,.1),Z+'atlas2',1.,(1.1,1.08,1.),.5,.04,2.5),zp_teal=m((.05,.52,.58),(.01,.23,.29),gloss=.4),zp_navy=m((.16,.26,.62),(.025,.055,.34),gloss=.5),zp_tile=m((.95,.95,.95),(.37,.38,.395),Z+'tile',gloss=.55,blur=3),zp_ceil=m((1,1,1),(.60,.60,.58),Z+'ceil',gloss=.3),zp_corr2=m((.80,.80,.79),(.40,.40,.39),Z+'ceil',gloss=.2),zp_louv=m((1,1,1),(.40,.41,.40),Z+'louv',gloss=.2),zp_slate=m((.33,.36,.44),(.09,.105,.16),gloss=.6),zp_bench=m((.66,.29,.13),(.39,.068,.015),gloss=.4),zp_tarp=m((.45,.46,.45),(.17,.18,.17),gloss=.1),zp_pink=m((.76,.66,.60),(.54,.39,.32),gloss=.3),zp_orange=m((.90,.36,.12),(.78,.11,.013),gloss=.5),zp_dim=m((1,1,1),(.2,.2,.2),Z+'atlas',.55,(.9,.8,.62),.4),
     zp_beam=m((.60,.55,.44),(.32,.27,.18),gloss=.3),zp_col=m((.80,.76,.66),(.60,.54,.41),gloss=.35),zp_steel=m((.62,.63,.64),(.35,.36,.37),gloss=.9,f0=.35,blur=2.5),zp_dark=m((.09,.09,.095),(.02,.02,.02),gloss=.4),zp_rust=m((.34,.23,.16),(.09,.045,.025),gloss=.2),zp_rail=m((.60,.60,.60),(.33,.33,.33),gloss=.9,f0=.4,blur=2.5),
     zp_sleep=m((.50,.48,.45),(.21,.195,.17),gloss=.1),zp_conc=m((.60,.59,.56),(.32,.31,.28),gloss=.15),zp_white=m((.88,.88,.86),(.76,.76,.73),gloss=.4),zp_red=m((.72,.12,.10),(.48,.015,.01),gloss=.3),zp_mark=m((.86,.86,.84),(.70,.70,.68),gloss=.2),zp_ymark=m((.88,.76,.16),(.74,.54,.02),gloss=.2),zp_green=m((.16,.40,.24),(.02,.13,.05),gloss=.4),zp_lime=m((.58,.76,.12),(.29,.54,.015),gloss=.4),
     zp_stone=m((.60,.52,.43),(.32,.23,.155),gloss=.4),zp_step=m((.56,.56,.57),(.27,.27,.275),gloss=.3),zp_bronze=m((.20,.17,.14),(.035,.025,.02),gloss=.6,blur=3),zp_glow=m((.97,.985,1.),(.1,.1,.1),emission=1.05,emit=(3.0,3.2,3.5)),zp_sky=m((.80,.86,.95),(0,0,0),emission=1.0,emit=(4.4,4.8,5.5)),zp_skl=m((1,1,1),(.1,.1,.1),Z+'skl',1.7,(5.5,5.9,6.4)),zp_blue=m((.10,.16,.52),(.012,.03,.23),gloss=.5),zp_shut=m((.75,.75,.74),(.5,.5,.5),'shutter',gloss=.35))
    for a in('floor','plate'):M['zp_'+a+'b']=dict(M['zp_'+a]);[M['zp_'+a+'b'].pop(q) for q in('planar','blur_px','bump')]
    json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0)
if __name__=='__main__':
    mats()
    if not os.path.exists(O+'z_jrp_atlas.png') or os.environ.get('RETEX'):atlas();tiles()
    if not os.path.exists(O+'z_jrp_atlas2.png') or os.environ.get('RETEX'):atlas2()
