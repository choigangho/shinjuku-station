"""소품용 작은 모형 도구. 좌표: x 오른쪽, y 안쪽(정면은 -y), z 위, 단위 m.
큰 면은 0.35m 이하로 나누고(정점 조명용), 모서리는 살짝 깎아 부드러운 법선을 준다."""
import numpy as np,json,os
from collections import defaultdict
HERE=os.path.dirname(os.path.abspath(__file__));A=json.load(open(HERE+'/../tex/atlas.json'));[A.update(json.load(open(HERE+f'/../tex/atlas{i}.json'))) for i in(2,3)];SUB=.35
def sub(uv,a,b,c,d):return(uv[0]+(uv[2]-uv[0])*a,uv[1]+(uv[3]-uv[1])*b,uv[0]+(uv[2]-uv[0])*c,uv[1]+(uv[3]-uv[1])*d)
class P:
    def __init__(s):s.g=defaultdict(lambda:[[],[],[],[],0]);s.col=[];s.M=[np.eye(4)]
    # 놓을 자리(부품을 옮기거나 돌릴 때)
    def push(s,t=(0,0,0),rz=0,rx=0,ry=0):
        a,b,c=np.radians([rz,rx,ry]);Z=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);X=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]]);Y=np.array([[np.cos(c),0,np.sin(c)],[0,1,0],[-np.sin(c),0,np.cos(c)]])
        m=np.eye(4);m[:3,:3]=Z@X@Y;m[:3,3]=t;s.M.append(s.M[-1]@m);return s
    def pop(s):s.M.pop()
    def __enter__(s):return s
    def __exit__(s,*a):s.pop()
    def tri(s,mat,V,N,UV,F):
        V=np.asarray(V,float);N=np.broadcast_to(np.asarray(N,float),V.shape);F=np.asarray(F,int).reshape(-1,3);UV=np.asarray(UV,float)
        N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
        c=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);ok=np.linalg.norm(c,axis=1)>1e-10;F=F[ok];c=c[ok]
        bad=(c*N[F].mean(1)).sum(1)<0;F=F.copy();F[bad]=F[bad][:,::-1]
        m=s.M[-1];g=s.g[mat];g[0].append(V@m[:3,:3].T+m[:3,3]);g[1].append(N@m[:3,:3].T);g[2].append(UV);g[3].append(F+g[4]);g[4]+=len(V)
    def grid(s,mat,X,N,UV):
        h,w=X.shape[:2];i=np.arange(h*w).reshape(h,w);a,b,c,d=i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]
        s.tri(mat,X.reshape(-1,3),np.broadcast_to(N,X.shape).reshape(-1,3),UV.reshape(-1,2),np.concatenate([np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)]))
    def quad(s,mat,o,du,dv,uv=None,n=None,div=None):
        """o에서 du(그림 오른쪽), dv(그림 위쪽). 법선 du x dv"""
        o,du,dv=(np.asarray(q,float) for q in(o,du,dv));lu,lv=np.linalg.norm(du),np.linalg.norm(dv)
        nu,nv=div or(max(1,int(np.ceil(lu/SUB-1e-6))),max(1,int(np.ceil(lv/SUB-1e-6))))
        a,b=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));X=o+a[...,None]*du+b[...,None]*dv;N=np.cross(du,dv) if n is None else np.asarray(n,float)
        UV=np.stack([a*lu,-b*lv],-1) if uv is None else np.stack([uv[0]+a*(uv[2]-uv[0]),uv[3]+b*(uv[1]-uv[3])],-1);s.grid(mat,X,N/np.linalg.norm(N),UV)
    def box(s,mat,x0,x1,y0,y1,z0,z1,b=.004,skip='',uv=None,mats={}):
        """모서리를 b만큼 깎은 상자. skip에 적은 면(x X y Y z Z)은 뺀다. uv는 앞면(y)"""
        lo,hi=np.array([x0,y0,z0],float),np.array([x1,y1,z1],float);b=min(b,(hi-lo).min()*.45);c=(lo+hi)/2;h=(hi-lo)/2
        fr={'x':((0,-1,0),(0,0,1)),'X':((0,1,0),(0,0,1)),'y':((1,0,0),(0,0,1)),'Y':((-1,0,0),(0,0,1)),'z':((1,0,0),(0,-1,0)),'Z':((1,0,0),(0,1,0))}
        for f,(u,v) in fr.items():
            if f in skip:continue
            u,v=np.array(u,float),np.array(v,float);n=np.cross(u,v);hu,hv=np.abs(h@np.abs(u))-b,np.abs(h@np.abs(v))-b
            s.quad(mats.get(f,mat),c+n*(h@np.abs(n))-u*hu-v*hv,2*hu*u,2*hv*v,uv if f=='y' else None,n)
        if b<1e-4:return
        nm='xXyYzZ';ax=np.eye(3);fn={nm[i]:ax[i//2]*(1 if i%2 else -1) for i in range(6)}
        V=[];N=[];F=[];U=[]
        for i in range(6):
            for j in range(i+1,6):
                f,g=nm[i],nm[j]
                if f.lower()==g.lower() or f in skip or g in skip:continue
                n1,n2=fn[f],fn[g];t=np.abs(np.cross(n1,n2));e=(h-b)@t;p=c+n1*(h@np.abs(n1))+n2*(h@np.abs(n2));k=len(V)
                V+=[p-n2*b-t*e,p-n2*b+t*e,p-n1*b+t*e,p-n1*b-t*e];N+=[n1,n1,n2,n2];U+=[[0,0],[2*e,0],[2*e,b],[0,b]];F+=[[k,k+1,k+2],[k,k+2,k+3]]
        for sx in'xX':
            for sy in'yY':
                for sz in'zZ':
                    if any(q in skip for q in(sx,sy,sz)):continue
                    q=c+(fn[sx]+fn[sy]+fn[sz])*h;k=len(V)
                    for a in(sx,sy,sz):V.append(q-(fn[sx]+fn[sy]+fn[sz]-fn[a])*b);N.append(fn[a]);U.append([0,0])
                    F.append([k,k+1,k+2])
        if F:s.tri(mat,V,N,U,F)
    def solid(s,x0,x1,y0,y1,z0,z1):s.col.append((np.array([[x0,y0,z0],[x1,y1,z1]],float),s.M[-1].copy()))
    def lathe(s,mat,prof,seg=20,uv=None,hard=35,arc=(0,360)):
        """z축 둘레로 돌린 모양. prof: [(r,z)...] 아래에서 위로 바깥쪽 법선. 꺾임이 hard도보다 크면 각을 세운다"""
        p=np.array(prof,float);d=np.diff(p,axis=0);l=np.linalg.norm(d,axis=1);n=np.stack([d[:,1],-d[:,0]],1)/np.maximum(l,1e-9)[:,None];L=np.r_[0,np.cumsum(l)];a=np.radians(np.linspace(*arc,seg+1));ca,sa=np.cos(a),np.sin(a)
        for i in range(len(d)):
            if l[i]<1e-7:continue
            q0=n[i]+n[i-1] if i>0 and l[i-1]>1e-7 and n[i]@n[i-1]>np.cos(np.radians(hard)) else n[i];q1=n[i]+n[i+1] if i<len(d)-1 and l[i+1]>1e-7 and n[i]@n[i+1]>np.cos(np.radians(hard)) else n[i]
            X=np.stack([np.stack([p[k,0]*ca,p[k,0]*sa,np.full_like(ca,p[k,1])],-1) for k in(i,i+1)]);N=np.stack([np.stack([q[0]*ca,q[0]*sa,np.full_like(ca,q[1])],-1) for q in(q0,q1)])
            t=(a-a[0])/(a[-1]-a[0]);z0,z1=p[:,1].min(),p[:,1].max()
            vv=[(p[k,1]-z0)/max(z1-z0,1e-6) for k in(i,i+1)] if uv else[-L[i],-L[i+1]]
            U=np.stack([np.stack([uv[0]+t*(uv[2]-uv[0]),np.full_like(t,uv[3]+v*(uv[1]-uv[3]))],-1) if uv else np.stack([t*p[:,0].max()*6.28,np.full_like(t,v)],-1) for v in vv]);s.grid(mat,X,N,U)
    def cyl(s,mat,c,r,z0,z1,seg=16,b=.0,cap='bt'):
        with s.push((c[0],c[1],0)):
            pr=[(0,z0)] if'b'in cap else[];pr+=[(r-b,z0),(r,z0+b),(r,z1-b),(r-b,z1)] if b else[(r,z0),(r,z1)];s.lathe(mat,pr+([(0,z1)] if't'in cap else[]),seg)
    def tube(s,mat,path,r,seg=8,cap=True):
        p=np.array(path,float);a=np.linspace(0,2*np.pi,seg+1);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);u=np.cross(t[0],[0,0,1.] if abs(t[0][2])<.9 else[1.,0,0]);X=[];N=[]
        for i in range(len(p)):
            u=u-t[i]*(u@t[i]);u/=np.linalg.norm(u);v=np.cross(t[i],u);n=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v;N.append(n);X.append(p[i]+r*n)
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];U=np.stack(np.meshgrid(a*r,L),-1);s.grid(mat,np.array(X),np.array(N),U)
        if cap:
            for i,sg in((0,-1),(-1,1)):V=np.r_[X[i][:-1],[p[i]]];s.tri(mat,V,t[i]*sg,np.zeros((seg+1,2)),[[k,(k+1)%seg,seg] for k in range(seg)])
    def ext(s,mat,poly,x0,x1,mats=None,smooth=0,caps=True,uvs={}):
        """(y,z) 단면을 x로 민다. 반시계(+x에서 볼 때 y 오른쪽, z 위)."""
        import mapbox_earcut as ec
        p=np.array(poly,float);n=len(p);ar=.5*np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])
        if ar<0:p=p[::-1];mats=None if mats is None else mats[-2::-1]+mats[-1:];uvs={(n-2-k)%n:v for k,v in uvs.items()}
        d=np.roll(p,-1,0)-p;l=np.linalg.norm(d,axis=1);nn=np.stack([d[:,1],-d[:,0]],1)/l[:,None]
        for i in range(n):
            m=mats[i] if mats else mat
            if not m:continue
            a,b=p[i],p[(i+1)%n];N=[nn[i],nn[i]]
            if smooth:
                for k,j in((0,i-1),(1,(i+1)%n)):
                    if nn[i]@nn[j]>np.cos(np.radians(smooth)):N[k]=nn[i]+nn[j]
            nu=max(1,int(np.ceil((x1-x0)/SUB)));nv=max(1,int(np.ceil(l[i]/SUB)));t=np.linspace(0,1,nv+1);xs=np.linspace(x0,x1,nu+1)
            X=np.stack([np.stack([xs,np.full(nu+1,a[0]+(b-a)[0]*q),np.full(nu+1,a[1]+(b-a)[1]*q)],-1) for q in t]);Nn=np.stack([np.tile([0,*(N[0]*(1-q)+N[1]*q)],(nu+1,1)) for q in t])
            uv=uvs.get(i);u=np.linspace(0,1,nu+1)
            U=np.stack([np.stack([uv[0]+u*(uv[2]-uv[0]),np.full(nu+1,uv[1]+q*(uv[3]-uv[1]))],-1) if uv else np.stack([xs,np.full(nu+1,-q*l[i])],-1) for q in t]);s.grid(m,X,Nn,U)
        if caps:
            f=ec.triangulate_float64(p,np.array([n],'u4')).reshape(-1,3).astype(int)
            for x,sg in((x0,-1),(x1,1)):s.tri(mat,np.c_[np.full(n,x),p],[sg,0,0],p,f)
    def merge(s,o):
        m=s.M[-1]
        for k,g in o.g.items():
            if g[4]:s.tri(k,np.concatenate(g[0]),np.concatenate(g[1]),np.concatenate(g[2]),np.concatenate(g[3]))
        for b,q in o.col:s.col.append((b,m@q))
    def out(s):
        r={}
        for m,g in s.g.items():
            if g[4]:r[m+'/v'],r[m+'/n'],r[m+'/uv'],r[m+'/f']=np.concatenate(g[0]).astype('f4'),np.concatenate(g[1]).astype('f4'),np.concatenate(g[2]).astype('f4'),np.concatenate(g[3]).astype('i4')
        C=[]
        for b,m in s.col:
            c=np.array([[b[i][0],b[j][1],b[k][2]] for k in(0,1) for i,j in((0,0),(1,0),(1,1),(0,1))]);C.append(c@m[:3,:3].T+m[:3,3])
        r['col']=np.array(C,'f4').reshape(-1,8,3);return r
