"""간접광 계산(광선 추적, CPU). 다운라이트는 직접광, 발광면과 반사광은 반구 샘플링으로 모은다."""
import numpy as np,pickle,time,os,sys,json
from multiprocessing import Pool
from scipy.ndimage import gaussian_filter,uniform_filter
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
A=4096;Q=float(sys.argv[1]) if len(sys.argv)>1 else 1.
D=pickle.load(open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','rb'));M=D['mesh'];names=list(M);bn=[m.split('|')[0] for m in names];NP=1+len(D['zones']);HA=A*NP   # 라이트맵 여러 장을 위아래로 이어 계산
c=lambda *a:np.array(a,'f4')
ALB=dict(j12par=c(.52,.40,.27),j11floor=c(.56,.555,.47),j9gray=c(.31,.32,.325),bfloor=c(.42,.405,.36),bhall=c(.44,.405,.34),bceil=c(.66,.66,.65),jfloor2=c(.50,.48,.43),pfloor=c(.47,.455,.41),kceil2=c(.72,.72,.72),mfloor=c(.47,.455,.41),mapron=c(.24,.24,.245),mceil=c(.70,.67,.57),mceil2=c(.68,.65,.56),step=c(.2,.18,.15),seam=c(.45,.38,.3),floor=c(.17,.145,.115),floor2=c(.42,.39,.34),cobble=c(.40,.385,.36),odfloor=c(.48,.47,.45),jrfloor=c(.50,.49,.47),jrdark=c(.065,.07,.08),kapron=c(.17,.18,.19),kfloor=c(.36,.38,.40),pinkfloor=c(.45,.34,.26),terr=c(.17,.14,.10),asphalt=c(.05,.04,.032),ceil=c(.74,.68,.58),concrete=c(.40,.37,.32),white=c(.8,.79,.77),gloss=c(.8,.79,.77),green=c(.17,.28,.2),
 steel=c(.4,.4,.4),tactile=c(.6,.4,.06),wood=c(.24,.09,.035),walltile=c(.52,.47,.38),stone=c(.42,.38,.32),granite=c(.3,.27,.24),dark=c(.03,.03,.03),groove=c(.42,.36,.29),rubber=c(.06,.06,.06),
 shaft=c(.5,.42,.3),paint=c(.75,.72,.62),cone=c(.5,.62,.52),coneoff=c(.05,.05,.05),trim=c(.75,.75,.72),sign=c(.75,.73,.7),locker=c(.65,.64,.6),lockface=c(.68,.66,.63),door=c(.2,.2,.18),ad=c(.1,.1,.1),panel=c(.1,.1,.1),signlit=c(.1,.1,.1),lamp=c(0,0,0),tube=c(0,0,0),sky=c(0,0,0),shopglow=c(.1,.1,.1))
ALB['skyb']=ALB['sky']
EMI=dict(panel=c(8.5,8.7,10.2),ad=c(1.7,1.9,.95),signlit=c(2.6,2.7,3.0),tube=c(13,12.6,11.6),sky=c(14.,15.,17.5),skyb=c(14.,15.,17.5),shopglow=c(2.2,2.05,1.9),cone=c(.8,1.0,.8))
LAMP=c(12.6,11.5,9.6);LAMPW=c(13.4,13.4,14.6);TUBE={1:c(3.9,3.82,3.6),2:c(.7,.69,.65),3:c(9.8,9.55,9.0),5:c(6.4,6.35,6.25),6:c(10.6,10.6,10.5),7:c(5.0,4.9,4.5),8:c(4.6,4.6,4.5),4:c(14.,14.,13.8),9:c(3.2,3.2,3.05),10:c(4.6,3.25,1.75)}   # 다운라이트(동쪽은 누렇고 서쪽은 희게: 사진의 색 차이로 추정), 형광등 반 개, 진열장 등
for k,m in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/data/mats.json'))).items():
    ALB[k]=c(*m['albedo'])
    if max(m['emit'])>0:EMI[k]=c(*m['emit'])
V=[];N=[];U=[];F=[];mid=[];o=0
for i,m in enumerate(names):
    g=M[m];V.append(g['v']);N.append(g['n']);U.append(g['lm']);F.append(g['f']+o);mid.append(np.full(len(g['f']),i));o+=len(g['v'])
V=np.concatenate(V).astype('f4');N=np.concatenate(N).astype('f4');U=np.concatenate(U).astype('f4');F=np.concatenate(F);mid=np.concatenate(mid)
alb=np.array([ALB[m] for m in bn]);emi=np.array([EMI.get(m,c(0,0,0)) for m in bn]);emg=emi.copy();emg[[i for i,m in enumerate(bn) if m in('tube','prop_tube')]]=0   # 형광등은 직접광으로 계산하므로 모으기에서 뺀다
isl=np.array([U[F[:,0],0]>=0])[0]
P=np.concatenate([k[4].reshape(-1,3) for k in D['charts']]);PN=np.concatenate([k[5].reshape(-1,3) for k in D['charts']]);nt=len(P)
vi=np.where(U[:,0]<0)[0];key=np.round(np.c_[V[vi],N[vi]*.5],3);_,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
P=np.concatenate([P,V[vi][first]+N[vi][first]*.006]);PN=np.concatenate([PN,N[vi][first]])
idx=np.full((HA,A),-1,'i4');k=0
for x,y,w,h,_,_ in D['charts']:idx[y:y+h,x:x+w]=np.arange(k,k+w*h).reshape(h,w);k+=w*h
vmap=np.zeros(len(V),'i4');vmap[vi]=nt+inv
SC=None
def init():
    global SC;SC=rs.EmbreeScene();q=V[F].astype('f4');q[np.isin(mid,[i for i,m in enumerate(bn) if m in('kglasst','jfilm')])]=-999.;TriangleMesh(SC,q)      # 투명한 유리는 빛을 막지 않는다
def trace(o,d,E,em=None):
    em=emi if em is None else em
    r=SC.run(o.astype('f4'),d.astype('f4'),output=1);t=r['primID'];L=np.zeros((len(o),3),'f4');back=np.zeros(len(o),bool)
    h=np.where(t>=0)[0];t=t[h];g=r['Ng'][h];f=F[t];gn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]])
    fr=(gn*d[h]).sum(1)<0;back[h[~fr]]=True;h=h[fr];t=t[fr];f=f[fr];u=r['u'][h][:,None];v=r['v'][h][:,None]
    m=mid[t];e=np.zeros((len(h),3),'f4')
    if E is not None:
        q=isl[t];uv=U[f[q,0]]*(1-u[q]-v[q])+U[f[q,1]]*u[q]+U[f[q,2]]*v[q]
        e[q]=E[idx[np.clip((uv[:,1]*A).astype(int),0,HA-1),np.clip((uv[:,0]*A).astype(int),0,A-1)]]
        q=~q;e[q]=E[vmap[f[q,0]]]*(1-u[q]-v[q])+E[vmap[f[q,1]]]*u[q]+E[vmap[f[q,2]]]*v[q]
    L[h]=em[m]+alb[m]*e/np.pi
    return L,back
