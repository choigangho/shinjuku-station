"""미리보기 장면: 소품을 놓고 간단한 빛(천장 다운라이트+밝은 천장)을 정점에 구워 Godot으로 넘긴다."""
import sys,os,json,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/../';sys.path[:0]=[H];import props
from collections import defaultdict
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
class B:
    def __init__(s):s.g=defaultdict(list);s.col=[]
    def add(s,m,V,N,U,LM,F,collide=False):s.g[m].append((np.asarray(V,float),np.asarray(N,float),np.asarray(U,float),np.asarray(F)))
SC=json.loads(open(sys.argv[1]).read());b=B()
for q in SC['props']:props.place(b,q[0],*q[1:])
x0,x1,y0,y1=SC['room'];Z=SC.get('Z',2.9)
def slab(m,o,u,v,n):
    o,u,v=map(np.array,(o,u,v));k=[int(np.linalg.norm(q)/.12)+1 for q in(u,v)];a,c=np.meshgrid(np.linspace(0,1,k[0]+1),np.linspace(0,1,k[1]+1));P=o+a.ravel()[:,None]*u+c.ravel()[:,None]*v;i=np.arange(len(P)).reshape(a.shape);A,Bq,C,D=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();b.add(m,P,np.tile(n,(len(P),1)),np.c_[a.ravel()*np.linalg.norm(u)/2,c.ravel()*np.linalg.norm(v)/2],None,np.r_[np.c_[A,Bq,C],np.c_[A,C,D]])
X,Y=float(x1-x0),float(y1-y0)
slab('_floor',(x0,y0,0.),(X,0,0),(0,Y,0),(0,0,1.));slab('_wall',(x0,y1,0.),(X,0,0),(0,0,Z),(0,-1.,0));slab('_ceil',(x0,y1,Z),(X,0,0),(0,-Y,0),(0,0,-1.))
M=dict(props.MATS);M['_floor']=dict(tex='',tint=[.30,.275,.24],albedo=[.3,.275,.24],emission=0,emit=[0,0,0],gloss=.4,f0=.04,env_blur=3);M['_wall']=dict(M['_floor'],tint=[.42,.38,.31],albedo=[.42,.38,.31],gloss=.1);M['_ceil']=dict(M['_floor'],tint=[.56,.52,.45],albedo=[.56,.52,.45])
nm=list(b.g);V=[];N=[];U=[];F=[];mi=[];o=0;S=[]
for i,m in enumerate(nm):
    v=np.concatenate([g[0] for g in b.g[m]]);k=np.cumsum([0]+[len(g[0]) for g in b.g[m]]);f=np.concatenate([g[3]+c for g,c in zip(b.g[m],k)]);S.append((o,len(v),f));V.append(v);N.append(np.concatenate([g[1] for g in b.g[m]]));U.append(np.concatenate([g[2] for g in b.g[m]]));F.append(f+o);mi.append(np.full(len(f),i));o+=len(v)
V,N,U,F,mi=map(np.concatenate,(V,N,U,F,mi));al=np.array([M[m]['albedo'] for m in nm]);em=np.array([M[m]['emit'] for m in nm])
g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);print('뒤집힌 면',int(((g*N[F].mean(1)).sum(1)<0).sum()),'삼각형',len(F))
sc=rs.EmbreeScene();TriangleMesh(sc,V[F].astype('f4'));key=np.round(np.c_[V,N*.5],3);_,fi,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();P=V[fi]+N[fi]*.006;Pn=N[fi];R=np.random.default_rng(0)
lamps=[(x,y) for x in np.arange(x0+1.2,x1,3.45) for y in np.arange(y1-1.4,y0,-2.85)];E=np.zeros((len(P),3),'f4')
for lx,ly in lamps:
    for _ in range(3):
        l=np.array([lx+R.normal(0,.06),ly+R.normal(0,.06),Z-.01])-P;d=np.linalg.norm(l,axis=1);l/=d[:,None];w=np.clip((l*Pn).sum(1),0,1)*l[:,2].clip(0,1);q=np.where((w>1e-3)&(d<8))[0];oc=sc.run(P[q].astype('f4'),l[q].astype('f4'),(d[q]-.02).astype('f4'),query='OCCLUDED');E[q]+=(np.where(oc<0,1,0)*w[q]/d[q]**2/3)[:,None]*np.array([17.5,16.4,14.3])
D0=E.copy();Ns=Pn;t=np.cross(Ns,np.where(np.abs(Ns[:,:1])>.9,[[0,1.,0]],[[1.,0,0]]));t/=np.linalg.norm(t,axis=1,keepdims=True);u=np.cross(Ns,t)
for bounce in range(3):
    L=np.zeros_like(E);ns=64
    for i in range(ns):
        a=2*np.pi*((i*.7549+R.random(len(P))*.3)%1);r=np.sqrt((i+R.random(len(P)))/ns);d=t*(np.cos(a)*r)[:,None]+u*(np.sin(a)*r)[:,None]+Ns*np.sqrt(1-r*r)[:,None];h=sc.run(P.astype('f4'),d.astype('f4'),output=1);k=h['primID'];ok=k>=0;c=np.tile(np.array([1.1,1.05,.95]),(len(P),1));m=mi[k[ok]];c[ok]=em[m]+al[m]*E[inv[F[k[ok],0]]]/np.pi;L+=np.minimum(c,8)
    E=D0+L*np.pi/ns
vc=E[inv];dc=D0[inv]
for m,(a,n,f) in zip(nm,S):
    if m in('_floor','_wall','prop_door','_ceil'):print(m,vc[a:a+n].mean(0),dc[a:a+n].mean(0))
print(len(lamps),lamps[:3])
buf=bytearray();man=[]
def put(a):q=len(buf);buf.extend(a.tobytes());return[q,a.nbytes]
G=lambda v:np.c_[v[:,0],v[:,2],-v[:,1]].astype('<f4')
for m,(a,n,f) in zip(nm,S):
    c=np.zeros((n,4),'u1');c[:,:3]=np.sqrt(np.clip(vc[a:a+n]/16,0,1))*255;c[:,3]=255;man.append(dict(name=m,n=n,v=put(G(V[a:a+n])),nm=put(G(N[a:a+n])),uv=put(U[a:a+n].astype('<f4')),c=put(c),i=put(f[:,::-1].astype('<i4')),mat=M[m]))
env=np.zeros((128,256,3));p_=(.5-(np.arange(128)+.5)/128)*np.pi;env[:]=np.where(p_[:,None,None]>0,[1.0,.95,.82],[.55,.5,.42])
for x in range(8,256,32):
    for y in(20,40):env[y-3:y+3,x-4:x+4]=7
env=np.concatenate([env,np.ones((128,256,1))],-1).astype('<f2');e=put(env);O=H+'preview/data/';os.makedirs(O,exist_ok=True);open(O+'s.bin','wb').write(buf);json.dump(dict(surfaces=man,env=e,cams=SC['cams'],tex=os.path.abspath(H+'tex')+'/'),open(O+'s.json','w'))
