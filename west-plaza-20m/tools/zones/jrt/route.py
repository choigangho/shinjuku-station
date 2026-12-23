"""걷기 검사 경로를 만들어 zone.json에 적는다. 지은 뒤 WORK를 정하고 돌린다: python3 route.py"""
import json,os,pickle,heapq,numpy as np
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
from shapely.prepared import prep
D=os.path.dirname(os.path.abspath(__file__));S=pickle.load(open(os.environ['WORK']+'/scene.pkl','rb'));o=Polygon(S['outline']);Z0=5.1
SL=[Polygon(p) for z,s,p in S['raised'] if s];ob=[Polygon(p).buffer(0) for p in S['solids']]
free=o.buffer(-.40).difference(unary_union(ob+SL).buffer(.40));fr=prep(free);g=.25;x0,y0,x1,y1=o.bounds
X=np.arange(x0,x1,g);Y=np.arange(y0,y1,g);ok={(i,j) for i,x in enumerate(X) for j,y in enumerate(Y) if fr.contains(Point(x,y))};pt=lambda c:(float(X[c[0]]),float(Y[c[1]]))
near=lambda p:min(ok,key=lambda c:(X[c[0]]-p[0])**2+(Y[c[1]]-p[1])**2)
def path(a,b):
    q=[(0,a)];co={a:0};fm={a:None}
    while q:
        _,c=heapq.heappop(q)
        if c==b:break
        for d in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
            n=(c[0]+d[0],c[1]+d[1])
            if n in ok and (d[0]==0 or d[1]==0 or ((c[0]+d[0],c[1]) in ok and (c[0],c[1]+d[1]) in ok)):
                k=co[c]+np.hypot(*d)
                if k<co.get(n,1e9):co[n]=k;fm[n]=c;heapq.heappush(q,(k+np.hypot(n[0]-b[0],n[1]-b[1]),n))
    if b not in fm:return None
    r=[b]
    while fm[r[-1]] is not None:r.append(fm[r[-1]])
    return r[::-1]
J_=json.load(open(D+'/tracks.json'));mx=lambda y:float(np.interp(y,J_['y'],(np.array(J_['4'])+np.array(J_['3']))/2));STR=json.load(open(os.environ['WORK']+'/stairs.json'))
# (y, 승강장 가운데에서 동쪽으로 m). 서쪽 길로 남쪽 끝까지 갔다가 동쪽 길로 돌아온다
T=[(47.5,0),'D',(47,-2),(43,-1),(41,-2.4),(35,-2.4),(30,0),(27,-2),(24.5,0),(20,-2.9),(12,-3.2),(8,0),(6,3),(1,-3),(-1,0),(-6,-3.2),(-12,-3),(-18.5,0),(-24,3),(-31,-3.4),(-38,0),(-50,-3.4),(-52.5,-.6),(-60,-3.6),(-60,-.6),(-65,3),(-68,-3.8),(-73,-3.8),(-78,-3.7),(-88,-3.4),(-91.5,0),(-97,-2.8),(-101,0),(-104.5,-3.5),(-112,-3.6),(-120,-3.5),(-123,0),(-128,3.4),(-138,-2),(-150,-2.4),(-164,2),(-172,0),(-184,-3),(-186.3,0),(-192,-2.9),(-199,-2.9),(-205,-3),(-206,0),(-212,-3),(-219,-2.9),(-226,0),(-230,-2.6),(-237,-2.4),(-240.3,0),(-243.8,-1.6),(-249,-1.5),(-254.5,0),(-250,1.6),(-243.5,1.6),(-240.5,1.),(-236,2.5),(-229,2.6),(-226,1),(-220,2.8),(-213,2.9),(-206.5,2.8),(-203,3),(-195,3),(-190,3.2),(-186.5,1),(-181,2.4),(-170,3),(-156,2.6),(-146,-1),(-138,2),(-126,0),(-121,3.4),(-112,3.2),(-105,2),(-97,3),(-92,1),(-86,3.6),(-76,3.6),(-73,2),(-66.5,1),(-61.8,3.3),(-55,0),(-46,2.4),(-34,2.6),(-27,-2),(-20,2),(-14,3.4),(-5,3.4),(1,2),(10,3.8),(22,3.6),(26,1),(31,3.4),(36,2.8),(41,2.6),(44,1),(48.5,-.5)]
T=[t if isinstance(t,str) else (mx(t[0])+t[1],t[0]) for t in T]
R=[];cur=near(T[0]);bad=[]
def go(t):
    global cur
    b=near(t);p=path(cur,b)
    if np.hypot(pt(b)[0]-t[0],pt(b)[1]-t[1])>1:print('먼 목표',t,pt(b))
    if p is None:bad.append(t);return
    if not R:R.append([*pt(cur),Z0])
    i=0
    while i<len(p)-1:
        j=len(p)-1
        while j>i+1 and (np.hypot(p[j][0]-p[i][0],p[j][1]-p[i][1])*g>28 or not fr.contains(LineString([pt(p[i]),pt(p[j])]))):j-=1
        R.append([*pt(p[j]),Z0]);i=j
    cur=b
for t in T[1:]:
    if isinstance(t,str):
        s=STR[t];o_,d=np.array(s['o']),np.array(s['d']);go(o_-d*.9);n=np.array([-d[1],d[0]]);w=s['hw']-.45;L=s['L']
        for a,b,z in((-.6,-w,0),(5.2,-w,-2.38),(L,-w,-5.1),(L,w,-5.1),(5.2,w,-2.38),(-.6,w,0)):R.append([*(o_+d*a+n*b),Z0+z])
        cur=near(R[-1][:2])
    else:go(t)
P=np.array(R);C=[0]                                                      # 220m쯤씩 나눠 걷는다
for q in range(1,len(R)-1):
    if np.linalg.norm(np.diff(P[C[-1]:q+1,:2],axis=0),axis=1).sum()>220:C.append(q)
C.append(len(R)-1);K=[[a,b] for a,b in zip(C,C[1:])];print('나눠 걷기:',K);json.dump(K,open(os.environ['WORK']+'/ranges.json','w'))
J=json.load(open(D+'/zone.json'));J['route']=[[round(float(v),2) for v in r] for r in R];json.dump(J,open(D+'/zone.json','w'),ensure_ascii=False)
print('지점',len(R),'길이',round(float(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1).sum()),1),'못 간 곳',bad)
