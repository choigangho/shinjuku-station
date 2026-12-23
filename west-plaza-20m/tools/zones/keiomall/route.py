"""걷기 검사 경로를 만든다. 지은 뒤(scene.pkl) 돌리면 가게 안까지 모두 들르는 경로를 zone.json에 적는다. python3 route.py"""
import json,os,pickle,heapq,numpy as np
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
from shapely.prepared import prep
D=os.path.dirname(os.path.abspath(__file__));S=pickle.load(open(os.environ.get('WORK','/tmp/zone-work')+'/scene.pkl','rb'));o=Polygon(S['outline'])
ob=[Polygon(p).buffer(0) for p in S['solids']]+[Point(x,y).buffer(r) for x,y,r,_ in S['cols']]
free=o.buffer(-.40).difference(unary_union(ob).buffer(.40));fr=prep(free);x0,y0,x1,y1=o.bounds;g=.3;ok={}
TS=[(-400,-1.15),(-43,-1.15),(-9,.6),(52,.6),(88,0.),(400,0.)];zf=lambda p:float(np.interp((p[0]+164)*-.1164+p[1]*.9932,[a for a,_ in TS],[b for _,b in TS]))
X=np.arange(x0,x1,g);Y=np.arange(y0,y1,g);ok={(i,j) for i,x in enumerate(X) for j,y in enumerate(Y) if fr.contains(Point(x,y))}
pt=lambda c:(X[c[0]],Y[c[1]])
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
T=[(-155.6,-90),(-131,-85.5),(-134,-93),(-142,-97.5),(-150,-103),(-160.5,-113.5),(-171,-120),(-161.5,-129.5),(-165.5,-117),(-170,-107.5),(-165.8,-96),(-160.6,-82.5),(-142,-76),(-150,-68),(-162,-75.5),(-163.5,-64),(-152,-55),(-164.5,-55),(-172,-48),(-153,-47),(-166,-40),(-159.5,-38),(-160.8,-20),(-163.6,-14),(-160.5,.8),(-156,3.6),(-159.8,6.5),(-171.5,-3.4),(-181.4,-5.9),(-166.8,9),(-168.3,33),(-151,44),(-152,45.5),(-188,40),(-171,43),(-170,60),(-176.5,66),(-174.5,88),(-162.5,95),(-177,95),(-168,110),(-162.5,121.5),(-168.5,125),(-172.5,146),(-165.6,145),(-169,110),(-171.5,80),(-168,42),(-164.5,5),(-160,-35),(-157,-66),(-155.6,-90)]
R=[];c=near(T[0]);bad=[]
for t in T[1:]:
    b=near(t)
    if np.hypot(pt(b)[0]-t[0],pt(b)[1]-t[1])>2:print('먼 목표',t,pt(b))
    p=path(c,b)
    if p is None:bad.append(t);continue
    i=0
    if not R:R.append(pt(c))
    while i<len(p)-1:                                                       # 곧게 보이는 데까지 한 번에(28m 이내)
        j=len(p)-1
        while j>i+1 and (np.hypot(p[j][0]-p[i][0],p[j][1]-p[i][1])*g>28 or not fr.contains(LineString([pt(p[i]),pt(p[j])]))):j-=1
        R.append(pt(p[j]));i=j
    c=b
print('못 가는 목표',bad,'지점',len(R),'거리',round(sum(np.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(R,R[1:])),1))
Z=json.load(open(D+'/zone.json'));Z['route']=[[round(float(x),2),round(float(y),2),round(zf((x,y)),2)] for x,y in R];json.dump(Z,open(D+'/zone.json','w'),ensure_ascii=False)
