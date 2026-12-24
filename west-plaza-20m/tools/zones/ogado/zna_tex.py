"""서쪽 출구 북쪽 길의 간판과 창 그림. 모두 새로 그린 것이고 사진을 잘라 쓰거나 베끼지 않음. 가게 이름, 광고, 값은 지어낸 것(길 이름만 실제). 글꼴: IPA P고딕, Google Fonts의 SIL OFL 글꼴(그릴 때만 씀)"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D]
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G
from tex import O,FONT
from zna_atlas import *
FD=os.environ.get('FONTS','/tmp/w/fonts')+'/';FN=dict(d='DelaGothicOne-Regular',k='KaiseiDecol-Bold',p='PottaOne-Regular',r='ReggaeOne-Regular',o='RocknRollOne-Regular',b='YujiBoku-Regular',z='ZenKakuGothicNew-Black',n='ZenKakuGothicNew-Bold',u='MPLUSRounded1c-Black',a='ZenAntique-Regular',e='BebasNeue-Regular',f='PlayfairDisplaySC-Bold')
ft=lambda f,s:ImageFont.truetype(FD+FN[f]+'.ttf',int(s));WH=(246,245,240);K=(26,25,26)
im=Image.new('RGB',(AW,AH),(118,116,112));d=ImageDraw.Draw(im)
def tx(x,y,t,s,c,f='z',w=0,sc=None,an='mm'):d.text((x,y),t,font=ft(f,s),fill=c,anchor=an,stroke_width=w,stroke_fill=sc or c)
def fit(t,f,w,h):
    s=h
    while s>8 and ft(f,s).getlength(t)>w:s-=2
    return s
def cell(k,c):x,y,w,h=P3K[k];d.rectangle([x-4,y-4,x+w+3,y+h+3],fill=c);return x,y,w,h
def line(k,t,c,f,fn,sub=None,wf=.86,hf=.7,dy=0.,w=0,sc=None):
    x,y,W,H=cell(k,c);s=fit(t,fn,W*wf,H*(hf if not sub else hf*.78));tx(x+W/2,y+H*(.47+dy if not sub else .40),t,s,f,fn,w,sc)
    if sub:tx(x+W/2,y+H*.83,sub,fit(sub,'n',W*.8,H*.17),f,'n')
    return x,y,W,H
def vert(x,y,h,t,s,c,f):
    t=t.replace(' ','　');st=min(s*1.06,h/len(t));o=(h-st*len(t))/2
    for i,q in enumerate(t):
        if q in 'ー〜&':b=Image.new('L',(int(s*1.4),)*2);ImageDraw.Draw(b).text((b.width/2,b.height/2),q,font=ft(f,s*.94),fill=255,anchor='mm');b=b.rotate(-90);im.paste(Image.new('RGB',b.size,c),(int(x-b.width/2),int(y+o+st*(i+.5)-b.height/2)),b)
        else:tx(x,y+o+st*(i+.5),q,min(s,st*.97),c,f)
def tone(k,a=5,edge=10,streak=8):
    """햇볕에 바래고 때가 탄 티"""
    x,y,w,h=P3K[k];g=np.random.default_rng(abs(hash(k))%997 if 0 else sum(map(ord,k))*31);p=np.asarray(im.crop((x,y,x+w,y+h))).astype('f4');q=G(g.standard_normal((h,w)),max(6,h*.1));q/=q.std();e=np.minimum(np.minimum.outer(np.arange(h),np.full(w,1e9)),np.minimum(np.arange(h)[::-1][:,None],np.minimum(np.arange(w),np.arange(w)[::-1])[None]));s=np.clip(G(g.standard_normal((1,w)),(0,3))/.3,0,3)*np.linspace(1,.2,h)[:,None]
    v=q*a*.6+G(g.standard_normal((h,w)),.7)*a*.3-np.exp(-e/(h*.03+2))*edge-s*streak*.4;im.paste(Image.fromarray(np.clip(p*.97+6+v[...,None],0,255).astype('u1')),(x,y))
g0=np.random.default_rng(11)
def note(x,y,s,c,two=False):
    d.ellipse([x-s*.5,y-s*.35,x+s*.5,y+s*.35],fill=c);d.rectangle([x+s*.34,y-s*1.9,x+s*.5,y],fill=c)
    if two:d.ellipse([x+s*1.1,y-s*.5,x+s*2.1,y+s*.2],fill=c);d.rectangle([x+s*1.94,y-s*2.1,x+s*2.1,y-s*.1],fill=c);d.polygon([(x+s*.34,y-s*1.9),(x+s*2.1,y-s*2.1),(x+s*2.1,y-s*1.6),(x+s*.34,y-s*1.4)],fill=c)
    else:d.polygon([(x+s*.5,y-s*1.9),(x+s*1.1,y-s*1.2),(x+s*1.0,y-s*.9),(x+s*.5,y-s*1.4)],fill=c)
def food(x,y,r,kind,g):
    """위에서 비스듬히 본 한 그릇"""
    E=lambda a,b,s,t,c:d.ellipse([x+a*r-s*r,y+b*r-t*r,x+a*r+s*r,y+b*r+t*r],fill=c);E(.05,.12,1.04,.78,(20,16,14));E(0,0,1.,.74,[(244,240,232),(150,30,28),(34,34,38),(232,226,210)][kind%4]);E(0,-.02,.86,.60,[(206,120,44),(214,150,66),(236,232,222),(150,84,40)][kind%4])
    for _ in range(46):
        a=g.uniform(0,6.283);q=g.uniform(0,.62)**.7;s=g.uniform(.05,.17);E(np.cos(a)*q,np.sin(a)*q*.66-.04,s,s*.7,[[(240,206,120),(250,226,160),(228,180,90)],[(196,60,40),(240,150,130),(230,100,70)],[(224,96,70),(250,236,230),(244,170,150)],[(120,60,30),(96,46,24),(160,92,46)]][kind%4][int(g.integers(3))])
    for _ in range(14):a=g.uniform(0,6.283);q=g.uniform(0,.55);E(np.cos(a)*q,np.sin(a)*q*.6-.08,.05,.035,(96,160,60))
    E(-.28,-.16,.17,.13,(250,248,240));E(-.28,-.16,.09,.075,(244,168,40))
    d.arc([x-r*.98,y-r*.72,x+r*.98,y+r*.72],190,300,fill=(255,255,252),width=max(2,int(r*.03)))
def signs():
    x,y,w,h=line('drug','ドラッグ 星くず堂',(198,24,36),WH,'z',wf=.5,hf=.72);tx(x+w*.13,y+h*.5,'薬',150,(198,24,36),'z') if 0 else None
    for q,t in((.12,'処方せん'),(.88,'化粧品  日用品')):tx(x+w*q,y+h*.5,t,62,WH,'n')
    x,y,w,h=cell('drugk',WH);d.rectangle([x+14,y+14,x+w-15,y+h-15],outline=(198,24,36),width=10);tx(x+w/2,y+h*.47,'薬',230,(198,24,36),'z')
    x,y,w,h=line('kitsune','うたたね鉄瓶',(240,236,226),K,'b',wf=.72,hf=.80,dy=.06);tx(x+w/2,y+44,'炭 と 酒',46,(120,30,24),'a');d.rectangle([x+w-120,y+h-130,x+w-50,y+h-40],fill=(170,34,28));tx(x+w-85,y+h-86,'瓶',62,WH,'b')
    x,y,w,h=line('roku','大衆酒場 六等星',(178,24,24),(252,226,120),'p',hf=.78,w=3,sc=(70,8,8))
    line('shiori','珈琲 しおり座',(58,38,28),(232,210,170),'a',hf=.66)
    x,y,w,h=cell('gosen',(250,248,240));c=[(246,196,30),(238,120,34),(232,70,60),(60,150,190)]
    for i in range(9):t=np.linspace(0,1,60);y0=y+h*(.1+.1*i)+0;P=[(x+w*q,y0+36*np.sin(q*7+i*.35)) for q in t];d.line(P,fill=c[i%4] if i%2==0 else (244,214,120),width=16 if i%3==0 else 8)
    d.rounded_rectangle([x+w*.17,y+h*.17,x+w*.83,y+h*.83],50,fill=(214,40,50));tx(x+w/2,y+h*.5,'カラオケ 五線譜の森',fit('カラオケ 五線譜の森','u',w*.6,150),WH,'u');[note(x+w*q,y+h*.72,62,(40,40,60),i%2==0) for i,q in enumerate((.05,.12,.87))]
    x,y,w,h=cell('gosenp',(248,190,36));d.polygon([(x,y+h),(x+w*.5,y),(x+w,y),(x+w,y+h)],fill=(240,128,36));[note(x+w*a,y+h*b,s,q,i%2==0) for i,(a,b,s,q) in enumerate(((.16,.55,90,(214,40,50)),(.55,.42,120,WH),(.36,.86,70,(60,110,170)),(.84,.80,80,(60,40,60)),(.80,.34,56,(214,40,50))))]
    x,y,w,h=line('sakyu','らーめん 砂丘',(236,184,40),(30,24,20),'d',hf=.64);d.line([(x+30,y+h-30),(x+w-30,y+h-30)],fill=(180,28,24),width=14)
    line('asagiri','コンタクト あさぎり',WH,(24,92,164),'z',hf=.66)
    x,y,w,h=line('sora','あまつぶ賃貸',(28,120,190),WH,'u',sub='お部屋さがし  2階  駅から1分',wf=.66,hf=.72);d.polygon([(x+70,y+150),(x+150,y+80),(x+230,y+150)],fill=(250,214,70));d.rectangle([x+92,y+150,x+208,y+230],fill=WH)
    line('oak','LANTERN & OAK',(28,40,34),(222,190,110),'f',sub='PUBLIC HOUSE',hf=.8)
    x,y,w,h=line('kamome','すし処 かもめ文庫',(236,232,222),(30,44,86),'a',hf=.68);d.rectangle([x,y+h-16,x+w,y+h],fill=(30,44,86))
    x,y,w,h=line('hoshi','ミニマート  ほしぞら',WH,(26,46,120),'u',wf=.6,hf=.62);d.rectangle([x,y,x+w,y+26],fill=(26,46,120));d.rectangle([x,y+h-30,x+w,y+h],fill=(240,176,40))
    line('harunire','英会話 ハルニレ',(20,110,90),WH,'z',hf=.6);x,y,w,h=line('kake','スポーツ館 かけあし',(20,24,34),WH,'z',wf=.8,hf=.6);d.polygon([(x,y+h),(x+60,y),(x+120,y),(x+60,y+h)],fill=(230,60,40))
    line('taiko','牛めし たいこ橋',(230,96,28),WH,'d',hf=.66)
    x,y,w,h=cell('nama',(246,244,238));tx(x+w*.21,y+h*.33,'焼き鳥',116,(200,20,24),'z');tx(x+w*.21,y+h*.72,'一本から',70,(200,20,24),'z');tx(x+w*.52,y+h*.5,'50',330,(212,16,22),'z',4);tx(x+w*.685,y+h*.72,'円',90,(212,16,22),'z');tx(x+w*.86,y+h*.5,'生180',150,(212,16,22),'z',2)
    x,y,w,h=cell('koromo',(204,22,32));tx(x+w/2,y+h*.40,'ころも',118,WH,'z');tx(x+w/2,y+h*.72,'市',140,WH,'z')
    line('hyaku','生活と家電の 百葉館',(240,239,234),(24,52,120),'z',hf=.6);line('hanare','はなれ雲ビル',(238,238,234),(60,62,70),'n',sub='HANAREGUMO  飲食 7F–2F',hf=.62)
    x,y,w,h=cell('cin',(20,22,40));[d.ellipse([x+w*a-r,y+h*b-r,x+w*a+r,y+h*b+r],fill=c) for a,b,r,c in((.74,.36,130,(236,150,60)),(.66,.42,120,(20,22,40)))];d.polygon([(x,y+h),(x+w*.3,y+h*.55),(x+w*.5,y+h*.8),(x+w*.8,y+h*.5),(x+w,y+h)],fill=(50,70,110));tx(x+w*.34,y+h*.26,'月と灯台',120,WH,'a');tx(x+w*.34,y+h*.42,'十二月 全国公開',42,(230,200,140),'n')
    line('build','第三 あけぼのビル',(70,72,76),(224,222,214),'n',hf=.55);x,y,w,h=cell('park',(20,80,170));tx(x+w/2,y+h*.32,'P',270,WH,'z');tx(x+w/2,y+h*.68,'空車',90,(250,220,70),'z');tx(x+w/2,y+h*.87,'高さ 2.1m',46,WH,'n')
    V=[('個室居酒屋 灯籠流し',(30,24,26),(240,196,110),'k'),('歯科 あおぞら台',(244,244,240),(24,110,170),'z'),('カラオケ 五線譜の森',(214,40,50),WH,'u'),('麻雀 南風荘',(24,86,60),(248,232,180),'r'),('あまつぶ賃貸',(28,120,190),WH,'u'),('囲碁サロン 石の音',(236,226,200),K,'a'),('漫画喫茶 栞の舟',(244,150,40),K,'d'),('英会話 ハルニレ',(20,110,90),WH,'z'),('大衆酒場 六等星',(178,24,24),(252,226,120),'p'),('整体 ほぐし綿',(242,236,240),(170,60,110),'u'),('質 三角屋根',(250,214,40),(180,20,24),'d'),('個別指導 ゆきうさ塾',(20,40,110),WH,'z')]
    for i,(t,c,f,fn) in enumerate(V):x,y,w,h=cell(f'vs{i}',c);d.rectangle([x+8,y+8,x+w-9,y+h-9],outline=f,width=3);tx(x+w/2,y+70,'%dF'%(i%6+2),72,f,'n');vert(x+w/2,y+130,h-160,t.replace(' ','　'),w*.66,f,fn)
    T=[('7F 南風荘',(24,86,60),WH),('6F 囲碁 石の音',WH,K),('5F ゆきうさ塾',(20,40,110),WH),('4F あおぞら台歯科',WH,(24,110,170)),('3F 五線譜の森',(214,40,50),WH),('2F しおり座',(58,38,28),(232,210,170)),('B1 灯籠流し',(30,24,26),(240,196,110)),('入居者募集',WH,(190,30,30)),('8F 事務所',(200,200,196),K),('2F ハルニレ',(20,110,90),WH),('3F ほぐし綿',(242,236,240),(170,60,110)),('4F 栞の舟',(244,150,40),K),('5F 会議室',(210,214,216),(40,60,90)),('9F 屋上庭',(120,160,90),WH)]
    for i,(t,c,f) in enumerate(T):line(f'tp{i}',t,c,f,'n',wf=.86,hf=.36)
    B=[((236,240,244),(24,70,140),'雨の日も、いい部屋を。','あまつぶ賃貸'),((190,24,40),WH,'今夜も六等星で。','大衆酒場 六等星'),((250,206,40),(30,30,40),'歌えば森になる。','カラオケ 五線譜の森'),((20,46,60),(230,236,230),'冬の夜は、灯台へ。','北の岬 観光協会')]
    for i,(c,f,t,s) in enumerate(B):
        x,y,w,h=cell(f'bb{i}',c);g=np.random.default_rng(i);[d.ellipse([x+w*a-r,y+h*b-r,x+w*a+r,y+h*b+r],fill=tuple(int(v*k+128*(1-k)) for v in c)) for a,b,r,k in zip(g.uniform(.1,.9,5),g.uniform(.5,.95,5),g.uniform(24,60,5),g.uniform(.6,.9,5))];tx(x+w/2,y+h*.34,t,fit(t,'z',w*.86,110),f,'z');d.line([(x+80,y+h*.55),(x+w-80,y+h*.55)],fill=f,width=4);tx(x+w/2,y+h*.74,s,70,f,'n')
    F=[('味噌らーめん','砂丘','880円',0),('海老天重','かもめ文庫','1,280円',1),('海鮮ちらし','かもめ文庫','1,480円',2),('牛めし','たいこ橋','480円',3),('地鶏の炭火焼','うたたね鉄瓶','980円',3),('赤辛鍋','六等星','1,180円',1),('大漁盛り','六等星','1,980円',2),('特製つけ麺','砂丘','950円',0)]
    for i,(t,s,p,q) in enumerate(F):
        c=[(28,24,24),(176,26,28),(238,232,218),(236,190,50)][i%4];f=WH if i%4<2 else K;x,y,w,h=cell(f'fp{i}',c);food(x+w/2,y+h*.50,w*.42,q,np.random.default_rng(i));tx(x+w/2,y+58,t,fit(t,'d',w*.88,76),f,'d');tx(x+w*.27,y+h-54,s,34,f,'n');tx(x+w*.73,y+h-58,p,50,(250,220,80) if i%4<2 else (190,24,24),'z')
    for i,(t,s,c,f) in enumerate((('冬の市','十二月一日から',(210,60,70),WH),('灯りの写真展','西口ギャラリー',(40,46,60),(240,210,140)),('防火週間','火の用心',(240,190,60),(160,24,20)),('夜汽車で北へ','冬の旅',(60,120,170),WH))):
        x,y,w,h=cell(f'ps{i}',c);g=np.random.default_rng(i+5);[d.polygon([(x+w*a,y+h*b),(x+w*(a+.24),y+h*b),(x+w*(a+.12),y+h*(b-.17))],fill=tuple(int(min(255,v*k)) for v in c)) for a,b,k in zip(g.uniform(0,.76,9),g.uniform(.5,.85,9),g.uniform(.6,1.4,9))];tx(x+w/2,y+100,t,fit(t,'z',w*.84,96),f,'z');tx(x+w/2,y+h-52,s,44,f,'n')
    for i in range(3):
        x,y,w,h=cell(f'mn{i}',[(246,240,226),(36,32,30),WH][i]);f=[K,(240,214,150),(150,24,24)][i];tx(x+w/2,y+40,['お品書き','本日のおすすめ','ランチ'][i],44,f,'a');g=np.random.default_rng(i);it=g.permutation(10)
        for j in range(8):yy=y+92+j*44;tx(x+24,yy,['焼き鳥','煮込み','冷奴','刺身盛り','天ぷら','からあげ','釜めし','味噌汁','玉子焼','枝豆'][int(it[j])],28,f,'n',an='lm');tx(x+w-22,yy,'%d円'%(g.integers(18,120)*10),28,f,'n',an='rm')
    x,y,w,h=cell('chalk',(36,44,40));tx(x+w/2,y+44,'本日の一杯',46,(236,232,210),'b');[tx(x+w/2,y+110+j*50,q,34,[(240,220,150),(236,232,220),(240,170,160)][j%3],'b') for j,q in enumerate(('地酒 三種','ゆず麦酒','燻製 盛り','鯖の炙り','おでん','乾杯割'))]
def signsT():
    def disc(k,ring,bg):x,y,w,h=cell(k,(150,152,154));d.ellipse([x+2,y+2,x+w-3,y+h-3],fill=WH);d.ellipse([x+8,y+8,x+w-9,y+h-9],fill=ring);d.ellipse([x+34,y+34,x+w-35,y+h-35],fill=bg);return x,y,w,h
    R,BL=(200,20,30),(22,70,160);x,y,w,h=disc('t_np',R,BL);d.line([(x+44,y+44),(x+w-45,y+h-45)],fill=R,width=26)
    x,y,w,h=disc('t_ne',R,R);d.rectangle([x+36,y+h/2-22,x+w-36,y+h/2+22],fill=WH);x,y,w,h=disc('t_30',R,WH);tx(x+w/2,y+h*.49,'30',120,BL,'z')
    x,y,w,h=cell('t_stop',R);tx(x+w/2,y+h*.32,'止まれ',66,WH,'z');x,y,w,h=cell('t_ped',BL);d.polygon([(x+w/2,y+16),(x+w-16,y+h-24),(x+16,y+h-24)],fill=WH);d.ellipse([x+w/2-14,y+72,x+w/2+14,y+100],fill=BL);d.line([(x+w/2,y+100),(x+w/2-4,y+150),(x+w/2-34,y+200)],fill=BL,width=16);d.line([(x+w/2-4,y+150),(x+w/2+30,y+200)],fill=BL,width=16);d.line([(x+w/2-34,y+128),(x+w/2+32,y+124)],fill=BL,width=12)
    x,y,w,h=cell('t_ow',BL);d.polygon([(x+24,y+48),(x+w-110,y+48),(x+w-110,y+18),(x+w-20,y+h/2),(x+w-110,y+h-18),(x+w-110,y+h-48),(x+24,y+h-48)],fill=WH)
    for k,t,s in(('t_road','青梅街道','Ome-kaido Ave.'),('t_road2','旧青梅街道','Kyu-Ome-kaido')):x,y,w,h=cell(k,BL);d.rounded_rectangle([x+6,y+6,x+w-7,y+h-7],14,outline=WH,width=5);tx(x+w/2,y+h*.38,t,86,WH,'z');tx(x+w/2,y+h*.79,s,44,WH,'n')
    x,y,w,h=cell('bann',(240,239,234));vert(x+w/2,y+40,h-330,'ここは旧青梅街道',104,K,'a');d.rectangle([x,y+h-250,x+w,y+h],fill=(48,54,58));vert(x+w/2,y+h-236,222,'西口北通',62,WH,'n')
    for k,m in(('mh0',0),('mh1',1),('mh2',2)):
        x,y,w,h=cell(k,(84,83,82));c=w/2;yy,xx=np.mgrid[0:h,0:w]-c+.5;r=np.hypot(xx,yy)/c;a=np.arctan2(yy,xx);v=(np.sin(xx*.30)*np.sin(yy*.30)>.1) if m==0 else ((np.sin(a*24)*(r>.45)+np.sin(r*40)*(r<=.45))>.1) if m==1 else (np.abs(np.sin(xx*.16+np.sign(np.sin(yy*.16))*1.5))>.6);q=np.where(v,118,64).astype('f4');q=np.where((r>.90)&(r<.95),50,np.where(r>=.95,104,q));q+=G(np.random.default_rng(m).standard_normal((h,w)),3)*30+G(np.random.default_rng(m+9).standard_normal((h,w)),30)*200;im.paste(Image.fromarray(np.clip(np.stack([q*1.02,q*.98,q*.93],-1),0,255).astype('u1')),(x,y))
    x,y,w,h=cell('grt',(110,111,110));[d.rectangle([x+8+i*16,y+12,x+17+i*16,y+h-13],fill=(16,16,16)) for i in range(39)]
    x,y,w,h=cell('mail',(176,178,178))
    for i in range(4):
        for j in range(5):a,b=x+8+i*102,y+8+j*70;d.rectangle([a,b,a+96,b+64],fill=(196,198,198),outline=(90,92,94),width=2);d.rectangle([a+12,b+10,a+84,b+20],fill=(40,40,42));d.rectangle([a+20,b+30,a+76,b+44],fill=(236,234,226));d.ellipse([a+44,b+48,a+54,b+58],fill=(80,80,80))
    x,y,w,h=cell('dir',(52,54,58));tx(x+w/2,y+36,'フロア案内',40,WH,'n');[(d.rectangle([x+16,y+72+j*54,x+w-17,y+118+j*54],fill=(226,226,220)),tx(x+30,y+95+j*54,'%dF  %s'%(8-j,q),30,K,'n',an='lm')) for j,q in enumerate(('事務所','南風荘','石の音','ゆきうさ塾','あおぞら台','五線譜の森','しおり座','入口'))]
    x,y,w,h=cell('elv',(150,152,154));d.rectangle([x+14,y+30,x+w-15,y+h],fill=(188,190,192));d.line([(x+w/2,y+30),(x+w/2,y+h)],fill=(40,40,42),width=5);d.rectangle([x+w/2-50,y+4,x+w/2+50,y+26],fill=(20,20,22));tx(x+w/2,y+15,'1',22,(255,140,40),'e');[d.rectangle([x+30+i*66,y+44,x+46+i*66,y+h],fill=(204,206,208)) for i in range(6)]
    x,y,w,h=cell('door',(120,124,126));d.rectangle([x+14,y+14,x+w-15,y+h-3],fill=(136,140,142),outline=(70,72,74),width=4);d.rectangle([x+w-62,y+h*.5,x+w-42,y+h*.5+46],fill=(210,212,212));d.rectangle([x+60,y+70,x+w-61,y+200],fill=(56,64,70));tx(x+w/2,y+250,'関係者以外立入禁止',24,(180,30,30),'n')
    x,y,w,h=cell('atm',(30,60,120));tx(x+w/2,y+h*.5,'ATM',150,WH,'z')
    for k,t,c in(('lab0','危険 さわるな',(246,206,40)),('lab1','管理番号 17-4',WH),('lab2','はり紙禁止',(230,232,232))):x,y,w,h=cell(k,c);tx(x+w/2,y+h/2,t,fit(t,'n',w*.86,40),K if k!='lab2' else (180,24,24),'n')
    x,y,w,h=cell('stk',(212,214,212));g=np.random.default_rng(4);[d.rectangle([x+a,y+b,x+a+s,y+b+s*.7],fill=c) for a,b,s,c in((20,20,90,(200,50,50)),(130,30,70,(40,60,120)),(220,16,60,(240,200,60)),(40,110,80,(30,30,34)),(150,100,110,(240,240,236)))]
def rooms():
    """창 너머 방: 상자 모양 방에 광선을 쏘아 그림. 위층은 아래에서 올려다보므로 천장과 등이 많이 보임"""
    W,H=WW//NCX,WH_//NCY;out=np.zeros((WH_,WW,3),'f4')
    for i in range(NCX*NCY):
        g=np.random.default_rng(100+i);lowr=i>=24;w,h=3.4,2.5;dp=g.uniform(4,9) if not lowr else g.uniform(3.5,6);S=2;x=(np.arange(W*S)+.5)/(W*S)*w;z=(1-(np.arange(H*S)+.5)/(H*S))*h+.2;X,Z=np.meshgrid(x,z);cx,cz,cd=w/2+g.uniform(-2,2),(-7. if not lowr else 1.6)+g.uniform(-1,1)*(.2 if lowr else 2),13. if not lowr else 7.;dx,dz=(X-cx)/cd,(Z-cz)/cd;ce=3.0;rw=g.uniform(2.,6.)
        t=np.full(X.shape,dp);n=np.zeros(X.shape,int)
        with np.errstate(divide='ignore',invalid='ignore'):
            for v,q in(((ce-Z)/dz,1),((0-Z)/dz,2),((-rw-X)/dx,3),((w+rw-X)/dx,4)):v=np.where(v>0,v,1e9);m=v<t;t[m]=v[m];n[m]=q
        Px,Pz=X+dx*t,Z+dz*t;warm=g.random()<(.35 if not lowr else .5);wall=np.array([(.52,.50,.46),(.46,.48,.50),(.55,.48,.38),(.40,.40,.42)][int(g.integers(4))]);on=g.random()<.72;L=(.9 if on else .22)*np.exp(-t*.10);C=np.ones(X.shape+(3,))*wall;C[n==1]=(.62,.62,.60);C[n==2]=(.24,.22,.20) if warm else (.27,.28,.30)
        tile=(np.mod(Px,.6)<.02)|(np.mod(t,.6)<.02);C[(n==1)&tile]*=.8;C[n>=3]*=.8
        a,b=g.uniform(0,1.2),g.uniform(.2,.9);li=(n==1)&(np.mod(Px-a,2.4)<1.2)&(np.mod(t-b,1.8)<.28);C=C*L[...,None]*(np.array([1.12,.98,.78]) if warm else np.array([.96,1.,1.02]));C[li]=((1.5,1.36,1.05) if warm else (1.35,1.42,1.45)) if on else (.35,.36,.36)
        for _ in range(int(g.integers(3,8))):                                             # 책상, 책장, 칸막이
            yb=g.uniform(.6,dp-.4);xa=g.uniform(-1.5,w);bw=g.uniform(.6,1.8);bh=g.choice([.75,1.2,1.9,2.2]);px,pz=X+dx*yb,Z+dz*yb;m=(px>xa)&(px<xa+bw)&(pz<bh)&(pz>0)&(yb<t);c=np.array([(.34,.24,.16),(.42,.42,.42),(.15,.15,.17),(.55,.53,.48),(.20,.27,.36)][int(g.integers(5))])*np.exp(-yb*.1)*(.75 if on else .2);C[m]=c;s=m&(np.mod(pz,.36)<.03)&(bh>1);C[s]*=.6
            if bh>1:k=(np.floor(px*26)*7+np.floor(pz/.36)*5).astype(int)%13;C[m&~s]*=(.55+.07*k[m&~s])[:,None]
        k=i%8;zz=(Z-.2)/h;xx=X/w                                                         # 앞의 가리개
        if not lowr and k in(1,4,6):
            e=[.35,.0,.6][(k//2)%3]+g.uniform(-.1,.1);m=zz>e;sl=np.mod(Z,.05)/.05;C[m]=(np.array([.62,.61,.57])*(.55+.5*sl)[...,None])[m]
        if not lowr and k==2:m=(xx<.34)|(xx>.80);C[m]=(np.array([.50,.46,.38])*(.62+.30*np.sin(X*46+np.sin(X*9)*2))[...,None])[m]
        if not lowr and k==5:m=zz>.0;C[m]=C[m]*.35+np.array([.30,.31,.31])                          # 비치는 막
        if k==7 and not lowr:
            for q in range(3):x0,z0=g.uniform(0,.8),g.uniform(.05,.6);m=(xx>x0)&(xx<x0+.17)&(zz>z0)&(zz<z0+.30);C[m]=np.array([(.7,.7,.66),(.6,.18,.15),(.2,.35,.55)][q])*.7
        C=np.asarray(Image.fromarray((np.clip(C,0,1.6)/1.6*255).astype('u1')).resize((W,H),1)).astype('f4')/255*1.6;out[(i//NCX)*H:(i//NCX+1)*H,(i%NCX)*W:(i%NCX+1)*W]=C
    out=out+G(np.random.default_rng(2).standard_normal(out.shape[:2]),.6)[...,None]*.012;Image.fromarray((np.clip(out/1.5,0,1)**(1/1.9)*255).astype('u1')).save(O+'zna_win.png')
if __name__=='__main__':
    signs();signsT();[tone(k) for k in P3K if not k.startswith(('t_','mh'))];im.resize((AW*3//4,AH*3//4),1).save(O+'zna_atlas.png');rooms();print('쓴 높이',USED3)
