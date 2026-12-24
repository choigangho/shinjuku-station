"""굴다리 구역(N6)의 벽화, 간판, 표지 그림(zn6_atlas.png). 모두 새로 그린 것이고 사진을 잘라 쓰거나 베끼지 않음. 가게 이름과 광고는 지어낸 것(길과 땅 이름만 실제). 글꼴은 zna_tex.py와 같음"""
import os,sys;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D]
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G
from zn6_atlas import *
FD=os.environ.get('FONTS','/tmp/w/fonts')+'/';FN=dict(d='DelaGothicOne-Regular',k='KaiseiDecol-Bold',p='PottaOne-Regular',r='ReggaeOne-Regular',o='RocknRollOne-Regular',b='YujiBoku-Regular',z='ZenKakuGothicNew-Black',n='ZenKakuGothicNew-Bold',u='MPLUSRounded1c-Black',a='ZenAntique-Regular',e='BebasNeue-Regular',f='PlayfairDisplaySC-Bold')
OUT=D+'/../../../game/tex/';ft=lambda f,s:ImageFont.truetype(FD+FN[f]+'.ttf',int(s));WH=(244,243,238);K=(28,27,28);GR=(20,104,66);im=Image.new('RGB',(AW,AH),(118,116,112));d=ImageDraw.Draw(im)
def tx(x,y,t,s,c,f='z',an='mm',w=0,sc=None):d.text((x,y),t,font=ft(f,s),fill=c,anchor=an,stroke_width=w,stroke_fill=sc or c)
def fit(t,f,w,h):
    s=h
    while s>8 and ft(f,s).getlength(t)>w:s-=2
    return s
def cell(k,c):x,y,w,h=P6[k];d.rectangle([x-4,y-4,x+w+3,y+h+3],fill=c);return x,y,w,h
def canv(k,c,s=2):x,y,w,h=P6[k];i=Image.new('RGB',(w*s,h*s),c);return i,ImageDraw.Draw(i),w*s,h*s
def back(k,i,tone=.06,edge=6,seed=0):
    x,y,w,h=P6[k];p=np.asarray(i.resize((w,h),1)).astype('f4');g=np.random.default_rng(seed+w);q=G(g.standard_normal((h,w)),h*.10);q/=q.std()+1e-6;s=np.clip(G(g.standard_normal((1,w)),(0,3))/.3,0,3)*np.linspace(1,.2,h)[:,None];p=p*(1+q*tone*.5)[...,None]+G(g.standard_normal((h,w)),.7)[...,None]*3-s[...,None]*8*(tone>.03);e=np.minimum(np.arange(h),np.arange(h)[::-1])[:,None];p-=np.exp(-e/6.)[...,None]*edge;o=Image.fromarray(p.clip(0,255).astype('u1'));im.paste(o.resize((w+8,h+8)),(x-4,y-4));im.paste(o,(x,y))
def vert(d,x,y,h,t,s,c,f):
    st=min(s*1.06,h/len(t));o=(h-st*len(t))/2
    for i,q in enumerate(t):d.text((x,y+o+st*(i+.5)),q if q not in 'ー〜' else '|',font=ft(f,min(s,st*.97)),fill=c,anchor='mm')
def pine(d,x,y,s,c,tr=(110,74,44)):
    d.rectangle([x-s*.05,y-s*.30,x+s*.05,y],fill=tr)
    for i in range(3):r=s*(.42-.10*i);b=y-s*(.22+.22*i);d.ellipse([x-r,b-s*.22,x+r,b],fill=c)
def fig(d,x,y,s,c,g):
    """걷거나 춤추는 작은 사람 그림: 고깔 쓴 몸과 소매"""
    a=g.uniform(-.4,.4);sk=(236,196,160);d.polygon([(x-s*.20,y),(x+s*.20,y),(x+s*.10,y-s*.62),(x-s*.10,y-s*.62)],fill=c);d.polygon([(x,y-s*.55),(x+s*.42,y-s*(.60+a)),(x+s*.34,y-s*(.38+a))],fill=c);d.polygon([(x,y-s*.55),(x-s*.42,y-s*(.50-a)),(x-s*.32,y-s*(.30-a))],fill=c);d.ellipse([x-s*.12,y-s*.86,x+s*.12,y-s*.60],fill=sk);d.pieslice([x-s*.20,y-s*1.02,x+s*.20,y-s*.62],180,360,fill=[(60,40,34),(210,170,90),(40,40,60)][int(g.integers(3))]);[d.rectangle([x+q*s-s*.03,y,x+q*s+s*.03,y+s*.16],fill=sk) for q in(-.08,.08)]
