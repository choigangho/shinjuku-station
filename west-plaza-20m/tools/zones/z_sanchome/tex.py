"""신주쿠산초메 두 구역의 그림: 회색·크림색 바닥, 모자이크 바닥, 천장 판, 벽판, 녹색 유리판, 승강장, 안내판(zsc_atlas.png). 광고와 그림은 지어낸 것이고 사진을 잘라 쓴 것은 없음."""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W,H=4096,2048
def P(x,y,w,h):return(x/W,y/H,(x+w)/W,(y+h)/H)
ZC=dict(eki=P(0,0,1500,150),nv1=P(1510,0,1290,200),nv2=P(2810,0,1280,200),nvM=P(0,210,1290,200),nvF=P(1300,210,1390,200),nvJ=P(2700,210,1390,200),
 yW=P(0,420,1700,200),yE=P(1710,420,1700,200),tick=P(0,630,1500,190),gate=P(1510,630,1900,190),col=P(3420,420,420,560),
 area=P(0,830,1000,600),fare=P(1010,830,1100,500),pine=P(2120,830,1000,500),bp0=P(3130,1000,400,430),bp1=P(3540,1000,400,430),
 p0=P(0,1440,400,560),p1=P(410,1440,400,560),p2=P(820,1440,400,560),p3=P(1230,1440,400,560),wide=P(1640,1440,900,500),wide2=P(2550,1440,900,500),
 mach=P(3460,1440,320,600),ink=P(1010,1340,1100,90),ev=P(3850,420,240,240))
