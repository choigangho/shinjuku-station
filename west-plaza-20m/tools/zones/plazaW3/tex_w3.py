"""서쪽 지하광장 북쪽(plaza_W3)의 그림. 모두 코드로 그린다. 상표, 광고, 상품은 지어낸 것(사진을 따라 그리거나 잘라 쓰지 않음).
pz_floor(+_n) 화강석 바닥, pz_ceil 천장 금속판, pz_at 안내판과 광고 묶음, pz_wall 벽 석재판, pz_road 차도 도장"""
import numpy as np,os,sys
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as G
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/../..')
from tex import text,bold,arrow,FONT
O=HERE+'/../../../game/tex/';R=np.random.default_rng(303)
def noise(n,s):a=G(R.standard_normal((n,n)).astype('f4'),s,mode='wrap');return a/a.std()
def save(n,a):Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n+'.png')
def nrm(n,h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;v=np.stack([-dx,dy,np.ones_like(h)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True);save(n,v*127.5+127.5)
def floor():
    """가로 5장 x 세로 6장, 한 줄씩 반 장 어긋남(옛 floor와 같은 나눔이라 이웃 구역과 줄눈이 이어진다)"""
    n=2048;rows,cols=6,5
    g1,g2,g3=noise(n,.8),noise(n,1.7),noise(n,3.2)
    a=np.array([163,153,141.])[None,None]+(g1*5+g2*4+g3*2)[...,None]
    for lo,c in((1.25,(-46,-46,-45)),(1.9,(-30,-32,-34))):                       # 검은 운모
        m=np.clip((noise(n,1.15)-lo)*2.4,0,1);a+=m[...,None]*np.array(c)
    m=np.clip((noise(n,1.6)-1.35)*2,0,1);a+=m[...,None]*np.array((26,25,24.))    # 흰 석영
    m=np.clip((noise(n,2.0)-1.5)*2,0,1);a+=m[...,None]*np.array((16,5,-4.))      # 옅은 붉은 장석
    ye=np.linspace(0,n,rows+1).astype(int);xe=np.linspace(0,n,cols+1).astype(int);j=np.zeros((n,n),'f4');h=np.zeros((n,n),'f4')
    for r in range(rows):
        off=(xe[1]//2 if r%2 else 0);j[(ye[r]+np.arange(-2,3))%n]=1
        for c in range(cols):
            xs=(np.arange(xe[c],xe[c+1])+off)%n;t=R.normal(0,3.4);w=R.normal(0,1.1);a[np.ix_(np.arange(ye[r],ye[r+1]),xs)]+=np.array([t+w,t,t-w])
            h[np.ix_(np.arange(ye[r],ye[r+1]),xs)]+=(np.linspace(-1,1,len(xs))[None]*R.normal(0,.6)+np.linspace(-1,1,ye[r+1]-ye[r])[:,None]*R.normal(0,.6))
            j[np.ix_(np.arange(ye[r],ye[r+1]),(xe[c]+off+np.arange(-2,3))%n)]=1
    b=G(j,1.,mode='wrap');soil=G(j,9,mode='wrap')*.55
    a=a*(1-soil[...,None]*np.array([.16,.17,.19]))*(1-b[...,None]*.62)+np.array([74,68,60.])*b[...,None]*.62
    a+=(noise(n,110)*2.2+noise(n,34)*1.2)[...,None];save('pz_floor',a);nrm('pz_floor_n',h*.9-b*1.3+noise(n,1.2)*.02+noise(n,70)*.35,1.1)
def ceil():
    """반광 금속 도장판: 아주 옅은 물결과 먼지. 줄눈은 모형으로 만든다"""
    n=1024;a=np.array([214,210,203.])[None,None]+(noise(n,90)*1.8+noise(n,20)*.7+noise(n,.8)*.8)[...,None]
    d=np.clip(noise(n,1.4)-3.1,0,1)*30;save('pz_ceil',a-d[...,None])
def wall():
    """벽 석재판(가로 0.9 x 세로 0.6m 넉 장 x 여섯 단): 크림색 대리석 느낌. 줄눈 5mm"""
    n=1024;v=np.abs(noise(n,46)+noise(n,12)*.35);a=np.array([205,199,186.])[None,None]+(noise(n,60)*4+noise(n,1)*1.6)[...,None]-np.clip(.22-v,0,1)[...,None]*np.array([50,56,66.]);b=a.copy()
    for r in range(6):
        for c in range(4):
            y0,y1,x0,x1=r*n//6,(r+1)*n//6,c*n//4,(c+1)*n//4;b[y0:y1,x0:x1]=np.roll(a,tuple(R.integers(n,size=2)),(0,1))[y0:y1,x0:x1]+R.normal(0,2.2);b[y0:y0+2,x0:x1]=[128,122,112];b[y0:y1,x0:x0+2]=[128,122,112]
    save('pz_wall',b)
# ---------------- 안내판 묶음 4096 x 4096
W=4096;Hh=4096;AT={}
im=Image.new('RGB',(W,Hh),(236,236,234));d=ImageDraw.Draw(im);K=(28,28,32);NV=(30,44,120)
SKY=np.zeros(W,int)
def slot(k,w,h):
    """가장 낮은 빈자리에 놓는다"""
    best=min((int(SKY[x:x+w+4].max()),x) for x in range(0,W-w-3,2));y,x=best;SKY[x:x+w+4]=y+h+4;x+=2;y+=2;assert y+h<Hh,k;AT[k]=(x/W,y/Hh,(x+w)/W,(y+h)/Hh);return x,y
def man(x,y,s,c,wm=False):
    d.ellipse([x-.16*s,y-s*.98,x+.16*s,y-s*.66],fill=c)
    if wm:d.polygon([(x,y-.62*s),(x-.36*s,y-.02*s),(x+.36*s,y-.02*s)],fill=c);d.rectangle([x-.13*s,y-.05*s,x-.03*s,y+.32*s],fill=c);d.rectangle([x+.03*s,y-.05*s,x+.13*s,y+.32*s],fill=c)
    else:d.rounded_rectangle([x-.25*s,y-.62*s,x+.25*s,y-.02*s],.07*s,fill=c);d.rectangle([x-.17*s,y-.1*s,x-.02*s,y+.32*s],fill=c);d.rectangle([x+.02*s,y-.1*s,x+.17*s,y+.32*s],fill=c)
def chair(x,y,s,c):
    d.ellipse([x-.12*s,y-.5*s,x+.10*s,y-.28*s],fill=c);w=int(.09*s);d.line([(x-.02*s,y-.22*s),(x,y+.1*s),(x+.25*s,y+.1*s),(x+.36*s,y+.38*s)],fill=c,width=w,joint='curve');d.line([(x,y-.08*s),(x+.2*s,y-.08*s)],fill=c,width=int(w*.8));d.arc([x-.34*s,y-.12*s,x+.24*s,y+.46*s],60,250,fill=c,width=int(w*.8))
def item(x,cy,jp,en,ic=None,s=1.):
    """안내판 한 칸: 그림표, 일본어, 영어. 다음 x를 돌려준다"""
    q=int(150*s)
    if ic=='man':man(x+45*s,cy+30*s,96*s,K);man(x+130*s,cy+30*s,96*s,K,True);x+=205*s
    elif ic:
        t,c,f=ic;d.rounded_rectangle([x,cy-q/2,x+q,cy+q/2],16*s,fill=c);bold(d,(x+q/2,cy),t,int((104 if len(t)==1 else 60)*s),f,'mm',2);x+=q+28*s
    bold(d,(x,cy-34*s),jp,int(84*s),K);text(d,(x+3,cy+58*s),en,int(44*s),K)
    return x+max(d.textlength(jp,font=_f(int(84*s))),d.textlength(en,font=_f(int(44*s))))+10
from PIL import ImageFont
def _f(s):return ImageFont.truetype(FONT,s)
def bar(x,cy,h):d.rectangle([x,cy-h/2,x+4,cy+h/2],fill=(160,160,166))
def row(x0,x1,cy,s,its):
    """칸들을 x0~x1에 고르게 벌려 놓는다. 먼저 빈 그림에 그려 너비를 잰다"""
    global d
    keep=d;d=ImageDraw.Draw(Image.new('RGB',(8,8)));ws=[item(0,cy,*i[:2],i[2],s) for i in its];d=keep;g=(x1-x0-sum(ws))/len(its);x=x0
    for k,(i,w) in enumerate(zip(its,ws)):
        item(x,cy,*i[:2],i[2],s);x+=w+g
        if k<len(its)-1:bar(x-g/2,cy,230*s)
def signs():
    M,T,BU,P,E=('M',(214,30,50),'white'),('T',(30,60,150),'white'),('BUS',NV,'white'),('P',NV,'white'),('出',(236,190,20),K);J=('駅',(20,130,70),'white')
    x,y=slot('signA',4090,364);d.rectangle([x,y,x+4090,y+364],fill=(250,250,252));cy=y+182;arrow(d,x+150,cy,86,180,K);arrow(d,x+3940,cy,86,0,K)
    row(x+300,x+3800,cy,1.15,[('お手洗','Restrooms','man'),('丸ノ内線','Marunouchi Line',M),('出口 11–18','Exits 11–18',E),('JR線・地下鉄','JR & Subway Lines',J)])
    x,y=slot('signB',4090,282);d.rectangle([x,y,x+4090,y+282],fill=(250,250,252));cy=y+141;arrow(d,x+110,cy,66,-90,K);arrow(d,x+3980,cy,66,0,K)
    row(x+220,x+3880,cy,.92,[('都庁方面','Metropolitan Govt. Bldg.',None),('タクシー','Taxi',('TAXI',NV,'white')),('バスのりば','Bus Terminal',BU),('駐車場','Parking',P),('お手洗','Restrooms','man')])
    x,y=slot('signBb',4090,282);d.rectangle([x,y,x+4090,y+282],fill=(250,250,252));cy=y+141;arrow(d,x+110,cy,66,180,K);arrow(d,x+3980,cy,66,-90,K)
    row(x+220,x+3880,cy,.92,[('地上出口','Ground Level',E),('JR線','JR Lines',J),('私鉄線','Private Railways',T),('丸ノ内線','Marunouchi Line',M),('大江戸線','Oedo Line',('E',(180,20,90),'white'))])
    x,y=slot('head',4090,138)                                                                   # 기둥 머리띠(한 바퀴에 두 번)
    d.rectangle([x,y,x+4090,y+138],fill=(78,158,26));d.rectangle([x,y,x+4090,y+10],fill=(60,130,24));d.rectangle([x,y+126,x+4090,y+138],fill=(60,130,24))
    for k in range(4):
        a=x+k*1022+511;f=(250,253,246);bold(d,(a,y+48),'ここは 西口地下広場',66,f,'mm',2) if k%2==0 else bold(d,(a,y+48),'West Underground Plaza',56,f,'mm',1);text(d,(a,y+108),'You are here' if k%2==0 else '新宿駅 西口 B1F',30,f,'mm')
def grad(w,h,c0,c1,ang=0):
    t=np.linspace(0,1,h)[:,None]*np.cos(ang)+np.linspace(0,1,w)[None]*np.sin(ang);t=np.clip(t/(np.cos(ang)+np.sin(ang)),0,1)[...,None];return Image.fromarray((np.array(c0)*(1-t)+np.array(c1)*t).astype('u1'))
def bottle(w,h,body,cap,lab,lt,tilt=0):
    """지어낸 음료 병 하나(RGBA). 원통의 밝기 결과 물방울을 넣는다"""
    a=np.zeros((h,w,4),'f4');u=(np.arange(w)+.5)/w*2-1;z=(np.arange(h)+.5)/h
    r=np.interp(z,[0,.09,.10,.13,.24,.34,.90,.97,1],[.34,.34,.40,.36,.62,.92,.92,.88,.70]);U=u[None]/r[:,None];m=np.abs(U)<1;sh=np.sqrt(np.clip(1-U**2,0,1))
    c=np.where((z<.10)[:,None,None],np.array(cap,'f4'),np.array(body,'f4'));L=((z>.42)&(z<.78))[:,None,None];c=np.where(L,np.array(lab,'f4'),c)
    lig=.55+.45*sh+.35*np.exp(-((U+.55)/.10)**2)+.18*np.exp(-((U-.7)/.06)**2);a[...,:3]=np.clip(c*lig[...,None],0,255);a[...,3]=np.clip((1-np.abs(U))*r[:,None]*w/2,0,1)*255*m
    q=Image.fromarray(a.astype('u1'),'RGBA');dd=ImageDraw.Draw(q);bold(dd,(w/2,h*.56),lt[0],int(w*.30),(20,90,50),'mm',2);text(dd,(w/2,h*.68),lt[1],int(w*.12),(20,90,50),'mm')
    for k in range(150):x0,y0=R.random()*w,(.36+.6*R.random())*h;s=1+R.random()*4;dd.ellipse([x0-s,y0-s*1.2,x0+s,y0+s*1.2],fill=(255,255,255,120)) if a[int(min(y0,h-1)),int(x0),3]>200 else None
    return q.rotate(tilt,expand=True,resample=Image.BICUBIC)
def splash(x,y,s,n,B,c=(255,255,255)):
    for k in range(n):
        a=R.random()*6.28;r=s*(.25+R.random()**.6);q=s*.05*(R.random()**2+.12);px,py=x+r*np.cos(a),y+r*np.sin(a)*.8;
        if B[0]+q<px<B[2]-q and B[1]+q<py<B[3]-q:d.ellipse([px-q,py-q,px+q,py+q],fill=c)
def ads():
    w,h=676,690;LM=(190,228,0);L2=(222,244,40)
    x,y=slot('ad0',w,h);im.paste(grad(w,h,LM,L2,.5),(x,y));splash(x+300,y+300,260,60,(x,y,x+w,y+h));b=bottle(210,560,(250,252,250),(236,240,238),(200,232,60),('ライムル','LIMERU'),-16);im.paste(b,(x+140,y+50),b);bold(d,(x+640,y+80),'からだに、',50,(20,70,30),'rm');bold(d,(x+640,y+146),'ひるやすみ。',50,(20,70,30),'rm');text(d,(x+640,y+640),'微炭酸ライム飲料',34,(20,70,30),'rm')
    x,y=slot('ad1',w,h);im.paste(grad(w,h,(250,252,246),(236,246,214)),(x,y));d.rectangle([x,y,x+w,y+84],fill=LM);d.rectangle([x,y+h-110,x+w,y+h],fill=LM)
    d.ellipse([x+90,y+150,x+470,y+530],fill=(226,240,160));d.ellipse([x+150,y+210,x+410,y+470],fill=(204,232,60));b=bottle(170,440,(214,240,120),(60,140,70),(250,250,246),('ライムル','LIMERU'),0);im.paste(b,(x+430,y+130),b);bold(d,(x+30,y+44),'毎日の体を、かろやかに。',46,(24,80,36));bold(d,(x+w/2,y+h-56),'新登場  LIMERU',58,(24,80,36),'mm')
    x,y=slot('ad2',w,h);im.paste(grad(w,h,(196,234,232),(244,252,250)),(x,y))                         # 유리잔과 얼음
    d.polygon([(x+210,y+170),(x+470,y+170),(x+436,y+600),(x+244,y+600)],fill=(222,240,150));d.polygon([(x+210,y+170),(x+470,y+170),(x+464,y+246),(x+216,y+246)],fill=(238,248,244))
    for k in range(9):a,b_=x+235+R.random()*150,y+240+R.random()*250;q=Image.new('RGBA',(86,86),(255,255,255,130)).rotate(R.random()*60,expand=True);im.paste(q,(int(a),int(b_)),q)
    d.ellipse([x+400,y+110,x+540,y+250],fill=(150,200,30));d.ellipse([x+412,y+122,x+528,y+238],fill=(236,246,190))
    for k in range(8):a=k*np.pi/4;d.line([x+470,y+180,x+470+52*np.cos(a),y+180+52*np.sin(a)],fill=(170,210,60),width=5)
    bold(d,(x+36,y+70),'午後三時の、',56,(20,100,90));bold(d,(x+640,y+650),'ライムル ソーダ',50,(20,100,90),'rm')
    x,y=slot('ad3',w,h);im.paste(grad(w,h,L2,LM),(x,y))                                             # 라임 조각 무늬
    for i in range(4):
        for j in range(4):
            cx,cy,r=x+85+i*170+(j%2)*50-20,y+85+j*170,70
            d.ellipse([max(x,cx-r),max(y,cy-r),min(x+w,cx+r),min(y+h,cy+r)],fill=(110,176,20))
            if cx+r<x+w and cx-r>x and cy-r>y and cy+r<y+h:
                d.ellipse([cx-r+9,cy-r+9,cx+r-9,cy+r-9],fill=(244,250,200))
                for k in range(8):a=k*np.pi/4+i;d.pieslice([cx-52,cy-52,cx+52,cy+52],np.degrees(a)+5,np.degrees(a)+40,fill=(200,230,70))
    d.rectangle([x+80,y+270,x+w-80,y+420],fill=(250,252,246));bold(d,(x+w/2,y+345),'すっぱい、は元気。',62,(24,90,36),'mm')
    x,y=slot('ad4',w,h);im.paste(grad(w,h,(252,252,250),(226,238,240)),(x,y))                         # 달리는 사람
    c=(40,64,84);d.ellipse([x+350,y+120,x+430,y+200],fill=c);d.line([(x+380,y+210),(x+320,y+370)],fill=c,width=74)
    for p in([(x+320,y+370),(x+420,y+450),(x+390,y+570)],[(x+315,y+370),(x+230,y+470),(x+110,y+450)],[(x+385,y+230),(x+480,y+290),(x+540,y+230)],[(x+365,y+230),(x+270,y+260),(x+235,y+340)]):d.line(p,fill=c,width=40,joint='curve')
    d.rectangle([x,y+h-90,x+w,y+h],fill=LM);bold(d,(x+w/2,y+h-45),'あしたの自分へ。 LIMERU',44,(24,80,36),'mm');bold(d,(x+30,y+60),'毎朝、一本。',56,c)
    x,y=slot('ad5',w,h);d.rectangle([x,y,x+w,y+h],fill=LM);bold(d,(x+w/2,y+230),'ライム',190,(250,255,235),'mm',6);bold(d,(x+w/2,y+430),'ル。',190,(250,255,235),'mm',6);text(d,(x+w/2,y+610),'新しい緑のソーダ  LIMERU',42,(24,80,36),'mm')
    x,y=slot('wide',1900,760);im.paste(grad(1900,760,LM,L2,.9),(x,y));splash(x+1240,y+330,560,110,(x+700,y,x+1900,y+620));b=bottle(250,640,(250,252,250),(236,240,238),(200,232,60),('ライムル','LIMERU'),-20);im.paste(b,(x+820,y+30),b);bold(d,(x+70,y+190),'駅でひとやすみ。',116,(24,80,36));text(d,(x+76,y+330),'LIMERU  微炭酸ライム',64,(24,80,36));bold(d,(x+1860,y+690),'新登場',80,(24,80,36),'rm')
def boards():
    x,y=slot('pink',220,1400);im.paste(grad(220,1400,(255,40,150),(255,110,190)),(x,y))                 # 분홍 세로 등판
    for i,c in enumerate('休憩とおめかし'):bold(d,(x+110,y+150+i*138),c,110,'white','mm',3)
    man(x+110,y+1240,150,'white',True)
    x,y=slot('orange',330,860);d.rectangle([x,y,x+330,y+860],fill=(232,96,28));d.ellipse([x+75,y+60,x+255,y+240],outline='white',width=26);d.line([(x+110,y+100),(x+220,y+205)],fill='white',width=26)
    for i,c in enumerate('自転車禁止'):bold(d,(x+165,y+340+i*98),c,84,'white','mm',3)
    x,y=slot('blue',560,860);d.rectangle([x,y,x+560,y+860],fill=(246,248,250));d.rectangle([x,y,x+560,y+240],fill=(36,86,170));bold(d,(x+280,y+80),'地下広場のご案内',58,'white','mm');text(d,(x+280,y+170),'Plaza Guide',50,'white','mm')
    for k in range(60):a,b=x+30+R.integers(440),y+270+R.integers(500);d.rectangle([a,b,a+20+R.integers(50),b+16+R.integers(40)],fill=[(214,226,240),(236,226,200),(210,232,210)][k%3])
    d.line([x+40,y+420,x+520,y+470],fill=(240,150,40),width=10);d.line([x+260,y+270,x+230,y+820],fill=(240,150,40),width=10);d.ellipse([x+225,y+420,x+265,y+460],fill=(220,30,40))
    x,y=slot('taxi',340,1000);d.rectangle([x,y,x+340,y+1000],fill=(32,32,36));bold(d,(x+170,y+90),'タクシー',70,'white','mm');text(d,(x+170,y+170),'TAXI',70,'white','mm')
    c=(250,210,40);d.rounded_rectangle([x+60,y+290,x+280,y+380],26,fill=c);d.polygon([(x+100,y+292),(x+130,y+232),(x+215,y+232),(x+245,y+292)],fill=c);[d.ellipse([a-24,y+356,a+24,y+404],fill=(32,32,36)) for a in(x+110,x+230)]
    for i,t in enumerate(('優良タクシー','のりば','2列にお並び','ください')):bold(d,(x+170,y+480+i*80),t,48,'white','mm',1)
    text(d,(x+170,y+900),'Line up in 2 rows',36,(200,200,200),'mm')
    x,y=slot('wc_f',300,760);d.rectangle([x,y,x+300,y+760],fill=(214,44,80));man(x+150,y+330,230,'white',True);bold(d,(x+150,y+540),'女性',90,'white','mm',3);text(d,(x+150,y+640),'Women',56,'white','mm')
    x,y=slot('wc_m',300,760);d.rectangle([x,y,x+300,y+760],fill=(28,74,160));man(x+150,y+330,230,'white');bold(d,(x+150,y+540),'男性',90,'white','mm',3);text(d,(x+150,y+640),'Men',56,'white','mm')
    x,y=slot('ev',420,420);d.rectangle([x,y,x+420,y+420],fill=NV);d.rounded_rectangle([x+80,y+60,x+340,y+290],12,outline='white',width=12);[man(x+140+i*70,y+240,110,'white') for i in range(3)];d.polygon([(x+150,y+48),(x+190,y+48),(x+170,y+16)],fill='white');d.polygon([(x+230,y+16),(x+270,y+16),(x+250,y+48)],fill='white');bold(d,(x+210,y+350),'エレベーター',58,'white','mm')
    x,y=slot('shuthead',1700,150);d.rectangle([x,y,x+1700,y+150],fill=(232,226,206));bold(d,(x+850,y+58),'新宿西口 駅前案内所',70,(70,60,44),'mm',2);text(d,(x+850,y+118),'Shinjuku West Exit Information  平日 9:00–18:00',36,(70,60,44),'mm')
    for i,(t,e,n) in enumerate((('地上出口 11','Exit 11','11'),('地上出口 12','Exit 12','12'))):
        x,y=slot('exit'+n,1040,240);d.rectangle([x,y,x+1040,y+240],fill=(250,204,24));bold(d,(x+130,y+120),n,150,K,'mm',4);d.rectangle([x+250,y+30,x+254,y+210],fill=K);bold(d,(x+290,y+88),'地上・バスのりば',74,K);text(d,(x+294,y+178),'Ground Level / Buses',50,K);arrow(d,x+950,y+120,56,-45,K)
    for i in range(3):
        x,y=slot(f'note{i}',430,610);d.rectangle([x,y,x+430,y+610],fill=(252,252,250));c=[(30,70,150),(190,90,20),(30,120,80)][i];d.rectangle([x,y,x+430,y+110],fill=c);bold(d,(x+215,y+56),['お知らせ','工事のご案内','地下広場をきれいに'][i],[62,56,42][i],'white','mm',2)
        for q in range(10):d.rectangle([x+36,y+150+q*30,x+394-R.integers(150),y+158+q*30],fill=(110,110,114))
        d.rectangle([x+60,y+470,x+370,y+580],fill=[(206,222,242),(246,222,170),(208,236,214)][i]);bold(d,(x+215,y+525),['新宿駅西口','ご協力ください','ありがとう'][i],44,c,'mm',1)
    x,y=slot('gate',900,560);d.rectangle([x,y,x+900,y+560],fill=(252,252,250));d.rectangle([x,y,x+900,y+130],fill=(200,40,40));bold(d,(x+450,y+66),'通行止め  NO ENTRY',72,'white','mm',2);bold(d,(x+450,y+230),'この先の通路は',66,K,'mm');bold(d,(x+450,y+320),'整備のため閉鎖しています',58,K,'mm');text(d,(x+450,y+420),'Passage closed for maintenance.',44,K,'mm');text(d,(x+450,y+490),'地上の歩道をご利用ください',44,K,'mm')
    x,y=slot('police',560,170);d.rectangle([x,y,x+560,y+170],fill=(34,60,40));bold(d,(x+280,y+60),'広場管理室',72,'white','mm',2);text(d,(x+280,y+130),'Plaza Office',44,'white','mm')
    x,y=slot('monitor',700,420);im.paste(grad(700,420,(24,40,90),(40,90,150)),(x,y));bold(d,(x+350,y+90),'西口ひろば だより',62,'white','mm');bold(d,(x+350,y+230),'26°C  くもり',90,(255,230,120),'mm');text(d,(x+350,y+350),'地下広場 6:00–24:00',44,'white','mm')
    x,y=slot('smoke',430,430);d.rectangle([x,y,x+430,y+430],fill=(250,250,250));d.ellipse([x+75,y+30,x+355,y+310],outline=(210,30,40),width=30);d.rectangle([x+130,y+155,x+300,y+185],fill=K);d.line([(x+118,y+72),(x+312,y+268)],fill=(210,30,40),width=30);bold(d,(x+215,y+370),'禁煙 No Smoking',46,K,'mm',1)
    x,y=slot('white',64,64);d.rectangle([x,y,x+64,y+64],fill=(250,250,252))
if __name__=='__main__':
    import json
    floor();ceil();wall();signs();ads();boards();im.save(O+'pz_at.png');json.dump(AT,open(HERE+'/atlas.json','w'));print('atlas used',int(SKY.max()))
