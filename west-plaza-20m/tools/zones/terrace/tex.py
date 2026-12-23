"""서던테라스 쪽 구역의 그림을 전부 코드로 그린다. 사진을 잘라 쓰지 않는다. 가게 이름, 시설 이름, 광고는 모두 지어낸 것."""
import sys,os
_D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_D,'../..'))
import numpy as np,importlib.util as iu
from PIL import Image,ImageDraw,ImageFont
from tex import bold,text,arrow,save,noise,nrm,G,FONT,O
from tex3 import land
_s=iu.spec_from_file_location('zu_tex',os.path.join(_D,'../south/tex.py'));Z=iu.module_from_spec(_s);_s.loader.exec_module(Z)
W_=H_=4096
P=lambda x,y,w,h:(x/W_,y/H_,(x+w)/W_,(y+h)/H_)
AT=dict(navy=P(0,0,1800,360),navy2=P(1810,0,1800,360),yel=P(0,370,1800,240),yel2=P(1810,370,1800,240),tick=P(0,620,1200,240),travel=P(1210,620,2400,200),infoc=P(0,870,1500,220),
 s0=P(0,1100,1400,300),s1=P(1410,1100,1400,300),s2=P(0,1410,1400,300),s3=P(1410,1410,1400,300),s4=P(0,1720,1400,300),s5=P(1410,1720,1400,300),s6=P(0,2030,1400,200),s7=P(1410,2030,1400,200),
 roof=P(2820,1100,1200,420),roof2=P(2820,1530,1200,420),map=P(2820,1960,760,560),wc=P(3590,1960,240,240),ev=P(3590,2210,240,140),
 p0=P(0,2240,440,620),p1=P(450,2240,440,620),p2=P(900,2240,440,620),p3=P(1350,2240,440,620),totem=P(1800,2240,300,900),menu=P(2110,2240,330,520),screen=P(2450,2530,900,520),
 cafe=P(3360,2530,300,300),work=P(3670,2530,300,300),no=P(3360,2840,240,240),arr=P(1520,870,300,220),bench=P(1830,870,600,220),plate=P(2440,870,900,220))
