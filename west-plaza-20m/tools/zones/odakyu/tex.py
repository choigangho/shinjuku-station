"""오다큐선 두 구역의 그림: 바닥, 벽 타일, 골판 천장, 벽돌, 점자블록과 z_odakyu_atlas.png. 사진을 잘라 쓰지 않고 광고와 가게 이름은 모두 지어낸 것."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
from zd_atlas import W,H,AO
def grid(name,base,nx,ny,joint,jw,var,n=2048,run=0.,spk=0.,seed=1,accent=None,floor=True,mott=2.):
    """판을 격자로 깐 면. nx x ny장, jw는 줄눈 폭(픽셀), run은 줄마다 어긋나는 비율"""
    r=np.random.default_rng(seed);a=np.zeros((n,n,3),'f4')+np.array(base,'f4');y,x=np.mgrid[0:n,0:n];j=y*ny//n;off=np.mod(j*run,1.);u=np.mod(x/n*nx+off,nx);i=u.astype(int)%nx;t=r.normal(0,1,(ny,nx));w=r.normal(0,.3,(ny,nx))
    a+=(t[j,i]*var)[...,None]+(w[j,i]*var)[...,None]*np.array([1,0,-1]);a+=(noise(n,60)*mott+noise(n,7)*mott*.5+noise(n,1)*1.2)[...,None]
    if spk:a+=((noise(n,1.3)>1.5)*-spk+(noise(n,1.2)>1.7)*spk*.7)[...,None]
    if accent is not None:
        m=np.zeros((ny,nx),bool)
        for p in accent[0]:m[p]=1
        q=m[j,i];a[q]=np.array(accent[1])+(noise(n,1.4)[q]*14)[:,None]
    fu=np.mod(u,1.)*n/nx;fv=np.mod(y/n*ny,1.)*n/ny;d=np.minimum(np.minimum(fu,n/nx-fu),np.minimum(fv,n/ny-fv));m=np.clip(jw/2+.6-d,0,1)[...,None];a=a*(1-m)+np.array(joint,'f4')*m;save(name,a)
    if floor:nrm(name+'_n',-m[...,0]*.9+noise(n,60)*.3,1.)
def ribs(name,base,dark,k,n=512):
    """골판: 골 k줄. 앞쪽은 밝고 틈은 어두움"""
    v=np.mod((np.arange(n)+.5)/n*k,1);s=np.clip((np.abs(v-.5)-.30)/.10,0,1);s=np.clip(s,0,1);a=np.array(base)*(1-s[:,None])+np.array(dark)*s[:,None];a=a*(1-.07*np.cos(v*2*np.pi)[:,None]);save(name,np.broadcast_to(a[:,None],(n,n,3))+(noise(n,40)*1.2)[...,None])
def lattice(n=2048):
    """얇은 돌벽돌: 줄마다 길이가 다른 조각"""
    r=np.random.default_rng(4);a=np.zeros((n,n,3),'f4');rows=40;h=n/rows;m=np.zeros((n,n),'f4');hh=np.zeros((n,n),'f4')
    for k in range(rows):
        x=-int(r.integers(300));y0,y1=int(k*h),int((k+1)*h)
        while x<n:
            w=int(r.integers(110,330));c=np.array([176,166,150.])+r.normal(0,9)+r.normal(0,3)*np.array([1,0,-1]);s=slice(max(0,x),max(0,min(n,x+w)));a[y0:y1,s]=c;hh[y0:y1,s]=r.random();m[y0:y1,max(0,x):max(0,x+3)]=1;x+=w
        m[y0:y0+3]=1
    a+=(noise(n,2)*4+noise(n,12)*3)[...,None];a*=(.86+.2*hh)[...,None];save('zd_brickw',a*(1-m[...,None]*.42))
def bond(name,base,joint,nx,ny,var,seed,band=False):
    grid(name,base,nx,ny,joint,5,var,1024,.5,0,seed,None,False,3.)
def tactile():
    n=256;y,x=np.mgrid[0:n,0:n]/n;Y=np.array([222,170,38.])
    for nm in('zd_tacd','zd_tacl'):
        if nm=='zd_tacd':d=np.hypot(np.mod(x*5,1)-.5,np.mod(y*5,1)-.5);b=np.clip((.33-d)*12,0,1)
        else:d=np.abs(np.mod(x*4,1)-.5);b=np.clip((.20-d)*14,0,1)*np.clip((.46-np.abs(y-.5))*40,0,1)
        g=np.clip((np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)))*n/2.5,0,1);a=Y*(.80+.24*b[...,None])*(.55+.45*g[...,None])-(np.roll(b,-3,0)-b)[...,None]*30;save(nm,a+(noise(n,30)*2)[...,None])
    v=np.mod(y*2,1);s=((np.mod(x*1,1)>.06)&(np.mod(x,1)<.94)&(np.abs(np.mod(y*6,1)-.5)<.22));a=np.where(s[...,None],np.array([96,95,92.]),np.array([168,166,160.]));save('zd_grip',a+(noise(n,2)*5)[...,None])
def bed():
    n=1024;a=np.array([74,68,64.])+(noise(n,2)*9+noise(n,30)*7+noise(n,90)*5)[...,None];save('zd_bed',a)
def orange():
    n=1024;a=np.zeros((n,n,3),'f4');c=[(196,92,20),(150,84,44),(226,160,60),(206,110,30),(120,84,56),(226,120,28),(180,100,40),(214,140,54)]
    for i in range(8):a[i*128:(i+1)*128]=c[i]
    save('zd_orn',a+(noise(n,2)*7)[...,None])
def atlas():
    im=Image.new('RGB',(W,H),(240,240,238));d=ImageDraw.Draw(im);K=(24,24,26);NV=(24,26,74);WH=(250,250,250);Y=(246,184,30);BL=(24,96,190);OR=(236,110,20);GY=(120,122,126);r=np.random.default_rng(5)
    B=lambda k:[round(q) for q in(AO[k][0]*W,AO[k][1]*H,(AO[k][2]-AO[k][0])*W,(AO[k][3]-AO[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def oh(cx,cy,R):d.ellipse([cx-R,cy-R,cx+R,cy+R],fill='white',outline=BL,width=int(R*.17));bold(d,(cx,cy-R*.32),'OH',int(R*.5),K,'mm',1);bold(d,(cx,cy+R*.28),'01',int(R*.66),K,'mm',2)
    for k,t,e,c in((8,'各駅停車','Local',(90,90,230)),(9,'各駅停車','Local',(90,90,230)),(10,'降車専用ホーム','Exit only',GY),(7,'降車専用ホーム','Exit only',GY),(2,'特急','Limited Express',(220,40,50)),(3,'特急','Limited Express',(220,40,50)),(4,'急行・準急','Express',(230,90,40)),(5,'快速急行・急行','Rapid Express',(240,140,30)),(1,'降車専用ホーム','Exit only',GY),(6,'降車専用ホーム','Exit only',GY)):
        x,y,w,h=bg(f'n{k}',NV);bold(d,(x+90,y+h/2),str(k),150 if k<10 else 120,WH,'mm',5);bold(d,(x+200,y+68),t,66,WH,'lm',2);d.rectangle([x+200,y+110,x+200+66*len(t),y+118],fill=c);text(d,(x+200,y+150),e,44,WH);text(d,(x+w-40,y+150),'小田急線 新宿',40,(170,176,220),'rm')
    for k,s,t,e,left in(('d89','8・9','各駅停車','Local',1),('d45','4・5','快速急行・急行','Rapid Express, Express',0),('d23','2・3','特急','Limited Express',1)):
        x,y,w,h=bg(k,NV);arrow(d,x+90 if left else x+w-90,y+h/2,56,180 if left else 0,WH);bold(d,(x+300 if left else x+w-300,y+h/2),s,130,WH,'mm',5);bold(d,(x+450 if left else x+w-450,y+70),t,62,WH,'lm' if left else 'rm',2);text(d,(x+450 if left else x+w-450,y+144),e,40,WH,'lm' if left else 'rm')
    for k,c,t,e,L,a in(('south',(250,248,236),'南口改札','South Gate','S',-45),('west',(250,250,248),'西口地下改札','West Underground Gate','B',-90),('cgate',(250,250,248),'中央地下連絡口','Central Passageway','C',0),('west1',Y,'西口地上改札','West Gate','G',-90)):
        x,y,w,h=bg(k,c);b=x+(60 if k!='south' else 480);d.rounded_rectangle([b+150,y+30,b+280,y+160],14,fill=K);bold(d,(b+215,y+95),L,110,Y,'mm',3);arrow(d,b+70 if k!='south' else x+w-90,y+95,58,a,K);u=x+390 if k!='south' else x+30;bold(d,(u,y+70),t,72 if k!='south' else 84,K,'lm',2);text(d,(u,y+146),e,44,K)
        if k!='south':text(d,(x+w-30,y+146),'JR線・京王線・地下鉄' if k!='west1' else '出口  Exit',44,K,'rm')
    x,y,w,h=bg('nameH',WH);d.rectangle([x,y+250,x+w,y+300],fill=BL);oh(x+230,y+125,96);bold(d,(x+w*.52,y+100),'新  宿',150,K,'mm',5);text(d,(x+w*.52,y+208),'しんじゅく   Shinjuku',48,K,'mm');bold(d,(x+w-40,y+330),'南新宿  Minami-Shinjuku',40,K,'rm',1);arrow(d,x+60,y+330,26,180,K)
    x,y,w,h=bg('ad_long',(250,250,248));[bold(d,(x+30+i*450,y+70),t,54,c,'lm',2) for i,(t,c) in enumerate((('箱根の湯けむり',(180,40,40)),('江の海さんぽ',(20,90,160)),('丹沢の森へ',(40,120,60))))];[d.rectangle([x+30+i*450,y+120,x+430+i*450,y+190],fill=c) for i,c in enumerate(((240,200,180),(190,220,240),(200,226,190)))]
    x,y,w,h=bg('ban_g',(236,234,226))
    for i,(t,c,e) in enumerate((('カメラと時計のヒカリ',(206,30,40),180),('百貨店',(30,70,170),180),('西口スポーツ館',(206,30,40),-90))):
        q=x+20+i*460;d.ellipse([q,y+30,q+90,y+120],fill=c);arrow(d,q+45,y+75,30,e,WH);bold(d,(q+104,y+78),t,34 if len(t)>5 else 74,c,'lm',2)
    for k,L,t,e in(('pil','C','中央地下連絡口','Central Passageway'),('pil2','2','南口・ホーム','South Gate')):
        x,y,w,h=bg(k,(248,248,246));d.rectangle([x,y,x+w,y+250],fill=Y);d.rectangle([x,y+h-110,x+w,y+h],fill=(150,154,162));d.rounded_rectangle([x+34,y+30,x+134,y+130],10,fill=K);bold(d,(x+84,y+80),L,84,Y,'mm',3);arrow(d,x+240,y+80,56,0,K);bold(d,(x+w/2,y+172),t,38,K,'mm',1);text(d,(x+w/2,y+218),e,28,K,'mm')
        for i in range(9):z=y+290+i*46;d.ellipse([x+24,z-14,x+52,z+14],fill=((40,150,60),(220,30,90),(230,60,50),BL)[i%4]);d.line([x+70,z,x+130+r.integers(150),z],fill=(80,80,84),width=10)
        d.rectangle([x,y+h-124,x+w,y+h-110],fill=Y)
    x,y,w,h=bg('nameV',WH);d.rectangle([x+110,y+230,x+w,y+h],fill=BL);oh(x+w/2,y+118,84);[bold(d,(x+56,y+310+i*104),c,86,K,'mm',2) for i,c in enumerate('しんじゅく')];t=Image.new('RGB',(560,90),BL);text(ImageDraw.Draw(t),(20,45),'Shinjuku',78,'white');im.paste(t.rotate(-90,expand=True),(x+118,y+260))
    x,y,w,h=bg('timeb',(238,240,246))
    for j,c in enumerate(((60,60,150),(200,70,60))):
        q=y+j*430;d.rectangle([x,q,x+w,q+44],fill=c);text(d,(x+16,q+22),'小田急線 発車時刻表 '+('平日','土休日')[j],26,'white')
        for i in range(19):
            z=q+62+i*18;d.rectangle([x+8,z-8,x+w-8,z+8],fill=((222,228,246),(250,250,252))[i%2] if j==0 else ((250,226,220),(252,250,250))[i%2])
            for m in range(17):d.rectangle([x+44+m*22,z-4,x+56+m*22,z+4],fill=((90,90,110),(200,60,50),(60,90,200))[(i*3+m)%5%3])
    x,y,w,h=bg('route',(238,238,232));q=np.linspace(x+60,x+w-160,46)
    for o,c in((0,OR),(9,(40,150,80)),(-9,(230,60,50))):d.line([q[0],y+120+o,q[18],y+120+o,q[20],y+170+o,q[-1],y+210+o],fill=c,width=7);d.line([q[0],y+230+o,q[17],y+230+o,q[20],y+176+o],fill=c,width=7)
    for i,v in enumerate(q):
        z=np.interp(v,[q[0],q[18],q[20],q[-1]],[y+120,y+120,y+170,y+210]);d.ellipse([v-6,z-6,v+6,z+6],fill='white',outline=K);d.rectangle([v-7,z-88,v+7,z-22],fill=(120,122,128));
        if i<17:d.rectangle([v-7,y+250,v+7,y+310],fill=(120,122,128))
    bold(d,(x+w-20,y+40),'停車駅案内  Route Map',40,K,'rm',1)
    for k in('map','mapv'):
        x,y,w,h=bg(k,(236,240,230))
        if k=='mapv':d.rectangle([x,y,x+w,y+60],fill=NV);d.rectangle([x,y+h-90,x+w,y+h],fill=NV)
        z0=y+(66 if k=='mapv' else 6);z1=y+h-(96 if k=='mapv' else 6)
        for a in np.arange(x+10,x+w-60,74):
            for b in np.arange(z0+8,z1-50,66):d.rectangle([a,b,a+30+r.integers(32),b+26+r.integers(30)],fill=((214,226,206),(246,226,196),(214,220,236),(250,250,246))[r.integers(4)],outline=(170,180,170))
        d.line([x,(z0+z1)/2,x+w,(z0+z1)/2-60],fill=(250,216,120),width=18);d.line([x+w*.5,z0,x+w*.6,z1],fill=BL,width=10);d.line([x+w*.3,z0,x+w*.35,z1],fill=(60,170,70),width=8);d.ellipse([x+w*.5,(z0+z1)/2-20,x+w*.5+34,(z0+z1)/2+14],fill=(220,30,40))
    x,y,w,h=bg('notice',WH);d.rectangle([x,y,x+w,y+54],fill=BL);bold(d,(x+w/2,y+28),'駅からのお知らせ',36,'white','mm',1);[d.line([x+24,y+86+i*24,x+150+r.integers(200),y+86+i*24],fill=(96,96,100),width=7) for i in range(8)]
    x,y,w,h=bg('clock',(20,20,22));[d.line([x+95+66*np.sin(a),y+95-66*np.cos(a),x+95+82*np.sin(a),y+95-82*np.cos(a)],fill='white',width=6) for a in np.arange(12)*np.pi/6];d.line([x+95,y+95,x+125,y+60],fill='white',width=9);d.line([x+95,y+95,x+75,y+30],fill='white',width=6)
    x,y,w,h=bg('sos',(250,206,30));d.ellipse([x+45,y+70,x+145,y+170],fill=(214,24,34));bold(d,(x+95,y+120),'SOS',40,'white','mm',2);bold(d,(x+95,y+36),'非常停止',36,K,'mm',1)
    x,y,w,h=B('hatch');q=np.add.outer(np.arange(h+4),np.arange(w+4))//12%2;im.paste(Image.fromarray(np.where(q[...,None],np.array([226,120,124]),np.array([240,206,200])).astype('u1')),(x-2,y-2))
    x,y,w,h=bg('p10',WH);bold(d,(x+95,y+62),'10',100,K,'mm',3)
    for i in range(4):
        x,y,w,h=B(f'a{i}');q=Image.new('RGB',(620,890));land(ImageDraw.Draw(q),q,(0,0,620,890),i);im.paste(q.resize((w,h),Image.LANCZOS),(x,y))
    for i in range(4):
        x,y,w,h=B(f'b{i}');q=Image.new('RGB',(1300,638));land(ImageDraw.Draw(q),q,(0,0,1300,638),(i+1)%4);im.paste(q.resize((w,h),Image.LANCZOS),(x,y))
    x,y,w,h=bg('cafe',(232,86,10));d.ellipse([x+30,y+30,x+170,y+170],outline='white',width=6);text(d,(x+100,y+100),'SINCE\n1927',32,'white','mm');bold(d,(x+200,y+84),'COFFEE',72,'white','lm',2);text(d,(x+204,y+150),'線路の見える喫茶',36,'white')
    x,y,w,h=bg('shop',(250,206,20));d.rectangle([x,y+96,x+w,y+h],fill=(10,130,80));bold(d,(x+w/2,y+50),'駅ナカ市場',72,(10,110,70),'mm',3);text(d,(x+w/2,y+122),'おにぎり  パン  お弁当  お茶  おみやげ',34,'white','mm')
    x,y,w,h=bg('kiosk',(10,130,80));bold(d,(x+w/2,y+66),'売店  たのしい電車みやげ',64,'white','mm',2)
    x,y,w,h=bg('ticket',(250,250,248));d.rectangle([x,y,x+20,y+h],fill=OR);bold(d,(x+50,y+56),'きっぷ・精算',66,K,'lm',2);text(d,(x+50,y+118),'Tickets / Fare Adjustment',36,K)
    x,y,w,h=bg('wait',(70,42,24));bold(d,(x+w/2,y+50),'特急券うりば・待合室',58,(250,236,206),'mm',2);text(d,(x+w/2,y+104),'Limited Express Tickets / Waiting Room',32,(250,236,206),'mm')
    x,y,w,h=bg('led',(12,12,14));[bold(d,(x+14,y+34+i*60),t,40,c,'lm',1) for i,(t,c) in enumerate((('急行   小田原  10:21',(255,150,40)),('各停   本厚木  10:26',(120,230,120))))]
    x,y,w,h=bg('ledg',(12,12,14));bold(d,(x+20,y+36),'10:20 特急 箱根湯本',42,(255,90,70),'lm',1);bold(d,(x+20,y+94),'10:40 特急 片瀬江ノ島',42,(255,190,70),'lm',1)
    x,y,w,h=bg('works',(30,56,170));[d.line([x+i*50,y,x+i*50,y+h],fill=(24,44,140),width=6) for i in range(14)];bold(d,(x+w/2,y+300),'しごと探し',110,'white','mm',4);bold(d,(x+w/2,y+440),'まどぐち',110,'white','mm',4);text(d,(x+w/2,y+580),'平日 10時から18時まで',44,'white','mm')
    x,y,w,h=B('wide');q=Image.new('RGB',(2000,420),(26,26,28));e=ImageDraw.Draw(q)
    for i in range(4):land(e,q,(20+i*495,24,470,372),i)
    im.paste(q,(x,y))
    x,y,w,h=bg('lcd',(16,18,24));[d.rectangle([x+20,y+20+i*92,x+w-20,y+94+i*92],fill=(28,32,46)) for i in range(5)];[bold(d,(x+44,y+58+i*92),t,44,c,'lm',1) for i,(t,c) in enumerate((('運行情報  平常運転',(130,230,140)),('箱根方面  15分間隔',WH),('江ノ島方面  20分間隔',WH),('多摩方面  10分間隔',WH),('ご乗車ありがとうございます',(250,200,90))))]
    x,y,w,h=bg('psd',(238,238,234));bold(d,(x+20,y+44),'8号車 2番ドア',42,NV,'lm',1);[(d.ellipse([x+20+i*150,y+76,x+110+i*150,y+166],outline=(210,30,40),width=10),d.line([x+34+i*150,y+90,x+96+i*150,y+152],fill=(210,30,40),width=10)) for i in range(3)]
    x,y,w,h=bg('fare',(246,247,244))
    for k in range(9):
        c=[OR,(40,150,80),BL,(230,60,50),(150,110,190)][k%5];p=[(x+20,y+24+k*30)]
        while p[-1][0]<x+w-120:p.append((p[-1][0]+int(r.integers(70,190)),int(np.clip(p[-1][1]+r.choice([-30,0,0,30]),y+16,y+h-16))))
        d.line(p,fill=c,width=6);[d.rectangle([a-9,b-9,a+9,b+9],fill='white',outline=K) for a,b in p]
    x,y,w,h=bg('menu',(60,40,26));[bold(d,(x+30,y+50+i*62),t,40,(250,236,206),'lm',1) for i,t in enumerate(('ブレンド','カフェオレ','ホットサンド','カレーパン','レモンケーキ','むぎちゃ'))];[text(d,(x+w-30,y+50+i*62),f'{v}円',38,(250,220,160),'rm') for i,v in enumerate((280,320,420,260,300,180))]
    x,y,w,h=bg('lost',WH);bold(d,(x+w/2,y+110),'お忘れ物承り所',48,K,'mm',1);text(d,(x+w/2,y+170),'Lost & Found',38,K,'mm');arrow(d,x+w/2,y+240,34,-90,K)
    x,y,w,h=bg('gate',(250,250,248));bold(d,(x+30,y+54),'小田急線のりば',60,BL,'lm',2);text(d,(x+30,y+112),'Odakyu Line',40,K)
    x,y,w,h=bg('stairs',Y);arrow(d,x+80,y+75,50,-60,K);bold(d,(x+160,y+54),'地下ホーム・地下改札',46,K,'lm',1);text(d,(x+160,y+112),'Underground Platforms',36,K)
    x,y,w,h=bg('exitv',Y);bold(d,(x+130,y+70),'出口',90,K,'mm',3);arrow(d,x+130,y+190,60,0,K);[text(d,(x+130,y+300+i*60),t,40,K,'mm') for i,t in enumerate(('西口','南口','中央口'))]
    x,y,w,h=bg('fdoor',(210,206,196));bold(d,(x+w/2,y+50),'関係者以外立入禁止',46,(180,30,30),'mm',1);text(d,(x+w/2,y+106),'STAFF ONLY',36,K,'mm')
    x,y,w,h=bg('nosm',WH);d.ellipse([x+45,y+40,x+225,y+220],outline=(210,30,40),width=20);d.rectangle([x+80,y+120,x+190,y+142],fill=K);d.line([x+75,y+72,x+195,y+190],fill=(210,30,40),width=18);bold(d,(x+135,y+280),'終日禁煙',52,K,'mm',2)
    im.save(O+'z_odakyu_atlas.png')
if __name__=='__main__':
    grid('zd_plank',(190,185,190),4,9,(112,108,112),4,4.5,run=.37,spk=5,seed=2)
    grid('zd_tile',(204,206,198),12,12,(140,142,136),4,2.6,spk=4,seed=3,accent=([(2,3),(2,9),(7,6),(8,0)],(120,132,122)))
    grid('zd_stone',(204,186,164),6,6,(128,112,96),4,4.,spk=4,seed=5,mott=3.)
    grid('zd_tilew',(214,208,186),6,6,(112,112,104),7,2.2,1024,seed=6,floor=False,mott=1.)
    grid('zd_wp',(226,228,224),2,3,(38,38,40),4,.8,1024,seed=7,floor=False,mott=.8)
    grid('zd_pan',(212,196,176),2,3,(140,126,110),4,2.4,1024,seed=8,floor=False,mott=2.)
    grid('zd_panc',(222,218,206),1,2,(150,146,136),3,1.2,1024,seed=9,floor=False,mott=1.4)
    grid('zd_colp',(204,196,180),2,1,(150,142,128),4,1.2,1024,seed=10,floor=False,mott=1.6)
    bond('zd_green',(38,74,62),(96,112,104),8,16,7.,11);bond('zd_yel',(196,160,84),(120,96,50),8,16,8.,12)
    ribs('zd_rib',(226,224,214),(158,156,147),15,1024);lattice();tactile();bed();orange();atlas()