def tunnel(k,seed,main,frame,hills,tree):
    """보행 굴의 긴 벽화: 굽이치는 길 위의 행렬, 구름, 소나무, 단풍, 금빛 언덕"""
    i,dd,w,h=canv(k,(240,230,204));g=np.random.default_rng(seed);X=np.linspace(0,w,900);ph=lambda n:2*np.pi*n*X/w;hill=lambda a,b,n,p:a+b*np.sin(ph(n)+p)+b*.5*np.sin(ph(n*2+1)+p*2)
    for a,b,n,p,c in((.70,.12,3,g.uniform(0,6),hills[0]),(.84,.08,5,g.uniform(0,6),hills[1])):
        y=h*hill(a,b,n,p);dd.polygon([(0,h),*zip(X,y),(w,h)],fill=c);dd.line(list(zip(X,y+h*.05)),fill=tuple(min(255,int(q*1.12)) for q in c),width=int(h*.02))
    for _ in range(26):x,y=g.uniform(0,w),g.uniform(.04,.5)*h;s=g.uniform(.05,.12)*h;[dd.rounded_rectangle([x-s*(3-q)+q*s*.7,y+q*s*.8,x+s*(3-q)+q*s*.7,y+q*s*.8+s*.6],s*.3,fill=(252,248,232)) for q in range(3)]
    y=h*hill(.50,.12,4,seed);P=[(0,0)]*0;wd=h*.115;dd.polygon([*zip(X,y-wd),*zip(X[::-1],(y+wd*1.0)[::-1])],fill=main);dd.line(list(zip(X,y-wd)),fill=frame,width=6);dd.line(list(zip(X,y+wd)),fill=frame,width=6)
    f=lambda x:np.interp(x,X,y)
    x=60
    while x<w-60:
        e=g.random()
        if e<.55:fig(dd,x,f(x)+h*.02,h*g.uniform(.20,.27),[(200,50,44),(48,70,150),(230,170,50),(240,236,224),(60,130,90),(150,70,130)][int(g.integers(6))],g);x+=g.uniform(60,190)
        else:x+=g.uniform(60,260)
    for _ in range(46):
        x=g.uniform(40,w-40);yy=f(x)+(h*g.uniform(.20,.40) if g.random()<.6 else -h*g.uniform(.16,.30));c=tree[int(g.integers(len(tree)))]
        if .10*h<yy<h*.98:pine(dd,x,yy,h*g.uniform(.14,.24),c)
    for _ in range(5):
        x=g.uniform(200,w-200);t=['冬の路','峠の茶屋','月見坂','松の並木','渡し舟','灯籠市'][int(g.integers(6))];dd.rounded_rectangle([x-34,h*.12,x+34,h*.72],16,fill=(250,240,206),outline=(140,96,50),width=6);vert(dd,x,h*.15,h*.54,t,50,K,'a')
    dd.rectangle([0,0,w,14],fill=frame);dd.rectangle([0,h-14,w,h],fill=frame);back(k,i,.05,10,seed)