def basis(n):
    s=np.where(np.abs(n[:,:1])>.9,np.array([[0,1.,0]]),np.array([[1.,0,0]]));t=np.cross(n,s);t/=np.linalg.norm(t,axis=1,keepdims=True);return t,np.cross(n,t)
def gather(a):
    lo,hi,ns,seed,E=a[0],a[1],a[2],a[3],GE;R=np.random.default_rng(seed);p,n=P[lo:hi],PN[lo:hi];t,b=basis(n);S=np.zeros((hi-lo,3),'f4');K=np.zeros(hi-lo,'f4')
    r1=R.random(hi-lo);r2=R.random(hi-lo);g=0.7548776662,0.5698402910
    for i in range(ns):
        u=(r1+i*g[0])%1;w=(r2+i*g[1])%1;ph=2*np.pi*u;s=np.sqrt(w);z=np.sqrt(1-w)
        d=(t*(np.cos(ph)*s)[:,None]+b*(np.sin(ph)*s)[:,None]+n*z[:,None]);L,k=trace(p,d,E,emg);S+=np.minimum(L,12);K+=k
    return lo,S*np.pi/ns,K/ns
def direct(a):
    lo,hi=a;p,n=P[lo:hi],PN[lo:hi];S=np.zeros((hi-lo,3),'f4');R=np.random.default_rng(lo)
    x0,y0=p[:,:2].min(0)-14;x1,y1=p[:,:2].max(0)+14;ns0=6
    for l in D['lamps']:
        if not(x0<l[0]<x1 and y0<l[1]<y1):continue
        kd=l[3];ns=ns0 if kd==0 else 32 if kd==10 else 2;q=np.where((np.hypot(p[:,0]-l[0],p[:,1]-l[1])<(8,14,4,14,12,12,13,11,13,7,5)[kd])&(p[:,2]<(2.86,9,9,9,9,9,9,.62,9,9,9)[kd])&((kd!=9)|(n[:,2]<-.5)))[0]   # 9: 바닥에서 되비친 빛을 천장에만 더하는 보정
        if not len(q):continue
        for i in range(ns):
            a=2*np.pi*(i/ns+R.random(len(q)));r=.12*np.sqrt((i+.5)/ns);lp=np.c_[l[0]+r*np.cos(a),l[1]+r*np.sin(a),np.full(len(q),l[2]-.006)]
            v=lp-p[q];dist=np.linalg.norm(v,axis=1);v/=dist[:,None];cs=np.clip((v*n[q]).sum(1),0,1);cl=np.clip(v[:,2],0,1)
            # 갓이 넓은 각도를 가린다
            I=cl*np.clip((cl-.10)/.30,0,1) if kd==0 else (cl if 2<kd<9 else np.ones(len(q)));w=np.where(cs*I>1e-4)[0]
            if not len(w):continue
            oc=SC.run(p[q[w]].astype('f4'),v[w].astype('f4'),(dist[w]-.01).astype('f4'),query='OCCLUDED')
            S[q[w]]+=np.where(oc[:,None]<0,1,0)*(cs[w]*I[w]/np.maximum(dist[w]**2,.04 if kd==0 else .2)/ns)[:,None]*(LAMP+(LAMPW-LAMP)*np.clip((-116-l[0])/14,0,1) if kd==0 else TUBE[kd])
    return lo,S
