"""신주쿠도리 구역의 그림. 모두 새로 그린 것이고 사진을 잘라 쓰지 않음. 광고와 가게 이름은 지어낸 것."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D]
import numpy as np,importlib.util
from PIL import Image,ImageDraw,ImageFilter
from tex import O,bold,text,arrow,save,noise,nrm,G
from zdo_atlas import W,H,AO
def imp(n,p):
    a=sys.modules.pop('zg_atlas',None);sys.path.insert(0,os.path.dirname(p));s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);sys.path.pop(0);return m
grid=imp('wt',D+'/../westground/tex.py').grid
n=1024;WH=(250,250,250);K=(26,26,28)
yy,xx=np.mgrid[0:n,0:n]
def blk(name,base,var,cols,rows,joint=None,run=.5,jw=4,mott=2,seed=1):return grid(name,base,cols,rows,joint or tuple(int(c*.72) for c in base),jw,var,1024,run,mott,seed)
def misc():
    nrm('zdo_pave_n',-grid('zdo_pave',(172,171,168),6,12,(132,130,126),4,7,1024,.5,3,31),.7)               # 보도의 화강석 판(한 장 3.6m)
    a=np.zeros((n,n,3),'f4');r=np.random.default_rng(4);t=((xx+yy)//64+(xx-yy)//128)%5;C=np.array([(196,194,188),(120,118,116),(70,70,72),(196,194,188),(150,148,144)],'f4');a=C[t]+(noise(n,1.2)*4)[...,None];j=((xx%64)<2)|((yy%32)<2);a[j]*=.8;save('zdo_mos',a);nrm('zdo_mos_n',-G(j.astype('f4'),1),.6)   # 동쪽 모서리의 흑백 판
    blk('zdo_stone',(196,186,166),5,3,8,(160,150,132),.5,3,4,5)                                               # 옛 백화점의 돌벽
    blk('zdo_brick',(118,70,48),9,8,24,(92,66,52),.5,4,3,6);blk('zdo_wpan',(222,222,218),2.5,4,4,(178,178,174),0.,4,2,7);blk('zdo_blk',(52,53,57),3,4,3,(24,24,26),0.,5,2,8);blk('zdo_btile',(150,120,98),6,10,20,(120,96,80),0.,3,2,9);blk('zdo_lime',(206,200,188),4,3,6,(170,164,152),.5,3,3,10)
    # 어긋나게 짠 구릿빛 판
    a=np.zeros((n,n,3),'f4');u=(xx+yy)//64;v=(xx-yy)//64;q=((u+v)%2==0);w=np.random.default_rng(2).normal(0,1,(64,64));a[:]=np.array([92,78,66.]);a[q]=(120,100,82);a+=(w[u%64,v%64]*9)[...,None]+(noise(n,2)*3)[...,None];e=((xx+yy)%64<3)|((xx-yy)%64<3);a[e]*=.6;save('zdo_parq',a)
    # 둥근 구멍이 촘촘한 흰 판
    a=np.zeros((n,n,3),'f4')+226;s=64;ox=(yy//s%2)*s/2;d=np.hypot((xx+ox)%s-s/2,yy%s-s/2);a[d<15]=(40,40,42);save('zdo_perf',a+(noise(n,30)*2)[...,None])
    # 짙은 세로 골판, 나무판, 자주색 벽
    a=np.zeros((n,n,3),'f4')+np.array([58,57,58.]);a*=(.78+.32*np.abs(np.sin(xx/n*np.pi*24)))[...,None];save('zdo_rib',a+(noise(n,3)*1.5)[...,None])
    a=np.zeros((n,n,3),'f4')+np.array([172,136,94.]);w=np.random.default_rng(3).normal(0,1,16);a+=(w[yy//64]*9)[...,None]+(G(np.random.default_rng(1).standard_normal((n,n)),(1,40),mode='wrap')*60)[...,None];a[(yy%64)<3]*=.7;save('zdo_wood',a)
    # 배경 건물 앞면 셋(한 장이 창 6x6)
    r=np.random.default_rng(6)
    for nm,wall,win,nx,ny,ww,wh in(('zdo_f0',(196,196,192),(70,80,92),6,6,.70,.50),('zdo_f1',(150,122,104),(60,66,74),6,6,.50,.50),('zdo_f2',(120,140,156),(70,98,124),8,6,.92,.80),('zdo_f3',(214,212,206),(76,84,92),5,6,.96,.40)):
        a=np.zeros((n,n,3),'f4')+np.array(wall,'f4');u=xx/n*nx;v=yy/n*ny;q=(np.abs(u%1-.5)<ww/2)&(np.abs(v%1-.5)<wh/2);t=r.normal(0,10,(ny,nx))[v.astype(int),u.astype(int)];a[q]=(np.array(win,'f4')+t[...,None])[q];a[(np.abs(v%1-.5)>.47)]*=.86;save(nm,a+(noise(n,50)*2)[...,None])
S=['麺処 こだま','くすりの みどり屋','喫茶 やまびこ','カラオケ うたまる','靴のあしあと','書店 しおり','焼鳥 ともしび','甘味 はなふぶき','時計 ときわ堂','めがね 見晴らし','KOMOREBI','紳士服 つばめ屋','雑貨 くらしの実','HINATA','化粧品 つゆくさ','かばん 旅路','MINATO COFFEE','そば処 木立','宝石 ひとしずく','NOIRE','家電 ひかり堂','スタジオ 星空','ビストロ 麦','貸会議室 四季']
SC=[(190,60,30),(244,244,240),(24,96,90),(180,30,40),(30,60,140),(238,238,236),(60,40,36),(230,110,130),(30,32,40),(240,206,60),(66,62,56),(24,50,130),(122,30,42),(236,234,230),(226,196,204),(96,70,48),(36,34,34),(70,90,60),(216,224,226),(40,42,52),(196,28,40),(28,40,96),(238,226,200),(80,120,150)]
def goods(d,x,y,w,h,r,rows=4,pal=None):
    """선반에 놓인 물건: 작은 상자와 병"""
    d.rectangle([x,y,x+w,y+h],fill=(226,220,208));rh=h/rows
    for j in range(rows):
        y1=y+(j+1)*rh-6;q=x+4
        while q<x+w-14:
            ww=int(r.integers(9,26));hh=int(r.integers(int(rh*.4),int(rh*.86)));c=(pal or [(206,60,56),(236,190,60),(60,110,170),(90,150,96),(240,238,230),(40,44,60),(214,130,150),(150,100,60)])[r.integers(8 if not pal else len(pal))];c=tuple(int(v+r.integers(-12,12)) for v in c)
            for k in range(int(r.integers(1,4))):
                if q+ww<x+w-4:d.rectangle([q,y1-hh,q+ww-2,y1],fill=c);d.rectangle([q+2,y1-hh*.65,q+ww-4,y1-hh*.4],fill=(236,232,222));q+=ww
            q+=3
        d.rectangle([x,y1,x+w,y1+5],fill=(150,144,134))
def bubbles(d,x,y,w,h,c,r,m=10):
    for q in range(m):
        a=int(r.integers(w//14,w//5));cx=x+r.integers(a,w-a);cy=y+r.integers(int(h*.42),h-a//2);e=tuple(int(v) for v in np.clip(np.array(c)+r.integers(-80,70,3),0,255));d.ellipse([cx-a,max(y+int(h*.4),cy-a),cx+a,min(y+h,cy+a)],fill=e)
def atlas():
    im=Image.new('RGB',(W,H),(236,236,234));d=ImageDraw.Draw(im);B=lambda k:[round(q) for q in(AO[k][0]*W,AO[k][1]*H,(AO[k][2]-AO[k][0])*W,(AO[k][3]-AO[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    fg=lambda c:K if sum(c)>520 else WH
    def sign(k,c,t,f=None,s=64,sub=None):
        x,y,w,h=bg(k,c);f=f or fg(c);bold(d,(x+w//2,y+h*(.5 if not sub else .38)),t,s,f,'mm',2)
        if sub:text(d,(x+w//2,y+h*.78),sub,int(s*.42),f,'mm')
    for i in range(24):sign('s%d'%i,SC[i],S[i],None,44)
    VT=['時計とカメラ','カラオケ七階','めがね','整体 ひなた','くすり','居酒屋 三階','美容室 泉','貸画廊','靴','地下劇場','本と文具','英会話 四階','歯科 八階','焼肉 五階','眼科 六階','占い 二階']
    VC=[(24,70,150),(196,30,44),(240,240,238),(28,120,84),(240,214,60),(60,40,36),(214,196,204),(34,34,44),(190,60,40),(90,30,90),(238,236,230),(30,90,120),(240,240,240),(150,24,30),(60,120,170),(40,30,70)]
    for i in range(16):
        x,y,w,h=bg('v%d'%i,VC[i]);t=VT[i].replace(' ','');s=min(104,int((h-40)/len(t)));y0=y+(h-s*len(t))/2;[bold(d,(x+w//2,y0+s*(j+.5)),q if q!='ー' else '｜',int(s*.84),fg(VC[i]),'mm',2) for j,q in enumerate(t)]
    BT=[('はるのえき','やさしい色のまいにち',(236,214,222)),('SORAIRO','夜をあるく',(30,40,70)),('レモンの午後','ひだまり紅茶',(244,214,90)),('みずいろ旅行','週末は海へ',(24,120,130)),('KOHAKU','冬のかおり',(120,60,40)),('あさひ堂','秋の菓子',(226,206,186)),('ほしぞら電話','つながる夜',(230,96,40)),('冬の市','十二月 大通り',(30,96,70))]
    for i,(t,s,c) in enumerate(BT):
        x,y,w,h=bg('b%d'%i,c);bubbles(d,x,y,w,h,c,np.random.default_rng(i),12);bold(d,(x+w//2,y+h*.17),t,int(min(66,w*.92/len(t))),fg(c),'mm',3);text(d,(x+w//2,y+h*.32),s,30,fg(c),'mm')
    for i in range(12):
        c=[(210,60,70),(206,220,224),(24,28,40),(222,206,190),(90,140,120),(240,200,90),(60,80,140),(230,170,180),(240,240,236),(120,90,70),(40,110,120),(180,180,190)][i];x,y,w,h=bg('p%d'%i,c);bubbles(d,x,y,w,h,c,np.random.default_rng(i+40),7);t=['冬の市','みずいろ','夜の香り','秋の菓子','みどり','ひだまり','青い本','さくら','白い器','旅の靴','海の音','銀の音'][i];bold(d,(x+w//2,y+h*.15),t,40,fg(c),'mm',2)
    r=np.random.default_rng(12);PL=[None,[(240,238,230),(220,206,190),(200,180,190),(236,220,226),(180,200,196)],[(40,44,60),(70,70,76),(120,100,80),(200,196,188),(30,30,34)],None,[(120,70,40),(200,150,90),(240,226,200),(90,50,36)],None,[(206,60,56),(240,238,230),(30,40,90)],None]
    for i in range(8):x,y,w,h=B('g%d'%i);goods(d,x-2,y-2,w+4,h+4,r,(4,3,3,5,4,4,3,5)[i],PL[i])
    for i in range(6):                                                         # 불 켜진 위층 창 안: 천장 등, 옷걸이, 사람 없는 식탁
        x,y,w,h=bg('w%d'%i,[(222,206,176),(206,210,212),(196,170,132),(230,224,208),(186,192,196),(214,190,150)][i]);d.rectangle([x,y,x+w,y+h*.18],fill=(246,240,226))
        for q in range(3):d.rectangle([x+w*(.1+.3*q),y+h*.05,x+w*(.3+.3*q),y+h*.10],fill=(255,253,246))
        for q in range(7):a=int(r.integers(12,40));b=x+int(r.integers(4,w-a-4));t=int(r.integers(int(h*.2),int(h*.5)));c=tuple(int(v) for v in r.integers(50,200,3));d.rectangle([b,y+h-t,b+a,y+h],fill=c)
    for k,t in(('A2','A2'),('A4','A4'),('B5','B5'),('B6','B6'),('B7','B7')):
        x,y,w,h=bg('x'+k,(248,214,40));bold(d,(x+16,y+h/2),t,52,K,'lm',2);text(d,(x+112,y+h*.34),'出口',26,K);text(d,(x+112,y+h*.72),'Exit',20,K);arrow(d,x+w-40,y+h//2,22,270 if 0 else 90,K)
    x,y,w,h=bg('metro',(24,132,176));bold(d,(x+w//2,y+h*.28),'地下鉄',74,WH,'mm',2);d.rectangle([x,y+h*.52,x+w,y+h+2],fill=(248,248,246));bold(d,(x+w//2,y+h*.68),'新宿三丁目駅',42,K,'mm',1);text(d,(x+w//2,y+h*.87),'Shinjuku-sanchome Sta.',22,K,'mm')
    for i,(a,b) in enumerate((('新宿通り','Shinjuku-dori'),('明治通り','Meiji-dori'))):x,y,w,h=bg('street%d'%i,(24,60,130));d.rectangle([x+4,y+4,x+w-4,y+h-4],outline=WH,width=3);bold(d,(x+w//2,y+h*.38),a,52,WH,'mm',2);text(d,(x+w//2,y+h*.79),b,26,WH,'mm')
    x,y,w,h=bg('noent',(200,30,40));d.rectangle([x+w*.18,y+h*.40,x+w*.82,y+h*.60],fill=WH);sign('park',(30,80,180),'P',WH,120);x,y,w,h=bg('bus',(240,244,246));d.ellipse([x+4,y+4,x+w-4,y+h-4],outline=(24,110,80),width=12);bold(d,(x+w//2,y+h//2),'バス',46,(24,110,80),'mm',2)
    x,y,w,h=bg('cargo',(96,96,96));[bold(d,(x+w//2,y+h*(.3+.42*i)),t,104,(226,226,222),'mm',3) for i,t in enumerate('貨物')]
    for i,(c,t) in enumerate((((180,36,50),'冬の市'),((36,110,80),'大通り'),((40,60,120),'星の夜'))):x,y,w,h=bg('flag%d'%i,c);[bold(d,(x+w//2,y+46+i_*60),q,48,WH,'mm',2) for i_,q in enumerate(t)];d.ellipse([x+w*.3,y+h-56,x+w*.7,y+h-56+w*.4],fill=(246,224,150))
    x,y,w,h=bg('clock',(176,142,98));d.ellipse([x+10,y+10,x+w-10,y+h-10],fill=(246,244,236),outline=(40,40,40),width=6)
    for i in range(12):a=i*np.pi/6;d.line([x+w/2+np.sin(a)*92,y+h/2-np.cos(a)*92,x+w/2+np.sin(a)*108,y+h/2-np.cos(a)*108],fill=K,width=6)
    d.line([x+w/2,y+h/2,x+w/2+44,y+h/2-38],fill=K,width=9);d.line([x+w/2,y+h/2,x+w/2-10,y+h/2-88],fill=K,width=6)
    sign('koban',(238,238,234),'交 番',K,48);sign('book',(236,238,240),'本のしおり堂書店',(26,70,150),64);sign('book2',(120,108,84),'BOOKS SHIORIDO',(40,40,60),58);sign('drug',(206,36,44),'薬',WH,230)
    x,y,w,h=bg('map',(236,232,220));q=np.random.default_rng(4)
    for i in range(26):a,b=x+q.integers(0,w-60),y+q.integers(30,h-50);d.rectangle([a,b,a+q.integers(20,60),b+q.integers(16,46)],fill=[(206,196,180),(186,206,186),(200,200,214)][i%3],outline=(150,146,140))
    text(d,(x+10,y+16),'周辺案内図',24,K);x,y,w,h=bg('mv',(236,240,244));c=(120,170,196);bubbles(d,x,y,w,h,c,np.random.default_rng(77),16);bold(d,(x+w//2,y+110),'KAZE',88,(40,70,110),'mm',3);text(d,(x+w//2,y+210),'風をまとう',44,(40,70,110),'mm');im.save(O+'z_shindori_atlas.png')
if __name__=='__main__':misc();atlas()
