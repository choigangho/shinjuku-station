"""서쪽 지하광장 남쪽(plaza_W4)의 그림. 모두 코드로 그린다. 광고와 문구는 지어낸 것이고 상표나 상호는 넣지 않는다(사진을 따라 그리거나 잘라 쓰지 않음).
p4_at 광고·안내 묶음, p4_brick(+_n) 계단 벽의 길이가 제각각인 벽돌, p4_cone 등 갓의 안쪽(등 가까이는 밝고 테두리는 짙은 초록)"""
import numpy as np,os,sys,json
from PIL import Image,ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE+'/../plazaW3',HERE+'/../..']
import tex_w3 as T
from tex_w3 import noise,save,nrm,G,grad,O
from tex import text,bold,arrow
R=np.random.default_rng(404)
def brick():
    """2m x 2m. 벽돌 높이 7.7cm(26단), 길이 12~34cm가 섞이고 가끔 두 단을 쓰는 돌이 낀다 [추정: 사진의 모양]"""
    n=1024;rows=26;ye=np.linspace(0,n,rows+1).astype(int);a=np.zeros((n,n,3),'f4');h=np.zeros((n,n),'f4');mo=np.zeros((n,n),'f4');C=np.array([(150,116,82),(172,140,102),(128,92,64),(196,168,128),(104,78,60),(160,122,84),(182,152,112),(84,68,58),(140,104,74)],'f4');W=[.20,.18,.14,.12,.07,.12,.09,.03,.05]
    for r in range(rows):
        x=int(R.integers(0,90));s=x
        while x<s+n:
            w=int(R.integers(62,175));w=n+s-x if n+s-x<w+50 else w;xs=(np.arange(x,x+w))%n;ys=np.arange(ye[r],ye[r+1]);c=C[R.choice(len(C),p=W)]*(1+R.normal(0,.05));a[np.ix_(ys,xs)]=c;h[np.ix_(ys,xs)]=1+R.normal(0,.18)
            mo[np.ix_(ys,(x+np.arange(-2,2))%n)]=1;x+=w
        mo[(ye[r]+np.arange(-2,2))%n]=1
    a+=(noise(n,1.1)*7+noise(n,5)*6+noise(n,40)*3)[...,None];m=G(mo,1.,mode='wrap');m=np.clip(m*1.5,0,1);a=a*(1-m[...,None])+np.array([112,102,88.])*m[...,None];save('p4_brick',a);nrm('p4_brick_n',G(h*(1-m),1.1,mode='wrap')*1.6+noise(n,1.4)*.10,1.0)
def cone():
    """세로만 뜻이 있다(갓의 uv는 v=-높이). v=-2.90(테두리)에서 -3.03(등)으로 갈수록 밝다"""
    n=512;v=(np.arange(n)+.5)/n;z=np.where(v>.5,1-v,-v)+3.;t=np.clip((z-2.90)/.115,0,1)                 # 그림의 v는 1m마다 되풀이: -2.90 -> .10, -3.03 -> .97
    e=t**1.5;c=np.stack([np.interp(e,[0,.25,.6,1],q) for q in((84,130,196,250),(134,178,226,255),(74,120,186,244))],-1)[:,None].repeat(16,1);save('p4_cone',c)
AT={};W,Hh=4096,3328;im=Image.new('RGB',(W,Hh),(240,240,238));d=ImageDraw.Draw(im);K=(28,28,32);SKY=np.zeros(W,int)
def slot(k,w,h):
    best=min((int(SKY[x:x+w+4].max()),x) for x in range(0,W-w-3,2));y,x=best;SKY[x:x+w+4]=y+h+4;x+=2;y+=2;assert y+h<Hh,k;AT[k]=(x/W,y/Hh,(x+w)/W,(y+h)/Hh);return x,y
