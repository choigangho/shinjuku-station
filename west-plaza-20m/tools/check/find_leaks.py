"""서 있을 수 있는 자리에서 사방으로 광선을 쏘아, 앞면에 하나도 닿지 않고 빠져나가는 틈(하늘이 보이는 구멍)을 찾는다.
게임은 뒷면을 그리지 않으므로 뒷면은 그냥 지나간다. 쓰는 법: python3 find_leaks.py <data 폴더> <자리 csv: 지도 x,y,높이> x0,x1,y0,y1 구역,구역,…"""
import sys,json,numpy as np
from collections import Counter,defaultdict
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
D,csv,bx,us=sys.argv[1:5];x0,x1,y0,y1=map(float,bx.split(','));V=[];F=[];o=0;G=[];nm=[]
for u in us.split(','):
    j=json.load(open(f'{D}/{u}.json'));b=np.memmap(f'{D}/{u}.bin','u1','r');g=lambda a,t,w:np.frombuffer(b[a[0]:a[0]+a[1]].tobytes(),t).reshape(-1,w)
    for s in j['surfaces']:
        if s['name'] in('kglasst','jfilm','glass') or 'sky' in s['name'] or u.endswith('_far') or not s['i'][1]:continue
        v=g(s['v'],'<f4',3);f=g(s['i'],'<i4',3)[:,::-1];V.append(np.c_[v[:,0]-120,200-v[:,2],v[:,1]]);F.append(f+o);o+=len(v);G.append(np.full(len(f),len(nm)));nm.append(u+':'+s['name'])
V=np.concatenate(V).astype('f4');F=np.concatenate(F);G=np.concatenate(G);S=rs.EmbreeScene();TriangleMesh(S,V[F]);T=V[F];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
q=np.loadtxt(csv,delimiter=',');q=q[(q[:,0]>x0)&(q[:,0]<x1)&(q[:,1]>y0)&(q[:,1]<y1)&(q[:,3]>0)];q=q[(np.round(q[:,0]/.4)%3==0)&(np.round(q[:,1]/.4)%3==0)]
n=1500;i=np.arange(n)+.5;z=1-2*i/n;a=np.pi*(1+5**.5)*i;d=np.c_[np.cos(a)*np.sqrt(1-z*z),np.sin(a)*np.sqrt(1-z*z),z].astype('f4');print('자리',len(q),flush=True)
C=defaultdict(list)
for p in q:
    fz=max(0.,p[2]-.75) if p[2]>1.2 else 0.    # 셋째 값은 실제 높이: 지은 높이로 되돌린다
    e=np.array([p[0],p[1],fz+1.5],'f4');o_=np.tile(e,(n,1));k=np.arange(n);first=np.full(n,-1);fp=np.zeros((n,3),'f4')
    for _ in range(14):
        h=S.run(o_[k],d[k]);m=h<0
        for r in k[m]:
            w=fp[r] if first[r]>=0 else e+d[r]*min((5.5-e[2])/d[r,2] if d[r,2]>0 else (0-e[2])/d[r,2],40);C[(nm[G[first[r]]] if first[r]>=0 else '빈 곳',*np.round(w/1.).astype(int))].append((*np.round(e,1),*np.round(d[r],2)))
        k=k[~m];h=h[~m]
        if not len(k):break
        t=((T[h,0]-o_[k])*N[h]).sum(1)/(d[k]*N[h]).sum(1);back=(d[k]*N[h]).sum(1)>0;hp=o_[k]+d[k]*t[:,None];s=back&(first[k]<0);first[k[s]]=h[s];fp[k[s]]=hp[s];o_[k]=hp+d[k]*.002;k=k[back]
for k,v in sorted(C.items(),key=lambda t:-len(t[1]))[:60]:print(len(v),k[0],tuple(int(c) for c in k[1:]),'예',[round(float(c),2) for c in v[0]])
print('새는 광선',sum(map(len,C.values())))
