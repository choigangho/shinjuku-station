"""고속버스터미널 구역의 그림을 전부 코드로 그린다. 사진을 잘라 쓰지 않는다. 회사, 가게 이름과 버스 도색, 편 시각표는 모두 지어낸 것."""
import sys,os
_D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_D,'../..'))
import numpy as np,importlib.util as iu
from PIL import Image,ImageDraw,ImageFont
from tex import bold,text,arrow,save,noise,G,O
from tex3 import land
_s=iu.spec_from_file_location('zt_tex',os.path.join(_D,'../terrace/tex.py'));T=iu.module_from_spec(_s);_s.loader.exec_module(T)
W_=H_=4096
P=lambda x,y,w,h:(x/W_,y/H_,(x+w)/W_,(y+h)/H_)
BAY=['A1','A2','A3','B4','B5','B6','C7','C8','C9','D10','D11','D12']
AC=dict(A=(238,118,34),B=(30,92,190),C=(34,168,74),D=(84,58,160))
AT=dict(tick=P(0,0,1800,300),count=P(1810,0,1800,300),yel=P(0,310,1800,240),yel2=P(1810,310,1800,240),navy=P(0,560,1800,240),navy2=P(1810,560,1800,240),info=P(0,810,1500,200),store=P(1510,810,1500,200),taxi=P(3020,810,900,200),
 arr3=P(0,1020,1500,200),wait=P(1510,1020,1500,200),wc=P(3020,1020,300,200),ev=P(3330,1020,300,200),mach=P(0,3500,420,560),mach2=P(430,3500,420,560),map=P(860,3500,700,560),scr=P(1570,3500,980,560),plate=P(2560,3500,560,560),notaxi=P(3130,3500,300,560),rule=P(3440,3500,560,560),
 fb=P(3640,1020,400,130),up4=P(2430,2900,1000,150),dn3=P(2430,3060,1000,150),dn2=P(2430,3220,1000,150),strip=P(2430,3380,1600,100))
