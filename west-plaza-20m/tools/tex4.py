"""남쪽 구역 그림: 오다큐 쪽 바닥·천장·벽과 atlas4.png. 가게 이름과 광고는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W4,H4=4096,2048
P4=lambda x,y,w,h:(x/W4,y/H4,(x+w)/W4,(y+h)/H4)
A4=dict(gate=P4(0,0,4096,300),tick=P4(0,310,3000,260),route=P4(0,580,2200,330),dept=P4(2210,580,1880,200),logo=P4(3010,310,1080,260),deptb=P4(2210,790,1880,170),down=P4(0,920,1000,150),up=P4(1010,920,1000,150),
 s0=P4(0,1080,1360,120),s1=P4(1370,1080,1360,120),s2=P4(2740,1080,1350,120),s3=P4(0,1210,1360,120),s4=P4(1370,1210,1360,120),dir=P4(2740,1210,800,600),b0=P4(0,1340,560,700),b1=P4(570,1340,560,700),b2=P4(1140,1340,560,700),b3=P4(1710,1340,560,700),yel=P4(2280,1340,450,300),men=P4(2280,1650,450,390),no=P4(3550,1210,540,400))
def odfloor(n=3072,C=14,Rr=20):
    """0.60 x 0.40m 회색 판을 반 칸씩 엇갈려 깔고, 갈색·짙은 회색 판으로 마름모 무늬(사진의 무늬 모양, 간격은 추정). 한 장 8.4 x 8.0m"""
    rg=np.random.default_rng(5);a=np.zeros((n,n,3),'f4');m=np.zeros((n,n),'f4');col=np.zeros((Rr,C),int)
    def dia(r,c,k,hole):
        for dr,w in((-2,1),(-1,2),(0,3),(1,2),(2,1)):
            for q in range(w):
                cc=c-(w//2)+q+(0 if (r+dr)%2==0 or w%2 else 0)
                if hole and dr==0 and q==1:continue
                col[(r+dr)%Rr,cc%C]=k
    dia(4,3,2,True);dia(14,9,1,False)
    base=[(196,196,192),(190,146,116),(104,102,102)];rh=n/Rr;cw=n/C;X=np.arange(n)
    for r in range(Rr):
        y0,y1=int(r*rh),int((r+1)*rh);off=(cw/2 if r%2 else 0)
        for c in range(C):xs=(np.arange(int(c*cw),int((c+1)*cw))+int(off))%n;t=rg.normal(0,3);a[np.ix_(range(y0,y1),xs)]=np.array(base[col[r,c]])+t;m[np.ix_(range(y0,y1),xs[:4])]=1
        m[y0:y0+4]=1
    a+=(noise(n,1.1)*3+noise(n,3)*1.5+noise(n,70)*2.5)[...,None];m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.75)+np.array([88,86,82])*m[...,None]*.75;save('odfloor',a);nrm('odfloor_n',-m+noise(n,60)*.4,1.)
def slats(n=1536):
    """흰 천장판에 남북으로 가는 어두운 홈이 끊기며 지나는 천장(사진). 한 장 5.4m, 홈 간격 1.35m는 사진 각도로 계산"""
    a=np.full((n,n,3),(226,227,226),'f4')+(noise(n,60)*1.5)[...,None]
    for k in range(4):
        x=int((k+.5)*n/4);a[:,x-1:x+1]*=.86;y0=[60,420,700,250][k];ii=np.arange(y0,y0+[760,620,820,540][k])%n;a[ii[:,None],np.arange(x-8,x+8)[None]]=(74,78,74);a[ii[:,None],np.array([x-9,x+8])[None]]=(150,152,150)
    for k in range(6):y=int((k+.5)*n/6);a[y:y+2]*=.90
    save('slats',a)
def odstone(n=1024):
    a=np.array([214,186,150.])[None,None]+(noise(n,2)*4+noise(n,30)*4)[...,None]*np.array([1,1.05,1.15]);v=G(np.random.default_rng(2).standard_normal((n,n)),(1.2,30),mode='wrap');a+=(v/v.std()*3)[...,None]
    for k in range(4):a[k*256:k*256+3]*=.7
    for k in range(2):a[:,k*512:k*512+3]*=.7
    save('odstone',a)
def atlas():
    im=Image.new('RGB',(W4,H4),(238,238,234));d=ImageDraw.Draw(im);K=(24,24,26);NB=(24,44,96)
    B=lambda k:[round(q) for q in(A4[k][0]*W4,A4[k][1]*H4,(A4[k][2]-A4[k][0])*W4,(A4[k][3]-A4[k][1])*H4)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    x,y,w,h=bg('gate',NB);d.rectangle([x,y,x+w,y+14],fill=(60,130,200));bold(d,(x+500,y+120),'小田急線のりば',130,'white','lm',3);text(d,(x+504,y+232),'Odakyu Line Entrance',72,'white');bold(d,(x+1700,y+120),'（西口地下改札）',120,'white','lm',3);text(d,(x+1760,y+232),'West Underground Gate',66,'white');bold(d,(x+2980,y+120),'8・9番線はこの先',92,'white','lm',2);text(d,(x+2984,y+232),'Tracks 8-9 straight ahead',58,'white')
    x,y,w,h=bg('tick',(244,244,240));d.polygon([(x+900,y),(x+w,y),(x+w,y+h),(x+700,y+h)],fill=(30,84,180));bold(d,(x+1050,y+100),'小田急線きっぷうりば',130,'white','lm',2);text(d,(x+1054,y+208),'Odakyu Line Tickets',64,'white');bold(d,(x+80,y+130),'特急券・定期券',84,NB,'lm',2)
    x,y,w,h=bg('route',(248,249,250));d.rectangle([x,y,x+w,y+50],fill=(30,84,180));bold(d,(x+30,y+26),'運賃表  Fare Map',34,'white','lm',1);r=np.random.default_rng(4)
    for yy,x0,x1 in((190,60,2100),(120,900,1500),(260,1300,1900)):
        d.line([x+x0,y+yy,x+x1,y+yy],fill=(30,84,180),width=8)
        for q in range(x0,x1,30):d.rectangle([x+q-8,y+yy-16,x+q+8,y+yy+16],fill='white',outline=(50,60,90));text(d,(x+q-9,y+yy+30),str(130+10*int(r.integers(60))),13,K)
    x,y,w,h=bg('dept',(30,42,140));bold(d,(x+90,y+80),'西口百貨店  地下食品売場',88,'white','lm',2);text(d,(x+94,y+160),'West Department Store  Food Hall',50,'white');arrow(d,x+w-130,y+100,60,0,'white')
    x,y,w,h=bg('logo',(214,186,150));bold(d,(x+w/2,y+100),'西口百貨店',150,(34,40,130),'mm',4);text(d,(x+w/2,y+215),'WEST DEPARTMENT STORE',50,(34,40,130),'mm')
    x,y,w,h=bg('deptb',(84,52,120));bold(d,(x+90,y+84),'西口百貨店 本館',96,'white','lm',2);text(d,(x+1000,y+88),'WEST DEPARTMENT STORE',50,'white')
    for k,t,e,a in(('down','本館食品売場','Food Hall',90),('up','地上 1階 小田急線','Ground Floor',-90)):x,y,w,h=bg(k,(34,40,120));arrow(d,x+80,y+75,50,a,'white');bold(d,(x+170,y+52),t,66,'white','lm',2);text(d,(x+174,y+118),e,38,'white')
    for k,c,t,e in(('s0',(222,84,40),'鉄道雑貨 きてき屋','KITEKIYA RAILWAY GOODS'),('s1',(240,238,230),'旅行案内 そらいろ','SORAIRO TRAVEL'),('s2',(40,110,70),'花 すいれん','SUIREN FLORIST'),('s3',(76,62,140),'駅売店 すずかけ','STATION SHOP'),('s4',(236,226,200),'おむすび まるに','MARUNI RICE BALLS')):
        x,y,w,h=bg(k,c);f=K if sum(c)>600 else 'white';bold(d,(x+60,y+62),t,76,f,'lm',2);text(d,(x+820,y+64),e,34,f)
    x,y,w,h=bg('dir',(160,34,36));bold(d,(x+w/2,y+46),'フロアのご案内',50,'white','mm',1)
    for i,t in enumerate(('8F レストラン','6F 書籍・文具','4F 紳士服','2F 婦人雑貨','1F 化粧品','B1 お菓子・食品','B2 生鮮')):d.rectangle([x+30,y+92+i*70,x+w-30,y+152+i*70],fill=(248,244,236) if i%2 else (236,226,214));bold(d,(x+60,y+122+i*70),t,38,(60,30,30),'lm',1)
    for k in range(4):land(d,im,B(f'b{k}'),k)
    x,y,w,h=bg('yel',(250,205,20));bold(d,(x+w/2,y+100),'JR線',90,K,'mm',2);arrow(d,x+w/2,y+220,56,180,K)
    x,y,w,h=bg('men',(250,248,240));bold(d,(x+w/2,y+60),'本日のおすすめ',40,(150,40,30),'mm',1)
    for i in range(6):bold(d,(x+40,y+130+i*42),['鮭','昆布','梅','明太子','高菜','塩むすび'][i],30,K,'lm',1);text(d,(x+330,y+130+i*42),str(130+i*20)+'円',28,K)
    x,y,w,h=bg('no',(36,38,44))
    for i in range(4):d.rounded_rectangle([x+20+i*130,y+40,x+130+i*130,y+360],10,fill=(20,22,26));bold(d,(x+75+i*130,y+200),str([2,3,4,5][i]),130,(250,250,250),'mm',2)
    im.save(O+'atlas4.png')
if __name__=='__main__':odfloor();slats();odstone();atlas()
