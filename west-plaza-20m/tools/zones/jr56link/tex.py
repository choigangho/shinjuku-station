"""JR 5·6번선 연결 통로의 안내판 그림과 재질. 전부 코드로 그린다. 글은 노선 이름과 출구 이름뿐이고 광고는 7~16번선 승강장의 지어낸 광고를 다시 쓴다."""
import os,sys,json
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'../..'))
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow
sys.path.insert(1,D);from zl_atlas import W,H,AL
K=(28,28,30);Y=(250,200,20);SL=(74,80,88)
def atlas():
    im=Image.new('RGB',(W,H),(240,240,238));d=ImageDraw.Draw(im)
    def bg(k,c):
        a=AL[k];x,y,w,h=[round(v) for v in(a[0]*W,a[1]*H,(a[2]-a[0])*W,(a[3]-a[1])*H)];d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    EX=[('西口','West Exit'),('中央西口','Central West Exit'),('東口','East Exit'),('中央東口','Central East Exit')]
    for k,s in(('ge',1),('gw',-1)):                                     # 동쪽 벽은 왼쪽이 북쪽, 서쪽 벽은 오른쪽이 북쪽. 출구는 북쪽, 5·6번선은 남쪽
        x,y,w,h=bg(k,(246,246,244));a,b=(x,x+620) if s>0 else(x+w-620,x+w);d.rectangle([a,y+190,b,y+h],fill=Y)
        arrow(d,(a+b)/2-(170 if s>0 else -170),y+95,60,180 if s>0 else 0,K);bold(d,((a+b)/2+(60 if s>0 else -60),y+95),'出口',92,K,'mm',3)
        for i,(p,q) in enumerate(EX):bold(d,(a+50,y+270+i*170),p,84,K,'lm',2);text(d,(a+52,y+340+i*170),q,42,K)
        c0,c1=(x+650,x+w-30) if s>0 else(x+30,x+w-650);m=(c0+c1)/2
        d.rectangle([c0,y+190,c1,y+h-30],fill=SL);d.rectangle([c0+40,y+240,c0+110,y+h-80],fill=(46,90,170));d.rectangle([c0+110,y+240,c0+180,y+h-80],fill=(226,110,50))
        bold(d,(c0+240,y+380),'5・6',250,'white','lm',5);text(d,(c0+246,y+560),'番線',90,'white');bold(d,(c0+720,y+370),'特急列車',84,'white','lm',2);text(d,(c0+722,y+450),'Limited Express',46,'white');bold(d,(c0+720,y+590),'東武線直通',84,'white','lm',2);text(d,(c0+722,y+670),'Through service',46,'white')
        arrow(d,m+(430 if s>0 else -430),y+95,60,0 if s>0 else 180,K);bold(d,(m,y+95),'5・6番線のりば',92,K,'mm',3)
    for k,t,c in(('n78','7・8',(240,130,30)),('n56','5・6',(46,90,170))):
        x,y,w,h=bg(k,(246,246,244));d.rectangle([x+30,y+24,x+80,y+h-24],fill=c);bold(d,(x+110,y+h/2),t,140,K,'lm',4);
        if w>800:bold(d,(x+440,y+h*.38),'番線のりば',70,K,'lm',2);text(d,(x+442,y+h*.78),'Tracks',44,K);arrow(d,x+w-110,y+h/2,64,-90,K)
        else:arrow(d,x+w-70,y+h/2,44,-90,K)
    x,y,w,h=bg('wc',(246,246,244));bold(d,(x+w/2,y+h*.38),'お手洗い',58,K,'mm',2);text(d,(x+w/2,y+h*.80),'Toilets',30,K,'mm')
    im.save(O+'z_jr56link_atlas.png')
def mats():
    def m(tint,albedo,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.,**k):
        q=lambda v:list(v) if hasattr(v,'__len__') else [v]*3
        return dict(tex=tex,tint=q(tint),albedo=q(albedo),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
    M=dict(zjl_fl=m(1.12,.47,'zl_floor',gloss=.75,f0=.045,blur=2,planar=1,blur_px=.09,bump=.03),zjl_dk=m(.07,.035,'zl_floor',gloss=.75,f0=.045,blur=2,planar=1,blur_px=.09,bump=.02),
     zjl_wall=m((.90,.90,.89),(.78,.78,.77),gloss=.55,f0=.05,blur=3.),zjl_band=m((.36,.385,.41),(.22,.235,.25),gloss=.5,f0=.08,blur=3.5),zjl_ceil=m((.86,.86,.85),(.66,.66,.64),'j9slat',gloss=.35,blur=4.),
     zjl_red=m((.62,.10,.09),(.50,.06,.05),gloss=.4),zjl_dark=m(.035,.035,gloss=.5),zjl_joint=m(.42,.40),zjl_steel=m((.60,.60,.59),(.50,.50,.49),gloss=.6,f0=.25),zjl_white=m((.88,.88,.86),(.76,.76,.73)),zjl_tac=m(1.,(.7,.4,.02),'z_jrp_tac',gloss=.4),
     zjl_glow=m(1.,.8,'',emission=1.6,emit=(1.,.98,.93)),zjl_ad=m(1.,.5,'z_jrp_atlas',gloss=.45),zjl_at=m(1.,.6,'z_jr56link_atlas',emission=.25,emit=(.24,.24,.23),gloss=.4))
    json.dump(M,open(D+'/mats.json','w'),ensure_ascii=False,indent=0)
atlas();mats()
