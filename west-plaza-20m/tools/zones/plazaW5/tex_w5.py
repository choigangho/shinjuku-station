"""JR 서쪽 개찰구 앞(plaza_W5)의 그림. 모두 코드로 그린다. 상표, 가게, 광고는 지어낸 것(사진을 따라 그리거나 잘라 쓰지 않음).
p5_cob, p5_cobn 동심원 돌바닥(남쪽, 북쪽)과 요철, p5_stuc 거친 회반죽 천장, p5_at 전광판·안내판·광고 묶음. 글꼴: Noto Sans CJK, Noto Serif CJK(OFL)"""
import numpy as np,os,sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G,zoom
HERE=os.path.dirname(os.path.abspath(__file__));O=HERE+'/../../../game/tex/';R=np.random.default_rng(505)
FD='/usr/share/fonts/opentype/noto/'
FN=lambda w:FD+('NotoSerifCJK-Bold.ttc' if w=='S' else 'NotoSansCJK-%s.ttc'%{'R':'Regular','M':'Medium','B':'Bold','X':'Black'}[w])
_c={}
def F(s,w='B'):
    k=(int(s),w)
    if k not in _c:_c[k]=ImageFont.truetype(FN(w),int(s),index=0)
    return _c[k]
def noise(h,w,s):a=G(R.standard_normal((h,w)).astype('f4'),s,mode='wrap');return a/a.std()
def save(n,a):Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n+'.png')
def nrm(n,h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;v=np.stack([-dx,dy,np.ones_like(h)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True);return v*127.5+127.5
def cobble(name,PE,PN,cs,W):
    """돌 조각을 동심원으로 깐 바닥. PE x PN(m)마다 되풀이. cs: 원의 중심들. 원과 원 사이는 작은 네모 돌 [계산: 되풀이 간격, 추정: 돌 크기와 색]"""
    H=int(round(W*PN/PE));px=PE/W;x,y=np.meshgrid((np.arange(W)+.5)*px,(np.arange(H)+.5)*px);x=x.astype('f4');y=y.astype('f4');best=np.full(x.shape,1e9,'f4');A=np.zeros_like(best);who=np.zeros(x.shape,'i4')
    for i,(cx,cy) in enumerate(cs):
        dx=(x-cx+PE/2)%PE-PE/2;dy=(y-cy+PN/2)%PN-PN/2;r=np.hypot(dx,dy);k=r<best;best=np.where(k,r,best);A=np.where(k,np.arctan2(dy,dx),A);who=np.where(k,i,who)
    w=.112;ring=np.floor(best/w);fr=best/w-ring;n=np.maximum(1,np.round(2*np.pi*(ring+.5)*w/.112));t=(A/(2*np.pi)+.5)*n+(ring%2)*.5;ti=np.floor(t);ft=t-ti;arc=2*np.pi*np.maximum(best,.05)/n
    e=np.minimum(np.minimum(fr,1-fr)*w,np.minimum(ft,1-ft)*arc);sid=(who*7919+ring.astype('i4')*613+(ti%n).astype('i4')*31)%65521
    q=.062;rmax=3.02 if PN>10 else 2.95                                                     # 바깥은 작은 네모 돌
    gx,gy=np.floor(x/(PE/round(PE/q))),np.floor(y/(PN/round(PN/q)));fx=x/(PE/round(PE/q))-gx;fy=y/(PN/round(PN/q))-gy;e2=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy))*q;s2=(gx.astype('i4')*4111+gy.astype('i4')*269+17)%65521
    out=best>rmax;e=np.where(out,np.minimum(e2,np.abs(best-rmax)+.002),e);sid=np.where(out,s2,sid);T=np.random.default_rng(1);tone=T.normal(0,1,65521).astype('f4')[sid];hue=T.normal(0,1,65521).astype('f4')[sid];tx,ty=(T.normal(0,1,65521).astype('f4')[sid] for _ in(0,1))
    wob=noise(H,W,2.2)*.0011;j=np.clip((.0062-(e+wob))/.0042,0,1)                             # 줄눈 6mm 안팎
    base=np.array([198,196,184.],'f4');a=base+(tone*7)[...,None]+(hue*1.6)[...,None]*np.array([1,.1,-1.2],'f4')
    old=T.random(65521)[sid]<np.where(out,.0006,.0016);a=np.where((old)[...,None],a*.66,a)                          # 갈아 끼운 어두운 돌
    a+=(noise(H,W,.8)*5+noise(H,W,2.4)*3.2)[...,None];soil=noise(H,W,150)*.03+noise(H,W,46)*.022
    a*=(1+soil)[...,None];edge=np.clip(1-(e/.02),0,1);a*=(1-.10*edge)[...,None];a=a*(1-j[...,None]*.80)+np.array([66,60,52.],'f4')*j[...,None]*.80
    save(name,a);dome=np.clip(e/.026,0,1)**.55;h=dome*1.5-j*1.2+noise(H,W,1.4)*.05+noise(H,W,6)*.07;nm=nrm(name,h*2.2,1.);nm[...,2]=np.clip(255*(.95-.75*j-.10*np.clip(noise(H,W,9)*.5,0,1)),0,255);save(name+'_n',nm);print(name,W,H)
def stucco():
    """거친 회반죽 뿜칠. 한 장 2m"""
    n=1024;h=np.clip(noise(n,n,4.6),-.7,1.6)*.75+noise(n,n,2.2)*.35+noise(n,n,9)*.15;a=np.array([206,201,188.],'f4')+(np.clip(h,-1.2,1.5)*5.5+noise(n,n,120)*2+noise(n,n,30)*1.3)[...,None];save('p5_stuc',a);nm=nrm('',h,.55);nm[...,2]=150;save('p5_stuc_n',nm)
def travertine():
    """매끈한 크림색 석회석 기둥: 옅은 가로결과 잔구멍. 한 장 2.4m"""
    n=1024;a=np.array([214,207,187.],'f4')+(G(R.standard_normal((n,n)).astype('f4'),(2.2,40),mode='wrap')*60+noise(n,n,60)*3.5+noise(n,n,14)*1.6+noise(n,n,1.)*1.2)[...,None];h=np.clip(G(R.standard_normal((n,n)).astype('f4'),(1.,3.),mode='wrap')*6-1.75,0,1);save('p5_trav',a*(1-.22*h[...,None]))
# ---------------- 그림 묶음
W,Hh=4096,18000;AT={};im=Image.new('RGB',(W,Hh),(236,236,234));d=ImageDraw.Draw(im);SKY=np.zeros(W,int);K=(26,26,30);WH=(252,252,252);YE=(252,202,18);GR=(20,140,66);NV=(28,40,140)
def slot(k,w,h):
    best=min((int(SKY[x:x+w+4].max()),x) for x in range(0,W-w-3,2));y,x=best;SKY[x:x+w+4]=y+h+4;x+=2;y+=2;assert y+h<Hh,k;AT[k]=(x/W,y/Hh,(x+w)/W,(y+h)/Hh);return x,y
