"""게이오 남쪽 개찰구와 게이오몰을 잇는 통로의 그림. 전부 코드로 그린다. 광고는 모두 지어낸 것."""
import os,sys,json,numpy as np
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'../..'))
from PIL import Image,ImageDraw
from tex import O,noise,save,nrm,bold,text,arrow
from scipy.ndimage import gaussian_filter as G
sys.path.insert(1,D);from zl_atlas import W,H,AL
K=(26,26,28);Y=(250,196,20)
def atlas():
    im=Image.new('RGB',(W,H),(238,236,230));d=ImageDraw.Draw(im);r=np.random.default_rng(77)
    def bg(k,c):
        a=AL[k];x,y,w,h=[round(v) for v in(a[0]*W,a[1]*H,(a[2]-a[0])*W,(a[3]-a[1])*H)];d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    def ln(x,y,h,t,e,c,s=72):
        if c:d.ellipse([x,y+30,x+84,y+114],outline=c,width=18);x+=104
        bold(d,(x,y+h*.40),t,s,K,'lm',2);text(d,(x+2,y+h*.80),e,36,K)
    x,y,w,h=bg('kg','white');arrow(d,x+100,y+h/2,62,-90,K);ln(x+210,y,h,'京王線 改札','Keio Line Gates',(210,40,110));ln(x+900,y,h,'JR線','JR Lines',None);d.rectangle([x+1300,y+14,x+w-14,y+h-14],fill=Y);bold(d,(x+1330,y+h*.40),'西口・百貨店',72,K,'lm',2);text(d,(x+1332,y+h*.80),'West Exit / Dept. Store',36,K)
    x,y,w,h=bg('kn','white');arrow(d,x+100,y+h/2,62,-90,K);ln(x+210,y,h,'京王新線','Keio New Line',(210,40,110));ln(x+760,y,h,'都営新宿線','Shinjuku Line',(110,180,60));ln(x+1330,y,h,'大江戸線','Oedo Line',(180,30,100))
    x,y,w,h=bg('up',Y);bold(d,(x+30,y+h*.40),'地上出口 甲州街道',72,K,'lm',2);text(d,(x+32,y+h*.80),'Ground Level / Koshu-kaido Ave.',36,K);arrow(d,x+w-110,y+h/2,60,-45,K)
    x,y,w,h=bg('pk',(28,62,168));d.rounded_rectangle([x+24,y+24,x+186,y+186],20,fill='white');bold(d,(x+105,y+108),'P',140,(28,62,168),'mm',3);bold(d,(x+220,y+h*.40),'駐車場 連絡口',84,'white','lm',2);text(d,(x+222,y+h*.80),'To Parking',40,'white')
    C=[((24,46,92),(250,226,150),'冬の夜行ものがたり','窓の外は、まだ知らない町。'),((246,232,214),(170,60,40),'やきもの市 三百軒','土と火の七日間  12.5 - 12.11'),((214,234,224),(20,96,80),'朝の体操クラブ','駅から三分、はじめの一歩。'),((232,214,232),(110,40,110),'ちいさな音楽堂','平日夜の三十分コンサート')]
    for q,(c,t,a,b) in enumerate(C):
        x,y,w,h=bg(f'w{q}',c)
        for i in range(h):d.line([(x,y+i),(x+w,y+i)],fill=tuple(int(c[j]*(1-.16*i/h)) for j in range(3)))
        for i in range(26):
            e=r.uniform(16,80);u,v=x+r.uniform(.46,.97)*(w-e),y+r.uniform(.04,.94)*(h-e);cc=tuple(int(c[j]*.45+t[j]*.55*r.uniform(.5,1.3))&255 if 0 else int(min(255,c[j]*.45+t[j]*.55*r.uniform(.5,1.3))) for j in range(3))
            if q==0:d.rectangle([u,y+h*.52+i%3*44,u+22,y+h*.52+i%3*44+26],fill=(250,226,150))
            elif q==1:d.pieslice([u,v,u+e,v+e],0,180,fill=cc);d.line([u,v+e/2,u+e,v+e/2],fill=(90,50,30),width=4)
            elif q==2:d.ellipse([u,v,u+e*.4,v+e*.4],fill=cc);d.line([u+e*.2,v+e*.4,u+e*.2,v+e],fill=cc,width=12);d.line([u-e*.2,v+e*.3,u+e*.6,v+e*.7],fill=cc,width=9)
            else:d.ellipse([u,v+e*.5,u+e*.4,v+e*.8],fill=cc);d.line([u+e*.38,v,u+e*.38,v+e*.66],fill=cc,width=6)
        bold(d,(x+36,y+110),a,64 if len(a)<9 else 56,t,'lm',2);text(d,(x+38,y+200),b,34,t);d.rectangle([x+38,y+h-70,x+230,y+h-30],fill=t);text(d,(x+134,y+h-49),'くわしくは駅係員へ',19,c,'mm')
    for q,(c,t,a) in enumerate((((250,214,92),(150,40,30),'おでん日和'),((60,120,90),(248,244,226),'森の文具店'),((236,240,246),(40,60,120),'冬の講習会'))):
        x,y,w,h=bg(f'v{q}',c);bold(d,(x+w/2,y+58),a,50,t,'mm',2)
        for i in range(9):u,v=x+55+i%3*110,y+150+i//3*92;d.ellipse([u-36,v-36,u+36,v+36],fill=tuple(int(c[j]*.4+t[j]*.6) for j in range(3)));d.rectangle([u-14,v-14,u+14,v+14],fill=c)
        text(d,(x+w/2,y+h-34),'12.1 - 12.28',30,t,'mm')
    for k in('dl','dr'):
        x,y,w,h=bg(k,(30,66,176))
        for i in range(h):d.line([(x,y+i),(x+w,y+i)],fill=(int(30-8*i/h),int(74-26*i/h),int(186-40*i/h)))
        bold(d,(x+w/2,y+100),'P',130,'white','mm',4);bold(d,(x+w/2,y+216),'駐車場' if k=='dl' else '連絡口',58,'white','mm',2);text(d,(x+w/2,y+278),'PARKING' if k=='dl' else 'ENTRANCE',30,'white','mm')
    x,y,w,h=bg('win',(206,214,214));[d.rectangle([x+10+i*170,y+10,x+170+i*170,y+h-10],fill=(150,164,166)) for i in range(3)];[d.line([x+10+i*170,y+10+j*18,x+170+i*170,y+10+j*18],fill=(196,202,200),width=11) for i in range(3) for j in range(16)]
    x,y,w,h=bg('no',(250,250,248));bold(d,(x+w/2,y+60),'本日の受付は終了しました',38,(190,30,30),'mm',1);text(d,(x+w/2,y+120),'The counter is closed.',32,K,'mm')
    im.save(O+'z_keiolink_atlas.png')
