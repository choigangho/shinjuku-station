"""삼각형, 라이트맵 차트, 정점 조명 데이터를 모으는 작은 빌더. 좌표: x 동, y 북, z 위 (m)."""
import numpy as np
from collections import defaultdict
ATLAS=4096
class Builder:
    def __init__(s):
        s.v=defaultdict(list);s.n=defaultdict(list);s.uv=defaultdict(list);s.lm=defaultdict(list);s.f=defaultdict(list)
        s.cnt=defaultdict(int); s.charts=[]   # 차트: (x,y,w,h, P(h,w,3), N(h,w,3))
        s.part=0;s.sys=[0,0,0];s.shelves=[[],[],[]];s.walls=[]; s.col=[]   # part: 어느 파일·라이트맵에 넣을지(0 기본, 1 게이오 승강장, 2 JR 북쪽 통로). col: 충돌용 삼각형
    @property
    def sy(s):return s.sys[0]
    def chart(s,P,N):
        h,w=P.shape[:2];sh=s.shelves[s.part];sy=s.sys[s.part]
        ok=[r for r in sh if r[1]>=h and r[2]+w+2<=ATLAS]          # 높이가 비슷한 줄에 먼저 넣고, 없으면 새 줄
        r=min(ok,key=lambda r:r[1]-h) if ok else None
        q=h if h>260 else int(np.ceil(4*1.22**np.ceil(np.log(h/4)/np.log(1.22)))) if h>4 else 4      # 줄 높이를 몇 가지로 묶는다
        if r is None or r[1]>q*1.05 and sy<ATLAS*.6:r=[sy,q,0];assert sy+q+2<=ATLAS,'라이트맵 아틀라스가 가득 참';sh.append(r);s.sys[s.part]+=q+2
        assert r,'라이트맵 아틀라스가 가득 참'
        x,y=r[2],r[0]+ATLAS*s.part;r[2]+=w+2;s.charts.append((x,y,w,h,P.astype('f4'),N.astype('f4'))); return x,y,w,h
    def plane_chart(s,o,du,dv,res):
        o,du,dv=map(np.asarray,(o,du,dv)); lu,lv=np.linalg.norm(du),np.linalg.norm(dv)
        w,h=max(2,int(round(lu/res))+1),max(2,int(round(lv/res))+1)
        a=np.linspace(0,1,w)[None,:,None];b=np.linspace(0,1,h)[:,None,None]
        e=.004
        n=np.cross(du,dv);n=n/np.linalg.norm(n)
        # 가장자리 텍셀은 살짝 안쪽에서 샘플링
        P=o+np.clip(a,e,1-e)*du+np.clip(b,e,1-e)*dv+n*.003
        return s.chart(P,np.broadcast_to(n,P.shape))
    @staticmethod
    def cuv(c,a,b):
        x,y,w,h=c; return np.stack([(x+.5+np.asarray(a)*(w-1))/ATLAS,(y+.5+np.asarray(b)*(h-1))/ATLAS],-1)
    def add(s,mat,V,N,UV,LM,F,collide=False):
        mat=f'{mat}|{s.part}' if s.part else mat
        V=np.asarray(V,float);F=np.asarray(F,int)
        N=np.broadcast_to(np.asarray(N,float),V.shape)
        if LM is None: LM=np.full((len(V),2),-1.)
        s.v[mat].append(V);s.n[mat].append(N);s.uv[mat].append(np.asarray(UV,float));s.lm[mat].append(LM)
        s.f[mat].append(F+s.cnt[mat]);s.cnt[mat]+=len(V)
        if collide:s.col.append(V[F])
    def quad(s,mat,o,du,dv,res=None,uvm=1.,uv=None,collide=False,sub=None):
        """법선은 du x dv. res가 있으면 라이트맵, 없으면 정점 조명. uv=(u0,v0,u1,v1)이면 그림 붙이기."""
        o,du,dv=(np.asarray(k,float) for k in (o,du,dv)); n=np.cross(du,dv);n/=np.linalg.norm(n)
        lu,lv=np.linalg.norm(du),np.linalg.norm(dv)
        if res is not None and abs(n[2])<.02 and max(abs(du[2]),abs(dv[2]))>.85:s.walls.append((s.part,mat,o,du,dv))      # 큰 세로 면을 적어 두었다가 polish.py가 이음매를 넣는다
        nu,nv=sub or (1,1)
        a,b=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));a=a.ravel();b=b.ravel()
        V=o+a[:,None]*du+b[:,None]*dv
        UV=np.stack([a*lu/uvm,-b*lv/uvm],-1) if uv is None else np.stack([uv[0]+a*(uv[2]-uv[0]),uv[3]+b*(uv[1]-uv[3])],-1)
        LM=None if res is None else s.cuv(s.plane_chart(o,du,dv,res),a,b)
        F=[]
        for j in range(nv):
            for i in range(nu):
                k=j*(nu+1)+i;F+=[[k,k+1,k+nu+2],[k,k+nu+2,k+nu+1]]
        s.add(mat,V,n,UV,LM,F,collide)
    def box(s,mat,c,ax,ay,h,res=None,uvm=1.,collide=False,bottom=False,mats={}):
        """c: 밑면 중심, ax/ay: 반쪽 변 벡터(2D), h: 높이"""
        c=np.asarray(c,float);ax=np.array([*ax,0.]);ay=np.array([*ay,0.]);z=np.array([0,0,h])
        p=[c-ax-ay,c+ax-ay,c+ax+ay,c-ax+ay]
        if collide:                                       # 속이 찬 상자로: 대각선 충돌면을 넣어 안쪽에 설 수 없게
            for i in(0,1):s.col.append(np.array([[p[i],p[i+2],p[i+2]+z],[p[i],p[i+2]+z,p[i]+z]]))
        for i in range(4): s.quad(mats.get(i,mat),p[i],p[(i+1)%4]-p[i],z,res,uvm,collide=collide)
        s.quad(mats.get('t',mat),p[0]+z,2*ax,2*ay,res,uvm,collide=collide)
        if bottom:s.quad(mats.get('b',mat),p[3],2*ax,-2*ay,res,uvm)
    def tube(s,mat,path,r,seg=12,uvm=1.):
        path=np.asarray(path,float);V=[];N=[];UV=[];F=[];L=0
        for i,p in enumerate(path):
            t=path[min(i+1,len(path)-1)]-path[max(i-1,0)];t/=np.linalg.norm(t)
            a=np.cross(t,[0,0,1.] if abs(t[2])<.95 else [1.,0,0]);a/=np.linalg.norm(a);b=np.cross(t,a)
            if i:L+=np.linalg.norm(path[i]-path[i-1])
            for k in range(seg+1):
                q=2*np.pi*k/seg;d=np.cos(q)*a+np.sin(q)*b;V.append(p+r*d);N.append(d);UV.append([k/seg*6.28*r/uvm,L/uvm])
        w=seg+1
        for i in range(len(path)-1):
            for k in range(seg):
                A=i*w+k;F+=[[A,A+w+1,A+1],[A,A+w,A+w+1]]
        s.addfix(mat,V,N,UV,F)
    def addfix(s,mat,V,N,UV,F,LM=None,collide=False):
        """삼각형 방향을 법선에 맞춰 뒤집는다"""
        V=np.asarray(V,float);N=np.asarray(N,float);F=np.asarray(F,int)
        g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
        bad=(g*N[F].mean(1)).sum(1)<0;F=F.copy();F[bad]=F[bad][:,::-1]
        s.add(mat,V,N,UV,LM,F,collide)
    def lathe(s,mat,cx,cy,prof,seg=48,inward=False,a0=0.,a1=2*np.pi,res=None,uvm=1.,uv=None,collide=False,hard=True):
        """prof: [(r,z)...] 선분마다 따로 법선을 준다"""
        for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
            t=np.linspace(a0,a1,seg+1);c,q=np.cos(t),np.sin(t)
            nr,nz=(z1-z0),-(r1-r0);l=np.hypot(nr,nz);nr/=l;nz/=l
            if inward:nr,nz=-nr,-nz
            V=np.concatenate([np.stack([cx+r*c,cy+r*q,np.full_like(t,z)],-1) for r,z in((r0,z0),(r1,z1))])
            n=np.stack([nr*c,nr*q,np.full_like(t,nz)],-1);N=np.concatenate([n,n])
            u=(t-a0)/(a1-a0)
            if uv is None:
                L=max(r0,r1)*(a1-a0)/uvm;UV=np.concatenate([np.stack([u*L,np.full_like(u,-z/uvm if abs(z1-z0)>1e-6 else r/uvm)],-1) for r,z in((r0,z0),(r1,z1))])
            else: UV=np.concatenate([np.stack([uv[0]+u*(uv[2]-uv[0]),np.full_like(u,k)],-1) for k in(uv[3],uv[1])])
            LM=None
            if res:
                w=max(4,int(max(r0,r1)*(a1-a0)/res)+1);h=max(2,int(np.hypot(r1-r0,z1-z0)/res)+1)
                T=np.linspace(a0,a1,w)[None,:];B=np.linspace(.01,.99,h)[:,None]
                R=r0+(r1-r0)*B;Z=z0+(z1-z0)*B
                Nn=np.stack(np.broadcast_arrays(nr*np.cos(T),nr*np.sin(T),nz*np.ones_like(B)),-1)
                P=np.stack(np.broadcast_arrays(cx+R*np.cos(T),cy+R*np.sin(T),Z),-1)+Nn*.004
                ch=s.chart(P,Nn);LM=np.concatenate([s.cuv(ch,u,np.full_like(u,k)) for k in(0,1)])
            w=seg+1;F=[]
            for k in range(seg):F+=[[k,k+1,k+w+1],[k,k+w+1,k+w]]
            s.addfix(mat,V,N,UV,F,LM,collide)
    def done(s):
        out={}
        for m in s.v:out[m]=dict(v=np.concatenate(s.v[m]),n=np.concatenate(s.n[m]),uv=np.concatenate(s.uv[m]),lm=np.concatenate(s.lm[m]),f=np.concatenate(s.f[m]))
        return out
