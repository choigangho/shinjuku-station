"""구운 결과를 plaza_W5.json/.bin으로 쓰고, 묶음 머리 plaza.json에서 이 구역 몫(기둥, 벽 덩어리, 등, 계단참, 세모 수)을 바꾼다. trim_w34.py 다음에 돌린다.
쓰는 법: WORK=<폴더> python3 export_w5.py <쓸 data 폴더> <옛 plaza.json, plaza_W5.json이 있는 폴더>"""
import numpy as np,pickle,json,os,sys
O,OLD=sys.argv[1:3];WK=os.environ.get('WORK','/tmp/w5b');D=pickle.load(open(WK+'/scene.pkl','rb'));K=pickle.load(open(WK+'/bake.pkl','rb'));M=D['mesh']
g=lambda v:np.stack([v[...,0]+120,v[...,2],-(v[...,1]-200)],-1).astype('<f4');gn=lambda v:np.stack([v[...,0],v[...,2],-v[...,1]],-1).astype('<f4');pg=lambda q:[[float(x)+120,-(float(y)-200)] for x,y in q];hf=lambda a:np.concatenate([a,np.ones(a.shape[:2]+(1,),a.dtype)],-1).astype('<f2')
old=json.load(open(OLD+'/plaza_W5.json'));head=json.load(open(OLD+'/plaza.json'));buf=bytearray()
def put(a):o=len(buf);buf.extend(np.ascontiguousarray(a).tobytes());return [o,a.nbytes]
mine=lambda x,z:(x-120)-.1816*(200-z)+148.404>0 and 168<=200-z<231 and x-120<-66                 # 새로 지은 자리
sol=[q for q in head['solids'] if not mine(*np.mean(q,0))]+[pg(q) for q in D['solids']];cols=[c for c in head['columns'] if not mine(c[0],c[1])]
ra=[dict(r,poly=pg(r['poly'])) for r in D['raised']];man={k:old[k] for k in('group','title','parts','zone','route','extra','outline')}
man.update(raised=old['raised']+ra,lamps=[[a+120,z,-(b-200)] for a,b,z,_ in D['lamps']],columns=[c for c in old['columns'] if not mine(c[0],c[1])],solids=[q for q in old['solids'] if not mine(*np.mean(q,0))]+[pg(q) for q in D['solids']])
nt=int(sum(len(m['f']) for m in M.values()));o=0;H=K['lm'].shape[0];S=[];lo,hi=np.full(3,1e9),np.full(3,-1e9)
for m in K['names']:
    s=M[m];n=len(s['v']);uv2=s['lm'].astype('f4').copy();k=uv2[:,0]>=0;uv2[k,1]*=4096/H;c=np.full((n,4),255,'u1');c[:,:3]=np.round(np.sqrt(np.clip(K['vc'][o:o+n]/16,0,1))*255);o+=n;v=g(s['v']);lo=np.minimum(lo,v.min(0));hi=np.maximum(hi,v.max(0))
    S.append(dict(name=m,n=n,v=put(v),nm=put(gn(s['n'])),uv=put(s['uv'].astype('<f4')),uv2=put(uv2),c=put(c),i=put(s['f'][:,::-1].astype('<i4'))))
man.update(tris=[nt,old['tris'][1]],surfaces=S,box=[float(lo[0]),float(lo[2]),float(hi[0]),float(hi[2])],collision=put(g(D['col']).reshape(-1,3)),lightmap=dict(w=4096,h=H,d=put(hf(K['lm']))),env=dict(w=1024,h=512,d=put(hf(K['env'])),o=[K['env_o'][0]+120,K['env_o'][2],200-K['env_o'][1]]))
T=[json.load(open(f'{O}/plaza_{u}.json')) for u in('W3','W4')];T0=[json.load(open(f'{OLD}/plaza_{u}.json')) for u in('W3','W4')]
own=lambda l:200-l[2]>=160 and 200-l[2]<231 and (l[0]-120)-.1816*(200-l[2])+148.404>0
head.update(columns=cols,solids=sol,raised=head['raised']+ra,lamps=[l for l in head['lamps'] if not own(l)]+man['lamps'])
if 'tris' in head:head['tris'][0]+=nt-old['tris'][0]+sum(a['tris'][0]-b['tris'][0] for a,b in zip(T,T0))
open(O+'/plaza_W5.bin','wb').write(buf);json.dump(man,open(O+'/plaza_W5.json','w'));json.dump(head,open(O+'/plaza.json','w'));gz=O+'/plaza_W5.bin.gz';os.path.exists(gz) and os.remove(gz);print('plaza_W5',round(len(buf)/1e6,1),'MB 세모',nt,'재질',len(S))
