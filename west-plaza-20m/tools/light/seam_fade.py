"""새로 구운 구역의 빛을 경계 가까이에서 이웃 구역의 빛에 맞춘다. 두 구역을 따로 구워 경계의 바닥이나 천장 밝기가 갈라질 때 쓴다. 모양은 바꾸지 않는다.
쓰는 법: python3 seam_fade.py <data 폴더> <고칠 구역> <이웃,이웃...> [번지는 거리 m=8]
경계를 따라 바닥과 천장에서 이웃과의 밝기 비를 재고, 그 비를 경계에서는 그대로, 번지는 거리 끝에서는 1이 되게 곱한다. 벽은 높이에 따라 둘을 섞는다."""
import json,sys,numpy as np
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
from scipy.spatial import cKDTree
D,UN,NB=sys.argv[1].rstrip('/')+'/',sys.argv[2],sys.argv[3].split(',');FAR=float(sys.argv[4]) if len(sys.argv)>4 else 8.
LU=np.array([.2126,.7152,.0722],'f4')
def load(n):
    J=json.load(open(D+n+'.json'));b=np.fromfile(D+n+'.bin','u1');g=lambda a,t,k:np.frombuffer(b[a[0]:a[0]+a[1]].tobytes(),t).reshape(-1,k)
    L=J['lightmap'];lm=np.frombuffer(b[L['d'][0]:sum(L['d'])].tobytes(),'<f2').reshape(L['h'],L['w'],4)[...,:3].astype('f4');V,U,C,F,o=[],[],[],[],0
    for s in J['surfaces']:v=g(s['v'],'<f4',3);V.append(v);U.append(g(s['uv2'],'<f4',2));C.append(g(s['c'],'u1',4)[:,:3]);F.append(g(s['i'],'<i4',3)+o);o+=len(v)
    V,U,C,F=map(np.concatenate,(V,U,C,F));return J,b,lm,V,U,(C/255.)**2*16,F
def irr(z,o,dy):
    J,b,lm,V,U,E,F=z;s=rs.EmbreeScene();TriangleMesh(s,V[F].astype('f4'));r=s.run(o.astype('f4'),np.tile(np.array([0,dy,0],'f4'),(len(o),1)),output=1);t=r['primID'];h=t>=0;f=F[t[h]];u,v=r['u'][h][:,None],r['v'][h][:,None];w=1-u-v
    e=E[f[:,0]]*w+E[f[:,1]]*u+E[f[:,2]]*v;uv=U[f[:,0]]*w+U[f[:,1]]*u+U[f[:,2]]*v;q=U[f[:,0],0]>-.5;H,W=lm.shape[:2];e[q]=lm[np.clip((uv[q,1]*H).astype(int),0,H-1),np.clip((uv[q,0]*W).astype(int),0,W-1)]
    R=np.full(len(o),np.nan);R[h]=e@LU;return R,np.where(h,r['tfar'],np.inf)