def T(p,t,s,c=K,w='B',a='lm',sp=0):
    if sp:
        x,y=p
        for ch in t:d.text((x,y),ch,font=F(s,w),fill=c,anchor=a);x+=d.textlength(ch,font=F(s,w))+sp
    else:d.text(p,t,font=F(s,w),fill=c,anchor=a)
def wd(t,s,w='B'):return d.textlength(t,font=F(s,w))
def rc(x,y,w,h,c,r=0):d.rounded_rectangle([x,y,x+w,y+h],r,fill=c) if r else d.rectangle([x,y,x+w,y+h],fill=c)
def grad(w,h,c0,c1,ang=0.):
    t=np.linspace(0,1,h)[:,None]*np.cos(ang)+np.linspace(0,1,w)[None]*np.sin(ang);t=np.clip(t/(np.cos(ang)+np.sin(ang)),0,1)[...,None];return Image.fromarray((np.array(c0)*(1-t)+np.array(c1)*t).astype('u1'))
def arrow(x,y,s,deg,c=K):
    a=np.radians(deg);f=np.array([np.cos(a),np.sin(a)]);n=np.array([-f[1],f[0]]);p=np.array([x,y]);w=s*.13;q=lambda u,v:tuple(p+f*u*s+n*v*s)
    d.line([q(-.5,0),q(.46,0)],fill=c,width=int(2*w));d.line([q(.05,-.42),q(.5,0),q(.05,.42)],fill=c,width=int(2*w),joint='curve')
