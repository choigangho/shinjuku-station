"""도에이 신주쿠산초메 두 구역의 그림: 주황 벽돌, 흰 타일, 돌 무늬 바닥, 천장 띠, 선로 벽의 주황 판, 안내판(zsd_atlas.png). 모두 그린 것이고 사진을 잘라 쓴 것은 없음."""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
import numpy as np,importlib.util as iu
from PIL import Image,ImageDraw
from tex import O,bold,text,arrow,save,noise,nrm,G
_q=iu.spec_from_file_location('zsc_t',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../z_sanchome/tex.py'));T=iu.module_from_spec(_q);_q.loader.exec_module(T)
W,H=4096,1024
def P(x,y,w,h):return(x/W,y/H,(x+w)/W,(y+h)/H)
ZD=dict(eki=P(0,0,1500,150),tv=P(1510,0,1290,200),tvd=P(2810,0,1280,200),n1=P(0,210,1290,200),n2=P(1300,210,1290,200),tM=P(2600,210,1490,200),
 yC=P(0,420,1700,200),yP=P(1710,420,1700,200),col=P(3420,420,420,560),tick=P(0,630,1500,190),gate=P(1510,630,1900,190),
 line=P(0,830,1700,190),c1=P(1710,830,240,190),c2=P(1960,830,240,190),mach=P(3850,420,240,440))
EXN=['C1','C3','C4','C5','C6-C8','A-E']
for i,k in enumerate(EXN):ZD['x'+k]=P(2210+i*200,830,190,125)
def slat(n=1024):
    """천장: 통로를 가로지르는 좁은 띠. 한 장 2m, 띠 열 개"""
    a=np.array([196,190,174.])[None,None]+(noise(n,90)*2)[...,None]+np.zeros((n,n,1))
    for i in range(10):x=int(i*n/10);a[:,x:x+15]=(58,55,48);a[:,x+15:x+21]+=16
    save('zsd_slat',a)
def panel(n=1024):
    """선로 벽: 1m 너비의 주황 판과 검은 줄눈. 한 장 4m"""
    r=np.random.default_rng(6);a=np.zeros((n,n,3));k=n//4
    for i in range(4):a[:,i*k:(i+1)*k]=np.array([214,122,48.])+r.normal(0,4);a[:,i*k:i*k+7]=(30,24,20);a[:,i*k+7:i*k+12]+=12
    save('zsd_panel',a+(noise(n,60)*4+noise(n,2.)*2)[...,None])
def terr(n=1024):
    a=np.array([214,208,194.])[None,None]+(noise(n,60)*2)[...,None]+np.zeros((n,n,1));q=noise(n,2.2);a[q>1.35]-=(44,46,48);a[noise(n,3.)>1.7]=(176,150,116);a[noise(n,1.6)<-1.8]+=18;save('zsd_terr',a)
def atlas():
    im=Image.new('RGB',(W,H),(238,238,236));d=ImageDraw.Draw(im);K=(24,24,26);Y=(248,226,40);DG=(38,52,46);GR=(142,196,40);RD=(214,40,44);BR=(156,94,49)
    def bg(k,c):x,y,w,h=[round(q) for q in(ZD[k][0]*W,ZD[k][1]*H,(ZD[k][2]-ZD[k][0])*W,(ZD[k][3]-ZD[k][1])*H)];d.rectangle([x-2,y-2,x+w+1,y+h+1],fill=c);return x,y,w,h
    def ring(x,y,q,t,c=GR,f='white'):
        d.ellipse([x-q,y-q,x+q,y+q],fill=f,outline=c,width=max(3,int(q*.26)))
        if len(t)<2:bold(d,(x,y+2),t,int(q*.9),K,'mm',2)
        else:text(d,(x,y-q*.26),t[0],int(q*.55),K,'mm');bold(d,(x,y+q*.24),t[1:],int(q*.62),K,'mm',1)
    x,y,w,h=bg('eki',(250,250,248));d.rectangle([x,y+h-18,x+w,y+h],fill=GR);text(d,(x+150,y+50),'新宿',44,K,'mm');text(d,(x+150,y+98),'Shinjuku S01',24,K,'mm');ring(x+440,y+66,56,'S02');bold(d,(x+530,y+52),'新宿三丁目',74,K,'lm',3);text(d,(x+534,y+108),'Shinjuku-sanchome',32,K);text(d,(x+1230,y+50),'曙橋',44,K,'mm');text(d,(x+1230,y+98),'Akebonobashi S03',24,K,'mm')
    for k in('tv','tvd'):
        x,y,w,h=bg(k,DG);arrow(d,x+90,y+100,56,90 if k=='tvd' else -90,'white');d.rounded_rectangle([x+190,y+24,x+342,y+176],22,fill=GR);d.ellipse([x+206,y+40,x+326,y+160],fill='white');bold(d,(x+266,y+102),'S',90,K,'mm',3);bold(d,(x+400,y+74),'都営新宿線',86,'white','lm',2);text(d,(x+404,y+152),'Shinjuku Line',44,'white')
    for k,n_,t,e,ang in(('n1','1','新宿・京王線 方面','for Shinjuku & Keio Line',180),('n2','2','市ヶ谷・本八幡 方面','for Ichigaya & Motoyawata',0)):
        x,y,w,h=bg(k,DG);d.rounded_rectangle([x+30,y+24,x+182,y+176],14,fill='white');bold(d,(x+106,y+100),n_,130,DG,'mm',4);ring(x+280,y+100,64,'S');bold(d,(x+370,y+76),t,66,'white','lm',2);text(d,(x+374,y+150),e,40,'white');arrow(d,x+w-80,y+100,50,ang,'white')
    x,y,w,h=bg('tM',DG);arrow(d,x+90,y+100,54,-90,'white');ring(x+230,y+100,64,'M',RD);bold(d,(x+320,y+74),'丸ノ内線',76,'white','lm',2);text(d,(x+324,y+150),'Marunouchi Line',40,'white');ring(x+850,y+100,64,'F',BR);bold(d,(x+940,y+74),'副都心線',76,'white','lm',2);text(d,(x+944,y+150),'Fukutoshin Line',40,'white')
    for k,t,g in(('yC','C1-C8',0),('yP','A1-A5  B2-B7  E1-E8',180)):x,y,w,h=bg(k,Y);arrow(d,x+90,y+100,60,g,K);bold(d,(x+190,y+70),'出口',74,K,'lm',2);text(d,(x+194,y+148),'Exit',44,K);bold(d,(x+400,y+100),t,92,K,'lm',3)
    x,y,w,h=bg('tick',(250,250,250));d.rectangle([x+30,y+28,x+170,y+168],fill=(30,140,70));d.rectangle([x+56,y+54,x+100,y+110],fill='white');d.ellipse([x+116,y+50,x+150,y+84],fill='white');d.rounded_rectangle([x+110,y+88,x+156,y+150],10,fill='white');bold(d,(x+220,y+70),'都営地下鉄 きっぷうりば',84,K,'lm',3);text(d,(x+224,y+146),'Toei Subway Tickets',48,K)
    x,y,w,h=bg('gate',(250,250,250));ring(x+110,y+95,66,'S');bold(d,(x+220,y+70),'都営新宿線',90,K,'lm',3);text(d,(x+224,y+146),'Shinjuku Line',44,K);bold(d,(x+960,y+95),'改札口  Gate',84,K,'lm',3);d.rectangle([x,y+h-14,x+w,y+h],fill=GR)
    x,y,w,h=bg('col',(246,246,244));d.rectangle([x,y+110,x+w,y+400],fill=GR);ring(x+w/2,y+110+145,118,'S02');bold(d,(x+w/2,y+450),'新宿三丁目',66,K,'mm',3);text(d,(x+w/2,y+516),'Shinjuku-sanchome',36,K,'mm')
    x,y,w,h=bg('line',(250,248,252));d.line([x+60,y+90,x+w-60,y+90],fill=GR,width=16)
    for i in range(21):a=x+60+i*(w-120)/20;d.ellipse([a-15,y+75,a+15,y+105],fill='white',outline=K if i!=1 else RD,width=5);text(d,(a,y+136),f'S{i+1:02d}',22,K,'mm')
    text(d,(x+w/2,y+34),'路線図  Line Map',34,K,'mm')
    for k,t in(('c1','1'),('c2','2')):x,y,w,h=bg(k,(250,250,250));bold(d,(x+w/2,y+h/2),t,150,DG,'mm',4)
    x,y,w,h=bg('mach',(214,214,208));d.rectangle([x,y,x+w,y+90],fill=(52,140,84));bold(d,(x+w/2,y+44),'きっぷ',34,'white','mm',1);d.rectangle([x+24,y+110,x+w-24,y+250],fill=(26,34,52));d.rectangle([x+34,y+120,x+w-34,y+240],fill=(160,200,190));[d.rectangle([x+46+i%3*52,y+140+i//3*32,x+88+i%3*52,y+162+i//3*32],fill='white') for i in range(9)];d.rectangle([x+30,y+280,x+110,y+320],fill=(40,40,44));d.rectangle([x+130,y+280,x+w-24,y+306],fill=(40,40,44));d.rectangle([x+50,y+350,x+w-50,y+420],fill=(70,70,74))
    for k in EXN:x,y,w,h=bg('x'+k,Y);bold(d,(x+w/2,y+h/2),k,74 if len(k)<3 else 50,K,'mm',2)
    im.save(O+'zsd_atlas.png')
if __name__=='__main__':
    T.tiles('zsd_brick',0,5,16,1280,5,(196,170,140),4,1.2,11,True,[(206,112,62),(196,100,54),(214,124,70),(186,92,50),(220,132,78)]);T.tiles('zsd_white',(224,224,216),8,24,1536,3,(150,148,140),4,.4,12,True)
    nrm('zsd_floor_n',-T.tiles('zsd_floor',(190,190,184),5,5,2048,4,(132,132,128),5,2.2,13),1.);slat();panel();terr();atlas()
