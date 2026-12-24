"""1632 모퉁이 가게의 방이 가림벽 밖으로 삐져나온 것을 벽 안으로 밀어 넣음(구운 뒤 고침)"""
import json,sys,numpy as np
D=sys.argv[1];go=len(sys.argv)>2;J=json.load(open(D+'/z_ogado_N5.json'));b=np.fromfile(D+'/z_ogado_N5.bin','u1');g=lambda a,t,k:b[a[0]:a[0]+a[1]].view(t).reshape(-1,k)
A,B=np.array([-74.7,328.]),np.array([-105.6,336.6]);d=(B-A)/np.hypot(*(B-A));n=np.array([d[1],-d[0]]);L=np.hypot(*(B-A))
for s in J['surfaces']:
    v=g(s['v'],'<f4',3);f=g(s['i'],'<i4',3);P=np.stack([v[:,0]-120,200-v[:,2]],-1)-A;u,o,z=P@d,P@n,v[:,1];T=f;c=lambda q:q[T]
    # 안쪽(가게 방)에서 뻗어 나온 세모만: 꼭짓점 하나라도 벽 안쪽 깊이 있고 u가 모퉁이 가까이
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import connected_components
    k=(u>L-6)&(u<L+1)&(o>-6)&(o<1.4)&(z<8.6)&(z>2.5);ft=T[k[T].all(1)]
    if not len(ft):continue
    q=np.unique(np.round(v,3),axis=0,return_inverse=True)[1].ravel();e=np.r_[np.c_[q[ft[:,0]],q[ft[:,1]]],np.c_[q[ft[:,1]],q[ft[:,2]]]];m=q.max()+1;lb=connected_components(csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(m,m)))[1][q]
    bad=np.unique(ft);bad=bad[o[bad]>.36];r=[]
    for l in np.unique(lb[bad]):
        w=np.unique(ft)[lb[np.unique(ft)]==l]
        if o[w].min()<.30 and u[w].max()<L+.2 and not(s['name']=='zna_pan' and z[w].max()>8.4):r.append((len(w),o[w].min().round(2),o[w].max().round(2),u[w].min().round(1),u[w].max().round(1),z[w].min().round(1),z[w].max().round(1)));mv=w[o[w]>.33];
        else:continue
        if go:P2=P[mv]-np.outer(o[mv]-.33,n)+A;v[mv,0]=P2[:,0]+120;v[mv,2]=200-P2[:,1]
    if r:print(s['name'],r[:12],len(r))
if go:b.tofile(D+'/z_ogado_N5.bin')
# 둘째: 벽 밖에 통째로 나온 조각(선반의 물건)을 밀어 넣고, 방에 묻혀 까맣게 구워진 가림벽의 빛을 옆 칸 값으로 메움
if go:
    L_=J['lightmap'];W,H=L_['w'],L_['h'];lm=g(L_['d'],'<f2',4).reshape(H,W,4)
    for s in J['surfaces']:
        v=g(s['v'],'<f4',3);P=np.stack([v[:,0]-120,200-v[:,2]],-1)-A;u,o,z=P@d,P@n,v[:,1];k=(u>27.6)&(u<31)&(o>.36)&(o<1.)&(z>4.)&(z<8.)
        if not k.any():continue
        f=g(s['i'],'<i4',3)
        if s['name'].startswith(('prop_','pz_')) or s['name']=='zoy_at':
            q=np.unique(np.round(v,3),axis=0,return_inverse=True)[1].ravel();k3=(u>27)&(u<34)&(o>.36)&(o<2.6)&(z>3.4)&(z<8.);ft=f[k3[f].all(1)];m=q.max()+1;e=np.r_[np.c_[q[ft[:,0]],q[ft[:,1]]],np.c_[q[ft[:,1]],q[ft[:,2]]]];lb=connected_components(csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(m,m)))[1][q];w=np.unique(ft)
            for l in np.unique(lb[w]):
                x=w[lb[w]==l]
                if o[x].max()>1. or u[x].max()>31 or u[x].min()<27.6 or z[x].min()<3.9:continue
                if s['name']!='zoy_at' or o[x].max()>.52:P2=P[x]-np.outer(o[x]-.30,n)+A;v[x,0]=P2[:,0]+120;v[x,2]=200-P2[:,1]
        if s['name'].startswith('prop_'):x=np.where((u>28.5)&(u<30.4)&(o>.36)&(o<.62)&(z>4.3)&(z<6.))[0];P2=P[x]-np.outer(o[x]-.30,n)+A;v[x,0]=P2[:,0]+120;v[x,2]=200-P2[:,1]
        if s['name'] in('zoy_at','zna_lit'):
            c=g(s['c'],'u1',4);r=(u>22)&(u<27.6)&(o>.40)&(o<.49)&(z>4.)&(z<8.)&(c[:,:3].mean(1)>90);x=np.where((u>27.6)&(u<31.5)&(o>.38)&(o<.49)&(z>3.6)&(z<8.)&(c[:,:3].mean(1)<90))[0]
            if r.sum()>3 and len(x):c[x,:3]=np.median(c[r,:3],0);print('빛 메움',s['name'],len(x))
        if s['name']=='zna_pan':
            U=g(s['uv2'],'<f4',2)*[W,H];t=f[((o[f]>.40)&(o[f]<.45)).all(1)&(u[f].max(1)>27)&(u[f].min(1)<32)&(z[f].max(1)<9.2)];ref=[]
            box=[(np.floor(U[q_].min(0)).astype(int)-1,np.ceil(U[q_].max(0)).astype(int)+2) for q_ in t if U[q_[0],0]>0]
            for a0,a1 in box:ref.append(lm[a0[1]:a1[1],a0[0]:a1[0],:3].reshape(-1,3).astype('f4'))
            R=np.concatenate(ref);md=np.median(R[R.mean(1)>1.5],0);print('가림벽 텍셀',len(R),md)
            for a0,a1 in box:x=lm[a0[1]:a1[1],a0[0]:a1[0],:3];kk=x.astype('f4').mean(-1)<.72*md.mean();x[kk]=md
    b.tofile(D+'/z_ogado_N5.bin')
