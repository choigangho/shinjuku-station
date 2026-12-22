"""텍스처를 전부 코드로 그린다. 사진을 잘라 쓰지 않는다."""
import numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/tex/')
R=np.random.default_rng(7)
FONT='/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf'
def noise(n,s,m=None): 
    a=G(R.standard_normal((n,m or n)).astype('f4'),s,mode='wrap');return a/a.std()
def save(n,a):Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n+'.png')
def nrm(n,h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k
    v=np.stack([-dx,dy,np.ones_like(h)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True);save(n,v*127.5+127.5)
def stone(name,base,tile,rows,cols,joint=5,var=5,run=True,n=2048,spk=1.):
    """화강석 판: 알갱이 얼룩 + 판마다 다른 밝기 + 줄눈"""
    sp=noise(n,.9)*7+noise(n,2.2)*5+noise(n,40)*2.5
    dark=(noise(n,1.6)>1.75)*-26+(noise(n,1.4)>1.9)*22
    a=np.array(base)[None,None,:]+(sp+dark*spk)[...,None]*np.array([1,.97,.92])
    h=np.zeros((n,n),'f4');ph,pw=n//rows,n//cols;msk=np.zeros((n,n),bool)
    for r in range(rows):
        off=(pw//2 if r%2 and run else 0)
        for c in range(cols):
            ys=slice(r*ph,(r+1)*ph);xs=(np.arange(pw)+c*pw+off)%n
            t=R.normal(0,var);w=R.normal(0,var*.25);a[ys][:,xs]+=0
            a[np.ix_(range(r*ph,(r+1)*ph),xs)]+=np.array([t+w,t,t-w])
        msk[(r*ph+np.arange(joint))%n]=1
        for c in range(cols):msk[r*ph:(r+1)*ph][:,(c*pw+off+np.arange(joint))%n]=1
    m=G(msk.astype('f4'),.8,mode='wrap')[...,None]
    a=a*(1-m*.8)+np.array([88,80,70])*m*.8
    wear=noise(n,90)*3+noise(n,25)*1.5;a+=wear[...,None]
    save(name,a);nrm(name+'_n',-m[...,0]*1.2+noise(n,1.2)*.03+noise(n,60)*.6,1.2)
def all_():
    stone('floor',(150,140,125),0,6,5,joint=5,var=2.2,spk=1.8)
    stone('floor2',(196,188,174),0,8,8,joint=4,run=False,n=1024)
    n=1024
    # 천장 금속판: 옅은 얼룩과 물 자국
    a=np.array([205,196,180.])[None,None]+(noise(n,70)*4+noise(n,14)*1.6+noise(n,1)*1.1)[...,None]
    st=np.clip(noise(n,18)-2.1,0,1)*G(R.random((n,n)),3,mode='wrap')*22;a-=st[...,None]*np.array([.6,.9,1.3]);save('ceil',a)
    # 노출 콘크리트
    a=np.array([158,148,132.])[None,None]+(noise(n,60)*6+noise(n,9)*4+noise(n,1.2)*4)[...,None]
    vs=np.repeat(G(R.standard_normal((1,n)),4,mode='wrap')*40,n,0);a+=(vs*np.linspace(.2,1,n)[:,None])[...,None]
    pits=noise(n,1.8)>3.0;a[pits]-=35;save('concrete',a)
    a=np.array([74,68,62.])[None,None]+(noise(n,1.1)*9+noise(n,3)*4+noise(n,60)*4)[...,None];save('asphalt',a);nrm('asphalt_n',noise(n,1.3)*.5,1.)
    a=np.array([232,230,226.])[None,None]+(noise(n,80)*1.6+noise(n,2)*.5)[...,None];save('white',a)
    a=np.array([110,142,122.])[None,None]+(noise(n,60)*2.5+noise(n,1)*1.5)[...,None];save('green',a)
    b=G(R.standard_normal((n,n)),(0.4,60),mode='wrap');b/=b.std();a=np.array([168,168,166.])[None,None]+(b*7)[...,None];save('steel',a)
    a=np.array([206,166,58.])[None,None]+(noise(n,40)*7+noise(n,1.5)*6)[...,None];save('tactile',a)
    b=G(R.standard_normal((n,n)),(30,1.2),mode='wrap');b/=b.std();a=np.array([134,84,52.])[None,None]+(b*9+noise(n,30)*4)[...,None];save('wood',a)
    a=np.array([176,160,134.])[None,None]+(noise(n,1.1)*8+noise(n,40)*4)[...,None]
    a[:,::128]*=.75;a[:,1::128]*=.75;a[::256]*=.75;a[1::256]*=.75;save('walltile',a)
    signs()
def text(d,xy,t,s,fill,anchor='lm'):d.text(xy,t,font=ImageFont.truetype(FONT,s),fill=fill,anchor=anchor)
def bold(d,xy,t,s,fill,anchor='lm',w=2):d.text(xy,t,font=ImageFont.truetype(FONT,s),fill=fill,anchor=anchor,stroke_width=w,stroke_fill=fill)
def arrow(d,x,y,r,ang,c):
    a=np.radians(ang);R2=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    for P in ([(-1,-.13),(.7,-.13),(.7,.13),(-1,.13)],[(1,0),(.2,-.85),(-.12,-.85),(.62,0)],[(1,0),(.2,.85),(-.12,.85),(.62,0)]):
        d.polygon([tuple(np.array([x,y])+r*(R2@np.array(p))) for p in P],fill=c)
def signs():
    """atlas.png 4096x2048. 배치는 SIGN에 적는다. 광고 그림은 모두 지어낸 것."""
    W,H=4096,2048;im=Image.new('RGB',(W,H),(245,245,245));d=ImageDraw.Draw(im);K=(25,25,28)
    # 0: 서쪽 큰 안내판 9.6 x 0.6
    d.rectangle([0,0,4095,255],fill=(250,250,250));arrow(d,150,128,72,-90,K)
    d.ellipse([310,50,350,90],fill=K);d.rounded_rectangle([298,96,362,205],12,fill=K)
    d.ellipse([420,50,460,90],fill=K);d.polygon([(440,92),(396,205),(484,205)],fill=K)
    bold(d,(560,88),'都庁方面',88,K);text(d,(564,196),'Tokyo Metropolitan Government',48,K)
    d.rectangle([1480,28,1484,228],fill=(150,150,150))
    d.rounded_rectangle([1560,48,1720,208],16,fill=(40,60,130));bold(d,(1640,128),'BUS',62,'white','mm')
    bold(d,(1770,88),'西口バスのりば',88,K);text(d,(1774,196),'West Exit Bus Terminal',48,K)
    d.rectangle([2560,28,2564,228],fill=(150,150,150))
    d.rounded_rectangle([2650,48,2810,208],16,fill=(30,42,110));bold(d,(2730,128),'P',120,'white','mm')
    bold(d,(2860,88),'西口駐車場',88,K);text(d,(2864,196),'Parking',48,K);arrow(d,3930,128,90,0,K)
    d.rectangle([3560,28,3564,228],fill=(150,150,150));bold(d,(3600,128),'地下鉄',72,K)
    # 1: 로커 안내 세로판
    d.rectangle([0,270,383,1290],fill=(238,234,226));d.rounded_rectangle([110,320,270,480],14,fill=(52,84,160))
    d.ellipse([176,338,204,366],fill='white');d.line([190,370,190,418,226,418,240,458],fill='white',width=12);d.arc([150,386,226,462],60,300,fill='white',width=10)
    for i,c in enumerate('コインロッカー'):
        if c=='ー':d.rectangle([184,540+i*98,196,540+i*98+74],fill=K)
        else:bold(d,(190,576+i*98),c,84,K,'mm')
    # 2~5: 기둥 광고 4종 (가상의 포스터)
    cols=[((196,222,38),(250,250,240)),((214,232,70),(30,60,40)),((90,170,215),(255,255,255)),((240,190,60),(80,30,20))]
    for i,(bg,fg) in enumerate(cols):
        x=400+i*620;y=270;w,h=600,640;d.rectangle([x,y,x+w,y+h],fill=(250,250,248))
        t=np.linspace(0,1,h)[:,None,None];g=(np.array(bg)*(1-.25*t)+np.array([255,255,255])*.25*t)*np.ones((1,w,1));im.paste(Image.fromarray(np.clip(g,0,255).astype('u1')),(x,y))
        if i==0:
            d.ellipse([x+170,y+90,x+430,y+400],fill=(250,248,238));d.pieslice([x+90,y+330,x+510,y+800],180,360,fill=(250,248,238));bold(d,(x+300,y+560),'あたらしい朝',74,(40,60,20),'mm')
        if i==1:
            for k in range(6):d.ellipse([x+40+k*90,y+80+(k%2)*70,x+160+k*90,y+200+(k%2)*70],fill=(255,255,255))
            bold(d,(x+300,y+400),'夏の街歩き',96,fg,'mm');text(d,(x+300,y+510),'WALK THE CITY',56,fg,'mm')
        if i==2:
            d.polygon([(x,y+640),(x+210,y+240),(x+350,y+470),(x+430,y+350),(x+600,y+640)],fill=(245,250,255));bold(d,(x+300,y+130),'高原へ行こう',84,fg,'mm')
        if i==3:
            d.ellipse([x+120,y+170,x+480,y+530],fill=(150,60,30));d.ellipse([x+165,y+200,x+435,y+440],fill=(70,35,20));bold(d,(x+300,y+90),'深煎り珈琲',84,fg,'mm')
        d.rectangle([x,y,x+w,y+h],outline=(235,235,230),width=10)
    # 6: 광고판 안내 지도(가상 배치)
    x,y=2900,270;d.rectangle([x,y,x+1100,y+640],fill=(236,238,232))
    for k in range(9):d.rectangle([x+30+k*120,y+70+(k*53)%90,x+120+k*120,y+260+(k*37)%120],fill=[(214,206,190),(200,214,196),(226,214,180)][k%3])
    for k in range(8):d.rectangle([x+30+k*135,y+400+(k*31)%60,x+140+k*135,y+610],fill=[(204,210,220),(222,206,196)][k%2])
    d.rectangle([x,y,x+1100,y+56],fill=(60,110,60));bold(d,(x+24,y+28),'周辺案内図  Area Map',38,'white')
    # 7: 매표 창구 띠, 8: 상점 띠, 9: 노란 가게, 10: 비상구 주황띠
    d.rectangle([400,930,2447,1057],fill=(248,250,248));d.rectangle([400,930,520,1057],fill=(20,130,70));bold(d,(560,994),'きっぷうりば  Tickets',72,(20,100,55));bold(d,(1500,994),'改札口  Gates',72,K)
    d.rectangle([400,1070,2447,1197],fill=(240,240,246));d.rectangle([1200,1070,1210,1197],fill=(190,190,190));bold(d,(440,1134),'地下食品売場 ↓',72,(150,30,40));bold(d,(1260,1134),'西口改札  West Gate →',72,K)
    d.rectangle([2460,930,3483,1441],fill=(232,196,30));bold(d,(2970,1030),'駅ナカ弁当',130,(120,20,20),'mm')
    for k in range(4):d.rounded_rectangle([2500+k*245,1130,2720+k*245,1400],12,fill=(120,60,30));d.ellipse([2530+k*245,1180,2690+k*245,1340],fill=[(230,120,60),(200,60,40),(240,220,180),(120,150,60)][k])
    d.rectangle([3500,930,4095,1010],fill=(214,40,40));bold(d,(3797,970),'関係者以外立入禁止',50,'white','mm')
    # 11: 코인로커 앞면
    d.rectangle([0,1300,1023,2047],fill=(208,206,200))
    for c in range(8):
        for r in range(4):
            a,b=6+c*127,1306+r*185;d.rectangle([a,b,a+121,b+179],fill=(222,220,214),outline=(150,148,142),width=3);d.rectangle([a+92,b+80,a+110,b+112],fill=(230,120,40));text(d,(a+14,b+26),f'{c*4+r+1:03d}',24,(70,70,70))
    # 12: 자동문 안 디지털 화면(가상)
    d.rectangle([1040,1300,1551,2047],fill=(14,20,34))
    for k in range(40):
        q=R.random(5);d.ellipse([1040+q[0]*480,1300+q[1]*480,1040+q[0]*480+20+q[2]*60,1300+q[1]*480+20+q[2]*60],fill=(int(40+q[3]*60),int(120+q[4]*90),190))
    bold(d,(1296,1880),'新宿 28℃',84,'white','mm')
    # 13: 천장 매달린 출구 번호판
    d.rectangle([1570,1300,2081,1555],fill=(250,205,20));bold(d,(1826,1428),'地上 ↑',130,K,'mm')
    # 14: 개찰 안내 어두운 전광판
    d.rectangle([2100,1470,3123,1725],fill=(12,12,14))
    for k in range(3):bold(d,(2130,1510+k*78),['各停  新 宿  14:0%d'%(k*3+1),'快速  新 宿  14:07','急行  新 宿  14:12'][k],56,[(240,150,40),(90,220,110),(240,90,60)][k])
    im.save(O+'atlas.png')
S=lambda a,b,c,e:(a/4096,b/2048,c/4096,e/2048)
SIGN=dict(big=S(2,2,4094,254),locker=S(2,272,382,1288),ad0=S(402,272,998,908),ad1=S(1022,272,1618,908),ad2=S(1642,272,2238,908),ad3=S(2262,272,2858,908),map=S(2902,272,3998,908),
 ticket=S(402,932,2446,1056),shop=S(402,1072,2446,1196),bento=S(2462,932,3482,1440),staff=S(3502,932,4094,1008),lock=S(2,1302,1022,2046),screen=S(1042,1302,1550,2046),exit=S(1572,1302,2080,1554),led=S(2102,1472,3122,1724))
if __name__=='__main__':all_();print(sorted(os.listdir(O)))
