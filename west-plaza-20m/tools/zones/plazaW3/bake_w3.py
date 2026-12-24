"""한 구역만 굽는다. 이웃 구역의 모형은 빛을 막고 되비추는 배경으로만 쓰고, 이웃이 이미 구워 둔 빛(라이트맵과 정점색)을 읽어 그대로 비춘다.
그래서 경계의 밝기가 이웃과 이어지고, 이웃 파일은 바뀌지 않는다. 쓰는 법: WORK=<폴더> python3 bake_w3.py <이웃 data 폴더> [표본 배율]
환경변수 QUICK=1 이면 표본을 줄인 시험 굽기. 트인 하늘은 위로 나간 광선에 SKY만큼 준다."""
import numpy as np,pickle,time,os,sys,json
from multiprocessing import Pool
from scipy.ndimage import gaussian_filter
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
HERE=os.path.dirname(os.path.abspath(__file__));NB=sys.argv[1];Q=float(sys.argv[2]) if len(sys.argv)>2 else 1.;WK=os.environ.get('WORK','/tmp/w3');A=4096
CTX=os.environ.get('CTX','plaza_W4,plaza_W5,plaza_W1,z_westground_G1,z_westground_G2').split(',')
SKY=np.array([34.,35.5,38.5],'f4');CBOX=tuple(float(v) for v in os.environ.get('CBOX','-235,-75,165,300').split(','))                     # 하늘 빛 [추정], 배경으로 읽는 범위
c=lambda *a:np.array(a,'f4')
src=open(HERE+'/../../bake.py').read();i=src.index('ALB=dict(');j=src.index("LAMP=c(");exec(src[i:j])
LAMP=c(7.9,7.1,5.8);LAMPW=c(8.4,8.3,8.8);TUBE={1:c(2.2,2.15,2.0),2:c(.7,.69,.65),3:c(9.8,9.55,9.0),4:c(2.6,2.57,2.46),5:c(7.4,7.3,7.0)}      # 4: 높은 홀의 매립등, 5: 개찰구 천장의 네모난 등
for k,m in json.load(open(HERE+'/../../../game/data/mats.json')).items():
    ALB[k]=c(*m['albedo']);EMI.pop(k,None)
    if max(m['emit'])>0:EMI[k]=c(*m['emit'])
D=pickle.load(open(WK+'/scene.pkl','rb'));M=D['mesh'];names=list(M);z3=c(0,0,0);LAMPM=('tube','prop_tube','lamp')
V,N,U,F,mid,al,em=[],[],[],[],[],[],[];o=0
for m in names:g=M[m];V.append(g['v']);N.append(g['n']);U.append(g['lm']);F.append(g['f']+o);mid.append(np.full(len(g['f']),len(al)));al.append(ALB[m]);em.append(EMI.get(m,z3));o+=len(g['v'])
nmy=o;fmy=sum(map(len,F));CLR=np.concatenate([np.full(len(f),m in('kglasst','jfilm')) for m,f in zip(names,F)]);al2=[];LMS=[];lo=0;CE=[]
for u in CTX:                                                                # 이웃: 자리, 구운 빛
    j_=json.load(open(f'{NB}/{u}.json'));b=np.memmap(f'{NB}/{u}.bin','u1','r');g=lambda a,t,w:np.frombuffer(b[a[0]:a[0]+a[1]].tobytes(),t).reshape(-1,w)
    l=j_['lightmap'];LMS.append(g(l['d'],'<f2',4)[:,:3].astype('f4').reshape(l['h'],l['w'],3))
    for s in j_['surfaces']:
        if s['name'] in('kglasst','jfilm') or not s['i'][1]:continue
        v=g(s['v'],'<f4',3);n=g(s['nm'],'<f4',3);q=np.c_[v[:,0]-120,200-v[:,2],v[:,1]];f=g(s['i'],'<i4',3)[:,::-1];w=q[f];k=(w[...,0].max(1)>CBOX[0])&(w[...,0].min(1)<CBOX[1])&(w[...,1].max(1)>CBOX[2])&(w[...,1].min(1)<CBOX[3]);f=f[k]
        if not len(f):continue
        uv=g(s['uv2'],'<f4',2).copy();h=uv[:,0]>=0;uv[h,1]=uv[h,1]*l['h']+lo
        V.append(q);N.append(np.c_[n[:,0],-n[:,2],n[:,1]]);U.append(uv);F.append(f+o);mid.append(np.full(len(f),len(al)));al.append(ALB.get(s['name'],c(.4,.4,.4)));em.append(EMI.get(s['name'],z3));CE.append((o,(g(s['c'],'u1',4)[:,:3]/255.)**2*16));o+=len(q)
    lo+=l['h']