def murals():
    """보도 안벽의 벽화 여덟 장: 아이들이 그린 듯한 굵은 선의 풍경"""
    sk=[(150,206,226),(250,214,140),(196,226,196),(60,70,120),(244,190,176),(130,190,214),(238,226,190),(170,200,230)]
    for k in range(8):
        i,dd,w,h=canv(f'mu{k}',sk[k]);g=np.random.default_rng(40+k);bl=lambda P,c,o=(40,44,52),wd=8:(dd.polygon(P,fill=c),dd.line([*P,P[0]],fill=o,width=wd,joint='curve'));X=np.linspace(0,w,60)
        if k==0:                                                          # 바다와 배, 물고기
            for j in range(4):y=h*(.52+.13*j)+18*np.sin(X/w*20+j);dd.polygon([(0,h),*zip(X,y),(w,h)],fill=[(70,150,200),(50,126,184),(36,104,164),(26,84,140)][j])
            for x,s,c in((.22,1.,(226,70,60)),(.60,.7,(246,200,70)),(.84,.5,(240,240,236))):bl([(x*w-160*s,h*.50),(x*w+160*s,h*.50),(x*w+110*s,h*.50+80*s),(x*w-110*s,h*.50+80*s)],c);bl([(x*w-10,h*.48),(x*w-10,h*.48-240*s),(x*w+130*s,h*.48-40*s)],(250,248,240))
            for _ in range(16):x,y,s=g.uniform(60,w-60),g.uniform(.66,.95)*h,g.uniform(24,54);c=[(250,150,60),(240,220,90),(230,100,110),(130,220,200)][int(g.integers(4))];dd.ellipse([x-s,y-s*.5,x+s,y+s*.5],fill=c,outline=(30,50,80),width=5);dd.polygon([(x+s*.8,y),(x+s*1.6,y-s*.5),(x+s*1.6,y+s*.5)],fill=c);dd.ellipse([x-s*.6,y-8,x-s*.6+12,y+4],fill=K)
        elif k in(1,5):                                                   # 언덕 마을과 기차
            for j,c in enumerate(((120,180,110),(90,156,90),(150,196,110))):y=h*(.55+.14*j)+40*np.sin(X/w*8+j*2+k);dd.polygon([(0,h),*zip(X,y),(w,h)],fill=c)
            dd.ellipse([w*.80,h*.08,w*.80+130,h*.08+130],fill=(240,96,60) if k==1 else (250,236,150))
            for j in range(12):x=g.uniform(.03,.95)*w;y=h*g.uniform(.56,.70);s=g.uniform(50,86);c=[(236,120,90),(250,220,150),(160,190,220),(240,170,180)][j%4];bl([(x-s*.5,y),(x+s*.5,y),(x+s*.5,y-s*.7),(x-s*.5,y-s*.7)],c,wd=6);bl([(x-s*.65,y-s*.7),(x+s*.65,y-s*.7),(x,y-s*1.25)],(150,60,50),wd=6);dd.rectangle([x-s*.14,y-s*.5,x+s*.14,y-s*.22],fill=(60,70,100))
            for j in range(5):x=w*(.10+.145*j);bl([(x,h*.90),(x+w*.13,h*.90),(x+w*.13,h*.74),(x,h*.74)],(220,60,56) if j else (40,80,150),wd=8);[dd.rectangle([x+w*.013+q*w*.03,h*.77,x+w*.034+q*w*.03,h*.83],fill=(250,246,220)) for q in range(4)];[dd.ellipse([x+w*q-20,h*.88,x+w*q+20,h*.88+40],fill=K) for q in(.03,.10)]
        elif k in(2,6):                                                   # 숲의 짐승들
            for j in range(24):x=g.uniform(0,w);y=h*g.uniform(.45,.95);pine(dd,x,y,g.uniform(150,260),[(60,130,80),(120,170,70),(230,150,60),(200,80,60)][j%4 if k==6 else j%2])
            for j in range(5):x,y,s=w*(.12+.19*j),h*g.uniform(.74,.88),g.uniform(80,120);c=[(240,236,226),(176,120,76),(90,96,110),(246,190,110),(230,150,150)][j];dd.ellipse([x-s,y-s*.6,x+s,y+s*.55],fill=c,outline=K,width=8);dd.ellipse([x+s*.5,y-s*1.1,x+s*1.35,y-s*.3],fill=c,outline=K,width=8);[dd.ellipse([x+s*q,y-s*1.5,x+s*q+s*.22,y-s*.9],fill=c,outline=K,width=6) for q in(.62,.98)];[dd.ellipse([x+s*q,y-s*.8,x+s*q+12,y-s*.8+12],fill=K) for q in(.82,1.08)]
        elif k==3:                                                        # 밤의 도시
            for j in range(30):x=w*j/30+g.uniform(-10,10);t=g.uniform(.28,.72);c=[(90,100,160),(120,90,150),(60,110,150),(170,100,120)][j%4];dd.rectangle([x,h*t,x+w/26,h],fill=c,outline=(30,34,60),width=5);[dd.rectangle([x+14+q*26,h*t+18+r*34,x+28+q*26,h*t+36+r*34],fill=(250,224,120)) for q in range(2) for r in range(int((h-h*t)/40)) if g.random()<.6]
            [dd.ellipse([x-4,y-4,x+4,y+4],fill=(255,250,210)) for x,y in zip(g.uniform(0,w,70),g.uniform(0,h*.35,70))];dd.ellipse([w*.1,h*.08,w*.1+110,h*.08+110],fill=(250,236,160))
        elif k==4:                                                        # 꽃과 나비
            for j in range(34):
                x,y,s=g.uniform(20,w-20),g.uniform(.25,.95)*h,g.uniform(34,72);dd.line([(x,y),(x+10,h)],fill=(70,140,80),width=9);c=[(230,70,90),(250,250,240),(246,190,60),(150,100,190)][j%4]
                for a in np.arange(0,6.28,1.047):dd.ellipse([x+np.cos(a)*s*.55-s*.4,y+np.sin(a)*s*.55-s*.4,x+np.cos(a)*s*.55+s*.4,y+np.sin(a)*s*.55+s*.4],fill=c)
                dd.ellipse([x-s*.3,y-s*.3,x+s*.3,y+s*.3],fill=(250,220,90))
        else:                                                             # 연과 비눗방울, 아이들
            y=h*.80+20*np.sin(X/w*9);dd.polygon([(0,h),*zip(X,y),(w,h)],fill=(140,190,110));[fig(dd,w*(.08+.12*j),h*.88,g.uniform(130,170),[(220,70,60),(250,200,70),(70,120,190),(90,170,110)][j%4],g) for j in range(8)]
            for j in range(9):x,yy,s=g.uniform(60,w-60),g.uniform(.10,.45)*h,g.uniform(40,70);c=[(230,80,70),(250,210,80),(80,140,200),(240,240,235)][j%4];bl([(x,yy-s),(x+s*.8,yy),(x,yy+s*1.2),(x-s*.8,yy)],c,wd=6);dd.line([(x,yy+s*1.2),(x+40,yy+s*2),(x-10,yy+s*2.8),(x+30,h*.70)],fill=(90,90,90),width=3)
        dd.rectangle([0,0,w-1,h-1],outline=(236,232,220),width=16);t=['海の日','汽車の丘','森のなかま','夜の町','花の道','朝の汽車','秋の森','凧あげ'][k];dd.rounded_rectangle([w-330,h-90,w-26,h-24],12,fill=(248,246,236));dd.text((w-178,h-57),t,font=ft('u',42),fill=K,anchor='mm');back(f'mu{k}',i,.08,8,k)
    i,dd,w,h=canv('mw',(214,208,192));g=np.random.default_rng(8)            # 둑 모퉁이 흰 벽의 바랜 먹그림
    for j in range(60):x,y=g.uniform(0,w),g.uniform(.2,.9)*h;s=g.uniform(20,90);c=[(80,84,92),(120,130,130),(160,90,80),(110,140,150)][j%4];dd.arc([x-s,y-s,x+s,y+s],g.uniform(0,300),g.uniform(300,560),fill=c,width=int(g.uniform(5,16)))
    for j in range(9):fig(dd,w*(.05+.11*j),h*.86,g.uniform(190,300),[(70,76,86),(130,70,64),(90,120,130)][j%3],g)
    back('mw',i,.16,10,3)
