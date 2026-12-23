"""굴다리와 서쪽 거리 구역의 그림. 모두 새로 그린 것이고 사진을 잘라 쓰지 않음. 벽화, 낙서, 광고, 가게 이름은 지어낸 것(거리 이름과 길 안내는 실제 이름)."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D,D+'/../westground']
import numpy as np,importlib.util
from PIL import Image,ImageDraw,ImageFilter
from tex import O,bold,text,arrow,save,noise,nrm,G
from zog_atlas import OW,OH,PX2
sp=importlib.util.spec_from_file_location('wt',D+'/../westground/tex.py');wt=importlib.util.module_from_spec(sp);sp.loader.exec_module(wt);grid=wt.grid
n=1024;WH=(250,250,250);K=(26,26,28);Y_,X_=np.mgrid[0:n,0:n];fa=lambda c:np.zeros((n,n,3),'f4')+np.array(c,'f4')
def out(name,a,s=2.,b=0.):save(name,a+(noise(n,60)*s)[...,None]+(noise(n,3)*b)[...,None])
def scrawl(d,g,x,y,w,h,c,wd):
    """뜻 없는 휘갈긴 선(낙서). 글자나 실제 낙서를 따라 그리지 않음"""
    m=int(g.integers(5,10));P=[(x+w*(i+g.uniform(-.2,.6))/m,y+h*(.5+(-1)**i*g.uniform(.15,.5))) for i in range(m+1)];Q=[]
    for i in range(len(P)-1):
        a,b=np.array(P[i]),np.array(P[i+1]);p=np.array(P[max(i-1,0)]);q=np.array(P[min(i+2,m)])
        for t in np.linspace(0,1,14):Q.append(tuple(.5*((2*a)+(b-p)*t+(2*p-5*a+4*b-q)*t*t+(3*a-p-3*b+q)*t**3)))
    d.line(Q,fill=c,width=wd,joint='curve')
def bubble(d,g,x,y,w,h,c,o):
    """둥근 덩어리가 이어진 낙서(뜻 없음)"""
    n=int(g.integers(4,7));Q=[(x+w*(i+.5)/n,y+h/2+g.uniform(-.12,.12)*h,w/n*g.uniform(.62,.82),h*g.uniform(.36,.5),g.uniform(-.3,.3)) for i in range(n)]
    for e,k in((9,o),(0,c)):
        for a,b,r,s,_ in Q:d.ellipse([a-r-e,b-s-e,a+r+e,b+s+e],fill=k)
    for a,b,r,s,_ in Q:d.arc([a-r,b-s,a+r,b+s],int(g.integers(0,120)),int(g.integers(200,330)),fill=o,width=6);d.line([a-r*.3,b-s*.2,a+r*.2,b+s*.35],fill=o,width=6);d.ellipse([a-r*.6,b-s*.7,a-r*.3,b-s*.45],fill=(240,240,236))
def walls():
    g=np.random.default_rng(5)
    # 굴다리 안벽: 가로 12.6m, 세로 4.2m. 아래 1.15m는 초록
    a=fa((214,206,184));z=(1-(Y_+.5)/n)*4.2;u=X_/n*12.6;a[z>3.0]=(176,166,146);st=np.clip(noise(n,9)[0],0,3);a-=(st[None,:]*np.clip((z-1.)/3,0,1)*26)[...,None]*np.array([.7,.9,1.2]);a[z<1.15]=(24,112,70);a[(z<.16)]=(150,146,136)
    im=Image.fromarray(np.clip(a+(noise(n,40)*7+noise(n,3)*3)[...,None],0,255).astype('u1'));d=ImageDraw.Draw(im)
    for q,(x,y,w,h,c,o) in enumerate(((40,560,250,170,(150,190,120),(30,50,40)),(420,600,300,190,(222,196,60),(70,40,90)),(770,560,210,150,(150,176,206),(30,36,60)))):bubble(d,g,x,y,w,h,c,o)
    for q in range(12):x=int(g.integers(0,n-190));y=int(n*(1-g.uniform(.9,2.1)/4.2));w=int(g.integers(70,210));c=[(40,40,44),(60,62,70),(40,70,150),(170,40,50),(150,150,150),(196,170,40)][int(g.integers(6))];[scrawl(d,g,x+e*10,y-60+e*30,w,int(g.integers(50,150)),c,int(g.integers(3,9))) for e in range(int(g.integers(1,3)))]
    a=np.array(im).astype('f4');b=(np.mod(u,1.05)<.05)&(np.mod(z-.25,.95)<.10);a[b]*=.62;a[np.mod(u,6.3)<.03]*=.5;save('zog_wall',a)
    a=fa((222,176,20));q=np.mod((X_+Y_)/n*4,1)<.5;a[q]=(30,30,32);out('zog_haz',a,4,3)
    a=fa((52,128,84));e=(np.mod(X_/n*3,1)<.03);a[e]=(38,100,64);r=(np.hypot(np.mod(X_/n*48,1)-.5,np.mod(Y_/n*48,1)-.5)<.22)&((np.mod(X_/n*3,1)<.07)|(np.mod(Y_/n*2,1)<.05));a[r]=(74,152,104);a-=(np.clip(noise(n,30),0,3)*7)[...,None]*np.array([.2,1,.8]);out('zog_gird',a,4,2)
    # 둑의 콘크리트 벽(서쪽 골목): 분홍빛 도는 회색에 물때
    a=fa((196,176,160));s=np.clip(noise(n,14)[0],0,3);a-=(s[None,:]*np.clip(noise(n,90)*.3+.8,0,2)*30)[...,None]*np.array([.8,1,1]);a[np.mod(Y_/n*3,1)<.012]*=.75;a[np.mod(X_/n*2,1)<.006]*=.7;out('zog_pink',a,7,4)
    a=fa((206,208,206));t=np.mod(X_/n*16,1);a*=(.80+.24*np.sin(t*np.pi))[...,None];out('zog_cor',a,3,1)
    grid('zog_brw',(120,82,62),12,36,(96,84,74),3,10,1024,.5,5,51);grid('zog_ild',(112,96,88),10,20,(80,72,66),4,9,1024,.5,4,52);grid('zog_tbr',(150,104,58),10,20,(112,84,56),4,13,1024,.5,4,53)
    r=np.random.default_rng(4);j=np.floor(Y_/n*10).astype(int);i=np.floor(X_/n*5+j*.5).astype(int)%5;v=r.choice([150,150,140,112,170],(10,5))[j,i];a=fa((1,1,1.02))*v[...,None];m=(np.mod(X_/n*5+j*.5,1)<.015)|(np.mod(Y_/n*10,1)<.03);a[m]=(96,94,92);out('zog_mix',a,4,5)
    j=np.floor(Y_/n*8).astype(int);i=np.floor(X_/n*8).astype(int);v=r.choice([176,170,164,92],(8,8),p=[.35,.25,.15,.25])[j,i];a=fa((1,.97,.92))*v[...,None];a[(np.mod(X_/n*8,1)<.02)|(np.mod(Y_/n*8,1)<.02)]=(100,94,88);out('zog_tfl',a,3,3)
    # 굴 안의 벽화 띠: 가로 8m, 세로 0.72m. 지어낸 언덕과 나무
    for nm,c1,c2,bgc in(('zog_tmn',(40,140,84),(232,170,60),(226,232,206)),('zog_tms',(170,64,54),(238,190,80),(240,230,212))):
        im=Image.new('RGB',(2048,256),bgc);d=ImageDraw.Draw(im);w=2048
        for k,(c,b,am) in enumerate(((c2,200,26),(tuple((np.array(c1)+90).clip(0,255).tolist()),170,30),(c1,120,34))):
            L=[(x,b+am*np.sin(x/w*2*np.pi*(2+k)+k*1.9)) for x in range(0,w+8,8)];d.polygon(L+[(x,y+(70 if k<2 else 26)) for x,y in L[::-1]],fill=c)
        for q in range(70):x=int(g.integers(0,w));y=int(g.integers(40,220));s=int(g.integers(5,13));c=[(60,130,80),(240,150,140),(70,90,160),(200,70,70)][int(g.integers(4))];d.ellipse([x-s*2,y-s,x+s*2,y+s],fill=c);d.line([x,y,x,y+s*2],fill=(110,80,60),width=3)
        d.rectangle([0,0,w,9],fill=(40,120,80) if nm[-1]=='n' else (150,50,44));d.rectangle([0,247,w,256],fill=(40,120,80) if nm[-1]=='n' else (150,50,44));im.save(O+nm+'.png')
def shops():
    """작은 가게 위층의 앞면: 가로 6m, 세로 5.6m(두 층)"""
    g=np.random.default_rng(8)
    def f(name,wall,kind,win,fr,seed):
        g=np.random.default_rng(seed);a=fa(wall)
        if kind=='tin':a*=(.86+.18*np.sin(np.mod(X_/n*40,1)*np.pi))[...,None]
        elif kind=='wood':a+=(g.normal(0,1,42)[(Y_*42//n)]*7)[...,None];a[np.mod(Y_/n*42,1)<.07]*=.6
        elif kind=='mor':a+=(noise(n,30)*8-np.clip(noise(n,10)[0],0,3)[None]*12)[...,None]
        else:a[(np.mod(X_/n*36,1)<.05)|(np.mod(Y_/n*48,1)<.07)]*=.84
        im=Image.fromarray(np.clip(a+(noise(n,4)*3)[...,None],0,255).astype('u1'));d=ImageDraw.Draw(im)
        for fl in range(2):
            y0=int(n*(.5*fl+.10));y1=int(n*(.5*fl+.36))
            for q in range(3):
                if g.random()<.2:continue
                x0=int(n*(q/3+.045));x1=int(n*(q/3+.29));d.rectangle([x0-7,y0-7,x1+7,y1+7],fill=fr);m=(x0+x1)//2
                for u,v in((x0,m-3),(m+3,x1)):e=int(g.integers(-14,16));d.rectangle([u,y0,v,y1],fill=tuple(int(k+e) for k in win));d.polygon([(u,y0),(u+40,y0),(u,y0+60)],fill=tuple(int(k+e+26) for k in win))
                if g.random()<.5:d.rectangle([x0-7,y1-46,x1+7,y1+7],outline=(120,120,122),width=4);[d.line([x,y1-46,x,y1+7],fill=(120,120,122),width=3) for x in range(x0,x1,22)]
            d.rectangle([0,int(n*.5*fl),n,int(n*.5*fl)+7],fill=tuple(int(k*.6) for k in wall))
        for q in range(3):x=int(g.integers(0,n));d.line([x,0,x+int(g.integers(-20,20)),n],fill=(60,60,62),width=5)
        im.save(O+name+'.png')
    f('zog_ua',(176,170,158),'mor',(70,78,84),(150,150,150),1);f('zog_ub',(92,66,48),'wood',(150,128,86),(64,46,34),2);f('zog_uc',(140,150,156),'tin',(62,74,84),(176,178,180),3);f('zog_ud',(200,196,184),'tile',(74,84,92),(120,122,124),4);f('zog_ue',(70,92,120),'tin',(60,66,74),(180,182,184),5)
    # 높은 상가: 살굿빛 타일 벽과 가로로 긴 창
    a=fa((204,186,164));a[(np.mod(X_/n*20,1)<.03)|(np.mod(Y_/n*20,1)<.03)]*=.93;v=np.mod(Y_/n*4,1);w=(v>.30)&(v<.62);t=np.random.default_rng(2).normal(0,1,(4,16))[(Y_*4//n),(X_*16//n)];a[w]=(np.array((70,84,96),'f4')+(t*8)[...,None])[w];a[w&(np.mod(X_/n*16,1)<.05)]=(170,170,166);out('zog_pal',a)
def atlas():
    im=Image.new('RGB',(OW,OH),(236,236,234));d=ImageDraw.Draw(im);r=np.random.default_rng(17)
    def bg(k,c):x,y,w,h=PX2[k];d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def sg(k,c,t,f,s):x,y,w,h=bg(k,c);bold(d,(x+w//2,y+h//2),t,s,f,'mm',max(1,s//28));return x,y,w,h
    def ver(k,c,t,f,s):x,y,w,h=bg(k,c);o=(h-s*len(t))/2;[bold(d,(x+w//2,y+o+s*(i+.5)),q,int(s*.86),f,'mm',2) for i,q in enumerate(t)]
    x,y,w,h=bg('omo',(26,120,72));d.rectangle([x+8,y+8,x+w-9,y+h-9],outline=(230,220,160),width=5);bold(d,(x+w//2,y+h//2),'思い出横丁',112,(248,240,190),'mm',4);text(d,(x+82,y+h//2),'新宿',44,WH,'mm');text(d,(x+w-82,y+h//2),'西口',44,WH,'mm')
    ver('omov',(26,120,72),'思い出横丁',(248,240,190),112);x,y,w,h=bg('kin',(238,238,234));bold(d,(x+w//2,y+h*.38),'東口近道',62,K,'mm',2);text(d,(x+w//2,y+h*.74),'地下道を通りぬけ',28,K,'mm')
    x,y,w,h=bg('tick',(250,206,30));d.rectangle([x+12,y+92,x+w-12,y+h-14],fill=(206,30,120));bold(d,(x+w//2,y+48),'金券ショップ ひまわり',56,K,'mm',2);bold(d,(x+w//2,y+168),'チケット 買取・販売',72,WH,'mm',3);ver('tickv',(206,30,120),'チケット',WH,118);sg('cure',(250,206,30),'外貨両替',K,58)
    P=[[(70,130,190),(240,220,160),(80,150,90),(230,120,70)],[(240,190,120),(200,80,70),(120,70,110),(250,230,190)],[(150,200,220),(250,250,240),(60,110,150),(240,170,180)],[(60,60,110),(230,200,90),(110,150,190),(220,90,80)]]
    for i,p in enumerate(P):                                                 # 보도 안벽의 그림판(지어낸 풍경)
        x,y,w,h=bg(f'mu{i}',p[0]);t=Image.new('RGB',(w,h),p[0]);e=ImageDraw.Draw(t)
        for k in range(3):e.polygon([(q,h*(.45+.18*k)+22*np.sin(q/w*6.28*(1+k)+i+k)) for q in range(0,w+10,10)]+[(w,h),(0,h)],fill=tuple(int(v*(1-.12*k)) for v in p[1+k]))
        for k in range(34):
            a,b,s=int(r.integers(0,w)),int(r.integers(20,h-20)),int(r.integers(8,30));c=tuple(int(v) for v in np.clip(np.array(p[int(r.integers(4))])+r.integers(-50,60,3),0,255))
            if k%3:e.ellipse([a-s,b-s,a+s,b+s],fill=c)
            else:e.polygon([(a,b-s*2),(a-s,b+s),(a+s,b+s)],fill=c)
        im.paste(t,(x,y));d.rectangle([x,y,x+w-1,y+h-1],outline=(236,234,226),width=7)
    for i,(t,c,f) in enumerate((('やきとり',(34,42,90),WH),('もつ煮込み',(150,26,30),WH),('おでん',(236,228,206),(120,30,30)),('酒処',(30,64,50),WH))):sg(f'no{i}',c,t,f,74)
    for k,c in(('strip',(92,54,30)),('strip2',(70,42,28))):                  # 벽에 붙인 차림표 종이
        x,y,w,h=bg(k,c);L=['やきとり','もつ焼','煮込み','冷奴','枝豆','おでん','熱燗','焼酎','ビール','焼なす','ししとう','つくね','漬物'];u=x+8;i=int(r.integers(13))
        while u<x+w-46:t=L[i%13];i+=1;b=int(r.integers(0,14));c2=[(246,232,190),(250,244,226),(244,214,150)][i%3];d.rectangle([u,y+10+b,u+40,y+h-14-b//2],fill=c2);[text(d,(u+20,y+36+b+j*34),q,29,(150,30,26) if i%4==0 else K,'mm') for j,q in enumerate(t)];u+=46
    def blobs(x,y,w,h,c,m,a0,a1):
        for q in range(m):a=int(r.integers(a0,a1));cx=int(x+r.integers(a,w-a));cy=int(y+r.integers(a,h-a));d.ellipse([cx-a,cy-a,cx+a,cy+a],fill=tuple(int(v) for v in np.clip(np.array(c)+r.integers(-70,70,3),0,255)))
    for k,c,t,s in(('bb0',(24,34,48),'ゆきみ坂不動産','あたらしい部屋さがし'),('bb1',(236,230,214),'はたらく人の求人帳','正社員募集中'),('bb2',(30,96,170),'かもめ銀行','くらしのそばに')):x,y,w,h=bg(k,c);blobs(x+4,y+int(h*.5),w-8,int(h*.48),c,18,16,60);bold(d,(x+w//2,y+h*.18),t,int(min(72,w/len(t)*.86)),WH if sum(c)<380 else K,'mm',3);text(d,(x+w//2,y+h*.37),s,34,WH if sum(c)<380 else K,'mm')
    x,y,w,h=bg('min',(200,24,34));bold(d,(x+w//2,y+72),'みな',88,WH,'mm',3);bold(d,(x+w//2,y+158),'も服',88,WH,'mm',3)
    for k,t,s,a in(('dirw','新宿駅西口','都庁',180),('dirs','新宿通り','四谷',0),('dirn','青梅街道','中野',90)):x,y,w,h=bg(k,(24,70,160));d.rectangle([x+4,y+4,x+w-5,y+h-5],outline=WH,width=3);arrow(d,x+40,y+h//2,24,-a,WH);text(d,(x+182,y+50),t,40,WH,'mm');text(d,(x+182,y+104),s,34,WH,'mm')
    x,y,w,h=bg('clr',(30,80,170));d.ellipse([x+4,y+4,x+w-5,y+h-5],fill=WH,outline=(200,30,40),width=17);bold(d,(x+w//2,y+h//2),'4.7m',46,(30,60,150),'mm',2)
    x,y,w,h=bg('board',(20,60,46));d.rectangle([x+4,y+4,x+w-5,y+h-5],outline=(60,50,44),width=8)
    for i in range(5):a,b=x+24+(i%3)*98,y+24+(i//3)*108;d.rectangle([a,b,a+78,b+92],fill=[(246,244,236),(226,238,246),(250,236,200)][i%3]);[d.line([a+8,b+14+j*12,a+66-j%3*9,b+14+j*12],fill=(120,120,120),width=3) for j in range(6)]
    ver('yaki',(236,232,220),'もつ焼き',(170,30,30),78);x,y,w,h=bg('beer',(250,196,40));bold(d,(x+w//2,y+60),'生ビール',50,(170,24,28),'mm',2);d.rectangle([x+70,y+120,x+160,y+270],fill=(238,160,30));d.rectangle([x+66,y+100,x+164,y+140],fill=WH);d.arc([x+140,y+150,x+200,y+230],-90,90,fill=(230,230,226),width=12);bold(d,(x+w//2,y+306),'三八〇円',42,(170,24,28),'mm',2)
    sg('kush',(60,38,28),'串焼 あかり屋',(250,226,160),54);sg('niko',(170,28,32),'もつ煮 くつろぎ亭',WH,54);sg('oden',(238,230,206),'おでん 湯気の里',(110,30,26),54);sg('mizu',(30,60,110),'立呑み みなと',WH,54);ver('ban2',(246,214,40),'路上駐輪禁止',(190,24,30),66);sg('drugw',(206,30,42),'くすり みどり屋  化粧品  日用品',WH,56);sg('hal',(236,236,234),'生活と家電の百貨店',(40,60,120),50);sg('tun',(26,60,120),'地下道  東口方面',WH,46)
    im.save(O+'z_ogado_atlas.png')
if __name__=='__main__':walls();shops();atlas()
