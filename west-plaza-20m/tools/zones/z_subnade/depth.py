# 한 높이로 지은 상가를 실제 깊이대로 내린다. 높이가 꺾이는 선에서 삼각형을 먼저 자르고, 점·빛 표본·충돌면·조명을 같은 규칙으로 옮긴다
CUTS=[(Sof,k,lambda c:c[:,0]>=130) for k in SK[0]]+[(Aof,k,lambda c:c[:,0]<130) for k in AK[0]]
def cutmesh(T,f,k,on):
    """T (n,3,m) 삼각형의 점 속성(앞 세 개가 좌표). f=k인 선에서 자름"""
    d=f(T[...,:2])-k;d[np.abs(d)<1e-4]=0;x=(d.min(1)<0)&(d.max(1)>0)&on(T[...,:3].mean(1))
    if not x.any():return T,np.arange(len(T))
    K=[T[~x]];I=[np.nonzero(~x)[0]];o=[];oi=[]
    for t,e,i in zip(T[x],d[x],np.nonzero(x)[0]):
        A,B_=[],[]
        for j in range(3):
            p,q,a,b=t[j],t[(j+1)%3],e[j],e[(j+1)%3]
            if a<=0:A.append(p)
            if a>=0:B_.append(p)
            if a*b<0:m=p+(q-p)*(a/(a-b));A.append(m);B_.append(m)
        for G in(A,B_):
            for j in range(1,len(G)-1):o.append((G[0],G[j],G[j+1]));oi.append(i)
    return np.concatenate([K[0],np.array(o)]),np.concatenate([I[0],oi])
GRAD=lambda c:np.stack([(DEEP(c+[.01,0])-DEEP(c-[.01,0]))/.02,(DEEP(c+[0,.01])-DEEP(c-[0,.01]))/.02],-1)
_sp=0
for m_ in list(B.v):
    V=np.concatenate(B.v[m_]);T=np.c_[V,np.concatenate(B.n[m_]),np.concatenate(B.uv[m_]),np.concatenate(B.lm[m_])];F_=np.concatenate(B.f[m_])
    d0=DEEP(V)
    if not(d0<0).any():continue
    x=np.zeros(len(F_),bool)
    for f,k,on in CUTS:d=f(T[F_][...,:2])-k;x|=(d.min(1)<-1e-4)&(d.max(1)>1e-4)&on(T[F_][...,:3].mean(1))
    S=T[F_[x]];_sp+=int(x.sum())
    for f,k,on in CUTS:S=cutmesh(S,f,k,on)[0] if len(S) else S
    n0=len(T);T=np.concatenate([T,S.reshape(-1,10)]);F_=np.concatenate([F_[~x],n0+np.arange(3*len(S)).reshape(-1,3)]);C=T[F_][...,:3].mean(1);g=GRAD(C[:,:2])
    dz=DEEP(T);tri_g=np.zeros((len(T),2));tri_g[F_.ravel()]=np.repeat(g,3,0)
    T[:,2]+=dz;N=T[:,3:6];N[:,:2]-=tri_g*N[:,2:3];N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]
    G_=[(m_,np.ones(len(F_),bool))]
    if m_=='zsn_floor':                                                                   # 거울은 높이마다 따로: 큰 상가, 서쪽, 계단 아래, 비탈(거울 없음)
        c=DEEP(C[:,:2]+0);sl=np.abs(g).sum(1)>1e-4;G_=[('zsn_floor',~sl&(np.abs(c+.92)<.01)),('zsn_floorw',~sl&(np.abs(c+1.91)<.01)),('zsn_floorp',~sl&(np.abs(c)<.01))];G_.append(('zsn_floors',~np.any([q for _,q in G_],0)))
    for n_,q in G_:
        if not q.any():continue
        u,iv=np.unique(F_[q],return_inverse=True);B.v[n_]=[T[u,:3]];B.n[n_]=[T[u,3:6]];B.uv[n_]=[T[u,6:8]];B.lm[n_]=[T[u,8:10]];B.f[n_]=[iv.reshape(-1,3)];B.cnt[n_]=len(u)
C_=np.concatenate(B.col)
for f,k,on in CUTS:C_=cutmesh(C_,f,k,on)[0]
C_=C_.copy();C_[...,2]+=DEEP(C_);B.col=[C_]
for i,(x_,y_,w_,h_,P,N) in enumerate(B.charts):P=P.copy();P[...,2]+=DEEP(P).astype('f4');B.charts[i]=(x_,y_,w_,h_,P,N)
LAMPS=[(l[0],l[1],l[2]+float(DEEP(np.array([l[:2]]))[0]),*l[3:]) for l in LAMPS]
print('깊이 맞춤: 자른 삼각형',_sp,'충돌면',len(C_))
