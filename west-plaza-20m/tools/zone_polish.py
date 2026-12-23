"""새 구역(zones/*)의 어색한 곳을 고치는 공용 도구. polish.py의 문·승강기·점자블록 도우미를 구역 좌표틀에서 쓴다.
쓰는 법: import zone_polish as ZP. 좌표틀 F는 kit.Fr. 이음매 간격, 문틀, 손잡이, 단추판의 크기는 모두 추정(흔한 치수)."""
import os,numpy as np
_n=dict(np=np,os=os,KZ=.60,PZ=-2.10);exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'polish.py')).read(),'polish','exec'),_n)
door,lay,pdisc=_n['door'],_n['lay'],_n['pdisc']
def seams(F,x0,x1,z0,z1,step=1.2,rows=(),base=.10,mat='mbase',top=False,ends=False):
    """앞면(y=0)에 세로·가로 이음매와 걸레받이. 문이나 그림은 이보다 앞으로 나와 있어야 한다"""
    L=x1-x0;k=max(1,int(round(L/step)));d=L/k
    for i in range(0 if ends else 1,k+(1 if ends else 0)):F.quad('mbase',(x0+i*d-.0025,-.003,z0+base),(.005,0,0),(0,0,z1-z0-base),sub=(1,4))
    for z in rows:F.quad('mbase',(x0,-.003,z0+z),(L,0,0),(0,0,.005),sub=(max(1,int(L)),1))
    if base:F.quad(mat,(x0,-.008,z0),(L,0,0),(0,0,base),sub=(max(1,int(L)),1));F.quad('steel',(x0,-.008,z0+base),(L,0,0),(0,0,.006))
    if top:F.quad('msteel',(x0,-.006,z1-.05),(L,0,0),(0,0,.05),sub=(max(1,int(L)),1))
def lift(F,w=1.0,h=2.1,frame='steel',leaf='msteel',win=False,panel=1):
    """승강기 문: 두꺼운 문틀, 안쪽으로 들어간 두 짝, 문턱, 층 표시등, 단추판(panel=1이면 오른쪽)"""
    a=w/2;t=.12
    for p,q in((-a-t,-a),(a,a+t)):F.box(frame,p,q,-.055,0,0,h+t,'xXy',res=.1)
    F.box(frame,-a,a,-.055,0,h,h+t,'yz',res=.1);F.box('steel',-a,a,-.055,0,0,.008,'yZ');F.quad('blackm',(-a,-.002,.008),(w,0,0),(0,0,h-.008))
    for s in(-1,1):
        p,q=sorted((s*.004,s*(a-.002)));F.quad(leaf,(p,-.010,.012),(q-p,0,0),(0,0,h-.014),sub=(2,6))
        if win:x=(p+q)/2;F.box('blackm',x-.105,x+.105,-.014,-.010,.88,1.82,'xXyzZ');F.quad('glass',(x-.09,-.016,.90),(.18,0,0),(0,0,.90))
    F.box('blackm',-.17,.17,-.062,-.055,h+.025,h+.095,'xXyzZ');F.quad('ledblue',(-.05,-.064,h+.045),(.1,0,0),(0,0,.03))
    x=(a+t+.17)*panel;F.box('steel',x-.07,x+.07,-.022,0,.88,1.24,'xXyzZ');F.quad('blackm',(x-.045,-.024,1.13),(.09,0,0),(0,0,.07))
    for z in(.97,1.05):pdisc(F,'mbase',x,z,.021,-.0235,12);pdisc(F,'white',x,z,.015,-.025,12)
def tactile(B,S,z,ok=lambda c:True,pads=(),near=None):
    """S: [(시작, 끝)] 세계 좌표의 유도선 가운데. 만나는 곳과 pads(중심선 양 끝: 계단·에스컬레이터 앞)에는 점형 블록"""
    P=[]
    for a,b in pads:
        a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));d=(b-a)/L;m=np.array([-d[1],d[0]]);n=max(1,int(round(L/.3)));h=L/n/2;P.append((a,b,d,m,L))
        for i in range(n):
            c=a+d*(2*i+1)*h
            if ok(c):B.box('bdots',(*c,z),d*(h-.002),m*.148,.008,uvm=.3)
    def free(c):return ok(c) and not any(-.05<(c-a)@d<L+.05 and abs((c-a)@m)<.27 for a,b,d,m,L in P)
    def st(c,d,m,h):
        B.box('ktac',(*c,z),d*h,m*.148,.004,uvm=.6);l=h-.013
        for q in range(4):o=c+m*(-.1125+.075*q);B.quad('ktac',(*(o-d*l-m*.012),z+.0085),(*(d*2*l),0),(*(m*.024),0),uvm=.6)
    n=lay([(a,b,1) for a,b in S],st,lambda c,d,m,h:B.box('bdots',(*c,z),d*(h-.002),m*(h-.002),.008,uvm=.3),free);print('점자블록 선',len(S),'만나는 곳',n)
