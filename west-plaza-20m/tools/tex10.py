"""JR 중앙 통로와 중앙 동쪽 개찰구의 그림: atlas10.png. 광고와 가게는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise
from tex3 import land
W10,H10=4096,2560
P10=lambda x,y,w,h:(x/W10,y/H10,(x+w)/W10,(y+h)/H10)
A10=dict(ce=P10(0,0,1280,220),nums=P10(1290,0,2000,220),odk=P10(3300,0,780,220),
 ce2=P10(0,230,1280,220),nums2=P10(1290,230,2000,220),dep=P10(0,460,1400,250),wc=P10(1410,460,700,250),stripe=P10(2120,460,120,900),clock=P10(3300,230,300,220),
 v12=P10(2250,460,230,900),v34=P10(2490,460,230,900),n7=P10(2730,460,330,440),n8=P10(3070,460,330,440),b56=P10(0,720,640,640),b34=P10(650,720,460,640),bb=P10(1120,720,990,640),
 gate=P10(3410,460,430,520),arr=P10(2730,910,670,450),chg=P10(3410,990,400,560),mint=P10(0,1370,620,900),food=P10(630,1370,880,900),phone=P10(1520,1370,1300,440),face=P10(1520,1820,420,560),
 sak=P10(1950,1820,840,560),night=P10(2830,1370,570,560),guide=P10(3410,1560,400,640),yi=P10(2830,1940,570,560),curt=P10(3820,990,270,400),people=P10(3820,1400,270,400))
LC={'1·2':(0,150,110),'3·4':(0,150,110),'4':(240,110,30),'5·6':(40,70,190),'7·8':(240,80,30),'9·10':(40,80,200),'11·12':(220,40,40),'13':(240,190,20),'14':(130,190,40),'15':(130,190,40),'16':(240,200,20)}
def atlas():
    im=Image.new('RGB',(W10,H10),(236,236,232));d=ImageDraw.Draw(im);K=(24,24,26);Y=(252,196,16);r=np.random.default_rng(10);D=(26,34,33)
    B=lambda k:[round(q) for q in(A10[k][0]*W10,A10[k][1]*H10,(A10[k][2]-A10[k][0])*W10,(A10[k][3]-A10[k][1])*H10)]
    def bg(k,c=(248,248,246)):x,y,w,h=B(k);d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    def scr(x,y,n,m,w,c=(110,110,114),st=34):[d.line([x,y+i*st,x+w*.45+r.integers(int(w*.5)),y+i*st],fill=c,width=8) for i in range(n)]
    for k,ang in(('ce',-90),('ce2',180)):
        x,y,w,h=bg(k,Y);arrow(d,x+110,y+110,84,ang,K);bold(d,(x+240,y+80),'中央東口',112,K,'lm',3);text(d,(x+244,y+176),'Central East Exit',54,K);d.line([x+800,y+30,x+800,y+190],fill=K,width=4);[text(d,(x+830,y+52+i*58),t,42,K) for i,t in enumerate(('東口広場','バスのりば','タクシーのりば'))]
    for k,L,ang in(('nums',('1·2','3·4','5·6','7·8'),-90),('nums2',('9·10','11·12','13','14','15','16'),180)):
        x,y,w,h=bg(k);arrow(d,x+90,y+110,70,ang,K);q=x+200
        for t in L:d.rectangle([q,y+30,q+36,y+190],fill=LC[t]);bold(d,(q+54,y+84),t,96,K,'lm',2);text(d,(q+56,y+168),'番線',38,K);q+=(60+66*len(t)+60 if k=='nums2' else (w-220)//len(L))
    x,y,w,h=bg('odk')
    for i,(t,c) in enumerate((('小田急線',(34,64,150)),('京王線',(196,30,60)))):d.rectangle([x,y+i*110,x+w,y+i*110+107],fill=c);arrow(d,x+80,y+54+i*110,54,180,'white');bold(d,(x+170,y+54+i*110),t,74,'white','lm',2);text(d,(x+500,y+58+i*110),('Odakyu Line','Keio Line')[i],38,'white')
    x,y,w,h=bg('dep',(46,48,52));bold(d,(x+40,y+40),'発車案内',46,'white','lm',2);text(d,(x+290,y+42),'Departures',38,(210,210,210));d.rectangle([x+14,y+78,x+w-14,y+h-14],fill=(12,12,13));bold(d,(x+60,y+160),'調整中',62,(236,170,50),'lm',1)
    x,y,w,h=bg('wc');bold(d,(x+60,y+90),'お手洗',88,K,'lm',2);text(d,(x+62,y+190),'Toilets',56,K);arrow(d,x+w-110,y+125,80,0,K)
    x,y,w,h=bg('stripe');q=Image.new('RGB',(w,h),(248,248,246));e=ImageDraw.Draw(q);[e.polygon([(0,i*150),(w,i*150-110),(w,i*150-35),(0,i*150+75)],fill=(20,150,90)) for i in range(0,8)];im.paste(q,(x,y))
    x,y,w,h=bg('clock',(40,130,60));d.rectangle([x+20,y+20,x+w-20,y+h-20],fill=(190,236,70));cx,cy=x+w//2,y+h//2;d.ellipse([cx-82,cy-82,cx+82,cy+82],outline=K,width=6);d.line([cx,cy,cx-50,cy-20],fill=K,width=12);d.line([cx,cy,cx+30,cy-62],fill=K,width=8)
    for k,t in(('v12','12'),('v34','34')):x,y,w,h=bg(k,D);bold(d,(x+w/2,y+300),t[0],190,'white','mm',4);d.ellipse([x+w/2-13,y+437,x+w/2+13,y+463],fill='white');bold(d,(x+w/2,y+600),t[1],190,'white','mm',4)
    for k in('7','8'):x,y,w,h=bg('n'+k,D);bold(d,(x+w/2,y+h/2),k,330,'white','mm',5)
    def board(k,L,sz):
        x,y,w,h=B(k)
        for t,yy in L:d.rectangle([x+40,y+yy,x+76,y+yy+int(sz*1.7)],fill=LC[t]);bold(d,(x+100,y+yy+sz*.5),t,sz,K,'lm',2);[text(d,(x+102,y+yy+sz*1.15+i*32),('for ','各停・快速 ')[i%2]+('Shibuya','Tokyo')[len(t)%2],26,(90,90,94)) for i in range(2)]
        arrow(d,x+w-90,y+80,80,-45,K)
    bg('b56');board('b56',(('5·6',60),),110);x,y,w,h=B('b56');[(d.rectangle([x+40,y+330+i*90,x+76,y+390+i*90],fill=(240,110,30)),scr(x+110,y+345+i*90,2,0,400)) for i in range(3)]
    bg('b34');board('b34',(('3·4',150),('4',400)),100)
    x,y,w,h=bg('bb');d.line([x+w//2-60,y,x+w//2-60,y+h],fill=(150,150,154),width=8);bold(d,(x+130,y+170),'5·6',84,K,'lm',2);d.rectangle([x+80,y+120,x+112,y+260],fill=LC['5·6']);scr(x+90,y+330,7,0,280);arrow(d,x+90,y+60,60,180,K);arrow(d,x+w-90,y+60,60,-45,K)
    for i,t in enumerate(('9·10','11·12','13','16','14','15')):yy=y+120+i*84;d.rectangle([x+490,y+120+i*84,x+522,yy+66],fill=LC[t]);bold(d,(x+540,yy+34),t,60,K,'lm',2);scr(x+740,yy+20,2,0,200,st=28)
    x,y,w,h=bg('gate',(40,160,60));bold(d,(x+w/2,y+80),'新宿駅',84,'white','mm',3);text(d,(x+w/2,y+150),'Shinjuku Station',40,'white','mm');bold(d,(x+w/2,y+250),'中央東口',88,'white','mm',3);text(d,(x+w/2,y+330),'Central East Entrance',36,'white','mm');[d.line([x+90+i*20,y+396+i*44,x+w-90-i*20,y+396+i*44],fill=(210,240,214),width=9) for i in range(2)]
    x,y,w,h=bg('arr',(240,240,238))
    for i,t in enumerate(('中央東口','東口')):d.rectangle([x+10,y+10+i*222,x+w-10,y+214+i*222],fill=(250,210,30),outline=K,width=12);arrow(d,x+140,y+112+i*222,110,180+(45 if i==0 else 0),(220,30,30));bold(d,(x+w-40,y+112+i*222),t,112,K,'rm',5)
    x,y,w,h=bg('chg');bold(d,(x+w/2,y+70),'チャージ',84,K,'mm',3);d.rectangle([x+20,y+130,x+250,y+220],fill=Y);bold(d,(x+135,y+175),'精算機',58,K,'mm',2);d.rectangle([x+280,y+130,x+380,y+250],fill=(240,220,30),outline=K,width=6);d.polygon([(x+20,y+280),(x+300,y+280),(x+300,y+250),(x+380,y+305),(x+300,y+360),(x+300,y+330),(x+20,y+330)],fill=(220,30,40));q=Image.new('RGB',(800,340));land(ImageDraw.Draw(q),q,(0,0,800,340),1);im.paste(q.resize((w-40,170)),(x+20,y+376))
    x,y,w,h=bg('mint',(176,226,206));d.rounded_rectangle([x+50,y+50,x+w-50,y+430],40,fill=(238,248,240));scr(x+100,y+110,8,0,420,(60,120,110),36);[d.ellipse([x+90+i*150,y+230,x+170+i*150,y+310],outline=(60,140,120),width=8) for i in range(3)];cx,cy=x+w//2,y+600;d.ellipse([cx-120,cy-120,cx+120,cy+120],fill='white',outline=(20,110,90),width=16);d.line([cx-50,cy,cx-10,cy+44,cx+64,cy-50],fill=(20,150,100),width=24);[d.line([cx+s*110,cy+40,cx+s*180,cy-20],fill=(20,110,90),width=16) for s in(-1,1)];[d.line([cx+s*50,cy+110,cx+s*60,cy+190],fill=(20,110,90),width=16) for s in(-1,1)];bold(d,(x+w/2,y+850),'すすむ確認キャンペーン',42,(20,80,70),'mm',2)
    x,y,w,h=bg('food',(240,236,226))
    for i in range(4):
        for j in range(3):
            a,b=x+12+i*217,y+12+j*230;c=((200,60,40),(236,170,50),(90,140,60),(150,90,50),(230,120,130),(60,70,80))[(i*2+j*3)%6];d.rectangle([a,b,a+206,b+220],fill=c);d.ellipse([a+20,b+30,a+186,b+190],fill=(246,244,238));[d.ellipse([p-22,q-18,p+22,q+18],fill=((214,120,40),(100,150,60),(200,60,40),(240,210,120))[t%4]) for t,(p,q) in enumerate(zip(a+103+r.integers(-52,52,9),b+110+r.integers(-46,46,9)))]
    bold(d,(x+w/2,y+800),'駅ごはん あちこち',72,K,'mm',3)
    x,y,w,h=bg('phone',(22,26,42));d.polygon([(x+80,y+300),(x+480,y+90),(x+600,y+150),(x+200,y+380)],fill=(44,54,84));d.line([x+80,y+300,x+480,y+90],fill=(120,150,210),width=5);bold(d,(x+700,y+130),'まよわない、',62,'white','lm',2);bold(d,(x+700,y+215),'ちいさな手帳。',62,'white','lm',2);scr(x+704,y+300,3,0,480,(130,136,160));d.line([x+650,y,x+650,y+h],fill=(70,76,96),width=4)
    x,y,w,h=bg('face',(28,92,150));d.ellipse([x+90,y+70,x+330,y+400],fill=(230,236,240));[d.ellipse([a-24,y+190,a+24,y+230],fill=K) for a in(x+160,x+260)];d.ellipse([x+160,y+270,x+260,y+370],fill=(20,24,30));d.rectangle([x,y+450,x+w,y+h],fill=(200,40,50));bold(d,(x+w/2,y+505),'ちかん 110番',50,'white','mm',2)
    for k,i,t in(('sak',1,'春の川べり'),('night',2,'港のあかり')):x,y,w,h=B(k);q=Image.new('RGB',(900,600));land(ImageDraw.Draw(q),q,(0,0,900,600),i);im.paste(q.resize((w,h)),(x,y))
    x,y,w,h=B('sak');[d.ellipse([a-c,b-c,a+c,b+c],fill=(238-int(q)%30,150+int(q)%50,186)) for a,b,c,q in zip(x+20+r.integers(0,w-40,420),y+16+(r.random(420)**1.6*h*.6),r.integers(5,16,420),r.integers(0,99,420))]
    x,y,w,h=bg('guide',(30,140,80));bold(d,(x+w/2,y+66),'ご案内',72,'white','mm',3);d.rectangle([x+20,y+130,x+w-20,y+h-20],fill=(250,248,238));bold(d,(x+w/2,y+180),'工事に伴う通路の変更',32,(220,90,30),'mm',1);[d.rectangle([x+50+i%4*80,y+230+i//4*110,x+110+i%4*80,y+310+i//4*110],outline=(230,120,40),width=5) for i in range(12)];d.line([x+60,y+580,x+340,y+580],fill=(240,190,40),width=16)
    x,y,w,h=bg('yi',(244,196,40));bold(d,(x+w/2,y+60),'のりば案内',64,K,'mm',2);[(d.rectangle([x+30+i%2*270,y+120+i//2*70,x+76+i%2*270,y+170+i//2*70],fill=list(LC.values())[i%11]),d.line([x+90+i%2*270,y+146+i//2*70,x+170+i%2*270+r.integers(80),y+146+i//2*70],fill=(80,60,10),width=10)) for i in range(12)]
    x,y,w,h=bg('curt',(34,36,42));bold(d,(x+w/2,y+70),'布の仕立て',44,'white','mm',1);bold(d,(x+w/2,y+180),'1窓 700',50,'white','mm',2);scr(x+30,y+270,3,0,210,(160,160,166));bold(d,(x+w/2,y+370),'糸と窓',34,(220,120,120),'mm',1)
    x,y,w,h=B('people');q=Image.new('RGB',(600,800));land(ImageDraw.Draw(q),q,(0,0,600,800),0);im.paste(q.resize((w,h)),(x,y))
    im.save(O+'atlas10.png')
def wall(n=1024):
    """흰 철판 벽: 1m 폭 두 장, 가는 이음매"""
    a=np.array([233,234,236.])+np.zeros((n,n,3))+(noise(n,90)*1.6)[...,None];x=np.arange(n)/n*2;f=np.mod(x+.5,1);a*=(1-.55*np.exp(-(np.minimum(f,1-f)/.005)**2))[None,:,None];save('j10wall',a)
if __name__=='__main__':atlas();wall()
