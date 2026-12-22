"""게이오 개찰구 안쪽과 백화점 쪽 홀의 그림: 무늬 바닥과 atlas7.png. 광고는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
W7,H7=4096,2048
P7=lambda x,y,w,h:(x/W7,y/H7,(x+w)/W7,(y+h)/H7)
A7=dict(kw=P7(0,0,2600,200),dep=P7(0,210,2600,200),jr=P7(0,420,2000,170),ind=P7(0,600,900,160),ic=P7(910,600,900,160),pmap=P7(0,780,1600,420),q=P7(2650,0,700,700),
 win=P7(0,1220,2040,260),bill=P7(2060,1220,2030,260),wa=P7(1640,780,1160,420),wb=P7(2820,780,1160,420),sale=P7(3370,0,700,360),note=P7(3370,380,700,320))
A7['gb']=P7(4000,780,40,400);A7['gw']=P7(4046,780,40,400)
for i in range(4):A7[f'b{i}']=P7(i*390,1500,380,530);A7[f'arr{i}']=P7(1600+i*620,1500,600,400)
def jfloor2(n=2048,C=16):
    """밝은 베이지 판 사이에 짙은 회색 판이 드문드문 섞인 바닥(사진). 판 0.3m, 한 장 4.8m"""
    rg=np.random.default_rng(21);t=rg.normal(0,2.2,(C,C));k=n//C;base=np.array([196,190,176.])+np.zeros((C,C,3))
    for i in range(C):
        for j in range(C):
            if (i*3+j*5)%16==0 or (i%5==2 and j%7==(i//5)*2+1):base[i,j]=(128,127,124)
    a=np.kron(base+t[...,None],np.ones((k,k,1)))+(noise(n,.9)*6+noise(n,2.)*4+noise(n,60)*2.5)[...,None]
    m=np.zeros((n,n),'f4');q=np.arange(0,n,k)
    for o in range(5):m[(q+o)%n]=1;m[:,(q+o)%n]=1
    m=G(m,.7,mode='wrap');a=a*(1-m[...,None]*.7)+np.array([92,88,80])*m[...,None]*.7;save('jfloor2',a);nrm('jfloor2_n',-m+noise(n,60)*.4,1.)
def atlas():
    im=Image.new('RGB',(W7,H7),(238,238,234));d=ImageDraw.Draw(im);K=(24,24,26);Y=(252,212,20);r=np.random.default_rng(4);RED=(190,24,60);N=(30,38,110)
    B=lambda k:[round(q) for q in(A7[k][0]*W7,A7[k][1]*H7,(A7[k][2]-A7[k][0])*W7,(A7[k][3]-A7[k][1])*H7)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    x,y,w,h=bg('kw',(250,250,248));d.rectangle([x,y,x+w,y+16],fill=RED);d.rectangle([x,y+h-16,x+w,y+h],fill=RED);bold(d,(x+90,y+86),'京王線 連絡口',110,K,'lm',3);text(d,(x+900,y+92),'for Keio Line',74,K);arrow(d,x+1560,y+100,64,180,RED);bold(d,(x+1680,y+80),'京王線・京王新線',78,K,'lm',2);text(d,(x+1684,y+150),'Keio Line / Keio New Line',40,K)
    x,y,w,h=bg('dep',(250,250,248));d.rectangle([x,y,x+w,y+16],fill=RED);d.rectangle([x,y+h-16,x+w,y+h],fill=RED);bold(d,(x+90,y+86),'百貨店口',110,K,'lm',3);text(d,(x+860,y+92),'Department Store Gate',70,K);arrow(d,x+1760,y+100,64,180,RED);bold(d,(x+1880,y+80),'のりば 1･2･3',82,K,'lm',2);text(d,(x+1884,y+150),'Platforms 1 - 3',42,K)
    x,y,w,h=bg('jr',(250,250,248));d.rectangle([x,y,x+w,y+28],fill=(20,140,60));d.rectangle([x+40,y+46,x+520,y+152],fill=Y);bold(d,(x+280,y+100),'出口専用',72,K,'mm',2);bold(d,(x+580,y+82),'JR線 連絡口',70,K,'lm',2);text(d,(x+584,y+142),'JR Lines Transfer Gate',34,K);d.ellipse([x+1500,y+52,x+1590,y+142],fill=(30,190,90));bold(d,(x+1640,y+96),'この先 京王線',50,K,'lm',1)
    for k,c,t in(('ind',(214,216,214),'きっぷ\n定期\nIC'),('ic',(226,70,100),'IC\n専用')):
        x,y,w,h=bg(k,c);d.rectangle([x+330,y+18,x+w-20,y+h-18],fill=(26,28,40))
        for i,s in enumerate(t.split('\n')):bold(d,(x+26+(i%2)*150,y+44+(i//2)*68),s,54,K if k=='ind' else 'white','lm',2)
        d.ellipse([x+560,y+30,x+660,y+130],fill=(60,210,110)) if k=='ind' else d.ellipse([x+560,y+30,x+660,y+130],outline=(240,80,60),width=16)
    x,y,w,h=bg('pmap',(252,252,252));bold(d,(x+w/2,y+40),'のりかえ案内  Transfer Guide',46,K,'mm',2);d.line([x+60,y+230,x+w-60,y+230],fill=(150,150,156),width=6);d.line([x+300,y+100,x+300,y+380],fill=(190,190,194),width=3)
    for i in range(15):
        p,q=x+80+i*98,y+(130,190,280,330)[i%4];c=[(226,40,40),(0,150,210),(214,0,120),(60,170,80),(40,60,150)][i%5];d.rounded_rectangle([p-26,q-20,p+26,q+20],8,fill=c);d.line([p+36,q-8,p+36+r.integers(30,64),q-8],fill=K,width=7);d.line([p+36,q+10,p+36+r.integers(20,56),q+10],fill=(130,130,136),width=5)
    x,y,w,h=bg('q',(214,216,212));d.ellipse([x+190,y+50,x+510,y+370],outline=K,width=16);bold(d,(x+350,y+212),'?',270,K,'mm',8);bold(d,(x+350,y+480),'案内所',110,K,'mm',3);text(d,(x+350,y+580),'Information',58,K,'mm')
    x,y,w,h=bg('win',(250,244,214))                                      # 위층 창: 밝은 방과 세로로 긴 어두운 틈
    d.rectangle([x,y+170,x+w,y+h],fill=(228,220,190));d.rectangle([x,y,x+w,y+14],fill=(120,120,116))
    for i in range(34):p=x+20+i*60;d.rectangle([p,y+96,p+16,y+196],fill=(70,70,66))
    for i in range(6):p=x+i*340;d.rectangle([p,y,p+26,y+h],fill=(170,170,164))
    for i in range(12):p=x+90+i*170;d.rectangle([p,y+30,p+80,y+44],fill=(255,255,250))
    x,y,w,h=B('bill');t=Image.new('RGB',(w,h));dd=ImageDraw.Draw(t)
    for i in range(3):q=Image.new('RGB',(1000,380));land(ImageDraw.Draw(q),q,(0,0,1000,380),i);t.paste(q.resize((w//3+2,h),Image.LANCZOS),(i*w//3,0))
    im.paste(t,(x,y))
    for k,j,t_,c in(('wa',1,'週末は 川ぞいの道へ',(20,70,150)),('wb',3,'みんなの公開講座 受講生募集',(180,40,60))):
        x,y,w,h=B(k);t=Image.new('RGB',(w,h));dd=ImageDraw.Draw(t);land(dd,t,(0,0,w,h),j);dd.rectangle([0,0,w,110],fill=c);bold(dd,(w/2,55),t_,62,'white','mm',2);im.paste(t,(x,y))
    for i,(t_,e,c) in enumerate((('まなびの広場','Open Classes',(230,120,30)),('駅から徒歩で','City Walks',(40,130,90)),('手みやげ特集','Souvenirs',(170,40,80)),('早起き応援','Morning Ride',(40,90,190)))):
        x,y,w,h=B(f'b{i}');t=Image.new('RGB',(600,830));land(ImageDraw.Draw(t),t,(0,0,600,830),(i+2)%4);t=t.resize((w,h),Image.LANCZOS);dd=ImageDraw.Draw(t);dd.rectangle([0,0,w,120],fill=c);bold(dd,(w/2,56),t_,52,'white','mm',2);text(dd,(w/2,100),e,24,'white','mm');im.paste(t,(x,y))
    for i,(a,b) in enumerate((('京王線','改札口'),('お手洗','エレベーター'),('地下広場','西口方面'),('JR線','乗りかえ'))):
        x,y,w,h=bg(f'arr{i}',(244,246,246));d.rectangle([x+40,y+90,x+w-40,y+290],fill=(26,28,32));bold(d,(x+70,y+150),a,66,'white','lm',2);bold(d,(x+70,y+232),b,50,'white','lm',1);arrow(d,x+w-110,y+190,56,0 if i%2 else 180,'white')
    x,y,w,h=bg('sale',(40,160,220));bold(d,(x+w/2,y+70),'JR線の乗車券は',62,'white','mm',2);bold(d,(x+w/2,y+160),'改札を出て お求めください',50,'white','mm',2);arrow(d,x+w/2,y+270,60,-90,'white')
    x,y,w,h=bg('note',(248,248,248));d.rectangle([x+20,y+20,x+w-20,y+h-20],outline=(60,60,64),width=6)
    for l in range(7):d.line([x+60,y+60+l*32,x+360+r.integers(280),y+60+l*32],fill=(90,90,96),width=9)
    for k,c0,c1 in(('gb',(24,24,92),(132,70,255)),('gw',(188,186,196),(150,96,255))):
        x,y,w,h=B(k)
        for j in range(h):f=(1-j/h)**1.5;d.line([x-2,y+j,x+w+1,y+j],fill=tuple(int(p+(q-p)*f) for p,q in zip(c0,c1)))
    im.save(O+'atlas7.png')
if __name__=='__main__':jfloor2();atlas()