EXN=['A1','A2','A4','A5','B2','B3','B4','B5','B6','B7','E1-E4','C1-C8']
for i,k in enumerate(EXN):ZC['x'+k]=P(3790+(i%2)*150,1440+(i//2)*100,144,94)
def tiles(name,base,cols,rows,n,var,jc,w=4,spk=1.,seed=1,brick=False,alt=None,dk=0.):
    r=np.random.default_rng(seed);n=n//(cols*rows)*(cols*rows) if cols!=rows else n//cols*cols;cw,ch=n//cols,n//rows;a=np.zeros((n,n,3));m=np.zeros((n,n),'f4')
    for j in range(rows):
        o=(j%2)*cw//2 if brick else 0
        for i in range(cols):
            c=np.array(base if alt is None else alt[r.integers(len(alt))],float)+r.normal(0,var)
            if r.random()<dk:c-=18
            a[np.ix_(range(j*ch,(j+1)*ch),np.arange(i*cw+o,(i+1)*cw+o)%n)]=c
        for i in range(cols):m[np.ix_(range(j*ch,(j+1)*ch),np.arange(i*cw+o,i*cw+o+w)%n)]=1
        m[j*ch:j*ch+w]=1
    a+=(noise(n,1.)*6*spk+noise(n,3.)*4*spk+noise(n,70)*2)[...,None];m=G(m,.7,mode='wrap')[...,None];save(name,a*(1-m*.8)+np.array(jc,float)*m*.8);return m[...,0]
def mosaic(n=2048):
    """남쪽 띠의 모자이크: 작은 네모 여덟 가지 갈색. 한 장 2 x 2m, 한 칸 .1 x .1m, 둘씩 붙은 것이 섞임"""
    r=np.random.default_rng(8);C=np.array([(92,74,58),(120,96,72),(150,124,96),(176,152,122),(196,176,146),(108,88,74),(84,70,60),(164,138,108)],float);N=20;k=n//N;n=k*N;c=C[r.integers(8,size=(N,N))]
    for i in range(N):
        for j in range(N):
            if (i+j)%2==0:
                if (i//2+j//2)%2:c[i,(j+1)%N]=c[i,j]
                else:c[(i+1)%N,j]=c[i,j]
    a=np.kron(c,np.ones((k,k,1)))+(noise(n,1.5)*6)[...,None];m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(4):m[q+o]=1;m[:,q+o]=1
    m=G(m,.7,mode='wrap')[...,None];save('zsc_mosaic',a*(1-m*.6)+np.array([74,64,54.])*m*.6);nrm('zsc_mosaic_n',-m[...,0],1.)
def slat(n=1024):
    a=np.array([226,226,222.])[None,None]+(noise(n,90)*2)[...,None]+np.zeros((n,n,1))
    for i in range(7):x=int(i*n/7);a[:,x:x+10]=(96,98,98);a[:,(x+10)%n:(x+14)%n]+=10
    save('zsc_slat',a)
def cpanel(n=1024):
    """동쪽 개찰층 천장의 흰 판. 한 장 2.7 x 2.7m, 판 1.35 x 2.7"""
    a=np.array([236,235,231.])[None,None]+(noise(n,120)*1.6)[...,None]+np.zeros((n,n,1))
    for i in(0,512):a[:,i:i+7]=(112,112,112)
    a[:6]=(128,128,128);save('zsc_cpanel',a)
def brown(n=1024):
    r=np.random.default_rng(4);a=np.zeros((n,n,3));k=n//8
    for i in range(8):a[:,i*k:(i+1)*k]=np.array([134,116,102.])+r.normal(0,5);a[:,i*k:i*k+5]=(60,50,44);a[:,i*k+5:i*k+10]+=14
    save('zsc_brown',a+(noise(n,40)*3)[...,None])
def granite(n=1024):
    a=np.array([198,180,146.])[None,None]+(noise(n,1.)*13+noise(n,2.4)*9+noise(n,60)*3)[...,None]+np.zeros((n,n,1));a[noise(n,1.6)>1.7]-=46;a[noise(n,1.8)>2.]+=26;save('zsc_granite',a)
def plants(n=512):
    r=np.random.default_rng(2);im=Image.new('RGB',(n,n),(24,44,18));d=ImageDraw.Draw(im)
    for i in range(2600):
        x,y=r.integers(n,size=2);s=int(r.integers(5,15));g=int(r.integers(60,150));c=(int(g*.42),g,int(g*.3));t=r.random()*3.1;d.polygon([(x,y),(x+s*np.cos(t)*.5,y+s*np.sin(t)*.5+3),(x+s*np.cos(t+.5)*1.4,y+s*np.sin(t+.5)*1.4),(x+s*.3,y-3)],fill=c)
    save('zsc_plants',np.array(im).astype(float))
def atlas():
    im=Image.new('RGB',(W,H),(238,238,236));d=ImageDraw.Draw(im);K=(24,24,26);Y=(248,226,40);N=(26,34,92);RD=(214,40,44);BR=(156,94,49);GR=(110,176,52);r=np.random.default_rng(31)
    B=lambda k:[round(q) for q in(ZC[k][0]*W,ZC[k][1]*H,(ZC[k][2]-ZC[k][0])*W,(ZC[k][3]-ZC[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def ring(x,y,q,t,c=RD,f='white'):d.ellipse([x-q,y-q,x+q,y+q],fill=f,outline=c,width=max(3,int(q*.26)));bold(d,(x,y+2),t,int(q*(.9 if len(t)<2 else .62)),K,'mm',2)
    x,y,w,h=bg('eki',(250,250,248));text(d,(x+150,y+56),'新宿',44,K,'mm');text(d,(x+150,y+104),'Shinjuku  M08',24,K,'mm');ring(x+440,y+75,58,'M09');bold(d,(x+530,y+58),'新宿三丁目',80,K,'lm',3);text(d,(x+534,y+122),'Shinjuku-sanchome',34,K);text(d,(x+1200,y+56),'新宿御苑前',40,K,'mm');text(d,(x+1200,y+104),'Shinjuku-gyoemmae  M10',22,K,'mm');arrow(d,x+1430,y+75,44,0,K)
    for k,n_,t,e,ang in(('nv1','1','新宿・荻窪 方面','for Shinjuku & Ogikubo',180),('nv2','2','銀座・池袋 方面','for Ginza & Ikebukuro',0)):
        x,y,w,h=bg(k,N);d.rounded_rectangle([x+30,y+24,x+182,y+176],14,fill='white');bold(d,(x+106,y+100),n_,130,N,'mm',4);ring(x+280,y+100,64,'M');bold(d,(x+370,y+76),t,72,'white','lm',2);text(d,(x+374,y+150),e,40,'white');arrow(d,x+w-90,y+100,54,ang,'white')
    x,y,w,h=bg('nvM',N);arrow(d,x+90,y+100,54,-90,'white');ring(x+230,y+100,64,'M');bold(d,(x+330,y+74),'丸ノ内線',84,'white','lm',2);text(d,(x+334,y+152),'Marunouchi Line',44,'white');bold(d,(x+820,y+74),'改札口',72,'white','lm',2);text(d,(x+822,y+150),'Ticket Gate',40,'white')
    x,y,w,h=bg('nvF',N);arrow(d,x+90,y+100,54,-90,'white');ring(x+230,y+100,64,'F',BR);bold(d,(x+320,y+74),'副都心線',76,'white','lm',2);text(d,(x+324,y+150),'Fukutoshin Line',40,'white');ring(x+780,y+100,64,'S',GR);bold(d,(x+870,y+74),'都営新宿線',72,'white','lm',2);text(d,(x+874,y+150),'Toei Shinjuku Line',40,'white')
    x,y,w,h=bg('nvJ',N);arrow(d,x+90,y+100,54,-90,'white');bold(d,(x+180,y+74),'新宿駅方面',76,'white','lm',2);text(d,(x+184,y+150),'for Shinjuku Sta.',40,'white');bold(d,(x+660,y+74),'JR線・小田急線・京王線',58,'white','lm',2);text(d,(x+664,y+150),'JR / Odakyu / Keio Lines',38,'white')
    for k,t,g in(('yW','A5-A9  B5-B13',180),('yE','A1-A4  B2-B4  C1-C8',0)):
        x,y,w,h=bg(k,Y);arrow(d,x+90,y+100,60,g,K);bold(d,(x+190,y+70),'出口',74,K,'lm',2);text(d,(x+194,y+148),'Exit',44,K);bold(d,(x+400,y+100),t,92,K,'lm',3)
    x,y,w,h=bg('tick',(250,250,250));arrow(d,x+90,y+95,54,180,K);d.rectangle([x+180,y+28,x+320,y+168],fill=N);d.rectangle([x+206,y+54,x+250,y+110],fill='white');d.ellipse([x+266,y+50,x+300,y+84],fill='white');d.rounded_rectangle([x+260,y+88,x+306,y+150],10,fill='white');bold(d,(x+360,y+70),'きっぷうりば',88,K,'lm',3);text(d,(x+364,y+144),'Tickets',50,K);d.rectangle([x+920,y+150,x+w,y+166],fill=(60,170,210))
    x,y,w,h=bg('gate',(250,250,250));ring(x+860,y+95,60,'M');bold(d,(x+950,y+70),'丸ノ内線',80,K,'lm',3);text(d,(x+954,y+142),'Marunouchi Line',40,K);text(d,(x+60,y+70),'東側改札',44,K);text(d,(x+60,y+130),'East Gate',30,K)
    x,y,w,h=bg('col',(246,246,244));d.rectangle([x,y+330,x+w,y+500],fill=RD);bold(d,(x+w/2,y+140),'新宿三丁目',74,K,'mm',3);text(d,(x+w/2,y+240),'Shinjuku-sanchome',38,K,'mm');ring(x+w/2,y+415,66,'M09')
    x,y,w,h=bg('area',(250,250,248));d.rectangle([x,y,x+w,y+70],fill=Y);bold(d,(x+24,y+36),'駅周辺のご案内  Area Map',40,K,'lm',1)
    for i in range(90):p,q=x+16+r.integers(w-130),y+84+r.integers(h-150);d.rectangle([p,q,p+24+r.integers(80),q+18+r.integers(46)],fill=[(226,228,222),(208,224,202),(240,228,200),(208,218,234)][i%4],outline=(176,176,176))
    d.line([x+10,y+230,x+w-10,y+420],fill=RD,width=10);d.line([x+w*.7,y+80,x+w*.62,y+h-10],fill=BR,width=10);d.line([x+20,y+h-60,x+w-10,y+h-190],fill=GR,width=9);d.ellipse([x+w*.64-16,y+352,x+w*.64+16,y+384],fill=RD)
    x,y,w,h=bg('fare',(246,240,238));d.rectangle([x,y,x+w,y+40],fill=(120,110,150))
    for i in range(26):
        for j in range(20):text(d,(x+12+i*42,y+58+j*22),''.join('一二三四五六七八九十上中下本新町川山田'[q] for q in r.integers(19,size=2)),13,(70,60,70),'lm')
    x,y,w,h=bg('pine',(246,248,244))
    for i,c in enumerate([RD,(240,140,40),(150,150,160),(40,150,210),(20,150,90),(140,110,190),(20,170,160),BR,GR,(180,40,110)]):
        q=np.cumsum(r.integers(-90,90,size=9))*.5;d.line([(x+30+j*(w-60)/8,y+60+i*(h-110)/10+q[j]*.4) for j in range(9)],fill=c,width=8)
        for j in range(9):a,b=x+30+j*(w-60)/8,y+60+i*(h-110)/10+q[j]*.4;d.ellipse([a-6,b-6,a+6,b+6],fill='white',outline=K,width=2)
    for i in range(2):
        x,y,w,h=bg(f'bp{i}',(250,250,248));d.rectangle([x,y,x+w,y+56],fill=((30,60,140),(200,50,50))[i]);bold(d,(x+w/2,y+29),('のりかえのご案内','お知らせ')[i],34,'white','mm',1);[d.line([x+24,y+84+j*26,x+120+r.integers(240),y+84+j*26],fill=(96,96,102),width=6) for j in range(12)]
    for i in range(4):x,y,w,h=B(f'p{i}');t=Image.new('RGB',(600,830));land(ImageDraw.Draw(t),t,(0,0,600,830),(i+1)%4);im.paste(t.resize((w,h),Image.LANCZOS),(x,y))
    for k,i in(('wide',1),('wide2',2)):x,y,w,h=B(k);t=Image.new('RGB',(1000,560));land(ImageDraw.Draw(t),t,(0,0,1000,560),i);im.paste(t.resize((w,h),Image.LANCZOS),(x,y))
    x,y,w,h=bg('mach',(196,190,176));d.rectangle([x,y,x+w,y+130],fill=(206,90,130));bold(d,(x+w/2,y+40),'きっぷ・チャージ',30,'white','mm',1);d.rectangle([x+40,y+64,x+w-40,y+116],fill=(40,30,40));d.rectangle([x+30,y+160,x+w-30,y+360],fill=(26,34,52));d.rectangle([x+44,y+174,x+w-44,y+346],fill=(150,190,220));[d.rectangle([x+60+i%3*70,y+200+i//3*46,x+116+i%3*70,y+234+i//3*46],fill='white') for i in range(9)];d.rectangle([x+30,y+390,x+140,y+440],fill=(40,40,44));d.rectangle([x+170,y+390,x+w-30,y+420],fill=(40,40,44));d.rectangle([x+60,y+480,x+w-60,y+570],fill=(70,70,74))
    x,y,w,h=bg('ink',(250,250,250));bold(d,(x+30,y+46),'この先は まだ つくっていません',50,K,'lm',2)
    x,y,w,h=bg('ev',N);d.rectangle([x+60,y+30,x+180,y+160],outline='white',width=8);[d.ellipse([x+76+i*32,y+56,x+96+i*32,y+76],fill='white') or d.rectangle([x+76+i*32,y+80,x+96+i*32,y+140],fill='white') for i in range(3)];text(d,(x+120,y+200),'Elevator',36,'white','mm')
    for k in EXN:x,y,w,h=bg('x'+k,Y);bold(d,(x+w/2,y+48),k,62 if len(k)<3 else 34,K,'mm',2)
    im.save(O+'zsc_atlas.png')
if __name__=='__main__':
    nrm('zsc_gtile_n',-tiles('zsc_gtile',(178,180,178),10,10,2048,4,(120,122,122),5,1.2,1),1.);nrm('zsc_ctile_n',-tiles('zsc_ctile',(222,217,205),10,10,2048,3,(150,146,136),4,.6,2),1.);nrm('zsc_ptile_n',-tiles('zsc_ptile',(206,198,176),10,10,2048,5,(128,120,102),4,1.4,3),1.)
    tiles('zsc_brick',0,4,16,1024,5,(150,146,138),4,1.4,4,True,[(178,172,158),(190,184,170),(164,158,146),(182,178,168)]);tiles('zsc_wpanel',(232,231,226),2,3,1024,1.5,(150,150,148),4,.2,5);tiles('zsc_gglass',(186,208,200),2,3,1024,2.5,(110,130,126),4,.2,6)
    mosaic();slat();cpanel();brown();granite();plants();atlas()