A=load(UN);J,b,lm,V,U,E,F=A;N=[load(n) for n in NB];x0,z0,x1,z1=J['box'];S=.25;X=np.arange(x0-1,x1+1,S);Z=np.arange(z0-1,z1+1,S);gx,gz=np.meshgrid(X,Z);sh=gx.shape;P=np.c_[gx.ravel(),np.full(gx.size,1.2),gz.ravel()];FL=[]
for dy,mx in((-1.,1.9),(1.,4.)):
    a,ta=irr(A,P,dy);best=np.full(len(P),np.inf);l=np.full(len(P),np.nan)
    for q in N:r,t=irr(q,P,dy);k=t<np.minimum(best,mx);best[k]=t[k];l[k]=r[k]
    own=(ta<mx)&(ta<=best);oth=(best<mx)&~own;a,l,own,oth=(q.reshape(sh) for q in(a,l,own,oth));pt,ra=[],[]
    for ax in(0,1):
        for d in(1,-1):
            k=own&np.roll(oth,d,ax)&np.roll(own,-d,ax);i=np.argwhere(k);k2=i.copy();k2[:,ax]-=2*d;i2=i.copy();i2[:,ax]+=d      # 경계 칸은 두 구역에 걸칠 수 있어 한 칸 더 들어간 값과 견준다
            ok=(k2>=0).all(1)&(k2<sh).all(1)&(i2>=0).all(1)&(i2<sh).all(1);i,k2,i2=i[ok],k2[ok],i2[ok];u=l[tuple(k2.T)];v=a[tuple(i2.T)];g=np.isfinite(u)&np.isfinite(v)&(u>.03)&(v>.03);i=i[g];pt.append(np.c_[X[i[:,1]],Z[i[:,0]]]);ra.append(np.log(u[g]/v[g]))
    pt,ra=np.concatenate(pt),np.concatenate(ra);T=cKDTree(pt);ra=np.array([np.median(ra[q]) for q in T.query_ball_point(pt,.8)]);FL.append((T,np.clip(ra,-1.5,1.5)));print(UN,'바닥' if dy<0 else '천장','경계 칸',len(pt),'비 10,50,90%',np.round(np.exp(np.percentile(ra,[10,50,90])),2))
def gain(Q):
    out=np.zeros(len(Q),'f4');hh=np.clip((Q[:,1]-.3)/2.,0,1)
    for (T,ra),w in((FL[0],1-hh),(FL[1],hh)):
        d,i=T.query(Q[:,[0,2]],k=24,distance_upper_bound=FAR,workers=-1);m=np.isfinite(d);i=np.where(m,i,0);ww=np.where(m,1/(np.where(m,d,1)+.25)**2,0);s=ww.sum(1);t=np.clip(d[:,0]/FAR,0,1);t=np.where(np.isfinite(d[:,0]),t,1);out+=w*np.where(s>0,(ww*ra[i]).sum(1)/np.maximum(s,1e-9),0)*(1-t*t*(3-2*t))
    return np.exp(out)
h,w=lm.shape[:2];k=np.where(U[F[:,0],0]>-.5)[0];q=np.zeros((len(k),3,3),'f4');q[...,:2]=U[F[k]]*[w,h];sc=rs.EmbreeScene();TriangleMesh(sc,q);M=np.zeros(h*w,'f4')
for y0 in range(0,h,256):
    yy,xx=np.mgrid[y0:min(h,y0+256),0:w];O=np.c_[xx.ravel()+.5,yy.ravel()+.5,np.ones(xx.size)].astype('f4');r=sc.run(O,np.tile(np.array([0,0,-1.],'f4'),(len(O),1)),output=1);t=r['primID'];i=np.where(t>=0)[0];f=F[k[t[i]]];u=r['u'][i][:,None];v=r['v'][i][:,None];M[i+y0*w]=gain(V[f[:,0]]*(1-u-v)+V[f[:,1]]*u+V[f[:,2]]*v)
M=M.reshape(h,w)
for _ in range(6):                                          # 조각 둘레의 빈 텍셀은 이웃 값으로
    e=M<=0;s=np.zeros_like(M);c=np.zeros_like(M)
    for ax,d in((0,1),(0,-1),(1,1),(1,-1)):r=np.roll(M,d,ax);g=r>0;s+=np.where(g,r,0);c+=g
    g=e&(c>0);M[g]=s[g]/c[g]
M[M<=0]=1;L=J['lightmap'];o=np.ones((h,w,4),'<f2');o[...,:3]=np.minimum(lm*M[...,None],60);b[L['d'][0]:sum(L['d'])]=np.frombuffer(o.tobytes(),'u1');G=gain(V);n=0
for s in J['surfaces']:x=b[s['c'][0]:s['c'][0]+s['c'][1]].reshape(-1,4);x[:,:3]=np.clip(np.round(x[:,:3]*np.sqrt(G[n:n+len(x)])[:,None]),0,255);n+=len(x)
b.tofile(D+UN+'.bin');print('바뀐 텍셀',round(float((abs(M-1)>.02).mean()),3))
