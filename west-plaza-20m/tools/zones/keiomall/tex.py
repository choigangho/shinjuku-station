"""게이오몰 구역의 그림. 전부 코드로 그린다. 가게, 광고, 상품, 상가 이름은 모두 지어낸 것."""
import os,sys,json,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
from PIL import Image,ImageDraw
from tex import O,noise,save,nrm,bold,text,arrow,stone
from scipy.ndimage import gaussian_filter as G
sys.path.insert(1,os.path.dirname(os.path.abspath(__file__)));from zk_atlas import W,H,SHOPS,KEYS,A
def atlas():
    im=Image.new('RGB',(W,H),(236,234,228));d=ImageDraw.Draw(im);r=np.random.default_rng(31)
    R=lambda k:[round(v) for v in(A[k][0]*W,A[k][1]*H,(A[k][2]-A[k][0])*W,(A[k][3]-A[k][1])*H)]
    def bg(k,c):x,y,w,h=R(k);d.rectangle([x-3,y-3,x+w+2,y+h+2],fill=c);return x,y,w,h
    def dish(x,y,s,i):
        d.ellipse([x-s,y-s*.62,x+s,y+s*.62],fill=((250,248,242),(40,34,34),(150,40,30))[i%3]);c=((214,140,60),(238,214,150),(190,70,40),(120,150,70),(240,190,90),(160,90,50))[i%6];d.ellipse([x-s*.78,y-s*.46,x+s*.78,y+s*.46],fill=c)
        for q in range(7):a,b=x+r.uniform(-.5,.5)*s,y+r.uniform(-.28,.28)*s;e=s*.16;d.ellipse([a-e,b-e*.7,a+e,b+e*.7],fill=((250,236,190),(230,90,50),(90,140,60),(250,200,90))[(q+i)%4])
    for i,k in enumerate(KEYS):
        n,e,c,t,kind=SHOPS[k];x,y,w,h=bg('f_'+k,c);bold(d,(x+w*.36,y+h*.52),n,int(min(h*.62,w*.62/len(n)*1.05)),t,'mm',2);text(d,(x+w*.80,y+h*.56),e,int(min(34,w*.34/len(e)*1.7)),t,'mm')
        x,y,w,h=bg('h_'+k,c);d.rectangle([x+6,y+6,x+w-7,y+h-7],outline=t,width=3);bold(d,(x+w/2,y+h*.42),n.split(' ')[-1],int(min(62,w*.82/len(n.split(' ')[-1]))),t,'mm',1);text(d,(x+w/2,y+h*.78),e.split(' ')[0],26,t,'mm')
        x,y,w,h=bg('v_'+k,(250,248,242) if i%2 else c);t2=c if i%2 and sum(c)<560 else ((40,34,30) if i%2 else t);bold(d,(x+w/2,y+52),n.split(' ')[-1],int(min(44,w*.86/len(n.split(' ')[-1]))),t2,'mm',1)
        if kind in('food','cafe','sweets'):
            for q in range(6):dish(x+66+q%2*114,y+142+q//2*124,50,q+i);bold(d,(x+66+q%2*114,y+192+q//2*124),f'{r.integers(48,128)*10}円',24,t2,'mm',1)
            d.rectangle([x,y+h-60,x+w,y+h],fill=(206,30,34));bold(d,(x+w/2,y+h-30),('本日のおすすめ','人気メニュー','数量限定')[i%3],30,'white','mm',1)
        else:
            q0=[(214,190,170),(120,140,170),(190,120,120),(150,170,140)][i%4];d.rectangle([x+16,y+92,x+w-16,y+350],fill=q0)
            for q in range(3):a=x+56+q*66;d.ellipse([a-16,y+130,a+16,y+166],fill=(236,214,196));d.polygon([(a-28,y+176),(a+28,y+176),(a+36,y+330),(a-36,y+330)],fill=((90,60,70),(240,236,228),(60,80,110))[(q+i)%3])
            bold(d,(x+w/2,y+396),('冬の新作','会員 5%引','ご来店特典')[i%3],38,t2,'mm',1);[d.rectangle([x+30,y+440+q*26,x+w-30-q*24,y+447+q*26],fill=t2) for q in range(4)]
    x,y,w,h=bg('mall',(28,28,32))
    for q in range(6):d.rectangle([x,y+10+q*32,x+w,y+30+q*32],fill=(52,52,58))
    for c,s in(((120,120,20),9),((248,250,90),4)):bold(d,(x+w/2,y+h/2+4),'S O U T H   M A L L',150,c,'mm',s)
    K=(26,26,28);Y=(250,196,20)
    def dirn(k,L,base='white'):
        x,y,w,h=bg(k,base);q=x+30
        for t in L:
            if t[0]=='a':arrow(d,q+70,y+h/2,58,t[1],K);q+=170
            elif t[0]=='y':
                d.rectangle([q,y+14,q+t[3],y+h-14],fill=Y);bold(d,(q+18,y+h*.42),t[1],76,K,'lm',2);text(d,(q+20,y+h*.80),t[2],34,K);q+=t[3]+30
            else:
                if t[3]:d.ellipse([q,y+34,q+76,y+110],outline=t[3],width=17);q+=94
                bold(d,(q,y+h*.40),t[1],70,K,'lm',2);text(d,(q+2,y+h*.80),t[2],34,K);q+=t[4]
    dirn('d1',[('a',-90),('y','西口','West Exit',330),('t','丸ノ内線','Marunouchi Line',(222,40,40),390),('t','JR線・小田急線','JR / Odakyu Line',None,600)]);dirn('d2',[('a',-90),('t','京王新線','Keio New Line',(210,40,110),400),('t','都営新宿線','Shinjuku Line',(110,180,60),420),('t','大江戸線','Oedo Line',(180,30,100),400)])
    dirn('d3',[('a',180),('y','出口 3','Exit 3',330),('t','甲州街道','Koshu-kaido Ave.',None,420),('t','お手洗い','Toilets',None,420)]);dirn('d4',[('a',0),('t','京王線','Keio Line',(210,40,110),330),('t','JR線','JR Lines',None,280),('y','西口バスのりば','West Bus Terminal',640)])
    dirn('d5',[('a',0),('t','大江戸線','Oedo Line',(180,30,100),420),('a',-90),('y','都庁方面','Metropolitan Gov.',430),('y','出口 4-7','Exit 4-7',360)])
    for k,(n,e,c) in dict(go=('都営大江戸線  新宿駅','Oedo Line  Shinjuku Station',(180,30,100)),gs=('京王新線・都営新宿線  新宿駅','Keio New Line / Shinjuku Line',(110,180,60))).items():
        x,y,w,h=bg(k,'white');d.ellipse([x+40,y+30,x+170,y+160],outline=c,width=26);bold(d,(x+210,y+78),n,88,K,'lm',2);text(d,(x+214,y+154),e,40,K)
    x,y,w,h=bg('wc',(250,250,250))
    for q,c in((0,(40,80,190)),(1,(214,40,60))):a=x+110+q*130;d.ellipse([a-20,y+22,a+20,y+62],fill=c);d.polygon([(a-34,y+70),(a+34,y+70),(a+(18 if q==0 else 48),y+166),(a-(18 if q==0 else 48),y+166)],fill=c)
    bold(d,(x+360,y+78),'お手洗い',86,K,'lm',2);text(d,(x+364,y+152),'Toilets',44,K)
    x,y,w,h=bg('stair',Y);[d.rectangle([x+40+q*30,y+140-q*26,x+70+q*30,y+160],fill=K) for q in range(4)];bold(d,(x+210,y+78),'地上出口',90,K,'lm',2);text(d,(x+214,y+152),'Ground Level',44,K);arrow(d,x+980,y+95,60,-45,K)
    for k in('map','bigmap'):
        x,y,w,h=bg(k,(236,238,234));u=h/680;hd=int(h*.12);d.rectangle([x,y,x+w,y+hd],fill=(120,20,60));bold(d,(x+w/2,y+hd/2),'駅周辺案内図',int(hd*.6),'white','mm',1)
        for q in range(160):a,b=x+r.uniform(.02,.88)*w,y+hd+r.uniform(.02,.78)*h;d.rectangle([a,b,a+r.uniform(.03,.11)*w,b+r.uniform(.02,.07)*h],fill=((250,220,160),(210,222,236),(216,232,208),(242,242,246),(238,206,204))[q%5])
        for q in range(7):a=x+w*(.1+q*.13);d.line([(a,y+hd),(a+r.uniform(-.1,.1)*w,y+h)],fill='white',width=max(2,int(12*u)))
        d.line([(x+w*.3,y+hd),(x+w*.44,y+h)],fill=(214,60,130),width=max(3,int(18*u)))
    C=[((250,206,190),(220,80,90),'灯りのマルシェ','LIGHT MARKET'),((190,222,236),(20,90,140),'冬の深呼吸','WINTER BREATH'),((236,226,196),(120,80,30),'木の椅子展','WOODEN CHAIRS'),((214,206,236),(80,50,130),'夜の図書室','NIGHT LIBRARY')]
    for q,(c,t,a,b) in enumerate(C):
        x,y,w,h=bg(f'ad{q}',c)
        for i in range(16):e=r.uniform(30,110);u,v=x+r.uniform(0,1)*(w-e),y+120+r.uniform(0,1)*(h-280-e);cc=tuple(int(c[j]*.6+t[j]*.4*r.uniform(.4,1.4)) for j in range(3));d.ellipse([u,v,u+e,v+e],fill=cc)
        bold(d,(x+w/2,y+70),a,56,t,'mm',2);text(d,(x+w/2,y+h-80),b,40,t,'mm');text(d,(x+w/2,y+h-36),'12.1 - 1.31',28,t,'mm')
    x,y,w,h=bg('dots',(255,255,255));Q=[(238,60,90),(250,170,30),(250,226,60),(70,180,90),(40,130,210),(130,80,180),(255,255,255),(240,130,170)]
    for i in range(9):
        for j in range(13):d.rectangle([x+i*w/9,y+j*h/13,x+(i+1)*w/9,y+(j+1)*h/13],fill=Q[(i*3+j*5+i*j)%8])
    for q in range(3):
        x,y,w,h=bg(f'food{q}',((250,240,220),(60,24,20),(238,246,232))[q])
        for i in range(8):dish(x+76+i%4*142,y+92+i//4*150,58,i+q*3);bold(d,(x+76+i%4*142,y+148+i//4*150),f'{r.integers(58,148)*10}円',26,((120,30,20),(250,220,120),(40,90,50))[q],'mm',1)
    x,y,w,h=bg('tenant',(30,34,90));bold(d,(x+w/2,y+32),'フロアガイド',36,'white','mm',1)
    for i,k in enumerate(KEYS):a,b=x+14+i%2*286,y+66+i//2*24;d.rectangle([a,b,a+20,b+18],fill=(250,210,60));text(d,(a+30,b+10),SHOPS[k][0],18,'white')
    x,y,w,h=bg('exit',(20,150,80));d.ellipse([x+60,y+12,x+80,y+32],fill='white');d.line([(x+66,y+36),(x+56,y+64)],fill='white',width=15);d.line([(x+56,y+64),(x+78,y+74),(x+72,y+98)],fill='white',width=10);d.line([(x+56,y+64),(x+40,y+82),(x+20,y+86)],fill='white',width=10);d.rectangle([x+100,y+14,x+116,y+98],fill='white')
    for q,(c,t,a) in enumerate((((250,232,120),(200,40,40),'冬のごちそう市'),((206,232,248),(20,70,130),'北の味めぐり展'))):
        x,y,w,h=bg(f'ban{q}',c);[dish(x+50+i*110,y+160,40,i+q) for i in range(5)];bold(d,(x+w/2,y+70),a,66,t,'mm',2)
    im.save(O+'z_keiomall_atlas.png')
def tiles():
    r=np.random.default_rng(5)
    n=1024;m=16;p=n//m                                                 # 벽 타일 100mm, 한 장 1.6m
    v=np.kron(r.normal(0,3,(m,m)),np.ones((p,p)));a=np.array([222,221,214.])[None,None]+(v+noise(n,3)*1.4+noise(n,60)*2)[...,None]
    k=np.arange(n)%p<4;g=np.maximum(k[:,None],k[None]);a=np.where(g[...,None],np.array([120,118,112.]),a);save('z_keiomall_tile',a)
    def fl(name,base,cells,var,spk,jt,n=1024,rot=False):
        p=n//cells;v=np.kron(r.normal(0,var,(cells,cells)),np.ones((p,p)));sp=noise(n,1.2)*7*spk+noise(n,2.4)*5*spk+(noise(n,1.5)>1.7)*-34*spk+(noise(n,1.4)>1.8)*22*spk
        a=np.array(base,float)[None,None]+(v+noise(n,50)*2)[...,None]+sp[...,None]*np.array([1,.94,.88]);k=np.arange(n)%p<3;g=np.maximum(k[:,None],k[None]).astype('f4');b=G(g,.7,mode='wrap')[...,None]
        a=a*(1-b*.7)+np.array(jt,float)*b*.7;save(name,a);nrm(name+'_n',-b[...,0]*1.1+noise(n,1.2)*.03+noise(n,60)*.5,1.2)
    fl('z_keiomall_pink',(200,172,148),4,4,1.,(130,112,98));fl('z_keiomall_dark',(84,92,100),4,7,.45,(60,64,70));fl('z_keiomall_white',(196,200,198),4,4,.8,(130,132,130));fl('z_keiomall_brown',(150,96,72),2,3,.9,(90,60,48))
    fl('z_keiomall_hall',(166,163,155),4,5,.9,(104,102,96));fl('z_keiomall_beige',(206,192,164),4,4,.6,(140,130,110))
    n=1024;a=np.array([214,200,172.])[None,None]+(noise(n,2)*3+noise(n,30)*5)[...,None]                       # 입구 기둥의 살구색 돌: 0.8 x 0.4m
    for i in range(4):
        y=i*256;a[y:y+5]*=.62;o=256 if i%2 else 0
        for x in(o,o+512):a[y:y+256,x%n:x%n+5]*=.62
    save('z_keiomall_stone',a)
    a=np.array([176,128,78.])[None,None]+(np.repeat(noise(n,1)[:1]*0+G(r.standard_normal((1,n)),3,mode='wrap')*60,n,0)+noise(n,2)*3+noise(n,40)*4)[...,None];a[:,np.arange(n)%128<3]*=.6;save('z_keiomall_wood',a);
def mats():
    def m(tint,albedo,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.,**k):return dict(tex=tex,tint=list(tint),albedo=list(albedo),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
    M={};Z='z_keiomall_';t=(.86,.86,.86)
    AL=dict(pink=(.50,.36,.26),dark=(.075,.09,.105),white=(.47,.49,.48),brown=(.25,.11,.065),hall=(.33,.315,.285),beige=(.52,.44,.31))
    for k,a in AL.items():
        for s in('','n','s'):                                          # 남쪽 홀 높이, 북쪽 높이, 경사(거울 없음)
            if s and k=='hall':continue
            M[f'zk_{"wht" if k=="white" else k}{s}']=m(t,a,Z+k,gloss=.85 if s!='s' else .5,f0=.045,blur=2 if s!='s' else 3.5,**(dict(planar=1,blur_px=.07,bump=.03) if s!='s' else {}))
    M['zk_plz']=m((.37,.365,.37),(.17,.145,.115),'floor',gloss=1.,f0=.06,blur=2,planar=1,blur_px=.26,bump=.05)
    M['zk_hceil']=m((.88,.88,.87),(.70,.70,.68),'kceil',gloss=.8,f0=.05,blur=2,planar=2,blur_px=.05,bump=0)
    M.update(zk_tile=m((1,1,1),(.68,.67,.63),Z+'tile',gloss=.55,f0=.045,blur=2.8),zk_ceil=m((.84,.825,.775),(.70,.68,.62),gloss=.12,blur=5),zk_mold=m((.74,.685,.64),(.56,.49,.45),gloss=.3),zk_cove=m((1.,.97,.90),(.8,.77,.7),emission=.85,emit=(2.2,2.1,1.85),gloss=.0),
     zk_tac=m((.90,.70,.13),(.66,.44,.06),gloss=.35),zk_step=m((.46,.45,.43),(.26,.25,.23),gloss=.3),
     zk_sky=m((.80,.86,.95),(0,0,0),emission=.95,emit=(4.6,5.,5.8)),
     zk_stone=m((1,1,1),(.62,.53,.38),Z+'stone',gloss=.35,blur=4),zk_wood=m((1,1,1),(.40,.21,.08),Z+'wood',gloss=.45,blur=4),zk_at=m((1,1,1),(.5,.48,.45),Z+'atlas',gloss=.35),zk_lit=m((1,1,1),(.1,.1,.1),Z+'atlas',1.,(1.1,1.08,1.02),.5,.04,2.5),zk_neon=m((1,1,1),(.05,.05,.04),Z+'atlas',2.2,(.7,.75,.1),.5),
     zk_louv=m((1.,1.,.98),(.1,.1,.1),emission=6.,emit=(3.,2.95,2.75)),zk_frame=m((.10,.09,.085),(.03,.028,.026),gloss=.6,blur=3),zk_white=m((.86,.85,.81),(.76,.75,.70),gloss=.4),zk_warm=m((.86,.80,.70),(.74,.65,.52),gloss=.25),zk_glow=m((1.,.90,.72),(.8,.7,.5),emission=1.6,emit=(2.6,2.1,1.35)),zk_dkwd=m((.20,.12,.08),(.08,.04,.022),gloss=.5,blur=3),
     zk_shw=m((.90,.90,.88),(.70,.70,.68),'shutter',gloss=.35),zk_noren=m((.08,.12,.34),(.02,.03,.1),gloss=.1))
    for k,(n,e,c,x,kd) in SHOPS.items():v=[(q/255)**1.0 for q in c];M['zk_c_'+k]=m(v,[q**2.2 for q in v],gloss=.5,blur=3)
    for i,c in enumerate(((.12,.13,.17),(.62,.58,.52),(.42,.10,.12),(.16,.24,.38),(.70,.66,.40),(.30,.34,.26),(.78,.76,.74),(.36,.24,.18))):M[f'zk_g{i}']=m(c,[q**2.2 for q in c],gloss=.1,blur=5)
    json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0)
if __name__=='__main__':
    mats()
    if not os.path.exists(O+'z_keiomall_atlas.png') or os.environ.get('RETEX'):atlas();tiles()
