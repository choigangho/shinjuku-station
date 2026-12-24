"""넷째 그림판 prop_atlas4.png(4096x4096): 종류를 늘린 소품(props-variety)이 함께 쓰는 한 장.
앞쪽은 낡은 재질 조각(칠한 철판, 플라스틱, 나무, 유리 …), 뒤쪽은 글씨와 그림. 사진을 쓰지 않고 잡음과 도형으로만 그린다. 글과 상호는 모두 지어낸 것.
FONTS=글꼴 폴더(Google Fonts, OFL)  python3 tex4.py"""
import numpy as np,json,os,sys
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter as G
H=os.path.dirname(os.path.abspath(__file__))+'/../';FD=os.environ.get('FONTS',H+'fonts')+'/'
rg=np.random.default_rng(404);S={};A={}
def nz(n,sx,sy=None):
    a=G(rg.random((n,n)),(sy or sx,sx),mode='wrap');lo,hi=np.percentile(a,(1,99));return np.clip((a-lo)/(hi-lo),0,1)
def fr(n,b):return nz(n,b)*.5+nz(n,b/3)*.3+nz(n,b/10)*.2
def st(a,lo,hi):t=np.clip((a-lo)/(hi-lo),0,1);return t*t*(3-2*t)
def mix(a,b,t):t=np.asarray(t)[...,None];return a*(1-t)+np.asarray(b,float)*t
c_=lambda *q:np.array(q,float)/255
def fl(n,c):return np.ones((n,n,3))*c_(*c)
def scr(n,k,l=60,w=1,seed=0):
    """긁힌 자국(가는 선)"""
    im=Image.new('L',(n,n));d=ImageDraw.Draw(im);r=np.random.default_rng(seed+k)
    for _ in range(k):x,y=r.uniform(0,n,2);a=r.normal(0,.5)+(np.pi/2 if r.random()<.3 else 0);q=r.uniform(.2,1)*l;d.line([x,y,x+q*np.cos(a),y+q*np.sin(a)],fill=int(r.uniform(60,230)),width=w)
    return np.asarray(im)/255.
def grime(n,bot=.5,drip=.4,c=(46,41,34)):
    """아래쪽에 쌓인 때, 위에서 흘러내린 자국, 얼룩. 그림의 아래가 바닥 쪽"""
    y=np.linspace(0,1,n)[:,None];f=fr(n,n/12)
    return np.clip(st(y+(f-.5)*.35,.62,1.08)*bot+st(nz(n,2.2,n/7),.62,1)*drip*(1-.4*y)+st(fr(n,n/9),.6,.95)*.22*bot*2,0,.9),c_(*c)
def rustc(n):f=fr(n,14);return mix(mix(fl(n,(58,36,26)),c_(134,72,38),st(f,.2,.75)),c_(176,104,54),st(nz(n,3),.7,1)*.6),f
BIG=('p_crm','p_ac','p_grn','p_blk')
def painted(k,c,wear=.68,bot=.5,drip=.4,n=0,streak=.5):
    """칠한 철판: 벗겨진 자리에 녹, 둘레에 녹물"""
    n=n or(512 if k in BIG else 384);f=fr(n,30)+(nz(n,1.1)-.5)*.17+np.linspace(-.05,.07,n)[:,None];chip=st(f,wear,wear+.025);halo=st(G(chip,5),.02,.7);r,_=rustc(n)
    run=np.zeros((n,n));a=chip.copy()
    for i in range(1,n):a[i]=np.maximum(chip[i],a[i-1]*.985);
    run=st(G(a,(3,1.6)),.1,1)*streak*nz(n,2,40)
    q=fl(n,c)*(.9+.16*fr(n,60)[...,None]);q=mix(q,c_(*c)*.5+.42,scr(n,26,seed=len(k))*.35);q=mix(q,c_(122,76,44),np.clip(halo*.5+run,0,.85));g,gc=grime(n,bot,drip);q=mix(q,gc,g);q=mix(q,r,chip)
    q*=1-.35*(st(G(chip,1.5),.2,.5)-chip).clip(0,1)[...,None];S[k]=q
