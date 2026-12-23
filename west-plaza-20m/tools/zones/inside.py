"""배경 건물의 벽이 역 안을 가로지르지 않게 자른다. inside.json: 실내 구역의 바닥 윤곽(저장된 구역 데이터의 outline을 단순하게 만든 것, 지도 좌표)과 그 구역 천장 위 높이 top.
배경 상자는 PLATEAU의 건물 윤곽이라 역 건물 안쪽 벽과 바닥까지 들어 있다. 윤곽 안쪽에서는 top 아래를 빼고, 바깥에서 보이는 벽은 그대로 둔다"""
import json,os
import numpy as np
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
from shapely import prepare
REG=[(Polygon(r['poly']).buffer(0).buffer(-.12),float(r['top'])) for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'inside.json')))]
NEAR=[(g.buffer(1.7),t) for g,t in REG]                                       # 실내를 보고 선 벽은 윤곽 밖 1.7m까지(실내 벽과 거의 겹쳐 앞을 가림)
for g,_ in REG+NEAR:prepare(g)
def spans(a,b,n=None):
    """선분 a->b(지도 좌표)에서 실내에 드는 토막들 [(t0,t1,top)], t는 0~1. n은 벽이 보는 방향"""
    a,b=np.array(a,float)[:2],np.array(b,float)[:2];L=np.hypot(*(b-a));out=[]
    if L<1e-6:return out
    s=LineString([a,b])
    for (g,top),(g1,_) in zip(REG,NEAR):
        if n is not None:
            n_=np.array(n,float)[:2];n_/=max(np.hypot(*n_),1e-6);f=LineString([a+n_*2.2,b+n_*2.2])
            if f.intersection(g).length>.5*L or (L>6 and f.intersection(g).length>3):g=g1
        if not g.intersects(s):continue
        k=s.intersection(g)
        for q in getattr(k,'geoms',[k]):
            if q.geom_type!='LineString' or q.length<.05:continue
            t=sorted(float((np.array(c)-a)@(b-a)/L/L) for c in(q.coords[0],q.coords[-1]));out.append((t[0],t[1],top))
    return sorted(out)
def split(a,b,z0,n=None):
    """벽 선분을 아래 높이가 다른 토막으로: [(t0,t1,z0)]"""
    S=spans(a,b,n);T=sorted({0.,1.,*[t for s in S for t in s[:2]]});R=[]
    for u,v in zip(T,T[1:]):
        if v-u>1e-4:R.append((u,v,max([z0]+[p for s,e,p in S if s<=(u+v)/2<=e])))
    return R
def cutwall(p,o,d,n=None):
    """벽면 다각형 p(가로 t=o에서 d 방향 거리, 세로 z)에서 실내 부분을 뺌"""
    x0,_,x1,_=p.bounds
    if x1-x0<1e-3:return p
    o=np.array(o,float);d=np.array(d,float);S=spans(o+d*x0,o+d*x1,n)
    return p.difference(unary_union([box(x0+(x1-x0)*s,-999,x0+(x1-x0)*e,t) for s,e,t in S])) if S else p
def cutroof(p,zmax):
    """top보다 낮은 지붕·바닥 판에서 실내 부분을 뺌"""
    S=[g for g,t in REG if zmax<t and g.intersects(p)]
    return p.difference(unary_union(S)) if S else p
