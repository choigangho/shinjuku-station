"""동쪽 출구 지상 구역의 그림. 모두 새로 그린 것이고 사진을 잘라 쓰지 않음. 광고와 가게 이름은 지어낸 것. 재료 그림 일부는 westground의 것을 함께 쓴다."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D,D+'/../westground']
import numpy as np,importlib.util
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from zeg_atlas import W,H,AO
sp=importlib.util.spec_from_file_location('wt',D+'/../westground/tex.py');wt=importlib.util.module_from_spec(sp);sp.loader.exec_module(wt);grid=wt.grid
n=1024;WH=(250,250,250);K=(26,26,28);NV=(28,58,140);GRN=(20,120,70)
def misc():
    nrm('zeg_pave_n',-grid('zeg_pave',(156,155,152),12,24,(118,116,112),4,6,1024,.5,2,31),.8);grid('zeg_wb',(226,225,220),5,14,(186,184,178),5,5,1024,.5,3,33);grid('zeg_plz',(172,170,165),4,4,(140,137,131),5,4,1024,0.,3,32)
    # 바닥 그림: 색 조각을 이어 붙인 지어낸 무늬. 한 장이 16m
    r=np.random.default_rng(5);p=r.uniform(0,n,(150,2));y,x=np.mgrid[0:n,0:n];best=np.full((n,n),1e9);idx=np.zeros((n,n),int)
    for i,(a,b) in enumerate(p):
        d=np.abs(x-a)*1.25+np.abs(y-b)+.45*np.abs(x-a+y-b);m=d<best;best[m]=d[m];idx[m]=i
    C=np.array([(206,92,88),(232,196,92),(92,150,190),(120,172,140),(226,222,214),(70,78,98),(214,150,170),(186,186,184),(226,222,214)],'f4');a=C[r.integers(0,9,150)][idx]+(noise(n,2)*5+noise(n,50)*4)[...,None];e=np.zeros((n,n),bool);e[1:]|=idx[1:]!=idx[:-1];e[:,1:]|=idx[:,1:]!=idx[:,:-1];a[e]*=.8;save('zeg_art',a)
def fa(name,wall):return np.zeros((n,n,3),'f4')+np.array(wall,'f4')
def win(a,nx,ny,z0,z1,ww,wh,c,var,rng,x0=0.,x1=1.):
    """세로 z0~z1(아래가 0), 가로 x0~x1에 창을 줄지어 그림"""
    y,x=np.mgrid[0:n,0:n];z=1-(y+.5)/n;u=((x+.5)/n-x0)/(x1-x0)*nx;v=(z-z0)/(z1-z0)*ny;ok=(u>=0)&(u<nx)&(v>=0)&(v<ny);q=ok&(np.abs(np.mod(u,1)-.5)<ww/2)&(np.abs(np.mod(v,1)-.5)<wh/2);t=rng.normal(0,1,(ny,nx))[np.clip(v,0,ny-1).astype(int),np.clip(u,0,nx-1).astype(int)];a[q]=(np.array(c,'f4')+(t*var)[...,None])[q]
def facades():
    r=np.random.default_rng(9);ns=lambda a,s=2:a+(noise(n,60)*s)[...,None]
    def out(name,a):save(name,ns(a))
    a=fa(0,(196,184,164));win(a,5,9,.42,.97,.98,.46,(74,84,98),9,r);a[int(n*.58):int(n*.76)]=(38,44,66);win(a,9,3,.24,.42,.92,.84,(52,60,84),6,r);win(a,6,4,.02,.24,.90,.86,(60,150,146),16,r);out('zeg_f813',a)       # 살구색 띠와 남색 띠, 아래는 초록 창
    a=fa(0,(58,30,40));win(a,10,10,.12,.98,.60,.72,(34,36,48),6,r)
    for i in range(10):y0=int(n*(.02+i*.086));c=[(150,30,44),(40,70,140),(196,196,198),(170,40,60),(30,60,60)][i%5];a[y0+8:y0+66,int(n*.30):int(n*.44)]=c;a[y0+20:y0+30,int(n*.32):int(n*.42)]=(236,232,226)
    out('zeg_f3135',a)
    a=fa(0,(206,208,210));y,x=np.mgrid[0:n,0:n];a[(np.mod(y,n/16)<2)|(np.mod(x,n/8)<2)]*=.84;win(a,10,1,.10,.15,.9,.9,(70,78,90),6,r);out('zeg_f751',a)                                                  # 창이 거의 없는 밝은 판
    a=fa(0,(196,204,210));win(a,8,11,.02,.98,.90,.86,(46,96,142),14,r);out('zeg_f2450',a)
    a=fa(0,(150,152,156));win(a,7,14,.04,.97,.74,.52,(66,80,98),8,r);a[:,:int(n*.10)]=(112,116,122);out('zeg_f1292',a)
    a=fa(0,(216,220,222));win(a,10,12,.04,.97,.84,.72,(120,160,186),12,r);out('zeg_f1587',a)
    a=fa(0,(170,184,192));win(a,9,15,.03,.98,.92,.80,(84,122,146),13,r);out('zeg_f944',a)
    a=fa(0,(122,106,90));win(a,8,10,.06,.96,1.,.44,(46,44,44),4,r);out('zeg_f1863',a)
    a=fa(0,(202,196,186));win(a,9,11,.10,.96,.42,.42,(80,84,90),6,r,.55,1.);out('zeg_f1550',a)
    a=fa(0,(226,230,232));win(a,10,14,.05,.98,.80,.70,(140,176,202),14,r);out('zeg_f455',a);a=fa(0,(222,228,232));win(a,18,15,.03,.98,.62,.88,(96,138,178),14,r);out('zeg_f379',a)
def atlas():
    im=Image.new('RGB',(W,H),(236,236,234));d=ImageDraw.Draw(im);B=lambda k:[round(q) for q in(AO[k][0]*W,AO[k][1]*H,(AO[k][2]-AO[k][0])*W,(AO[k][3]-AO[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def sign(k,c,t,f=WH,s=64,sub=None):
        x,y,w,h=bg(k,c);bold(d,(x+w//2,y+h*(.5 if not sub else .40)),t,s,f,'mm',2)
        if sub:text(d,(x+w//2,y+h*.80),sub,int(s*.42),f,'mm')
    sign('sta',(214,216,214),'新宿駅',(24,132,78),150,None);sign('east',(230,231,229),'新宿駅 東口',(24,110,70),62);sign('ceast',(230,231,229),'新宿駅 中央東口',(24,110,70),62);sign('gate',(24,104,64),'改札口  Tickets',WH,56);sign('estore',(66,62,59),'駅 ビ ル',(120,205,255),78)
    for k,c,t,s in(('bb0',(236,214,222),'はるのえき','やさしい色のまいにち'),('bb1',(30,40,70),'SORAIRO','夜をあるく'),('bb2',(244,214,90),'レモンの午後','ひだまり紅茶'),('bb3',(24,120,130),'みずいろ旅行','週末は海へ')):
        x,y,w,h=bg(k,c);r=np.random.default_rng(len(t)*7+w);F=WH if sum(c)<360 else K
        for q in range(12):a=int(r.integers(24,86));cx=x+r.integers(a,w-a);cy=y+r.integers(int(h*.45),h-20);e=tuple(int(v) for v in np.clip(np.array(c)+r.integers(-80,60,3),0,255));d.ellipse([cx-a,max(y+int(h*.42),cy-a),cx+a,min(y+h,cy+a)],fill=e)
        bold(d,(x+w//2,y+h*.18),t,(74 if w>510 else 62) if h>300 else 56,F,'mm',3);text(d,(x+w//2,y+h*(.34 if h>300 else .41)),s,34 if h>300 else 26,F,'mm')
    sign('cam',(176,24,36),'カメラの ひかり堂',WH,84);sign('cam2',(250,212,40),'カメラ・時計・家電 ひかり堂',(170,20,30),62);sign('den',(214,216,218),'でんき あおぞら館',(196,30,34),92);sign('meg',(240,242,244),'めがねの ふくろう',(30,70,150),66);sign('soap',(70,168,158),'石けんと花の店 こもれび',WH,58);sign('noir',(48,52,66),'NOIRE',WH,96);sign('nova',(236,234,230),'スタジオ 星空',(40,60,130),66)
    for k,c,t in(('s0',(190,120,30),'麺処 こだま'),('s1',(244,240,226),'くすりの みどり屋'),('s2',(24,96,90),'喫茶 やまびこ'),('s3',(180,30,40),'カラオケ うたまる'),('s4',(30,60,140),'靴のあしあと'),('s5',(238,238,236),'書店 栞'),('s6',(60,40,36),'焼鳥 ともしび'),('s7',(230,110,130),'甘味 はなふぶき')):sign(k,c,t,K if sum(c)>600 else WH,42)
    for k,c,t in(('v0',(170,26,44),'新宿東口店'),('v1',(24,70,150),'時計・カメラ'),('v2',(240,240,238),'春の新生活'),('v3',(28,120,84),'七階食堂街'),('v4',(34,34,44),'夜景の見える席')):
        x,y,w,h=bg(k,c);s=min(110,int((h-40)/len(t)));[bold(d,(x+w//2,y+24+s*(i+.5)),q,int(s*.84),K if sum(c)>600 else WH,'mm',2) for i,q in enumerate(t)]
    x,y,w,h=bg('ten',(40,30,40))
    for i,(t,c) in enumerate((('8F 食堂',(190,60,40)),('7F 書籍',(60,90,150)),('6F 玩具',(220,170,40)),('5F 家具',(90,130,90)),('4F 時計',(60,60,120)),('3F 音響',(170,40,60)),('2F 携帯',(230,230,230)),('1F 写真',(40,130,150)))):d.rectangle([x+8,y+8+i*86,x+w-8,y+86+i*86],fill=c);bold(d,(x+w//2,y+46+i*86),t,42,K if sum(c)>600 else WH,'mm',1)
    for i,(k,c,t,s) in enumerate((('a0',(24,28,40),'KOHAKU','夜の香り'),('a1',(206,220,224),'みずいろ旅行','週末は海へ'),('a2',(222,206,190),'あさひ堂','秋の菓子'),('a3',(210,60,70),'冬の市','12月')) ):
        x,y,w,h=bg(k,c);r=np.random.default_rng(i+20);F=K if sum(c)>560 else WH
        for q in range(6):a=int(r.integers(24,64));cx=x+r.integers(44,w-44);cy=y+r.integers(150,h-50);e=tuple(int(v) for v in np.clip(np.array(c)+r.integers(-60,70,3),0,255));d.ellipse([cx-a,max(y+118,cy-a),cx+a,min(y+h,cy+a)],fill=e)
        bold(d,(x+w//2,y+50),t,36,F,'mm',1);text(d,(x+w//2,y+94),s,24,F,'mm')
    x,y,w,h=bg('map',(236,232,220));r=np.random.default_rng(4)
    for i in range(26):a,b=x+r.integers(0,w-60),y+r.integers(30,h-50);d.rectangle([a,b,a+r.integers(20,60),b+r.integers(16,46)],fill=[(206,196,180),(186,206,186),(200,200,214)][i%3],outline=(150,146,140))
    text(d,(x+10,y+16),'周辺案内図',24,K);x,y,w,h=bg('stairs',(40,42,44));bold(d,(x+24,y+45),'地下鉄・各線',44,WH);text(d,(x+24,y+98),'Subway / Railway Lines',28,WH);arrow(d,x+430,y+h//2,46,270,(246,184,30))
    sign('long',(30,46,112),'東口ひろば 冬の市',WH,58);sign('closed',(250,214,60),'閉 鎖 中',K,48);sign('smok',(196,40,40),'路上禁煙',WH,46);sign('park',(30,80,180),'P',WH,130);sign('plaza',(28,90,70),'広場',WH,60);x,y,w,h=bg('one',(200,30,40));d.ellipse([x+4,y+4,x+w-4,y+h-4],fill=(200,30,40));d.rectangle([x+30,y+64,x+w-30,y+96],fill=WH);im.save(O+'z_eastground_atlas.png')
if __name__=='__main__':misc();facades();atlas()
