"""서쪽 출구 북쪽 길의 그림 두 장의 칸. zna_atlas.png(간판, 포스터, 표지, 뚜껑)와 zna_win.png(창 너머 방)"""
AW,AH=4096,6144                                                              # 그릴 때의 크기. 저장은 4분의 3(3072 x 4608)
W_=[('drug',2000,220),('drugk',420,300),('kitsune',1100,440),('roku',1500,230),('shiori',1100,190),('gosen',1700,300),('gosenp',900,620),('sakyu',1000,270),('asagiri',1100,210),('sora',1300,330),('oak',1200,210),('kamome',1200,230),('hoshi',1800,200),('harunire',1000,220),('kake',1500,250),('taiko',1100,230),('nama',1500,330),('koromo',420,420),('hyaku',1500,260),('hanare',1300,260),('cin',900,640),('build',1000,170),('park',300,460)]
W_+=[('vs%d'%i,190,1150) for i in range(12)]+[('tp%d'%i,330,200) for i in range(14)]+[('bb%d'%i,860,600) for i in range(4)]+[('fp%d'%i,400,560) for i in range(8)]+[('ps%d'%i,400,560) for i in range(4)]+[('mn%d'%i,330,460) for i in range(3)]
W_+=[(k,240,240) for k in('t_np','t_ne','t_30','t_stop','t_ped')]+[('t_ow',360,130),('t_road',760,170),('t_road2',760,170),('bann',190,1150),('mh0',400,400),('mh1',400,400),('mh2',300,300),('grt',640,120),('mail',420,360),('dir',330,520),('elv',420,560),('door',300,560),('atm',420,300),('lab0',160,110),('lab1',160,110),('lab2',160,110),('chalk',300,420),('stk',300,200)]
A3K={};P3K={};_x=_y=_h=0
for _k,_w,_t in sorted(W_,key=lambda s:(-s[2],s[0])):
    if _x+_w+8>AW:_x=0;_y+=_h+8;_h=0
    P3K[_k]=(_x+4,_y+4,_w,_t);A3K[_k]=((_x+4.5)/AW,(_y+4.5)/AH,(_x+3.5+_w)/AW,(_y+3.5+_t)/AH);_x+=_w+8;_h=max(_h,_t)
USED3=_y+_h+8
assert USED3<=AH,USED3
AR3=lambda k:P3K[k][2]/P3K[k][3]
# 창 너머 방: 가로 8칸, 세로 5칸(512 x 409). 0~23은 위층(아래에서 올려다봄), 24~39는 1~2층(눈높이)
WW,WH_,NCX,NCY=4096,2048,8,5
def winuv(i,a=0.,b=0.,c=1.,d=1.):
    """방 i의 그림에서 가로 a~c, 세로 b~d(위가 0)"""
    x,y=i%NCX,i//NCX;e=.004;f=lambda t:e+(1-2*e)*t;return ((x+f(a))/NCX,(y+f(b))/NCY,(x+f(c))/NCX,(y+f(d))/NCY)
