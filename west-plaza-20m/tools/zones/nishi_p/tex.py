"""신주쿠니시구치역 세 구역의 그림: 바닥 돌, 선로 벽판, 돌벽, 천장판과 z_nishi_atlas.png. 사진을 잘라 쓰지 않고 새로 그렸다. 회사 마크는 넣지 않는다."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from zi_atlas import W,H,P,AI
def stone(name,C,R_,base,var,spk,seed,joint,jw=3,n=2048,tint=0.,bump=1.,wear=0.,run=False):
    """C x R_ 장의 돌판. tint는 판마다 초록 기운, wear는 줄눈 둘레의 하얀 자국"""
    r=np.random.default_rng(seed);cw,ch=n//C,n//R_;N0=n;a=np.zeros((ch*R_,cw*C,3),'f4')+np.array(base,'f4');n1,n2=a.shape[:2];m=np.zeros((n1,n2),'f4')
    for i in range(R_):
        off=cw//2 if run and i%2 else 0
        for j in range(C):
            xs=(np.arange(cw)+j*cw+off)%n2;t=r.normal(0,var);g=r.random()*tint;a[np.ix_(range(i*ch,(i+1)*ch),xs)]+=np.array([t-g,t,t-g*.6]);m[i*ch:(i+1)*ch][:,(j*cw+off+np.arange(jw))%n2]=1
        m[(i*ch+np.arange(jw))%n1]=1
    q=lambda s:noise(N0,s)[:n1,:n2];s1=q(2.2);s2=q(7);a+=(s1*spk+s2*spk*.8+q(60)*spk*.8+q(.9)*spk*.8)[...,None]
    if wear:w=G(m,16,mode='wrap');w=np.clip(w/w.max()*1.5-.25+q(20)*.22,0,1);a+=(w*wear)[...,None]
    e=G(m,.7,mode='wrap')[...,None];a=a*(1-e*.85)+np.array(joint,'f4')*e*.85;im=Image.fromarray(np.clip(a,0,255).astype('u1')).resize((N0,N0),Image.LANCZOS);save(name,np.asarray(im).astype('f4'))
    if bump:nrm(name+'_n',np.asarray(Image.fromarray(-e[...,0]+s2*.12*bump+s1*.05*bump).resize((N0,N0))),1.)
def boards(name,ny,nx,base,dark,shade,n=1024,var=3.):
    """가로로 겹친 긴 판(ny줄). 줄마다 아래쪽이 조금 밝고 이음매가 어둡다"""
    r=np.random.default_rng(4);y=(np.arange(n)+.5)/n*ny;f=y%1;a=np.zeros((n,n,3),'f4')+np.array(base,'f4');a+=(np.repeat(r.normal(0,var,ny),n//ny+1)[:n]+(f-.5)*shade)[:,None,None];a+=(noise(n,1.4)*2.+noise(n,50)*3.)[...,None]
    d=np.clip(1-np.minimum(f,1-f)/.045,0,1)[:,None,None];a=a*(1-d)+np.array(dark,'f4')*d
    for j in range(nx):
        for i in range(ny):
            x=int((j+(i%2)*.5)/nx*n)%n;a[int(i*n/ny):int((i+1)*n/ny),x:x+2]*=.72
    save(name,a)
def ribs(name,k,lo,hi,n=1024):
    x=(np.arange(n)+.5)/n*k%1;s=np.clip(np.sin(x*2*np.pi)*.75+.5,0,1);a=(np.array(lo,'f4')+(np.array(hi,'f4')-np.array(lo,'f4'))*s[None,:,None])*np.ones((n,1,1),'f4')+(noise(n,40)*3)[...,None];a[:3]*=.5;save(name,a)
def planks(name,ny,base,line,n=1024,var=1.6,nx=1):
    r=np.random.default_rng(9);a=np.zeros((n,n,3),'f4')+np.array(base,'f4')+(np.repeat(r.normal(0,var,ny),n//ny+1)[:n][:,None]+noise(n,80)*1.2)[...,None]
    for i in range(ny):a[int(i*n/ny):int(i*n/ny)+3]=line
    for j in range(nx):a[:,int(j*n/nx):int(j*n/nx)+2]=line
    save(name,a)
def atlas():
    im=Image.new('RGB',(W,H),(240,240,238));d=ImageDraw.Draw(im);K=(24,24,26);MG=(182,0,82);Y=(250,206,20);DG=(24,62,52);GR=(10,140,76);WH=(250,250,250);NV=(24,92,140);r=np.random.default_rng(5)
    def bg(k,c):
        x,y,w,h=[round(q) for q in(AI[k][0]*W,AI[k][1]*H,(AI[k][2]-AI[k][0])*W,(AI[k][3]-AI[k][1])*H)];d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def ring(cx,cy,R,t='E',n='01',c=MG):
        d.ellipse([cx-R,cy-R,cx+R,cy+R],fill='white',outline=c,width=max(4,int(R*.17)))
        if n:bold(d,(cx,cy-R*.36),t,int(R*.5),K,'mm',2);bold(d,(cx,cy+R*.24),n,int(R*.72),K,'mm',3)
        else:bold(d,(cx,cy),t,int(R*.95),K,'mm',2)
    # 선로 벽의 역명판: 1번선(도초마에 방면)은 오른쪽, 2번선(히가시신주쿠 방면)도 타는 쪽이 오른쪽
    for k,a_,b_ in(('name1',('東新宿','Higashi-shinjuku'),('都庁前','Tochomae')),('name2',('都庁前','Tochomae'),('東新宿','Higashi-shinjuku'))):
        x,y,w,h=bg(k,WH);d.rectangle([x,y,x+w,y+40],fill=MG);d.rectangle([x,y+262,x+w,y+300],fill=MG);d.rectangle([x,y+300,x+w,y+h],fill=(26,26,30));ring(x+w*.35,y+150,82);bold(d,(x+w*.44,y+112),'新宿西口',92,K,'lm',3);text(d,(x+w*.45,y+182),'しんじゅくにしぐち',34,K);text(d,(x+w*.45,y+226),'Shinjuku-nishiguchi',38,K)
        bold(d,(x+30,y+206),a_[0],44,(120,176,120),'lm',1);text(d,(x+30,y+240),a_[1],22,(120,176,120));bold(d,(x+w-30,y+206),b_[0],44,K,'rm',1);text(d,(x+w-30,y+240),b_[1],22,K,'rm');arrow(d,x+w-80,y+140,44,0,K)
    for k,t,e,n in(('nhead1','都庁前','Tochomae','28'),('nhead2','東新宿','Higashi-shinjuku','02')):
        x,y,w,h=bg(k,WH);d.rectangle([x,y,x+w,y+28],fill=(214,40,84));arrow(d,x+70,y+110,46,180,K);bold(d,(x+140,y+92),t,64,K,'lm',2);text(d,(x+142,y+152),e,32,K);ring(x+430,y+108,46,n=n);ring(x+590,y+108,66);bold(d,(x+680,y+92),'新宿西口',84,K,'lm',3);text(d,(x+684,y+160),'Shinjuku-nishiguchi',38,K)
    x,y,w,h=bg('track',WH);d.rectangle([x,y,x+60,y+h],fill=MG);d.rectangle([x+w-60,y,x+w,y+h],fill=MG);bold(d,(x+120,y+80),'2',120,K,'mm',4);bold(d,(x+w-120,y+80),'1',120,K,'mm',4);ring(x+230,y+80,48,n='02');bold(d,(x+300,y+58),'飯田橋・上野御徒町・両国',38,K,'lm',1);text(d,(x+300,y+112),'for Iidabashi, Ryogoku',32,K);ring(x+w-230,y+80,48,n='28');bold(d,(x+w-300,y+58),'都庁前・六本木・光が丘',38,K,'rm',1);text(d,(x+w-300,y+112),'for Tochomae, Roppongi',32,K,'rm')
    x,y,w,h=bg('exitup',Y);arrow(d,x+90,y+85,56,-90,K);bold(d,(x+180,y+60),'改札・出口',74,K,'lm',2);text(d,(x+182,y+130),'Gates, Exits  A1-A18  B1-B18  D1-D5',36,K);d.rounded_rectangle([x+w-190,y+20,x+w-40,y+150],12,outline=K,width=8);d.line([x+w-170,y+126,x+w-130,y+126,x+w-84,y+52,x+w-56,y+52],fill=K,width=14)
    x,y,w,h=bg('gate',WH);d.rectangle([x,y+h-10,x+w,y+h],fill=(150,200,60));bold(d,(x+60,y+52),'新宿西口駅  JR新宿駅方面改札',38,K,'lm',1);text(d,(x+60,y+104),'Shinjuku-nishiguchi Sta.',34,K);ring(x+1050,y+70,56,'E',None);bold(d,(x+1130,y+52),'都営大江戸線',64,K,'lm',2);text(d,(x+1132,y+108),'Oedo Line',36,K)
    x,y,w,h=bg('gaten',WH);d.rectangle([x,y+h-6,x+w,y+h],fill=(150,200,60));bold(d,(x+20,y+26),'新宿西口駅  小滝橋通り方面改札',24,K,'lm',1);text(d,(x+20,y+54),'Shinjuku-nishiguchi Sta.',18,K);ring(x+560,y+35,30,'E',None);bold(d,(x+610,y+26),'都営大江戸線',38,K,'lm',1);text(d,(x+612,y+56),'Oedo Line',20,K)
    x,y,w,h=bg('dirg',WH);arrow(d,x+70,y+75,46,180,K);bold(d,(x+140,y+54),'都営地下鉄きっぷうりば',44,K,'lm',1);text(d,(x+140,y+110),'Subway Tickets',34,K);arrow(d,x+760,y+75,50,-90,K);bold(d,(x+840,y+54),'大江戸線 新宿西口駅',50,K,'lm',2);text(d,(x+842,y+112),'Oedo Line, Shinjuku-nishiguchi Sta.',30,K);ring(x+w-70,y+75,50)
    x,y,w,h=bg('dirj',WH);[(ring(x+90+i*360,y+75,50,t,None,c),bold(d,(x+155+i*360,y+56),j,40,K,'lm',1),text(d,(x+155+i*360,y+108),e,26,K)) for i,(t,c,j,e) in enumerate((('M',(226,30,40),'丸ノ内線','Marunouchi Line'),('JR',(20,130,60),'JR線','JR Lines'),('KO',(220,0,120),'京王線','Keio Line'),('OH',(30,100,190),'小田急線','Odakyu Line')))]
    x,y,w,h=bg('nameC',WH);d.rectangle([x,y,x+w,y+190],fill=MG);ring(x+w/2,y+96,84);bold(d,(x+w/2,y+280),'新宿西口',92,K,'mm',3);text(d,(x+w/2,y+370),'しんじゅくにしぐち',40,K,'mm');text(d,(x+w/2,y+440),'Shinjuku-nishiguchi',40,K,'mm')
    x,y,w,h=bg('pil',WH);bold(d,(x+w/2,y+150),'新宿西口駅',72,K,'mm',2);text(d,(x+w/2,y+220),'Shinjuku-nishiguchi Sta.',34,K,'mm');bold(d,(x+w/2,y+340),'都営大江戸線',62,K,'mm',2);text(d,(x+w/2,y+400),'Oedo Line',36,K,'mm');ring(x+w/2,y+570,120);d.rectangle([x+60,y+900,x+w-60,y+1110],fill=(206,30,44));bold(d,(x+w/2,y+970),'危険物品',50,'white','mm',2);bold(d,(x+w/2,y+1040),'持込み厳禁',50,'white','mm',2)
    x,y,w,h=bg('pilx',Y);d.rectangle([x+40,y+30,x+150,y+130],outline=K,width=8);d.line([x+56,y+112,x+84,y+112,x+116,y+54,x+136,y+54],fill=K,width=10);arrow(d,x+300,y+84,64,-45,K);d.rectangle([x,y+170,x+w,y+700],fill=DG)
    for i,(t,c,j,e) in enumerate((('M',(226,30,40),'丸ノ内線','Marunouchi Line'),('JR',(20,130,60),'JR線','JR Lines'),('KO',(220,0,120),'京王線','Keio Line'),('OH',(30,100,190),'小田急線','Odakyu Line'),('SS',(40,110,190),'西武新宿線','Seibu Shinjuku Line'))):ring(x+60,y+232+i*100,34,t,None,c);bold(d,(x+120,y+216+i*100),j,42,'white','lm',1);text(d,(x+120,y+256+i*100),e,24,'white')
    bold(d,(x+30,y+760),'改札',46,K,'lm',1);bold(d,(x+170,y+750),'出口 A5-18・B5-18',26,K,'lm',1);bold(d,(x+170,y+800),'D1〜D5',54,K,'lm',2);[bold(d,(x+90,y+880+i*62),t,30,K,'lm',1) or d.rectangle([x+30,y+860+i*62,x+70,y+900+i*62],fill=K) for i,t in enumerate(('駅長事務室','定期券自動券売機','お手洗','AED'))];d.line([x+20,y+1130,x+w-20,y+1130],fill=K,width=5);arrow(d,x+90,y+1230,54,-90,K);bold(d,(x+170,y+1200),'改札階ゆき',36,K,'lm',1);bold(d,(x+170,y+1250),'エレベーター',36,K,'lm',1)
    for k,s,t in(('line1',1,'都庁前・光が丘 方面'),('line2',2,'飯田橋・両国 方面')):
        x,y,w,h=bg(k,WH);bold(d,(x+(70 if s==2 else w-70),y+70),str(s),110,K,'mm',4);bold(d,(x+w/2,y+150),t,30,K,'mm',1);d.line([x+110,y+210,x+110,y+520,x+110,y+930],fill=MG,width=20);d.rounded_rectangle([x+110,y+520,x+310,y+930],60,outline=MG,width=20)
        for i in range(15):z=y+230+i*48;d.ellipse([x+96,z-14,x+124,z+14],fill='white',outline=K,width=4);d.line([x+144,z,x+204+r.integers(70),z],fill=(70,70,76),width=9)
    for k,t in(('num1','1'),('num2','2')):x,y,w,h=bg(k,WH);d.rectangle([x,y,x+w,y+50],fill=(200,30,60));bold(d,(x+w/2,y+140),t,150,K,'mm',4)
    x,y,w,h=bg('wdir',NV);d.rectangle([x,y,x+350,y+h],fill=(30,96,130));d.rectangle([x+350,y,x+w,y+h],fill=(240,220,30));arrow(d,x+90,y+80,54,180,WH);ring(x+80,y+210,44,'M',None,(226,30,40));bold(d,(x+140,y+196),'丸ノ内線',46,'white','lm',1);[(d.rectangle([x+40,y+290+i*82,x+310,y+350+i*82],fill=WH),bold(d,(x+175,y+320+i*82),t,34,K,'mm',1)) for i,t in enumerate(('JR新宿駅','京王線','小田急線'))]
    arrow(d,x+430,y+80,54,180,K);bold(d,(x+540,y+190),'D3・D4',70,K,'mm',2);bold(d,(x+540,y+290),'新宿西口方面',40,K,'mm',1);bold(d,(x+540,y+350),'小滝橋通り',40,K,'mm',1)
    x,y,w,h=bg('tkt',(240,240,238));d.rectangle([x,y,x+w,y+60],fill=(30,130,140));bold(d,(x+w/2,y+32),'きっぷ・チャージ',40,'white','mm',1);d.rectangle([x+50,y+100,x+430,y+350],fill=(190,216,240));[d.rectangle([x+70+i%4*88,y+120+i//4*74,x+146+i%4*88,y+182+i//4*74],fill=((250,250,250),(250,226,120),(170,220,170))[i%3]) for i in range(12)];d.rectangle([x+470,y+100,x+690,y+230],fill=(40,42,48));d.rectangle([x+490,y+130,x+670,y+146],fill=(120,230,140));d.rectangle([x+470,y+260,x+690,y+350],fill=(200,60,90));d.rectangle([x+50,y+390,x+690,y+490],fill=(150,152,156));d.rectangle([x+90,y+420,x+360,y+470],fill=(30,30,34))
    x,y,w,h=bg('fare',(246,246,244));d.rectangle([x,y,x+w,y+46],fill=DG);bold(d,(x+w/2,y+24),'きっぷ 運賃表',34,'white','mm',1)
    for c,P_ in((MG,[(80,130),(520,130),(520,360),(80,360),(80,130)]),((110,190,60),[(30,250),(860,220),(1210,290)]),((40,110,190),[(300,64),(330,260),(800,400)]),((230,130,30),[(700,70),(640,260),(1160,380)])):
        d.line([(x+a,y+b) for a,b in P_],fill=c,width=10)
        for (a,b),(e,f) in zip(P_,P_[1:]):
            n=max(2,int(np.hypot(e-a,f-b)/62));[(d.rectangle([x+a+(e-a)*i/n-16,y+b+(f-b)*i/n-12,x+a+(e-a)*i/n+16,y+b+(f-b)*i/n+12],fill='white',outline=(90,90,94),width=2),text(d,(x+a+(e-a)*i/n,y+b+(f-b)*i/n),str(180+40*int(r.integers(7))),13,K,'mm')) for i in range(n)]
    for k,t in(('led1','1  光が丘 方面   0:06'),('led2','2  両国 方面     0:04')):x,y,w,h=bg(k,(12,12,14));bold(d,(x+16,y+45),t,40,(120,230,120) if k=='led1' else (255,150,40),'lm',1)
    x,y,w,h=bg('ev',(24,60,140));bold(d,(x+w/2,y+40),'エレベーター',28,'white','mm',1);d.rectangle([x+40,y+70,x+160,y+190],outline='white',width=7);[(d.ellipse([x+56+i*32,y+90,x+76+i*32,y+110],fill='white'),d.rectangle([x+54+i*32,y+116,x+78+i*32,y+172],fill='white')) for i in range(3)];text(d,(x+w/2,y+214),'Elevator',26,'white','mm')
    for k,n_,j,e,a_ in(('d5','D5','小滝橋通り方面','Exit D5',-90),('d2','D2','地上 青梅街道方面','Exit D2',-90),('d4','D4','西新宿方面','Exit D4',180),('d3','D3','地上 大ガード方面','Exit D3',0)):x,y,w,h=bg(k,Y);arrow(d,x+70,y+75,46,a_,K);bold(d,(x+200,y+75),n_,96,K,'mm',3);bold(d,(x+300,y+56),j,46,K,'lm',1);text(d,(x+302,y+112),e,34,K)
    for k,n_,j in(('d1','D1','地上 新宿駅西口方面'),('d4u','D4','地上 西新宿方面')):x,y,w,h=bg(k,Y);arrow(d,x+35,y+38,24,-90,K);bold(d,(x+100,y+38),n_,48,K,'mm',2);bold(d,(x+150,y+28),j,22,K,'lm',1);text(d,(x+151,y+56),'Exit '+n_,17,K)
    for i in(1,2,3,4):x,y,w,h=bg(f'd{i}p',Y);bold(d,(x+w/2,y+h/2),f'D{i}',44,K,'mm',2)
    x,y,w,h=bg('stn',WH);d.rectangle([x,y+h-14,x+w,y+h],fill=(150,200,60));ring(x+60,y+66,40,'E','01');bold(d,(x+116,y+48),'新宿西口駅',44,K,'lm',1);text(d,(x+118,y+94),'Shinjuku-nishiguchi Sta.',20,K);text(d,(x+118,y+120),'都営大江戸線',16,K)
    x,y,w,h=bg('lbox',(255,255,255))
    x,y,w,h=bg('metro',DG);arrow(d,x+70,y+75,46,-90,WH);ring(x+190,y+75,52,'M',None,(226,30,40));bold(d,(x+270,y+54),'丸ノ内線・JR線',50,'white','lm',1);text(d,(x+272,y+112),'Marunouchi Line, JR Lines',30,'white');bold(d,(x+700,y+54),'京王・小田急線',38,'white','lm',1);text(d,(x+702,y+112),'Keio, Odakyu',30,'white')
    x,y,w,h=bg('floorev',(236,238,238));arrow(d,x+90,y+160,60,180,K);bold(d,(x+270,y+120),'地上階ゆき',44,K,'mm',1);bold(d,(x+270,y+180),'エレベーター',38,K,'mm',1);text(d,(x+270,y+236),'Elevator to Upper Levels',20,K,'mm')
    x,y,w,h=bg('head',WH);d.rectangle([x,y,x+w,y+50],fill=(120,190,60));bold(d,(x+w/2,y+26),'お客様へ',34,'white','mm',1);[d.line([x+24,y+84+i*26,x+200+r.integers(180),y+84+i*26],fill=(96,96,100),width=7) for i in range(6)]
    x,y,w,h=bg('locker',(150,140,170));[(d.rectangle([x+6+i*52,y+6+j*80,x+52+i*52,y+80+j*80],fill=(168,158,190),outline=(110,102,130),width=3),d.ellipse([x+40+i*52,y+40+j*80,x+48+i*52,y+48+j*80],fill=(40,40,44))) for i in range(8) for j in range(4)]
    x,y,w,h=bg('art',(206,206,202));q=[(x+20,y+260),(x+90,y+120),(x+190,y+80),(x+320,y+30),(x+400,y+70),(x+330,y+160),(x+230,y+210),(x+120,y+290)];d.polygon(q,fill=(232,110,40));d.polygon([(x+60,y+280),(x+150,y+170),(x+280,y+130),(x+210,y+240)],fill=(250,190,60));d.polygon([(x+250,y+60),(x+350,y+44),(x+300,y+130)],fill=(200,50,60))
    x,y,w,h=bg('cardoor',(30,86,70));bold(d,(x+w/2,y+60),'2番ドア',44,'white','mm',1)
    im.save(O+'z_nishi_atlas.png')
if __name__=='__main__':
    stone('zi_slate',9,9,(92,96,95),9.,3.2,3,(48,50,50),4,tint=7.)
    stone('zi_slatew',8,8,(84,87,86),8.,3.4,6,(44,46,46),4,tint=5.,wear=52.)
    stone('zi_granite',6,6,(178,178,172),2.2,4.,8,(120,120,116),3,tint=1.)
    stone('zi_wstone',4,4,(142,142,137),4.5,3.2,11,(196,196,190),3,tint=2.5)
    stone('zi_beige',3,4,(184,172,152),2.6,3.2,12,(120,110,96),4,run=True)
    stone('zi_ltstone',3,4,(196,196,192),1.8,2.8,13,(140,140,136),3,run=True)
    stone('zi_orange',4,4,(206,104,48),3.,3.2,14,(120,62,34),3)
    boards('zi_lap',12,2,(148,150,154),(52,54,58),14.);ribs('zi_rib',44,(58,59,64),(122,123,128));planks('zi_ceilp',4,(196,197,196),(104,105,106),nx=2);planks('zi_white',3,(228,228,226),(130,130,128),nx=2);planks('zi_grey',3,(150,154,166),(84,88,96),nx=2);atlas()
