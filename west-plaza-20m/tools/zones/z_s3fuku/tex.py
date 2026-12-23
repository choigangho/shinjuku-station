"""후쿠토신선 신주쿠산초메 세 구역의 그림: 통로의 어두운 돌 바닥, 크림색 벽판, 골 천장, 잔구멍 기둥판, 승강장 타일, 선로 벽의 보라 판, 안내판(zsf_atlas.png). 모두 그린 것이고 사진을 잘라 쓴 것은 없음."""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np,importlib.util as iu
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
_q=iu.spec_from_file_location('zsc_t2',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../z_sanchome/tex.py'));T=iu.module_from_spec(_q);_q.loader.exec_module(T)
W,H=4096,1024
def P(x,y,w,h):return(x/W,y/H,(x+w)/W,(y+h)/H)
ZF=dict(eki=P(0,0,1500,150),nF=P(1510,0,1290,200),nMS=P(2810,0,1280,200),n3=P(0,210,1290,200),n4=P(1300,210,1290,200),nJ=P(2600,210,1490,200),
 y58=P(0,420,1100,200),y9=P(1110,420,1100,200),y14=P(2220,420,1190,200),col3=P(3420,420,320,560),col4=P(3750,420,320,560),
 gate=P(0,630,1900,190),gateS=P(1910,630,1500,190),line=P(0,830,1700,190),wv=P(3040,830,370,190))
EXN=['E1-E2','E4','E5','E6','E7','E8','E9']
for i,k in enumerate(EXN):ZF['x'+k]=P(1710+i*190,830,180,125)
def rib(n=1024):
    a=np.array([186,190,188.])[None,None]+(noise(n,90)*2)[...,None]+np.zeros((n,n,1));k=n//32
    for i in range(32):a[:,i*k:i*k+11]=(96,100,100);a[:,i*k+11:i*k+15]+=18
    save('zsf_rib',a)
def ceil(n=1024):
    """통로 천장: 회색 판과 검은 줄눈. 한 장 2.7m"""
    a=np.array([200,199,194.])[None,None]+(noise(n,120)*2)[...,None]+np.zeros((n,n,1));a[:,:6]=(60,60,58);a[:6]=(60,60,58);a[n//2:n//2+4]=(96,96,92);save('zsf_ceil',a)
def perf(n=1024):
    """기둥판: 세로 골과 잔구멍. 한 장 .6m"""
    a=np.array([214,213,208.])[None,None]+(noise(n,60)*2)[...,None]+np.zeros((n,n,1));k=n//16
    for i in range(16):a[:,i*k:i*k+12]-=62;a[:,i*k+12:i*k+18]+=14
    a[:8]=(120,120,116);save('zsf_perf',a)
def trk(n=1024):
    """선로 벽: 1.2m 너비의 밝은 회색 판. 한 장 4.8m"""
    a=np.zeros((n,n,3));k=n//4;r=np.random.default_rng(4)
    for i in range(4):a[:,i*k:(i+1)*k]=np.array([206,206,212.])+r.normal(0,2);a[:,i*k:i*k+4]=(120,120,126)
    save('zsf_trk',a+(noise(n,60)*2)[...,None])
def atlas():
    im=Image.new('RGB',(W,H),(238,238,236));d=ImageDraw.Draw(im);K=(24,24,26);Y=(248,226,40);N=(26,34,92);GR=(142,196,40);RD=(214,40,44);BR=(156,94,49);r=np.random.default_rng(3)
    def bg(k,c):x,y,w,h=[round(q) for q in(ZF[k][0]*W,ZF[k][1]*H,(ZF[k][2]-ZF[k][0])*W,(ZF[k][3]-ZF[k][1])*H)];d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def ring(x,y,q,t,c=BR,f='white'):
        d.ellipse([x-q,y-q,x+q,y+q],fill=f,outline=c,width=max(3,int(q*.26)))
        if len(t)<2:bold(d,(x,y+2),t,int(q*.9),K,'mm',2)
        else:text(d,(x,y-q*.26),t[0],int(q*.55),K,'mm');bold(d,(x,y+q*.24),t[1:],int(q*.62),K,'mm',1)
    x,y,w,h=bg('eki',(250,250,248));d.rectangle([x,y+h-40,x+w,y+h],fill=BR);text(d,(x+160,y+40),'東新宿',42,K,'mm');text(d,(x+160,y+84),'Higashi-shinjuku F12',22,K,'mm');ring(x+440,y+56,50,'F13');bold(d,(x+520,y+40),'新宿三丁目',66,K,'lm',3);text(d,(x+524,y+90),'Shinjuku-sanchome',28,K);text(d,(x+1230,y+40),'北参道',42,K,'mm');text(d,(x+1230,y+84),'Kita-sando F14',22,K,'mm')
    x,y,w,h=bg('nF',N);arrow(d,x+90,y+100,54,-90,'white');ring(x+230,y+100,64,'F');bold(d,(x+330,y+74),'副都心線',84,'white','lm',2);text(d,(x+334,y+152),'Fukutoshin Line',44,'white');bold(d,(x+820,y+74),'改札口',72,'white','lm',2);text(d,(x+822,y+150),'Ticket Gate',40,'white')
    x,y,w,h=bg('nMS',N);arrow(d,x+90,y+100,54,-90,'white');ring(x+230,y+100,64,'M',RD);bold(d,(x+320,y+74),'丸ノ内線',72,'white','lm',2);text(d,(x+324,y+150),'Marunouchi Line',38,'white');ring(x+740,y+100,64,'S',GR);bold(d,(x+830,y+74),'都営新宿線',68,'white','lm',2);text(d,(x+834,y+150),'Shinjuku Line',38,'white')
    for k,n_,t,e,ang in(('n3','3','渋谷・横浜 方面','for Shibuya & Yokohama',0),('n4','4','池袋・和光市 方面','for Ikebukuro & Wakoshi',180)):
        x,y,w,h=bg(k,(30,30,36));d.rounded_rectangle([x+30,y+24,x+182,y+176],14,fill='white');bold(d,(x+106,y+100),n_,130,N,'mm',4);ring(x+280,y+100,64,'F');bold(d,(x+370,y+76),t,68,(255,210,120),'lm',2);text(d,(x+374,y+150),e,40,(255,210,120));arrow(d,x+w-80,y+100,50,ang,'white')
    x,y,w,h=bg('nJ',N);arrow(d,x+90,y+100,54,-90,'white');bold(d,(x+180,y+74),'新宿駅・南口 方面',76,'white','lm',2);text(d,(x+184,y+150),'for Shinjuku Sta. South Exit',40,'white')
    for k,t,g in(('y58','E5-E8',-90),('y9','E9-E10',0),('y14','E1-E4',-90)):x,y,w,h=bg(k,Y);arrow(d,x+90,y+100,60,g,K);bold(d,(x+190,y+70),'出口',74,K,'lm',2);text(d,(x+194,y+148),'Exit',44,K);bold(d,(x+400,y+100),t,110,K,'lm',3)
    for k,n_ in(('col3','3'),('col4','4')):
        x,y,w,h=bg(k,N);d.rectangle([x,y,x+w,y+34],fill=(130,46,40));bold(d,(x+w/2,y+130),n_,170,'white','mm',4);ring(x+w/2,y+290,56,'F');text(d,(x+w/2,y+390),'副都心線',44,'white','mm');text(d,(x+w/2,y+440),'渋谷 方面' if n_=='3' else '池袋 方面',40,'white','mm')
    for k,t,e in(('gate','副都心線 交差点方面改札','Fukutoshin Line  Crossing Gate'),('gateS','副都心線 南改札','Fukutoshin Line  South Gate')):x,y,w,h=bg(k,(250,250,250));ring(x+110,y+92,66,'F');bold(d,(x+220,y+66),t,84,K,'lm',3);text(d,(x+224,y+144),e,44,K);d.rectangle([x,y+h-12,x+w,y+h],fill=BR)
    x,y,w,h=bg('line',(250,248,250));d.line([x+60,y+90,x+w-60,y+90],fill=BR,width=16)
    for i in range(16):a=x+60+i*(w-120)/15;d.ellipse([a-16,y+74,a+16,y+106],fill='white',outline=K if i!=12 else RD,width=5);text(d,(a,y+138),f'F{i+1:02d}',24,K,'mm')
    text(d,(x+w/2,y+34),'路線図  Line Map',34,K,'mm')
    x,y,w,h=bg('wv',(118,84,168))
    for i in range(9):
        t=np.linspace(0,1,60);q=h*(.08+.1*i);A=r.uniform(5,14);p=r.uniform(0,6);d.line([(x+a*w,y+min(h-3,max(3,q+A*np.sin(a*5+p)))) for a in t],fill=[(188,166,214),(222,206,150),(92,60,142)][i%3],width=4)
    for k in EXN:x,y,w,h=bg('x'+k,Y);bold(d,(x+w/2,y+h/2),k,74 if len(k)<3 else 50,K,'mm',2)
    im.save(O+'zsf_atlas.png')
if __name__=='__main__':
    nrm('zsf_dark_n',-T.tiles('zsf_dark',(122,115,107),4,4,2048,3,(104,98,92),3,2.4,21),.6);nrm('zsf_ptile_n',-T.tiles('zsf_ptile',(222,221,216),5,5,2048,3,(168,167,162),4,.7,22),1.)
    T.tiles('zsf_wall',(216,211,200),2,4,1024,2,(84,80,74),3,.3,23);T.tiles('zsf_wtile',(214,209,198),4,8,1024,2.5,(140,136,128),3,.3,24);rib();ceil();perf();trk();atlas()