CLM=np.concatenate(LMS);CLH=len(CLM);V=np.concatenate(V).astype('f4');N=np.concatenate(N).astype('f4');U=np.concatenate(U).astype('f4');F=np.concatenate(F);mid=np.concatenate(mid);alb=np.array(al);emi=np.array(em);emg=emi.copy();emg[[i for i,m in enumerate(names) if m in LAMPM]]=0
CV=np.zeros((len(V)-nmy,3),'f4')
for a,e in CE:CV[a-nmy:a-nmy+len(e)]=e
print('내 세모',fmy,'이웃 세모',len(F)-fmy,flush=True)
ch=D['charts'];P=np.concatenate([k[4].reshape(-1,3) for k in ch]);PN=np.concatenate([k[5].reshape(-1,3) for k in ch]);nt=len(P)
vi=np.flatnonzero(U[:nmy,0]<0);key=np.round(np.c_[V[vi],N[vi]*.5],3);_,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
P=np.concatenate([P,V[vi][first]+N[vi][first]*.006]);PN=np.concatenate([PN,N[vi][first]])
HA=(max(k[1]+k[3] for k in ch)+2+255)//256*256;idx=np.full((HA,A),-1,'i4');k=0
for x,y,w,h,_,_ in ch:idx[y:y+h,x:x+w]=np.arange(k,k+w*h).reshape(h,w);k+=w*h
vmap=np.zeros(nmy,'i4');vmap[vi]=nt+inv;SC=None;SEM=pickle.dumps
def init():
    global SC;SC=rs.EmbreeScene();T=V[F].astype('f4');T[:fmy][CLR]=0;TriangleMesh(SC,T)                  # 유리는 빛을 막지 않는다
def trace(o,d,E,e_):
    r=SC.run(o.astype('f4'),d.astype('f4'),output=1);t=r['primID'];L=np.zeros((len(o),3),'f4');back=np.zeros(len(o),bool);h=np.flatnonzero(t>=0);ms=np.flatnonzero(t<0);L[ms]=SKY*(d[ms,2]>.02)[:,None]
    t=t[h];f=F[t];gn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]);fr=(gn*d[h]).sum(1)<0;bk=h[~fr];back[bk]=t[~fr]<fmy;h=h[fr];t=t[fr];f=f[fr];u=r['u'][h][:,None];v=r['v'][h][:,None];w=1-u-v;m=mid[t];e=np.zeros((len(h),3),'f4')
    lm=U[f[:,0],0]>=0;my=t<fmy;uv=U[f[:,0]]*w+U[f[:,1]]*u+U[f[:,2]]*v
    q=~my&lm;e[q]=CLM[np.clip(uv[q,1].astype(int),0,CLH-1),np.clip((uv[q,0]*A).astype(int),0,A-1)]
    q=~my&~lm;g=f[q]-nmy;e[q]=CV[g[:,0]]*w[q]+CV[g[:,1]]*u[q]+CV[g[:,2]]*v[q]
    if E is not None:
        q=my&lm;e[q]=E[np.maximum(idx[np.clip((uv[q,1]*A).astype(int),0,HA-1),np.clip((uv[q,0]*A).astype(int),0,A-1)],0)]
        q=my&~lm;g=f[q];e[q]=E[vmap[g[:,0]]]*w[q]+E[vmap[g[:,1]]]*u[q]+E[vmap[g[:,2]]]*v[q]
    L[h]=e_[m]+alb[m]*e/np.pi;return L,back
def basis(n):s=np.where(np.abs(n[:,:1])>.9,c(0,1,0)[None],c(1,0,0)[None]);t=np.cross(n,s);t/=np.linalg.norm(t,axis=1,keepdims=True);return t,np.cross(n,t)
def gather(a):
    lo,hi,ns,seed=a;R=np.random.default_rng(seed);p,n=P[lo:hi],PN[lo:hi];t,b=basis(n);S=np.zeros((hi-lo,3),'f4');K=np.zeros(hi-lo,'f4');r1,r2=R.random((2,hi-lo)).astype('f4')
    for i in range(ns):
        u=(r1+i*.7548776662)%1;w=(r2+i*.5698402910)%1;ph=2*np.pi*u;s=np.sqrt(w);d=t*(np.cos(ph)*s)[:,None]+b*(np.sin(ph)*s)[:,None]+n*np.sqrt(1-w)[:,None];L,k=trace(p,d.astype('f4'),GE,emg);S+=np.minimum(L,40);K+=k
    return lo,S*np.pi/ns,K/ns
