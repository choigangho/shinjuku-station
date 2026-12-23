"""지하상가 구역의 그림: 바닥, 천장, 물결 무늬 빛 띠, 녹색 타일, 가게 안과 간판(zsn_atlas.png). 가게 이름 없이 업종만 적음. 사진을 잘라 쓴 것은 없음."""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W=H=4096
def P(x,y,w,h):return(x/W,y/H,(x+w)/W,(y+h)/H)
GOODS=['wearA','wearB','wearC','shoes','bags','drug','eye','gift','cafe','bakery','books','sweets']   # 가게 뒷벽 그림: 폭 2.4 x 높이 2.4m
SG=dict(wearA=('婦人服','LADIES WEAR',(250,248,244),(60,56,56)),wearB=('カジュアル','CASUAL WEAR',(38,40,46),(245,240,230)),wearC=('紳士服','MENS WEAR',(28,34,54),(240,236,226)),shoes=('くつ','SHOES',(248,240,226),(110,50,30)),bags=('かばん','BAGS',(120,70,44),(252,244,226)),
 drug=('くすり','DRUGS',(200,30,60),(255,255,255)),eye=('めがね','GLASSES',(240,246,248),(20,90,120)),gift=('アクセサリー','ACCESSORIES',(244,226,226),(150,60,90)),cafe=('喫茶','COFFEE',(56,38,28),(240,220,180)),bakery=('パン','BAKERY',(236,206,150),(90,50,20)),
 books=('本','BOOKS',(30,90,80),(250,250,240)),sweets=('甘味','SWEETS',(238,214,226),(130,40,70)),rice=('定食','RICE & GRILL',(34,26,22),(244,226,186)),noodle=('そば・うどん','NOODLES',(40,50,80),(250,246,232)),curry=('カレー','CURRY',(196,110,30),(255,250,236)),sushi=('すし','SUSHI',(236,226,206),(150,30,30)),izaka=('酒と肴','JAPANESE DINING',(70,20,20),(248,230,196)),hair=('美容室','HAIR SALON',(236,236,232),(50,50,56)))
