"""새로 놓은 물건이 걷기 검사의 길을 막으면 돌아가는 점을 끼워 넣는다. zone.py를 지은 뒤 WORK 폴더의 outz.pkl(걷는 구역)을 읽고 zone.json의 route를 고침
쓰는 법: WORK=<폴더> python3 fix_route.py"""
import json,os,pickle,re,numpy as np
from shapely.geometry import LineString,Point
from shapely import contains_xy
from skimage.graph import route_through_array
D=os.path.dirname(os.path.abspath(__file__));Z=json.load(open(D+'/zone.json'));O=pickle.load(open(os.environ['WORK']+'/outz.pkl','rb'));K=O.buffer(-.40);S=.15
R=Z['route'];x0,y0,x1,y1=O.bounds;xs,ys=np.arange(x0,x1,S),np.arange(y0,y1,S);G=contains_xy(K,*np.meshgrid(xs,ys));C=np.where(G,1.,1e6);W=O.buffer(-.7);C[G&~contains_xy(W,*np.meshgrid(xs,ys))]=3.
ij=lambda p:(int(np.clip(round((p[1]-y0)/S),0,len(ys)-1)),int(np.clip(round((p[0]-x0)/S),0,len(xs)-1)));far=O.buffer(2.5)
def near(p):
    if K.contains(Point(p[:2])) or not far.contains(Point(p[:2])):return p
    q=K.exterior.interpolate(K.exterior.project(Point(p[:2]))) if K.geom_type=='Polygon' else None
    from shapely.ops import nearest_points
    q=nearest_points(K,Point(p[:2]))[0];return p if q.distance(Point(p[:2]))>1.5 else [round(q.x,2),round(q.y,2),*p[2:]]
Q=[near(p) for p in R];out=[Q[0]];n=0;OK=O.buffer(-.36)
for a,b in zip(Q,Q[1:]):
    if K.buffer(.03).contains(Point(a[:2])) and K.buffer(.03).contains(Point(b[:2])) and not OK.contains(LineString([a[:2],b[:2]])):
        P,c=route_through_array(C,ij(a),ij(b),fully_connected=True)
        if c<1e6:
            L=LineString([(xs[j],ys[i]) for i,j in P]).simplify(.12);cc=list(L.coords)[1:-1];t=[L.project(Point(q))/L.length for q in cc];out+=[[round(q[0],2),round(q[1],2),*[round(u+(v-u)*k,2) for u,v in zip(a[2:],b[2:])]] for q,k in zip(cc,t)];n+=len(cc)
        else:print('길 없음',a,b)
    out.append(b)
mv=sum(p!=q for p,q in zip(R,Q));Z['route']=out;json.dump(Z,open(D+'/zone.json','w'),ensure_ascii=False,indent=1);print('옮긴 점',mv,'끼운 점',n,'모두',len(out))