LP=list(D['lamps'])
for u in [q for q in CTX if q.startswith("plaza_")]:LP+=[(l[0]-120,200-l[2],l[1],0) for l in json.load(open(f'{NB}/{u}.json'))['lamps'] if abs(l[1]-2.89)<.03]
def direct(a):
    lo,hi=a;p,n=P[lo:hi],PN[lo:hi];S=np.zeros((hi-lo,3),'f4');R=np.random.default_rng(lo);x0,y0=p[:,:2].min(0)-14;x1,y1=p[:,:2].max(0)+14
    for l in LP:
        if not(x0<l[0]<x1 and y0<l[1]<y1):continue
        kd=l[3];ns=(8 if Q>.5 else 4) if kd==0 else 2;q=np.flatnonzero((np.hypot(p[:,0]-l[0],p[:,1]-l[1])<(8,14,4,14,14,14)[kd])&(p[:,2]<(2.86,9,9,9,9,9)[kd]))
        if not len(q):continue
        for i in range(ns):
            a=2*np.pi*(i*.618+R.random(len(q)));r=.18*np.sqrt((i+.5)/ns) if kd==0 else .1;lp=np.c_[l[0]+r*np.cos(a),l[1]+r*np.sin(a),np.full(len(q),l[2]-(.006 if kd==0 else .006))];v=lp-p[q];dist=np.linalg.norm(v,axis=1);v/=dist[:,None];cs=np.clip((v*n[q]).sum(1),0,1);cl=np.clip(v[:,2],0,1)
            I=cl*np.clip((cl-.10)/.30,0,1) if kd==0 else (cl if kd>=3 else np.ones(len(q)));w=np.flatnonzero(cs*I>1e-4)
            if not len(w):continue
            oc=SC.run(p[q[w]].astype('f4'),v[w].astype('f4'),(dist[w]-.01).astype('f4'),query='OCCLUDED');S[q[w]]+=np.where(oc[:,None]<0,1,0)*(cs[w]*I[w]/np.maximum(dist[w]**2,.04 if kd==0 else .2)/ns)[:,None]*(LAMP+(LAMPW-LAMP)*np.clip((-116-l[0])/14,0,1) if kd==0 else TUBE[kd])
    return lo,S
def par(fn,jobs):
    with Pool(4,init) as p:return p.map(fn,jobs,chunksize=1)
def smooth(E,K,sig):
    o=0;E=E.copy()
    for x,y,w,h,_,_ in ch:
        e=E[o:o+w*h].reshape(h,w,3);g=(K[o:o+w*h].reshape(h,w)<.25).astype('f4');s=(min(sig,h/6),min(sig,w/6),0);W=gaussian_filter(g,s[:2],mode='nearest')[...,None];f=gaussian_filter(e*g[...,None],s,mode='nearest')/np.maximum(W,1e-4)
        if g.min()<1:big=gaussian_filter(g,6,mode='nearest')[...,None];fb=gaussian_filter(e*g[...,None],(6,6,0),mode='nearest')/np.maximum(big,1e-4);f=np.where(W>.05,f,fb)
        E[o:o+w*h]=f.reshape(-1,3);o+=w*h
    return E
if __name__=='__main__':
    t0=time.time();n=len(P);st=30000;J=[(i,min(i+st,n)) for i in range(0,n,st)];Dr=np.zeros((n,3),'f4');print('점',n,'정점조명',n-nt,flush=True)
    for lo_,S in par(direct,J):Dr[lo_:lo_+len(S)]=S
    print('직접광',round(time.time()-t0),flush=True);GE=None;qk=os.environ.get('QUICK')
    for b,ns in enumerate([8,10,int(48*Q)] if qk else [16,24,32,int(256*Q)]):
        I=np.zeros((n,3),'f4');K=np.zeros(n,'f4')
        for lo_,S,k in par(gather,[(a,z,ns,i+1000*b) for i,(a,z) in enumerate(J)]):I[lo_:lo_+len(S)]=S;K[lo_:lo_+len(S)]=k
        I=smooth(I,K,2.4 if ns>=200 else 3.6);GE=smooth(Dr,K,.7)+I;print('반사',b,ns,round(time.time()-t0),GE[:nt].mean(0),flush=True)
    E=GE;lm=np.zeros((HA,A,3),'f4');q=idx>=0;lm[q]=E[idx[q]]
    for x,y,w,h,_,_ in ch:lm[y+h,x:x+w]=lm[y+h-1,x:x+w];lm[y:y+h+1,x+w]=lm[y:y+h+1,x+w-1]
    vc=np.zeros((nmy,3),'f4');vc[vi]=E[vmap[vi]]
    init();w,h=1024,512;T,PH=np.meshgrid((np.arange(w)+.5)/w*2*np.pi,(.5-(np.arange(h)+.5)/h)*np.pi);d=np.stack([np.cos(PH)*np.sin(T),np.cos(PH)*np.cos(T),np.sin(PH)],-1).reshape(-1,3).astype('f4');eo=tuple(float(v) for v in os.environ.get('ENVO','-146.8,208.2,1.6').split(','));env=gaussian_filter(np.minimum(trace(np.tile(c(*eo),(len(d),1)),d,E,emi)[0],8).reshape(h,w,3),(1.2,1.2,0),mode=('nearest','wrap','nearest'))
    pickle.dump(dict(lm=lm,vc=vc,env=env,env_o=eo,names=names),open(WK+'/bake.pkl','wb'));print('끝',round(time.time()-t0),lm.shape)