K=list(SG);ZT={}
for i,k in enumerate(GOODS):ZT['g_'+k]=P(10+(i%6)*680,10+(i//6)*680,660,660)
for i,k in enumerate(K):ZT['s_'+k]=P(10+(i%5)*815,1380+(i//5)*150,800,136)
for i,k in enumerate(K):ZT['r_'+k]=P(10+(i%10)*400,1990+(i//10)*250,380,236)
for i in range(4):ZT[f'rk{i}']=P(10+i*510,2500,500,440)
for i in range(3):ZT[f'food{i}']=P(2060+i*670,2500,660,440)
for i in range(4):ZT[f'p{i}']=P(10+i*410,2960,400,560)
ZT.update(noren0=P(1660,2960,560,330),noren1=P(2240,2960,560,330),wide=P(2820,2960,1000,560),dir=P(1660,3310,1140,200),
 navA=P(10,3540,1400,200),navB=P(1430,3540,1400,200),wc=P(2850,3540,560,200),table=P(3430,3540,600,200),disp=P(10,3760,600,320),menu=P(630,3760,420,320),ex=P(1070,3760,320,320),drum=P(1400,3760,1200,150),drumb=P(1400,3920,1200,150),ink=P(2620,3760,1400,150),exits=P(2620,3920,1400,150))
def floor(name,base,N=10,n=2048,seed=1,var=3.,dk=.16,jc=(120,112,98)):
    """한 장 5 x 5m, 판 .5m. 몇 장은 조금 짙은 결"""
    r=np.random.default_rng(seed);k=n//N;m_=k*N;b=np.array(base,float)+np.zeros((N,N,3))+r.normal(0,var,(N,N,1));b[r.random((N,N))<dk]-=(13,15,19)
    a=np.kron(b,np.ones((k,k,1)));a+=(noise(m_,.8)*4+noise(m_,2.4)*3+noise(m_,60)*2)[...,None];a[noise(m_,1.3)>2.2]-=16
    m=np.zeros((m_,m_),'f4')
    for o in range(5):q=(np.arange(0,m_,k)+o)%m_;m[q]=1;m[:,q]=1
    m=G(m,.7,mode='wrap')[...,None];save(name,a*(1-m*.7)+np.array(jc,float)*m*.7);nrm(name+'_n',-m[...,0]+noise(m_,60)*.3,1.)
def wave(n=1024,h=256):
    """천장 밑 흰 띠: 옆으로 흐르는 물결 돋을새김. 위아래 끝이 밝음"""
    x=np.arange(n)/n*2*np.pi;y=np.linspace(0,1,h)[:,None]
    f=np.zeros((h,n))
    for a,k,p,w in((.13,1,0.,9),(.10,2,1.1,11),(.07,3,2.,14),(.09,2,3.7,8)):f+=np.sin((y+a*np.sin(k*x+p)[None])*w*2.2+p)
    g=np.gradient(f,axis=0);g/=np.abs(g).max();e=np.exp(-y*9)*22+np.exp(-(1-y)*7)*26;a=np.array([222,222,226.])[None,None]+(g*26+e)[...,None];save('zsn_wave',np.minimum(a,254))
def green(n=1024):
    """출구 계단의 세로로 긴 녹색 타일. 한 장 1.2 x 1.2m"""
    r=np.random.default_rng(5);a=np.zeros((n,n,3));cw,ch=n//16,n//8
    for i in range(16):
        for j in range(8):
            c=np.array([[110,134,74],[92,120,66],[130,150,84],[78,104,64]][r.integers(4)],float)+r.normal(0,6,3);y=(j*ch+(i%2)*ch//2);ys=np.arange(y,y+ch)%n;a[np.ix_(ys,range(i*cw,(i+1)*cw))]=c;a[ys[:4],i*cw:(i+1)*cw]=(150,152,134)
        a[:,i*cw:i*cw+4]=(150,152,134)
    save('zsn_green',a+(noise(n,3)*5)[...,None])
def ceil(n=1024):
    a=np.array([236,232,222.])[None,None]+(noise(n,120)*1.5)[...,None]+np.zeros((n,n,1));save('zsn_ceil',a)
    q=noise(n,2.2);a=np.array([228,223,210.])[None,None]+(noise(n,90)*2)[...,None]+np.zeros((n,n,1));a[q>1.5]-=22;a[q<-1.6]+=9;save('zsn_ceilr',a)
def shut(n=512):
    """가로 골의 접이문. 한 장 .8m, 골 8개"""
    y=(np.arange(n)/n*8)%1;v=np.where(y<.12,.62,np.where(y<.2,.8,1.-.10*y));a=np.array([232,232,230.])[None,None]*v[:,None,None]+np.zeros((n,n,1));save('zsn_shut',a)
def slats(n=512):
    a=np.zeros((n,n,3))+(214,200,168)
    for i in range(16):x=i*32;a[:,x:x+11]=(120,106,82);a[:,x+11:x+14]=(236,226,200)
    save('zsn_slat',a)
def shirts(d,r,x,y,w,h,pal,hang=True):
    """옷걸이에 빽빽이 걸린 옷"""
    if hang:d.rectangle([x,y,x+w,y+4],fill=(170,170,172))
    q=x+4
    while q<x+w-16:
        u=int(r.integers(9,22));l=int(h*r.uniform(.62,.95));c=np.array(pal[r.integers(len(pal))])+r.integers(-12,12,3);c=tuple(int(v) for v in np.clip(c,0,255));s=tuple(int(v*.72) for v in c)
        d.polygon([(q+u//2,y+4),(q+u,y+18),(q+u+1,y+l),(q-1,y+l),(q,y+18)],fill=c);d.line([q,y+18,q-1,y+l],fill=s,width=2);d.line([q+u*.6,y+30,q+u*.6,y+l-2],fill=tuple(int(v*.86) for v in c),width=2);q+=u
def man(d,cx,y,h,c1,c2,sk=(226,214,198)):
    """마네킹"""
    d.ellipse([cx-h*.045,y,cx+h*.045,y+h*.12],fill=sk);d.polygon([(cx-h*.11,y+h*.16),(cx+h*.11,y+h*.16),(cx+h*.09,y+h*.5),(cx-h*.09,y+h*.5)],fill=c1)
    d.polygon([(cx-h*.11,y+h*.17),(cx-h*.15,y+h*.48),(cx-h*.11,y+h*.48),(cx-h*.07,y+h*.25)],fill=c1);d.polygon([(cx+h*.11,y+h*.17),(cx+h*.15,y+h*.48),(cx+h*.11,y+h*.48),(cx+h*.07,y+h*.25)],fill=c1);d.polygon([(cx-h*.09,y+h*.5),(cx+h*.09,y+h*.5),(cx+h*.12,y+h*.8),(cx-h*.12,y+h*.8)],fill=c2)
    for s in(-1,1):d.rectangle([cx+s*h*.05-h*.018,y+h*.8,cx+s*h*.05+h*.018,y+h],fill=sk)
def atlas():
    im=Image.new('RGB',(W,H),(236,230,218));d=ImageDraw.Draw(im);r=np.random.default_rng(21);D=(30,28,28)
    B=lambda k:[round(q) for q in(ZT[k][0]*W,ZT[k][1]*H,(ZT[k][2]-ZT[k][0])*W,(ZT[k][3]-ZT[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-4,y-4,x+w+3,y+h+3],fill=c);return x,y,w,h
    PA=dict(wearA=[(238,226,214),(214,176,166),(180,150,130),(244,244,240),(120,92,88),(196,120,120)],wearB=[(60,74,104),(196,190,176),(120,130,96),(236,234,228),(170,80,50),(40,42,48)],wearC=[(40,44,60),(80,84,92),(120,110,98),(30,32,38),(210,214,222)])
    for k in GOODS:
        x,y,w,h=bg('g_'+k,{'cafe':(92,62,42),'bakery':(150,104,62),'eye':(226,236,238),'drug':(246,246,244),'gift':(240,226,218),'wearC':(120,96,74),'books':(196,170,130),'bags':(214,196,170)}.get(k,(242,236,224)))
        if k in PA:
            d.rectangle([x,y,x+w,y+66],fill=(250,240,214))
            for i in range(9):d.ellipse([x+40+i*70,y+20,x+62+i*70,y+42],fill=(255,255,246))
            for j,(q0,q1,yy) in enumerate(((.02,.46,.13),(.54,.98,.13),(.02,.46,.56),(.54,.98,.56))):shirts(d,r,x+int(w*q0),y+int(h*yy),int(w*(q1-q0)),int(h*.40),PA[k])
            man(d,x+w*.5,y+h*.34,h*.62,tuple(PA[k][1]),tuple(PA[k][4]));d.rectangle([x,y+h-26,x+w,y+h],fill=(176,140,100))
        else:
            n=dict(shoes=6,bags=4,drug=7,eye=6,gift=6,cafe=5,bakery=5,books=6,sweets=5)[k];pal=dict(shoes=[(60,40,32),(150,96,60),(24,24,26),(220,210,196),(170,40,50)],bags=[(120,70,40),(40,36,36),(190,150,110),(150,50,50),(90,100,80)],drug=[(230,60,80),(60,130,200),(250,210,60),(80,170,110),(250,250,250),(240,140,40)],eye=[(30,30,34),(120,70,40),(160,30,50),(90,90,100)],gift=[(230,190,90),(220,220,228),(210,120,150),(120,160,190)],cafe=[(230,220,200),(60,40,30),(180,140,90),(120,150,120)],bakery=[(214,150,70),(180,110,50),(236,190,110),(150,84,40)],books=[(200,60,50),(50,90,150),(240,220,150),(60,130,90),(240,240,236),(40,40,60)],sweets=[(250,200,210),(140,80,50),(250,240,210),(160,190,110),(200,60,80)])[k]
            d.rectangle([x,y,x+w,y+50],fill=(252,240,212))
            for j in range(n):
                y1=y+int(70+(j+1)*(h-90)/n);ph=(h-90)/n;d.rectangle([x,y1-int(ph)+4,x+w,y1-int(ph)+16],fill=(255,250,230) if k!='cafe' else (170,120,70));q=x+8
                while q<x+w-30:
                    c=np.array(pal[r.integers(len(pal))])+r.integers(-14,14,3);c=tuple(int(v) for v in np.clip(c,0,255))
                    if k=='shoes':u=52;d.polygon([(q,y1-6),(q,y1-26),(q+18,y1-28),(q+30,y1-16),(q+46,y1-12),(q+46,y1-4),(q,y1-4)],fill=c)
                    elif k=='bags':u=int(r.integers(60,96));v=int(ph*r.uniform(.4,.6));d.arc([q+10,y1-v-26,q+u-16,y1-v+26],180,360,fill=c,width=5);d.rounded_rectangle([q,y1-v,q+u-8,y1-2],8,fill=c)
                    elif k=='eye':u=66;d.ellipse([q,y1-40,q+26,y1-18],outline=c,width=5);d.ellipse([q+30,y1-40,q+56,y1-18],outline=c,width=5);d.line([q+24,y1-30,q+32,y1-30],fill=c,width=4)
                    elif k in('bakery','sweets'):u=int(r.integers(40,66));d.ellipse([q,y1-int(ph*.42),q+u-6,y1-2],fill=c);d.arc([q+6,y1-int(ph*.38),q+u-12,y1-8],200,320,fill=tuple(min(255,v+36) for v in c),width=4)
                    elif k=='books':u=int(r.integers(9,24));d.rectangle([q,y1-int(ph*r.uniform(.62,.82)),q+u-2,y1-2],fill=c)
                    elif k=='gift':u=int(r.integers(20,36));d.rectangle([q,y1-int(ph*.6),q+u-6,y1-2],fill=(250,246,240));d.ellipse([q+4,y1-int(ph*.45),q+u-10,y1-int(ph*.2)],outline=c,width=4)
                    else:u=int(r.integers(14,34));d.rectangle([q,y1-int(ph*r.uniform(.45,.8)),q+u-3,y1-2],fill=c);d.rectangle([q+2,y1-int(ph*.35),q+u-5,y1-int(ph*.22)],fill=(250,250,246))
                    q+=u
                d.rectangle([x,y1-2,x+w,y1+6],fill=(150,120,90) if k in('cafe','books','bakery') else (206,204,198))
    for k,(t,e,c,f) in SG.items():
        x,y,w,h=bg('s_'+k,c);bold(d,(x+w/2,y+50),t,78 if len(t)<6 else 66,f,'mm',2);text(d,(x+w/2,y+112),e,28,f,'mm')
        x,y,w,h=bg('r_'+k,(250,250,248));bold(d,(x+w/2,y+100),t,92 if len(t)<4 else 60,D,'mm',2);text(d,(x+w/2,y+176),e,30,D,'mm')
    for i,k in enumerate(('wearA','wearB','wearC','wearA')):x,y,w,h=bg(f'rk{i}',(232,226,214));shirts(d,r,x,y+30,w,h-60,PA[k] if i<3 else [(250,250,248),(200,214,226),(236,206,196),(150,170,150)]);d.rectangle([x,y+h-20,x+w,y+h],fill=(150,150,150))
    for i in range(3):                                                                    # 음식 모형 진열장
        x,y,w,h=bg(f'food{i}',(252,238,206))
        for j in range(3):
            y1=y+140+j*140;d.rectangle([x,y1,x+w,y1+10],fill=(150,110,70))
            for m in range(6):
                cx=x+58+m*108;c=[(196,120,50),(230,200,120),(120,60,30),(180,50,40),(240,236,220),(110,140,60)];d.ellipse([cx-46,y1-44,cx+46,y1-4],fill=[(246,246,244),(40,36,40),(150,40,30)][(m+i+j)%3]);d.ellipse([cx-34,y1-46,cx+34,y1-16],fill=c[r.integers(6)])
                for q in range(6):a,b=cx+r.integers(-26,20),y1-42+r.integers(0,18);d.ellipse([a,b,a+12,b+8],fill=c[r.integers(6)])
                d.rectangle([cx-24,y1-2,cx+24,y1+9],fill=(255,255,255));d.line([cx-16,y1+4,cx+14,y1+4],fill=(150,40,40),width=3)
    for i in range(4):x,y,w,h=B(f'p{i}');t=Image.new('RGB',(600,830));land(ImageDraw.Draw(t),t,(0,0,600,830),i);im.paste(t.resize((w,h),Image.LANCZOS),(x,y))
    x,y,w,h=B('wide');t=Image.new('RGB',(1000,560));land(ImageDraw.Draw(t),t,(0,0,1000,560),2);im.paste(t,(x,y))
    for k,c,f,t in(('noren0',(40,52,92),(244,240,228),'お食事処'),('noren1',(150,44,36),(250,240,220),'いらっしゃい')):
        x,y,w,h=bg(k,(214,150,80));n=4
        for i in range(n):d.rectangle([x+i*w//n+4,y,x+(i+1)*w//n-4,y+int(h*.8)],fill=c)
        [bold(d,(x+int((i+.5)*w/len(t)),y+int(h*.42)),q,int(w/len(t)*.7),f,'mm',2) for i,q in enumerate(t)]
    N=(24,60,150)
    x,y,w,h=bg('navA',(248,248,250));d.rectangle([x,y,x+150,y+h],fill=N);arrow(d,x+75,y+100,52,180,'white');bold(d,(x+180,y+70),'丸ノ内線・JR線',74,N,'lm',2);text(d,(x+184,y+150),'Marunouchi Line / JR Lines',42,N);bold(d,(x+980,y+70),'22出口',64,N,'lm',2);text(d,(x+984,y+146),'Exit 22',40,N)
    x,y,w,h=bg('navB',(248,248,250));d.rectangle([x+w-150,y,x+w,y+h],fill=N);arrow(d,x+w-75,y+100,52,0,'white');bold(d,(x+30,y+70),'西武新宿駅・歌舞伎町',74,N,'lm',2);text(d,(x+34,y+150),'Seibu-Shinjuku Sta. / Kabukicho',42,N)
    x,y,w,h=bg('wc',(240,244,250));[d.ellipse([x+50+i*110,y+30,x+86+i*110,y+66],fill=c) or d.polygon([(x+34+i*110+(16 if i else 0),y+74),(x+102+i*110-(16 if i else 0),y+74),(x+102+i*110-(0 if i else 16),y+170),(x+34+i*110+(0 if i else 16),y+170)],fill=c) for i,c in enumerate(((30,60,150),(200,40,60)))];bold(d,(x+290,y+70),'お手洗',62,D,'lm',2);text(d,(x+294,y+146),'Restrooms',42,D)
    x,y,w,h=bg('table',(246,240,230))
    for i in range(8):c=[(200,170,160),(110,120,140),(236,236,232),(160,90,80),(90,110,90)][i%5];d.rounded_rectangle([x+10+i%4*148,y+10+i//4*96,x+140+i%4*148,y+92+i//4*96],8,fill=c);d.line([x+18+i%4*148,y+50+i//4*96,x+132+i%4*148,y+50+i//4*96],fill=tuple(int(v*.8) for v in c),width=4)
    x,y,w,h=bg('disp',(250,240,214));[d.ellipse([x+20+i*82,y+190,x+88+i*82,y+300],fill=[(220,190,90),(200,200,210),(220,140,160)][i%3]) for i in range(7)];[d.line([x+20+i*30,y+20,x+20+i*30,y+90+r.integers(40)],fill=(190,160,90),width=4) for i in range(19)];d.rectangle([x,y+150,x+w,y+160],fill=(200,190,170))
    x,y,w,h=bg('menu',(252,250,244));bold(d,(x+w/2,y+40),'本日のおすすめ',46,(150,40,30),'mm',1)
    for i in range(6):q=x+14+i%3*136;v=y+80+i//3*120;d.rectangle([q,v,q+124,v+80],fill=(90,50,30));d.ellipse([q+20,v+12,q+104,v+70],fill=[(214,150,60),(190,60,40),(236,220,180)][i%3]);d.line([q,v+96,q+90,v+96],fill=D,width=5)
    x,y,w,h=bg('ex',N);bold(d,(x+w/2,y+70),'出口',90,'white','mm',2);text(d,(x+w/2,y+140),'Exit',50,'white','mm')
    for i in range(7):d.rectangle([x+60+i*28,y+290-i*18,x+92+i*28,y+300],fill='white')
    for k,c in(('drum',(238,130,210)),('drumb',(80,150,240))):
        x,y,w,h=bg(k,(246,246,252));[d.ellipse([x+i*100+8,y+20,x+i*100+92,y+130],fill=c,outline=tuple(min(255,v+20) for v in c),width=6) for i in range(12)]
    x,y,w,h=bg('ink',(250,250,250));bold(d,(x+40,y+52),'この先は まだ つくっていません',64,D,'lm',2);text(d,(x+44,y+116),'End of the model',34,D)
    x,y,w,h=bg('exits',N);bold(d,(x+30,y+76),'1-6 出口',74,'white','lm',2);bold(d,(x+480,y+76),'7-13 出口',74,'white','lm',2);bold(d,(x+960,y+76),'P 駐車場',74,'white','lm',2)
    x,y,w,h=bg('dir',(248,248,250));d.rectangle([x,y,x+w,y+44],fill=N);bold(d,(x+20,y+23),'地下街のご案内  Floor Guide',30,'white','lm',1)
    for i in range(44):q=x+16+(i%22)*50;v=y+58+(i//22)*76;d.rectangle([q,v,q+44,v+50],fill=[(246,214,190),(200,220,240),(220,236,200),(246,236,180)][r.integers(4)],outline=(160,160,160))
    im.save(O+'zsn_atlas.png')
if __name__=='__main__':floor('zsn_floor',(222,214,196));floor('zsn_brown',(150,132,112),seed=3,var=7,dk=.3,jc=(88,78,66));wave();green();ceil();shut();slats();atlas()
