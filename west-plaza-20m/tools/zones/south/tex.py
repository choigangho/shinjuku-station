"""고슈카이도와 신남쪽 개찰구 구역의 그림을 전부 코드로 그린다. 사진을 잘라 쓰지 않는다. 가게 이름, 건물 이름, 광고는 모두 지어낸 것."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import bold,text,arrow,save,noise,nrm,G,FONT,O
from tex3 import land
W_=H_=4096
P=lambda x,y,w,h:(x/W_,y/H_,(x+w)/W_,(y+h)/H_)
AZ=dict(gk1=P(0,0,2000,520),gk2=P(2010,0,2000,520),gs1=P(0,530,2000,520),gs2=P(2010,530,2000,520),gm1=P(0,1060,2000,520),
 dirw=P(2010,1060,2060,250),dire=P(2010,1320,2060,250),
 p78=P(0,1590,1200,130),p910=P(1210,1590,1200,130),p1112=P(2420,1590,1200,130),p1314=P(0,1730,1200,130),p1516=P(1210,1730,1200,130),p12=P(2420,1730,1200,130),p34=P(0,1870,1200,130),p56=P(1210,1870,1200,130),
 b78=P(2420,1870,820,240),b910=P(3250,1870,820,240),b1112=P(3250,2120,820,240),b56=P(3250,2370,820,240),
 v78=P(0,2010,230,760),v910=P(240,2010,230,760),v1112=P(480,2010,230,760),v1314=P(720,2010,230,760),v1516=P(960,2010,230,760),v12=P(1200,2010,230,760),v34=P(1440,2010,230,760),v56=P(1680,2010,230,760),
 map=P(1920,2120,700,560),map2=P(2630,2120,610,560),infop=P(3650,1590,420,270),info=P(1920,2690,430,700),
 dep=P(2360,2690,900,380),dep2=P(3270,2690,800,380),fare=P(2360,3080,1100,330),mach=P(3470,3080,340,390),
 poster0=P(0,2780,440,620),poster1=P(450,2780,440,620),poster2=P(900,2780,440,620),poster3=P(1350,2780,440,620),wide0=P(0,3410,800,290),wide1=P(810,3410,800,290),
 shop0=P(0,3710,900,120),shop1=P(910,3710,900,120),shop2=P(1820,3710,900,120),shop3=P(2730,3710,900,120),shop4=P(0,3840,900,120),shop5=P(910,3840,900,120),
 stn=P(1820,3840,1500,250),bus=P(2360,3420,1000,280),wc=P(3820,3080,250,250),ev=P(3820,3340,250,130),exitg=P(3640,3710,440,170),stop=P(3370,3480,160,160),go=P(3540,3480,160,160),ic=P(3710,3480,200,200),
 up=P(1620,3600,400,100),note=P(3640,3890,150,200),staff=P(3800,3890,280,100),fire=P(3800,4000,130,90),road=P(1620,3410,730,180),taxi=P(0,3970,500,120),stick=P(510,3970,600,120),green=P(1120,3970,690,120),nosm=P(3920,3480,160,160))
def panel(name,base,w,h,g,n=1024,var=2.,dark=.45,cross=None):
    y,x=np.mgrid[:n,:n]/n;fx,fy=np.mod(x*w,1),np.mod(y*h,1);rg=np.random.default_rng(w*7+h);t=rg.normal(0,var,(h,w));a=np.array(base,float)[None,None]+t[np.floor(y*h).astype(int),np.floor(x*w).astype(int)][...,None]+(noise(n,60)*1.5+noise(n,1.)*1.2)[...,None]
    m=np.maximum(np.clip((g-np.minimum(fx,1-fx)/w)/g*2,0,1),np.clip((g-np.minimum(fy,1-fy)/h)/g*2,0,1));m=G(m.astype('f4'),.6,mode='wrap');c=np.array(cross if cross else np.array(base)*dark);save(name,a*(1-m[...,None])+c*m[...,None])
def asphalt(name,base,n=1536,spk=1.,patch=1.):
    a=np.array(base,float)[None,None]+(noise(n,.8)*7*spk+noise(n,2.)*4*spk+noise(n,120)*2.2*patch+noise(n,18)*1.2*patch)[...,None];a[noise(n,1.2)>2.3]+=26*spk;a[noise(n,1.4)>2.4]-=18*spk;save(name,a)
def planks(name,base,var,n=2048,nr=12,nl=2.5,joint=2,jc=(96,95,92),grain=5.,cl=2.):
    """긴 돌판. 세로 nr줄, 줄마다 길이가 어긋난 판(사진): 한 장 3.6m, 판 30 x 60~120cm"""
    rg=np.random.default_rng(len(name));a=np.zeros((n,n,3));m=np.zeros((n,n),'f4');h=n//nr
    for r in range(nr):
        x=int(rg.integers(0,n//4));e=x;cuts=[]
        while e<x+n-n//8:cuts.append(e);e+=int(rg.uniform(.6,1.25)/3.6*n)
        for c0,c1 in zip(cuts,cuts[1:]+[x+n]):
            t=rg.normal(0,var);w=rg.normal(0,cl);ix=np.arange(c0,c1)%n;a[r*h:(r+1)*h][:,ix]=np.array(base)+t+np.array([w,0,-w]);m[r*h:(r+1)*h,(c0+np.arange(joint))%n]=1
        m[r*h:r*h+joint]=1
    a[nr*h:]=base;st=G(np.random.default_rng(2).standard_normal((n,n)).astype('f4'),(1.2,14),mode='wrap');st/=st.std()
    a+=(noise(n,.9)*grain*.6+st*grain*.6+noise(n,24)*grain*.7)[...,None];m=G(m,.6,mode='wrap');a=a*(1-m[...,None]*.8)+np.array(jc)*m[...,None]*.8;save(name,a);nrm(name+'_n',-m+noise(n,50)*.5,1.)
def wood(n=1536,k=24):
    """좁은 나무널 천장(한 장 2.4m, 널 10cm)"""
    rg=np.random.default_rng(6);a=np.zeros((n,n,3));h=n//k
    for r in range(k):
        x=int(rg.integers(0,n))
        for j in range(2):t=rg.normal(0,9);a[r*h:(r+1)*h][:,(x+np.arange(j*n//2,(j+1)*n//2))%n]=np.array([188,122,66])+t*np.array([1,.8,.6])
    g=G(rg.standard_normal((n,n)).astype('f4'),(1.,40),mode='wrap');g/=g.std();a+=(g*6)[...,None]*np.array([1,.85,.6]);q=(np.arange(n)%h)<2;a[q]*=.62;save('zu_wood',a)
def curtain(name,glass,frame,n=1024,cols=4,rows=1,band=.0,seed=1,inner=None,mw=7):
    """유리 외벽 한 층(가로 cols칸). 비친 하늘빛 얼룩, 세로 살, 가로 살"""
    rg=np.random.default_rng(seed);im=Image.new('RGB',(n,n),glass);a=np.zeros((n,n,3))+np.array(glass,float);y=np.linspace(0,1,n)[:,None,None];a*=1.10-.22*y
    c=n//cols;r=n//rows
    for i in range(cols):
        for j in range(rows):a[j*r:(j+1)*r,i*c:(i+1)*c]+=rg.normal(0,5)
    a+=(noise(n,90)*6)[...,None]
    if inner:
        for i in range(int(inner)):x,w,h=rg.integers(n),int(rg.integers(20,90)),int(rg.integers(60,300));a[n-h:,x:x+w]*=.82
    im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
    for i in range(cols+1):d.rectangle([i*c-mw//2,0,i*c+mw//2,n],fill=frame)
    for j in range(rows+1):d.rectangle([0,j*r-mw//2,n,j*r+mw//2],fill=frame)
    save(name,np.asarray(im).astype(float))
def slit(n=1024):
    """버스 터미널 가운데의 열린 층: 어두운 안쪽, 기둥, 천장 등"""
    im=Image.new('RGB',(n,n),(48,52,54));d=ImageDraw.Draw(im);rg=np.random.default_rng(5);d.rectangle([0,0,n,150],fill=(96,98,96))
    for i in range(4):x=i*256+100;d.rectangle([x,0,x+44,n],fill=(140,142,140));d.rectangle([x+44,0,x+56,n],fill=(80,82,82))
    for i in range(16):x,y=int(rg.integers(n)),170+int(rg.integers(120));d.rectangle([x,y,x+60,y+8],fill=(230,228,210))
    d.rectangle([0,n-260,n,n],fill=(70,76,76));save('zu_slit',np.asarray(im).astype(float)+noise(n,8)[...,None]*3)
def bldg(i,wall,glass,fw,fh,n=1024,k=4):
    """배경 건물 벽: 층 4 x 칸 4. fw, fh: 창이 차지하는 비율"""
    rg=np.random.default_rng(40+i);im=Image.new('RGB',(n,n),wall);d=ImageDraw.Draw(im);s=n//k
    for r in range(k):
        for c in range(k):
            x,y=c*s,r*s;w,h=s*fw,s*fh;t=rg.uniform(.75,1.15);g=tuple(int(min(255,q*t)) for q in glass);x0,y0=x+(s-w)/2,y+(s-h)*.35;d.rectangle([x0,y0,x0+w,y0+h],fill=g)
            if rg.random()<.45:d.rectangle([x0,y0,x0+w,y0+h*rg.uniform(.2,.6)],fill=tuple(int(q*.5+110) for q in g))
            d.line([x0+w/2,y0,x0+w/2,y0+h],fill=tuple(int(q*.7) for q in wall),width=5)
        d.line([0,r*s,n,r*s],fill=tuple(int(q*.86) for q in wall),width=6)
    save('zu_b%d'%i,np.asarray(im).astype(float)+(noise(n,40)*3+noise(n,1.)*1.5)[...,None])
def skydome(w=4096,h=1024):
    """옅게 흐린 하늘: 위 (200,210,222), 지평선 (228,231,233), 얇은 구름. 위쪽 끝이 천정"""
    y=np.linspace(0,1,h)[:,None,None]**.75;a=np.array([200,210,222.])*(1-y)+np.array([228,231,233.])*y;R=np.random.default_rng(9);c=G(R.standard_normal((h,w)).astype('f4'),(14,70),mode='wrap');c/=c.std();e=G(R.standard_normal((h,w)).astype('f4'),(40,160),mode='wrap');e/=e.std();a=a+((np.clip(c,-1.5,2)*3.2+e*4)*np.clip(np.linspace(0,3,h),0,1)[:,None])[...,None]*np.array([1.1,1,.85]);save('zu_dome',a)
def awning(n=512):
    a=np.zeros((n,n,3))+np.array([44,118,176.]);a[:, ::64]*=.85;save('zu_awn',a+noise(n,3)[...,None]*3)
PAL=[[(196,64,52),(214,176,84),(96,132,92),(84,104,150),(232,226,212),(140,92,66),(206,130,142),(64,64,68)],[(236,206,212),(214,60,80),(248,240,226),(180,40,56),(230,180,120),(250,214,190)],[(120,84,56),(196,150,90),(232,214,176),(90,60,44),(170,60,40),(214,180,120)]]
def shelves(k,n=1024):
    """불 켜진 가게 안: 선반과 지어낸 상품. k: 0 잡화, 1 과자, 2 도시락·커피"""
    m=2;N=n*m;im=Image.new('RGB',(N*2,N),((214,204,184),(240,226,218),(150,120,90))[k]);d=ImageDraw.Draw(im);r=np.random.default_rng(12+k);pal=PAL[k];rows=(8,6,6)[k];hh0=N//(rows+1)
    for i in range(rows):
        yy=N-90-i*hh0;q=8;d.rectangle([0,yy-hh0+26,N*2,yy],fill=tuple(int(v*.72) for v in ((214,204,184),(240,226,218),(150,120,90))[k]));d.rectangle([0,yy-hh0+26,N*2,yy-hh0+34],fill=(255,248,226))
        while q<N*2-80:
            ww=int(r.integers(22,80));hh=int(r.uniform(.3,.78)*hh0);c=pal[int(r.integers(len(pal)))];c=tuple(int(v*r.uniform(.8,1.05)) for v in c)
            for z in range(int(r.integers(1,6))):
                if q+ww>N*2-20:break
                if k==1 and ww>50:d.rounded_rectangle([q,yy-hh*.6,q+ww-6,yy],8,fill=c);d.line([q+ww/2,yy-hh*.6,q+ww/2,yy],fill=(250,240,220),width=5)
                else:d.rectangle([q,yy-hh,q+ww-4,yy],fill=c);d.rectangle([q+6,yy-hh*.7,q+ww-10,yy-hh*.4],fill=tuple(min(255,int(v*.5+116)) for v in c))
                q+=ww
            q+=int(r.integers(2,30))
        d.rectangle([0,yy,N*2,yy+20],fill=((160,140,112),(228,222,214),(96,70,50))[k])
    for x in range(0,N*2,N//2):d.rectangle([x,0,x+22,N],fill=((140,124,100),(236,230,224),(80,58,42))[k])
    save('zu_shelf%d'%k,np.asarray(im.resize((n*2,n),Image.LANCZOS)).astype(float))
def show(n=1024):
    """바깥에서 본 진열창: 어두운 유리 너머 불 켜진 안쪽, 옷걸이와 탁자 윤곽"""
    N=n*2;im=Image.new('RGB',(N,n),(92,84,74));d=ImageDraw.Draw(im);r=np.random.default_rng(31);d.rectangle([0,0,N,150],fill=(66,62,58));d.rectangle([0,n-220,N,n],fill=(112,98,82))
    for i in range(18):x=int(r.integers(N));y=int(r.integers(20,130));d.ellipse([x,y,x+30,y+16],fill=(255,236,196))
    for i in range(30):x=int(r.integers(N));w=int(r.integers(40,180));h=int(r.integers(120,460));c=((60,56,54),(150,130,104),(126,60,50),(70,88,104),(190,180,160),(48,70,58))[int(r.integers(6))];d.rectangle([x,n-150-h,x+w,n-150],fill=c)
    for i in range(6):
        x=int(r.integers(N));c=((40,40,46),(150,40,46),(210,200,186))[i%3];d.ellipse([x-26,n-660,x+26,n-590],fill=(214,206,196));d.polygon([(x-70,n-580),(x+70,n-580),(x+52,n-320),(x-52,n-320)],fill=c);d.rectangle([x-40,n-320,x-8,n-120],fill=(50,48,52));d.rectangle([x+8,n-320,x+40,n-120],fill=(50,48,52))
    a=np.asarray(im).astype(float);a=np.stack([G(a[...,i],2.) for i in range(3)],-1);y,x=np.mgrid[:n,:N];st=np.clip(np.sin((x+y*.7)/330.)-.55,0,1)*70;save('zu_show',a+st[...,None]*np.array([.9,1,1.05]))
K=(26,26,28);OR=(236,104,28);YL=(250,200,20);VI=(60,70,190);LG=(130,196,40);YG=(236,208,30);TG=(20,150,140);GN=(0,128,78)
LINES=dict(p78=('8','7',OR,'中央線（快速）','Chuo Line (Rapid)  for Tokyo',None),p910=('10','9',VI,'中央本線（特急）','Chuo Line (Ltd. Express)',None),p1112=('12','11',OR,'中央線（快速）','Chuo Line (Rapid)  for Mitaka',None),p1314=('14','13',LG,'山手線','Yamanote Line',YG),p1516=('16','15',YG,'中央・総武線','Chuo-Sobu Line (Local)',LG),p12=('2','1',TG,'埼京線','Saikyo Line',None),p34=('4','3',(214,96,40),'湘南新宿ライン','Shonan-Shinjuku Line',None),p56=('6','5',(40,110,180),'空港特急・特急','Airport / Limited Express',None))
def atlas():
    im=Image.new('RGB',(W_,H_),(240,240,236));d=ImageDraw.Draw(im);r=np.random.default_rng(8);L=(250,250,248)
    B=lambda k:[round(q) for q in(AZ[k][0]*W_,AZ[k][1]*H_,(AZ[k][2]-AZ[k][0])*W_,(AZ[k][3]-AZ[k][1])*H_)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-4,y-4,x+w+3,y+h+3],fill=c);return x,y,w,h
    for k,a,e,t in(('gk1','甲州街道改札','Kōshū-kaidō Gate','고슈카이도 개찰구'),('gs1','新南改札','New South Gate','신남쪽 개찰구'),('gm1','タワー口改札','Tower Gate','타워 쪽 개찰구')):
        x,y,w,h=bg(k,YL);bold(d,(x+w*.36,y+150),a,180,K,'lm',3);text(d,(x+w*.36,y+300),e,100,K);
        from PIL import ImageFont
        d.text((x+w*.36,y+426),t,font=ImageFont.truetype(KF,74),fill=K,anchor='lm')
        if k=='gk1':[(d.rounded_rectangle([x+60,y+70+i*150,x+160,y+170+i*150],12,fill=K),bold(d,(x+110,y+122+i*150),'車',64,YL,'mm',2),bold(d,(x+190,y+110+i*150),q,56,K,'lm',1),text(d,(x+192,y+160+i*150),e2,30,K)) for i,(q,e2) in enumerate((('京王線','Keio Line'),('小田急線','Odakyu Line'),('地下鉄','Subway')))]
        else:arrow(d,x+110,y+140,70,-90,K);bold(d,(x+210,y+120),'バスのりば',64,K,'lm',2);text(d,(x+212,y+190),'Highway Bus 4F',40,K);arrow(d,x+110,y+350,70,-90,K);bold(d,(x+210,y+340),'東側広場',64,K,'lm',2);text(d,(x+212,y+410),'East Plaza',40,K)
    for k,rows in(('gk2',(('地下鉄　丸ノ内線','Marunouchi Line'),('地下鉄　大江戸線','Oedo Line'),('地下鉄　新宿線','Shinjuku Line'),('西口・都庁方面','West Exit'))),('gs2',(('総合病院','General Hospital'),('歩行者デッキ','Pedestrian Deck'),('観光案内所','Travel Service Center'),('時計広場','Clock Square')))):
        x,y,w,h=bg(k,YL)
        for i,(a,e) in enumerate(rows):xx=x+90+(i%2)*960;yy=y+130+(i//2)*230;d.ellipse([xx,yy-50,xx+100,yy+50],outline=((206,30,60),(190,20,120),(110,160,40),K)[i],width=18) if k=='gk2' else d.rounded_rectangle([xx,yy-50,xx+100,yy+50],14,fill=(GN,K,(30,100,170),K)[i]);bold(d,(xx+140,yy-24),a,76,K,'lm',2);text(d,(xx+142,yy+52),e,48,K)
    def cell(x,y,h,num,col,ja,en):d.rectangle([x,y+20,x+20,y+h-20],fill=col);w=int(h*(.38 if len(num)<6 else .27));bold(d,(x+32,y+h*.36),num,w,K,'lm',2);bold(d,(x+32,y+h*.70),ja,int(h*.17),K,'lm',1);text(d,(x+32,y+h*.89),en,int(h*.11),K)
    for k,gt,ge,ar in(('dirw','甲州街道改札','Koshu-kaido Gate',180),('dire','新南改札','New South Gate',0)):
        x,y,w,h=bg(k,L);d.rectangle([x,y,x+w,y+100],fill=YL);arrow(d,x+60,y+50,40,ar,K);bold(d,(x+130,y+50),gt,64,K,'lm',2);text(d,(x+620,y+50),ge,44,K);arrow(d,x+w-60,y+50,40,0 if ar else 180,K);bold(d,(x+1150,y+50),'タワー口改札',64,K,'lm',2);text(d,(x+1590,y+52),'Tower Gate',40,K)
        for i,a in enumerate((('1・2',TG,'埼京線','Saikyo'),('3・4',(226,110,30),'湘南新宿','Shonan-Shinjuku'),('5・6',(40,110,180),'特急','Ltd. Express'),('7・8',OR,'中央線','Chuo Rapid'),('9・10',VI,'中央本線','Chuo Ltd.'),('11・12',OR,'中央線','Chuo Rapid'),('13〜16',LG,'山手・総武','Yamanote'))):cell(x+30+i*290,y+100,150,*a)
    for k,(a,b,c,ja,en,c2) in LINES.items():
        x,y,w,h=bg(k,c)
        if c2:d.rectangle([x+w//2,y-4,x+w+3,y+h+3],fill=c2)
        t='white' if sum(c)<520 else K;t2='white' if not c2 or sum(c2)<440 else K;bold(d,(x+30,y+h/2),a,104,t,'lm',4);bold(d,(x+w-30,y+h/2),b,104,t2,'rm',4);bold(d,(x+180,y+h*.36),ja,44,t,'lm',2);text(d,(x+182,y+h*.76),en,24,t);bold(d,(x+w-180,y+h*.36),ja,44,t2,'rm',2);text(d,(x+w-182,y+h*.76),en,24,t2,'rm');q=x+w/2;d.rectangle([q-56,y,q+56,y+h],fill='white');arrow(d,q,y+h/2,44,90,K)
        x,y,w,h=bg('v'+k[1:],(26,26,29));bold(d,(x+w/2,y+90),b+'・'+a,72 if len(a+b)<4 else 60,'white','mm',3);d.rectangle([x+20,y+160,x+w-20,y+230],fill=c);bold(d,(x+w/2,y+196),ja[:6],30,t,'mm',1);[(d.ellipse([x+40,y+262+i*46,x+56,y+278+i*46],fill=c),d.line([x+76,y+270+i*46,x+76+int(r.integers(50,120)),y+270+i*46],fill=(200,200,200),width=8)) for i in range(10)];d.line([x+48,y+270,x+48,y+270+9*46],fill=c,width=8)
    for k,n,c,t,e in(('b78','7・8',OR,'中央線（快速）','for Yotsuya, Tokyo'),('b910','9・10',VI,'中央本線（特急）','for Kofu, Matsumoto'),('b1112','11・12',OR,'中央線（快速）','for Nakano, Tachikawa'),('b56','5・6',(40,110,180),'空港特急・特急','Airport Express')):x,y,w,h=bg(k,(34,35,38));bold(d,(x+30,y+54),t,50,'white','lm',2);text(d,(x+32,y+106),e,32,(220,220,220));d.rectangle([x+w-250,y,x+w-238,y+130],fill=c);bold(d,(x+w-120,y+66),n,64 if len(n)<4 else 52,'white','mm',3);d.rectangle([x,y+130,x+w,y+h],fill=(14,14,16));bold(d,(x+40,y+186),'快速　17:42　東京',54,(255,170,60),'lm',1)
    for k,c,t in(('map',(30,90,140),'構内案内図'),('map2',(36,110,80),'駅周辺案内図')):
        x,y,w,h=bg(k,(250,249,242));d.rectangle([x,y,x+w,y+60],fill=c);bold(d,(x+w/2,y+31),t,42,'white','mm',2)
        for i in range(34):a,b=x+14+r.integers(w-150),y+76+r.integers(h-150);d.rectangle([a,b,a+r.integers(40,130),b+r.integers(20,70)],fill=((236,206,160),(214,196,222),(200,220,196),(232,226,210),(196,212,232))[i%5],outline=(150,140,130),width=2)
        for i in range(5):d.line([x+10,y+90+i*(h-120)//5,x+w-10,y+80+(i*137%5)*(h-120)//5],fill=((230,110,30),(120,190,40),(40,90,190),(210,40,60),(90,90,90))[i],width=7)
    x,y,w,h=bg('infop',(28,29,33));d.ellipse([x+165,y+20,x+255,y+110],fill='white');bold(d,(x+210,y+66),'i',84,K,'mm',5);bold(d,(x+210,y+160),'ご案内',56,'white','mm',2);text(d,(x+210,y+226),'Information',50,'white','mm')
    x,y,w,h=bg('info',(28,29,33));d.rectangle([x+16,y+16,x+w-16,y+h-16],fill=(236,243,250));bold(d,(x+w/2,y+56),'のりかえ案内',46,(30,60,120),'mm',1)
    for i in range(15):q=int(r.integers(120,360));d.line([x+40,y+120+i*37,x+40+q,y+120+i*37],fill=((60,90,160),(120,124,130),(220,120,40))[i%3],width=10)
    for k,rows,t in(('dep',2,'中央線（快速）　Chuo Line'),('dep2',2,'山手線　Yamanote Line')):
        x,y,w,h=bg(k,(38,39,43));bold(d,(x+24,y+44),t,46,'white','lm',1)
        for i in range(rows):
            yy=y+96+i*136;d.rectangle([x+14,yy,x+w-14,yy+122],fill=(6,6,8));q=((('快　速','東　京'),('特　急','松　本')) if k=='dep' else (('内回り','渋谷'),('外回り','池袋')))[i];bold(d,(x+30,yy+62),q[0],60,((255,130,40),(110,240,120))[i],'lm',1);bold(d,(x+270,yy+62),f'17:{42+i*7}',66,(255,176,60),'lm',1);bold(d,(x+500,yy+62),q[1],64,(255,240,220),'lm',1)
    x,y,w,h=bg('fare',(248,248,244));bold(d,(x+30,y+36),'きっぷ運賃表　Fare Map',44,K,'lm',2)
    for i in range(6):
        yy=y+90+i*42;c=((130,196,40),(240,110,20),(230,214,30),(60,160,200),(200,60,60),(90,110,190))[i];d.line([x+30,yy,x+w-30,yy+(i%3-1)*10],fill=c,width=6)
        for j in range(21):q=x+40+j*50;v=yy+(i%3-1)*10*(q-x)/w;d.rounded_rectangle([q-18,v-11,q+18,v+11],5,fill='white',outline=(90,90,90),width=2);text(d,(q,v),str(140+10*((i*7+j*3)%60)),15,K,'mm')
    x,y,w,h=bg('mach',(206,210,208));d.rectangle([x-4,y-4,x+w+3,y+76],fill=GN);bold(d,(x+w/2,y+38),'きっぷ・チャージ',36,'white','mm',2);d.rectangle([x+40,y+96,x+w-40,y+260],fill=(40,110,190));[d.rounded_rectangle([x+52+(i%4)*60,y+110+(i//4)*46,x+104+(i%4)*60,y+146+(i//4)*46],6,fill=(236,240,246)) for i in range(12)];d.rectangle([x+50,y+284,x+140,y+310],fill=K);d.rectangle([x+190,y+284,x+290,y+300],fill=K);d.rectangle([x+50,y+330,x+160,y+372],fill=(60,60,66))
    for i,k in enumerate(('poster0','poster1','poster2','poster3','wide0','wide1')):
        x,y,w,h=B(k);q=Image.new('RGB',(600,int(600*h/w)));land(ImageDraw.Draw(q),q,(0,0,600,q.height),i%3);im.paste(q.resize((w,h),Image.LANCZOS),(x,y));bold(d,(x+w/2,y+h*.16),('冬のあかり','海辺の宿','山の湯へ','星の旅','やさしい麦茶　はれの日','歩いて見つける町あるき')[i],52 if i<4 else 60,'white','mm',3)
    for k,c,t,e in(('shop0',(40,40,44),'雑貨　つむぎ','tsumugi'),('shop1',(150,30,40),'焼菓子　こみち','komichi'),('shop2',(20,120,70),'売店　こまどり','komadori'),('shop3',(236,232,222),'珈琲　ひなた','hinata coffee'),('shop4',(60,44,34),'弁当　たまゆら','tamayura'),('shop5',(236,232,222),'花　ことり','kotori flower')):x,y,w,h=bg(k,c);t_='white' if sum(c)<420 else K;bold(d,(x+w*.36,y+h/2),t,74,t_,'mm',3);text(d,(x+w*.80,y+h/2+6),e,40,t_,'mm')
    x,y,w,h=bg('stn',(236,236,232));bold(d,(x+30,y+125),'新宿駅',190,GN,'lm',6);text(d,(x+680,y+130),'Shinjuku Station',98,(70,80,78))
    x,y,w,h=bg('bus',(186,214,206));bold(d,(x+30,y+90),'バスターミナル',110,(40,60,60),'lm',4);text(d,(x+34,y+210),'Bus Terminal  3F-4F',78,(40,60,60))
    x,y,w,h=bg('wc',(30,70,170))
    for q,c in((66,'white'),(182,'white')):d.ellipse([x+q-20,y+30,x+q+20,y+70],fill=c);d.polygon([(x+q-32,y+80),(x+q+32,y+80),(x+q+(16 if q<100 else 42),y+160),(x+q-(16 if q<100 else 42),y+160)],fill=c);d.rectangle([x+q-15,y+160,x+q+15,y+224],fill=c)
    x,y,w,h=bg('ev',L);d.rectangle([x+12,y+14,x+112,y+114],outline=K,width=7);[d.ellipse([x+24+i*28,y+42,x+44+i*28,y+62],fill=K) for i in range(3)];[d.rectangle([x+26+i*28,y+66,x+42+i*28,y+102],fill=K) for i in range(3)];arrow(d,x+182,y+64,46,-90,K)
    x,y,w,h=bg('exitg',(20,150,90));d.rectangle([x+160,y+16,x+280,y+154],fill=(240,250,244));d.ellipse([x+206,y+28,x+232,y+54],fill=(10,100,60));d.line([x+218,y+58,x+210,y+98,x+186,y+138],fill=(10,100,60),width=14);d.line([x+210,y+98,x+242,y+134],fill=(10,100,60),width=14);d.line([x+186,y+72,x+250,y+82],fill=(10,100,60),width=12);arrow(d,x+360,y+85,46,0,'white');arrow(d,x+80,y+85,46,180,'white')
    x,y,w,h=bg('stop',(20,20,22));d.ellipse([x+14,y+14,x+w-14,y+h-14],fill=(236,24,30));d.rectangle([x+34,y+66,x+w-34,y+94],fill='white')
    x,y,w,h=bg('go',(20,20,22));arrow(d,x+w/2,y+h/2,60,-90,(60,250,120))
    x,y,w,h=bg('ic',(20,150,80));bold(d,(x+100,y+76),'IC',100,'white','mm',5);bold(d,(x+100,y+160),'専用',52,'white','mm',2)
    x,y,w,h=bg('nosm',L);d.ellipse([x+12,y+12,x+w-12,y+h-12],outline=(206,30,26),width=16);d.line([x+36,y+36,x+w-36,y+h-36],fill=(206,30,26),width=16)
    x,y,w,h=bg('up',(30,90,170));arrow(d,x+60,y+50,34,-90,'white');bold(d,(x+120,y+52),'上り',62,'white','lm',2);text(d,(x+270,y+56),'Up',44,'white')
    x,y,w,h=bg('note',(248,248,246));d.rectangle([x,y,x+w,y+36],fill=(30,60,140));bold(d,(x+w/2,y+19),'お知らせ',24,'white','mm',1);[d.line([x+12,y+54+i*14,x+70+r.integers(70),y+54+i*14],fill=(90,90,96),width=5) for i in range(10)]
    x,y,w,h=bg('staff',L);bold(d,(x+w/2,y+36),'改札係員',46,K,'mm',2);text(d,(x+w/2,y+78),'Station Staff',28,K,'mm')
    x,y,w,h=bg('fire',(190,24,30));bold(d,(x+w/2,y+h/2),'消火器',36,'white','mm',2)
    x,y,w,h=bg('road',(24,70,160));arrow(d,x+90,y+90,60,-90,'white');bold(d,(x+190,y+60),'初台　Hatsudai',58,'white','lm',2);bold(d,(x+190,y+132),'甲州街道　20',50,'white','lm',2)
    x,y,w,h=bg('taxi',(24,70,160));bold(d,(x+w/2,y+60),'タクシー 3F',72,'white','mm',3)
    x,y,w,h=bg('stick',YL);arrow(d,x+60,y+60,40,180,K);bold(d,(x+130,y+60),'南口・地下鉄',72,K,'lm',3)
    x,y,w,h=bg('green',GN);bold(d,(x+w/2,y+60),'きっぷうりば Tickets',62,'white','mm',3)
    im.save(O+'zu_atlas.png')
KF=next((f for f in('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc','/usr/share/fonts/opentype/unifont/unifont_jp.otf','/usr/share/fonts/opentype/unifont/unifont.otf',FONT) if os.path.exists(f)),FONT)
if __name__=='__main__':
    if len(sys.argv)<2:
        asphalt('zu_asph',(124,123,120));asphalt('zu_road',(84,85,87),spk=1.1);asphalt('zu_red',(146,76,66),spk=1.2,patch=1.2)
        planks('zu_dark',(134,134,130),8.);planks('zu_light',(168,166,160),5.);planks('zu_beige',(164,154,138),5.,nr=6)
        panel('zu_panel',(206,208,206),2,2,.004,dark=.42);panel('zu_mint',(188,206,196),1,2,.006,dark=.45);panel('zu_cream',(222,218,202),4,4,.004,n=2048,var=3.,dark=.6);panel('zu_white',(228,230,226),4,2,.004,dark=.6);panel('zu_gtile',(196,206,196),4,4,.004,n=2048,var=4.,dark=.6);panel('zu_ceilg',(150,152,150),1,2,.004,dark=.5);panel('zu_pinks',(172,142,128),2,3,.006,var=5.,dark=.6);panel('zu_slope',(210,210,200),1,8,.006,dark=.7)
        wood();curtain('zu_glassa',(178,202,196),(214,220,216),cols=4,rows=1,seed=1,inner=5);curtain('zu_glassb',(120,146,148),(206,210,206),cols=4,rows=2,seed=2,inner=20);curtain('zu_glassd',(74,92,98),(60,62,64),cols=4,rows=3,seed=3,inner=8);curtain('zu_tower',(92,128,156),(150,170,184),cols=8,rows=4,seed=4,mw=5);slit()
        for i,a in enumerate((((196,194,186),(70,82,92),.7,.5),((168,150,132),(64,72,80),.55,.5),((214,214,212),(86,104,118),.94,.46),((140,144,146),(74,92,106),.9,.7),((186,176,160),(60,66,72),.45,.6),((224,222,214),(90,100,108),.6,.42))):bldg(i,*a)
        skydome();awning();[shelves(i) for i in range(3)];show()
    atlas();print('그림 완료')
