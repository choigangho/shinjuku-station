"""도청 방향 보행로의 그림. 사진을 잘라 쓰지 않고 광고와 가게 이름은 모두 지어낸 것."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from ztw_atlas import W,H,AO
def panels(name,w,h,vx,hz,base,n=(1024,1024),j=.013,var=1.2,seed=1,jc=(62,68,64),spk=3.):
    """흰 판: vx는 세로 줄눈의 자리(m), hz는 가로 줄눈의 높이(m). 그림 한 장은 w x h m"""
    a=np.zeros((n[1],n[0],3),'f4')+np.array(base,'f4');g=noise(1024,1.2)[:n[1],:n[0]];a+=(g*spk*.5+noise(1024,120)[:n[1],:n[0]]*var)[...,None];x=(np.arange(n[0])+.5)/n[0]*w;z=(1-(np.arange(n[1])+.5)/n[1])*h;m=np.zeros((n[1],n[0]),'f4')
    for v in vx:
        d=np.abs(x-v);d=np.minimum(d,w-d);m=np.maximum(m,np.clip((j/2-d)/(w/n[0])+.5,0,1)[None])
    for v in hz:m=np.maximum(m,np.clip((j/2-np.abs(z-v))/(h/n[1])+.5,0,1)[:,None])
    save(name,a*(1-m[...,None])+np.array(jc,'f4')*m[...,None])
def floor():
    n=2048;r=np.random.default_rng(3);a=np.zeros((n,n,3),'f4')+np.array([152,150,146.]);y,x=np.mgrid[0:n,0:n];nx,ny=4,4;t=r.normal(0,1.6,(ny,nx));a+=t[y*ny//n,x*nx//n][...,None]
    a+=(noise(n,1.6)*7+noise(n,4)*4+noise(n,70)*2.5)[...,None];a+=((noise(n,1.7)>1.35)*-34+(noise(n,1.5)>1.6)*24)[...,None]
    fu=np.mod(x*nx/n,1)*n/nx;fv=np.mod(y*ny/n,1)*n/ny;d=np.minimum(np.minimum(fu,n/nx-fu),np.minimum(fv,n/ny-fv));m=np.clip(2.2-d,0,1);a=a*(1-.42*m[...,None]);save('ztw_floor',a);nrm('ztw_floor_n',-m*.7+noise(n,50)*.35,1.)
def pave():
    n=1024;r=np.random.default_rng(5);nx,ny=5,10;y,x=np.mgrid[0:n,0:n];j=y*ny//n;u=np.mod(x*nx/n+.5*(j%2),nx);i=u.astype(int);t=r.normal(0,5,(ny,nx));a=np.array([92,92,92.])+(t[j,i]+noise(n,1.2)*6+noise(n,40)*3)[...,None];fu=np.mod(u,1)*n/nx;fv=np.mod(y*ny/n,1)*n/ny;d=np.minimum(np.minimum(fu,n/nx-fu),np.minimum(fv,n/ny-fv));save('ztw_pave',a*(1-.45*np.clip(3-d,0,1))[...,None])
def belt():
    n=512;x=(np.arange(n)+.5)/n;v=np.mod(x*32,1);a=np.zeros((n,n,3))+np.where((v>.42)[None,:,None],np.array([50,50,52.]),np.array([17,17,18.]));save('ztw_belt',a+(noise(n,30)*1.)[...,None])
    a=np.zeros((256,256,3))+np.array([46,45,44.]);y=np.mod(np.arange(256)/256*14,1);a[y>.75]=[20,20,20];save('ztw_slat',a)
def atlas():
    im=Image.new('RGB',(W,H),(238,240,238));d=ImageDraw.Draw(im);K=(22,24,28);BG=(52,60,70);Y=(246,186,60);WH=(248,248,248);r=np.random.default_rng(9)
    B=lambda k:[round(q) for q in(AO[k][0]*W,AO[k][1]*H,(AO[k][2]-AO[k][0])*W,(AO[k][3]-AO[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def train(x,y,s=120):
        d.rounded_rectangle([x,y,x+s,y+s],8,fill=Y);d.rounded_rectangle([x+s*.25,y+s*.14,x+s*.75,y+s*.74],10,fill=BG);d.rectangle([x+s*.33,y+s*.24,x+s*.67,y+s*.44],fill=Y);d.line([(x+s*.3,y+s*.92),(x+s*.4,y+s*.76)],fill=BG,width=8);d.line([(x+s*.7,y+s*.92),(x+s*.6,y+s*.76)],fill=BG,width=8)
    def bus(x,y,s=120):
        d.rounded_rectangle([x,y,x+s,y+s],8,fill=Y);d.rounded_rectangle([x+s*.12,y+s*.3,x+s*.88,y+s*.68],6,fill=BG);[d.rectangle([x+s*(.18+i*.18),y+s*.37,x+s*(.31+i*.18),y+s*.5],fill=Y) for i in range(4)];[d.ellipse([x+s*q-9,y+s*.62,x+s*q+9,y+s*.62+18],fill=BG) for q in(.3,.7)]
    def build(x,y,s=120):
        d.rounded_rectangle([x,y,x+s,y+s],8,fill=Y);d.rectangle([x+s*.2,y+s*.16,x+s*.42,y+s*.86],fill=BG);d.rectangle([x+s*.58,y+s*.16,x+s*.8,y+s*.86],fill=BG);d.rectangle([x+s*.42,y+s*.5,x+s*.58,y+s*.86],fill=BG)
    x,y,w,h=bg('eki',BG);arrow(d,x+90,y+95,56,-90,Y);train(x+180,y+35);bus(x+310,y+35);bold(d,(x+450,y+66),'新宿駅西口／バスターミナル',72,Y,'lm',2);text(d,(x+450,y+146),'Shinjuku Station West Entrance / Bus Terminal',44,Y)
    for k in('tocho','tocho2'):
        x,y,w,h=bg(k,BG);arrow(d,x+90,y+95,56,-90 if k=='tocho' else 0,Y);build(x+190,y+35);bold(d,(x+340,y+66),'東京都庁・新宿中央公園',72,Y,'lm',2);text(d,(x+340,y+146),'Tokyo Metropolitan Government / Central Park',44,Y)
    x,y,w,h=bg('ekio',(70,74,80));arrow(d,x+110,y+95,60,-90,WH);bold(d,(x+210,y+68),'新宿駅西口・バスターミナル',84,WH,'lm',2);text(d,(x+210,y+150),'Shinjuku Station West Entrance / Bus Terminal',46,WH)
    x,y,w,h=bg('bldg',BG);arrow(d,x+90,y+95,52,180,Y);bold(d,(x+180,y+66),'高層ビル街方面',66,Y,'lm',2);text(d,(x+180,y+146),'High-rise Buildings',44,Y)
    x,y,w,h=bg('stairs',BG);arrow(d,x+90,y+95,52,180,Y);bold(d,(x+180,y+66),'地上出口',70,Y,'lm',2);text(d,(x+180,y+146),'Exit to street',44,Y);d.rounded_rectangle([x+640,y+30,x+860,y+160],12,fill=Y);bold(d,(x+750,y+96),'S5',96,BG,'mm',3)
    x,y,w,h=bg('dir',BG);arrow(d,x+70,y+80,46,-90,Y);bold(d,(x+30,y+180),'超高層ビル街区方面',44,Y,'lm',1);text(d,(x+30,y+230),'To High-rise Buildings Area',28,Y);d.line([x+30,y+262,x+w-30,y+262],fill=Y,width=3)
    for i,(t,e) in enumerate((('東京都庁','Metropolitan Government Office'),('新宿中央公園','Shinjuku Central Park'),('都営大江戸線都庁前駅','Tochomae Sta., Oedo Line'),('西新宿四丁目方面','To 4 Nishi-Shinjuku'))):q=y+318+i*94;d.rounded_rectangle([x+30,q-32,x+94,q+32],6,fill=Y);d.rectangle([x+48,q-16,x+76,q+22],fill=BG);bold(d,(x+112,q-12),t,36,Y,'lm',1);text(d,(x+112,q+24),e,22,Y)
    x,y,w,h=bg('nowalk',WH);d.rectangle([x+14,y+14,x+w-14,y+h-14],outline=(40,70,150),width=10);d.ellipse([x+70,y+36,x+230,y+196],outline=(210,40,40),width=18);d.ellipse([x+138,y+62,x+160,y+84],fill=K);d.line([(x+148,y+90),(x+146,y+130),(x+126,y+168)],fill=K,width=12);d.line([(x+146,y+130),(x+168,y+168)],fill=K,width=12);d.line([(x+94,y+62),(x+206,y+172)],fill=(210,40,40),width=16);bold(d,(x+150,y+236),'立入禁止',30,(40,70,150),'mm',1)
    x,y,w,h=bg('slow',BG);bold(d,(x+w/2,y+52),'動く歩道  Moving Walk',56,Y,'mm',2);text(d,(x+w/2,y+112),'手すりにおつかまりください',40,WH,'mm')
    x,y,w,h=bg('keep',(250,214,40));bold(d,(x+w/2,y+48),'足元にご注意ください',52,K,'mm',2);text(d,(x+w/2,y+104),'Please watch your step',40,K,'mm')
    x,y,w,h=bg('hcap',(250,214,60))
    for i in range(0,w,70):d.polygon([(x+i,y),(x+i+34,y),(x+i+20,y+18),(x+i-14,y+18)],fill=K);d.polygon([(x+i,y+h),(x+i+34,y+h),(x+i+48,y+h-18),(x+i+14,y+h-18)],fill=K)
    bold(d,(x+w/2,y+h/2),'車高注意  桁下3.8m',62,(150,60,10),'mm',2)
    x,y,w,h=bg('shop',(236,120,30));d.rectangle([x,y+h-26,x+w,y+h],fill=(30,110,120));bold(d,(x+w/2,y+62),'マチカド便  つばめ',86,WH,'mm',4)
    x,y,w,h=bg('shop2',(236,120,30));d.rectangle([x,y+h-26,x+w,y+h],fill=(30,110,120));bold(d,(x+w/2,y+62),'つばめ',84,WH,'mm',4)
    x,y,w,h=bg('map',(244,246,244));d.rectangle([x,y,x+w,y+80],fill=BG);bold(d,(x+24,y+40),'新宿駅西口周辺案内図  Area Map',42,Y,'lm',1);d.rectangle([x+40,y+290,x+w-60,y+350],fill=(214,218,222));d.rectangle([x+w-230,y+110,x+w-170,y+h-30],fill=(214,218,222));d.ellipse([x+w-330,y+230,x+w-190,y+410],fill=(230,220,190))
    for i in range(14):
        a,b=x+50+i%7*88,y+(120 if i<7 else 380);d.rectangle([a,b,a+66,b+130],fill=((206,222,206),(224,212,196),(204,214,228))[i%3],outline=(150,150,150))
    d.line([(x+70,y+320),(x+w-280,y+320)],fill=(220,60,40),width=8);d.ellipse([x+320,y+302,x+356,y+338],fill=(220,30,30));bold(d,(x+372,y+276),'現在地',30,(200,30,30),'lm',1)
    x,y,w,h=bg('notice',(250,250,248));d.rectangle([x,y,x+w,y+64],fill=(60,120,90));bold(d,(x+w/2,y+32),'お知らせ',44,WH,'mm',2)
    for i in range(8):d.rectangle([x+34,y+96+i*40,x+34+int(r.integers(380,620)),y+108+i*40],fill=(140,142,146))
    x,y,w,h=bg('store',(248,246,238))
    for j in range(4):
        d.rectangle([x,y+20+j*108,x+w,y+30+j*108],fill=(180,176,168));q=x+6
        while q<x+w-30:s=int(r.integers(18,40));t=int(r.integers(40,84));d.rectangle([q,y+126+j*108-t,q+s-3,y+126+j*108],fill=tuple(int(v) for v in r.integers(60,245,3)));q+=s
    for k,c,t in(('mwin',(40,150,80),''),('mwout',(200,40,40),'')):
        x,y,w,h=bg(k,(24,26,30))
        if k=='mwin':arrow(d,x+w/2,y+h/2,100,-90,WH)
        else:d.ellipse([x+60,y+70,x+240,y+250],fill=c);d.rectangle([x+90,y+142,x+210,y+178],fill=WH)
    x,y,w,h=bg('exitn',(20,140,80));bold(d,(x+w/2,y+110),'非常口',100,WH,'mm',3);text(d,(x+w/2,y+230),'EXIT',90,WH,'mm')
    x,y,w,h=bg('lcd',(16,40,80));bold(d,(x+w/2,y+110),'西口こみち',84,WH,'mm',3);text(d,(x+w/2,y+220),'地下通路ギャラリー 開催中',36,(190,220,250),'mm')
    x,y,w,h=bg('bin',(110,114,118));[d.rectangle([x+20+i*250,y+30,x+250+i*250,y+290],fill=(150,154,158)) for i in range(3)]
    T=(('都会の\n森あるき','Forest Walk',(18,110,190),(120,200,240)),('星と\nビル展','Stars & Towers',(24,30,90),(240,190,60)),('朝の\nスープ店','Morning Soup',(230,120,50),(250,226,180)),('ひとやすみ\n珈琲','Coffee Break',(70,44,30),(222,190,150)),('西口\n音楽週間','Music Week',(170,30,70),(250,200,210)),('みらい\n語学院','Mirai Language',(20,130,110),(200,240,220)),('雨の日\n傘めぐり','Umbrella Days',(60,80,160),(200,210,250)),('青い海\nの島へ','Blue Island',(0,140,200),(210,240,250)),('手しごと\n市','Craft Market',(150,90,40),(246,232,206)))
    for i,(t,e,c,q) in enumerate(T):
        x,y,w,h=bg(f'a{i}',c)
        for s in range(h):f=s/h;d.line([(x,y+s),(x+w,y+s)],fill=tuple(int(c[z]*(1-f)+q[z]*f*.7+c[z]*f*.3) for z in range(3)))
        g=np.random.default_rng(i)
        for s in range(9):a,b,R=x+g.integers(40,w-40),y+g.integers(260,h-90),g.integers(24,90);R=min(R,a-x,x+w-a,y+h-b);d.ellipse([a-R,b-R,a+R,b+R],fill=tuple(int(v*.82+40) for v in q)) if i%3 else d.polygon([(a-R,b+R),(a,b-R),(a+R,b+R)],fill=tuple(int(v*.82+40) for v in q))
        for z,l in enumerate(t.split('\n')):bold(d,(x+36,y+80+z*104),l,88,WH,'lm',4)
        text(d,(x+36,y+h-46),e,46,WH)
    im.save(O+'z_tochowalk_atlas.png')
if __name__=='__main__':
    JZ=(1.0,1.29,2.14,2.43);WB=(214,218,213)
    panels('ztw_wall',2.6,3.4,(0.,1.3),JZ,WB);panels('ztw_col',2.6,3.4,(),JZ,WB,seed=2);panels('ztw_mw',3.3,3.4,(0.,1.65),(.62,1.52,2.36,2.68),WB,seed=3);panels('ztw_ceil',2.6,2.6,(0.,),(1.3,),(222,224,221),seed=4,spk=1.5,j=.010,jc=(96,100,97));panels('ztw_out',2.0,2.0,(0.,1.),(1.,.0),(206,209,208),seed=6,j=.02)
    from PIL import Image
    f=O+'ztw_mw.png';a=np.asarray(Image.open(f).convert('RGB')).astype('f4');n=1024;x=np.mod((np.arange(n)+.5)/n*3.3,1.1)-.55;z=(1-(np.arange(n)+.5)/n)*3.4;q=np.clip(3.43-z,.02,9)[:,None];r=np.abs(x)[None]/(.10+.42*np.sqrt(q));k=np.exp(-r**4)*np.exp(-q/.95)*np.clip(q/.10,0,1)   # 매입등이 벽에 그리는 빛 무늬
    Image.fromarray(np.clip(a*(.90+.36*k)[...,None],0,255).astype('u1')).save(f)
    floor();pave();belt();atlas()