def line(k,t,c,f,fn,sub=None,wf=.86,hf=.7):
    x,y,W,H=cell(k,c);s=fit(t,fn,W*wf,H*(hf if not sub else hf*.78));tx(x+W/2,y+H*(.47 if not sub else .40),t,s,f,fn)
    if sub:tx(x+W/2,y+H*.83,sub,fit(sub,'n',W*.8,H*.17),f,'n')
    return x,y,W,H
def signs():
    line('sora','くもいで山荘  OUTDOOR FIELD',(28,40,34),WH,'z',wf=.8);line('kutsu','そよかぜ靴店',(214,60,40),WH,'u');line('hako','ブランド買取  たから箱舟',(24,44,110),(250,240,190),'z',wf=.84);line('tabi','いとまき旅社',(16,84,170),WH,'u',sub='国内・海外 ご予約はこちら');line('cafe','喫茶 ひるあんどん',(52,34,26),(234,210,160),'a');line('clinic','皮フ科 ひだまり台',WH,(20,120,120),'z');line('bar','BAR 停泊灯',(16,18,24),(220,190,120),'f' if 0 else 'a');line('ramen','麺や 角笛',(190,30,30),(255,236,150),'d')
    for k,t,c,f in(('hakov','宝石 時計 たから箱舟',(16,110,90),WH),('tabiv','いとまき旅社',(16,84,170),WH)):x,y,w,h=cell(k,c);vert(d,x+w/2,y+20,h-40,t.replace(' ','　'),w*.70,f,'z')
    for i,(a,b,c) in enumerate((('新宿駅西口','Shinjuku Sta. West','↖'),('青梅街道  中野','Ome-kaido  Nakano','↑'),('新宿通り  四谷','Shinjuku-dori  Yotsuya','↗'),('靖国通り  市ヶ谷','Yasukuni-dori  Ichigaya','↑'))):
        x,y,w,h=cell(f'rd{i}',(22,74,168));d.rounded_rectangle([x+8,y+8,x+w-9,y+h-9],18,outline=WH,width=6);ax=x+80;d.line([(ax,y+h-50),(ax,y+90)],fill=WH,width=26);d.polygon([(ax-46,y+104),(ax+46,y+104),(ax,y+36)],fill=WH);tx(x+w*.60,y+h*.40,a,fit(a,'z',w*.68,84),WH);tx(x+w*.60,y+h*.74,b,fit(b,'n',w*.66,44),WH,'n')
    x,y,w,h=cell('hl',(150,152,154));d.ellipse([x+2,y+2,x+w-3,y+h-3],fill=(200,20,30));d.ellipse([x+32,y+32,x+w-33,y+h-33],fill=WH);tx(x+w/2,y+h*.50,'3.3m',74,(22,60,150),'z');d.polygon([(x+w/2-20,y+44),(x+w/2+20,y+44),(x+w/2,y+68)],fill=K);d.polygon([(x+w/2-20,y+h-45),(x+w/2+20,y+h-45),(x+w/2,y+h-69)],fill=K)
    x,y,w,h=cell('p150',(24,92,190));tx(x+w/2,y+h*.33,'P',280,WH);tx(x+w/2,y+h*.68,'駐車場',74,WH);tx(x+w/2,y+h*.86,'この先 150m',46,WH,'n')
    for k,t,c,f in(('yel0','自転車等放置禁止区域',(246,214,40),K),('yel1','路上喫煙禁止',(246,214,40),(190,24,30))):x,y,w,h=cell(k,c);vert(d,x+w/2,y+16,h-32,t,w*.74,f,'z')
    x,y,w,h=cell('sub',(20,50,110));tx(x+w/2,y+h*.30,'地下街入口',86,WH);tx(x+w/2,y+h*.62,'Underground Mall',46,WH,'n');tx(x+w/2,y+h*.85,'営業 10:00 – 20:00',38,(250,220,120),'n');x,y,w,h=cell('sub4',(20,50,110));d.rectangle([x+20,y+24,x+170,y+h-25],fill=(236,110,40));tx(x+95,y+h*.5,'4',130,WH);tx(x+w*.64,y+h*.5,'地下街入口',76,WH)
    x,y,w,h=cell('subm',WH);tx(x+w/2,y+40,'地下街 案内図',38,K);g=np.random.default_rng(3);d.rectangle([x+24,y+80,x+w-25,y+h-60],outline=(120,120,120),width=3);[d.rectangle([x+30+i*48,y+90+j*62,x+70+i*48,y+140+j*62],fill=[(250,200,120),(170,210,240),(200,230,170),(240,180,190)][int(g.integers(4))]) for i in range(5) for j in range(5)];d.ellipse([x+130,y+210,x+156,y+236],fill=(220,30,30));tx(x+w/2,y+h-28,'現在地 ●',30,(200,30,30),'n')
    x,y,w,h=cell('bus',(60,132,84));d.rectangle([x,y+h*.60,x+w,y+h],fill=(236,232,214));d.rectangle([x,y+h*.52,x+w,y+h*.60],fill=(240,176,60));tx(x+w*.25,y+h*.80,'西口循環バス',54,(40,90,60),'u');x,y,w,h=cell('busl',(14,14,16));tx(x+w*.64,y+h*.36,'新宿駅西口',38,(255,170,60),'z');tx(x+w*.64,y+h*.76,'西口循環',30,(255,170,60),'n');tx(x+w*.15,y+h*.5,'21',62,(255,170,60),'z')
    x,y,w,h=cell('trd',WH);tx(x+w/2,y+h*.36,'架道橋 注意',62,(190,24,30));tx(x+w/2,y+h*.76,'桁下制限高 3.3m',44,K,'n')
    x,y,w,h=cell('blu',(22,74,168));d.ellipse([x+40,y+30,x+w-41,y+190],outline=WH,width=8);tx(x+w/2,y+110,'歩',90,WH);tx(x+w/2,y+250,'歩行者',62,WH);tx(x+w/2,y+320,'専用通路',50,WH);tx(x+w/2,y+410,'自転車は\n押して通行',36,WH,'n')
    x,y,w,h=cell('cam',(246,206,40));tx(x+w/2,y+h*.36,'防犯カメラ',38,K);tx(x+w/2,y+h*.72,'作動中',46,(190,24,30));x,y,w,h=cell('dmg',WH);tx(x+w/2,y+56,'落書き禁止',52,(190,24,30));tx(x+w/2,y+130,'管理者',34,K,'n');tx(x+w/2,y+176,'見つけた方はご連絡を',24,K,'n')
