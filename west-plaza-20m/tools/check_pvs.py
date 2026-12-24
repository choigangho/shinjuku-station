"""보이는 칸 표(stream/pvs.json) 검사: 걷는 길의 자리마다 실제로 보이는 칸을 촘촘한 광선(한 화면 700x700, 여섯 방향)으로 구해, 표에서 빠진 것이 화면의 몇 %인지 센다.
쓰는 법: python3 tools/check_pvs.py game [자리 수]"""
import sys,json,re,numpy as np
G=sys.argv[1].rstrip('/')+'/';N=int(sys.argv[2]) if len(sys.argv)>2 else 150;sys.argv=['x',G];import stream as T
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
rng=np.random.default_rng(3);L=T.Lift();sc=rs.EmbreeScene();v=json.load(open(T.S+'pvs.json'));ck={(a,*k):i for i,(a,*k) in enumerate(v['ck'])};own=[];R=[]
for zi,n in enumerate(v['units']):
    h=json.load(open(T.S+n+'.json'));b=np.memmap(T.S+n+'.bin','u1','r');f=lambda a,t:np.frombuffer(b[a[0]:sum(a)].tobytes(),t);V=[];F=[];o=0;w=[]
    for c in h['chunks']:
        if c['m'] in T.SEE_THROUGH:continue
        V.append(f(c['v'],'u1')[:12*c['n']].view('<f4').reshape(-1,3));F.append(f(c['i'],'<u2' if c['n']<=65535 else '<u4').astype('i4').reshape(-1,3)+o);o+=c['n'];w.append(np.full(c['t'],ck[(zi,*c['k'])]))
    TriangleMesh(sc,L(np.concatenate(V),False if n not in L.i.get('jr',[]) else True),np.concatenate(F));own.append(np.concatenate(w))
    r=(json.load(open(T.D+n+'.json')).get('zone') or {}).get('route') or []
    if len(r)>1:r=np.array(r,float);r=np.c_[r[:,0]+120,r[:,2],200-r[:,1]];R.append((r,n in L.i.get('jr',[])))
s=open(G+'tests/walk.gd').read();s=s[s.index('const ROUTE'):];s=s[:s.index(']')];R+=[(np.array([[float(x) for x in a] for a in re.findall(r'Vector3\(([-\d.]+),([-\d.]+),([-\d.]+)\)',s)]),False)]*4
base=np.r_[0,np.cumsum([len(a) for a in own])];own=np.concatenate(own);C=np.array(v['cell']);KEY=np.array([[int(x) for x in k.split(',')] for k in v['draw']]);bad=[]
u=(np.arange(700)+.5)/350-1;X,Y=[a.ravel() for a in np.meshgrid(u,u)];one=np.ones_like(X);D=[np.stack(q,1) for q in((X,Y,one),(X,Y,-one),(one,X,Y),(-one,X,Y),(X,one,Y),(X,-one,Y))]
for q in range(N):
    r,jr=R[rng.integers(len(R))];i=rng.integers(len(r)-1);p=r[i]+(r[i+1]-r[i])*rng.random();p=L([p],jr)[0];g=np.maximum(abs((KEY+.5)*C-p)-C/2,0)@[1,3,1];b=g.min();see=set()      # world.gd의 _near와 같은 고르기
    h=sc.run(np.array([p+[0,.6,0]],'f4'),np.array([[0,-1,0]],'f4'),output=1)
    if b>6 or h['geomID'][0]<0 or h['tfar'][0]>1.2 or h['Ng'][0,1]>0:continue      # 바닥에 서 있지 않은 자리(길이 난간이나 구멍 위를 가로지른 곳)
    for k in KEY[g<(.8 if b<=.8 else b+3)]:see|=set(v['draw']['%d,%d,%d'%tuple(k)])
    d=D[rng.integers(6)];d=(d/np.linalg.norm(d,axis=1)[:,None]).astype('f4');o=np.repeat((p+[0,1.6,0])[None],len(d),0).astype('f4');live=np.arange(len(d));miss={}
    for _ in range(6):
        h=sc.run(o[live],d[live],output=1);m=h['geomID']>=0;live=live[m]
        if not len(live):break
        fr=np.einsum('ij,ij->i',h['Ng'][m],d[live])>0;c,k=np.unique(own[base[h['geomID'][m][fr]]+h['primID'][m][fr]],return_counts=True)
        for a,e in zip(c,k):
            if a not in see:miss[a]=miss.get(a,0)+e
        o[live]+=d[live]*(h['tfar'][m]+.002)[:,None];live=live[~fr]
    t=sum(miss.values())/len(d)*100;bad.append(t)
    if t>.02:print('빠짐 %.3f%%'%t,p.round(1),[(v['units'][v['ck'][a][0]],*v['ck'][a][1:],int(e)) for a,e in sorted(miss.items(),key=lambda x:-x[1])[:3]],flush=True)
bad=np.array(bad);print(f'자리 {len(bad)}곳: 빠진 것이 전혀 없음 {np.mean(bad==0)*100:.0f}%, 평균 {bad.mean():.4f}%, 가장 큰 곳 {bad.max():.3f}%')