def par(fn,jobs):
    with Pool(4,init) as p:return p.map(fn,jobs,chunksize=1)
def smooth(E,K,sig):
    """차트 안에서만 흐림, 벽 속 텍셀은 이웃으로 메움"""
    o=0;E=E.copy()
    for x,y,w,h,_,_ in D['charts']:
        e=E[o:o+w*h].reshape(h,w,3);g=(K[o:o+w*h].reshape(h,w)<.25).astype('f4')
        s=(min(sig,h/6),min(sig,w/6),0);W=gaussian_filter(g,s[:2],mode='nearest')[...,None];f=gaussian_filter(e*g[...,None],s,mode='nearest')/np.maximum(W,1e-4)
        if sig<2.5:f=np.where(W>1e-3,f,0)
        big=gaussian_filter(g,4,mode='nearest')[...,None];fb=gaussian_filter(e*g[...,None],(4,4,0),mode='nearest')/np.maximum(big,1e-4)
        E[o:o+w*h]=np.where(W>.05,f,fb).reshape(-1,3);o+=w*h
    return E
def vfill(E,K):
    """벽이나 바닥 속에 묻힌 정점(광선의 25% 넘게 뒷면)은 같은 물건의 드러난 이웃 정점 값으로 메움"""
    f=vmap[F[~isl]]-nt;e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);n=len(K)-nt;ok=K[nt:]<.25;v=E[nt:].copy()
    for _ in range(3):
        q=e[ok[e[:,1]]&~ok[e[:,0]]];w=np.bincount(q[:,0],minlength=n);k=w>0
        if not k.any():break
        v[k]=np.stack([np.bincount(q[:,0],v[q[:,1],c],minlength=n) for c in range(3)],1)[k]/w[k,None]*.8;ok=ok|k          # 바닥에 닿은 자리라 조금 어둡게
    E=E.copy();E[nt:]=v;return E