def screens():
    """큰 화면과 옥상 광고판"""
    i,dd,w,h=canv('scr',(20,24,46),1);yy=np.linspace(0,1,h)[:,None,None];p=np.array([18,28,70])*(1-yy)+np.array([240,130,90])*yy**2;i=Image.fromarray(np.broadcast_to(p,(h,w,3)).astype('u1').copy());dd=ImageDraw.Draw(i);X=np.linspace(0,w,140);[dd.polygon([(0,h),*zip(X,h*(.55+.12*j)+h*.10*np.sin(X/w*(5+j*3)+j*2)+h*.03*np.sin(X/w*31+j)),(w,h)],fill=c) for j,c in enumerate(((74,60,110),(46,42,86),(24,26,56)))];dd.ellipse([w*.66,h*.16,w*.66+150,h*.16+150],fill=(255,240,200));dd.text((w*.05,h*.20),'山が、よんでいる。',font=ft('z',118),fill=WH);dd.text((w*.055,h*.44),'くもいで山荘 冬のそなえ市',font=ft('n',58),fill=(255,226,160));back('scr',i,.0,0)
    i,dd,w,h=canv('scr2',(12,14,20),1);g=np.random.default_rng(5);[dd.ellipse([a-r,b-r,a+r,b+r],fill=tuple(int(v) for v in g.integers(40,255,3))) for a,b,r in zip(g.uniform(0,w,40),g.uniform(0,h,40),g.uniform(20,110,40))];i=i.filter(ImageFilter.GaussianBlur(26));dd=ImageDraw.Draw(i);dd.text((w/2,h*.42),'ひかりの音楽祭',font=ft('u',116),fill=WH,anchor='mm');dd.text((w/2,h*.64),'12.20 – 12.30',font=ft('e',96),fill=(255,236,150),anchor='mm');back('scr2',i,.0,0)
    for k,c,t,s,f in(('bbA',(16,120,170),'海まで、あと少し。','みなと電鉄の旅',WH),('bbB',(236,228,210),'眠りは、薬箱より枕。','寝具の ゆめうつつ堂',(60,40,60)),('bbC',(200,30,50),'借りる前に、深呼吸。','暮らしの相談 なぎさ番地',WH)):
        i,dd,w,h=canv(k,c,1);g=np.random.default_rng(len(t)+w);[dd.ellipse([a-r,b-r,a+r,b+r],fill=tuple(int(v*.86+255*.14) for v in c)) for a,b,r in zip(g.uniform(0,w,9),g.uniform(0,h,9),g.uniform(30,130,9))];dd.text((w/2,h*.42),t,font=ft('z',fit(t,'z',w*.88,104)),fill=f,anchor='mm');dd.text((w/2,h*.70),s,font=ft('n',54),fill=f,anchor='mm');back(k,i,.03,3)
    for i_ in range(8):
        k=f'w{i_}';c=[(30,90,170),(236,236,232),(230,60,60),(246,200,50),(20,130,110),(240,240,236),(40,44,60),(250,246,236)][i_];t=['そろばん塾 玉手','整体 ほどき屋','英会話 雨やどり英語','行政書士 相馬台','歯科 朝つゆ台','占い 月しるべ','貸会議室 四畳','ピアノ 黒鍵通り'][i_];f=WH if sum(c)<460 else [K,(200,40,50),(20,90,150)][i_%3];x,y,w,h=cell(k,c);s=fit(t.replace(' ','\n').split('\n')[-1],'z',w*.8,110);a=t.split(' ');tx(x+w/2,y+h*(.30 if len(a)>1 else .45),a[0],fit(a[0],'n',w*.8,66),f,'n');tx(x+w/2,y+h*.62,a[1],s,f) if len(a)>1 else None;tx(x+w/2,y+h*.90,'%dF'%(i_%5+3),36,f,'n')
