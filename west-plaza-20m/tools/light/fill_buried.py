"""틀이나 기둥 속에 꼭짓점이 묻혀 까맣게 구워진 판(가게 허리벽, 창틀, 기둥)의 정점색을, 같은 쪽을 보는 둘레 면의 빛으로 메운다. 모양은 바꾸지 않는다.
바깥에서는 되비친 하늘빛 때문에 빛이 0에 가까운 곳이 거의 없으므로, 0.01보다 어두운 정점만 묻힌 것으로 본다.
쓰는 법: python3 fill_buried.py <data 폴더> <구역>"""
import json,sys,numpy as np
from scipy.spatial import cKDTree
D,UN=sys.argv[1].rstrip('/')+'/',sys.argv[2];J=json.load(open(D+UN+'.json'));b=np.fromfile(D+UN+'.bin','u1');g=lambda a,t,k:b[a[0]:a[0]+a[1]].view(t).reshape(-1,k)
L=J['lightmap'];W,H=L['w'],L['h'];lm=g(L['d'],'<f2',4).reshape(H,W,4);V,N,E,A=[],[],[],[];Q,M=[],[]
for i,s in enumerate(J['surfaces']):
    v,n,u,c,f=g(s['v'],'<f4',3),g(s['nm'],'<f4',3),g(s['uv2'],'<f4',2),g(s['c'],'u1',4),g(s['i'],'<i4',3);k=np.where(u[:,0]<-.5)[0]
    V.append(v[k]);N.append(n[k]);E.append((c[k,:3]/255.)**2*16);A.append(np.c_[np.full(len(k),i),k])
    f=f[u[f[:,0],0]>-.5]                                                      # 라이트맵을 쓰는 세모는 안쪽 세 점에서 빛을 읽음
    for q in([.6,.2,.2],[.2,.6,.2],[.2,.2,.6]):
        if len(f):x=np.einsum('a,nab->nb',q,u[f])*[W,H];V.append(np.einsum('a,nab->nb',q,v[f]).astype('f4'));N.append(n[f[:,0]]);E.append(lm[np.clip(x[:,1].astype(int),0,H-1),np.clip(x[:,0].astype(int),0,W-1),:3].astype(float));A.append(np.full((len(f),2),-1))
V,N,E,A=map(np.concatenate,(V,N,E,A));l=E.mean(1);bad=np.where((A[:,0]>=0)&(l<.01)&(N[:,1]>-.3))[0];ok=np.where(l>.03)[0]
nb=np.round(N[bad]*2);m=0;key=np.round(N*2)                                    # 같은 쪽을 보는 것끼리 묶어서 찾음
for kd in np.unique(nb,axis=0):
    w=bad[(nb==kd).all(1)];o=ok[N[ok]@(kd/max(np.linalg.norm(kd),1e-6))>.80]
    if len(o)<4:continue
    d,j=cKDTree(V[o]).query(V[w],k=min(12,len(o)),distance_upper_bound=1.8);h=np.isfinite(d);r=h.sum(1)>=3;j=np.where(h,j,0);p=np.where(h,1/(d+.05),0);e=(E[o][j]*p[...,None]).sum(1)/np.maximum(p.sum(1),1e-9)[:,None]
    for a,x in zip(A[w[r]],e[r]):s=J['surfaces'][a[0]]['c'][0]+4*a[1];b[s:s+3]=np.round(np.sqrt(np.clip(x,0,16)/16)*255).astype('u1')
    m+=int(r.sum())
b.tofile(D+UN+'.bin');print(UN,'묻힌 정점',len(bad),'메운 것',m)