def put(k,q):x,y=slot(k,*q.size);im.paste(q,(x,y))
def ridge(e,w,h,y0,a,c,seed,k=5):
    q=np.random.default_rng(seed);x=np.linspace(0,1,w//4+1);y=sum(a/(i+1)**.9*np.sin(x*(3+i*4.1)*k/3+q.random()*6.28) for i in range(k));e.polygon([(0,h)]+[(int(u*w),y0+v) for u,v in zip(x,y)]+[(w,h)],fill=c)
def glow(q,pts):
    a=np.zeros((q.size[1]//4,q.size[0]//4,3),'f4')
    for x,y,s,c in pts:
        yy,xx=np.ogrid[:a.shape[0],:a.shape[1]];a+=np.exp(-((xx-x/4)**2+(yy-y/4)**2)/(2*(s/4)**2))[...,None]*np.array(c,'f4')
    g=np.asarray(Image.fromarray(np.clip(a,0,255).astype('u1')).resize(q.size,Image.BICUBIC)).astype('f4');b=np.asarray(q).astype('f4');return Image.fromarray(np.clip(255-(255-b)*(255-g)/255,0,255).astype('u1'))
def columns():
    """기둥 광고 여덟(676x690). 켜진 판이라 옅은 색은 하얗게 날아가므로 진하게 그린다"""
    w,h=676,690
    q=grad(w,h,(10,18,56),(58,44,96));e=ImageDraw.Draw(q);ridge(e,w,h,560,16,(14,16,34),1)                      # 겨울 등불 길
    P=[]
    for s in(-1,1):
        for i in range(5):
            t=(i+1)/5;x=w/2+s*(60+250*t);y=560+60*t;H_=150+240*t;e.line([(x,y),(x,y-H_*.5)],fill=(30,22,30),width=int(4+8*t))
            for k in range(int(60+90*t)):a=R.random()*6.28;r=R.random()**.5;px,py=x+np.cos(a)*r*H_*.30,y-H_*.72+np.sin(a)*r*H_*.40;z=1.5+2.2*t;e.ellipse([px-z,py-z,px+z,py+z],fill=(255,226,150))
            P.append((x,y-H_*.7,H_*.32,(120,84,30)))
    q=glow(q,P);e=ImageDraw.Draw(q);bold(e,(w/2,80),'冬のひかり、',66,'white','mm',2);bold(e,(w/2,162),'見にいこう。',66,'white','mm',2);text(e,(w/2,650),'11.20 – 2.14  日没から 22:00',30,(255,226,150),'mm');put('c0',q)
    q=grad(w,h,(150,190,220),(236,240,244));e=ImageDraw.Draw(q)                                                # 눈 오는 온천
    for y0,a,c,s in((330,60,(120,150,176),3),(420,44,(84,112,130),4),(500,30,(52,76,86),5)):ridge(e,w,h,y0,a,c,s)
    e.ellipse([90,500,590,690],fill=(70,96,104));e.ellipse([112,512,568,680],fill=(150,196,204))
    for k in range(40):a=k*np.pi/20;x,y=w/2+250*np.cos(a),595+95*np.sin(a);z=22+R.random()*16;e.ellipse([x-z,y-z*.7,x+z,y+z*.7],fill=(96+R.integers(40),)*3);e.ellipse([x-z*.8,y-z*.8,x+z*.8,y+z*.05],fill=(240,244,248))
    q=glow(q,[(w/2+dx,470-dy,50,(70,70,74)) for dx,dy in((-90,0),(20,40),(110,10),(60,110),(-40,120))]);e=ImageDraw.Draw(q)
    for k in range(170):x,y,z=R.random()*w,R.random()*h,1+R.random()*4;e.ellipse([x-z,y-z,x+z,y+z],fill='white')
    bold(e,(44,90),'雪の日は、',72,(24,44,76),'lm',2);bold(e,(44,180),'湯の日。',72,(24,44,76),'lm',2);put('c1',q)
    q=Image.new('RGB',(w,h),(232,180,52));e=ImageDraw.Draw(q)                                                # 아침 책
    e.polygon([(120,470),(338,430),(338,250),(120,290)],fill=(250,246,234));e.polygon([(556,470),(338,430),(338,250),(556,290)],fill=(236,230,214));[e.line([(146,320+i*22),(312,290+i*22)],fill=(150,140,124),width=5) for i in range(6)];[e.line([(364,290+i*22),(530,320+i*22)],fill=(150,140,124),width=5) for i in range(6)];e.polygon([(120,470),(338,430),(556,470),(556,490),(338,450),(120,490)],fill=(150,60,40))
    e.ellipse([470,120,560,210],fill=(250,246,234));bold(e,(44,90),'朝の一冊、',70,(74,40,24),'lm',2);bold(e,(44,176),'ひと駅ぶん。',70,(74,40,24),'lm',2);e.rectangle([0,580,w,h],fill=(150,60,40));bold(e,(w/2,634),'読書週間  駅の本棚',46,(250,240,214),'mm');put('c2',q)
    q=grad(w,h,(224,70,50),(240,130,70));e=ImageDraw.Draw(q)                                                 # 운동화
    e.polygon([(110,470),(110,360),(180,330),(250,360),(330,300),(400,380),(560,430),(590,480),(590,500),(110,500)],fill=(250,250,246));e.rectangle([100,496,596,536],fill=(40,44,60));e.polygon([(110,470),(110,360),(180,330),(200,470)],fill=(40,44,60))
    for i in range(5):e.line([(300+i*26,330+i*14),(268+i*32,372+i*12)],fill=(224,70,50),width=10)
    e.line([(210,470),(420,410),(560,460)],fill=(240,190,60),width=14,joint='curve');bold(e,(44,90),'もう一駅、',76,'white','lm',3);bold(e,(44,186),'歩ける靴。',76,'white','lm',3);text(e,(w-40,630),'あるく人の靴フェア',38,'white','rm');put('c3',q)
    q=Image.new('RGB',(w,h),(18,70,56));e=ImageDraw.Draw(q)                                                  # 식물전
    for k in range(26):
        a=R.random()*6.28;x,y=R.random()*w,150+R.random()*420;L=90+R.random()*130;c=[(40,130,86),(84,160,84),(30,104,84),(150,180,70),(208,96,76)][k%5];u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]]);t=np.linspace(0,1,14);b=np.sin(np.pi*t**.8)*L*.22;p=np.array([x,y])+u*(t[:,None]-.5)*L
        e.polygon([tuple(z) for z in np.r_[p+v*b[:,None],(p-v*b[:,None])[::-1]]],fill=c);e.line([tuple(p[0]),tuple(p[-1])],fill=(230,236,200),width=3)
    e.rectangle([80,240,596,440],fill=(246,244,230));bold(e,(w/2,300),'葉っぱの標本箱',62,(18,70,56),'mm',2);text(e,(w/2,384),'植物画の二百年展  1.10 – 3.22',32,(18,70,56),'mm');put('c4',q)
    q=Image.new('RGB',(w,h),(176,24,40));e=ImageDraw.Draw(q)                                                 # 연말 선물
    for i,(x,y,s,c) in enumerate(((180,400,170,(246,240,226)),(400,350,210,(24,86,70)),(300,520,130,(232,180,60)))):
        e.rectangle([x-s/2,y-s/2+20,x+s/2,y+s/2+20],fill=c);r=[(176,24,40),(246,240,226),(176,24,40)][i];e.rectangle([x-s*.07,y-s/2+20,x+s*.07,y+s/2+20],fill=r);e.rectangle([x-s/2,y-s*.07+20,x+s/2,y+s*.07+20],fill=r);[e.ellipse([x+g*s*.18-s*.17,y-s/2-s*.12,x+g*s*.18+s*.17,y-s/2+24],outline=r,width=int(s*.07)) for g in(-1,1)]
    bold(e,(w/2,90),'ことしも、ありがとう。',56,(250,240,220),'mm',2);text(e,(w/2,650),'冬のおくりもの   12.25 まで',36,(250,240,220),'mm');put('c5',q)
    q=grad(w,h,(70,150,210),(196,226,236));e=ImageDraw.Draw(q);ridge(e,w,h,420,40,(70,130,90),8);ridge(e,w,h,500,20,(104,160,84),9)      # 완행열차
    e.rounded_rectangle([60,440,640,570],26,fill=(230,120,50));e.rectangle([60,520,640,548],fill=(250,240,220));[e.rounded_rectangle([96+i*78,464,150+i*78,508],8,fill=(60,90,110)) for i in range(7)];[e.ellipse([110+i*150,552,154+i*150,596],fill=(50,50,56)) for i in range(4)];e.line([(0,600),(w,600)],fill=(90,80,70),width=9)
    bold(e,(44,90),'各駅停車で、',72,(20,50,90),'lm',2);bold(e,(44,180),'海まで。',72,(20,50,90),'lm',2);text(e,(w/2,650),'冬のひと駅さんぽ きっぷ',36,(20,50,90),'mm');put('c6',q)
    q=grad(w,h,(34,38,92),(110,90,150));e=ImageDraw.Draw(q);e.ellipse([420,90,580,250],fill=(250,232,170));e.ellipse([380,70,540,230],fill=(48,48,104))            # 잠
    for k in range(60):x,y,z=R.random()*w,R.random()*330,1+R.random()*2.4;e.ellipse([x-z,y-z,x+z,y+z],fill=(240,236,255))
    e.rounded_rectangle([90,430,586,560],30,fill=(236,232,246));e.rounded_rectangle([110,390,280,470],30,fill='white');e.rounded_rectangle([230,440,586,566],26,fill=(120,150,210));bold(e,(44,120),'ねむるのも、',62,'white','lm',2);bold(e,(44,200),'仕事です。',62,'white','lm',2);text(e,(w/2,640),'まくらとふとんの相談会',38,'white','mm');put('c7',q)
