"""가부키초 입구 거리 구역의 그림. 모두 새로 그린 것이고 사진을 잘라 쓰지 않음. 광고와 가게 이름은 지어낸 것이거나 업종 이름뿐."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D,D+'/../westground']
import numpy as np,importlib.util
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from zkb_atlas import W,H,PX
sp=importlib.util.spec_from_file_location('wt',D+'/../westground/tex.py');wt=importlib.util.module_from_spec(sp);sp.loader.exec_module(wt);grid=wt.grid
n=1024;WH=(250,250,250);K=(26,26,28);Y_,X_=np.mgrid[0:n,0:n]
fa=lambda wall:np.zeros((n,n,3),'f4')+np.array(wall,'f4')
def out(name,a,s=2.,b=0.):save(name,a+(noise(n,60)*s)[...,None]+(noise(n,3)*b)[...,None])
def misc():
    # 청어뼈 무늬 벽돌 바닥: 벽돌 24x12cm, 한 장이 1.92m
    r=np.random.default_rng(3);c=n//16;i,j=X_//c,Y_//c;t=np.mod(i-j,4);a=np.where(t<2,1,0)                       # 가로 두 칸, 세로 두 칸이 번갈아 놓임
    ho=t<2;ox=np.where(ho,i-t,i);oy=np.where(ho,j,j-(3-t));fx=(X_-ox*c)/(c*np.where(ho,2,1));fy=(Y_-oy*c)/(c*np.where(ho,1,2));tone=r.normal(0,1,(64,64))[np.mod(ox,16),np.mod(oy,16)]
    ex=np.minimum(fx,1-fx)*np.where(ho,2,1);ey=np.minimum(fy,1-fy)*np.where(ho,1,2);e=np.minimum(ex,ey)<.05;q=fa((150,148,146))+(tone*13)[...,None]+(noise(n,60)*5+noise(n,4)*6)[...,None];q[e]=(98,96,94);save('zkb_herr',q);nrm('zkb_herr_n',-q[...,0]*1.,.7) if 0 else None
    grid('zkb_slab',(158,158,156),4,8,(112,111,108),5,9,1024,.5,3,41);grid('zkb_tile',(150,143,136),10,20,(116,110,104),4,8,1024,.5,2,42);grid('zkb_pave',(160,159,156),12,24,(120,118,114),4,6,1024,.5,2,43);grid('zkb_wb',(226,225,220),5,14,(186,184,178),5,5,1024,.5,3,33)
    a=fa((70,44,30));a+=(np.sin(X_/n*2*np.pi*24+noise(n,20)*.4)*5+noise(n,6)*6)[...,None];a[:,::n//8]*=.5;save('zkb_wood',a)
def win(a,nx,ny,z0,z1,ww,wh,c,var,rng,x0=0.,x1=1.,frame=None):
    """세로 z0~z1(아래가 0), 가로 x0~x1에 창을 줄지어 그림. 창마다 밝기를 달리하고 위쪽을 조금 밝게"""
    z=1-(Y_+.5)/n;u=((X_+.5)/n-x0)/(x1-x0)*nx;v=(z-z0)/(z1-z0)*ny;ok=(u>=0)&(u<nx)&(v>=0)&(v<ny);du,dv=np.abs(np.mod(u,1)-.5),np.abs(np.mod(v,1)-.5);t=rng.normal(0,1,(ny,nx))[np.clip(v,0,ny-1).astype(int),np.clip(u,0,nx-1).astype(int)]
    if frame is not None:a[ok&(du<ww/2+.03)&(dv<wh/2+.035)]=frame
    q=ok&(du<ww/2)&(dv<wh/2);a[q]=(np.array(c,'f4')+(t*var+(np.mod(v,1)-.5)*26)[...,None])[q];a[ok&(du<ww/2)&(np.abs(np.mod(v,1)-(.5+wh/2-.02))<.015)]*=.7
def facades():
    r=np.random.default_rng(9);ln=lambda a,nx,ny,k=.82,w=2:a.__setitem__((np.mod(Y_,n/ny)<w)|(np.mod(X_,n/nx)<w),a[(np.mod(Y_,n/ny)<w)|(np.mod(X_,n/nx)<w)]*k)
    a=fa((178,186,190));a+=(r.normal(0,1,(8,16))[(Y_*8//n),(X_*16//n)]*4)[...,None];ln(a,16,8,.72);out('zkb_fpan',a)
    a=fa((168,176,182));t=np.mod(X_,n/20)/(n/20);a[t<.42]=(92,98,104);a[(t>=.42)&(t<.5)]=(212,216,220);out('zkb_flou',a)
    a=fa((206,212,214));win(a,9,8,0,1,.93,.90,(126,158,170),13,r);out('zkb_fgla',a)
    a=fa((60,66,76));win(a,8,7,0,1,.94,.86,(40,76,124),17,r);out('zkb_fglb',a)
    a=fa((216,216,212));ln(a,20,28,.93,1);win(a,8,7,0,1,.52,.50,(72,84,96),10,r,frame=(176,178,176));out('zkb_fwhi',a)
    a=fa((178,166,146));a+=(r.normal(0,1,(28,20))[(Y_*28//n),(X_*20//n)]*5)[...,None];ln(a,20,28,.86);win(a,6,6,0,1,.70,.52,(62,66,70),8,r,frame=(150,138,120));out('zkb_fbei',a)
    a=fa((104,70,56));ln(a,32,96,.88,1);win(a,5,6,0,1,.88,.46,(54,60,66),8,r,frame=(70,48,40));out('zkb_fbrn',a)
    a=fa((150,152,152));ln(a,40,60,.92,1);win(a,5,5,0,1,.72,.48,(70,82,92),9,r,frame=(110,112,112));out('zkb_fgry',a)
    a=fa((58,58,62));ln(a,10,12,.7);win(a,4,6,0,1,.80,.56,(34,40,48),7,r,frame=(84,84,86));out('zkb_fdrk',a)
    a=fa((206,196,172));ln(a,40,60,.94,1);win(a,5,6,0,1,.60,.50,(76,80,82),9,r,frame=(150,144,130));out('zkb_fcrm',a)
    a=fa((140,136,128));d=noise(n,40)*4+noise(n,8)*3;sx=np.repeat(np.clip(noise(n,5)[:1],0,None),n,0);a+=(d-np.clip(noise(n,90)*7,0,12)-sx*7*(.4+.6*np.mod(Y_,n/4)/(n/4)))[...,None];t=np.mod(Y_/n*4+.5-.17,1);w=np.abs(np.mod(X_/n*3,1)-.5)<.13;a-=(w*np.clip(1-t/.42,0,1)*(t<.42)*(12+noise(n,3)*7))[...,None];win(a,3,4,0,1,.26,.34,(66,66,64),5,r);out('zkb_fold',a,2,2)      # 콘크리트 벽: 넓은 얼룩은 약하게, 창 아래로 흐른 물때만
    a=fa((186,150,140));ln(a,36,60,.92,1);win(a,8,7,0,1,.62,.52,(70,80,92),9,r,frame=(216,206,200));out('zkb_fpnk',a)
    a=fa((198,200,200));ln(a,16,24,.9,1);z=np.mod(Y_/n*6,1);w=(z>.30)&(z<.80);a[w]=(np.array((92,116,130),'f4')+((np.sin(X_/n*2*np.pi*3)+noise(n,90))*12+(z-.5)*30)[...,None])[w];a[w&(np.mod(X_,n/8)<5)]=(150,154,156);out('zkb_frib',a)
    # 노란 바위 돋을새김 벽(모형에서도 울퉁불퉁하게 함)
    p=r.uniform(0,n,(90,2));best=np.full((n,n),1e9);sec=best.copy();idx=np.zeros((n,n),int)
    for i,(u,v) in enumerate(p):
        dx=np.abs(X_-u);dx=np.minimum(dx,n-dx);dy=np.abs(Y_-v);dy=np.minimum(dy,n-dy);d=np.hypot(dx,dy*1.2);m=d<best;sec=np.where(m,best,np.minimum(sec,d));best=np.where(m,d,best);idx[m]=i
    a=fa((214,184,104))+(r.normal(0,14,90)[idx]+noise(n,20)*8)[...,None];a*=np.clip(.55+(sec-best)/60,.55,1.08)[...,None];out('zkb_frok',a,3,2)
    a=fa((232,233,232));ln(a,8,1,.72,3);out('zkb_fhor',a,1.5)
    a=fa((20,22,26));ln(a,10,10,1.6,2);out('zkb_fscr',a,1)
    a=fa((238,238,234));out('zkb_fplain',a,1.5)
def atlas():
    im=Image.new('RGB',(W,H),(236,236,234));d=ImageDraw.Draw(im)
    def bg(k,c):x,y,w,h=PX[k];d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    ink=lambda c:K if c[0]*.3+c[1]*.6+c[2]*.1>150 else WH
    def sign(k,c,t,f=None,s=54,sub=None):
        x,y,w,h=bg(k,c);f=f or ink(c)
        while s*len(t)*.98>w-14 and s>12 and any(ord(q)>255 for q in t):s-=2
        bold(d,(x+w//2,y+h*(.5 if not sub else .38)),t,s,f,'mm',max(1,s//28))
        if sub:text(d,(x+w//2,y+h*.78),sub,max(14,int(s*.36)),f,'mm')
    R_,BL,GR,YL,BK,OR,PK,TL,CR=(186,24,32),(26,74,160),(24,120,70),(250,206,30),(28,26,28),(232,112,30),(222,70,130),(20,130,140),(240,232,212)
    L=[('居酒屋 とまり木',(92,40,24)),('焼肉 ほむら',R_),('カラオケ うたまる',PK),('ラーメン 灯火軒',YL),('麺処 こだま',(190,120,30)),('質・買取 ふくろう',YL),('くすりの みどり屋',CR),('まんが喫茶 ゆめや',BL),('串揚げ ともしび',(60,40,36)),('ダーツ・ビリヤード',BK),('お好み焼 はなふぶき',OR),('Bar MOONRISE',BK),('ステーキ 牧場の丘',(120,30,24)),('寿司 なみのり',(236,236,232)),('カレーの こもれび',YL),('コンタクト ひとみ堂',(236,240,244)),('立呑み ひとやすみ',(230,220,190)),('喫茶 やまびこ',(24,96,90))]
    for i,(t,c) in enumerate(L):sign(f's{i}',c,t,(R_ if c in(YL,(236,236,232)) else GR if t.startswith('くすり') else BL if t.startswith('コン') else None),52)
    for i,(t,c) in enumerate((('居酒屋',R_),('カラオケ',PK),('ラーメン',(236,236,230)),('質買取',OR),('薬・化粧品',CR),('まんが喫茶',BL),('焼肉食べ放題',BK),('個室居酒屋',(92,40,24)),('靴とかばん',BL),('ゲーム',R_),('水炊き・鍋',(30,60,50)),('二十四時間',YL))):
        x,y,w,h=bg(f'v{i}',c);s=min(118,int((h-36)/len(t)));o=(h-s*len(t))/2;[bold(d,(x+w//2,y+o+s*(q_+.5)),q,int(s*.86),R_ if c==YL or i==2 else GR if i==4 else ink(c),'mm',3) for q_,q in enumerate(t)]
    for i,(t,s,c) in enumerate((('焼鳥','3F',R_),('BAR','6F',BK),('麻雀','4F',GR),('鍋','2F',(120,30,24)),('歌','5F',PK),('質','2F',YL),('寿司','B1',(236,236,232)),('整体','7F',TL),('串','3F',(92,40,24)),('酒','4F',BL),('漫画','5F',OR),('餃子','2F',YL),('焼肉','8F',R_),('美容','6F',(236,214,222)),('DARTS','7F',BK),('珈琲','2F',(70,46,34)),('占い','5F',(70,40,110)),('眼鏡','3F',(236,240,244)),('天ぷら','B1',CR),('英会話','6F',BL),('旅','4F',TL),('蕎麦','1F',(40,40,60)),('肉','9F',(150,20,30)),('歯科','8F',(236,244,244)))):
        x,y,w,h=bg(f'b{i}',c);f=R_ if c in(YL,(236,236,232)) else ink(c);L_=len(t);bold(d,(x+w//2,y+h*.42),t,96 if L_==1 else 64 if L_==2 else 42 if t!='DARTS' else 34,f,'mm',2);d.line([x+16,y+h*.72,x+w-16,y+h*.72],fill=f,width=2);text(d,(x+w//2,y+h*.84),s,30,f,'mm')
    r=np.random.default_rng(7)
    def blobs(x,y,w,h,c,m,a0,a1):
        for q in range(m):a=int(r.integers(a0,a1));cx=int(x+r.integers(a,w-a));cy=int(y+r.integers(a,h-a));e=tuple(int(v) for v in np.clip(np.array(c)+r.integers(-80,70,3),0,255));d.ellipse([cx-a,cy-a,cx+a,cy+a],fill=e)
    for i,(t,s,c) in enumerate((('KOHAKU','夜の香り',(24,28,40)),('みずいろ旅行','週末は海へ',(206,220,224)),('冬の市','十二月',(210,60,70)),('ひだまり紅茶','レモンの午後',(244,214,90)),('星空シネマ','今夜の一本',(40,30,80)),('こもれび','石けんと花',(180,214,190)))):x,y,w,h=bg(f'a{i}',c);blobs(x+4,y+110,w-8,h-120,c,9,16,50);bold(d,(x+w//2,y+44),t,34,ink(c),'mm',1);text(d,(x+w//2,y+86),s,22,ink(c),'mm')
    def dishes(x,y,w,h,nx,ny,price=True):
        cw,ch=w/nx,h/ny
        for i in range(nx):
            for j in range(ny):
                cx,cy=x+cw*(i+.5),y+ch*(j+.42);a=min(cw,ch)*.34;d.ellipse([cx-a*1.2,cy-a*.8,cx+a*1.2,cy+a*.8],fill=(244,242,236),outline=(120,110,100));e=[(150,84,40),(200,130,50),(190,60,40),(120,140,60),(226,190,120),(96,60,40)][int(r.integers(6))];d.ellipse([cx-a*.9,cy-a*.56,cx+a*.9,cy+a*.56],fill=e)
                for q in range(5):u,v=r.uniform(-.6,.6)*a,r.uniform(-.35,.35)*a;d.ellipse([cx+u-a*.16,cy+v-a*.12,cx+u+a*.16,cy+v+a*.12],fill=tuple(int(np.clip(k+r.integers(-50,60),0,255)) for k in e))
                if price:text(d,(cx,y+ch*(j+.88)),str(int(r.integers(4,15))*100-20)+'円',max(13,int(ch*.16)),(180,30,30),'mm')
    for i,(t,c) in enumerate((('本日のおすすめ',(250,244,220)),('お品書き',(40,34,30)),('昼の定食',YL),('飲み放題',(170,26,30)))):
        x,y,w,h=bg(f'm{i}',c);bold(d,(x+w//2,y+34),t,30,ink(c),'mm',1);d.rectangle([x+10,y+62,x+w-10,y+h-10],fill=(252,248,236));dishes(x+12,y+64,w-24,h-76,2,3)
    for k,c,t,s in(('g0',(20,40,90),'SORAIRO','夜をあるく'),('g1',(238,200,210),'はるのえき','やさしい色のまいにち'),('g2',PK,'冬のいろどり','まつげとくちびる'),('g3',(28,28,34),'星空シネマ','今夜の一本'),('g4',(240,236,226),'みどり屋','二階も営業中'),('g5',R_,'うたまる','朝まで歌おう')):
        x,y,w,h=bg(k,c);blobs(x+4,y+int(h*.40),w-8,int(h*.58),c,16,20,int(h*.24));bold(d,(x+w//2,y+h*.18),t,min(84,int(w/len(t)*.8)),ink(c),'mm',3);text(d,(x+w//2,y+h*.34),s,32,ink(c),'mm')
    x,y,w,h=bg('dir',(34,60,50));d.rectangle([x+10,y+10,x+w-190,y+54],fill=(230,234,230));text(d,(x+24,y+32),'館内のごあんない',26,K,'lm')
    for i,t in enumerate(('9F 食堂街','8F 本と文具','7F 催し','6F 登山','5F 運動用品','4F くつ','3F かばん','2F 婦人','1F 案内','B1 食品')):text(d,(x+24,y+78+i*34),t,24,(220,236,226),'lm');d.line([x+14,y+94+i*34,x+w-200,y+94+i*34],fill=(80,110,96))
    d.rectangle([x+w-176,y+10,x+w-10,y+h-10],fill=(200,40,50));blobs(x+w-172,y+130,160,280,(60,80,170),8,16,46);bold(d,(x+w-93,y+60),'冬の靴',44,WH,'mm',1)
    x,y,w,h=bg('arch',(196,20,30));bold(d,(x+w//2,y+h//2-2),'歌舞伎町一番街',120,WH,'mm',5);d.rectangle([x+6,y+6,x+w-7,y+h-7],outline=(255,206,120),width=5)
    sign('game',(200,24,34),'GAME ひろば',WH,64);x,y,w,h=bg('gate',(200,24,34));d.ellipse([x+30,y+16,x+w-30,y+190],fill=(170,14,24),outline=WH,width=5);d.polygon([(x+110,y+60),(x+110,y+146),(x+196,y+103)],fill=WH);bold(d,(x+w//2,y+244),'GAME',66,WH,'mm',3)
    x,y,w,h=bg('road',(34,34,36));[bold(d,(x+w//2,y+80+i*112),q,92,(226,226,224),'mm',2) for i,q in enumerate('ROAD')]
    x,y,w,h=bg('drug',(30,72,140));bold(d,(x+w//2,y+100),'薬',150,WH,'mm',5);text(d,(x+w//2,y+208),'みどり屋 薬局',34,WH,'mm')
    sign('shoe',(20,120,130),'靴のあしあと  SHOES',WH,66);sign('sale',R_,'歳末 靴の大市',WH,64);sign('sub',(28,60,130),'地下街入口  Underground Mall',WH,38);sign('ban',(210,30,36),'路上禁煙',WH,60);sign('banner',(240,214,40),'駐輪禁止',R_,44)
    x,y,w,h=bg('namako',(236,236,232))
    t=Image.new('RGB',(w,h),(236,236,232));e_=ImageDraw.Draw(t);[e_.line([i*48,0 if e>0 else h,i*48+h,h if e>0 else 0],fill=(30,30,34),width=9) for i in range(-6,16) for e in(1,-1)];im.paste(t,(x,y))
    x,y,w,h=bg('yen',YL);bold(d,(x+w//2,y+74),'なんでも安い 夜の市',74,R_,'mm',3);d.rectangle([x+12,y+128,x+w-12,y+h-12],fill=R_);bold(d,(x+w//2,y+178),'お菓子 化粧品 家電 衣類',52,YL,'mm',2)
    x,y,w,h=bg('map',(236,232,220))
    for i in range(26):a,b=x+r.integers(0,w-60),y+r.integers(30,h-50);d.rectangle([a,b,a+r.integers(20,60),b+r.integers(16,46)],fill=[(206,196,180),(186,206,186),(200,200,214)][i%3],outline=(150,146,140))
    text(d,(x+10,y+16),'周辺案内図',24,K);sign('park',(30,80,180),'P',WH,130);x,y,w,h=bg('one',(200,30,40));d.rectangle([x+30,y+64,x+w-30,y+96],fill=WH)
    x,y,w,h=bg('lan',(206,30,34));d.rectangle([x-2,y-2,x+w+1,y+12],fill=K);d.rectangle([x-2,y+h-12,x+w+1,y+h+1],fill=K);bold(d,(x+w//2,y+h//2),'酒',50,K,'mm',2);[d.line([x,y+14+i*12,x+w,y+14+i*12],fill=(170,20,26)) for i in range(8)]
    x,y,w,h=bg('goods',(120,30,30))                                              # 상자와 봉지가 쌓인 진열(색 조각)
    for j in range(6):
        u=0
        while u<w-30:q=int(r.integers(18,52));e=tuple(int(v) for v in r.integers(40,250,3));d.rectangle([x+u,y+6+j*56,x+min(u+q,w),y+52+j*56],fill=e);d.rectangle([x+u+4,y+18+j*56,x+min(u+q-4,w),y+28+j*56],fill=(245,240,230));u+=q+2
    x,y,w,h=bg('menu2',(60,30,20));dishes(x,y,w,h,4,2)
    for k,c in(('win0',(214,190,150)),('win1',(204,208,210))):                       # 가게 안: 선반과 물건, 천장 불빛
        x,y,w,h=bg(k,c);d.rectangle([x,y,x+w,y+30],fill=(238,234,224));[d.rectangle([x+q,y+8,x+q+70,y+14],fill=(255,254,246)) for q in range(20,w-70,110)]
        for q in range(6,w-60,122):
            d.rectangle([x+q,y+56,x+q+110,y+h],fill=tuple(int(v*.72) for v in c))
            for j in range(5):
                yy=y+62+j*36;u=4
                while u<96:e=int(r.integers(7,20));f=tuple(int(v) for v in np.clip(np.array(c)*.8+r.normal(0,46,3),20,240));hh=int(r.integers(14,28));d.rectangle([x+q+u,yy+28-hh,x+q+min(u+e,106),yy+28],fill=f);u+=e+2
                d.rectangle([x+q,yy+29,x+q+110,yy+32],fill=(120,110,100))
    sign('pc',(240,240,238),'大画面で見る 冬の景色',BL,48);im.save(O+'z_kabukist_atlas.png')
if __name__=='__main__':misc();facades();atlas()
