"""JR 남쪽 출구 구역의 그림을 전부 코드로 그린다. 사진을 잘라 쓰지 않는다. 가게 이름과 광고는 모두 지어낸 것."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from tex import bold,text,arrow,save,noise,nrm,G,FONT,O
from tex3 import land
W_=H_=4096
P=lambda x,y,w,h:(x/W_,y/H_,(x+w)/W_,(y+h)/H_)
AZ=dict(dirl=P(0,0,2700,260),dirs=P(2710,0,1380,260),p78=P(0,270,1200,130),p910=P(1210,270,1200,130),p1112=P(2420,270,1200,130),p1314=P(0,410,1200,130),p1516=P(1210,410,1200,130),p12=P(2420,410,820,130),p34=P(3250,410,820,130),p56=P(0,550,1200,130),
 b78=P(1210,550,820,260),b910=P(2040,550,820,260),dep=P(0,690,1200,500),dep2=P(1210,820,1200,370),fascia=P(2420,820,1660,170),south=P(2420,1000,620,860),seast=P(3050,1000,1030,520),vgate=P(3050,1530,230,1100),
 map=P(3290,1530,790,560),map2=P(3290,2100,560,560),fare=P(0,1200,1600,420),tick=P(1610,1200,800,300),counter=P(1610,1510,800,170),clock=P(0,1630,420,420),blue=P(430,1690,1500,170),red=P(430,1870,1500,240),green=P(1940,1870,1100,150),
 lant=P(1940,2030,1100,190),food=P(0,2120,1300,960),dark=P(1310,2230,900,180),poster0=P(2220,2230,520,740),poster1=P(2750,2230,290,410),poster2=P(3290,2670,390,550),poster3=P(3690,2670,390,550),wide0=P(1310,2420,900,330),wide1=P(1310,2760,900,330),
 wc=P(3050,2640,230,230),wcs=P(2220,2980,820,200),note=P(3050,2880,230,310),ev=P(0,3090,520,170),exitg=P(530,3090,420,170),ic=P(960,3100,200,200),stop=P(1170,3100,160,160),go=P(1340,3100,160,160),noent=P(1510,3100,160,160),staff=P(1680,3100,460,160),
 n1=P(0,3310,200,300),n2=P(210,3310,200,300),n3=P(420,3310,200,300),n4=P(630,3310,200,300),up=P(840,3310,400,100),stick=P(1250,3310,900,220),fire=P(2160,3310,160,190),warn=P(2330,3310,620,120),pane=P(2960,3310,1100,520),ledb=P(840,3420,400,190),shut2=P(0,3620,900,470),mach=P(910,3620,420,470),adv=P(1340,3540,1600,550),info=P(3860,2100,220,560),night=P(2960,3840,1100,250))
def tiles(name,base,C,m_,n,var=2.,spk=1.,extra=None,joint=4,jc=(84,82,78)):
    rg=np.random.default_rng(len(name)+C);k=n//C;n=k*C;b=np.array(base,float)+np.zeros((C,C,3))+rg.normal(0,var,(C,C))[...,None]
    if extra:extra(b,rg)
    a=np.kron(b,np.ones((k,k,1)))+(noise(n,.9)*6*spk+noise(n,2.)*4*spk+noise(n,60)*2.)[...,None];a[noise(n,1.4)>2.1]-=20*spk;a[noise(n,1.3)>2.2]+=16*spk
    m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(joint):m[(q+o)%n]=1;m[:,(q+o)%n]=1
    m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.8)+np.array(jc)*m[...,None]*.8;save(name,a);nrm(name+'_n',-m+noise(n,60)*.4,1.);return n,k
def deco(n=2048):
    """갈색 판에 흰 동그라미: 16 x 16장(6.4m). 양 끝 두 줄은 이어진 띠, 가운데는 2 x 2장씩 엇갈린 무늬(사진)"""
    C=16;k=n//C;S=4;N=n*2;K=k*2;im=Image.new('RGB',(N,N));d=ImageDraw.Draw(im);rg=np.random.default_rng(3);br=lambda i,j:(j in(0,1,14,15)) or (3<=j<=12 and ((j-3)//2+i//2)%2==0 and not((j-3)//2==4 and i%8>3))
    for i in range(C):
        for j in range(C):
            v=rg.normal(0,3);c=(172+v,146+v,120+v) if br(i,j) else (204+v,206+v,200+v);d.rectangle([j*K,i*K,(j+1)*K,(i+1)*K],fill=tuple(int(q) for q in c))
    for i in range(C):
        for j in range(C):
            if br(i,j):
                x,y=(j+.5)*K,(i+.5)*K;j0=(j%2 if j<2 or j>13 else (j-3)%2);x+=(.12 if j0==0 else -.12)*K;y+=(.12 if i%2==0 else -.12)*K
                for r,c in((.37,(150,154,152)),(.27,(226,228,222))):d.ellipse([x-r*K,y-r*K,x+r*K,y+r*K],fill=c)
                x=(j+(0 if j0==0 else 1))*K;y=(i+(0 if i%2==0 else 1))*K;r=.13;d.ellipse([x-r*K,y-r*K,x+r*K,y+r*K],fill=(224,226,220),outline=(150,154,152),width=5)
    a=np.asarray(im.resize((n,n),Image.LANCZOS)).astype(float)+(noise(n,.9)*4+noise(n,2.)*3+noise(n,60)*2)[...,None];m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(3):m[(q+o)%n]=1;m[:,(q+o)%n]=1
    m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.7)+np.array((84,82,78))*m[...,None]*.7;save('zs_deco',a);nrm('zs_deco_n',-m,1.)
def pave(n=2048):
    """바깥 바닥 벽돌: 20 x 10cm, 흰색·주황·갈색을 섞음. 한 장 4.0m(사진)"""
    nr=40;nc=20;y=np.arange(n)/n*nr;r=np.floor(y).astype(int);x=np.arange(n)[None]/n*nc+(r%2)[:,None]*.5;c=np.floor(x).astype(int)%nc;rg=np.random.default_rng(10)
    pal=np.array([(216,208,192),(206,196,178),(190,140,104),(168,104,74),(196,164,132),(140,112,94)],float);t=pal[rg.choice(6,(nr,nc),p=(.34,.2,.17,.12,.12,.05))]+rg.normal(0,5,(nr,nc,1));a=t[r[:,None],c]
    fx=np.mod(x,1);fy=np.mod(y,1)[:,None];m=((np.minimum(fx,1-fx)*.20<.004)|(np.minimum(fy,1-fy)*.10<.004)).astype('f4');m=G(m,.7);a=a+(noise(n,1.2)*6+noise(n,40)*4)[...,None];a=a*(1-m[...,None]*.7)+np.array((90,86,80))*m[...,None]*.7;save('zs_pave',a);nrm('zs_pave_n',-m,1.)
def panel(name,base,w,h,g,n=1024,var=2.,dark=.45,cross=None):
    """가로 w장 세로 h장 판, 이음매는 어두운 홈. cross: 홈 색"""
    y,x=np.mgrid[:n,:n]/n;fx,fy=np.mod(x*w,1),np.mod(y*h,1);rg=np.random.default_rng(w*7+h);t=rg.normal(0,var,(h,w));a=np.array(base,float)[None,None]+t[np.floor(y*h).astype(int),np.floor(x*w).astype(int)][...,None]+(noise(n,60)*1.5+noise(n,1.)*1.2)[...,None]
    m=np.zeros((n,n),'f4')
    if w>0:m=np.maximum(m,np.clip((g/w*0+g-np.minimum(fx,1-fx)/w)/g*2,0,1))
    m=np.maximum(m,np.clip((g-np.minimum(fy,1-fy)/h)/g*2,0,1));m=G(m.astype('f4'),.6,mode='wrap');c=np.array(cross if cross else np.array(base)*dark);save(name,a*(1-m[...,None])+c*m[...,None])
def rib(name,k,base,n=1024):
    x=np.mod(np.arange(n)/n*k,1);g=np.clip((.16-np.minimum(x,1-x))/.06,0,1);b=np.array(base,float)[None]*(1-g[:,None]*.34)+(5*np.cos((x-.5)*np.pi*2))[:,None];save(name,b[None]*np.ones((n,1,1))+(noise(n,40)*1.5)[...,None])
def sky(n=2048):
    """바깥 배경(임시): 옅은 하늘과 지어낸 건물 윤곽"""
    H=n//2;y=np.linspace(0,1,H)[:,None,None];a=(np.array([150,184,222.])*(1-y)+np.array([226,232,234.])*y)*np.ones((1,n,1));a+=np.clip(noise(H,60,n)-.2,0,2)[...,None]*9;im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im);r=np.random.default_rng(4)
    for l,(c,lo,hi) in enumerate((((186,196,206),.34,.62),((158,166,174),.16,.44))):
        x=0
        while x<n:
            w=int(r.integers(70,210));h=int(H*r.uniform(lo,hi));jj=int(r.integers(-14,14));k=tuple(int(q+jj) for q in c);d.rectangle([x,H-h,x+w,H],fill=k)
            for yy in range(H-h+14,H,22):
                if r.random()<.9:d.rectangle([x+8,yy,x+w-8,yy+9],fill=tuple(int(q*.86) for q in k))
            for xx in range(x+8,x+w,int(r.integers(18,34))):d.line([xx,H-h+8,xx,H],fill=k,width=5)
            x+=w+int(r.integers(-10,24))
    save('zs_sky',np.asarray(im))
K=(26,26,28);OR=(240,110,20);YL=(246,204,20);SK=(70,160,220);VI=(60,70,190);LG=(130,196,40);YG=(230,214,30);EX=(250,194,20);GN=(0,128,78);TG=(20,150,140)
def evglass(n=512):
    """유리 엘리베이터: 비치는 회녹색 틀, 레일, 가로대(사진). 투명 재질이 없어 그림으로 대신함"""
    im=Image.new('RGB',(n,n),(112,126,122));d=ImageDraw.Draw(im)
    for y in range(n):t=y/n;d.line([0,y,n,y],fill=(int(150-50*t),int(164-50*t),int(158-50*t)))
    for x,w,c in((60,26,(92,104,104)),(150,10,(60,68,70)),(190,14,(170,180,178)),(300,14,(170,180,178)),(350,10,(60,68,70)),(430,26,(92,104,104))):d.rectangle([x,0,x+w,n],fill=c)
    for y,w in((40,22),(210,16),(380,18)):d.rectangle([0,y,n,y+w],fill=(98,112,110));d.line([0,y,n,y],fill=(176,188,184),width=3)
    d.line([80,60,440,210],fill=(104,118,116),width=14);d.polygon([(0,0),(90,0),(0,300)],fill=(176,190,184));d.polygon([(330,n),(420,n),(n,120),(n,20)],fill=(136,150,146));save('zs_evg',np.asarray(im).astype(float)+noise(n,20)[...,None]*2)
def ticketwin(w=1024,h=704):
    """표 파는 창구의 유리창 하나: 밝은 안쪽 벽, 뒤쪽 서류장, 직원 쪽 화면의 뒷모습, 유리의 말하는 구멍. 모두 지어낸 것(추정)"""
    im=Image.new('RGB',(w,h),(214,216,208));d=ImageDraw.Draw(im);r=np.random.default_rng(12)
    d.rectangle([0,0,w,70],fill=(236,238,232));[d.rectangle([90+i*300,18,290+i*300,40],fill=(255,255,250)) for i in range(3)]
    for i in range(5):                                                                     # 뒤쪽 서류장과 문
        x=30+i*196;d.rectangle([x,150,x+180,h],fill=(188,192,188),outline=(150,154,150),width=3);[d.rectangle([x+14,170+j*92,x+166,170+j*92+78],fill=(200,204,200),outline=(160,164,160),width=2) or d.rectangle([x+74,200+j*92,x+106,208+j*92],fill=(120,124,122)) for j in range(6)]
    d.rectangle([600,96,790,h],fill=(226,226,216),outline=(160,160,150),width=4);d.ellipse([616,400,640,424],fill=(120,120,116));d.rectangle([70,92,250,140],fill=(250,250,246),outline=(140,140,140),width=2);[d.line([84,104+i*12,236,104+i*12],fill=(130,134,140),width=3) for i in range(3)]
    im=im.filter(ImageFilter.GaussianBlur(3));d=ImageDraw.Draw(im)
    for x in(250,770):                                                                     # 화면, 전화, 서류 받침
        d.rectangle([x-120,380,x+120,560],fill=(44,46,50));d.rectangle([x-108,392,x+108,548],fill=(58,60,66));d.rectangle([x-24,560,x+24,610],fill=(40,42,46));d.rectangle([x-80,606,x+80,624],fill=(40,42,46));d.rectangle([x+140,540,x+230,620],fill=(236,236,230),outline=(150,150,150),width=2)
    d.rectangle([0,620,w,h],fill=(168,150,124));d.rectangle([0,612,w,624],fill=(206,190,164))
    for x in(250,770):[d.ellipse([x+dx*22-6,300+dy*22-6,x+dx*22+6,300+dy*22+6],fill=(120,126,126)) for dx in range(-2,3) for dy in range(-2,3) if dx*dx+dy*dy<6];d.rectangle([x-110,640,x+110,h],fill=(70,72,74))
    o=Image.new('RGB',(w,h),(255,255,255));q=ImageDraw.Draw(o);m=Image.new('L',(w,h),0);q=ImageDraw.Draw(m);q.polygon([(120,0),(330,0),(60,h),(0,h),(0,300)],fill=34);q.polygon([(640,0),(700,0),(430,h),(370,h)],fill=24);im.paste(o,(0,0),m);d=ImageDraw.Draw(im);d.rectangle([w//2-7,0,w//2+7,h],fill=(150,154,152));save('zs_win',np.asarray(im))
def atlas():
    im=Image.new('RGB',(W_,H_),(240,240,236));d=ImageDraw.Draw(im);r=np.random.default_rng(8)
    B=lambda k:[round(q) for q in(AZ[k][0]*W_,AZ[k][1]*H_,(AZ[k][2]-AZ[k][0])*W_,(AZ[k][3]-AZ[k][1])*H_)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-4,y-4,x+w+3,y+h+3],fill=c);return x,y,w,h
    L=(250,250,248)
    def cell(x,y,h,num,col,ja,en):
        d.rectangle([x,y+20,x+22,y+h-20],fill=col);w=int(h*(.40 if len(num)<6 else .31));bold(d,(x+36,y+h*.36),num,w,K,'lm',2);bold(d,(x+36,y+h*.70),ja,int(h*.20),K,'lm',1);text(d,(x+36,y+h*.89),en,int(h*.12),K);return w
    x,y,w,h=bg('dirl',L);d.rectangle([x,y,x+620,y+h],fill=EX);arrow(d,x+90,y+130,62,-90,K);bold(d,(x+180,y+90),'東南口・南口',76,K,'lm',3);text(d,(x+184,y+190),'South East / South Exit',42,K);arrow(d,x+710,y+130,62,-90,K)
    for i,a in enumerate((('5・6',OR,'空港特急','Limited Express'),('7・8・11・12',(236,80,30),'中央線（快速）','Chuo Line Rapid'),('9・10',VI,'中央本線特急','Chuo Line Ltd. Exp.'),('13・16',YG,'中央・総武線','Chuo-Sobu Line'),('14・15',LG,'山手線','Yamanote Line'))):cell(x+780+(0,320,850,1210,1600)[i],y,h,*a)
    x,y,w,h=bg('dirs',L);d.rectangle([x,y,x+420,y+h],fill=EX);arrow(d,x+80,y+130,56,180,K);bold(d,(x+160,y+90),'南口',84,K,'lm',3);text(d,(x+164,y+190),'South Exit',44,K)
    for i,a in enumerate((('1・2',TG,'埼京線','Saikyo Line'),('3・4',(226,110,30),'湘南新宿ライン','Shonan-Shinjuku Line'),('5・6',OR,'特急','Ltd. Express'))):cell(x+450+(0,270,680)[i],y,h,*a)
    def plat(k,a,b,col,ja,en,arw=90,c2=None):
        x,y,w,h=bg(k,col)
        if c2:d.rectangle([x+w//2,y-4,x+w+3,y+h+3],fill=c2)
        t='white' if sum(col)<520 else K;bold(d,(x+30,y+h/2),a,104,t,'lm',4);bold(d,(x+w-30,y+h/2),b,104,'white' if not c2 or sum(c2)<440 else K,'rm',4);bold(d,(x+190,y+h*.38),ja,54 if w>1000 else 44,t,'lm',2);text(d,(x+192,y+h*.78),en,28 if w>1000 else 24,t)
        q=x+w*.80 if w>1000 else x+w*.80;d.rectangle([q-50,y+12,q+50,y+h-12],fill='white');arrow(d,q,y+h/2,42,arw,K)
    plat('p78','8','7',OR,'中央線（快速）','Chuo Line (Rapid)  for Tokyo');plat('p910','10','9',VI,'中央本線（特急）','Chuo Line (Ltd. Express)');plat('p1112','12','11',OR,'中央線（快速）','Chuo Line (Rapid)  for Mitaka');plat('p1314','14','13',LG,'山手線','Yamanote Line',90,YG);plat('p1516','16','15',YG,'中央・総武線','Chuo-Sobu Line (Local)',90,LG)
    plat('p12','2','1',TG,'埼京線','Saikyo Line');plat('p34','4','3',(214,96,40),'湘南新宿','Shonan-Shinjuku');plat('p56','6','5',(40,120,180),'空港特急・特急','Airport / Limited Express')
    for k,n,c,t,e in(('b78','7・8',OR,'中央線（快速）','for Yotsuya, Tokyo'),('b910','9・10',VI,'中央本線（特急）','for Kofu, Matsumoto')):x,y,w,h=bg(k,(30,31,34));bold(d,(x+30,y+90),t,64,'white','lm',2);text(d,(x+32,y+196),e,38,(220,220,220));d.rectangle([x+w-300,y,x+w-286,y+h],fill=c);bold(d,(x+w-150,y+h/2),n,100,'white','mm',4)
    for k,rows in(('dep',3),('dep2',2)):
        x,y,w,h=bg(k,(38,39,43));bold(d,(x+30,y+50),'中央線（快速）　Chuo Line' if k=='dep' else '山手線　Yamanote Line',50,'white','lm',1);d.ellipse([x+w-110,y+12,x+w-36,y+86],fill=(230,230,226));d.line([x+w-73,y+49,x+w-73,y+22],fill=K,width=7);d.line([x+w-73,y+49,x+w-54,y+58],fill=K,width=7)
        for i in range(rows):
            yy=y+110+i*124;d.rectangle([x+20,yy,x+w-20,yy+112],fill=(6,6,8));c=((255,130,40),(110,240,120),(255,70,60))[i%3];q=(('快　速','東　京'),('各　停','三　鷹'),('特　急','松　本')) if k=='dep' else (('内回り','渋谷・品川'),('外回り','池袋・上野'));bold(d,(x+50,yy+58),q[i][0],70,c,'lm',1);bold(d,(x+330,yy+58),f'{17+i//2}:{(8+i*9)%60:02d}',76,(255,176,60),'lm',1);bold(d,(x+600,yy+58),q[i][1],70,(255,240,220),'lm',1);bold(d,(x+w-50,yy+58),'10両' if k=='dep' else '11両',54,(110,240,120),'rm',1)
    x,y,w,h=bg('fascia',GN);bold(d,(x+w/2,y+62),'新　宿　駅',86,'white','mm',4);text(d,(x+w/2,y+136),'Shinjuku Station',46,'white','mm')
    x,y,w,h=bg('south',GN);bold(d,(x+w/2,y+110),'新宿駅',120,'white','mm',4);text(d,(x+w/2,y+206),'Shinjuku Station',54,'white','mm');d.line([x+50,y+262,x+w-50,y+262],fill='white',width=5);bold(d,(x+w/2,y+410),'南改札',160,'white','mm',5);text(d,(x+w/2,y+540),'South Gate',80,'white','mm')
    d.rectangle([x+40,y+710,x+w-40,y+h-30],fill=(246,248,246));bold(d,(x+w/2,y+748),'入場券のご案内',40,GN,'mm',1);[d.line([x+80,y+786+i*18,x+w-80-(i%2)*90,y+786+i*18],fill=(110,116,112),width=5) for i in range(2)]
    x,y,w,h=bg('seast',GN);bold(d,(x+60,y+90),'新宿駅',96,'white','lm',3);text(d,(x+400,y+96),'Shinjuku Station',50,'white');bold(d,(x+w/2,y+250),'東南改札',150,'white','mm',5);text(d,(x+w/2,y+374),'South East Gate',76,'white','mm')
    x,y,w,h=bg('vgate',GN);d.rounded_rectangle([x+45,y+40,x+185,y+180],24,outline='white',width=8);bold(d,(x+115,y+112),'改札',56,'white','mm',2);[bold(d,(x+115,y+300+i*158),ch,142,'white','mm',4) for i,ch in enumerate('専用改札口')]
    for k,c,t in(('map',(30,90,140),'構内案内図'),('map2',(36,110,80),'駅周辺案内図')):
        x,y,w,h=bg(k,(250,249,242));d.rectangle([x,y,x+w,y+60],fill=c);bold(d,(x+w/2,y+31),t,42,'white','mm',2)
        for i in range(34):a,b=x+14+r.integers(w-150),y+76+r.integers(h-150);d.rectangle([a,b,a+r.integers(40,130),b+r.integers(20,70)],fill=((236,206,160),(214,196,222),(200,220,196),(232,226,210),(196,212,232))[i%5],outline=(150,140,130),width=2)
        for i in range(5):d.line([x+10,y+90+i*(h-120)//5,x+w-10,y+80+(i*137%5)*(h-120)//5],fill=((230,110,30),(120,190,40),(40,90,190),(210,40,60),(90,90,90))[i],width=7)
        for i in range(12):a,b=x+20+r.integers(w-60),y+80+r.integers(h-120);d.rectangle([a,b,a+24,b+24],fill=((30,90,180),(30,140,80),(200,40,60))[i%3])
    x,y,w,h=bg('fare',(248,248,244));bold(d,(x+30,y+40),'きっぷ運賃表',52,K,'lm',2);text(d,(x+400,y+44),'Fare Map',36,K)
    for i in range(6):
        yy=y+110+i*50;c=((130,196,40),(240,110,20),(230,214,30),(60,160,200),(200,60,60),(90,110,190))[i];d.line([x+40,yy,x+w-40,yy+(i%3-1)*14],fill=c,width=6)
        for j in range(26):q=x+50+j*58;v=yy+(i%3-1)*14*(q-x)/w;d.rounded_rectangle([q-20,v-13,q+20,v+13],5,fill='white',outline=(90,90,90),width=2);text(d,(q,v),str(140+10*((i*7+j*3)%60)),16,K,'mm')
    x,y,w,h=bg('tick',GN);d.rectangle([x+200,y,x+w+3,y+h+3],fill=L);d.rounded_rectangle([x+30,y+60,x+170,y+230],14,fill='white');bold(d,(x+100,y+146),'券',110,GN,'mm',4);bold(d,(x+230,y+110),'きっぷうりば',88,K,'lm',3);text(d,(x+234,y+220),'Tickets',60,K)
    x,y,w,h=bg('counter',GN);bold(d,(x+30,y+64),'指定券・定期券うりば',66,'white','lm',3);text(d,(x+34,y+132),'Reserved Seat Tickets',36,'white')
    x,y,w,h=bg('clock',(196,232,40));cx,cy=x+210,y+210
    for i in range(1,13):a=np.radians(i*30-90);bold(d,(cx+158*np.cos(a),cy+158*np.sin(a)),str(i),50,K,'mm',2)
    d.line([cx,cy,cx+80*np.cos(np.radians(-150)),cy+80*np.sin(np.radians(-150))],fill=K,width=16);d.line([cx,cy,cx+4,cy-130],fill=K,width=10)
    x,y,w,h=bg('blue',(30,112,190));bold(d,(x+w/2,y+86),'みなみ小路',110,'white','mm',5)
    x,y,w,h=bg('red',(176,26,44));d.arc([x+90,y+30,x+330,y+300],180,360,fill=(230,150,160),width=16);d.arc([x+180,y+30,x+420,y+300],180,360,fill=(230,150,160),width=16);bold(d,(x+900,y+100),'洋菓子　こみち',110,'white','mm',4);text(d,(x+900,y+194),'patisserie komichi',44,'white','mm')
    x,y,w,h=bg('green',(20,140,70));d.rectangle([x,y+110,x+w,y+124],fill='white');bold(d,(x+w/2,y+56),'売店 こまどり',80,'white','mm',4)
    x,y,w,h=bg('lant',(190,50,20))
    for i,t in enumerate(('駅','弁','旅','味','新','宿','彩','膳')):q=x+16+i*136;d.rounded_rectangle([q,y+18,q+118,y+h-18],12,fill=(255,244,220),outline=(90,20,10),width=5);bold(d,(q+59,y+h/2),t,72,K if i%3 else (190,30,20),'mm',3)
    x,y,w,h=bg('food',(236,234,226));d.rectangle([x-4,y+h-190,x+w+3,y+h+3],fill=(54,34,28))
    for i in range(16):
        a,b=x+60+r.integers(w-160),y+60+r.integers(h-360);q=int(r.integers(46,120));c=((222,60,30),(236,110,40),(200,40,30))[i%3];d.ellipse([a-q+60,b-q+60,a+q+60,b+q+60],fill=c);[d.line([a+60,b+60,a+60+q*np.cos(t),b+60+q*np.sin(t)],fill=tuple(int(v*.8) for v in c),width=3) for t in np.linspace(0,6.28,19)];d.ellipse([a+48,b+48,a+72,b+72],fill=(250,230,200))
    for i in range(14):a,b=x+30+r.integers(w-60),y+30+r.integers(h-300);d.ellipse([a,b,a+26,b+26],fill=(236,206,80))
    for i,(a,t,c) in enumerate(((150,'鮭と栗',(250,214,60)),(620,'鯛めし',(70,60,130)))):d.rectangle([x+a,y+130,x+a+260,y+560],fill=c,outline=K,width=6);bold(d,(x+a+130,y+210),t,70,K if i==0 else 'white','mm',3);d.ellipse([x+a+30,y+290,x+a+230,y+470],fill=(120,40,30));d.ellipse([x+a+50,y+310,x+a+210,y+450],fill=(250,240,220));d.ellipse([x+a+90,y+340,x+a+170,y+420],fill=(236,130,90));bold(d,(x+a+130,y+520),'1,080円',44,K if i==0 else 'white','mm',2)
    x,y,w,h=bg('dark',(28,28,34));bold(d,(x+w/2,y+84),'雑貨 つむぎ',96,'white','mm',3);text(d,(x+w/2,y+152),'tsumugi goods',34,(200,200,200),'mm')
    for i,k in enumerate(('poster0','poster1','poster2','poster3','wide0','wide1')):
        x,y,w,h=B(k);q=Image.new('RGB',(600,int(600*h/w)));land(ImageDraw.Draw(q),q,(0,0,600,q.height),i%3);im.paste(q.resize((w,h),Image.LANCZOS),(x,y))
    x,y,w,h=bg('wc',(30,70,170))
    for q,c in((62,'white'),(168,'white')):d.ellipse([x+q-18,y+30,x+q+18,y+66],fill=c);d.polygon([(x+q-30,y+76),(x+q+30,y+76),(x+q+(16 if q<100 else 40),y+150),(x+q-(16 if q<100 else 40),y+150)],fill=c);d.rectangle([x+q-14,y+150,x+q+14,y+206],fill=c)
    x,y,w,h=bg('wcs',L);bold(d,(x+40,y+76),'お手洗い',96,K,'lm',3);text(d,(x+44,y+160),'Restrooms',54,K);arrow(d,x+700,y+100,80,0,K)
    x,y,w,h=bg('note',(248,248,246));d.rectangle([x,y,x+w,y+54],fill=(30,60,140));bold(d,(x+w/2,y+28),'お知らせ',36,'white','mm',1);[d.line([x+18,y+80+i*20,x+100+r.integers(110),y+80+i*20],fill=(90,90,96),width=6) for i in range(11)]
    x,y,w,h=bg('info',(20,84,150));[bold(d,(x+110,y+80+i*112),c,96,'white','mm',4) for i,c in enumerate('ご案内')];d.rectangle([x+20,y+380,x+w-20,y+h-20],fill=L)
    x,y,w,h=bg('ev',L);d.rectangle([x+20,y+20,x+150,y+150],outline=K,width=8);[d.ellipse([x+34+i*36,y+60,x+58+i*36,y+84],fill=K) for i in range(3)];[d.rectangle([x+36+i*36,y+88,x+56+i*36,y+136],fill=K) for i in range(3)];bold(d,(x+180,y+66),'エレベーター',52,K,'lm',2);text(d,(x+182,y+124),'Elevator',38,K)
    x,y,w,h=bg('exitg',(20,150,90));d.rectangle([x+150,y+16,x+270,y+154],fill=(240,250,244));d.ellipse([x+196,y+28,x+222,y+54],fill=(10,100,60));d.line([x+208,y+58,x+200,y+98,x+176,y+138],fill=(10,100,60),width=14);d.line([x+200,y+98,x+232,y+134],fill=(10,100,60),width=14);d.line([x+176,y+72,x+240,y+82],fill=(10,100,60),width=12);arrow(d,x+345,y+85,46,0,'white');arrow(d,x+75,y+85,46,180,'white')
    x,y,w,h=bg('ic',(20,150,80));bold(d,(x+100,y+76),'IC',100,'white','mm',5);bold(d,(x+100,y+160),'専用',52,'white','mm',2)
    x,y,w,h=bg('stop',(20,20,22));d.ellipse([x+14,y+14,x+w-14,y+h-14],fill=(236,24,30));d.rectangle([x+34,y+66,x+w-34,y+94],fill='white')
    x,y,w,h=bg('go',(20,20,22));arrow(d,x+w/2,y+h/2,60,-90,(60,250,120))
    x,y,w,h=bg('noent',L);d.ellipse([x+12,y+12,x+w-12,y+h-12],fill=(206,30,26));d.rectangle([x+34,y+66,x+w-34,y+94],fill='white')
    x,y,w,h=bg('staff',L);bold(d,(x+w/2,y+56),'改札係員',66,K,'mm',2);text(d,(x+w/2,y+120),'Station Staff',42,K,'mm')
    for i in range(1,5):x,y,w,h=bg(f'n{i}',(52,56,60));bold(d,(x+100,y+150),str(i),190,'white','mm',5)
    x,y,w,h=bg('up',(30,90,170));arrow(d,x+60,y+50,34,-90,'white');bold(d,(x+120,y+52),'上り',62,'white','lm',2);text(d,(x+270,y+56),'Up',44,'white')
    x,y,w,h=bg('stick',(70,176,160));d.rectangle([x+24,y+24,x+w-24,y+h-24],outline='white',width=8);arrow(d,x+120,y+110,62,180,'white');bold(d,(x+220,y+84),'東南口・南口',80,'white','lm',3);text(d,(x+224,y+166),'South East Exit',42,'white')
    x,y,w,h=bg('fire',(190,24,30));bold(d,(x+w/2,y+h/2),'消火器',46,'white','mm',2)
    x,y,w,h=bg('warn',L);bold(d,(x+w/2,y+44),'ただいま閉鎖中',60,(190,30,30),'mm',2);text(d,(x+w/2,y+96),'Closed',32,K,'mm')
    x,y,w,h=bg('ledb',(20,30,36));bold(d,(x+w/2,y+60),'運行情報',56,(255,190,80),'mm',2);text(d,(x+w/2,y+136),'平常どおり運転しています',28,(120,240,140),'mm')
    x,y,w,h=bg('pane',(66,60,52))                                            # 불 켜진 가게 안: 진열대와 상자들
    for i in range(4):
        yy=y+h-40-i*118;d.rectangle([x,yy,x+w,yy+10],fill=(150,136,112));q=x+10
        while q<x+w-30:t_=r.uniform(.7,1.05);ww=int(r.integers(26,70));hh=int(r.integers(40,96));d.rectangle([q,yy-hh,q+ww,yy],fill=tuple(int(v*t_) for v in [(196,180,150),(150,60,50),(90,110,80),(210,200,180),(120,90,64),(180,140,80),(90,100,120)][int(r.integers(7))]));q+=ww+int(r.integers(3,14))
    d.rectangle([x,y,x+w,y+26],fill=(255,240,210))
    x,y,w,h=bg('shut2',(150,152,152));[d.line([x,y+i*14,x+w,y+i*14],fill=(118,120,120),width=3) for i in range(h//14+1)]
    x,y,w,h=bg('mach',(206,210,208));d.rectangle([x-4,y-4,x+w+3,y+90],fill=GN);bold(d,(x+w/2,y+44),'きっぷ・チャージ',44,'white','mm',2);d.rectangle([x+50,y+116,x+w-50,y+300],fill=(40,110,190));[d.rounded_rectangle([x+66+(i%4)*74,y+136+(i//4)*52,x+130+(i%4)*74,y+176+(i//4)*52],6,fill=(236,240,246)) for i in range(12)];d.rectangle([x+60,y+330,x+170,y+360],fill=K);d.rectangle([x+230,y+330,x+350,y+350],fill=K);d.ellipse([x+236,y+376,x+290,y+430],fill=K);d.rectangle([x+60,y+390,x+190,y+440],fill=(60,60,66))
    x,y,w,h=B('adv');q=Image.new('RGB',(1600,550));land(ImageDraw.Draw(q),q,(0,0,1600,550),1);im.paste(q,(x,y));bold(d,(x+w/2,y+130),'冬の星めぐり　駅のあかり展',100,'white','mm',4);text(d,(x+w/2,y+240),'十二月の土曜の夜に',56,'white','mm')
    x,y,w,h=B('night');q=Image.new('RGB',(1100,250));land(ImageDraw.Draw(q),q,(0,0,1100,250),2);im.paste(q,(x,y))
    im.save(O+'zs_atlas.png')
if __name__=='__main__':
    if len(sys.argv)<2:
        tiles('zs_tile',(206,208,200),10,.40,2000,2.4,.7);deco();pave();tiles('zs_stone',(176,162,136),8,.60,2048,7.,.8,joint=3,jc=(96,88,76));tiles('zs_stoned',(92,90,86),8,.60,2048,4.,.8,joint=3,jc=(60,58,54));tiles('zs_walk',(168,164,158),12,.30,2040,5.,1.2)
        panel('zs_ceil',(196,192,176),2,2,.012);rib('zs_rib',15,(190,184,162));panel('zs_ceild',(112,112,110),2,1,.010,dark=.35);panel('zs_wall',(214,215,212),2,1,.0035,dark=.5);panel('zs_cream',(216,208,180),1,3,.004,dark=.55);panel('zs_mint',(190,206,196),1,2,.006,dark=.45);panel('zs_shaftc',(206,206,190),1,10,.006,dark=.72);sky();evglass()
    atlas();ticketwin();print('그림 완료')