def train(x,y,s,c=WH):rc(x-.34*s,y-.46*s,.68*s,.78*s,c,int(.12*s));rc(x-.25*s,y-.32*s,.5*s,.27*s,(40,40,60));[d.ellipse([x+a*s-.06*s,y+.10*s,x+a*s+.06*s,y+.22*s],fill=(40,40,60)) for a in(-.18,.18)];d.line([(x-.2*s,y+.34*s),(x-.32*s,y+.5*s)],fill=c,width=max(2,int(.06*s)));d.line([(x+.2*s,y+.34*s),(x+.32*s,y+.5*s)],fill=c,width=max(2,int(.06*s)))
def photo(w,h,sky,hills,seed):
    """지어낸 풍경: 하늘 그러데이션, 구름, 겹친 산등성이, 물"""
    q=np.random.default_rng(seed);a=np.asarray(grad(w,h,*sky)).astype('f4');n=zoom(G(q.standard_normal((h//8+2,w//8+2)),(3,9)),8,order=1)[:h,:w];n/=n.std();cl=np.clip(n-.5,0,1.5)*np.linspace(1,.1,h)[:,None];a+=(255-a)*np.clip(cl*.55,0,.9)[...,None]
    for y0,am,c in hills:
        x=np.arange(w);r=sum(q.normal()*am/k**1.1*np.sin(x/w*np.pi*2*k*.8+q.random()*6.28) for k in range(1,26));top=y0*h+r*h*.25;m=(np.arange(h)[:,None]>top[None]);sh=1+.12*np.clip(np.gradient(r)*30,-1,1)+zoom(G(q.standard_normal((h//2+1,w//2+1)),1.5),2,order=1)[:h,:w]*.35;a=np.where(m[...,None],np.array(c,'f4')*sh[...,None],a)
    return Image.fromarray(np.clip(a,0,255).astype('u1'))
def bottle(w,h,body,cap,lab,lt,cl=(20,90,50),tilt=0):
    a=np.zeros((h,w,4),'f4');u=(np.arange(w)+.5)/w*2-1;z=(np.arange(h)+.5)/h;r=np.interp(z,[0,.09,.10,.13,.24,.34,.90,.97,1],[.34,.34,.40,.36,.62,.92,.92,.88,.70]);U=u[None]/r[:,None];m=np.abs(U)<1;sh=np.sqrt(np.clip(1-U**2,0,1));c=np.where((z<.10)[:,None,None],np.array(cap,'f4'),np.array(body,'f4'));L=((z>.42)&(z<.78))[:,None,None];c=np.where(L,np.array(lab,'f4'),c);lig=.55+.45*sh+.35*np.exp(-((U+.55)/.10)**2)+.18*np.exp(-((U-.7)/.06)**2);a[...,:3]=np.clip(c*lig[...,None],0,255);a[...,3]=np.clip((1-np.abs(U))*r[:,None]*w/2,0,1)*255*m
    q=Image.fromarray(a.astype('u1'),'RGBA');e=ImageDraw.Draw(q);e.text((w/2,h*.57),lt[0],font=F(w*.26,'X'),fill=cl,anchor='mm');e.text((w/2,h*.68),lt[1],font=F(w*.12,'B'),fill=cl,anchor='mm')
    for k in range(170):x0,y0=R.random()*w,(.36+.6*R.random())*h;s=1+R.random()*4;e.ellipse([x0-s,y0-s*1.2,x0+s,y0+s*1.2],fill=(255,255,255,120)) if a[int(min(y0,h-1)),int(x0),3]>200 else None
    return q.rotate(tilt,expand=True,resample=Image.BICUBIC)
def led(x,y,w,h,rows):
    """도트 전광판 글씨: 작게 그려 점으로 키운다"""
    s=4;q=Image.new('RGB',(w//s,h//s));e=ImageDraw.Draw(q);n=len(rows);hh=q.height/n
    for i,r in enumerate(rows):
        for t,u,c in r:e.text((u*q.width,hh*(i+.5)),t,font=F(hh*.74,'M'),fill=c,anchor='lm')
    a=np.asarray(q).astype('f4').repeat(s,0).repeat(s,1)[:h,:w];g=np.full(a.shape[:2],.42,'f4');b=np.arange(s);k=((b>0)&(b<s)).astype('f4');M=np.tile(k,(a.shape[1]+s)//s+1);g+=.58*(M[:a.shape[0],None]*M[None,:a.shape[1]] if a.shape[0]<=len(M) else 1);im.paste(Image.fromarray(np.clip(a*g[...,None]*1.12+9,0,255).astype('u1')),(x,y))
OR,RD,GN,CY,YG,VI,WL=(255,104,48),(255,40,52),(150,240,90),(80,200,250),(206,220,84),(190,176,255),(232,228,216)
def boards():
    L=[(('中央・総武線（各駅停車）','Chūō-Sōbu Line (Local)',(250,210,20),'千葉方面 13'),('中央・総武線（各駅停車）','Chūō-Sōbu Line (Local)',(250,210,20),'三鷹方面 16')),(('中央線（快速）','Chūō Line (Rapid)',(240,110,30),'東京方面 7・8'),('中央線（快速）','Chūō Line (Rapid)',(240,110,30),'立川・高尾方面 11・12')),(('中央本線（特急）','Chūō Line (Ltd. Express)',(40,50,190),'甲府・松本方面 9・10'),('成田空港方面','for Narita Airport',(120,120,130),'空港特急')),(('湘南新宿ライン','Shōnan-Shinjuku Line',(230,60,50),'横浜・大宮方面 1–4'),('宇都宮線・高崎線直通','Utsunomiya & Takasaki Lines',(240,130,40),'大宮方面 4')),(('山手線','Yamanote Line',(130,200,50),'渋谷・品川方面 14'),('埼京線・りんかい線直通','Saikyō & Rinkai Lines',(20,160,110),'新木場・大宮方面 1–4'))]
    RW=[[('各停','6:12','千葉','13'),('各停','6:18','津田沼','13'),('各停','6:14','三鷹','16'),('各停','6:21','中野','16')],[('快速','6:14','東京','8'),('快速','6:19','東京','8'),('快速','6:21','高尾','12'),('特快','6:27','青梅','12')],[('特急','7:00','松本','10'),('特急','7:30','甲府','10'),('特急','5:55','成田空港','5'),('特急','6:34','成田空港','5')],[('快速','6:40','小田原','1'),('普通','7:16','逗子','2'),('普通','6:58','高崎','4'),('快速','7:22','宇都宮','4')],[('普通','6:11','渋谷・品川','14'),('普通','6:15','渋谷・品川','14'),('快速','6:23','新木場','1'),('各停','6:31','大宮','4')]]
    for i in range(5):
        w,h=1000,672;x,y=slot(f'bd{i}',w,h);im.paste(grad(w,h,(104,107,108),(84,87,88)),(x,y))
        for j in(0,1):
            u,v=x,y+j*336;t,e,c,dr=L[i][j];b=u+520;rc(b,v+16,34,92,c);T((b-18,v+44),t,36,(232,234,234),'M','rm');T((b-18,v+86),e,23,(206,210,210),'M','rm');T((b+54,v+44),dr,34,(232,234,234),'M');T((b+54,v+86),'Platform '+dr.split()[-1].replace('・',' , ') if ' ' in dr else 'Limited Express',23,(206,210,210),'M');rc(u+12,v+124,w-24,196,(30,27,25));d.line([(u,v+2),(u+w,v+2)],fill=(58,60,61),width=4);rr=[]
            for r in RW[i][j*2:j*2+2]:rr.append([(r[0],.045,RD if r[0]=='特急' else VI if r[0]=='快速' else WL),(r[1],.36 if len(r[1])<5 else .34,YG),*[(ch,.56+k*.27/max(1,len(r[2])-1),OR) for k,ch in enumerate(r[2])],(r[3],.905,OR)])
            led(u+16,v+128,w-32,188,rr)
        d.line([(x,y),(x,y+h)],fill=(50,52,58),width=8);d.line([(x+w-2,y),(x+w-2,y+h)],fill=(50,52,58),width=6)
def signs():
    H=190
    def strip(k,w,bg):x,y=slot(k,w,H);rc(x,y,w,H,bg);return x,y
    def it(x,y,j,e,c=K,ic=None,s=70):
        if ic:rc(x,y+38,114,114,ic[1],14);T((x+57,y+93),ic[0],ic[3] if len(ic)>3 else 78,ic[2],'X','mm');x+=134
        T((x,y+74),j,s,c,'B');T((x+3,y+142),e,s*.52,c,'M');return x+max(wd(j,s),wd(e,s*.52,'M'))
    x,y=strip('sgA',2700,WH);arrow(x+90,y+95,104,-135);rc(x+176,y+30,124,130,K,18);train(x+238,y+100,96);q=x+350
    for j,e,c in(('小田急線','Odakyū Line',(30,110,200)),('京王線','Keiō Line',(210,30,110)),('都営新宿線','Toei Shinjuku Line',(110,180,50)),('大江戸線','Ōedo Line',(190,20,90))):rc(q,y+34,10,122,c);q=it(q+30,y,j,e)+64
    x,y=strip('sgY',2700,YE);arrow(x+110,y+95,120,-90);q=it(x+230,y,'西口地下広場','West Underground Plaza');rc(q+60,y+34,5,122,K);it(q+110,y,'都庁方面','Tokyo Metropolitan Government Office')
    T((x+2660,y+95),'出口 1–18',58,K,'B','rm')
    x,y=strip('sgE',2700,YE);arrow(x+90,y+95,110,-90);q=it(x+200,y,'西口 地上・バスのりば','West Exit  Ground Level / Bus Terminal');arrow(x+2590,y+95,110,0);T((x+2490,y+74),'京王百貨店口・南口方面'.replace('京王百貨店口・',''),66,K,'B','rm');T((x+2490,y+140),'for South Exit',36,K,'M','rm')
    x,y=strip('sgM',2700,WH);arrow(x+90,y+95,104,-90);rc(x+176,y+30,124,130,K,18);train(x+238,y+100,96);q=it(x+340,y,'丸ノ内線','Marunouchi Line',ic=('M',(226,34,44),WH));q=it(q+60,y,'大江戸線 新宿西口駅','Ōedo Line Shinjuku-nishiguchi Sta.',ic=('E',(182,0,90),WH));T((x+2500,y+74),'お手洗・エレベーター',62,K,'B','rm');T((x+2500,y+140),'Restrooms / Elevator',34,K,'M','rm');arrow(x+2600,y+95,104,0)
    x,y=strip('sgB',2700,(44,56,190));q=it(x+300,y,'小田急線 西口地下改札','Odakyū Line  West Underground Gate',WH,s=74);rc(q+60,y+30,130,130,WH,18);train(q+125,y+98,96,(44,56,190));arrow(q+290,y+95,110,0,WH);q=it(q+620,y,'地上改札','Ground Gate',WH);arrow(q+110,y+95,104,-45,WH)
    x,y=slot('hsb',2400,640);rc(x,y,2400,640,(38,48,176));rc(x+70,y+70,2260,500,(44,36,58));arrow(x+330,y+320,300,90,(226,60,110));T((x+640,y+230),'地下のフロア',96,(236,228,236),'M');T((x+640,y+400),'食料品売場',210,(250,246,250),'B');T((x+1760,y+250),'ツムカゼ',110,(236,228,236),'B');T((x+1760,y+400),'百貨店',110,(236,228,236),'B')
    x,y=slot('win',900,640);rc(x,y,900,640,(214,170,92));rc(x,y,900,150,(240,214,150));rc(x,y+250,900,70,(150,92,40));rc(x,y+420,900,220,(128,96,58));rc(x+620,y,30,640,(176,128,66));rc(x+650,y+120,250,300,(228,190,116));im.paste(im.crop((x,y,x+900,y+640)).filter(ImageFilter.GaussianBlur(5)),(x,y))
    x,y=slot('tv',1200,700);rc(x,y,1200,700,(120,196,70));rc(x,y,1200,86,(40,120,60));T((x+30,y+44),'きょうの運行情報',54,WH);p=(20,60,30)
    for a in range(5):d.line([(x+70,y+170+a*110),(x+1130,y+170+a*110)],fill=p,width=9);[rc(x+110+k*150-12,y+158+a*110,24,24,(236,250,220)) for k in range(7) if (k*3+a)%4]
    for a in(260,560,860):d.line([(x+a,y+150),(x+a,y+630)],fill=p,width=9);rc(x+a-50,y+290,100,60,(240,250,226));T((x+a,y+320),('新宿','三鷹','東京')[a//300],34,p,'B','mm')
    x,y=slot('lot',1800,250);rc(x,y,1800,250,(66,54,150));[rc(x+40+k*440,y+45,400,160,((206,30,40),WH,(210,206,214),(206,30,40))[k],10) for k in range(4)];T((x+240,y+126),'宝くじ',104,WH,'X','mm');T((x+680,y+126),'数字えらび',70,(40,40,60),'X','mm');T((x+1120,y+126),'当せん案内',70,(40,50,120),'B','mm');T((x+1560,y+126),'宝くじ',104,WH,'X','mm')
    x,y=slot('lkb',1000,300);rc(x,y,1000,300,(66,126,206));T((x+40,y+110),'大型ロッカー',84,WH);T((x+42,y+190),'Large Coin Lockers',44,WH,'M');[rc(x+640+k*110,y+60,90,150,WH,10) for k in range(3)];T((x+42,y+246),'スーツケースも入ります',34,WH,'M')
    x,y=slot('blk',560,1200);rc(x,y,560,1200,(20,20,22))
    for k,ch in enumerate('喫茶まどろみ椅子'):T((x+380,y+98+k*106),ch,104,WH if k>1 else (250,190,30),'X','mm')
    for k,ch in enumerate('階段のぼって、すぐ'):T((x+190,y+110+k*62),ch,54,WH,'M','mm')
    T((x+60,y+1100),'2F',90,WH,'X');d.line([(x+300,y+1140),(x+360,y+1140),(x+360,y+1090),(x+420,y+1090),(x+420,y+1040),(x+490,y+1040)],fill=WH,width=10)
    x,y=slot('mor',420,1250);rc(x,y,420,1250,(232,96,24))
    for k,ch in enumerate('地下食堂街'):T((x+210,y+260+k*190),ch,170,WH,'X','mm')
    arrow(x+210,y+90,120,-90,WH)
    x,y=slot('rpat',900,800);rc(x,y,900,800,(120,180,156))
    for k in range(420):u,v=x+R.integers(0,860),y+R.integers(0,760);q=abs(v-y-380)>210;(rc(u,v,30,30,((200,40,44),(240,236,226),(224,120,110))[k%3],8) if q and v<y+770 else None)
    x,y=slot('gal',2700,300);im.paste(grad(2700,300,(112,176,186),(98,160,172),.2),(x,y));T((x+1350,y+130),'WEST  GALLERY',150,(34,54,60),'S','mm');T((x+1350,y+240),'時計と宝飾の店   B1 – 1F',44,(34,54,60),'M','mm')
    x,y=slot('gtag',300,300);rc(x,y,300,300,(66,54,150));T((x+150,y+130),'ツムカゼ',58,WH,'B','mm');T((x+150,y+200),'百貨店',46,WH,'M','mm')
    x,y=slot('cafe',1200,240);rc(x,y,1200,240,(206,216,206));T((x+470,y+100),'喫茶 まどろみ椅子',84,(50,40,38),'S');T((x+474,y+196),'2F COFFEE & SANDWICHES',42,(50,40,38),'M');p=[(x+60,y+200),(x+130,y+200),(x+130,y+150),(x+200,y+150),(x+200,y+100),(x+270,y+100),(x+270,y+50),(x+350,y+50)];d.line(p,fill=(70,60,56),width=14);d.line([(x+110,y+110),(x+230,y+30)],fill=(200,50,40),width=14)
    x,y=slot('hy',2100,210);rc(x,y,2100,210,YE);arrow(x+130,y+105,130,-90);T((x+260,y+76),'西新宿方面',82,K);T((x+264,y+158),'for Nishi-Shinjuku',42,K,'M');T((x+880,y+76),'高層ビル街方面',82,K);T((x+884,y+158),'for Skyscraper District',42,K,'M');T((x+1640,y+76),'都庁方面',82,K);T((x+1644,y+158),'Metropolitan Govt.',42,K,'M')
    x,y=slot('jr',2100,210);rc(x,y,2100,210,(16,150,74));rc(x,y+192,2100,18,(120,214,90));T((x+300,y+96),'ＪＲ線'.replace('ＪＲ','JR'),130,WH,'X');T((x+720,y+80),'新宿駅',86,WH);T((x+724,y+156),'Shinjuku Station',40,WH,'M');T((x+1360,y+80),'西口',86,WH);T((x+1364,y+156),'West Gate',40,WH,'M')
    x,y=slot('jrw',500,860);im.paste(grad(500,860,(86,190,66),(62,164,58)),(x,y));T((x+250,y+110),'JR線',110,WH,'X','mm');T((x+250,y+250),'新宿駅',96,WH,'B','mm');T((x+250,y+430),'西口',170,WH,'X','mm');T((x+250,y+570),'West Gate',58,WH,'B','mm');T((x+250,y+660),'西检票口  서쪽 개찰구',38,WH,'M','mm');T((x+250,y+780),'Shinjuku Station',44,WH,'M','mm')
    x,y=slot('tix',2700,250);rc(x,y,2700,250,(248,250,249));rc(x,y,2700,34,GR);rc(x,y+216,2700,34,GR);rc(x+120,y+64,120,120,GR,16);T((x+180,y+122),'席',86,WH,'X','mm');T((x+280,y+96),'新幹線・特急',74,K);T((x+284,y+168),'Shinkansen / Limited Express',38,K,'M');rc(x+1480,y+64,120,120,K,16);T((x+1540,y+122),'定',86,WH,'X','mm');T((x+1640,y+96),'定期券',74,K);T((x+1644,y+168),'Commuter Pass',38,K,'M')
    x,y=slot('fare',2700,330);rc(x,y,2700,330,(246,248,246));rc(x+10,y+10,150,310,(24,120,190));T((x+85,y+120),'JR線',44,WH,'B','mm');T((x+85,y+190),'きっぷ',40,WH,'B','mm');T((x+85,y+240),'運賃表',36,WH,'M','mm')
    C=[(130,200,50),(240,110,30),(250,210,20),(230,60,50),(20,160,110),(40,50,190),(20,150,200),(150,100,60)]
    for k in range(16):
        yy=y+26+k*19;q=x+190+R.integers(300);p=[(q,yy)]
        while q<x+2560:q+=int(R.integers(70,240));p.append((min(q,x+2670),int(np.clip(p[-1][1]+R.choice([-19,0,0,0,19]),y+20,y+312))))
        d.line(p,fill=C[k%8],width=4)
        for a,b in zip(p,p[1:]):
            for t in(0,.33,.66):u,v=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t;rc(u-9,v-7,34,14,(252,252,250));T((u-8,v),str(150+10*int(R.integers(80))),12,(40,40,40),'R')
    x,y=slot('tkh',2700,190);rc(x,y,2700,190,(248,250,249));rc(x,y,2700,16,GR);rc(x,y+150,2700,40,GR);rc(x+60,y+36,96,96,GR,12);T((x+108,y+82),'席',68,WH,'X','mm');T((x+190,y+84),'きっぷうりば  当日分',74,K);T((x+1100,y+84),'Ticket Office (Today\'s Tickets)',62,K,'M');led(x+2230,y+36,420,96,[[('営業中',.1,OR)]])
    x,y=slot('tks',420,190);rc(x,y,420,190,WH);rc(x+16,y+20,150,150,GR,14);d.ellipse([x+72,y+36,x+104,y+68],fill=WH);d.line([(x+84,y+76),(x+92,y+116),(x+128,y+120),(x+142,y+156)],fill=WH,width=15,joint='curve');d.arc([x+42,y+84,x+116,y+156],40,240,fill=WH,width=11);T((x+184,y+70),'きっぷ',56,K);T((x+184,y+118),'うりば',46,K);T((x+186,y+160),'Ticket Office',28,K,'M')
    for k,(t,e) in enumerate((('エスカレーター','点検中'),('食品フロア B2F','ツムカゼ百貨店'))):x,y=slot(f'hs{k}',900,220);rc(x,y,900,220,WH if k==0 else (54,50,160));c=K if k==0 else WH;T((x+40,y+86),t,80,c);T((x+44,y+172),e,46,c,'M');arrow(x+790,y+110,110,135,c)
def ads():
    x,y=slot('A0',700,1100);im.paste(grad(700,1100,(250,252,255),(196,220,244)),(x,y));T((x+350,y+200),'みどり坂',130,(20,60,150),'S','mm');T((x+350,y+350),'大学',150,(20,60,150),'S','mm');T((x+350,y+500),'西新宿キャンパス',54,(20,60,150),'M','mm');rc(x,y+640,700,460,(24,64,170));T((x+350,y+740),'オープンキャンパス',62,WH,'B','mm');T((x+350,y+850),'毎週土曜 開催',62,YE,'B','mm');T((x+350,y+980),'新宿駅から徒歩で',44,WH,'M','mm')
    x,y=slot('A1',1700,1050);im.paste(photo(1700,760,((96,150,220),(226,236,240)),((.62,.20,(70,120,60)),(.74,.16,(60,140,50)),(.88,.10,(90,170,54))),4),(x,y));rc(x,y+760,1700,290,(250,252,250));T((x+80,y+860),'風が、いちばんの ごちそう。',84,(40,80,50),'S');T((x+84,y+970),'高原のホテル 白樺の丘   とおね谷温泉郷 下車',46,(60,70,60),'M')
    x,y=slot('A2',1400,1050);im.paste(grad(1400,740,(14,26,84),(50,110,210),.5),(x,y))
    for k in range(26):u=x+R.integers(1300);v=y+R.integers(660);w_=R.integers(30,110);rc(u,v,min(w_,x+1390-u),min(R.integers(40,220),y+730-v),tuple(int(c) for c in np.array([60,120,220])*(0.5+R.random()*.7)))
    rc(x+300,y+330,800,360,(16,20,36),20);rc(x+320,y+350,760,320,(90,170,240),8);T((x+700,y+510),'BUSINESS 2027',80,WH,'X','mm');rc(x,y+740,1400,310,(250,252,252));T((x+70,y+850),'つながる会議、はじまる朝。',80,(20,40,110));T((x+74,y+960),'オフィスのひきだし  レンタル会議室',44,(70,76,90),'M')
    x,y=slot('A3',1400,1050);rc(x,y,1400,270,(214,24,34));T((x+700,y+130),'合格、おめでとう!!',140,WH,'X','mm');rc(x,y+270,1400,430,(34,38,150));T((x+60,y+400),'難関大',130,WH,'X');T((x+560,y+400),'1,204',170,YE,'X');T((x+1080,y+420),'名合格',90,WH,'B');T((x+60,y+590),'現役生のための毎日演習',84,WH,'B');rc(x+1000,y+500,360,180,(250,240,120));T((x+1180,y+560),'無料体験',64,(200,30,40),'X','mm');T((x+1180,y+630),'受付中',52,K,'B','mm');rc(x,y+700,1400,350,(20,150,150));T((x+700,y+820),'そらみね予備校',160,WH,'X','mm');T((x+700,y+970),'新宿西口校   B1 広場より徒歩 3分',56,WH,'M','mm')
    x,y=slot('A4',700,1100);im.paste(grad(700,1100,(240,240,244),(210,216,226)),(x,y));d.ellipse([x+240,y+140,x+460,y+380],fill=(228,186,150));d.pieslice([x+220,y+100,x+480,y+360],170,370,fill=(30,26,30));d.polygon([(x+110,y+760),(x+190,y+450),(x+350,y+400),(x+510,y+450),(x+590,y+760)],fill=(28,36,60));d.polygon([(x+300,y+410),(x+350,y+560),(x+400,y+410)],fill=WH);d.polygon([(x+338,y+440),(x+362,y+440),(x+376,y+620),(x+350,y+660),(x+324,y+620)],fill=(200,30,50));rc(x,y+760,700,340,(24,40,160));T((x+350,y+860),'新宿校',120,WH,'X','mm');T((x+350,y+1000),'春期講習 受付開始',58,YE,'B','mm')
    for i,(c0,c1,t,u,f) in enumerate((((214,28,38),(236,80,60),'冬のコート、','はじめました。',WH),((250,248,244),(236,222,214),'まっ白な、','いち日。',(60,40,50)),((30,30,40),(74,70,96),'夜を走る','コーヒー。',(250,230,190)))):  # 남쪽으로 이어지는 큰 광고
        w,h=1700,900;x,y=slot(f'R{i}',w,h);im.paste(grad(w,h,c0,c1,.7),(x,y));cx=x+1230
        if i<2:
            for k,(a,s) in enumerate(((cx-250,1.),(cx+180,1.08))):c=(((250,250,250),(40,44,60)) if i==0 else ((236,140,150),(120,160,200)))[k];d.ellipse([a-62*s,y+110,a+62*s,y+250],fill=(226,184,150));d.pieslice([a-74*s,y+86,a+74*s,y+236],165,375,fill=(50,34,28));d.polygon([(a-60*s,y+260),(a+60*s,y+260),(a+190*s,y+900),(a-190*s,y+900)],fill=c);d.line([(a-70*s,y+290),(a-170*s,y+600)],fill=c,width=66);d.line([(a+70*s,y+290),(a+150*s,y+600)],fill=c,width=66);d.line([(a,y+280),(a,y+900)],fill=tuple(int(q*.82) for q in c),width=7)
        else:d.ellipse([cx-300,y+150,cx+300,y+750],fill=(248,246,240));d.ellipse([cx-250,y+200,cx+250,y+700],fill=(58,32,20));d.ellipse([cx-150,y+280,cx+60,y+430],fill=(120,74,44));d.arc([cx+250,y+330,cx+430,y+560],-90,90,fill=(248,246,240),width=46)
        T((x+70,y+300),t,(108,140,140)[i],f,'S');T((x+70,y+460),u,(108,140,140)[i],f,'S');T((x+94,y+790),('ツムカゼ百貨店  婦人服 3F','ツムカゼ百貨店  化粧品 1F','喫茶 まどろみ椅子  西口地下')[i],56,f,'M')
    # 기둥 화면 두 가지
    x,y=slot('sc0',620,1090);im.paste(grad(620,1090,(18,60,54),(120,190,120)),(x,y))
    for k in range(90):a,b=x+R.random()*600,y+R.random()*560;r=6+R.random()*34;c=(40+int(R.random()*70),110+int(R.random()*110),50+int(R.random()*50));d.ellipse([a,b,min(a+r*2,x+619),b+r],fill=c)
    d.ellipse([x+400,y+90,x+560,y+250],fill=(250,206,40));b=bottle(250,720,(226,244,232),(120,200,60),(246,250,246),('ライムル','WATER'));im.paste(b,(x+130,y+270),b);d.ellipse([x+370,y+760,x+560,y+950],fill=(196,232,120));T((x+36,y+76),'すっと、',66,WH,'S');T((x+36,y+166),'澄む朝。',66,WH,'S');rc(x,y+1000,620,90,(232,244,240));T((x+310,y+1046),'ライムル ウォーター',46,(20,90,60),'B','mm')
    x,y=slot('sc1',620,1090);im.paste(photo(620,1090,((30,60,140),(250,190,140)),((.52,.22,(90,80,120)),(.62,.16,(60,60,100)),(.74,.10,(40,60,90)),(.86,.04,(30,60,90))),8),(x,y));T((x+310,y+140),'つぎの休みは、',62,WH,'S','mm');T((x+310,y+240),'みずうみへ。',74,WH,'S','mm');T((x+310,y+1010),'とおね谷温泉郷',56,WH,'B','mm')
    x,y=slot('plogo',700,900);rc(x,y,700,900,(222,218,198));d.polygon([(x+270,y+130),(x+430,y+90),(x+470,y+230),(x+350,y+330),(x+250,y+250)],fill=(70,70,190));d.polygon([(x+330,y+160),(x+420,y+150),(x+400,y+260)],fill=(222,218,198));T((x+350,y+390),'TSUMUKAZE',54,(80,80,150),'B','mm');T((x+330,y+650),'ツムカゼ フード',68,(60,50,160),'X','mm');T((x+330,y+760),'カメラの森',80,(214,34,40),'X','mm');arrow(x+630,y+705,90,-90,(60,50,160))
def stairwall():
    x,y=slot('hw0',2300,620);rc(x,y,2300,620,(250,250,248))                                     # 계단 옆벽 위쪽 판들(파란 머리, 식당, 매장)
    rc(x,y,2300,170,(40,100,206));T((x+520,y+88),'ツムカゼ館',110,WH,'X','mm',);rc(x,y+176,690,444,(44,36,34));T((x+345,y+232),'ツムカゼ館 レストラン街 8F',44,(236,210,150),'S','mm')
    for k in range(6):u,v=x+30+(k%3)*216,y+280+(k//3)*166;c=[(170,60,40),(196,140,60),(120,80,50),(90,120,60),(200,110,70),(150,50,60)][k];rc(u,v,200,150,(226,214,196));d.ellipse([u+30,v+20,u+170,v+130],fill=(250,248,242));d.ellipse([u+50,v+36,u+150,v+114],fill=c);[d.ellipse([u+70+q*14,v+52+(q*37)%40,u+88+q*14,v+68+(q*37)%40],fill=tuple(min(255,int(z*1.35)) for z in c)) for q in range(5)]
    rc(x+700,y+176,1600,200,(238,240,244));T((x+740,y+250),'スポーツ用品 5–6F   食品 B2F',70,(40,50,110),'B');T((x+744,y+330),'地下 1階 連絡通路を直進',44,(40,50,110),'M')
    rc(x+700,y+382,500,238,(206,34,64));T((x+950,y+450),'味めぐり横丁',62,WH,'X','mm');T((x+950,y+550),'地下2F・3F',52,WH,'B','mm');rc(x+1208,y+382,500,238,WH);T((x+1458,y+460),'カメラの森',76,(206,30,40),'X','mm');T((x+1458,y+560),'2F – 7F',56,(70,70,80),'B','mm');rc(x+1716,y+382,584,238,(40,100,206));T((x+1760,y+470),'こちら',80,WH,'B');arrow(x+2140,y+500,130,0,WH)
    def mp(k,w,h,t,bg,seed):
        x,y=slot(k,w,h);q=np.random.default_rng(seed);rc(x,y,w,h,bg)
        for i in range(9):u=x+int(q.integers(20,w-20));d.line([(u,y+70),(u+int(q.integers(-120,120)),y+h-10)],fill=WH,width=int(q.integers(5,16)));v=y+int(q.integers(90,h-20));d.line([(x+8,v),(x+w-8,min(y+h-12,max(y+80,v+int(q.integers(-90,90)))))],fill=WH,width=int(q.integers(5,16)))
        for i in range(150):u,v=x+int(q.integers(14,w-70)),y+int(q.integers(80,h-60));rc(u,v,int(q.integers(12,54)),int(q.integers(10,44)),[(222,206,176),(204,220,196),(206,212,228),(234,214,170),(226,190,180)][i%5])
        d.line([(x+w*.55,y+70),(x+w*.47,y+h-10)],fill=(90,90,96),width=12);rc(x+int(w*.44),y+int(h*.45),int(w*.16),int(h*.09),(220,60,50));T((x+w*.52,y+h*.495),'新宿駅',min(w,h)*.045,WH,'B','mm');rc(x,y,w,64,(250,250,250));T((x+20,y+32),t,40,K,'B')
    mp('mp0',900,900,'駅周辺 立体案内図  Station Area Guide',(232,236,240),3);mp('mp1',980,900,'新宿駅周辺図  Area Map',(232,216,168),5);mp('pmap',640,860,'新宿駅周辺図',(206,212,216),9)
    x,y=slot('gift',860,860);rc(x,y,860,540,(196,28,40));T((x+430,y+70),'ツムカゼ百貨店 11階 催物場にて',44,WH,'M','mm');T((x+430,y+190),'冬の贈りもの',112,WH,'S','mm');T((x+430,y+310),'ギフトセンター',84,WH,'S','mm');rc(x+60,y+390,740,110,(250,240,230));T((x+430,y+446),'全国送料 一律 600円',56,(196,28,40),'B','mm');rc(x,y+540,860,220,(232,200,216));T((x+430,y+600),'婦人靴・ハンドバッグ バーゲン',50,(90,30,70),'B','mm');T((x+430,y+690),'12.19 – 12.25  本館 6階',46,(90,30,70),'M','mm');rc(x,y+760,860,100,(52,48,150));T((x+430,y+810),'ツムカゼ百貨店',56,WH,'B','mm')
    x,y=slot('org',900,640);rc(x,y,900,640,(236,134,14));T((x+60,y+300),'メトロ',120,WH,'B');T((x+60,y+440),'食堂街',120,WH,'B');d.line([(x+60,y+560),(x+820,y+560)],fill=WH,width=16);d.line([(x+730,y+500),(x+826,y+560),(x+730,y+620)],fill=WH,width=16)
    x,y=slot('hrt',480,560);rc(x,y,480,560,(196,190,174));t=np.linspace(0,2*np.pi,90);d.polygon([(x+240+13.6*16*np.sin(a)**3,y+300-14.5*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))) for a in t],fill=(38,78,196));rc(x+70,y+200,340,80,WH);T((x+240,y+240),'まちに、ありがとう。',34,(38,78,196),'B','mm')
    x,y=slot('ylist',560,860);rc(x,y,560,860,YE);T((x+280,y+60),'出口案内  Exits',50,K,'B','mm')
    for k in range(9):rc(x+24,y+116+k*80,70,64,K,8);T((x+59,y+148+k*80),str(k*2+1),40,YE,'B','mm');rc(x+112,y+128+k*80,int(R.integers(220,400)),14,(80,70,20));rc(x+112,y+156+k*80,int(R.integers(160,360)),10,(110,96,30))
def shops():
    x,y=slot('kio',2700,250);rc(x,y,2700,250,(74,60,146));T((x+200,y+128),'駅売店',84,(232,226,250),'M');T((x+520,y+120),'わたげ便',150,(240,236,252),'S');T((x+1700,y+130),'WATAGEBIN',110,(214,206,240),'S')
    def sh(k,w,h):x,y=slot(k,w,h);return x,y
    x,y=sh('sh0',760,900);rc(x,y,760,900,(70,56,150));T((x+380,y+400),'ひと息、つこう。',64,WH,'B','mm');T((x+380,y+540),'まどろみ椅子',100,WH,'X','mm');T((x+380,y+640),'缶コーヒー',50,(220,214,240),'M','mm')
    x,y=sh('sh1',900,900);im.paste(photo(900,900,((170,180,190),(226,226,220)),((.5,.16,(130,134,140)),(.66,.05,(110,112,116))),12),(x,y))
    for k in range(9):u=x+20+k*98;t=240+int(R.integers(0,240));rc(u,y+t,86,620-t,(150+k*5,156+k*4,164+k*3));[rc(u+10+a*24,y+t+20+b*34,14,18,(196,214,226)) for a in range(3) for b in range(max(1,(560-t)//34))]
    rc(x+180,y+420,520,300,(178,26,30),46);rc(x+230,y+330,420,150,(178,26,30),60);rc(x+262,y+356,356,96,(60,80,96),20);[d.ellipse([a-62,y+650,a+62,y+774],fill=(26,26,28)) for a in(x+290,x+590)];[d.ellipse([a-26,y+686,a+26,y+738],fill=(190,190,194)) for a in(x+290,x+590)];rc(x,y+780,900,120,WH);T((x+450,y+840),'ちいさな旅に、赤いくるま。',52,K,'B','mm')
    x,y=sh('sh2',700,900);im.paste(photo(700,900,((40,130,220),(180,226,246)),((.56,.12,(60,130,70)),(.62,.02,(40,150,200)),(.80,.02,(60,180,214))),21),(x,y));rc(x+190,y+640,300,70,(250,200,40),30);d.ellipse([x+290,y+540,x+390,y+640],fill=(226,184,150));T((x+350,y+130),'青い、いち日を。',72,WH,'S','mm');T((x+350,y+850),'ちいさな島めぐり きっぷ',46,WH,'B','mm')
    x,y=sh('non',900,900);rc(x,y,900,900,(238,238,230));B=(40,60,190)
    for r in range(5):
        for c in range(9):
            u,v=x+50+c*100,y+90+r*70;s=8+r*3;f=tuple(int(238-(238-q)*(.25+.18*r)) for q in B);[rc(u+a*s*1.3-s/2,v+b*s*1.3-s/2,s,s,f) for a,b in((0,-1),(1,0),(0,1),(-1,0))]
    rc(x,y+430,900,390,B);T((x+450,y+620),'NONAMIYA',140,WH,'M','mm');T((x+450,y+740),'ノナミヤ  くらしの雑貨',52,WH,'M','mm')
    x,y=sh('nonh',2700,190);rc(x,y,2700,190,(212,216,232));[rc(x,y+16+k*20,2700,7+k%3*2,(120,134,206)) for k in range(8)];rc(x,y,2700,14,(50,66,180));rc(x,y+176,2700,14,(50,66,180));rc(x+2050,y+30,560,130,(238,238,232));T((x+2330,y+96),'NONAMIYA',90,(50,66,190),'B','mm')
    x,y=sh('swh',1500,250);rc(x,y,1500,250,(26,22,22));T((x+750,y+100),'甘味処 ふくろう匙',110,(232,214,170),'S','mm');T((x+750,y+200),'FUKUROSAJI SWEETS',48,(200,180,140),'M','mm')
    x,y=sh('info',1200,1200);rc(x,y,1200,1200,(176,60,66));T((x+600,y+90),'ツムカゼ百貨店のご案内',74,WH,'S','mm')
    for k in range(14):rc(x+50,y+190+k*66,330,54,(248,244,240));T((x+66,y+217+k*66),f'{14-k}F',34,(176,60,66),'B');rc(x+140,y+208+k*66,int(R.integers(100,220)),16,(120,110,110))
    for a,b,w,h,c,t in((420,190,350,300,(250,240,230),'今週の催し'),(800,190,350,300,(230,240,250),'レストラン街'),(420,520,350,520,(200,30,40),'冬の福袋'),(800,520,350,520,(54,60,160),'営業時間')):rc(x+a,y+b,w,h,c);T((x+a+w/2,y+b+50),t,48,K if sum(c)>500 else WH,'B','mm');[rc(x+a+30,y+b+100+q*34,int(w-60-R.integers(120)),12,(120,120,120) if sum(c)>500 else (230,226,226)) for q in range(int((h-130)//34))]
    x,y=sh('depa',1300,420);rc(x,y,1300,420,(214,186,146));T((x+650,y+170),'ツムカゼ百貨店',150,(60,54,170),'X','mm');T((x+650,y+330),'TSUMUKAZE  DEPARTMENT STORE',58,(60,54,170),'M','mm')
    x,y=sh('grn',240,900);rc(x,y,240,900,GR);d.ellipse([x+30,y+60,x+210,y+240],fill=WH);d.ellipse([x+104,y+84,x+134,y+114],fill=GR);d.line([(x+114,y+124),(x+120,y+160),(x+154,y+162),(x+166,y+198)],fill=GR,width=15,joint='curve')
    x,y=sh('tkin',2400,470);im.paste(grad(2400,470,(206,214,220),(150,160,168)),(x,y));q=np.random.default_rng(77)      # 매표소 안쪽 벽
    for k in range(12):
        u=x+20+k*198;rc(u,y+20,184,250,(226,228,226));[rc(u+8+int(q.integers(150)),y+36+j*58+int(q.integers(4)),int(q.integers(8,24)),46,tuple(int(z) for z in q.integers(70,230,3))) for j in range(4) for _ in range(7)];rc(u,y+280,184,190,(170,176,180))
        if k%2:rc(u+30,y+300,124,90,(30,40,60));rc(u+38,y+308,108,74,(90,150,210))
    for k in range(8):x,y=sh(f'nt{k}',300,420);c=[(250,250,246),(255,244,190),(226,240,250),(250,226,220)][k%4];rc(x,y,300,420,c);rc(x,y,300,70,[(30,120,70),(200,40,40),(40,60,150),(230,140,20)][k%4]);T((x+150,y+36),['お知らせ','工事案内','ご注意','運休情報','忘れ物','のりかえ','割引','時刻表'][k],38,WH,'B','mm');[rc(x+24,y+96+j*28,int(250-R.integers(120)),10,(110,110,112)) for j in range(10)]
    x,y=sh('lkr',1500,230)
    for k,ch in enumerate('コインロッカー'):u=x+k*214;rc(u,y,206,230,(250,226,40));T((u+103,y+112),ch,170,(210,30,36),'X','mm')
    x,y=sh('red',1100,230);rc(x,y,1100,230,(206,34,40));T((x+550,y+92),'カメラの森  2F–7F',92,WH,'X','mm');T((x+550,y+186),'地下通路 直進 すぐ',42,WH,'M','mm')
    x,y=sh('met',1000,200);rc(x,y,1000,200,(66,50,160));T((x+40,y+80),'丸ノ内線 のりば',78,WH);T((x+44,y+158),'Marunouchi Line',42,WH,'M');arrow(x+880,y+100,110,135,WH)
    x,y=sh('bank',1500,170);rc(x,y,1500,170,(206,30,36));rc(x+560,y,940,170,(214,220,242));T((x+40,y+88),'ATMコーナー',72,WH,'B');T((x+600,y+88),'8:00 – 24:00  年中無休',66,(50,60,140),'M')
    x,y=sh('ex',220,220);rc(x,y,220,220,WH);arrow(x+110,y+110,130,180,(20,150,90))
    x,y=sh('pos0',520,740);im.paste(photo(520,740,((250,200,150),(250,236,220)),((.6,.2,(150,90,70)),(.75,.12,(120,60,50))),31),(x,y));T((x+260,y+90),'秋の、',70,WH,'S','mm');T((x+260,y+180),'尾根あるき。',64,WH,'S','mm')
    x,y=sh('pos1',520,740);rc(x,y,520,740,(28,36,110));T((x+260,y+200),'地下の',90,WH,'X','mm');T((x+260,y+310),'音楽会',90,YE,'X','mm');T((x+260,y+600),'金曜 19:30',56,WH,'B','mm')
if __name__=='__main__':
    if '--at' not in sys.argv:
        cobble('p5_cob',7.78,12.5,[(0,0),(3.89,6.25)],2048);cobble('p5_cobn',7.78,7.6,[(0,0),(3.89,3.8)],2048);stucco();travertine()
    boards();signs();ads();stairwall();shops()
    SC=dict(hsb=.6,win=.5,tv=.6,lot=.6,lkb=.6,blk=.6,mor=.6,rpat=.55,A0=.62,A1=.72,A2=.72,A3=.72,A4=.62,R0=.6,R1=.6,R2=.6,gal=.755,gtag=.6,mp0=.8,mp1=.8,info=.75,sh0=.8,sh1=.8,sh2=.8,non=.75,gift=.8,plogo=.7,hw0=.85,org=.6,depa=.7,lkr=.6,jrw=.8)  # 다 그린 뒤 줄여서 키가 큰 것부터 다시 채운다
    Q=[]
    for k,(a,b,c,e) in AT.items():
        q=im.crop([round(a*W),round(b*Hh),round(c*W),round(e*Hh)]);z=SC.get(k,.755 if q.width==2700 else .86 if k[:2]!='bd' else 1.);Q.append((k,q.resize((round(q.width*z),round(q.height*z)),Image.LANCZOS) if z<1 else q))
    Hh=6144
    for z in np.arange(1.,.6,-.03):                                                         # 들어갈 때까지 조금씩 줄인다
        AT.clear();SKY[:]=0;im=Image.new('RGB',(W,Hh),(200,200,200))
        try:
            for k,q in sorted(Q,key=lambda t:(-t[1].height,-t[1].width)):
                q=q if z==1. else q.resize((round(q.width*z),round(q.height*z)),Image.LANCZOS);x,y=slot(k,*q.size);im.paste(q,(x,y))
            break
        except AssertionError:pass
    print('줄인 배율',round(float(z),2))
    im.save(O+'p5_at.png');json.dump(AT,open(HERE+'/atlas5.json','w'));print('그림 묶음 높이',int(SKY.max()),'/',Hh)