if __name__=='__main__':
    t0=time.time();n=len(P);st=30000;R=[(i,min(i+st,n)) for i in range(0,n,st)];BX=os.environ.get('BAKE_BOX');BX=BX and [float(v) for v in BX.split(',')]     # 시험용: BAKE_BOX=x0,x1,y0,y1 이면 그 안만 계산(나머지는 검게)
    if BX:R=[(a,z) for a,z in R if ((P[a:z,0]>BX[0])&(P[a:z,0]<BX[1])&(P[a:z,1]>BX[2])&(P[a:z,1]<BX[3])).any()];print('점',n,'정점조명',n-nt,flush=True)
    Dr=np.zeros((n,3),'f4')
    for lo,S in par(direct,R):Dr[lo:lo+len(S)]=S
    print('직접광',time.time()-t0,flush=True)
    E=None;Dd=Dr
    for b,ns in enumerate([12,16,24,int(200*Q)] if BX and not os.environ.get("BAKE_FULL") else [24,32,48,int(200*Q)]):
        GE=E;I=np.zeros((n,3),'f4');K=np.zeros(n,'f4')
        for lo,S,k in par(gather,[(a,z,ns,i+1000*b,None) for i,(a,z) in enumerate(R)]):I[lo:lo+len(S)]=S;K[lo:lo+len(S)]=k
        I=smooth(I,K,2.2 if b==3 else 3.);Dd=smooth(Dr,K,.6);E=vfill(Dd+I,K);print('반사',b,time.time()-t0,E[:nt].mean(0),flush=True)
    # 라이트맵과 정점색
    lm=np.zeros((HA,A,3),'f4');q=idx>=0;lm[q]=E[idx[q]]
    for x,y,w,h,_,_ in D['charts']:                         # 가장자리 번짐
        lm[y+h,x:x+w]=lm[y+h-1,x:x+w];lm[y:y+h+1,x+w]=lm[y:y+h+1,x+w-1]
    H=[(max([k[1]+k[3]-A*p for k in D['charts'] if k[1]//A==p]+[1])+2+255)//256*256 for p in range(NP)]
    vc=np.zeros((len(V),3),'f4');vc[vi]=E[vmap[vi]]
    # 반사용 주변 그림(가운데 지점에서 본 360도)
    init();w,h=1024,512;th=(np.arange(w)+.5)/w*2*np.pi;ph=(.5-(np.arange(h)+.5)/h)*np.pi;T,PH=np.meshgrid(th,ph)
    d=np.stack([np.cos(PH)*np.sin(T),np.cos(PH)*np.cos(T),np.sin(PH)],-1).reshape(-1,3);env=[gaussian_filter(np.minimum(trace(np.tile([o],(len(d),1)),d,E)[0],8).reshape(h,w,3),(1.2,1.2,0),mode=('nearest','wrap','nearest')) for o in([D['zone']['env']] if 'zone' in D else ((-120.2,200.8,1.5),(-134.0,108.5,-2.2),(6.,194.,1.6)))]
    pickle.dump(dict(lm=[lm[A*p:A*p+H[p]] for p in range(NP)],vc=vc,env=env,lens=[len(M[m]['v']) for m in names],names=names),open(os.environ.get('WORK','/tmp/w')+'/bake.pkl','wb'));print('끝',time.time()-t0,lm.shape,H)
