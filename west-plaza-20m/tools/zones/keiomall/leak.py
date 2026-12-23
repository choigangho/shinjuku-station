"""벽 틈 찾기: 걷는 곳에서 수평과 위아래로 광선을 쏘아 아무 면에도 안 닿거나 뒷면에 닿는 곳을 모은다. python3 leak.py"""
import os,pickle,numpy as np
from shapely.geometry import Polygon,Point
from shapely.prepared import prep
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
S=pickle.load(open(os.environ.get('WORK','/tmp/zone-work')+'/scene.pkl','rb'));V=[];F=[];o=0;nm=[]
for k,g in S['mesh'].items():
    if k.split('|')[0]=='kglasst':continue
    V.append(g['v']);F.append(g['f']+o);o+=len(g['v']);nm+=[k]*len(g['f'])
V=np.concatenate(V).astype('f4');F=np.concatenate(F);sc=rs.EmbreeScene();TriangleMesh(sc,V[F].astype('f4'));from shapely.ops import unary_union;P=prep(Polygon(S['outline']).buffer(-.35).difference(unary_union([Polygon(q).buffer(.1) for q in S['solids']]+[Point(x,y).buffer(r+.1) for x,y,r,_ in S['cols']])));x0,y0,x1,y1=Polygon(S['outline']).bounds
TS=[(-400,-1.15),(-43,-1.15),(-9,.6),(52,.6),(88,0.),(400,0.)];O=[];rng=np.random.default_rng(1)
for x in np.arange(x0,x1,1.1):
    for y in np.arange(y0,y1,1.1):
        if P.contains(Point(x,y)):O.append((x,y,np.interp((x+164)*-.1164+y*.9932,[a for a,_ in TS],[b for _,b in TS])+1.5))
O=np.array(O,'f4');H={}
for e in(-.35,-.12,0,.12,.35):
    a=np.linspace(0,2*np.pi,361)[:-1]+e;d=np.stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.full(360,np.sin(e))],1).astype('f4');oo=np.repeat(O,360,0);dd=np.tile(d,(len(O),1)).astype('f4');r=sc.run(oo,dd,output=1);m=r['primID'];hit=m>=0;gn=np.cross(V[F[m,1]]-V[F[m,0]],V[F[m,2]]-V[F[m,0]]);bk=hit&((gn*dd).sum(1)>0)
    t=np.where(hit,r['tfar'],3.);p=oo+dd*t[:,None]
    for kind,q in(('없음',~hit),('뒷면',bk)):
        for i in np.where(q)[0]:
            if kind=='뒷면':key=(kind,nm[m[i]],*np.round(p[i,:2]).astype(int))
            else:
                # 외곽선과 만나는 곳
                u=oo[i,:2];w=dd[i,:2]/np.hypot(*dd[i,:2]);s=np.arange(.3,60,.25);c=u+s[:,None]*w;k_=next((j for j,cc in enumerate(c) if not P.contains(Point(cc))),0) if len(H)<4000 else 0;key=(kind,'',*np.round(c[k_]).astype(int))
            H[key]=H.get(key,0)+1
for k,v in sorted(H.items(),key=lambda x:-x[1])[:45]:print(*k,v)