for i,b in enumerate(BAY):AT[b]=P((i%6)*680,1230+(i//6)*250,670,240);AT['v'+b]=P(i*200,1740,190,640);AT['b'+b]=P((i%6)*400,2390+(i//6)*250,390,240);AT['f'+b]=P(2430+(i%6)*220,2390+(i//6)*170,210,160)
AT['dep']=P(0,2900,1200,590);AT['dep2']=P(1210,2900,1200,590)
K=(26,26,28);KF=T.KF
TOWN=['富士五湖','草津温泉','松本','長野','名古屋','京都','大阪','仙台','羽田空港','成田空港','箱根','伊香保','高山','金沢','新潟','甲府','飯田','白馬']
def board(d,x,y,w,h,r,n,t0):
    d.rectangle([x,y,x+w,y+h],fill=(10,22,60));d.rectangle([x,y,x+w,y+int(h*.12)],fill=(20,46,110));bold(d,(x+16,y+h*.06),'高速バスのご案内',int(h*.075),'white','lm',1)
    q=h*.88/n;t=t0
    for i in range(n):
        yy=y+h*.12+i*q;d.rectangle([x,yy,x+w,yy+q-3],fill=((16,34,86),(12,26,68))[i%2]);t+=int(r.integers(2,9))*5//5;s=int(q*.62);bold(d,(x+16,yy+q/2),'%d:%02d'%(t//60,t%60),s,(255,232,90),'lm',1);bold(d,(x+w*.20,yy+q/2),TOWN[int(r.integers(len(TOWN)))],s,'white','lm',1);text(d,(x+w*.60,yy+q/2),'%d便'%int(r.integers(11,97)*10+1),s,(210,220,240))
        b=BAY[int(r.integers(12))];d.rectangle([x+w*.80,yy+4,x+w*.90,yy+q-6],fill=AC[b[0]]);bold(d,(x+w*.85,yy+q/2),b,int(s*.8),'white','mm',1)
def atlas():
    im=Image.new('RGB',(W_,H_),(240,240,236));d=ImageDraw.Draw(im);r=np.random.default_rng(8)
    def bg(k,c):x,y,w,h=[round(q*4096) for q in(AT[k][0],AT[k][1],AT[k][2]-AT[k][0],AT[k][3]-AT[k][1])];d.rectangle([x-4,y-4,x+w+3,y+h+3],fill=c);return x,y,w,h
    BR=(58,40,30);YL=(250,200,20);KO=ImageFont.truetype(KF,46)
    for k,a,e in(('tick','自動券売機','Tickets'),('count','発券カウンター','Ticket Counter')):x,y,w,h=bg(k,BR);d.ellipse([x+90,y+50,x+150,y+110],fill='white');d.rounded_rectangle([x+70,y+120,x+170,y+250],20,fill='white');d.rectangle([x+210,y+70,x+290,y+250],outline='white',width=12);bold(d,(x+360,y+110),a,120,'white','lm',4);text(d,(x+364,y+230),e,76,'white')
    for k,a,e,ar in(('yel','JR線 新南改札 2F','JR Lines  New South Gate',180),('yel2','JR線 甲州街道改札 2F','JR Lines  Koshu-kaido Gate',0)):x,y,w,h=bg(k,YL);arrow(d,x+110,y+120,76,ar,K);bold(d,(x+230,y+84),a,96,K,'lm',3);text(d,(x+232,y+184),e,60,K)
    for k,a,e,ar in(('navy','高速バスのりば 4F','Highway Bus Departures  고속버스',-90),('navy2','タクシー・降車場 3F','Taxi / Bus Arrivals  택시',-90)):x,y,w,h=bg(k,(20,34,78));arrow(d,x+110,y+120,76,ar,'white');bold(d,(x+230,y+84),a,96,'white','lm',3);d.text((x+232,y+184),e,font=ImageFont.truetype(KF,56),fill='white',anchor='lm')
    x,y,w,h=bg('info',(28,28,30));bold(d,(x+60,y+100),'まちの観光案内所',92,'white','lm',2);text(d,(x+830,y+104),'Visitor Information',66,'white')
    x,y,w,h=bg('store',(250,250,248));d.rectangle([x,y,x+w,y+46],fill=(226,92,40));d.rectangle([x,y+h-34,x+w,y+h],fill=(30,70,140));bold(d,(x+w/2,y+106),'こまどり商店  KOMADORI',80,(226,92,40),'mm',3)
    x,y,w,h=bg('taxi',(250,250,248));bold(d,(x+60,y+78),'タクシーのりば',84,K,'lm',3);text(d,(x+62,y+160),'Taxi  택시' if 0 else 'Taxi Stand',56,K)
    x,y,w,h=bg('arr3',(250,250,248));bold(d,(x+60,y+74),'高速バス・空港バス 降車場',84,K,'lm',3);text(d,(x+62,y+158),'Arrivals only',58,K)
    x,y,w,h=bg('wait',(250,250,248));bold(d,(x+60,y+74),'待合室・発券所',84,K,'lm',3);text(d,(x+62,y+158),'Waiting Room / Bus Ticket',58,K)
    x,y,w,h=bg('wc',(30,70,170))
    for q in(90,210):d.ellipse([x+q-18,y+18,x+q+18,y+54],fill='white');d.polygon([(x+q-28,y+62),(x+q+28,y+62),(x+q+(14 if q<100 else 38),y+128),(x+q-(14 if q<100 else 38),y+128)],fill='white');d.rectangle([x+q-13,y+128,x+q+13,y+182],fill='white')
    x,y,w,h=bg('ev',(250,250,248));d.rectangle([x+24,y+30,x+160,y+170],outline=K,width=8);[d.ellipse([x+40+i*38,y+62,x+66+i*38,y+88],fill=K) for i in range(3)];[d.rectangle([x+42+i*38,y+94,x+64+i*38,y+146],fill=K) for i in range(3)];arrow(d,x+230,y+70,46,-90,K);arrow(d,x+230,y+140,46,90,K)
    x,y,w,h=bg('fb',(24,140,70));bold(d,(x+w/2,y+66),'非常口 EXIT',60,'white','mm',2)
    for k,a in(('up4','4F  高速バスのりば  Departures'),('dn3','3F  タクシー・降車場  Taxi'),('dn2','2F  JR線・南テラス  JR Lines')):x,y,w,h=bg(k,(250,250,248));arrow(d,x+70,y+76,52,-45 if k=='up4' else 45,K);bold(d,(x+140,y+76),a,54,K,'lm',2)
    x,y,w,h=bg('strip',(176,206,40));
    for i,b in enumerate(BAY):
        c=AC[b[0]];x,y,w,h=bg(b,c);bold(d,(x+w/2,y+126),b,200,'white','mm',10)
        x,y,w,h=bg('v'+b,c);bold(d,(x+w/2,y+110),'バス',56,'white','mm',2);bold(d,(x+w/2,y+300),b,104 if len(b)<3 else 80,'white','mm',5 if len(b)<3 else 3);text(d,(x+w/2,y+420),'Highway',38,'white','mm');text(d,(x+w/2,y+466),'Bus Stop',38,'white','mm')
        x,y,w,h=bg('b'+b,(12,14,18));d.rectangle([x+8,y+8,x+76,y+h-8],fill=c);bold(d,(x+42,y+h/2),b,40 if len(b)>2 else 48,'white','mm',2);t=600+int(r.integers(200))
        for j in range(3):yy=y+46+j*72;bold(d,(x+90,yy),'%d:%02d'%((t+j*25)//60,(t+j*25)%60),40,(255,210,60),'lm',1);bold(d,(x+212,yy),TOWN[(i*5+j)%18],36,'white','lm',1)
        x,y,w,h=bg('f'+b,c);bold(d,(x+w/2,y+58),b,76,'white','mm',3);text(d,(x+w/2,y+124),'のりば',34,'white','mm')
    for k,t0 in(('dep',560),('dep2',780)):x,y,w,h=bg(k,(8,14,30));[board(d,x+8+j*w//2,y+8,w//2-16,h-16,r,9,t0+j*70) for j in range(2)]
    for k,c in(('mach',(222,110,40)),('mach2',(120,70,50))):
        x,y,w,h=bg(k,(214,208,196));d.rectangle([x+20,y+16,x+w-20,y+70],fill=(150,190,230));d.rectangle([x+30,y+90,x+w-30,y+330],fill=c);d.rectangle([x+50,y+110,x+w-50,y+310],fill=(196,220,236));[d.rectangle([x+64+i*96,y+130+j*56,x+146+i*96,y+176+j*56],fill=((60,120,200),(240,240,240),(80,170,110))[(i+j)%3]) for i in range(3) for j in range(3)]
        d.rounded_rectangle([x+40,y+350,x+190,y+470],10,fill=(40,42,46));d.rounded_rectangle([x+210,y+360,x+380,y+420],10,fill=(60,62,66));d.ellipse([x+240,y+440,x+290,y+490],fill=(60,190,90));d.rectangle([x+60,y+500,x+w-60,y+530],fill=(60,60,62))
    x,y,w,h=bg('map',(250,249,242));d.rectangle([x,y,x+w,y+56],fill=(40,60,120));bold(d,(x+w/2,y+29),'フロア案内　Floor Map 4F',36,'white','mm',2);d.rounded_rectangle([x+40,y+110,x+470,y+430],40,fill=(206,210,212));d.rounded_rectangle([x+120,y+240,x+330,y+320],30,fill=(190,220,180));d.rectangle([x+490,y+90,x+600,y+470],fill=(196,214,90));d.rectangle([x+610,y+90,x+680,y+400],fill=(60,70,140))
    for i,b in enumerate(BAY):q=((120+i*110,440),(430,360-(i-3)*90),(390-(i-6)*120,84),(12,130+(i-9)*110))[i//3];d.rectangle([x+q[0],y+q[1],x+q[0]+58,y+q[1]+34],fill=AC[b[0]]);bold(d,(x+q[0]+29,y+q[1]+17),b,24,'white','mm',1)
    x,y,w,h=bg('scr',(20,40,80));q=Image.new('RGB',(980,560));land(ImageDraw.Draw(q),q,(0,0,980,560),1);im.paste(q,(x,y))
    x,y,w,h=bg('plate',(236,240,244));d.rectangle([x,y,x+w,y+90],fill=(30,70,160));bold(d,(x+w/2,y+46),'お知らせ',52,'white','mm',2);[d.line([x+30,y+130+i*40,x+30+int(r.integers(220,500)),y+130+i*40],fill=(70,72,80),width=9) for i in range(10)]
    x,y,w,h=bg('notaxi',(250,250,250));bold(d,(x+w/2,y+60),'バス専用',58,(30,60,140),'mm',2);d.ellipse([x+30,y+140,x+270,y+380],outline=(206,30,26),width=26);bold(d,(x+w/2,y+260),'TAXI',72,K,'mm',3);d.line([x+66,y+176,x+234,y+344],fill=(206,30,26),width=24);bold(d,(x+w/2,y+460),'停止位置',58,(30,60,140),'mm',2)
    x,y,w,h=bg('rule',(250,226,60));bold(d,(x+w/2,y+70),'柵から',90,(190,20,20),'mm',4);bold(d,(x+w/2,y+180),'乗り出さない',76,(190,20,20),'mm',4);[d.line([x+40,y+270+i*46,x+40+int(r.integers(220,460)),y+270+i*46],fill=(60,50,20),width=9) for i in range(5)]
    im.save(O+'zb_atlas.png')
def ceil_panel(name,base,n=1024,nx=2,ny=4,lc=(150,152,154),perf=False,lw=5):
    rg=np.random.default_rng(nx*9+ny);a=np.zeros((n,n,3))+np.array(base,float);w,h=n//nx,n//ny
    for j in range(ny):
        for i in range(nx):a[j*h:j*h+h,i*w:i*w+w]+=rg.normal(0,2.2)
    if perf:
        y,x=np.mgrid[:n,:n];m=((x%8<4)&(y%8<4));m&=((x%w>16)&(x%w<w-16)&(y%h>12)&(y%h<h-12));a-=m[...,None]*46.
    y,x=np.mgrid[:n,:n];m=((x%w<lw)|(y%h<lw))[...,None];a=a*(1-m)+np.array(lc)*m;save(name,a+(noise(n,2.)*1.5)[...,None])
def grid(name,n=1024):
    """대합실 천장: 60cm 정사각 판, 두 가지 결이 엇갈림. 한 장 2.4m"""
    rg=np.random.default_rng(3);a=np.zeros((n,n,3))+np.array((214,206,190),float);s=n//4;y,x=np.mgrid[:s,:s]
    for j in range(4):
        for i in range(4):
            t=np.sin((x if (i+j)%2 else y)/2.6)*3.5 if (i+j)%2 else rg.normal(0,1,(s,s))*2.6;a[j*s:j*s+s,i*s:i*s+s]+=(t+rg.normal(0,2.))[...,None]
    y,x=np.mgrid[:n,:n];m=((x%s<4)|(y%s<4))[...,None];save(name,a*(1-m)+np.array((168,160,146))*m)
def stone(name,base,n=2048):
    """대합실 바닥: 대리석 무늬의 베이지 바닥재(90cm 판)"""
    rg=np.random.default_rng(6);a=np.zeros((n,n,3));s=n//4
    for j in range(4):
        for i in range(4):
            g=rg.standard_normal((s,s)).astype('f4');v=G(g,(1.4,16) if (i+j)%2 else (16,1.4));v/=v.std();a[j*s:j*s+s,i*s:i*s+s]=np.array(base)+(v*4.5+rg.normal(0,2.2))[...,None]+(np.clip(v-2.1,0,2)*-34)[...,None]*np.array([1,.96,.9])
    y,x=np.mgrid[:n,:n];m=((x%s<3)|(y%s<3))[...,None];save(name,a*(1-m*.3)+np.array((120,110,92))*m*.3)
def woodp(name,base,n=1024):
    rg=np.random.default_rng(12);g=G(rg.standard_normal((n,n)).astype('f4'),(60,1.2),mode='wrap');g/=g.std();a=np.array(base)+(g*2.6)[...,None];y,x=np.mgrid[:n,:n];m=((x%(n//2)<4)|(y%(n//2)<4))[...,None];save(name,a*(1-m*.55))
def slats(name,base,n=512):
    y,x=np.mgrid[:n,:n];t=(x%(n//8))/(n//8);a=np.array(base)*np.where(t<.16,.35,np.where(t<.3,1.12,1.))[...,None];save(name,a+(noise(n,1.)*1.5)[...,None])
LIV=[((246,246,244),(236,92,30),(226,120,60)),((244,244,246),(200,24,44),(40,44,60)),((250,214,30),(20,120,70),(240,240,236)),((236,240,246),(30,80,170),(90,170,220))]
def bus(k):
    """버스 옆면(12 x 3.5m) 두 쪽과 앞뒤. 도색과 이름은 지어낸 것. 위 왼쪽부터 왼쪽 옆, 오른쪽 옆, 앞, 뒤"""
    c0,c1,c2=LIV[k];n=2048;im=Image.new('RGB',(n,n),c0);d=ImageDraw.Draw(im);q=n/12.;H=597
    for s in(0,1):
        y0=s*(H+3);Y=lambda z:y0+H-(z/3.5)*H;X=lambda m:(m if s==0 else 12-m)*q;R=lambda a,z0,b,z1,f:d.rectangle([min(X(a),X(b)),Y(z1),max(X(a),X(b)),Y(z0)],fill=f)
        d.polygon([(X(3.2),Y(.3)),(X(12),Y(.3)),(X(12),Y(2.2)),(X(9.6),Y(2.2)),(X(6.),Y(1.15)),(X(3.4),Y(.95))],fill=c1);d.polygon([(X(6.6),Y(1.15)),(X(10.2),Y(2.2)),(X(9.6),Y(2.2)),(X(6.),Y(1.15))],fill=c2);R(0,.3,12,.42,(60,62,66))
        R(1.55 if s==0 else .9,1.62,11.55,2.62,(30,36,42));R(.0,1.45,.9,2.75,(36,42,48))
        for i in range(7):a=1.75+i*1.38;R(a,1.68,a+1.28,2.56,(52+i%3*8,66+i%2*8,76));d.polygon([(X(a+.2),Y(1.68)),(X(a+.7),Y(2.56)),(X(a+1.),Y(2.56)),(X(a+.5),Y(1.68))],fill=(84,100,110))
        if s==0:R(.62,.42,1.46,2.72,(46,50,54));R(.70,.55,1.38,2.62,(78,92,100));R(1.03,.42,1.05,2.72,(20,20,22))
        for a in(3.6,5.0,6.4):d.rectangle([min(X(a),X(a+1.3)),Y(1.2),max(X(a),X(a+1.3)),Y(.5)],outline=tuple(int(v*.7) for v in c0),width=2)
        for a in(2.55,8.65):d.ellipse([X(a)-.62*q,Y(.5)-.62*q*1.0,X(a)+.62*q,Y(.5)+.62*q],fill=(18,18,20))
        R(0,2.9,12,2.93,tuple(int(v*.8) for v in c0));bold(d,((X(7.6)),Y(2.78)),('空と海バス','さくら路交通','こがね急行','みずうみ観光')[k],44,c1 if k!=2 else (20,120,70),'mm',2)
    y0=1200;S=700/2.6
    for s in(0,1):
        x0=20+s*760;Y=lambda z:y0+820-z*820/3.5;X=lambda m:x0+(m+1.3)*S;d.rectangle([x0,y0,x0+700,y0+820],fill=c0)
        if s==0:
            d.rounded_rectangle([X(-1.17),Y(2.78),X(1.17),Y(1.18)],30,fill=(26,32,38));d.polygon([(X(-.7),Y(1.25)),(X(-.2),Y(2.72)),(X(.2),Y(2.72)),(X(-.3),Y(1.25))],fill=(60,74,84));d.rectangle([X(-.72),Y(3.16),X(.72),Y(2.86)],fill=(14,14,14));bold(d,(X(0),Y(3.)),('空港','名古屋','富士五湖','長野')[k],58,(255,170,40),'mm',2);d.rectangle([X(-1.25),Y(1.05),X(1.25),Y(.62)],fill=c1)
            for a in(-1,1):d.rounded_rectangle([X(a*.92)-60,Y(.98),X(a*.92)+60,Y(.68)],14,fill=(236,240,244),outline=(60,60,60),width=4);d.ellipse([X(a*.8)-22,Y(.90)-2,X(a*.8)+22,Y(.90)+42],fill=(255,255,250))
            for a in(-.35,.35):d.line([X(a),Y(1.2),X(a+.5),Y(1.5)],fill=(10,10,10),width=8)
            d.rectangle([X(-1.25),Y(.5),X(1.25),Y(.3)],fill=(50,52,56));d.rectangle([X(-.24),Y(.6),X(.24),Y(.42)],fill=(240,240,236))
        else:
            d.rounded_rectangle([X(-1.),Y(2.75),X(1.),Y(1.75)],24,fill=(30,36,42));d.rectangle([X(-1.25),Y(1.5),X(1.25),Y(.5)],fill=c1);[d.rounded_rectangle([X(a*1.08)-22,Y(1.6),X(a*1.08)+22,Y(.9)],8,fill=(200,20,20)) for a in(-1,1)];d.rectangle([X(-.8),Y(1.3),X(.8),Y(.7)],fill=tuple(int(v*.6) for v in c1));d.rectangle([X(-1.25),Y(.5),X(1.25),Y(.3)],fill=(50,52,56));d.rectangle([X(-.24),Y(.64),X(.24),Y(.46)],fill=(240,240,236))
    save('zb_bus%d'%k,np.asarray(im).astype(float))
def tact(name,n=512):
    """선형 점자블록: 30cm 판에 길쭉한 돌기 넷"""
    h=n//2;y,x=np.mgrid[:n,:n];tx=(x%h)/h;ty=(y%h)/h;b=(np.abs((tx*4)%1-.5)<.17)&(np.abs(ty-.5)<.42);e=(np.abs((tx*4)%1-.5)<.24)&(np.abs(ty-.5)<.45);g=(tx<.012)|(ty<.012);a=np.zeros((n,n,3))+np.array((214,186,112.));a[e]=(168,142,78);a[b]=(236,212,142);a[g]=(140,122,76);save(name,a+(noise(n,1.5)*2.5)[...,None])
def yard(name,n=2048):
    rg=np.random.default_rng(2);a=np.zeros((n,n,3))+np.array((142,142,140),float)+(noise(n,1.)*9+noise(n,24)*4+noise(n,160)*6)[...,None];save(name,a)
if __name__=='__main__':
    if len(sys.argv)<2:
        T.tiles('zb_tile',((84,86,88),(80,82,84),(90,92,94),(158,156,150)),0,6,12,4,(50,52,54),2.5,.5,mix=(.42,.38,.17,.03));T.tiles('zb_tile3',((205,194,181),(199,187,174),(211,201,189),(192,180,167)),0,12,12,3,(150,140,129),2.5,.5,mix=(.42,.32,.18,.08));tact('zb_tact')
        T.tiles('zb_ddk',((96,97,98),(90,91,92),(102,103,104)),0,6,6,3,(66,66,66),2.)
        ceil_panel('zb_cpan',(226,227,226),1024,2,3);ceil_panel('zb_perf',(196,196,194),2048,2,4,(120,122,124),True);ceil_panel('zb_wpan',(228,229,228),1024,2,3,(170,172,174));ceil_panel('zb_cream',(226,214,190),1024,2,2,(176,162,138))
        grid('zb_grid');stone('zb_stone',(176,160,132));woodp('zb_wood',(196,158,110));slats('zb_slat',(196,198,200));yard('zb_yard');[bus(i) for i in range(4)]
    atlas();print('그림 완료')
