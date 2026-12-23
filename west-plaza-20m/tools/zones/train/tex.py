"""열차 그림과 재질표를 만든다. 로고와 차량 형식 이름은 넣지 않는다. 선로 이름과 역 이름만 쓴다."""
import json,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__));T=os.path.join(D,'../../../game/tex/');J=json.load(open(D+'/styles.json'))
F='/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf';ft=lambda s:ImageFont.truetype(F,s)
r=np.random.default_rng(11)
def atlas(J_,png,js):
    global r
    S=2048;im=Image.new('RGB',(S,S),(60,60,62));d=ImageDraw.Draw(im);AT={};cur=[0,0,0]
    def cell(k,w,h,c):
        if cur[0]+w>S:cur[0]=0;cur[1]+=cur[2]+8;cur[2]=0
        x,y=cur[0],cur[1];cur[0]+=w+8;cur[2]=max(cur[2],h);assert y+h<=S,'그림이 넘침'
        d.rectangle([x,y,x+w-1,y+h-1],fill=c);AT[k]=[(x+1)/S,(y+1)/S,(x+w-1)/S,(y+h-1)/S];return x,y
    def tx(x,y,t,s,c,a='lm',w=1):d.text((x,y),t,font=ft(s),fill=c,anchor=a,stroke_width=w,stroke_fill=c)
    for k,s in J_.items():
        c=tuple(int(255*v) for v in s['led_rgb'])
        x,y=cell('side_'+k,512,128,(8,8,10));d.rectangle([x+8,y+14,x+178,y+113],fill=c);tx(x+93,y+64,s['kind'],40 if len(s['kind'])<4 else 34,(255,255,255),'mm');tx(x+196,y+48,s['dest'],50 if len(s['dest'])<4 else 38,(255,250,235));tx(x+198,y+98,s['dest_en'],25,(255,250,235),w=0)
        x,y=cell('front_'+k,640,128,(8,8,10));tx(x+40,y+64,s['kind'],60,c,'lm',2);tx(x+600,y+64,s['dest'].split('・')[0],68,(255,190,70),'rm',2)
        x,y=cell('lcd_'+k,512,192,(236,240,242));d.rectangle([x,y,x+511,y+48],fill=c);tx(x+16,y+25,s['kind']+'  '+s['dest'],30,(255,255,255));tx(x+20,y+104,'ただいま',22,(40,40,44),w=0);tx(x+256,y+112,'新宿',68,(20,20,24),'mm',2);tx(x+256,y+168,'Shinjuku',26,(60,60,64),'mm',0)
    for i in range(1,12):x,y=cell(f'no{i}',128,128,(172,174,176));tx(x+64,y+64,str(i),84,(40,60,130),'mm',2)
    x,y=cell('prio',256,128,(30,90,170));tx(x+128,y+46,'優先席',56,(255,255,255),'mm',2);tx(x+128,y+98,'Priority Seat',28,(255,255,255),'mm',0)
    x,y=cell('door',192,192,(248,206,40));tx(x+96,y+60,'ドアに',38,(30,30,30),'mm');tx(x+96,y+116,'注意',52,(200,30,30),'mm',2);tx(x+96,y+166,'Watch the doors',20,(30,30,30),'mm',0)
    AD=[('冬の旅','雪を見に行こう',(214,232,244),(24,60,120)),('新刊フェア','十二月の本',(246,240,222),(40,96,60)),('朝の一杯','コーヒーの時間',(70,44,30),(246,232,206)),('歯の健診','年に二回',(232,246,246),(20,110,120)),('手帳フェア','来年のしたくを',(250,226,220),(170,50,50)),('夜を撮ろう','冬の星空',(20,24,52),(236,226,150))]
    for i,(a,b,bg,fg) in enumerate(AD):
        x,y=cell(f'ad{i}',360,256,bg)
        for _ in range(9):
            u,v,q=r.integers(20,340),r.integers(120,236),r.integers(8,34);k=r.uniform(.25,.6);d.ellipse([x+u-q,y+v-q,x+min(u+q,355),y+min(v+q,252)],fill=tuple(int(bg[j]*(1-k)+fg[j]*k) for j in range(3)))
        tx(x+180,y+56,a,36,fg,'mm',2);tx(x+180,y+104,b,24,fg,'mm',0)
    # 문의 점무늬: 아래는 색, 위로 갈수록 점이 작아진다
    def dots(k,w,h,c0,c1,horiz=False):
        x,y=cell(k,w,h,c0)
        n=8
        for j in range(h//n):
            for i in range(w//n):
                f=(i+.5)*n/w if horiz else 1-(j+.5)*n/h;q=n*.78*np.clip(f*1.15,0,1)
                if q>.6:cx,cy=x+(i+.5+(j%2)*.5)*n,y+(j+.5)*n;cx=min(cx,x+w-q-1);d.ellipse([cx-q/2,cy-q/2,cx+q/2,cy+q/2],fill=c1)
    for k,s in J_.items():
        if s['type']=='dots':c=tuple(int(255*v) for v in s['rgb']);dots('face_'+k,768,192,c,(14,15,16));dots('leaf_'+k,192,512,c,(168,170,172),True)
    im.save(T+png);json.dump(AT,open(D+js,'w'))
JR={k:s for k,s in J.items() if 'body' not in s};atlas(JR,'z_train_atlas.png','/atlas.json')
n=Image.new('RGB',(256,256),(200,200,200));a=np.full((256,256,3),205.);u=np.arange(256)/256;a*=(1-.45*np.exp(-((np.minimum(u,1-u))/.03)**2))[None,:,None];a+=r.normal(0,9,(256,256,1));Image.fromarray(np.clip(a,0,255).astype('u1')).save(T+'z_train_seat.png')
a=np.full((256,256,3),186.)+r.normal(0,7,(256,256,1));Image.fromarray(np.clip(a,0,255).astype('u1')).save(T+'z_train_floor.png')
a=np.full((256,256,3),200.);a+=np.repeat(r.normal(0,5,(256,1,1)),256,1);Image.fromarray(np.clip(a,0,255).astype('u1')).save(T+'z_train_sus.png')
def m(tint,albedo=None,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.):return dict(tex=tex,tint=list(tint),albedo=[round(float(v),4) for v in (albedo or [min(.85,(t*.8)**2.2) for t in tint])],emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur)
W=(1,1,1)
M=dict(zy_sus=m((.57,.57,.585),(.27,.27,.28),'z_train_sus',gloss=.55,f0=.16,blur=3.6),zy_susd=m((.33,.33,.34),(.10,.10,.105),'z_train_sus',gloss=.5,f0=.12,blur=3.6),zy_frame=m((.62,.62,.63),(.33,.33,.34),gloss=.6,f0=.2,blur=3),zy_roof=m((.50,.50,.51),(.21,.21,.215),gloss=.15),zy_ac=m((.66,.66,.66),(.38,.38,.38),gloss=.2),
 zy_glass=m((.10,.115,.12),(.01,.012,.013),gloss=1.,f0=.09,blur=1.2),zy_black=m((.09,.09,.095),(.008,.008,.009),gloss=.4,blur=3),zy_under=m((.20,.20,.205),(.032,.032,.033),gloss=.15),zy_wheel=m((.36,.33,.31),(.10,.085,.075),gloss=.3,f0=.1),
 zy_wall=m((.93,.93,.90),(.78,.78,.73),gloss=.35,blur=4),zy_ceil=m((.96,.96,.95),(.82,.82,.81),gloss=.3),zy_floor=m((.62,.63,.65),(.20,.21,.22),'z_train_floor',gloss=.35,blur=4),zy_part=m((.92,.89,.80),(.76,.71,.56),gloss=.4),zy_sill=m((.90,.72,.10),(.62,.40,.02),gloss=.3),
 zy_pole=m((.78,.78,.78),(.5,.5,.5),gloss=.8,f0=.35,blur=2.2),zy_strap=m((.90,.90,.88),(.7,.7,.68),gloss=.3),zy_strapd=m((.16,.16,.17),(.03,.03,.03),gloss=.3),zy_led=m((1.,1.,.98),(.8,.8,.8),emission=3.2,emit=(3.4,3.35,3.2)),zy_prio=m((.80,.20,.24),(.42,.05,.06),'z_train_seat',gloss=.1),
 zy_head=m((1.,1.,.96),(.8,.8,.8),emission=4.5,emit=(3.,3.,2.8)),zy_tail=m((1.,.08,.05),(.6,.02,.02),emission=2.4,emit=(1.,.04,.03)),zy_at=m(W,(.4,.4,.4),'z_train_atlas',gloss=.35),zy_atlit=m(W,(.1,.1,.1),'z_train_atlas',1.3,(.9,.9,.9),.4,.04,2.5))
for k,s in J.items():M['zy_c_'+k]=m(s['rgb'],gloss=.5,blur=3.2);M['zy_s_'+k]=m(s['seat'],[float((v*.75)**2.2) for v in s['seat']],'z_train_seat',gloss=.1)
for k,s in J.items():
    for q in 'de':
        if q in s:M['zy_%s_%s'%(q,k)]=m(s[q],gloss=.5,blur=3.2)
M['zy_wht']=m((.90,.90,.89),(.72,.72,.70),gloss=.45,blur=3.4)
M['zy_at2']={**M['zy_at'],'tex':'z_train2_atlas'};M['zy_atlit2']={**M['zy_atlit'],'tex':'z_train2_atlas'}
r=np.random.default_rng(11);atlas({k:s for k,s in J.items() if 'body' in s},'z_train2_atlas.png','/atlas2.json')   # 지하철과 사철 노선. 앞의 그림과 자리가 섞이지 않게 따로 둔다
json.dump(M,open(D+'/mats.json','w'),indent=0);print('열차 재질',len(M))