KF=Z.KF;K=(26,26,28)
def tiles(name,cols,n,nx,ny,joint=3,jc=(120,116,108),var=5.,shift=0,size=2048,mix=None,grain=3.):
    """작은 타일 바닥. cols: 색 목록, mix: 고를 확률"""
    rg=np.random.default_rng(len(name)*7+nx);a=np.zeros((size,size,3));w,h=size/nx,size/ny;C=np.array(cols,float);pk=rg.choice(len(cols),(ny,nx),p=mix);y,x=np.mgrid[:size,:size]
    j=np.minimum((y//h).astype(int),ny-1);xx=(x+(j%2)*shift*w)%size;i=np.minimum((xx//w).astype(int),nx-1);a=C[pk[j,i]]+rg.normal(0,var,(ny,nx))[j,i][...,None]
    m=((y%h)<joint)|((xx%w)<joint);a+=(noise(size,1.)*grain+noise(size,40)*grain)[...,None];m=G(m.astype('f4'),.7,mode='wrap')[...,None];a=a*(1-m*.85)+np.array(jc)*m*.85;save(name,a)
def boards(name,base,var,n=1024,k=10,cl=3.,jd=.3,gr=4.):
    """나무 바닥(널 k줄)"""
    rg=np.random.default_rng(len(name)+k);a=np.zeros((n,n,3));h=n/k;y=np.arange(n);r=(y//h).astype(int)
    for q in range(k):
        x=int(rg.integers(0,n));s=r==q
        for j in range(2):t=rg.normal(0,var);c=rg.normal(0,cl);ix=(x+np.arange(j*n//2,(j+1)*n//2))%n;a[np.ix_(np.where(s)[0],ix)]=np.array(base)+t+np.array([c,0,-c]);a[np.ix_(np.where(s)[0],[x%n,(x+1)%n,(x+n//2)%n])]=np.array(base)*.4
    g=G(rg.standard_normal((n,n)).astype('f4'),(1.,30),mode='wrap');g/=g.std();a+=(g*gr)[...,None];a[(y%h)<max(2,h*.05)]*=jd;save(name,a)
def leaves(name,dark,light,n=1024,seed=3,sz=(10,26),cnt=5200):
    """잎이 빽빽한 면"""
    rg=np.random.default_rng(seed);im=Image.new('RGB',(n,n),dark);d=ImageDraw.Draw(im)
    for i in range(cnt):
        t=(i/cnt)**1.2*rg.uniform(.6,1.15);c=tuple(int(np.clip(a+(b-a)*t,0,255)) for a,b in zip(dark,light));x,y=rg.integers(n,size=2);L=rg.uniform(*sz);q=rg.uniform(0,6.283);u=np.array([np.cos(q),np.sin(q)]);w=np.array([-u[1],u[0]])*.32
        for ox in(-n,0,n):
            for oy in(-n,0,n):
                p=np.array([x+ox,y+oy])
                if (p<-40).any() or (p>n+40).any():continue
                d.polygon([tuple(p-u*L/2),tuple(p+w*L*.5),tuple(p+u*L/2),tuple(p-w*L*.5)],fill=c)
    save(name,np.asarray(im).astype(float)+noise(n,60)[...,None]*4)
def facade(name,fn,n=1024):
    im=Image.new('RGB',(n,n));fn(ImageDraw.Draw(im),n,np.random.default_rng(len(name)*13));save(name,np.asarray(im).astype(float)+(noise(n,60)*2.5+noise(n,1.)*1.2)[...,None])
def f_band(d,n,r):                                                                      # 가로띠가 층마다 튀어나온 사무 건물: 한 장이 8m x 3.9m
    d.rectangle([0,0,n,n],fill=(202,204,204));d.rectangle([0,int(n*.30),n,int(n*.86)],fill=(66,80,92));d.rectangle([0,int(n*.30),n,int(n*.37)],fill=(40,48,56))
    for i in range(8):x=i*n//8;t=r.uniform(.8,1.5);d.rectangle([x+6,int(n*.40),x+n//8-6,int(n*.84)],fill=tuple(int(q*t) for q in(70,86,98)));d.rectangle([x-5,int(n*.30),x+5,int(n*.86)],fill=(150,154,156))
    d.rectangle([0,int(n*.12),n,int(n*.14)],fill=(168,170,170));d.rectangle([0,int(n*.88),n,int(n*.90)],fill=(150,152,152))
def f_tower(d,n,r):                                                                     # 회색 돌판과 작은 창의 높은 건물: 8 x 8m, 두 층
    d.rectangle([0,0,n,n],fill=(146,150,156))
    for j in range(2):
        y=j*n//2
        for i in range(4):x=i*n//4;d.rectangle([x+20,y+120,x+n//4-20,y+350],fill=(70,84,100));d.rectangle([x+20,y+120,x+n//4-20,y+170],fill=(96,112,128))
        for k in(0,60,420):d.line([0,y+k,n,y+k],fill=(118,122,128),width=5)
    for i in range(9):d.line([i*n//8,0,i*n//8,n],fill=(126,130,136),width=3)
def f_hotel(d,n,r):                                                                     # 흰 벽에 가로 창이 줄지은 높은 건물: 8 x 7m, 두 층
    d.rectangle([0,0,n,n],fill=(222,224,224))
    for j in range(2):
        y=j*n//2;d.rectangle([0,y+130,n,y+330],fill=(104,132,150))
        for i in range(4):x=i*n//4;d.rectangle([x,y+130,x+70,y+330],fill=(214,216,216));d.rectangle([x+80,y+140,x+n//4-10,y+320],fill=(lambda t:tuple(int(q*t) for q in(98,128,146)))(r.uniform(.85,1.25)))
        d.line([0,y+30,n,y+30],fill=(186,188,188),width=5)
def f_store(d,n,r):                                                                     # 백화점: 흰 격자 틀과 네모 창. 10 x 10m, 창 4 x 4
    d.rectangle([0,0,n,n],fill=(206,206,198));s=n//4
    for j in range(4):
        for i in range(4):
            x,y=i*s,j*s;d.rectangle([x+26,y+40,x+s-26,y+s-54],fill=(64,78,84));d.rectangle([x+40,y+54,x+s-40,y+s-68],fill=(lambda t:tuple(int(q*t) for q in(80,104,108)))(r.uniform(.8,1.5)))
            d.line([x+s//2,y+40,x+s//2,y+s-54],fill=(196,196,188),width=9);d.line([x+26,y+s//2-10,x+s-26,y+s//2-10],fill=(196,196,188),width=7)
        d.line([0,j*s+8,n,j*s+8],fill=(160,158,150),width=7)
    for i in range(5):d.line([i*s,0,i*s,n],fill=(178,176,168),width=5)
def f_teal(d,n,r):                                                                      # 청록빛 유리 격자: 6 x 6m, 4 x 4칸
    s=n//4
    for j in range(4):
        for i in range(4):t=r.uniform(.86,1.14);d.rectangle([i*s,j*s,i*s+s,j*s+s],fill=tuple(int(min(255,q*t)) for q in(120,170,172)));d.polygon([(i*s,j*s+s),(i*s+s*.7,j*s),(i*s+s,j*s),(i*s+s,j*s+30)],fill=tuple(int(min(255,q*t)) for q in(150,196,200)))
    for i in range(5):d.rectangle([i*s-9,0,i*s+9,n],fill=(222,228,226));d.rectangle([0,i*s-9,n,i*s+9],fill=(222,228,226))
def f_curt(d,n,r):                                                                      # 아래층의 큰 유리벽: 8 x 8m
    for i in range(6):
        for j in range(4):t=r.uniform(.8,1.15);d.rectangle([i*n//6,j*n//4,(i+1)*n//6,(j+1)*n//4],fill=tuple(int(q*t) for q in(112,146,146)))
    for i in range(7):d.rectangle([i*n//6-6,0,i*n//6+6,n],fill=(196,202,200))
    for j in range(5):d.rectangle([0,j*n//4-5,n,j*n//4+5],fill=(170,180,178))
def f_track(d,n,r):                                                                     # 선로 바닥: 가로 8m에 선로 두 줄, 세로 8m
    d.rectangle([0,0,n,n],fill=(112,102,92));q=n/8
    for c in(2.,6.):
        for k in range(13):y=k*n/13;d.rectangle([(c-1.05)*q,y,(c+1.05)*q,y+30],fill=(128,122,114))
        for s in(-.533,.533):d.rectangle([(c+s)*q-6,0,(c+s)*q+6,n],fill=(168,146,126))
def f_roof(d,n,r):
    d.rectangle([0,0,n,n],fill=(206,210,210))
    for i in range(16):d.line([0,i*n//16,n,i*n//16],fill=(176,180,180),width=6)
def f_rwall(d,n,r):                                                                     # 돌벽(식당 앞의 베이지 돌)
    d.rectangle([0,0,n,n],fill=(196,188,172))
    for j in range(4):
        for i in range(2):t=r.normal(0,4);x=(i*n//2+(j%2)*n//4)%n;d.rectangle([x,j*n//4,x+n//2,j*n//4+n//4],fill=tuple(int(q+t) for q in(196,188,172)))
        d.line([0,j*n//4,n,j*n//4],fill=(150,142,128),width=6)
        for i in range(2):x=(i*n//2+(j%2)*n//4)%n;d.line([x,j*n//4,x,j*n//4+n//4],fill=(150,142,128),width=5)
def inside(name,n=1024):
    """식당 안: 따뜻한 등, 선반, 의자 윤곽(지어낸 것)"""
    N=n*2;im=Image.new('RGB',(N,n),(74,56,40));d=ImageDraw.Draw(im);r=np.random.default_rng(77);d.rectangle([0,0,N,230],fill=(38,32,28));d.rectangle([0,n-170,N,n],fill=(66,46,32))
    for i in range(12):x=i*N//12;d.rectangle([x+10,300,x+N//12-14,620],fill=((96,70,48),(120,92,64),(60,70,60))[i%3]);[d.rectangle([x+20+k*18,330+j*100,x+30+k*18,390+j*100],fill=((190,140,70),(110,150,120),(180,80,50),(220,210,180))[int(r.integers(4))]) for j in range(3) for k in range(7)]
    for i in range(16):x=int(r.integers(N));y=int(r.integers(120,280));d.line([x+16,0,x+16,y],fill=(20,18,16),width=3);d.ellipse([x-8,y-4,x+40,y+34],fill=(255,214,140))
    for i in range(20):x=int(r.integers(N));d.rectangle([x,n-330,x+90,n-300],fill=(150,104,62));d.rectangle([x+10,n-300,x+18,n-120],fill=(30,24,20));d.rectangle([x+72,n-300,x+80,n-120],fill=(30,24,20));d.rectangle([x+110,n-380,x+160,n-230],fill=(40,34,30))
    a=np.asarray(im).astype(float);save(name,np.stack([G(a[...,i],2.) for i in range(3)],-1))
def cafe_(n=1024):
    """카페 유리벽: 비친 하늘, 어두운 안쪽, 탁자와 등"""
    N=n*2;im=Image.new('RGB',(N,n),(72,78,76));d=ImageDraw.Draw(im);r=np.random.default_rng(5);d.rectangle([0,0,N,140],fill=(120,124,120));d.rectangle([0,n-200,N,n],fill=(86,78,68))
    for i in range(10):x=int(r.integers(N));d.rectangle([x,220,x+int(r.integers(90,260)),n-260],fill=((96,88,76),(58,64,62),(110,100,86))[i%3])
    for i in range(12):x=int(r.integers(N));d.line([x+14,0,x+14,190],fill=(40,42,40),width=4);d.ellipse([x-6,180,x+34,216],fill=(255,226,170))
    for i in range(14):x=int(r.integers(N));d.rectangle([x,n-360,x+120,n-336],fill=(126,96,66));d.rectangle([x+56,n-336,x+64,n-120],fill=(34,32,30));d.rectangle([x-50,n-420,x-14,n-150],fill=(44,38,32))
    a=np.asarray(im).astype(float);a=np.stack([G(a[...,i],3.) for i in range(3)],-1);y,x=np.mgrid[:n,:N];st=np.clip(np.sin((x*1.+y*.5)/260.)-.1,0,1)[...,None]*np.clip(1.1-y/n,0,1)[...,None];save('zt_cafe',a*(1-st*.55)+np.array([176,196,200])*st*.55)
def atlas():
    im=Image.new('RGB',(W_,H_),(240,240,236));d=ImageDraw.Draw(im);r=np.random.default_rng(4)
    def bg(k,c):x,y,w,h=[round(q*4096) for q in(AT[k][0],AT[k][1],AT[k][2]-AT[k][0],AT[k][3]-AT[k][1])];d.rectangle([x-4,y-4,x+w+3,y+h+3],fill=c);return x,y,w,h
    NV=(22,34,74);YL=(250,200,20);GN=(0,128,78);KO=ImageFont.truetype(KF,52)
    for k,(t1,e1),(t2,e2),(t3,e3) in(('navy',('新宿駅 新南改札','New South Gate'),('バスのりば 4F','Highway Buses'),('タクシー 3F','Taxi')),('navy2',('南テラス','South Terrace'),('東口方面','East Side'),('甲州街道','Koshu-kaido Ave.'))):
        x,y,w,h=bg(k,(244,245,246));d.rectangle([x,y+h//2,x+w,y+h],fill=NV);arrow(d,x+80,y+90,50,-90,K);bold(d,(x+160,y+70),'観光案内所',64,K,'lm',2);text(d,(x+162,y+136),'Tourist Information',36,K);d.rounded_rectangle([x+700,y+40,x+800,y+140],12,fill=(20,90,170));bold(d,(x+750,y+94),'i',80,'white','mm',4);bold(d,(x+840,y+70),'歩行者デッキ',64,K,'lm',2);text(d,(x+842,y+136),'Pedestrian Deck',36,K)
        d.rectangle([x+600,y+h//2,x+1200,y+h],fill=GN)
        for i,(a,e) in enumerate(((t2,e2),(t1,e1),(t3,e3))):q=x+i*600;arrow(d,q+60,y+270,40,(180,-90,0)[i],'white');bold(d,(q+120,y+246),a,54,'white','lm',2);text(d,(q+122,y+314),e,34,'white')
    for k,a,e,ko,ar in(('yel','新南改札','New South Gate','신남쪽 개찰구',180),('yel2','甲州街道改札・南口','Koshu-kaido Gate / South Exit','고슈카이도 개찰구',-90)):
        x,y,w,h=bg(k,YL);arrow(d,x+110,y+120,80,ar,K);bold(d,(x+240,y+84),a,110,K,'lm',3);text(d,(x+242,y+186),e,58,K);d.text((x+1250,y+186),ko,font=KO,fill=K,anchor='lm')
    x,y,w,h=bg('tick',(250,250,248));arrow(d,x+110,y+120,80,180,K);d.rectangle([x+220,y+50,x+360,y+190],fill=K);bold(d,(x+400,y+84),'きっぷうりば',100,K,'lm',3);text(d,(x+402,y+186),'Tickets',64,K)
    x,y,w,h=bg('travel',(246,247,248));bold(d,(x+60,y+100),'旅行案内カウンター',96,(24,60,40),'lm',3);text(d,(x+1130,y+104),'Travel Service Counter',86,(24,60,40))
    x,y,w,h=bg('infoc',(56,58,62));bold(d,(x+60,y+110),'まちの案内所',90,'white','lm',2);text(d,(x+760,y+114),'Town Information',70,'white')
    for k,c,t,e in(('s0',(24,24,26),'みなも食堂','MINAMO bakery & table'),('s1',(34,28,24),'あかつき酒場','akatsuki tavern'),('s2',(28,34,40),'かき小屋 なぎさ','NAGISA oyster bar'),('s3',(30,40,34),'こもれび珈琲','KOMOREBI COFFEE'),('s4',(150,58,34),'本と雑貨 まどか','madoka books'),('s5',(40,40,44),'甘味 ゆきあかり','YUKIAKARI sweets')):
        x,y,w,h=bg(k,c);bold(d,(x+w/2,y+118),t,130,(250,246,236),'mm',4);text(d,(x+w/2,y+236),e,62,(240,226,196),'mm')
    for k,c,t in(('s6',(238,236,230),'手織りと器　つづり　tsuzuri'),('s7',(238,236,230),'花と緑　はなむすび　hanamusubi')):x,y,w,h=bg(k,c);bold(d,(x+w/2,y+100),t,78,(50,48,44),'mm',2)
    for k,c,t,e in(('roof',(30,110,170),'新宿時計広場','CLOCK SQUARE'),('roof2',(236,236,232),'駅ビル　つばめ','TSUBAME')):x,y,w,h=bg(k,c);f='white' if k=='roof' else (40,60,110);bold(d,(x+w/2,y+160),t,150,f,'mm',6);text(d,(x+w/2,y+330),e,110,f,'mm')
    x,y,w,h=bg('map',(250,249,242));d.rectangle([x,y,x+w,y+60],fill=(40,60,120));bold(d,(x+w/2,y+31),'周辺案内図　Area Map',40,'white','mm',2)
    for i in range(40):a,b=x+14+r.integers(w-150),y+76+r.integers(h-150);d.rectangle([a,b,a+r.integers(40,130),b+r.integers(20,70)],fill=((236,206,160),(214,196,222),(200,220,196),(232,226,210),(196,212,232))[i%5],outline=(150,140,130),width=2)
    for i in range(5):d.line([x+300+i*24,y+64,x+280+i*30,y+h-6],fill=(110,110,116),width=6)
    x,y,w,h=bg('wc',(30,70,170))
    for q in(66,176):d.ellipse([x+q-20,y+26,x+q+20,y+66],fill='white');d.polygon([(x+q-32,y+76),(x+q+32,y+76),(x+q+(16 if q<100 else 42),y+156),(x+q-(16 if q<100 else 42),y+156)],fill='white');d.rectangle([x+q-15,y+156,x+q+15,y+216],fill='white')
    x,y,w,h=bg('ev',(250,250,248));d.rectangle([x+14,y+18,x+118,y+122],outline=K,width=7);[d.ellipse([x+26+i*28,y+46,x+46+i*28,y+66],fill=K) for i in range(3)];[d.rectangle([x+28+i*28,y+70,x+44+i*28,y+106],fill=K) for i in range(3)];arrow(d,x+180,y+70,44,-90,K)
    for i in range(4):
        x,y,w,h=bg('p%d'%i,(240,240,236));q=Image.new('RGB',(600,int(600*h/w)));land(ImageDraw.Draw(q),q,(0,0,600,q.height),(i+1)%3);im.paste(q.resize((w,h),Image.LANCZOS),(x,y));bold(d,(x+w/2,y+h*.16),('雪の宿','光の並木','南の島へ','街の音楽会')[i],56,'white','mm',3)
    x,y,w,h=bg('totem',(30,96,176));bold(d,(x+w/2,y+110),'いま',90,'white','mm',4);d.ellipse([x+50,y+230,x+250,y+430],fill=(250,248,240));d.line([x+150,y+330,x+150,y+262],fill=K,width=10);d.line([x+150,y+330,x+200,y+350],fill=K,width=10)
    for i,t in enumerate('冬の広場市'):bold(d,(x+w/2,y+500+i*78),t,68,'white','mm',3)
    x,y,w,h=bg('menu',(28,28,30));bold(d,(x+w/2,y+60),'本日の品',52,(250,240,210),'mm',2);[d.line([x+40,y+130+i*44,x+40+int(r.integers(120,240)),y+130+i*44],fill=(220,214,196),width=8) for i in range(8)]
    x,y,w,h=bg('screen',(20,40,80));q=Image.new('RGB',(900,520));land(ImageDraw.Draw(q),q,(0,0,900,520),2);im.paste(q,(x,y));bold(d,(x+w/2,y+90),'星ふる冬のまち',80,'white','mm',4)
    x,y,w,h=bg('cafe',(20,70,56));d.ellipse([x+10,y+10,x+290,y+290],fill=(20,70,56),outline=(240,236,220),width=10);d.rounded_rectangle([x+90,y+110,x+190,y+200],20,fill=(240,236,220));d.arc([x+176,y+120,x+226,y+176],-90,90,fill=(240,236,220),width=12);[d.arc([x+104+i*28,y+56,x+128+i*28,y+100],90,270,fill=(240,236,220),width=8) for i in range(3)]
    x,y,w,h=bg('work',(250,250,248));d.rectangle([x,y,x+w,y+70],fill=(240,180,20));bold(d,(x+w/2,y+36),'工事中',50,K,'mm',2);[d.line([x+30,y+110+i*36,x+30+int(r.integers(120,240)),y+110+i*36],fill=(90,90,96),width=8) for i in range(5)]
    x,y,w,h=bg('no',(250,250,248));d.ellipse([x+18,y+18,x+w-18,y+h-18],outline=(206,30,26),width=20);d.line([x+52,y+52,x+w-52,y+h-52],fill=(206,30,26),width=20)
    x,y,w,h=bg('arr',NV);arrow(d,x+150,y+110,90,-90,'white')
    x,y,w,h=bg('bench',(120,90,60));x,y,w,h=bg('plate',(250,250,248));bold(d,(x+w/2,y+70),'南テラス',84,K,'mm',3);text(d,(x+w/2,y+164),'South Terrace',64,K,'mm')
    im.save(O+'zt_atlas.png')
if __name__=='__main__':
    if len(sys.argv)<2:
        tiles('zt_pave',((176,164,146),(164,140,118),(146,120,102),(150,150,152),(186,178,164)),0,10,10,4,(128,122,112),4.,mix=(.38,.24,.14,.08,.16))
        tiles('zt_pavb',((166,132,110),(156,120,100),(146,112,94),(172,144,122)),0,8,16,4,(120,104,92),4.,.5,mix=(.4,.3,.15,.15))
        tiles('zt_white',((214,210,202),(204,200,192)),0,10,10,4,(150,146,138),3.);tiles('zt_bpave',((196,178,142),(190,172,138),(202,186,152)),0,20,20,3,(146,132,106),3.);tiles('zt_bgrey',((138,140,142),(130,132,136)),0,8,16,4,(100,100,100),3.,.5)
        tiles('zt_mosaic',((142,132,120),(132,122,112),(152,142,130)),0,20,20,8,(96,90,84),5.,size=1024);tiles('zt_orange',((196,112,66),(186,100,58),(202,122,76),(178,96,58)),0,2,20,5,(110,64,42),5.,.5);tiles('zt_ogrey',((176,170,160),(166,162,154)),0,4,16,4,(120,114,106),4.,.5)
        boards('zt_red',(134,84,76),6.);boards('zt_brown',(126,92,74),6.);boards('zt_grey',(132,122,112),7.);boards('zt_cumaru',(150,92,52),9.,k=8);boards('zt_dark',(98,86,78),6.)
        leaves('zt_leaf',(22,34,14),(104,132,58));leaves('zt_leaf2',(26,38,16),(140,156,70),seed=5);leaves('zt_ivy',(18,34,14),(86,124,56),seed=7,sz=(18,40),cnt=2600);leaves('zt_conif',(16,28,12),(84,104,46),seed=9,sz=(8,18),cnt=7000);leaves('zt_aut',(70,38,16),(200,110,50),seed=11)
        for a,b in(('zt_band',f_band),('zt_tow',f_tower),('zt_hotel',f_hotel),('zt_store',f_store),('zt_teal',f_teal),('zt_curt',f_curt),('zt_track',f_track),('zt_roof',f_roof),('zt_rwall',f_rwall)):facade(a,b)
        inside('zt_in');boards('zt_cboard',(166,156,140),3.,n=2048,k=24,cl=1.5,jd=.62,gr=2.);Z.planks('zt_hall',(134,126,112),7.);cafe_()
    atlas();print('그림 완료')
