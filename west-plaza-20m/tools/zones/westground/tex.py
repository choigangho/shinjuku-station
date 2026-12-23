"""서쪽 출구 지상 구역의 그림. 모두 새로 그린 것이고 사진을 잘라 쓰지 않음. 광고와 가게 이름은 지어낸 것."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
from tex3 import land
from zg_atlas import W,H,AO
def cobble(n=2048):
    """지름 4.4m 동심원으로 깐 네모 돌과 그 사이의 격자 돌. 한 장이 4.4m"""
    y,x=(np.mgrid[0:n,0:n]+.5)/n*4.4-2.2;r=np.hypot(x,y);th=np.arctan2(y,x);rng=np.random.default_rng(2);a=np.zeros((n,n,3),'f4');h=.125
    k=np.floor(r/h).astype(int);cnt=np.maximum(4,np.round(2*np.pi*(k+.5)));u=(th/(2*np.pi)+.5)*cnt+k*.37;i=np.floor(u).astype(int)%cnt.astype(int);fr=np.minimum(np.mod(r/h,1),1-np.mod(r/h,1))*h;fu=np.minimum(np.mod(u,1),1-np.mod(u,1))*2*np.pi*r/cnt;d1=np.minimum(fr,fu)
    X=(x+y)/2**.5;Y=(x-y)/2**.5;g=.137;gi=np.floor(X/g).astype(int);gj=np.floor(Y/g).astype(int);d2=np.minimum(np.minimum(np.mod(X/g,1),1-np.mod(X/g,1)),np.minimum(np.mod(Y/g,1),1-np.mod(Y/g,1)))*g
    c=r<2.125;t=rng.normal(0,1,4096);t1=t[(k*211+i)%4096];t2=t[(gi*37+gj*101)%4096]
    base=np.array([150,147,141.]);out=np.array([134,122,113.]);rg=np.isin(k,[16]);a[:]=out+(t2*7)[...,None];q=base+(t1*8)[...,None];q[rg]=np.array([128,116,108.])+(t1[rg]*6)[:,None];a[c]=q[c]
    d=np.where(c,d1,d2);d=np.where(np.abs(r-2.125)<.012,0,d);m=np.clip((.0085-d)/.005,0,1);m=G(m,.7);a+=(noise(n,1.2)*4+noise(n,60)*3)[...,None];a=a*(1-m[...,None])+np.array([66,62,58.])*m[...,None];save('zg_cob',a);nrm('zg_cob_n',-m*.9,1.)
def grid(name,base,nx,ny,joint,jw,var,n=1024,run=0.,mott=2.,seed=1):
    r=np.random.default_rng(seed);y,x=np.mgrid[0:n,0:n];j=y*ny//n;u=np.mod(x/n*nx+np.mod(j*run,1.),nx);i=u.astype(int)%nx;t=r.normal(0,1,(ny,nx));a=np.zeros((n,n,3),'f4')+np.array(base,'f4')+(t[j,i]*var)[...,None]+(noise(n,60)*mott+noise(n,7)*mott*.5+noise(n,1)*1.5)[...,None]
    fu=np.mod(u,1.)*n/nx;fv=np.mod(y/n*ny,1.)*n/ny;d=np.minimum(np.minimum(fu,n/nx-fu),np.minimum(fv,n/ny-fv));m=np.clip(jw/2+.6-d,0,1)[...,None];save(name,a*(1-m)+np.array(joint,'f4')*m);return m[...,0]
def orange():
    """돌기가 줄지어 있는 주황 타일. 아래는 주황, 위로 갈수록 흰색. 가로 7.2m, 세로 전체 높이"""
    h,w=4096,512;v=(np.arange(h)+.5)/h;z=1-v;rows=52;jj=np.floor(z*rows);fj=z*rows-jj;cu=(np.arange(w)+.5)/w*6
    t=np.clip((jj/rows-.42)/.50,0,1);o=np.array([204,98,50.]);wh=np.array([222,214,206.]);a=(o*(1-t[:,None])+wh*t[:,None])[:,None]+np.zeros((h,w,3),'f4')
    r=np.random.default_rng(3);a+=(r.normal(0,4,(rows,6))[jj.astype(int)][:,cu.astype(int)])[...,None]
    fu=np.mod(cu*2,1.);tri=(np.abs(fu[None]-.5)*2<(1-(fj[:,None]-.18)/.62))&(fj[:,None]>.18)&(fj[:,None]<.80)&((jj%3==1)[:,None]);a[tri]*=.90;a[np.roll(tri,3,1)&~tri]*=.80
    a[(fj<.05)]*=.78;a[:,np.mod(cu,1)<.02]*=.80;Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+'zg_orange.png')
    n=1024;m=grid('zg_orgp',(198,92,46),4,5,(150,70,38),4,4,n,0.,2.,4)
def facades():
    r=np.random.default_rng(6);n=1024
    def f(name,wall,win,nx,ny,ww,wh,var,joint=None):
        a=np.zeros((n,n,3),'f4')+np.array(wall,'f4');y,x=np.mgrid[0:n,0:n];u=x/n*nx;v=y/n*ny;q=(np.abs(np.mod(u,1)-.5)<ww/2)&(np.abs(np.mod(v,1)-.5)<wh/2);t=r.normal(0,1,(ny,nx))[v.astype(int),u.astype(int)];c=np.array(win,'f4')+(t*var)[...,None];a[q]=c[q];e=(np.abs(np.mod(v,1)-.5)>.47);a[e]*=.86;a+=(noise(n,50)*2)[...,None];save(name,a)
    f('zg_b0',(150,154,158),(62,74,88),6,6,.86,.52,9);f('zg_b1',(178,170,158),(66,70,76),6,6,.55,.48,8);f('zg_b2',(92,108,124),(70,92,114),8,6,.90,.74,7);f('zg_b3',(176,177,175),(58,64,70),4,6,.94,.42,7);f('zg_b4',(120,112,104),(50,52,56),6,6,.60,.50,8)
    # 고치 모양 건물: 흰 띠가 엇갈린 그물
    y,x=np.mgrid[0:n,0:n]/n;g=np.array([104,126,146.])+(noise(n,80)*5)[...,None]*np.ones(3);v=np.mod(y*12,1);g[v<.14]*=.82;a=g
    for s in(1,-1):
        for k,wd in((3,.055),(6,.022)):d=np.abs(np.mod(x*k+s*y*k*.55+.08*np.sin(y*12.566)*s,1)-.5);a=np.where((d<wd)[...,None],np.array([190,198,206.]),a)
    save('zg_coc',a)
    # 북쪽의 흰 건물: 위는 세로 창, 가운데는 민 벽, 아래는 남색 띠. 세로 한 장이 건물 높이
    a=np.zeros((n,n,3),'f4')+np.array([212,214,216.]);z=1-(np.arange(n)+.5)/n;u=np.mod(np.arange(n)/n*8,1);w=(np.abs(u-.5)<.27)[None]&((z>.50)&(z<.93))[:,None];a[w]=(74,82,92);a[(np.mod(z*16,1)<.03)]*=.92;a[(z>.205)&(z<.30)]=(34,44,104);a[(z<.19)]=(120,122,124);b=(z<.17)[:,None]&(np.abs(np.mod(u*1,1)-.5)<.42)[None];a[b]=(70,76,80);save('zg_nb',a+(noise(n,40)*1.5)[...,None])
def misc():
    n=1024;a=np.array([112,111,110.])+(noise(n,1.1)*8+noise(n,3)*4+noise(n,70)*5)[...,None];save('zg_asph',a);nrm('zg_asph_n',noise(n,1.3)*.4,1.)
    a=np.array([142,88,76.])+(noise(n,1.1)*8+noise(n,3)*4+noise(n,60)*6)[...,None];save('zg_red',a)
    nrm('zg_slab_n',-grid('zg_slab',(166,157,143),10,10,(112,104,94),5,5,1024,.0,3,3),1.);grid('zg_tilef',(158,158,155),12,12,(110,110,108),4,5,1024,0.,3,5);grid('zg_wpan',(214,215,212),6,6,(158,160,160),4,3,1024,0.,2,7);grid('zg_hall',(214,196,158),8,8,(170,152,120),4,5,1024,0.,2.5,8)
    # 난간 벽: 쪼갠 돌을 쌓은 면
    grid('zg_rail',(156,148,138),5,9,(96,88,80),6,12,1024,.5,6,9)
    r=np.random.default_rng(7);nx,ny=24,48;y,x=np.mgrid[0:n,0:n];j=y*ny//n;u=np.mod(x/n*nx+j*.5,nx);C=np.array([(112,72,56),(136,92,70),(92,62,52),(152,116,92),(84,66,60)],'f4')[r.integers(0,5,(ny,nx))];a=C[j,u.astype(int)%nx]+(noise(n,1.2)*7)[...,None];m=(np.mod(u,1)<.07)|(np.mod(y/n*ny,1)<.13);a[m]=(120,108,98);save('zg_brick',a)
    # 잎: 크고 작은 얼룩을 겹침
    a=np.zeros((n,n,3),'f4')+np.array([44,58,30.]);v=noise(n,5);w=noise(n,2.2);a+=np.clip(v,-1.5,2)[...,None]*np.array([17,21,10.])+np.clip(w,-1.5,2.2)[...,None]*np.array([15,19,8.])+(noise(n,40)*5)[...,None];save('zg_leaf',a)
    f=noise(n,4)>.55;a[f]=np.array([176,70,92.])+(noise(n,2)[f]*22)[:,None];save('zg_flower',a);grid('zg_pool',(158,198,204),16,16,(138,178,186),3,4,1024,0.,4,11)
    # 흐린 하늘: 세로가 천정에서 지평선까지
    v=np.linspace(0,1,512)[:,None];b=G(np.random.default_rng(8).standard_normal((512,1024)),(18,60),mode=('nearest','wrap'));b/=b.std();a=(np.array([200,210,222.])*(1-v)+np.array([228,231,233.])*v)[:,None]+(b*4.5*(1-v*.6))[...,None];save('zg_sky',np.broadcast_to(a,(512,1024,3)))
def atlas():
    im=Image.new('RGB',(W,H),(236,236,234));d=ImageDraw.Draw(im);K=(26,26,28);WH=(250,250,250);NV=(28,58,140);Y=(246,184,30)
    B=lambda k:[round(q) for q in(AO[k][0]*W,AO[k][1]*H,(AO[k][2]-AO[k][0])*W,(AO[k][3]-AO[k][1])*H)]
    def bg(k,c):x,y,w,h=B(k);d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    for k,big in(('west',1),('west2',0)):
        x,y,w,h=bg(k,(226,228,226))
        for j in range(5):
            d.line([x,y+j*60,x+w,y+j*60],fill=(196,200,198),width=3)
            for i in range(9):d.line([x+i*180+(j%2)*90,y+j*60,x+i*180+(j%2)*90,y+j*60+60],fill=(196,200,198),width=3)
        (bold(d,(x+90,y+h*.45),'小田急線',120,NV,'lm',3),bold(d,(x+660,y+h*.42),'新宿駅',200,NV,'lm',4)) if big else bold(d,(x+w//2,y+h*.42),'新宿駅西口',124,NV,'mm',3);text(d,(x+w//2+(210 if big else 0),y+h*(.84 if big else .80)),'Shinjuku Station' if big else 'Shinjuku Sta. West Exit',62 if big else 42,NV,'mm')
    x,y,w,h=bg('gate',(70,74,76));bold(d,(x+40,y+42),'小田急線',46,WH);bold(d,(x+820,y+42),'新宿駅 西口 地上',46,WH);text(d,(x+820,y+92),'Shinjuku Station West Gate (Ground Level)',26,WH);text(d,(x+40,y+92),'Odakyu Line',26,WH)
    for k,c,t in(('ban0',(34,44,132),'北国物産展'),('ban1',(176,34,40),'夏の贈りもの'),('ban2',(28,128,92),'屋上ひろば')):
        x,y,w,h=bg(k,c);[bold(d,(x+w//2,y+90+i*118),q,96,WH,'mm',2) for i,q in enumerate(t)];d.rectangle([x+20,y+h-150,x+w-20,y+h-144],fill=WH);text(d,(x+w//2,y+h-90),'開催中',44,WH,'mm')
    for i,(k,c,t,s) in enumerate((('a0',(24,28,40),'KOHAKU','夜の香り'),('a1',(206,220,224),'みずいろ旅行','週末は海へ'),('a2',(222,206,190),'あさひ堂','秋の菓子'))):
        x,y,w,h=bg(k,c);r=np.random.default_rng(i);F=WH if i==0 else K
        for q in range(7):a=r.integers(40,130);cx=x+r.integers(80,w-80);cy=y+r.integers(260,h-90);e=tuple(int(v) for v in np.clip(np.array(c)+r.integers(-60,70,3),0,255));d.ellipse([cx-a,max(y+190,cy-a),cx+a,min(y+h,cy+a)],fill=e)
        bold(d,(x+w//2,y+90),t,68,F,'mm',2);text(d,(x+w//2,y+165),s,38,F,'mm')
    x,y,w,h=bg('long',(30,46,112));bold(d,(x+60,y+h//2),'西口ひろば 夏まつり',96,WH,'lm',2);text(d,(x+1080,y+h//2),'7月18日から',58,WH)
    x,y,w,h=bg('store',(236,236,234));bold(d,(x+w//2,y+h//2),'百 貨 店',76,NV,'mm',2);x,y,w,h=bg('store2',(30,44,120));bold(d,(x+w//2,y+h//2),'百 貨 店',76,WH,'mm',2)
    for k,t in(('busA','1'),('busB','2')):x,y,w,h=bg(k,(24,92,60));bold(d,(x+w//2,y+100),t,150,WH,'mm',3);text(d,(x+w//2,y+210),'バスのりば',40,WH,'mm')
    x,y,w,h=bg('plaza',(250,250,250));bold(d,(x+20,y+60),'新宿駅西口',62,K);text(d,(x+20,y+140),'Shinjuku Sta. West Exit',34,K)
    x,y,w,h=bg('stairs',(40,42,44));bold(d,(x+24,y+45),'地下鉄・各線',44,WH);text(d,(x+24,y+98),'Subway / Railway Lines',28,WH);arrow(d,x+430,y+h//2,46,270,Y)
    for k,c,t,s in(('bill0',(236,238,240),'そらいろ空調','28°C'),('bill1',(26,70,170),'ミナモ化粧品','MINAMO'),('bill2',(196,30,40),'ひだまり紅茶','午後のひと息')):x,y,w,h=bg(k,c);F=(20,110,190) if k=='bill0' else WH;bold(d,(x+w//2,y+100),t,72,F,'mm',3);text(d,(x+w//2,y+190),s,48,F,'mm')
    x,y,w,h=bg('map',(236,232,220));r=np.random.default_rng(4)
    for i in range(26):a,b=x+r.integers(0,w-60),y+r.integers(30,h-50);d.rectangle([a,b,a+r.integers(20,60),b+r.integers(16,46)],fill=[(206,196,180),(186,206,186),(200,200,214)][i%3],outline=(150,146,140))
    text(d,(x+10,y+16),'周辺案内図',24,K);x,y,w,h=bg('clock',(248,248,246));d.ellipse([x+6,y+6,x+w-6,y+h-6],outline=K,width=8);d.line([x+w//2,y+h//2,x+w//2+34,y+h//2-34],fill=K,width=9);d.line([x+w//2,y+h//2,x+w//2-8,y+30],fill=K,width=6)
    for k,c,t in(('shop0',(190,120,30),'麺処 こだま'),('shop1',(244,240,226),'くすりの みどり屋'),('shop2',(24,96,90),'喫茶 やまびこ')):x,y,w,h=bg(k,c);bold(d,(x+w//2,y+h//2),t,58,K if k=='shop1' else WH,'mm',2)
    x,y,w,h=bg('stop',(250,250,250));d.polygon([(x+4,y+8),(x+w-4,y+8),(x+w//2,y+h-4)],fill=(200,28,34));bold(d,(x+w//2,y+42),'止まれ',26,WH,'mm',1);x,y,w,h=bg('park',(30,80,180));d.ellipse([x+10,y+10,x+w-10,y+h-10],outline=(200,30,30),width=14);d.line([x+28,y+28,x+w-28,y+h-28],fill=(200,30,30),width=14);x,y,w,h=bg('smok',(196,40,40));bold(d,(x+w//2,y+h//2),'路上禁煙',48,WH,'mm',1);im.save(O+'z_westground_atlas.png')
if __name__=='__main__':cobble();orange();facades();misc();atlas()
