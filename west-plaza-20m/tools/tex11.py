"""JR 서쪽 통로의 그림: 크림색 바닥, 나무 벽, atlas11.png. 광고는 모두 지어낸 것."""
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise
W11,H11=4096,2048
P11=lambda x,y,w,h:(x/W11,y/H11,(x+w)/W11,(y+h)/H11)
A11=dict(ban0=P11(0,0,4096,460),ban1=P11(0,470,4096,460),
 h1516=P11(0,940,2000,200),h1314=P11(2010,940,2000,200),h1112=P11(0,1150,2000,200),h910=P11(2010,1150,2000,200),
 cw=P11(0,1360,1500,220),ce=P11(1510,1360,2000,220),dep=P11(0,1590,1300,220),keio=P11(0,1820,1000,140),juice=P11(3520,1360,520,520),**{'n%d'%n:P11(1310+(n-9)*270,1590,260,340) for n in range(9,17)})
Y,G,OR,BL,RD=(250,226,30),(110,196,50),(240,100,30),(40,80,200),(220,40,40);K=(24,24,26)
def atlas():
    im=Image.new('RGB',(W11,H11),(236,236,232));d=ImageDraw.Draw(im);r=np.random.default_rng(11)
    B=lambda k:[round(q) for q in(A11[k][0]*W11,A11[k][1]*H11,(A11[k][2]-A11[k][0])*W11,(A11[k][3]-A11[k][1])*H11)]
    def bg(k,c=(248,248,246)):x,y,w,h=B(k);d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    for k,base,t,s in(('ban0',(226,222,236),'こもれびの色を、まいにちに。','KOMOREBI COLOR'),('ban1',(236,226,226),'花びらノート、できました。','HANABIRA NOTE')):
        x,y,w,h=bg(k,base);L=Image.new('RGB',(w,h),base);e=ImageDraw.Draw(L)
        for i in range(46):
            a,b,c=r.integers(0,w),r.integers(-40,h+40),r.integers(30,150);q=((236,196,210),(204,216,238),(212,232,220),(244,226,206),(216,204,236))[i%5]
            if k=='ban0':e.ellipse([a-c,b-c,a+c,b+c],fill=q)
            else:
                for j in range(5):u=j*2*np.pi/5+a;p,o=a+c*.55*np.cos(u),b+c*.55*np.sin(u);e.ellipse([p-c*.45,o-c*.45,p+c*.45,o+c*.45],fill=q)
                e.ellipse([a-c*.2,b-c*.2,a+c*.2,b+c*.2],fill=(246,220,120))
        im.paste(L,(x,y))
        for j in range(3):
            q=x+240+j*1340;d.rounded_rectangle([q,y+90,q+760,y+350],24,fill=(250,248,250),outline=(150,140,160),width=5);bold(d,(q+380,y+180),t,50,(90,80,110),'mm',1);text(d,(q+380,y+280),s,40,(130,120,150),'mm')
            for i in range(4):c=((190,120,150),(120,150,190),(130,180,150),(200,160,110))[i];d.rounded_rectangle([q+850+i*100,y+170,q+930+i*100,y+390],14,fill=c);d.rectangle([q+862+i*100,y+230,q+918+i*100,y+300],fill=(250,250,250))
    for k,(a,ca,na),(b,cb,nb) in(('h1516',('15',G,'山手線'),('16',Y,'中央・総武線')),('h1314',('13',Y,'中央・総武線'),('14',G,'山手線')),('h1112',('11',OR,'中央線(快速)'),('12',OR,'中央線(快速)')),('h910',('9',BL,'中央本線(特急)'),('10',BL,'中央本線(特急)'))):
        x,y,w,h=bg(k);m=w//2
        for q,(t,c,n),s in((x,(a,ca,na),0),(x+m+90,(b,cb,nb),1)):
            d.rectangle([q,y,q+m-90,y+h],fill=c);f=K if c==Y else 'white';bold(d,(q+(30 if s==0 else m-120),y+100),t,150,f,'lm' if s==0 else 'rm',3);bold(d,(q+(240 if s==0 else 40),y+80),n,78,f,'lm',2);text(d,(q+(244 if s==0 else 44),y+158),{'山手線':'Yamanote Line','中央・総武線':'Chuo-Sobu Line'}.get(n,'Chuo Line'),40,f)
        arrow(d,x+m,y+110,74,-90,K)
    x,y,w,h=bg('cw',(250,190,20));bold(d,(x+50,y+86),'中央西口・京王口',120,K,'lm',3);text(d,(x+54,y+180),'Central West Exit / Keio Entrance',52,K)
    x,y,w,h=bg('ce',(252,252,252));arrow(d,x+130,y+120,90,-90,K);d.rectangle([x+260,y+10,x+1240,y+h-10],fill=(250,176,20));bold(d,(x+290,y+80),'中央東口',96,K,'lm',3);text(d,(x+294,y+166),'Central East Exit',46,K);[bold(d,(x+800,y+70+i*56),t,44,K,'lm',1) for i,t in enumerate(('小田急線・京王線','からの出口'))];bold(d,(x+1330,y+80),'お手洗',74,K,'lm',2);text(d,(x+1332,y+166),'Toilets',44,K)
    x,y,w,h=bg('dep',(48,52,64));bold(d,(x+30,y+34),'発車案内',42,'white','lm',2);d.rectangle([x+14,y+70,x+w-14,y+h-14],fill=(16,16,20))
    x,y,w,h=bg('juice',(250,248,240));d.ellipse([x+60,y+60,x+460,y+460],fill=(60,150,80));d.ellipse([x+100,y+100,x+420,y+420],fill=(250,240,220));d.ellipse([x+160,y+160,x+360,y+360],fill=(230,90,50));bold(d,(x+260,y+260),'りんご水',50,'white','mm',2)
    x,y,w,h=bg('keio',(200,24,60));bold(d,(x+60,y+70),'京王線',84,'white','lm',3);text(d,(x+430,y+72),'Keio Line',62,'white','lm');arrow(d,x+w-90,y+76,74,90,'white')
    for n in range(9,17):x,y,w,h=bg('n%d'%n,(88,96,100));bold(d,(x+w/2,y+h/2),str(n),178 if n>9 else 230,'white','mm',5)
    im.save(O+'atlas11.png')
def floor(n=2048):
    """크림색 돌판 0.6m, 한 장 4.8m"""
    r=np.random.default_rng(3);a=np.array([203,202,184.])+np.zeros((n,n,3))+(noise(n,1.2)*7+noise(n,60)*3)[...,None];t=n//8
    for i in range(8):
        for j in range(8):a[i*t:(i+1)*t,j*t:(j+1)*t]+=r.normal(0,3)
    x=np.arange(n)/t;f=np.mod(x,1);k=1-.42*np.exp(-(np.minimum(f,1-f)/.010)**2);a*=np.minimum(k[None,:],k[:,None])[...,None];save('j11floor',a);save('j11floor_n',np.zeros((n,n,3))+[128,128,255.])
def wood(n=1024):
    """옅은 나무 판벽: 0.9 x 0.9m"""
    a=np.array([206,164,118.])+np.zeros((n,n,3));g=noise(n,40);y=np.arange(n)[:,None]/n;a+=(np.sin((y*9+g*.5)*2*np.pi)*5+noise(n,2)*3)[...,None];x=np.arange(n)/n*2;f=np.mod(x,1);k=1-.5*np.exp(-(np.minimum(f,1-f)/.006)**2);a*=np.minimum(k[None,:],k[:,None])[...,None];save('j11wood',a)
if __name__=='__main__':atlas();floor();wood()
