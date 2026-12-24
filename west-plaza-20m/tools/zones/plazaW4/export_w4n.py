"""구운 결과를 plaza_W4.json/.bin으로 쓰고, 머리 plaza.json에 동쪽 광고 벽을 더한다. W5를 다시 내보냈다면 그다음에 돌린다.
쓰는 법: WORK=<폴더> python3 export_w4n.py <쓸 data 폴더> <옛 plaza_W4.json이 있는 폴더>"""
import numpy as np,pickle,json,os,sys
O,OLD=sys.argv[1:3];WK=os.environ.get('WORK','/tmp/w4');D=pickle.load(open(WK+'/scene.pkl','rb'));K=pickle.load(open(WK+'/bake.pkl','rb'));M=D['mesh']
g=lambda v:np.stack([v[...,0]+120,v[...,2],-(v[...,1]-200)],-1).astype('<f4');gn=lambda v:np.stack([v[...,0],v[...,2],-v[...,1]],-1).astype('<f4');pg=lambda q:[[float(x)+120,-(float(y)-200)] for x,y in q];hf=lambda a:np.concatenate([a,np.ones(a.shape[:2]+(1,),a.dtype)],-1).astype('<f2')
man=json.load(open(OLD+'/plaza_W4.json'));head=json.load(open(O+'/plaza.json'));buf=bytearray();ot=man['tris'][0]
def put(a):o=len(buf);buf.extend(a.tobytes());return [o,a.nbytes]
nt=int(sum(len(m['f']) for m in M.values()));o=0;H=K['lm'].shape[0];S=[];lo,hi=np.full(3,1e9),np.full(3,-1e9)
for m in K['names']:
    s=M[m];n=len(s['v']);uv2=s['lm'].astype('f4').copy();k=uv2[:,0]>=0;uv2[k,1]*=4096/H;c=np.full((n,4),255,'u1');c[:,:3]=np.round(np.sqrt(np.clip(K['vc'][o:o+n]/16,0,1))*255);o+=n;v=g(s['v']);lo=np.minimum(lo,v.min(0));hi=np.maximum(hi,v.max(0))
    S.append(dict(name=m,n=n,v=put(v),nm=put(gn(s['n'])),uv=put(s['uv'].astype('<f4')),uv2=put(uv2),c=put(c),i=put(s['f'][:,::-1].astype('<i4'))))
sol=[pg(q) for q in D['solids']];same=lambda q:any(np.hypot(*(np.mean(q,0)-np.mean(r,0)))<.3 for r in sol)
for d in(man,head):d['solids']=[q for q in d['solids'] if not same(q)]+sol                       # 두 번 돌려도 늘지 않는다
for d in(man,head):
    for x,y,r in D['newc']:
        if min(np.hypot(c[0]-x-120,c[1]-200+y) for c in d['columns'])>.3:d['columns'].append([x+120,200-y,r,0.0])
man.update(tris=[nt,man['tris'][1]],surfaces=S,box=[float(lo[0]),float(lo[2]),float(hi[0]),float(hi[2])],collision=put(g(D['col']).reshape(-1,3)),lightmap=dict(w=4096,h=H,d=put(hf(K['lm']))),env=dict(w=1024,h=512,d=put(hf(K['env'])),o=[K['env_o'][0]+120,K['env_o'][2],200-K['env_o'][1]]))
if 'tris' in head:head['tris'][0]+=nt-ot
open(O+'/plaza_W4.bin','wb').write(buf);json.dump(man,open(O+'/plaza_W4.json','w'));json.dump(head,open(O+'/plaza.json','w'));print('plaza_W4',round(len(buf)/1e6,1),'MB 세모',nt,'재질',len(S))
