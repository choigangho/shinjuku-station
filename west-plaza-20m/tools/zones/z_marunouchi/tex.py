"""마루노우치선 구역의 그림: 승강장·동서 통로·동쪽 계단 복도의 바닥, 천장 띠, 벽, zm_atlas.png. 광고와 가게 표시는 모두 지어낸 것(가게 이름 없이 업종만 적음)."""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W,H=4096,2048
def P(x,y,w,h):return(x/W,y/H,(x+w)/W,(y+h)/H)
ZA=dict(eki=P(0,0,1500,150),nv1=P(1510,0,1290,200),nv2=P(2810,0,1280,200),yex=P(0,210,1700,200),nvM=P(1710,210,1190,200),nvE=P(2910,210,1180,200),
 col=P(0,420,420,560),lcd=P(430,420,700,400),lmap=P(1140,420,1500,400),board=P(2650,420,700,400),deca=P(3360,420,360,360),qb=P(3730,420,150,1100),qc=P(3890,420,150,1100),
 p0=P(0,990,400,560),p1=P(410,990,400,560),p2=P(820,990,400,560),p3=P(1230,990,400,560),wide=P(1640,830,1000,560),wide2=P(2650,830,1000,560),
 s0=P(0,1560,900,150),s1=P(910,1560,900,150),s2=P(1820,1560,900,150),s3=P(2730,1560,900,150),s4=P(0,1720,900,150),s5=P(910,1720,900,150),
 win0=P(1820,1720,560,320),win1=P(2390,1720,560,320),win2=P(2960,1720,560,320),ev=P(3530,1720,300,320),ylw=P(3840,1530,250,510),note=P(3640,1530,190,180),ink=P(0,1880,1500,160))
def floor(name,base,N,n=2048,var=3.,dark=None,joint=5,jc=(86,86,84),spk=1.):
    """정사각 화강석 판 N x N장이 한 그림. dark: {(행,열):색}"""
    k=n//N;n=k*N;b=np.array(base,float)+np.zeros((N,N,3))+np.random.default_rng(len(name)).normal(0,var,(N,N,1))
    for (i,j),c in (dark or {}).items():b[i%N,j%N]=c
    a=np.kron(b,np.ones((k,k,1)))+(noise(n,.9)*8*spk+noise(n,2.)*5*spk+noise(n,60)*2)[...,None];a[noise(n,1.4)>2.1]-=20*spk
    m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(joint):m[(q+o)%n]=1;m[:,(q+o)%n]=1
    m=G(m,.7,mode='wrap')[...,None];a=a*(1-m*.8)+np.array(jc,float)*m*.8;save(name,a);nrm(name+'_n',-m[...,0]+noise(n,60)*.35,1.)
def diamond(cs,N=12):
    """가운데 줄의 어두운 판: 마름모 두 개가 어긋나게 놓임(사진의 배치를 단순화)"""
    r=np.random.default_rng(4);out={}
    for ci,cj,R in((3,4,2),(9,8,2)):
        for i in range(-R,R+1):
            for j in range(-R,R+1):
                if abs(i)+abs(j)<=R and (i+j)%2==0:out[(ci+i,cj+j)]=cs[r.integers(len(cs))]
    return out
def slat(name,N,g,base=(226,221,206),n=1024):
    """천장의 금속 띠. 띠는 세로로 뻗고 한 장에 N개"""
    a=np.array(base,float)[None,None]+(noise(n,90)*2)[...,None]+np.zeros((n,n,1));k=n/N
    for i in range(N):x=int(i*k);a[:,x:x+g]=(70,66,56);a[:,(x+g)%n]+=9;a[:,x-2]-=14
    save(name,a)
