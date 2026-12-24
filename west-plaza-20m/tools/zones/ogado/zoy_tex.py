"""오모이데요코초 골목의 그림. 모두 새로 그린 것이고 사진을 잘라 쓰거나 베끼지 않음. 가게 이름, 광고, 값은 모두 지어낸 것.
글꼴: IPA P고딕, Google Fonts의 SIL OFL 글꼴(FONTS 폴더에 내려받아 그림을 그릴 때만 씀)"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D]
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G
from tex import O,FONT,save,noise
from zoy_atlas import *
FD=os.environ.get('FONTS','/tmp/w/fonts')+'/';FN=dict(d='DelaGothicOne-Regular',k='KaiseiDecol-Bold',p='PottaOne-Regular',r='ReggaeOne-Regular',o='RocknRollOne-Regular',b='YujiBoku-Regular',m='YujiMai-Regular',y='YuseiMagic-Regular')
ft=lambda f,s:ImageFont.truetype(FD+FN[f]+'.ttf' if f in FN else FONT,int(s))
R=np.random.default_rng(41);WH=(246,242,232);K=(24,22,22);RD=(176,26,26)
im=Image.new('RGB',(YW,YH),(120,110,100));d=ImageDraw.Draw(im)
def tx(x,y,t,s,c,f='g',w=0,sc=None,an='mm',dd=None):(dd or d).text((x,y),t,font=ft(f,s),fill=c,anchor=an,stroke_width=w,stroke_fill=sc or c)
def fit(t,f,w,h):
    s=h
    while s>8 and ft(f,s).getlength(t)>w:s-=2
    return s
def cell(k,c):x,y,w,h=PXY[k];d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
def vert(x,y,h,t,s,c,f,w=0,sc=None):
    """세로쓰기. 가운데 x, 위 y부터 높이 h 안에 고르게"""
    t=t.replace(' ','');st=min(s*1.08,h/len(t));o=(h-st*len(t))/2
    for i,q in enumerate(t):
        if q=='ー':b=Image.new('L',(int(s*1.4),)*2);ImageDraw.Draw(b).text((b.width/2,b.height/2),q,font=ft(f,s*.94),fill=255,anchor='mm',stroke_width=w);b=b.rotate(-90);im.paste(Image.new('RGB',b.size,c),(int(x-b.width/2),int(y+o+st*(i+.5)-b.height/2)),b)
        else:tx(x,y+o+st*(i+.5),q,min(s,st*.98),c,f,w,sc)
def tone(k,a=10,edge=18,streak=14,seed=0):
    """칸 하나에 낡은 티: 얼룩, 가장자리 때, 흘러내린 자국"""
    x,y,w,h=PXY[k];g=np.random.default_rng(seed+len(k)*7);p=np.asarray(im.crop((x,y,x+w,y+h))).astype('f4');q=G(g.standard_normal((h,w)),max(6,h*.08));q/=q.std();e=np.minimum.outer(np.minimum(np.arange(h),np.arange(h)[::-1]),np.full(w,1e9));e=np.minimum(e,np.minimum(np.arange(w),np.arange(w)[::-1])[None]);s=G(g.standard_normal(w),2.5);s=np.clip(s/s.std(),0,3)[None]*np.linspace(1,.25,h)[:,None]
    v=q*a*.5+G(g.standard_normal((h,w)),.7)*a*.35-np.exp(-e/(h*.05+2))*edge-s*streak*.5;im.paste(Image.fromarray(np.clip(p+v[...,None]*np.array([.9,1,1.12]),0,255).astype('u1')),(x,y))
def grain(k,seed=0,vert_=False,c=(150,104,62),v=16):
    x,y,w,h=PXY[k];g=np.random.default_rng(seed);n=G(g.standard_normal((h,w)),(30,.8) if vert_ else (.8,30));n/=n.std();a=np.array(c,'f4')+(n*v)[...,None];im.paste(Image.fromarray(np.clip(a,0,255).astype('u1')),(x-0,y));return x,y,w,h
def signs():
    st=[('w',K,'b',None),(RD,WH,'p',None),((30,44,92),WH,'k',None),((236,228,206),(120,24,22),'r',None),('w2',(30,20,14),'k',None),((206,54,24),(252,236,190),'d',(60,16,10)),((240,196,48),(140,20,22),'p',None),((28,58,44),(244,232,196),'b',None),((40,36,36),(240,190,70),'r',None),((232,232,226),(28,52,120),'o',None),('w',WH,'b',None),((150,24,26),(250,214,90),'k',(70,8,10))]
    for i,t in enumerate(SHOP):
        c,f,fn,sc=st[(i*5+i//12)%12];k=f'fa{i}'
        if c in('w','w2'):x,y,w,h=grain(k,i,c=(142,96,56) if c=='w' else (196,150,96))
        else:x,y,w,h=cell(k,c)
        s=fit(t,fn,w*.80,h*.78);tx(x+w/2,y+h*.49,t,s,f,fn,1+s//50,sc)
        if i%3==0:
            for q in(x+44,x+w-44):d.ellipse([q-30,y+h/2-30,q+30,y+h/2+30],outline=f,width=5);tx(q,y+h/2,'酒肴串煮焼'[i//3%5],34,f,fn)
        if i%4==1:d.rectangle([x+7,y+7,x+w-8,y+h-8],outline=f,width=4)
        tone(k,9,22,16,i)
    bl=[('もつ焼き',(34,40,84),WH,'p'),('やきとり',RD,WH,'r'),('大衆酒場',(238,232,216),RD,'k'),('煮込み',(240,192,44),K,'p'),('立呑み処',(28,72,52),WH,'b'),('うなぎ',(238,230,208),K,'b'),('中華そば',(196,30,26),(252,222,100),'d'),('焼酎百選',(40,36,38),(236,206,130),'b'),('二階席あり',(236,236,230),(26,56,120),'o'),('おでん',(120,24,26),WH,'k'),('ホルモン',(30,30,32),(240,80,40),'d'),('地酒と肴',(224,214,186),(60,30,20),'m')]
    for i,(t,c,f,fn) in enumerate(bl):
        x,y,w,h=cell(f'bl{i}',c);d.rectangle([x+6,y+6,x+w-7,y+h-7],outline=f,width=3);o=0
        if i%3==0:d.ellipse([x+34,y+20,x+w-34,y+20+w-68],fill=f);tx(x+w/2,y+20+(w-68)/2,'生営二串'[i//3%4],54,c,fn);o=w-56
        vert(x+w/2,y+16+o,h-32-o,t,w*.76,f,fn,2);tone(f'bl{i}',7,14,10,i)
def lanterns():
    """등롱을 펼친 그림. 가로가 한 바퀴"""
    L=[(RD,'もつ焼',WH,'p'),((244,238,220),'酒場',RD,'r'),((244,190,40),'生',(150,24,20),'d'),(RD,'大衆酒場',(250,226,120),'k'),((244,238,220),'煮込',K,'b'),((244,190,40),'横丁',K,'p'),((236,232,220),'冷酒',(28,60,140),'k'),(RD,'串焼',WH,'d'),((244,198,60),'',K,'b'),((240,110,40),'一杯',WH,'r')]
    for i,(c,t,f,fn) in enumerate(L):
        x,y,w,h=cell(f'ln{i}',c)
        for q in(0,1):
            u=x+w*(.25+.5*q)
            if t:vert(u,y+26,h-52,t,min(112,(h-52)/len(t)),f,fn,3 if fn!='d' else 0)
        if i in(1,4,6):[d.rectangle([x,y+a,x+w,y+a+16],fill=RD if i!=6 else (28,60,140)) for a in(4,h-20)]
        if i==8:[d.polygon([(x+w*(a+.5)/8,y+90),(x+w*(a+.8)/8,y+150),(x+w*(a+.5)/8,y+210),(x+w*(a+.2)/8,y+150)],fill=(214,90,30)) for a in range(8)]
        a=np.asarray(im.crop((x,y,x+w,y+h))).astype('f4');r=np.arange(h)/h*17%1;a*=(.80+.24*np.sin(r*np.pi)**.6)[:,None,None];n=G(np.random.default_rng(i).standard_normal((h,w)),18);a+=(n/n.std()*5)[...,None];im.paste(Image.fromarray(np.clip(a,0,255).astype('u1')),(x,y))
def cloth():
    N=[((30,38,80),'やきとり',WH,'b'),((148,26,30),'もつ煮込',WH,'p'),((238,230,210),'おでん',(110,28,26),'k'),((26,58,48),'酒処',WH,'m'),((36,32,34),'灯ともし',(240,200,110),'b'),((60,42,84),'一献',WH,'b'),((210,96,30),'らーめん',WH,'d'),((222,220,210),'御食事処',(26,40,90),'r')]
    for i,(c,t,f,fn) in enumerate(N):
        x,y,w,h=cell(f'nr{i}',c)
        for j,q in enumerate(t):tx(x+w*(j+.5)/len(t),y+h*.52,q,min(h*.70,w/len(t)*.86),f,fn,2)
        a=np.asarray(im.crop((x,y,x+w,y+h))).astype('f4');u=np.arange(w)/w;g=np.random.default_rng(i);n=G(g.standard_normal((h,w)),(40,5));a*=(1+.07*n/n.std())[...,None];a+=g.normal(0,3.,(h,w))[...,None];a*=np.linspace(1.05,.9,h)[:,None,None];im.paste(Image.fromarray(np.clip(a,0,255).astype('u1')),(x,y))
def papers():
    M=['やきとり','もつ焼','煮込み','冷奴','枝豆','おでん盛合せ','熱燗','焼酎お湯割','生ビール','焼なす','ししとう','つくね','漬物','しろ たれ','かしら','なんこつ','砂肝','梅くらげ','川えび唐揚','肉豆腐','ポテサラ','馬刺し','厚揚げ','たこぶつ','レモン割','酎ハイ','ホッピング','ぎんなん'];M[26]='梅割り'
    for i,t in enumerate(M):
        c=[(246,232,190),(250,244,226),(244,212,140),(248,240,214)][i%4];x,y,w,h=cell(f'st{i}',c);p=(3+i*7%5)*100+[0,50,80][i%3];f=[K,RD,K,(30,50,120)][i%4]
        vert(x+w/2,y+8,h*.70,t,42,f,'byb'[i%3],1);vert(x+w/2,y+h*.74,h*.24,''.join('〇一二三四五六七八九'[int(q)] for q in str(p))+'円',20,RD,'b',1);tone(f'st{i}',5,20,0,i)
        if i%4==3:d.rectangle([x+1,y+1,x+w-2,y+h-2],outline=RD,width=2)
    P=[('生ビール',(238,170,28),RD,'p','mug'),('冷えた一杯',(24,70,140),WH,'d','mug'),('ハイボール',(244,200,60),K,'d','glass'),('純米酒',(236,230,214),K,'b','sake'),('梅酒ソーダ',(232,226,196),(130,40,60),'k','glass'),('横丁まつり',(200,40,30),(252,230,150),'r','lan'),('レモンサワ',(248,232,90),(40,110,50),'p','glass'),('もつ鍋の季節',(110,26,24),(250,220,160),'k','pot'),('地酒めぐり',(24,54,60),(236,220,170),'b','sake'),('焼きたて',(40,30,26),(240,110,40),'d','kus')]
    for i,(t,c,f,fn,kd) in enumerate(P):
        x,y,w,h=cell(f'po{i}',c);g=np.random.default_rng(i+3);a=np.zeros((h,w,3),'f4')+np.array(c,'f4');Y,X=np.mgrid[0:h,0:w];a*=(1.18-.55*np.hypot((X-w/2)/w,(Y-h*.62)/h))[...,None];im.paste(Image.fromarray(np.clip(a,0,255).astype('u1')),(x,y));m=x+w/2;b=y+h-26
        if kd=='mug':
            d.rounded_rectangle([m+40,b-150,m+92,b-40],20,outline=(236,236,230),width=13);d.rounded_rectangle([m-62,b-190,m+58,b],14,fill=(240,162,24),outline=(250,240,220),width=6);[d.line([m-40+j*24,b-150,m-40+j*24,b-14],fill=(250,196,70),width=7) for j in range(4)];[d.ellipse([m-74+j*24,b-222+(j%2)*10,m-26+j*24,b-172],fill=(252,250,242)) for j in range(5)]
        elif kd=='glass':
            d.polygon([(m-52,b-190),(m+52,b-190),(m+40,b),(m-40,b)],fill=tuple(int(v*.5+118) for v in (236,220,140)),outline=(250,250,244));[d.regular_polygon((m-20+(j%2)*36,b-150+j*30,19),4,rotation=int(g.integers(90)),fill=(236,242,240),outline=(200,214,214)) for j in range(4)];d.ellipse([m+20,b-216,m+74,b-162],fill=(246,216,60),outline=(250,246,214),width=6)
        elif kd=='sake':d.polygon([(m-16,b-214),(m+16,b-214),(m+18,b-160),(m+42,b-124),(m+42,b),(m-42,b),(m-42,b-124),(m-18,b-160)],fill=(34,70,56));d.rectangle([m-42,b-100,m+42,b-24],fill=(240,234,216));vert(m,b-98,72,'地酒',34,K,'b',1);d.ellipse([m+54,b-40,m+100,b],fill=(236,236,230))
        elif kd=='lan':[(d.ellipse([x+16+j*78,y+190+(j%2)*36,x+82+j*78,y+280+(j%2)*36],fill=(250,214,90),outline=(120,20,16),width=4)) for j in range(3)]
        elif kd=='pot':d.pieslice([m-90,b-190,m+90,b+20],0,180,fill=(36,28,26));d.ellipse([m-92,b-120,m+92,b-60],fill=(220,190,130),outline=(36,28,26),width=8);[d.ellipse([m+a-14,b-108+c_,m+a+14,b-86+c_],fill=q) for a,c_,q in((-50,8,(90,140,60)),(-14,-2,(200,150,110)),(24,10,(230,220,190)),(54,2,(180,50,30)))]
        else:
            for j in range(4):q=m-66+j*44;d.line([q,b-190,q,b],fill=(210,180,120),width=5);[d.rounded_rectangle([q-17,b-186+e*38,q+17,b-154+e*38],9,fill=(150,70,30) if e%2==0 else (120,50,24),outline=(70,30,16),width=3) for e in range(4)]
        s=fit(t,fn,w-24,76);tx(m,y+54,t,s,f,fn,0 if fn=='d' else 2);tx(m,y+108,['ぐいっと一杯','横丁の味','本日も営業中','ごゆっくりどうぞ'][i%4],22,f,'y');tone(f'po{i}',6,12,8,i)
    B=[('本日のおすすめ',['ぶり大根 六八〇','牛すじ 五五〇','あん肝 七二〇','白子ポン酢','熱燗 四二〇']),('お品書き',['しろ かしら','なんこつ タン','つくね(月見)','煮込み豆腐','お新香']),('ENGLISH MENU',['Grilled chicken','Motsu stew','Hot sake','No charge ok','Welcome!']),('営業中',['五時から','十一時半まで','席あります','二階どうぞ',''])]
    for i,(t,L) in enumerate(B):
        x,y,w,h=cell(f'bk{i}',(30,38,34));tx(x+w/2,y+40,t,fit(t,'y',w-30,44),(248,226,130),'y',1);[tx(x+22,y+96+j*54,q,fit(q,'y',w-44,34),[(240,240,232),(246,170,170),(180,220,240)][j%3],'y',an='lm') for j,q in enumerate(L)];d.line([x+16,y+68,x+w-16,y+70],fill=(230,230,220),width=3);tone(f'bk{i}',12,6,4,i)
    for i,(t,s) in enumerate((('お願い','路上での\n喫煙は\nご遠慮\nください'),('防犯カメラ','作動中'),('火の用心','横丁会'),('空席','あります'),('禁煙','店内は\n禁煙です'),('アルバイト','急募\n時給一二〇〇円〜'),('点検済','令和六年'),('撮影は','ひと声\nおかけ\nください'),('本日貸切','十九時より'),('当店は','席料を\nいただいて\nおります'))):
        c=[(248,246,238),(250,218,60),(200,34,30),(246,240,220),(248,248,244)][i%5];x,y,w,h=cell(f'nt{i}',c);f=WH if i%5==2 else K;tx(x+w/2,y+32,t,fit(t,'g',w-16,34),RD if i%5 in(0,3) else f,'g',1)
        for j,q in enumerate(s.split('\n')):tx(x+w/2,y+76+j*30,q,fit(q,'g',w-14,25),f)
        tone(f'nt{i}',5,14,6,i)
    for i in range(14):                                                      # 뜻 없는 스티커
        g=np.random.default_rng(i+90);c=[tuple(int(v) for v in g.integers(20,245,3)) for _ in range(3)];x,y,w,h=cell(f'sk{i}',c[0]);[(d.ellipse if q%2 else d.rectangle)([x+w*.12*(q+1),y+h*.13*(q+1),x+w-w*.12*(q+1),y+h-h*.13*(q+1)],fill=c[(q+1)%3]) for q in range(3)];tx(x+w/2,y+h/2,['MOKU','ねこ','YORU','酔','GURU','路地','PAKU','夜','ZZZ','丸','KEMU','串','HOI','旅'][i],34,WH if sum(c[0])<380 else K,'dpory'[i%5],3,K if sum(c[0])<380 else WH);tone(f'sk{i}',10,16,10,i)
def things():
    for i,(c,t) in enumerate((((238,226,190),'麦'),((240,240,236),'吟'),((186,34,30),'帆影'),((30,60,120),'波'),((230,190,70),'黄金'),((40,80,56),'森'),((246,244,238),'梅'),((60,40,30),'黒糖'))):x,y,w,h=cell(f'lb{i}',c);f=K if sum(c)>420 else WH;tx(x+w/2,y+h/2-6,t,40 if len(t)<2 else 34,f,'b',1);d.rectangle([x+3,y+3,x+w-4,y+h-4],outline=f,width=2);d.rectangle([x+20,y+h-16,x+w-20,y+h-11],fill=f)
    for i,(t,c,f) in enumerate((('新宿 思い出横丁',(24,24,26),WH),('防犯カメラ作動中',(244,206,40),K),('火の用心',(236,232,222),RD),('自転車通り抜け禁止',(246,246,242),RD))):x,y,w,h=cell(f'sp{i}',c);d.rectangle([x+3,y+3,x+w-4,y+h-4],outline=f,width=3);vert(x+w/2,y+12,h-24,t,46,f,'g' if i%2 else 'k',1);tone(f'sp{i}',5,10,8,i)
    for i,(c,t) in enumerate((((236,182,28),'麦星'),((190,34,30),'帆影'),((36,84,160),'波印'),((230,182,30),'小福麦'),((30,96,60),'苔清水'))):
        x,y,w,h=cell(f'cr{i}',c);k=tuple(int(v*.38) for v in c);[d.rounded_rectangle([x+10+a*42,y+10+b*36,x+42+a*42,y+36+b*36],5,fill=k) for a in range(5) for b in(0,3)];d.rectangle([x+12,y+50,x+w-13,y+h-46],fill=tuple(int(v*.94) for v in c));tx(x+w/2,y+h/2+1,t,40,WH if sum(c)<380 else RD,'d');[d.line([x,q,x+w,q],fill=tuple(min(255,int(v*1.14)) for v in c),width=3) for q in(y+3,y+h-4)];tone(f'cr{i}',9,20,10,i)
    x,y,w,h=cell('omo',(22,104,66));d.rectangle([x,y,x+330,y+h],fill=(26,28,30));d.rectangle([x+w-330,y,x+w,y+h],fill=(26,28,30));tx(x+165,y+h/2,'新宿',120,WH,'k',2);tx(x+w-165,y+h/2,'西口',120,WH,'k',2);g=np.random.default_rng(4)
    for q in range(330):a,b=x+345+int(g.integers(0,w-690)),y+12+int(g.integers(0,h-24));s=int(g.integers(3,9));d.ellipse([a-s,b-s,a+s,b+s],fill=[(70,160,110),(48,136,90),(150,200,120)][q%3])
    tx(x+w/2,y+h/2-8,'思い出横丁',218,(250,226,92),'p',8,(16,70,48));d.rectangle([x+4,y+4,x+w-5,y+h-5],outline=(196,206,196),width=7);tone('omo',6,14,10)
    c=(232,92,26);x,y,w,h=cell('orgs',c);tx(x+w*.43,y+h*.34,'ひなげし質店',176,(20,18,18),'d',6,WH);tx(x+w*.40,y+h*.80,'時計・バッグ・貴金属',84,K,'g',3);d.rectangle([x+w-420,y+h-124,x+w-30,y+h-40],fill=(30,50,120));tx(x+w-225,y+h-82,'EXCHANGE',52,WH,'d');tx(x+w-128,y+96,'高価',92,(250,226,60),'p',5,K)
    x,y,w,h=cell('orgw',c);d.ellipse([x+w/2-128,y+70,x+w/2+128,y+326],fill=WH,outline=K,width=17);tx(x+w/2,y+196,'質',176,K,'k',5);tx(x+72,y+90,'買',104,K,'k',5,WH);tx(x+w-72,y+90,'取',104,K,'k',5,WH);d.polygon([(x+60,y+376),(x+116,y+340),(x+116,y+356),(x+w-60,y+356),(x+w-60,y+396),(x+116,y+396),(x+116,y+412)],fill=WH);tx(x+w/2+36,y+376,'入口はこちら',38,K,'g',1)
    x,y,w,h=cell('orgn',(250,214,50));tx(x+w/2,y+h/2,'ただいま無料査定中',74,RD,'d')
    x,y,w,h=cell('tkt',(250,206,30));d.rectangle([x+14,y+118,x+w-14,y+h-16],fill=(206,30,120));tx(x+w/2,y+62,'金券ショップ ひまわり',82,K,'d');tx(x+w/2,y+218,'チケット 買取・販売',98,WH,'d');tone('tkt',5,14,10);x,y,w,h=cell('tkt2',(238,238,232));tx(x+w/2,y+h/2,'外貨両替  新幹線  高速バス',58,(30,60,150),'d');tone('tkt2',5,14,10)
    x,y,w,h=cell('ac',(214,210,198));d.rounded_rectangle([x+14,y+14,x+206,y+206],10,fill=(70,70,68));[d.ellipse([x+110-r,y+110-r,x+110+r,y+110+r],outline=(192,188,178),width=2) for r in range(12,95,9)];[d.line([x+110,y+110,x+110+92*np.cos(a),y+110+92*np.sin(a)],fill=(192,188,178),width=2) for a in np.arange(0,6.28,.52)];d.ellipse([x+92,y+92,x+128,y+128],fill=(198,194,184));[d.line([x+224,y+30+q*12,x+284,y+30+q*12],fill=(150,148,140),width=3) for q in range(8)];d.rectangle([x+228,y+150,x+280,y+190],fill=(196,60,40) if 0 else (232,230,222));tx(x+254,y+170,'涼風',22,(40,70,140));tone('ac',10,26,30,3)
    x,y,w,h=cell('acs',(206,202,190));[d.line([x+8,y+16+q*9,x+w-8,y+16+q*9],fill=(120,118,112),width=4) for q in range(21)];tone('acs',10,26,30,3)
    x,y,w,h=cell('mtr',(66,68,72));d.rounded_rectangle([x+16,y+18,x+w-17,y+96],8,fill=(196,204,204),outline=(30,30,32),width=4);d.rectangle([x+30,y+34,x+100,y+54],fill=(30,34,34));[tx(x+38+q*13,y+44,str(int(R.integers(10))),17,WH) for q in range(5)];d.ellipse([x+36,y+62,x+94,y+80],fill=(160,166,166),outline=(60,60,60),width=2);tx(x+w/2,y+126,'電力量計',20,(210,210,204));tone('mtr',7,16,14,1)
    x,y,w,h=cell('brk',(206,200,186));d.rounded_rectangle([x+8,y+8,x+w-9,y+h-9],8,outline=(150,146,134),width=4);d.ellipse([x+w-34,y+h/2-9,x+w-16,y+h/2+9],fill=(90,90,88));d.rectangle([x+20,y+22,x+90,y+42],fill=(240,220,60));tx(x+55,y+32,'高電圧',18,K);tone('brk',12,26,34,2)
    x,y,w,h=cell('fan',(150,146,138));d.ellipse([x+12,y+12,x+w-13,y+h-13],fill=(34,32,30));[d.pieslice([x+22,y+22,x+w-23,y+h-23],a,a+52,fill=(92,86,78)) for a in range(0,360,90)];d.ellipse([x+82,y+82,x+118,y+118],fill=(120,114,104));[d.line([x+12,y+q,x+w-12,y+q],fill=(120,116,108),width=2) for q in range(20,190,15)];tone('fan',12,30,34,2)
    x,y,w,h=cell('louv',(170,164,152));[d.rectangle([x+10,y+12+q*17,x+w-11,y+20+q*17],fill=(70,66,60)) for q in range(8)];tone('louv',12,26,34,2);x,y,w,h=cell('kegl',(196,198,200));d.rectangle([x,y+34,x+w,y+76],fill=(190,34,30));tx(x+w/2,y+55,'生樽二〇L',30,WH,'d');tone('kegl',9,10,8)
    x,y,w,h=cell('cald',(120,96,66));[d.ellipse([x+a-s,y+b-s,x+a+s,y+b+s],fill=c) for a,b,s,c in((40,40,26,(214,196,150)),(100,54,30,(150,96,56)),(164,40,24,(236,226,200)),(60,110,30,(110,66,40)),(126,116,24,(226,206,160)),(180,108,28,(170,120,80)),(20,90,16,(120,150,60)),(200,70,15,(120,150,60)))];tone('cald',14,20,0)
    for kk in('shelf','shelf2'):                                                # 술병과 그릇이 놓인 선반
        x,y,w,h=grain(kk,7,c=(84,54,34));g=np.random.default_rng(len(kk));q0=[]
        for r in range(3):
            b=y+h*(r+1)/3-10;a=x+8;d.rectangle([x,b-h/3+12,x+w,b],fill=(48,32,24) if kk=='shelf' else (150,112,72))
            while a<x+w-40:
                if (r+len(kk))%3==1:s=int(g.integers(30,46));[d.rounded_rectangle([a,b-10-j*8,a+s,b-3-j*8],4,fill=[(232,230,220),(60,80,130),(180,150,110)][j%3 if s%2 else 0],outline=(110,104,96)) for j in range(int(g.integers(3,9)))];a+=s+9
                else:s=int(g.integers(19,29));t=int(g.integers(62,96));c=[(44,28,18),(24,66,44),(196,206,200),(30,44,84),(120,70,30),(230,226,212)][int(g.integers(6))];d.rounded_rectangle([a,b-t,a+s,b],5,fill=c);d.rectangle([a+s*.3,b-t-15,a+s*.7,b-t+6],fill=c);d.rectangle([a+s*.28,b-t-19,a+s*.72,b-t-12],fill=(200,170,80));d.rectangle([a+1,b-t*.62,a+s-1,b-t*.2],fill=[(240,232,210),(200,40,36),(236,190,70)][int(g.integers(3))]);d.line([a+4,b-t+8,a+4,b-6],fill=tuple(min(255,v+70) for v in c),width=2);a+=s+5
            d.rectangle([x,b,x+w,b+10],fill=(120,82,50))
    x,y,w,h=cell('fridge',(40,46,52));g=np.random.default_rng(5)
    for r in range(5):
        b=y+(r+1)*h/5-8;d.rectangle([x+12,b-h/5+18,x+w-12,b],fill=(206,218,220));a=x+16
        while a<x+w-40:s=int(g.integers(24,32));c=[(70,38,18),(24,84,50),(230,190,60),(200,40,40),(220,224,220)][int(g.integers(5))];d.rounded_rectangle([a,b-74,a+s,b],6,fill=c);d.rectangle([a,b-48,a+s,b-20],fill=(240,236,224));d.rectangle([a+8,b-90,a+s-8,b-70],fill=c);a+=s+4
        d.rectangle([x+12,b,x+w-12,b+5],fill=(180,186,190))
    for i in(0,1):                                                            # 자동판매기 앞면(지어낸 음료)
        c=[(24,46,130),(196,34,34)][i];x,y,w,h=cell(f'vend{i}',c);g=np.random.default_rng(i+20);d.rectangle([x+22,y+30,x+w-22,y+440],fill=(236,242,246))
        for r in range(3):
            for q in range(8):a=x+34+q*44;b=y+150+r*132;k=tuple(int(v) for v in g.integers(20,240,3));d.rounded_rectangle([a+3,b-92,a+37,b],7,fill=k);d.rectangle([a+3,b-62,a+37,b-30],fill=tuple(int(255-v*.4) for v in k));tx(a+20,b-46,'茶水珈橙桃麦玄泉'[int(g.integers(8))],22,k);d.rectangle([a+2,b+8,a+38,b+22],fill=(250,250,250));tx(a+20,b+15,'一五〇',11,K);d.rectangle([a+6,b+25,a+34,b+32],fill=[(220,40,40),(40,90,200)][r==2])
        d.rectangle([x+w-120,y+470,x+w-40,y+590],fill=(200,204,206));d.rectangle([x+w-92,y+488,x+w-86,y+520],fill=K);d.rectangle([x+w-108,y+540,x+w-52,y+566],fill=(30,60,40));d.rounded_rectangle([x+30,y+640,x+w-30,y+728],8,fill=(18,20,24),outline=(150,152,156),width=5);tx(x+150,y+530,['つめた〜い','あったか〜い'][i],44,WH,'o',1);tone(f'vend{i}',4,10,10)
    x,y,w,h=cell('vtop',(24,116,64));tx(x+w/2,y+h/2,'思い出横丁',66,(250,240,150),'p',2)
    x,y,w,h=cell('koji',(238,186,30));[d.polygon([(x+q*48-60,y+h),(x+q*48-30,y+h),(x+q*48+30,y),(x+q*48,y)],fill=(26,26,28)) for q in range(11)];tone('koji',9,16,12);x,y,w,h=cell('tarp',(40,92,150));[d.line([x+q*8,y,x+q*8,y+h],fill=(54,108,166),width=2) for q in range(25)];tone('tarp',12,10,6)
    x,y,w,h=cell('mhole',(66,64,62));c=(x+w//2,y+h//2);[d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],outline=(96,94,90),width=5) for r in(122,104,64,30)];[d.line([c[0]+r0*np.cos(a),c[1]+r0*np.sin(a),c[0]+r1*np.cos(a),c[1]+r1*np.sin(a)],fill=(100,98,94),width=7) for a in np.arange(0,6.28,.2618) for r0,r1 in((68,100),)];[d.line([c[0]+34*np.cos(a),c[1]+34*np.sin(a),c[0]+60*np.cos(a),c[1]+60*np.sin(a)],fill=(100,98,94),width=8) for a in np.arange(0,6.28,.524)];tone('mhole',12,6,0)
    x,y,w,h=cell('grat',(96,96,92));[d.rectangle([x+6+q*13,y+10,x+12+q*13,y+h-11],fill=(16,16,16)) for q in range(30)];tone('grat',12,14,0)
    x,y,w,h=cell('elp',(238,234,222));vert(x+w/2,y+14,h-110,'東口近道',84,K,'g',2);d.polygon([(x+30,y+h-60),(x+70,y+h-86),(x+70,y+h-70),(x+w-26,y+h-70),(x+w-26,y+h-50),(x+70,y+h-50),(x+70,y+h-34)],fill=(200,40,30));tone('elp',5,12,10)
    x,y,w,h=cell('hood',(150,150,148));tone('hood',14,30,40,5)
    D_=[((236,232,222),((0,0,22,(150,84,44)),(-14,12,10,(170,60,30)),(14,10,9,(120,160,70)))),((40,56,96),((0,0,24,(236,228,206)),(6,-4,9,(120,160,70)))),((196,170,130),((-10,0,13,(230,200,130)),(12,-4,13,(140,90,50)),(0,14,11,(236,230,214)))),((230,230,224),((0,0,26,(120,160,64)),))]
    for i,(c,L) in enumerate(D_):x,y,w,h=cell(f'dish{i}',c);d.ellipse([x+8,y+8,x+w-9,y+h-9],outline=tuple(int(v*.8) for v in c),width=3);[d.ellipse([x+50+a-s,y+50+b-s,x+50+a+s,y+50+b+s],fill=q) for a,b,s,q in L]
    x,y,w,h=cell('scal',(206,60,28));[d.rectangle([x+q*50,y,x+q*50+25,y+h],fill=(240,232,214)) for q in range(6)];x,y,w,h=cell('mesh',(54,56,56));[d.line([x+q*16,y,x+q*16,y+h],fill=(140,142,140),width=3) for q in range(16)];[d.line([x,y+q*16,x+w,y+q*16],fill=(140,142,140),width=3) for q in range(16)]
    x,y,w,h=cell('clk',(244,244,240));d.ellipse([x+4,y+4,x+w-5,y+h-5],outline=K,width=6);d.line([x+60,y+60,x+60,y+24],fill=K,width=6);d.line([x+60,y+60,x+86,y+72],fill=K,width=6)
    for k,c in PAL.items():cell('_'+k,c)
def tiles():
    n=2048;Y,X=np.mgrid[0:n,0:n].astype('f4');g=np.random.default_rng(12);fa=lambda c:np.zeros((n,n,3),'f4')+np.array(c,'f4');sp=lambda s,a:(noise(n,s)*a)[...,None]
    # 골목 벽돌 바닥: 가로 2.4m. 10x20cm 벽돌을 어긋나게 깔고, 이가 빠지거나 갈아 끼운 것과 기름때
    r=np.floor(Y/n*24).astype(int);o=(r%2)*.5;c=np.floor(X/n*12+o).astype(int)%12;t=g.normal(0,1,(24,12))[r,c];h=g.choice([0,1,2,3],(24,12),p=[.62,.2,.12,.06])[r,c];B_=np.array([(104,88,79),(92,80,76),(120,98,84),(84,78,78)],'f4');a=B_[h]*(1+t*.085)[...,None]+sp(.8,5)+sp(3,4);u=np.mod(X/n*12+o,1);v=np.mod(Y/n*24,1);e=np.minimum(np.minimum(u,1-u)*2,np.minimum(v,1-v));j=np.clip((.075-e)/.05,0,1);j=np.clip(j+(noise(n,2)*.12)*(j>.02),0,1)[...,None];a=a*(1-j)+(np.array([44,39,36],'f4')+sp(1.2,5))*j;a*=(1-.10*np.clip(noise(n,70),-1.2,2.4))[...,None];a-=np.clip(noise(n,24)-1.25,0,2)[...,None]*20;save('zoy_ilb',a)
    # 가운데 골목 바닥: 고운 아스팔트. 가로 3m
    a=fa((82,81,82))+sp(.7,9)+sp(1.6,6)+sp(8,2)+sp(90,5);q=noise(n,1.3);a[q>2.2]+=26;a[q<-2.2]-=20;w=noise(n,60);a-=np.clip(w-.8,0,2)[...,None]*8
    im2=Image.fromarray(np.clip(a,0,255).astype('u1'));d2=ImageDraw.Draw(im2)
    for q in range(5):                                                        # 가는 금
        p=[g.uniform(0,n),g.uniform(0,n)];L=[tuple(p)];b=g.uniform(0,6.28)
        for _ in range(26):b+=g.normal(0,.35);p=[p[0]+34*np.cos(b),p[1]+34*np.sin(b)];L.append(tuple(p))
        d2.line(L,fill=(48,47,47),width=3)
    im2.save(O+'zoy_asp.png')
    # 둑의 콘크리트 벽: 가로 8m, 세로 5.6m를 한 장에(위가 벽 꼭대기). 물때는 위에서 흐르고 아래는 검게 젖음
    z=1-Y/n;a=fa((199,184,165))+sp(1.,4)+sp(5,3)+sp(60,8);s=np.clip(G(g.standard_normal(n),5,mode='wrap')/.17,0,3.2)[None];s2=np.clip(G(g.standard_normal(n),26,mode='wrap')/.074,0,3)[None];L_=(.25+.75*np.clip((noise(n,(160,30)) if 0 else noise(n,50))*.4+.6,0,1));a-=(s*np.clip((z-.18)*1.5,0,1)*L_*24)[...,None]*np.array([.75,.95,1.1]);a-=(s2*np.clip((z-.5)*2,0,1)*L_*22)[...,None]*np.array([.8,1,1.1]);k=np.clip(1-z/np.maximum(.13+.05*noise(n,45),.05),0,1);a=a*(1-k*.62)[...,None]+np.array([42,40,34],'f4')*(k*.42)[...,None];ln=np.minimum(np.mod(z*5.6,1.35),1.35-np.mod(z*5.6,1.35));a*=(1-.42*np.exp(-(ln/.012)**2))[...,None];vx=np.minimum(np.mod(X/n*8,2.),2-np.mod(X/n*8,2.));a*=(1-.35*np.exp(-(vx/.010)**2))[...,None];a-=np.exp(-np.clip(ln,0,1)/.05)[...,None]*7
    hx,hz=np.mod(X/n*8+.5,1.)-.5,np.mod(z*5.6-.35,.68)-.34;a*=(1-.55*np.clip(1.3-np.hypot(hx,hz)/.022,0,1))[...,None];save('zoy_emb',a)
    n=1024;Y,X=np.mgrid[0:n,0:n].astype('f4');fa=lambda c:np.zeros((n,n,3),'f4')+np.array(c,'f4');sp=lambda s,a:(noise(n,s)*a)[...,None]
    # 골함석(녹과 이음): 가로 1.6m
    t=np.mod(X/n*20,1);a=fa((188,186,178))*(.72+.33*np.sin(t*np.pi))[...,None]+sp(2,3);q=np.clip(noise(n,34)*.6+noise(n,8)*.5-.95,0,1.4);a=a*(1-q*.6)[...,None]+np.array([128,78,48],'f4')*(q*.6)[...,None];s=np.clip(G(g.standard_normal(n),3,mode='wrap')/.22,0,3)[None]*np.clip(noise(n,60)*.4+.6,0,1);a-=(s*13)[...,None]*np.array([.5,.9,1.1]);save('zoy_tin',a)
    # 낡은 널판 벽(세로 널 9cm, 가로 1.1m)
    def plank(name,c,m,v,gap,seed,hor=False):
        g=np.random.default_rng(seed);i=np.floor(X/n*m).astype(int)%m;w=g.normal(0,1,m)[i];st=G(g.standard_normal((n,n)),(46,.9),mode='wrap');st/=st.std();s3=G(g.standard_normal((n,n)),(90,5),mode='wrap');s3/=s3.std();a=fa(c)*(1+w*.10+st*v+s3*.06)[...,None]+sp(.8,2);u=np.mod(X/n*m,1);a*=(1-.72*np.exp(-(np.minimum(u,1-u)/gap)**2))[...,None];k=noise(n,40);a*=(1-.05*np.clip(k,-.5,2))[...,None];a=a if not hor else a.transpose(1,0,2);save(name,a)
    plank('zoy_wdk',(92,62,43),12,.13,.035,5);plank('zoy_whn',(178,116,62),10,.055,.022,6);plank('zoy_sid',(200,195,183),10,.018,.03,7,True)
    # 모르타르 벽(크림빛, 3m): 금과 때
    a=fa((214,192,150))+sp(1.1,5)+sp(4,4)+sp(70,7);s=np.clip(G(g.standard_normal(n),4,mode='wrap')/.19,0,3)[None]*np.clip(noise(n,70)*.5+.5,0,1);a-=(s*19)[...,None]*np.array([.7,.95,1.2]);a*=(1-.3*np.exp(-(np.minimum(np.mod(Y/n*3,1),1-np.mod(Y/n*3,1))/.012)**2))[...,None];im3=Image.fromarray(np.clip(a,0,255).astype('u1'));d3=ImageDraw.Draw(im3)
    for q in range(6):
        p=[g.uniform(0,n),g.uniform(0,n)];b=g.uniform(0,6.28);L=[tuple(p)]
        for _ in range(16):b+=g.normal(0,.5);p=[p[0]+16*np.cos(b),p[1]+16*np.sin(b)];L.append(tuple(p))
        d3.line(L,fill=(136,114,84),width=2)
    im3.save(O+'zoy_mor.png')
    # 아케이드 지붕의 누런 반투명 판(가로 2m): 빛이 비치고 먼지와 낙엽 얼룩
    a=fa((214,176,96))+sp(40,10)+sp(6,5)+sp(1,3);t=np.mod(X/n*16,1);a*=(.88+.14*np.sin(t*np.pi))[...,None];q=np.clip(noise(n,14)-1.1,0,2);a-=(q*30)[...,None];save('zoy_pol',a)
    # 흰 작은 타일(부엌 벽과 외벽, 가로 1m)
    i=np.floor(X/n*10).astype(int);j=np.floor(Y/n*10).astype(int);a=fa((206,204,194))*(1+g.normal(0,.03,(10,10))[j,i])[...,None]+sp(2,2);u,v=np.mod(X/n*10,1),np.mod(Y/n*10,1);e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));a=a*(1-.45*np.clip((.05-e)/.03,0,1))[...,None];a-=np.clip(noise(n,50),0,2)[...,None]*np.array([9,13,20]);save('zoy_til',a)
if __name__=='__main__':
    w=sys.argv[1:] or ['atlas','tiles']
    if 'atlas' in w:signs();lanterns();cloth();papers();things();im.save(O+'z_yokocho_atlas.png')
    if 'tiles' in w:tiles()