def wide():
    w,h=2000,800                                                                                         # 동쪽 벽의 긴 광고 둘
    q=grad(w,h,(250,196,140),(110,150,196));e=ImageDraw.Draw(q);e.ellipse([1340,170,1520,350],fill=(255,244,214))
    for y0,a,c,s in((420,90,(150,150,180),21),(500,70,(110,124,160),22),(590,50,(70,92,120),23),(680,34,(36,60,72),24)):ridge(e,w,h,y0,a,c,s,7)
    q=glow(q,[(1430,260,150,(90,70,40))]);e=ImageDraw.Draw(q);bold(e,(90,170),'週末は、',130,'white','lm',4);bold(e,(90,330),'山のほうへ。',130,'white','lm',4);text(e,(94,720),'日帰りハイキング  冬の低山ガイド 配布中',50,'white');put('w0',q)
    q=grad(w,h,(24,110,150),(130,206,206));e=ImageDraw.Draw(q)
    for i in range(26):
        y=330+i*18;x=np.arange(0,w+9,8);e.line([(int(a),int(y+(4+i*.5)*np.sin(a/(60+i*6)+i*1.7))) for a in x],fill=(220,244,240) if i%3==0 else (60,150,176),width=3+i//6)
    for k in range(9):
        x,y,s=980+k*106+R.integers(-20,20),180+(k%3)*70,30+R.integers(16);e.arc([x-s,y-s*.5,x,y+s*.5],200,340,fill='white',width=7);e.arc([x,y-s*.5,x+s,y+s*.5],200,340,fill='white',width=7)
    bold(e,(90,170),'冬の海は、',130,'white','lm',4);bold(e,(90,330),'空いている。',130,'white','lm',4);text(e,(94,730),'海辺のひとり旅  片道 90分から',50,'white');put('w1',q)
def lime():
    """차도 옆 벽을 꽉 채우는 라임 음료 광고(7.37m x 2.04m). 왼쪽은 북쪽 광장의 그림(pz_at의 wide2)을 잇고 오른쪽을 이어 그린다"""
    A=json.load(open(HERE+'/../plazaW3/atlas.json'))['wide2'];p=Image.open(O+'pz_at.png').convert('RGB');W_,H_=p.size;s=2;w,h=2000*s,553*s
    l=p.crop([round(A[0]*W_)+2,round(A[1]*H_)+2,round(A[2]*W_)-2,round(A[3]*H_)-2]);l=l.resize((round(h*l.width/l.height),h),Image.LANCZOS)
    q=Image.new('RGB',(w,h));q.paste(l.crop((l.width-3,0,l.width-2,h)).resize((w,h)),(0,0));q.paste(l,(0,0));e=ImageDraw.Draw(q);x0=l.width
    def cut(x,y,r):
        e.ellipse([x-r,y-r,x+r,y+r],fill=(96,170,20));e.ellipse([x-r*.93,y-r*.93,x+r*.93,y+r*.93],fill=(246,252,214))
        for i in range(10):
            a=i*.6283+.2;t=np.linspace(a+.05,a+.578,9);c=[(x+r*.10*np.cos(a+.314),y+r*.10*np.sin(a+.314))]+[(x+r*.84*np.cos(b),y+r*.84*np.sin(b)) for b in t];e.polygon(c,fill=(178,222,40))
    for x,y,r in((1850,120,130),(1700,490,120),(1290,55,62)):cut(x*s,y*s,r*s)
    g=np.random.default_rng(9)
    for i in range(70):x,y,r=x0+g.random()*(w-x0),g.random()*h,2+g.random()**3*20;e.ellipse([x-r,y-r,x+r,y+r],fill=(250,255,236))
    bold(e,(1215*s,215*s),'つめたい、すっぱい、',52*s,(20,84,40),'lm',4);bold(e,(1215*s,292*s),'冬のソーダ。',52*s,(20,84,40),'lm',4);text(e,(1217*s,364*s),'構内の売店と自動販売機で  LIMERU',26*s,(20,84,40));put('b0',q.resize((2000,553),Image.LANCZOS))
def boards():
    q=Image.new('RGB',(1960,330),(250,250,252));e=ImageDraw.Draw(q);e.rectangle([0,0,330,330],fill=(236,190,20));bold(e,(165,120),'出口',96,K,'mm',3);text(e,(165,236),'EXIT',70,K,'mm')         # 계단 앞 안내판
    bold(e,(380,110),'地上・西口ロータリー',118,K,'lm',2);text(e,(384,236),'Ground Level  /  West Exit Rotary',66,K);arrow(e,1830,165,96,-45,K);put('st',q)
    q=Image.new('RGB',(1960,330),(250,250,252));e=ImageDraw.Draw(q);arrow(e,130,165,96,180,K);bold(e,(270,110),'京王線・小田急線方面' if 0 else '私鉄線・南口方面',118,K,'lm',2);text(e,(274,236),'Private Railways  /  South Exit',66,K);T.d=e;T.man(1700,185,130,K);T.man(1810,185,130,K,True);put('st2',q)
    for i,(t,c) in enumerate((('案内板','(30,86,170)'),('西口地下広場','(20,120,80)'))):                          # 안내 단말의 화면
        q=Image.new('RGB',(620,860),(244,248,250));e=ImageDraw.Draw(q);c=eval(c);e.rectangle([0,0,620,130],fill=c);bold(e,(310,66),t,64,'white','mm',2)
        if i==0:
            for a in range(3):
                for b in range(4):x,y=40+a*186,170+b*150;e.rounded_rectangle([x,y,x+168,y+130],16,fill=[(60,130,200),(40,160,130),(230,150,50),(190,80,110)][(a+b)%4]);bold(e,(x+84,y+66),('出口','電車','バス','タクシー','お手洗','ロッカー','両替','地図','救護','案内所','喫茶','言語')[b*3+a],38 if a+b*3 not in(3,5) else 32,'white','mm')
            text(e,(310,812),'画面にふれてください  Touch',34,c,'mm')
        else:
            for k in range(46):a,b=30+R.integers(500),160+R.integers(560);e.rectangle([a,b,a+24+R.integers(60),b+18+R.integers(46)],fill=[(214,226,240),(236,226,200),(210,232,210)][k%3])
            e.line([30,400,590,452],fill=(240,150,40),width=12);e.line([300,160,264,760],fill=(240,150,40),width=12);e.ellipse([252,392,302,442],fill=(220,30,40));bold(e,(320,392),'現在地',36,(220,30,40));text(e,(310,812),'You are here  B1F',36,c,'mm')
        put(f's{i}',q)
    for i,(t,u,c) in enumerate((('足もと注意','Watch Your Step',(250,204,24)),('手すりを','Hold the Handrail',(36,86,170)),('左側通行','Keep Left',(30,130,90)))):
        q=Image.new('RGB',(560,300),c);e=ImageDraw.Draw(q);f=K if i==0 else 'white';bold(e,(280,120),t if i!=1 else '手すりをご利用',76 if i!=1 else 64,f,'mm',2);text(e,(280,226),u,46,f,'mm');put(f'n{i}',q)
if __name__=='__main__':
    brick();cone();columns();wide();boards();lime();im.save(O+'p4_at.png');json.dump(AT,open(HERE+'/atlas4.json','w'));print('쓴 높이',int(SKY.max()),'/',Hh)
