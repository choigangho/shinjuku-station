"""개찰구 쪽 그림: 바닥 네 가지와 atlas3.png(안내판·전광판·광고). 상호와 광고는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as G
from tex import O,bold,text,arrow,save,noise,nrm,stone
rg=np.random.default_rng(77);W3,H3=4096,2048
P3=lambda x,y,w,h:(x/W3,y/H3,(x+w)/W3,(y+h)/H3)
A3=dict(led=P3(0,0,4096,410),fare=P3(0,420,2048,240),tix=P3(2056,420,2032,150),shop=P3(2056,580,2032,130),yellow=P3(0,670,1500,170),yellow2=P3(1510,720,1500,170),cafe=P3(3020,720,1070,190),
 jrw=P3(0,850,500,760),n15=P3(510,900,220,330),n16=P3(740,900,220,330),a0=P3(970,900,900,560),a1=P3(1880,900,900,560),a2=P3(2790,920,900,560),a3=P3(970,1470,900,560),map=P3(1880,1470,560,570),
 m0=P3(2450,1490,300,540),m1=P3(2760,1490,300,540),m2=P3(3070,1490,300,540),halc=P3(510,1240,450,790),bnk=P3(3380,1490,340,540),bnk2=P3(3730,1490,340,540))
def cobble(n=3072,P=8.):
    """동심원으로 깐 흰 사각 타일과 그 사이의 작은 육각 타일. 한 장이 8m, 원의 중심은 기둥 자리와 그 사이(사진에서 추정)"""
    g=(np.arange(n)+.5)/n*P;X,Y=np.meshgrid(g,g);D=np.full((n,n),9.,'f4');A=np.zeros((n,n),'f4')
    for cx,cy in((0,0),(P,0),(0,P),(P,P),(P/2,P/2)):
        d=np.hypot(X-cx,Y-cy);k=d<D;D[k]=d[k];A[k]=np.arctan2(Y-cy,X-cx)[k]
    w=.118;ring=np.floor(D/w);f=D/w-ring;cnt=np.maximum(1,np.round(2*np.pi*(ring+.5)*w/.112));t=(A/(2*np.pi)+.5)*cnt+ring*.5;seg=np.floor(t);h=t-seg;arc=(ring+.5)*w*2*np.pi/cnt
    e=.0062;m1=(f*w<e)|(f*w>w-e)|(h*arc<e)|(h*arc>arc-e);id1=ring*131+seg*7
    s=.058;q=X/s;r=Y/(s*.8660254);r0=np.round(r);c1=[]                       # 육각 격자: 가장 가까운 두 중심의 거리 차로 줄눈
    B=np.full((2,n,n),9.,'f4');I=np.zeros((n,n),'f4')
    for dr in(-1,0,1):
        rr=r0+dr;o=(rr%2)*.5
        for dq in(-1,0,1):
            qq=np.round(q-o)+dq;d=np.hypot((q-o-qq)*s,(r-rr)*s*.8660254);k=d<B[0];B[1]=np.where(k,B[0],np.minimum(B[1],d));I=np.where(k,qq*17+rr*5,I);B[0]=np.where(k,d,B[0])
    m2=(B[1]-B[0])<.0075;inr=D<2.62;m=np.where(inr,m1,m2);id_=np.where(inr,id1,I+9999).astype(int)
    v=np.random.default_rng(3).normal(0,1,65536)[id_%65536];m=G(m.astype('f4'),.7,mode='wrap')
    a=np.array([198,193,180.])+(v*6+noise(n,60)*5+noise(n,1.2)*3)[...,None];a[np.random.default_rng(4).random(65536)[id_%65536]<.004]*=.72
    a=a*(1-m[...,None])+np.where(inr[...,None],np.array([70,66,60.]),np.array([112,106,96.]))*m[...,None];save('cobble',a);nrm('cobble_n',-m*1.0+noise(n,50)*.5,1.1)
def terr(n=1024):
    a=np.array([128,116,96.])[None,None]+(noise(n,1.)*7+noise(n,50)*4)[...,None]
    for s,c,t in((2.2,(70,60,48),2.5),(1.8,(176,168,150),2.5),(3.2,(92,80,62),2.7)):a[noise(n,s)>t]=c
    save('terr',a);nrm('terr_n',noise(n,2)*.05+noise(n,60)*.4,1.)
def land(d,im,b,k):
    x,y,w,h=b;c=[((150,190,225),(90,140,80),(60,110,60)),((250,190,130),(120,90,130),(60,50,80)),((190,215,235),(60,110,150),(30,80,120)),((235,225,205),(200,120,70),(120,70,50))][k];yy=np.linspace(0,1,h)[:,None,None]
    sky=np.array(c[0])*(1-yy*.35)+255*yy*.35;im.paste(Image.fromarray(np.broadcast_to(sky,(h,w,3)).astype('u1')),(x,y))
    for j,(col,lv) in enumerate(((c[1],.55),(c[2],.72))):
        u=np.linspace(0,1,60);p=y+h*(lv-.10*np.sin(u*(5+j*3)+k*2+j)-.05*np.sin(u*17+j+k));d.polygon([(x,y+h)]+[(x+q*w,s) for q,s in zip(u,p)]+[(x+w,y+h)],fill=col)
    t=[('山の湯めぐり','木曽谷の宿 十二軒'),('夕焼けの丘へ','秋の高原 日帰り旅'),('海まで九十分','夏の週末きっぷ'),('まちの喫茶展','十月三十日まで')][k];bold(d,(x+40,y+h-110),t[0],78,'white');text(d,(x+44,y+h-44),t[1],40,'white')
def atlas():
    im=Image.new('RGB',(W3,H3),(236,236,232));d=ImageDraw.Draw(im);K=(24,24,26);g=(24,140,62)
    B=lambda k:[round(q) for q in(A3[k][0]*W3,A3[k][1]*H3,(A3[k][2]-A3[k][0])*W3,(A3[k][3]-A3[k][1])*H3)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    x,y,w,h=bg('led',(92,94,100));L=[('中央線（快速）','東京方面',(240,120,40)),('中央線（快速）','高尾方面',(240,120,40)),('中央本線（特急）','松本方面',(60,60,190)),('湘南新宿ライン','横浜・大宮方面',(230,60,50)),('埼京線・山手線','池袋・渋谷方面',(40,150,80))]
    for i,(a,b,c) in enumerate(L):
        u=x+i*819;d.line([u,y,u,y+h],fill=(50,50,54),width=6);d.rectangle([u+18,y+18,u+52,y+72],fill=c);bold(d,(u+66,y+46),a,44,'white','lm',1);text(d,(u+470,y+48),b,36,(225,225,225))
        d.rectangle([u+12,y+90,u+806,y+216],fill=(12,12,13));d.rectangle([u+12,y+290,u+806,y+398],fill=(12,12,13));text(d,(u+66,y+254),'Departures  発車標',34,(220,220,220))
        for j in range(4):
            v=y+122+j*60 if j<2 else y+318+(j-2)*52;hh=6+j//2;mm=(4+i*9+j*13)%60;s=['東京','高尾','松本','大宮','池袋'][(i+j)%5];bold(d,(u+30,v),['快速','特急','普通'][(i+j)%3],42,[(240,150,40),(235,70,60),(110,220,100)][(i+j)%3],'lm',1);bold(d,(u+240,v),f'{hh}:{mm:02d}',46,(120,225,110),'lm',1);bold(d,(u+440,v),s,46,(240,150,40),'lm',1);bold(d,(u+700,v),str([8,12,10,4,2][i]+j%2),46,(120,225,110),'lm',1)
    x,y,w,h=bg('fare',(246,247,244));rr=np.random.default_rng(9)
    for k in range(11):
        c=[(40,150,80),(240,120,40),(60,60,190),(230,60,50),(120,190,60),(20,150,180)][k%6];p=[(x+20,y+20+k*19)];q=x+20
        while q<x+w-90:q+=int(rr.integers(60,200));p.append((min(q,x+w-20),int(np.clip(p[-1][1]+rr.choice([-22,0,0,22]),y+14,y+h-14))))
        d.line(p,fill=c,width=5)
        for a,b in zip(p,p[1:]):
            for t in np.arange(0,1,.25):u=a[0]+(b[0]-a[0])*t;v=a[1]+(b[1]-a[1])*t;d.rectangle([u-3,v-5,u+3,v+5],fill='white',outline=(60,60,60));text(d,(u-6,v-11),str(140+10*int(rr.integers(60))),13,(50,50,50))
    x,y,w,h=bg('tix',(248,250,248));d.rectangle([x,y+h-18,x+w,y+h],fill=g);bold(d,(x+90,y+50),'新幹線・特急  定期券',62,K,'lm',1);text(d,(x+92,y+108),'Shinkansen / Express / Commuter Pass',34,K);bold(d,(x+1080,y+50),'近距離きっぷ・チャージ',62,K,'lm',1);text(d,(x+1082,y+108),'Tickets / Charge',34,K)
    x,y,w,h=bg('shop',(76,62,140));bold(d,(x+120,y+64),'駅売店 すずかけ',76,(236,230,250),'lm',1);text(d,(x+860,y+68),'SUZUKAKE  STATION SHOP',50,(220,212,240))
    for k,a,b in(('yellow','西新宿方面  高層ビル街方面','for Nishi-Shinjuku / Skyscraper District'),('yellow2','西口地下広場  都庁方面','West Underground Plaza / Metropolitan Gov.')):
        x,y,w,h=bg(k,(250,205,20));arrow(d,x+90,y+86,58,-90,K);bold(d,(x+200,y+60),a,74,K,'lm',1);text(d,(x+204,y+130),b,40,K)
    x,y,w,h=bg('cafe',(214,220,208));bold(d,(x+300,y+96),'喫茶 すみれ',104,(60,44,40),'lm',2);d.line([x+50,y+150,x+90,y+150,x+90,y+110,x+130,y+110,x+130,y+70,x+190,y+70],fill=(190,50,40),width=12)
    x,y,w,h=bg('jrw',(70,176,62));bold(d,(x+w/2,y+120),'新宿駅',104,'white','mm');bold(d,(x+w/2,y+330),'西口',170,'white','mm');text(d,(x+w/2,y+480),'West Entrance',60,'white','mm');text(d,(x+w/2,y+580),'西入口',54,'white','mm');text(d,(x+w/2,y+670),'Shinjuku Station',46,'white','mm')
    for k,t in(('n15','15'),('n16','16')):x,y,w,h=bg(k,(40,42,46));bold(d,(x+w/2,y+h/2),t,170,'white','mm',3)
    for k in range(4):land(d,im,B(f'a{k}'),k)
    x,y,w,h=bg('map',(232,228,214))
    for q in range(90):u,v=x+rr.integers(w-70),y+60+rr.integers(h-120);d.rectangle([u,v,u+20+rr.integers(50),v+16+rr.integers(40)],fill=[(206,192,170),(190,208,188),(200,205,220),(228,206,160)][q%4])
    for q in range(6):d.line([x+rr.integers(w),y+60,x+rr.integers(w),y+h],fill='white',width=10);d.line([x,y+90+q*80,x+w,y+90+q*80+rr.integers(-30,30)],fill='white',width=10)
    d.rectangle([x,y,x+w,y+54],fill=(60,64,70));bold(d,(x+20,y+28),'新宿駅周辺図',36,'white','lm',1)
    for k,c,t in(('m0',(34,140,70),'指定席'),('m1',(222,120,160),'定期券'),('m2',(60,62,70),'きっぷ')):
        x,y,w,h=bg(k,(210,212,210));d.rectangle([x,y,x+w,y+70],fill=c);bold(d,(x+w/2,y+36),t,46,'white','mm',1);d.rectangle([x+30,y+95,x+w-30,y+280],fill=(30,60,120));bold(d,(x+w/2,y+150),'タッチしてください',22,'white','mm',1)
        for i in range(6):d.rectangle([x+46+i%3*72,y+180+i//3*44,x+104+i%3*72,y+214+i//3*44],fill=(230,236,250))
        d.rectangle([x+30,y+310,x+130,y+350],fill=(24,24,26));d.rectangle([x+160,y+310,x+w-30,y+330],fill=(24,24,26));d.rectangle([x+40,y+400,x+w-40,y+470],fill=(50,52,56));d.rectangle([x+w-80,y+350,x+w-40,y+380],fill=(220,170,40))
    x,y,w,h=bg('halc',(36,80,170))
    for j,(c,t) in enumerate((((240,240,240),'ハルニレ館'),((206,40,40),'← カメラの森'),((240,240,240),'スポーツ用品 5-6F'),((240,190,40),'食品 B2F'))):d.rectangle([x+30,y+90+j*170,x+w-30,y+230+j*170],fill=c);bold(d,(x+w/2,y+160+j*170),t,46,'white' if j==1 else (30,40,110),'mm',1)
    bold(d,(x+w/2,y+48),'百貨店別館',50,'white','mm',1)
    for k,c in(('bnk',(190,24,34)),('bnk2',(20,80,170))):
        x,y,w,h=bg(k,c);bold(d,(x+w/2,y+50),'ATM',70,'white','mm');d.rectangle([x+50,y+170,x+w-50,y+310],fill=(200,225,245));bold(d,(x+w/2,y+240),'いらっしゃいませ',28,(30,50,100),'mm',1);d.rectangle([x+40,y+340,x+w-40,y+400],fill=(226,226,224));d.rectangle([x+20,y+430,x+w-20,y+h-10],fill=(236,236,234))
    im.save(O+'atlas3.png')
if __name__=='__main__':
    cobble();terr();stone('jrfloor',(205,203,198),0,8,8,joint=3,var=2.5,run=False,spk=.7);stone('jrdark',(74,76,80),0,8,8,joint=3,var=3,run=False,spk=.7);stone('pinkfloor',(196,170,148),0,16,8,joint=4,var=4,spk=.5);stone('brick',(196,188,168),0,40,20,joint=5,var=5,spk=.4);atlas()