def plastic(k,c,fade=.3,bot=.55,drip=.25,n=320):
    """햇볕에 바랜 플라스틱: 허옇게 뜨고 긁힌 자국에 때"""
    q=fl(n,c)*(.92+.13*fr(n,50)[...,None]);w=c_(*c)*.55+.42;q=mix(q,w,st(fr(n,40),.35,.95)*fade);q=mix(q,w,scr(n,60,40,seed=len(k)*7)*.4);q=mix(q,c_(*c)*.45,scr(n,40,30,seed=len(k)*3)*.45);g,gc=grime(n,bot,drip);S[k]=mix(q,gc,g)
def wood(k,a,b,bot=.4,n=384,plank=0,fine=1.1,gloss=0):
    x=np.linspace(0,1,n);warp=fr(n,60)*26;gr=nz(n,fine,70)*.55+nz(n,3,150)*.45;yy,xx=np.mgrid[0:n,0:n];gr=gr[yy,(xx+warp).astype(int)%n]
    q=mix(fl(n,a),c_(*b),gr)*(.82+.28*fr(n,50)[...,None])
    if plank:
        for i in range(plank):
            s=slice(i*n//plank,(i+1)*n//plank);q[:,s]=np.roll(q[:,s],int(rg.integers(n)),0)*rg.uniform(.8,1.12);q[:,s.start:s.start+3]*=.28
            for y in(rg.integers(n//5),n-1-rg.integers(n//5)):q[y-2:y+2,(s.start+s.stop)//2-2:(s.start+s.stop)//2+2]=c_(70,50,38)
    g,gc=grime(n,bot,.35,(38,30,24));S[k]=mix(q,gc,g)
def flat(k,c,n=128,v=.12,s=8,bot=.0):
    q=fl(n,c)*(1-v+2*v*fr(n,n/s)[...,None])
    if bot:g,gc=grime(n,bot,bot*.6);q=mix(q,gc,g)
    S[k]=q
# ---------- 칠한 철판
painted('p_crm',(206,196,166));painted('p_ac',(212,208,192),.76,.55,.6);painted('p_grn',(38,92,66),.7);painted('p_blu',(36,74,122),.72);painted('p_navy',(28,38,66),.76);painted('p_red',(168,32,28),.72)
painted('p_gry',(134,136,134),.72);painted('p_blk',(36,36,38),.72,.45,.3);painted('p_org',(214,98,30),.7);painted('p_wht',(222,220,212),.74);painted('p_teal',(70,132,128),.68);painted('p_yel',(222,168,36),.72)
painted('p_old',(150,142,116),.55,.7,.6)
r,f=rustc(512);S['rust']=mix(r,c_(40,28,24),st(fr(512,40),.5,1)*.6)
sp=nz(512,5)*.5+nz(512,2)*.5;g,gc=grime(512,.5,.5,(78,62,46));S['zinc']=mix(fl(512,(148,150,148))*(.82+.3*sp[...,None]),gc,g)
def steel(k,c,grease,n=384):
    q=fl(n,c)*(.9+.14*nz(n,40,.7)[...,None])*(.93+.12*fr(n,60)[...,None]);q=mix(q,c_(*c)*1.18,scr(n,70,80,seed=9)*.4);q=mix(q,c_(112,78,40),np.clip(st(nz(n,3,n/6),.55,1)*grease+st(fr(n,40),.55,.95)*grease*.7,0,.8));S[k]=q
steel('sus',(148,150,152),.10);steel('sus_g',(140,137,128),.62);steel('alu',(164,166,168),.22)
flat('brass',(176,138,66),256,.2,6,.3);flat('chrome',(140,142,146),128,.06)
# ---------- 플라스틱
for k,c in dict(b_blu=(44,92,150),b_lblu=(112,152,182),b_gry=(118,124,130),b_crm=(204,198,176),b_wht=(224,224,218),b_grn=(40,112,74),b_yel=(236,184,34),b_red=(186,34,32),b_org=(226,104,28),b_blk=(40,40,44),b_navy=(38,52,84),b_brn=(98,62,42)).items():plastic(k,c)
def bag(k,c,hi,n=256):
    a=fr(n,16);dx=np.gradient(G(a,2),axis=1);q=fl(n,c)*(.7+.6*a[...,None]);S[k]=mix(q,c_(*hi),st(dx/dx.std(),.7,2.6)*.55+st(nz(n,1.5,9),.86,1)*.3)
bag('bag_k',(26,27,30),(120,126,134));bag('bag_w',(196,204,206),(244,248,250));bag('bag_y',(204,196,120),(240,236,190));bag('tarp',(40,92,160),(120,166,214))
# ---------- 나무, 종이, 천
wood('w_raw',(112,84,58),(168,132,94),.5);wood('w_lt',(196,156,104),(226,190,136),.25);wood('w_red',(92,40,24),(140,70,40),.35);wood('w_dk',(44,30,22),(84,58,40),.4);wood('w_pl',(120,98,76),(170,146,116),.55,512,5);wood('w_gr',(108,102,94),(156,150,140),.6)
q=fl(256,(190,160,96))*(.8+.3*nz(256,1.6,60)[...,None]);q[::64]*=.5;S['bamb']=q
n=384;q=fl(n,(178,138,92))*(.93+.1*nz(n,1.2,30)[...,None])*(.9+.15*fr(n,40)[...,None]);g,gc=grime(n,.35,.1,(84,58,38));S['card']=mix(q,gc,g)
q=fl(n,(232,234,232));v=nz(n,2.2);q*=(.93+.08*v[...,None]);g,gc=grime(n,.4,.15,(120,112,96));S['styro']=mix(q,gc,g)
flat('paper',(228,220,196),256,.07,5,.2);flat('concr',(140,136,128),384,.16,8,.4);flat('rub',(34,34,36),256,.2,8,.25);flat('soil',(58,42,30),128,.35,20);flat('rope',(178,152,104),128,.25,30);flat('blue_rope',(60,110,170),128,.2,30)
def cloth(k,c,n=256):
    y,x=np.mgrid[0:n,0:n];w=.9+.1*np.sin(x*np.pi/2)*np.sin(y*np.pi/2);q=fl(n,c)*w[...,None]*(.84+.26*fr(n,40)[...,None]);g,gc=grime(n,.3,.12);S[k]=mix(q,gc,g)
for k,c in dict(c_navy=(36,46,84),c_red=(158,34,32),c_wht=(222,216,200),c_grn=(48,84,62),c_gry=(110,108,104)).items():cloth(k,c)
def vinyl(k,c,n=256):
    q=fl(n,c)*(.88+.2*fr(n,50)[...,None]);cr=np.abs(fr(n,30)-.5);q=mix(q,c_(*c)*.35,st(.012-cr,0,.012)*.7);t=st(fr(n,30),.8,.83);q=mix(q,c_(206,186,130),t);S[k]=mix(q,c_(*c)*.4+.5,scr(n,30,26,seed=4)*.4)
vinyl('v_red',(170,30,30));vinyl('v_blu',(38,86,150));vinyl('v_blk',(34,32,34));vinyl('v_grn',(44,100,74));vinyl('v_brn',(98,56,34))
flat('net',(186,200,70),128,.2);flat('leaf1',(66,104,48),256,.4,14);flat('leaf2',(118,140,58),256,.4,14);flat('dry',(136,106,62),128,.3,12)
# ---------- 유리, 그릇, 음식
def glas(k,c,n=128):
    x=np.linspace(0,1,n);q=fl(n,c)*(.75+.35*fr(n,20)[...,None]);S[k]=q
for k,c in dict(g_brn=(72,38,16),g_grn=(26,80,46),g_clr=(158,180,180),g_blu=(50,98,150),g_blk=(26,26,30),g_amb=(202,132,34),g_foam=(246,238,216),g_dark=(22,24,28),g_lamp=(60,64,66)).items():glas(k,c)
for k,c in dict(k_wht=(228,226,216),k_brn=(96,56,32),k_cel=(140,164,140),k_blk=(44,38,36),k_ind=(52,72,122),k_clay=(168,104,72)).items():flat(k,c,128,.1,6,.12)
def food(k,c,d,n=128):S[k]=mix(fl(n,c)*(.75+.4*fr(n,14)[...,None]),c_(*d),st(nz(n,4),.55,.85))
food('f_meat',(126,64,32),(60,30,18));food('f_leek',(176,190,100),(120,150,60));food('f_bro',(150,96,44),(196,150,84));food('f_nood',(226,196,120),(190,150,80));food('f_cab',(196,212,140),(236,240,206));food('f_char',(38,28,24),(12,10,10));food('f_ember',(70,24,12),(255,120,30));food('f_rice',(236,232,220),(206,200,184));food('f_pink',(214,120,120),(240,190,186));food('f_edam',(100,150,52),(146,184,84));food('butt',(206,196,176),(180,110,60))
# ---------- 켜진 것
for k,c in dict(l_warm=(255,226,170),l_wht=(246,250,255),l_red=(240,40,30),l_amb=(255,180,80),l_grn=(80,230,130)).items():flat(k,c,64,.02)
for k,c in dict(x_blk=(30,30,32),x_wht=(228,228,222),x_red=(176,30,28),x_gry=(124,126,126),x_navy=(30,38,70),x_yel=(236,190,40),x_pink=(222,110,130),x_grn=(40,120,76),x_tape=(206,180,116),x_duct=(150,152,154)).items():flat(k,c,64,.06)
# 등갓 종이(골이 진 것). 가로 띠의 밝기 차
def lant(k,c,n=256):
    y=np.linspace(0,1,n);rib=.80+.2*np.abs(np.sin(y*np.pi*16))**.6;q=fl(n,c)*rib[:,None,None]*(.9+.14*fr(n,30)[...,None]);g,gc=grime(n,.2,.25,(80,50,30));S[k]=mix(q,gc,g)
lant('n_red',(214,40,30));lant('n_wht',(244,234,208));lant('n_yel',(248,196,40));lant('n_org',(240,120,36))
# ================= 글씨와 그림
K,W,R,Y,N,GN=(28,24,22),(246,242,230),(188,28,26),(248,206,50),(24,36,80),(22,82,56)
FN=dict(b='YujiBoku-Regular',m='YujiMai-Regular',d='DelaGothicOne-Regular',p='PottaOne-Regular',y='YuseiMagic-Regular',r='RocknRollOne-Regular',g='ZenKakuGothicNew-Bold',a='ZenAntique-Regular',o='DotGothic16-Regular');_f={}
def ft(k,s):
    if (k,s) not in _f:_f[k,s]=ImageFont.truetype(FD+FN[k]+'.ttf',int(s))
    return _f[k,s]
def T(d,x,y,t,s,c=K,f='g',mw=0,a='mm',w=0):
    s=int(s)
    while mw and s>9 and ft(f,s).getlength(t)>mw:s-=1
    d.text((x,y),t,font=ft(f,s),fill=c,anchor=a,stroke_width=w,stroke_fill=c)
def V(d,x,y0,y1,t,c=K,f='g',s=999,w=0):
    """세로쓰기. y0~y1을 채운다"""
    p=(y1-y0)/len(t);s=int(min(s,p*.98))
    for i,q in enumerate(t):
        if q in'ー~-':
            im=Image.new('L',(s*2,s*2));ImageDraw.Draw(im).text((s,s),q,font=ft(f,s),fill=255,anchor='mm');im=im.rotate(-90);d._image.paste(Image.new('RGB',im.size,c),(int(x-s),int(y0+p*(i+.5)-s)),im)
        else:d.text((x+(s*.22 if q in'っゃゅょッャュョ、。' else 0),y0+p*(i+.5)-(s*.12 if q in'っゃゅょッャュョ、。' else 0)),q,font=ft(f,s),fill=c,anchor='mm',stroke_width=w,stroke_fill=c)
def pic(k,w,h,bg,fn=None,wear=.35,glow=False):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);d._image=im
    if fn:fn(d,w,h)
    q=np.asarray(im)/255.
    if wear:
        n=max(w,h);m=(fr(n,n/7)*.10)[:h,:w];q=q*(1-.12*wear*2*fr(n,n/6)[:h,:w,None]);y=np.linspace(0,1,h)[:,None];t=np.clip(st(nz(n,2,n/8)[:h,:w],.68,1)*.4*wear+st(y+(fr(n,n/10)[:h,:w]-.5)*.4,.72,1.1)*.5*wear,0,.7);q=mix(q,c_(74,62,46),t);q=mix(q,q*.4+.5,st(scr(n,int(20*wear),40,seed=w+h)[:h,:w],.3,1)*.35)
    A[k]=q
def lines(d,x,y,w,n,s,c=(110,104,96),r=None):
    r=r or np.random.default_rng(int(x+y+w))
    for i in range(n):d.rectangle([x,y+i*s,x+w*r.uniform(.55,1),y+i*s+max(2,s//3)],fill=c)
_s=open(os.path.dirname(os.path.abspath(__file__))+'/tex4_pics.py',encoding='utf-8').read();exec(_s);A2={k:v for k,v in A.items() if k in _pl};A={k:v for k,v in A.items() if k not in _pl}
# 역 안에서 쓰는 깨끗한 재질(둘째 그림판). 손때와 옅은 긁힘만
def clean(k,c,v=.05,sc_=.18,n=256,brush=0):
    q=fl(n,c)*(1-v+2*v*fr(n,40)[...,None]);q=mix(q,c_(*c)*.6+.35,scr(n,26,50,seed=len(k)*5)*sc_);y=np.linspace(0,1,n)[:,None]
    if brush:q*=(.93+.12*nz(n,40,.7))[...,None]
    A2[k]=mix(q,c_(92,84,72),np.clip(st(y+(fr(n,24)-.5)*.3,.80,1.1)*.32+st(fr(n,20),.75,1)*.08,0,.5))
def clean_all():
    for k,c in dict(q_wht=(226,227,224),q_crm=(214,206,186),q_gry=(150,153,155),q_dk=(66,69,74),q_blk=(28,29,32),q_blu=(30,64,130),q_grn=(24,96,72),q_red=(186,34,40),q_yel=(240,196,40),q_org=(228,110,34),q_pur=(134,132,156),q_pnk=(238,150,180),q_lime=(150,196,40)).items():clean(k,c)
    clean('q_sus',(160,162,164),.05,.3,256,1);clean('q_gls',(40,50,54),.03,.05,128);clean('q_wood',(176,130,84),.06,.1,256);n=256;A2['q_wood']*=(.80+.3*nz(n,1.3,60))[...,None]
clean_all()
# ================= 한 장에 담기
def pack(items,W_,H_,pad=4):
    pos={};x=y=h=0
    for k,(w,t) in sorted(items.items(),key=lambda q:(-q[1][1],-q[1][0],q[0])):
        if x+w+2*pad>W_:x=0;y+=h;h=0
        pos[k]=(x+pad,y+pad,w,t);x+=w+2*pad;h=max(h,t+2*pad)
    return pos,y+h
def sheet(ALL,W_,H_,out):
    pos,used=pack({k:(v.shape[1],v.shape[0]) for k,v in ALL.items()},W_,H_);print(out,'쓴 높이',used,'/',H_);assert used<=H_
    M=np.zeros((H_,W_,3),'u1');amp=np.zeros((H_,W_),'f4')
    for k,(x,y,w,h) in pos.items():
        M[y-4:y+h+4,x-4:x+w+4]=np.pad((np.clip(ALL[k],0,1)*255).round().astype('u1'),((4,4),(4,4),(0,0)),'edge');amp[y-4:y+h+4,x-4:x+w+4]=2.2 if k in S and k[0] not in'lxg' else .25
    im=Image.fromarray(M);im.save(H+f'tex/{out}.png')
    # 요철: 그림의 밝기 차에서 높이를 어림한다(글씨는 거의 평평하게)
    L=G(np.asarray(im.convert('L')).astype('f4')/255,.7);dx,dy=np.gradient(L,axis=1)*amp,np.gradient(L,axis=0)*amp;nn=np.stack([-dx,dy,np.ones_like(L)],-1);nn/=np.linalg.norm(nn,axis=-1,keepdims=True);Image.fromarray(((nn*.5+.5)*255).round().astype('u1')).save(H+f'tex/{out}_n.png')
    return pos
def small(q,s):
    h,w=q.shape[:2];return np.asarray(Image.fromarray((q.clip(0,1)*255).astype('u1')).resize((int(w*s),int(h*s)),Image.LANCZOS))/255.
if __name__=='__main__':
    A={k:small(v,.73) if v.shape[0]*v.shape[1]>60000 else v for k,v in A.items()};import pickle;pickle.dump((S,A,A2),open('/tmp/pv/all.pkl','wb'))
    a=sheet({**S,**A},4096,4096,'prop_atlas4');b=sheet(A2,4096,3072,'prop_atlas5')
    json.dump(dict(sw={k:a[k] for k in S},pic={k:a[k] for k in A},pic2=b),open(H+'tex/atlas4.json','w'))
