"""환승 통로의 안내판과 포스터 그림. 전부 코드로 그린다. 사진을 잘라 쓰지 않는다. 광고는 모두 지어낸 것이고, 노선 이름만 실제 이름이다."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import bold,text,arrow,save,noise,G,FONT,O
W,H=2048,2048
K=(28,28,30);PK=(214,24,104);LG=(120,176,40);Y=(250,192,20);WH=(250,250,248)
PX=dict(sl=(10,10,600,1000),kp=(620,10,1410,250),kn=(620,280,1410,250),st=(620,550,1410,180),fl=(620,750,600,260),fr=(1240,750,600,260),n25=(1860,750,170,80),n26=(1860,840,170,80),ex=(1860,930,170,80),p0=(10,1030,480,680),p1=(500,1030,480,680),p2=(990,1030,480,680),w0=(10,1730,1000,300),w1=(1030,1730,1000,300),nt=(1480,1030,270,380),up=(1480,1430,270,70),dr=(1770,1030,260,520))
AZ={k:((x+1)/W,(y+1)/H,(x+w-1)/W,(y+h-1)/H) for k,(x,y,w,h) in PX.items()}
def atlas():
    im=Image.new('RGB',(W,H),(238,238,234));d=ImageDraw.Draw(im);r=np.random.default_rng(31)
    def bg(k,c):x,y,w,h=PX[k];d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    def num(x,y,q,t,c):d.rounded_rectangle([x,y,x+q,y+q],q//6,fill=K);bold(d,(x+q/2,y+q*.53),t,int(q*.74),WH,'mm',2);d.rounded_rectangle([x+q*1.25,y+q*.14,x+q*1.25+q*.72,y+q*.86],8,fill=c)
    x,y,w,h=bg('sl',WH);bold(d,(x+w/2,y+70),'京王新線 新宿駅',64,K,'mm',2);text(d,(x+w/2,y+136),'Keio New Line Shinjuku Station',32,K,'mm');arrow(d,x+150,y+240,58,-90,K);bold(d,(x+250,y+240),'約30m',84,K,'lm',2)
    for i,(t,c,a,b) in enumerate((('4',PK,'京王新線','Keio New Line'),('5',LG,'都営新宿線','Shinjuku Line'))):yy=y+350+i*230;num(x+34,yy,150,t,c);bold(d,(x+350,yy+52),a,48,K,'lm',1);text(d,(x+352,yy+112),b,26,K)
    d.line([x+34,y+560,x+w-34,y+560],fill=(180,180,176),width=3);text(d,(x+w/2,y+860),'この先に階段があります',38,K,'mm');text(d,(x+w/2,y+918),'Stairs ahead',30,K,'mm')
    for k,s in(('kp',0),('kn',1)):
        x,y,w,h=bg(k,WH)
        if s==0:arrow(d,x+100,y+h/2,64,-90,K);num(x+210,y+55,140,'3',PK);bold(d,(x+500,y+98),'京王線 3番線ホーム',88,K,'lm',2);text(d,(x+504,y+186),'Keio Line  Platform 3',44,K)
        else:arrow(d,x+100,y+h/2,64,-90,K);num(x+210,y+65,120,'4',PK);num(x+470,y+65,120,'5',LG);bold(d,(x+740,y+98),'京王新線・都営新宿線',62,K,'lm',2);text(d,(x+744,y+186),'Keio New Line / Shinjuku Line',40,K)
    x,y,w,h=bg('st',Y);bold(d,(x+w/2,y+70),'足もとにご注意ください',84,K,'mm',2);text(d,(x+w/2,y+146),'Watch your step',40,K,'mm')
    for k,t,e,c in(('fl','京王新線','4・5番線',PK),('fr','京王線','3番線',PK)):
        x,y,w,h=bg(k,(250,250,250));d.rectangle([x,y,x+170,y+h],fill=c);arrow(d,x+85,y+h/2,58,-90,WH);bold(d,(x+200,y+90),t,78,K,'lm',2);bold(d,(x+202,y+190),e,62,K,'lm',1)
    for k,t in(('n25','25'),('n26','26')):x,y,w,h=bg(k,WH);bold(d,(x+w/2,y+h/2),t,62,K,'mm',2)
    x,y,w,h=bg('ex',(20,140,80));bold(d,(x+w/2,y+h/2),'非常口',44,WH,'mm',1)
    P=[((232,240,246),(26,70,120),'冬の星をさがす夜','高原ナイトウォーク'),((250,236,206),(170,60,34),'湯けむり三日間','山あいの温泉めぐり'),((224,238,222),(28,96,60),'里山さんぽ','週末だけの小さな旅')]
    for i,(c,t,a,b) in enumerate(P):
        x,y,w,h=bg(f'p{i}',c)
        for j in range(h):f=j/h;d.line([(x,y+j),(x+w,y+j)],fill=tuple(int(c[q]*(1-.22*f)+t[q]*.22*f*.6) for q in range(3)))
        for _ in range(3):
            q=np.cumsum(r.normal(0,16,13));yy=y+h*(.55+.12*_)+q;d.polygon([(x+w*j/12,yy[j]) for j in range(13)]+[(x+w,y+h),(x,y+h)],fill=tuple(int(c[q]*(.7-.2*_)+t[q]*(.3+.2*_)) for q in range(3)))
        for _ in range(26):u,v,e=x+r.uniform(20,w-30),y+r.uniform(200,h*.52),r.uniform(3,9);d.ellipse([u,v,u+e,v+e],fill=(255,250,220) if i==0 else tuple(int(k*.8+50) for k in c))
        bold(d,(x+w/2,y+78),a,50,t,'mm',2);text(d,(x+w/2,y+146),b,34,t,'mm');text(d,(x+w/2,y+h-40),'12.1 - 2.28',34,WH,'mm')
    for k,c,t,a,b in(('w0',(24,96,170),(255,236,120),'ひと駅ぶん歩こう','毎日の千歩キャンペーン'),('w1',(246,226,96),(180,40,60),'ポイントの日','五日・十五日・二十五日')):
        x,y,w,h=bg(k,c)
        for _ in range(30):u,v,e=x+r.uniform(w*.6,w-70),y+r.uniform(8,h-70),r.uniform(20,60);d.ellipse([u,v,u+e,v+e],fill=tuple(int(c[q]*.55+t[q]*.45) for q in range(3)))
        bold(d,(x+36,y+110),a,84 if len(a)<8 else 66,t,'lm',3);text(d,(x+40,y+212),b,44,t)
    x,y,w,h=bg('nt',WH);bold(d,(x+w/2,y+40),'お知らせ',36,K,'mm',1);[d.rectangle([x+24,y+80+i*26,x+24+r.uniform(140,220),y+90+i*26],fill=(120,120,124)) for i in range(10)]
    x,y,w,h=bg('up',(250,250,250));bold(d,(x+w/2,y+h/2),'のぼり',40,(20,70,150),'mm',1)
    x,y,w,h=bg('dr',(214,214,206));d.rectangle([x+20,y+20,x+w-20,y+h-1],outline=(150,150,145),width=4);d.ellipse([x+w-60,y+h*.52,x+w-40,y+h*.52+20],fill=(90,90,92))
    im.save(O+'zx_atlas.png')
if __name__=='__main__':atlas()
