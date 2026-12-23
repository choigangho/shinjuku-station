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
roomy=lambda p:min((c for c in ok if all((c[0]+a,c[1]+b) in ok for a in(-2,0,2) for b in(-2,0,2))),key=lambda c:(X[c[0]]-p[0])**2+(Y[c[1]]-p[1])**2)      # 격자 검사가 시작하는 자리: 둘레 0.5m가 빈 곳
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
from scipy.interpolate import CubicSpline
J_=json.load(open(D+'/tracks.json'));tc={k:CubicSpline(J_['y'],J_[k]) for k in J_ if k!='y'}
# 승강장마다 점 목록을 만든다. 다섯 승강장은 이 구역 안에서 이어지지 않으므로 따로 걷는다(WALK_RANGE로 나눔)
def tour(w,e,foot,west,box):
    """서쪽 가장자리를 따라 남쪽으로 갔다가 동쪽을 따라 돌아온다. west=False면 계단 상자의 서쪽은 막힌 틈"""
    x=lambda y,s:float(tc[w](y)+1.5+tc[e](y)-1.5)/2+s*(float(tc[e](y)-tc[w](y))/2-1.5-.95);Y=np.arange(18.,foot+16,-6.);P=[]
    for y in Y:P.append((x(y,-1 if west or y<box-2 else 1),y))
    P+=[(x(foot+9,0),foot+9),(x(foot+4.5,0),foot+4.5),'S'];P+=[(x(foot+9,0),foot+9)]+[(x(y,1),y) for y in Y[::-1]];return P
R=[];cur=None;bad=[]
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
G=json.load(open(os.environ['WORK']+'/feet.json'));K=[];SEED=[]
for q in G:
    P=tour(q['w'],q['e'],q['foot'],q['west'],q['box']);n0=len(R);cur=roomy(P[0]);R.append([*pt(cur),Z0]);SEED.append([round(float(v),2) for v in pt(cur)])
    for t in P[1:]:go(tuple(q['s']) if t=='S' else t)
    K.append([n0,len(R)-1])
P=np.array(R);print('나눠 걷기:',K);json.dump(K,open(os.environ['WORK']+'/ranges.json','w'))
J=json.load(open(D+'/zone.json'));J['seeds']=SEED;J['route']=[[round(float(v),2) for v in r] for r in R];json.dump(J,open(D+'/zone.json','w'),ensure_ascii=False)
print('지점',len(R),'길이',round(sum(float(np.linalg.norm(np.diff(P[a:b+1,:2],axis=0),axis=1).sum()) for a,b in K),1),'못 간 곳',bad)