def tiles():
    r=np.random.default_rng(8);n=1024;m=4;p=n//m                         # 0.4m 판 네 장 = 1.6m. 회색 알갱이(확인: 사진의 색과 무늬, 그림은 새로 만듦)
    v=np.kron(r.normal(0,3,(m,m)),np.ones((p,p)));a=np.array([166,165,159.])[None,None]+(v+noise(n,60)*2)[...,None];s=noise(n,2.4);t=noise(n,1.8);a[s>.75]=(192,191,184);a[s<-.95]=(132,132,129);a[t>1.5]=(104,104,103);a=np.stack([G(a[...,i],.7,mode='wrap') for i in range(3)],-1)
    k=np.arange(n)%p<4;g=G(np.maximum(k[:,None],k[None]).astype('f4'),.8,mode='wrap');a=a*(1-g[...,None]*.7)+np.array([88,87,82.])*g[...,None]*.7;save('zl_floor',a);nrm('zl_floor_n',-g*1.1+noise(n,60)*.5,1.2)
    n=512;a=np.zeros((n,n,3))+np.array([216,208,188.])+(noise(n,80)*2+noise(n,1.5)*.8)[...,None];a[:,:3]*=.62;a[:3]*=.72;save('zl_wall',a)      # 크림색 벽판 1.0 x 1.0
    a=np.zeros((n,n,3))+np.array([222,221,214.])+(noise(n,60)*1.5)[...,None];a[:,:3]*=.7;a[:3]*=.7;save('zl_ceil',a)
def mats():
    def m(tint,albedo,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.,**k):
        q=lambda v:list(v) if hasattr(v,'__len__') else [v]*3
        return dict(tex=tex,tint=q(tint),albedo=q(albedo),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
    f=(.33,.325,.305);M={k:m(.88,f,'zl_floor',gloss=.8,f0=.045,blur=2,planar=1,blur_px=.09,bump=.03) for k in('zl_fl','zl_flk')};M['zl_fls']=m(.88,f,'zl_floor',gloss=.5,f0=.045,blur=3.5)
    M['zl_wall']=m(.92,(.62,.58,.47),'zl_wall',gloss=.55,f0=.045,blur=3);M['zl_ceil']=m(.9,(.7,.69,.66),'zl_ceil',gloss=.25,blur=4.5)
    M['zl_at']=m(1.,.5,'z_keiolink_atlas',gloss=.4);M['zl_lit']=m(1.,.4,'z_keiolink_atlas',emission=.8,emit=(.75,.74,.7),gloss=.3);json.dump(M,open(D+'/mats.json','w'),ensure_ascii=False,indent=0)
atlas();tiles();mats()
