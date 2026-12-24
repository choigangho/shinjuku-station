"""구운 결과를 plaza_W3.json/.bin으로 쓰고, 묶음의 머리 plaza.json에서 이 구역 몫(기둥, 벽 덩어리, 외곽, 세모 수)만 바꾼다. 여러 번 돌려도 같다.
쓰는 법: WORK=<폴더> python3 export_w3.py <쓸 data 폴더> <옛 plaza.json, plaza_W3.json이 있는 폴더>"""
import numpy as np,pickle,json,os,sys
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
O,OLD=sys.argv[1:3];WK=os.environ.get('WORK','/tmp/w3');D=pickle.load(open(WK+'/scene.pkl','rb'));K=pickle.load(open(WK+'/bake.pkl','rb'));M=D['mesh']
g=lambda v:np.stack([v[...,0]+120,v[...,2],-(v[...,1]-200)],-1).astype('<f4');gn=lambda v:np.stack([v[...,0],v[...,2],-v[...,1]],-1).astype('<f4');pg=lambda q:[[float(x)+120,-(float(y)-200)] for x,y in q];hf=lambda a:np.concatenate([a,np.ones(a.shape[:2]+(1,),a.dtype)],-1).astype('<f2')
old=json.load(open(OLD+'/plaza_W3.json'));head=json.load(open(OLD+'/plaza.json'));buf=bytearray()
def put(a):o=len(buf);buf.extend(a.tobytes());return [o,a.nbytes]
un=lambda a:[(p[0]-120,200-p[1]) for p in a];mine=lambda x,y:x<=-98 and 196<=y<270 and not(x>-104 and y>=231)
bl=lambda y:-113.9+(y-190)*.1816
cols=[[float(c[0])+120,-(float(c[1])-200),float(c[2])+.02,0.] for c in D['cols']];keep=[s for s in head['solids'] if not(lambda p:mine(p.x,p.y) and p.x<bl(p.y))(Polygon(un(s)).buffer(0).representative_point())]
sol=keep+[pg(q) for q in D['solids']];ol=unary_union([Polygon(un(head['outline'])).buffer(0),Polygon(D['outline']).buffer(.02)]).difference(Polygon([(-200,231.75),(-124.85,237.10),(-124.85,262),(-200,262)]));ol=max(getattr(ol,'geoms',[ol]),key=lambda p:p.area);oj=pg(ol.exterior.coords)
hc=[c for c in head['columns'] if not mine(c[0]-120,200-c[1]) and min(np.hypot(c[0]-q[0],c[1]-q[1]) for q in cols)>.3]+cols
man={k:old[k] for k in('group','title','parts','zone','route','raised','extra')};man.update(lamps=[[a+120,z,-(b-200)] for a,b,z,_ in D['lamps']],columns=cols,solids=[pg(q) for q in D['solids']],outline=oj)
nt=int(sum(len(m['f']) for m in M.values()));o=0;H=K['lm'].shape[0];S=[];lo,hi=np.full(3,1e9),np.full(3,-1e9)
for m in K['names']:
    s=M[m];n=len(s['v']);uv2=s['lm'].astype('f4').copy();k=uv2[:,0]>=0;uv2[k,1]*=4096/H;col=np.sqrt(np.clip(K['vc'][o:o+n]/16,0,1));o+=n;c=np.full((n,4),255,'u1');c[:,:3]=np.round(col*255)
    if n>65535 and 0:pass
    S.append(dict(name=m,n=n,v=put(g(s['v'])),nm=put(gn(s['n'])),uv=put(s['uv'].astype('<f4')),uv2=put(uv2),c=put(c),i=put(s['f'][:,::-1].astype('<i4'))));v=g(s['v']);lo=np.minimum(lo,v.min(0));hi=np.maximum(hi,v.max(0))
man.update(tris=[nt,old['tris'][1]],surfaces=S,box=[float(lo[0]),float(lo[2]),float(hi[0]),float(hi[2])],collision=put(g(D['col']).reshape(-1,3)),lightmap=dict(w=4096,h=H,d=put(hf(K['lm']))),env=dict(w=1024,h=512,d=put(hf(K['env'])),o=[K['env_o'][0]+120,K['env_o'][2],200-K['env_o'][1]]))
head.update(columns=hc,solids=sol,outline=oj,lamps=[l for l in head['lamps'] if not mine(l[0]-120,200-l[2])]+man['lamps'])
if 'tris' in head:head['tris']=[head['tris'][0]-old['tris'][0]+nt,head['tris'][1]]
open(O+'/plaza_W3.bin','wb').write(buf);json.dump(man,open(O+'/plaza_W3.json','w'));json.dump(head,open(O+'/plaza.json','w'));print('plaza_W3',round(len(buf)/1e6,1),'MB 세모',nt,'재질',len(S))