def wtile(n=1024):
    """선로 벽: 세로로 긴 황토색 타일. 한 장 1.2 x 1.2m, 폭 .30, 높이 1.2 / 위쪽 흰 타일은 zm_wup"""
    r=np.random.default_rng(3)
    for nm,b,jc,rows in(('zm_wtile',(204,164,84),(92,76,46),1),('zm_wup',(206,202,188),(110,108,100),4)):
        a=np.array(b,float)[None,None]+(noise(n,60)*3)[...,None]+np.zeros((n,n,1));k=n//4;h=n//rows
        for i in range(4):
            for j in range(rows):a[j*h:(j+1)*h,i*k:(i+1)*k]+=r.normal(0,4)
        for i in range(4):a[:,i*k:i*k+4]=jc
        for j in range(rows):a[j*h:j*h+4]=jc
        save(nm,a)
def cream(n=1024):
    """통로의 크림색 돌판 벽. 한 장 1.8 x 1.8m, 판 .60 x .45"""
    r=np.random.default_rng(6);a=np.array([226,216,190.])[None,None]+(noise(n,30)*3+noise(n,3)*2)[...,None]+np.zeros((n,n,1))
    for j in range(4):
        for i in range(3):y,x=j*n//4,i*n//3;a[y:y+n//4,x:x+n//3]+=r.normal(0,2.5)
    for j in range(4):a[j*n//4:j*n//4+3]=(150,140,118)
    for i in range(3):a[:,i*n//3:i*n//3+3]=(150,140,118)
    save('zm_cream',a)
def atlas():
    im=Image.new('RGB',(W,H),(238,238,234));d=ImageDraw.Draw(im);K=(24,24,26);Y=(250,214,40);N=(26,34,84);RD=(214,40,44);r=np.random.default_rng(12)
    B=lambda k:[round(q) for q in(ZA[k][0]*W,ZA[k][1]*H,(ZA[k][2]-ZA[k][0])*W,(ZA[k][3]-ZA[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def ring(x,y,q,t,f='white'):d.ellipse([x-q,y-q,x+q,y+q],fill=f,outline=RD,width=max(3,int(q*.26)));bold(d,(x,y+2),t,int(q*(.9 if len(t)<2 else .62)),K,'mm',2)
    x,y,w,h=bg('eki',(250,250,248));text(d,(x+150,y+56),'西新宿',44,K,'mm');text(d,(x+150,y+104),'Nishi-shinjuku  M07',24,K,'mm');ring(x+560,y+75,58,'M08');bold(d,(x+660,y+58),'新宿',84,K,'lm',3);text(d,(x+664,y+122),'Shinjuku',34,K);text(d,(x+1180,y+56),'新宿三丁目',44,K,'mm');text(d,(x+1180,y+104),'Shinjuku-sanchome  M09',24,K,'mm');arrow(d,x+1410,y+75,50,0,K)
    for k,n_,t,e,ang in(('nv1','1','荻窪・方南町 方面','for Ogikubo & Honancho',180),('nv2','2','銀座・池袋 方面','for Ginza & Ikebukuro',0)):
        x,y,w,h=bg(k,N);d.rounded_rectangle([x+30,y+24,x+182,y+176],14,fill='white');bold(d,(x+106,y+100),n_,130,N,'mm',4);ring(x+280,y+100,64,'M');bold(d,(x+370,y+76),t,72,'white','lm',2);text(d,(x+374,y+150),e,40,'white');arrow(d,x+w-90,y+100,54,ang,'white')
    x,y,w,h=bg('yex',Y);arrow(d,x+90,y+100,60,180,K);bold(d,(x+190,y+70),'出口',74,K,'lm',2);text(d,(x+194,y+148),'Exit',44,K);bold(d,(x+400,y+100),'A10-A18  B14-B18',84,K,'lm',3);bold(d,(x+1230,y+70),'西改札 / 東改札',52,K,'lm',1);text(d,(x+1232,y+140),'West / East Gate',38,K)
    x,y,w,h=bg('nvM',N);arrow(d,x+80,y+100,54,-90,'white');ring(x+220,y+100,64,'M');bold(d,(x+310,y+74),'丸ノ内線',80,'white','lm',2);text(d,(x+314,y+150),'Marunouchi Line',44,'white');bold(d,(x+740,y+74),'東改札',66,'white','lm',2);text(d,(x+742,y+146),'East Gate',38,'white')
    x,y,w,h=bg('nvE',N);bold(d,(x+40,y+74),'JR線・西武線',70,'white','lm',2);text(d,(x+42,y+150),'JR / Seibu Lines',42,'white');bold(d,(x+610,y+74),'東口方面',64,'white','lm',2);text(d,(x+612,y+146),'for East Side',38,'white');arrow(d,x+w-90,y+100,54,0,'white')
    x,y,w,h=bg('col',(246,246,244));d.rectangle([x,y+330,x+w,y+500],fill=RD);bold(d,(x+w/2,y+150),'新宿',150,K,'mm',4);text(d,(x+w/2,y+270),'Shinjuku',56,K,'mm');ring(x+w/2,y+415,66,'M08')
    x,y,w,h=B('lcd')
    for j in range(h):d.line([x,y+j,x+w,y+j],fill=(40+j//4,60+j//5,150+j//6))
    d.ellipse([x+60,y+70,x+300,y+310],fill=(250,226,120));bold(d,(x+500,y+150),'夏のおでかけ',60,'white','mm',2);text(d,(x+500,y+230),'Day trips by subway',36,'white','mm');d.rectangle([x,y+h-60,x+w,y+h],fill=(246,246,246));text(d,(x+w/2,y+h-30),'足もとにご注意ください',34,K,'mm')
    x,y,w,h=bg('lmap',(250,250,250));bold(d,(x+30,y+44),'丸ノ内線  停車駅のご案内',44,K,'lm',1);d.line([x+60,y+220,x+w-60,y+220],fill=RD,width=16)
    st=['荻窪','南阿佐ケ谷','新高円寺','東高円寺','新中野','中野坂上','西新宿','新宿','新宿三丁目','新宿御苑前','四谷三丁目','四ツ谷','赤坂見附','国会議事堂前','霞ケ関','銀座','東京','大手町','淡路町','御茶ノ水','本郷三丁目','後楽園','茗荷谷','新大塚','池袋']
    for i,s in enumerate(st):
        q=x+70+i*(w-140)/24;d.ellipse([q-15,y+205,q+15,y+235],fill='white' if s!='新宿' else Y,outline=RD,width=6)
        for j,c in enumerate(s):text(d,(q,y+256+j*21),c,20,K,'mm')
        text(d,(q,y+182),f'M{i+1:02d}',18,K,'mm')
    x,y,w,h=bg('board',(248,248,246));d.rectangle([x,y,x+w,y+56],fill=N);bold(d,(x+20,y+29),'駅周辺のご案内  Area Map',34,'white','lm',1)
    for i in range(34):p,q=x+20+r.integers(w-140),y+70+r.integers(h-130);d.rectangle([p,q,p+30+r.integers(80),q+20+r.integers(50)],fill=[(224,226,220),(206,222,200),(240,226,196),(206,216,232)][i%4],outline=(170,170,170))
    d.line([x+20,y+230,x+w-20,y+190],fill=RD,width=9);d.line([x+300,y+70,x+340,y+h-10],fill=(120,180,120),width=9)
    x,y,w,h=bg('deca',(214,210,196));bold(d,(x+90,y+80),'3',130,(150,60,50),'mm',2);text(d,(x+180,y+98),'号車',36,(150,60,50),'mm');bold(d,(x+270,y+90),'2',90,(150,60,50),'mm',2);text(d,(x+w/2,y+170),'番ドア',34,(150,60,50),'mm')
    for i in range(3):cx=x+70+i*110;d.ellipse([cx-44,y+230,cx+44,y+318],fill='white',outline=RD,width=11);d.line([cx-30,y+244,cx+30,y+304],fill=RD,width=11)
    for k,c in(('qb',(40,60,150)),('qc',(60,150,190))):
        x,y,w,h=bg(k,c)
        for i in range(4):d.ellipse([x+30,y+40+i*280,x+120,y+130+i*280],fill='white');[bold(d,(x+75,y+165+i*280+j*34),t,30,'white','mm',1) for j,t in enumerate('整列乗車')]
    for i in range(4):x,y,w,h=B(f'p{i}');t=Image.new('RGB',(600,830));land(ImageDraw.Draw(t),t,(0,0,600,830),(i+2)%4);im.paste(t.resize((w,h),Image.LANCZOS),(x,y))
    for k,i in(('wide',0),('wide2',3)):x,y,w,h=B(k);t=Image.new('RGB',(1000,560));land(ImageDraw.Draw(t),t,(0,0,1000,560),i);im.paste(t,(x,y))
    for k,c,t,e,f in(('s0',(248,246,240),'くすり・日用品','DRUGS & DAILY GOODS',(30,120,80)),('s1',(120,30,90),'婦人服','LADIES WEAR','white'),('s2',(40,60,120),'くつ・かばん','SHOES & BAGS','white'),('s3',(236,210,190),'花と贈りもの','FLOWERS & GIFTS',(110,50,40)),('s4',(60,60,64),'喫茶と軽食','COFFEE & SNACKS','white'),('s5',(240,150,40),'駅の売店','STATION KIOSK','white')):x,y,w,h=bg(k,c);bold(d,(x+40,y+64),t,76,f,'lm',2);text(d,(x+44,y+124),e,30,f)
    for k,pal in(('win0',[(240,240,236),(90,170,120),(220,80,90),(90,130,210)]),('win1',[(230,200,190),(150,90,110),(60,60,80),(236,230,220)]),('win2',[(200,150,100),(120,80,50),(236,220,190),(170,60,50)])):
        x,y,w,h=B(k);d.rectangle([x,y,x+w,y+h],fill=(250,244,226))
        for j in range(4):
            q=x+8
            while q<x+w-24:u=int(r.integers(12,34));v=int(r.integers(28,62));d.rectangle([q,y+74+j*78-v,q+u,y+74+j*78],fill=pal[r.integers(4)]);q+=u+int(r.integers(2,8))
            d.rectangle([x,y+74+j*78,x+w,y+80+j*78],fill=(190,184,170))
    x,y,w,h=bg('ev',N);d.rectangle([x+80,y+40,x+220,y+180],outline='white',width=9);[d.ellipse([x+100+i*36,y+70,x+124+i*36,y+94],fill='white') or d.rectangle([x+100+i*36,y+98,x+124+i*36,y+160],fill='white') for i in range(3)];bold(d,(x+150,y+224),'エレベーター',42,'white','mm',1);text(d,(x+150,y+278),'Elevator',34,'white','mm')
    x,y,w,h=bg('ylw',Y);[bold(d,(x+125,y+60+i*82),t,66,K,'mm',2) for i,t in enumerate('西改札口')];arrow(d,x+125,y+430,56,180,K)
    x,y,w,h=bg('note',(248,248,248));d.rectangle([x,y,x+w,y+40],fill=(30,60,140));[d.line([x+16,y+62+i*20,x+90+r.integers(80),y+62+i*20],fill=(90,90,96),width=5) for i in range(5)]
    x,y,w,h=bg('ink',(250,250,250));bold(d,(x+40,y+56),'この先は まだ つくっていません',64,K,'lm',2);text(d,(x+44,y+122),'End of the model',34,K)
    im.save(O+'zm_atlas.png')
if __name__=='__main__':
    dk=[(70,80,76),(92,100,94),(84,84,86),(110,116,108)];floor('zm_pfloor',(176,177,172),12);floor('zm_pdia',(176,177,172),12,dark=diamond(dk))
    dk=[(74,64,58),(98,84,74),(86,80,76)];floor('zm_ufloor',(206,200,184),12);floor('zm_udia',(206,200,184),12,dark=diamond(dk));floor('zm_bfloor',(208,200,180),12)
    slat('zm_slat',14,8);wtile();cream();atlas()
