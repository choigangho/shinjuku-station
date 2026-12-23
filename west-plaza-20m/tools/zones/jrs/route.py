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
T=[(41,-101),(39,-96.5),(41.6,-87.5),(36.5,-78),(37.5,-72.5),(33.6,-68),(33.5,-58),(35.5,-60),(37.5,-68),(38,-72.5),(40.5,-78),(44.4,-88),(45.8,-96),(43,-98),(43.3,-101),(46.5,-104.5),(46,-108.3),(42.5,-108.4),(39.8,-105),(41,-112),(43,-123),(46,-126.8),(47.5,-126.2),(49.5,-125.5),(50.8,-123),(48.5,-112),(49.6,-118),(51.5,-126),(48,-135),(46,-141),(52,-141),(48,-150.5),(54.5,-155),(50.5,-160),(56,-169),(54,-178),(59,-184),(55.5,-188),(56.5,-192),(63,-192),(65.8,-196),(66.5,-203),(60,-204.1),(58.6,-198),(59.5,-207),(62,-214.5),(67,-214.2),(69,-209),(69.5,-217),(64.5,-217.6),(62.5,-222),(64.5,-227.4),(71.5,-227),(71,-220),(72.5,-230),(68,-234),(72.5,-239),(67,-240.5),(70,-247),(75.8,-250),(78,-262),(76,-266.5),(71.5,-265.5),(68.5,-252),(74,-275),(79.5,-281),(77,-283),(74.6,-281),(70.5,-262),(66.5,-245),(63.5,-232),(61,-219),(57.6,-200),(53,-178),(46.5,-146),(41.5,-116),(40,-101)]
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
for t in T[1:]:go(t)
P=np.array(R);C=[0]                                                      # 220m쯤씩 나눠 걷는다
for q in range(1,len(R)-1):
    if np.linalg.norm(np.diff(P[C[-1]:q+1,:2],axis=0),axis=1).sum()>220:C.append(q)
C.append(len(R)-1);K=[[a,b] for a,b in zip(C,C[1:])];print('나눠 걷기:',K);json.dump(K,open(os.environ['WORK']+'/ranges.json','w'))
J=json.load(open(D+'/zone.json'));J['route']=[[round(float(v),2) for v in r] for r in R];json.dump(J,open(D+'/zone.json','w'),ensure_ascii=False)
print('지점',len(R),'길이',round(float(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1).sum()),1),'못 간 곳',bad)