def bits():
    g=np.random.default_rng(12)
    for k,c in(('box0',(96,108,100)),('box1',(150,152,146)),('box2',(120,112,96))):
        x,y,w,h=cell(k,c);d.rectangle([x+14,y+14,x+w-15,y+h-15],outline=tuple(int(v*.7) for v in c),width=4);d.line([(x+w/2,y+14),(x+w/2,y+h-14)],fill=tuple(int(v*.5) for v in c),width=5);d.rectangle([x+w/2+16,y+h*.45,x+w/2+30,y+h*.58],fill=(40,40,40));[d.line([(x+40,y+40+j*12),(x+130,y+40+j*12)],fill=tuple(int(v*.45) for v in c),width=5) for j in range(6)];d.rectangle([x+w*.62,y+50,x+w*.88,y+110],fill=(246,206,40));tx(x+w*.75,y+80,'高電圧',26,K);[d.rectangle([a,b,a+s,b+s*.7],fill=q) for a,b,s,q in zip(g.uniform(x+20,x+w-70,6),g.uniform(y+130,y+h-60,6),g.uniform(16,46,6),[(230,226,216),(40,60,110),(180,40,40),(236,200,60),(210,210,206),(60,110,80)])]
    x,y,w,h=cell('door0',(196,190,170));d.rectangle([x+12,y+12,x+w-13,y+h-3],fill=(210,204,184),outline=(120,114,98),width=5);d.ellipse([x+w-66,y+h*.52,x+w-40,y+h*.52+26],fill=(110,106,96));d.rectangle([x+60,y+70,x+w-61,y+130],fill=WH);tx(x+w/2,y+100,'電気室',40,K,'n')
    x,y,w,h=cell('meter',(214,208,190));d.rectangle([x+8,y+8,x+w-9,y+h-9],outline=(130,124,108),width=4);d.rectangle([x+w-40,y+h*.44,x+w-24,y+h*.60],fill=(90,86,78));tx(x+w/2,y+60,'消火栓' if 0 else '分電盤',34,(90,86,78),'n')
    x,y,w,h=cell('dirt',(40,38,36));x,y,w,h=cell('cans',(150,150,148))
for k,s,m,f,hl,t in(('tn0',1,(24,126,84),(16,96,66),((196,220,150),(226,180,60)),[(60,140,90),(220,120,110),(190,60,50)]),('tn1',2,(24,126,84),(16,96,66),((200,222,160),(236,190,70)),[(60,140,90),(230,150,140),(200,70,60)]),('ts0',3,(168,58,48),(140,40,38),((236,200,170),(230,186,80)),[(70,110,150),(60,130,90),(210,90,70)]),('ts1',4,(168,58,48),(140,40,38),((240,206,176),(220,170,70)),[(70,110,150),(60,130,90),(220,100,90)])):tunnel(k,s,m,f,hl,t)
murals();signs();screens();bits();im.save(OUT+'zn6_atlas.png');im.resize((1400,1750),1).save('/tmp/w/n6/atl.jpg',quality=88)
