"""완성된 작업 구역 하나의 빛만 다시 굽는다. 모양, 그림, 배치는 읽기만 하고 바꾸지 않는다.
쓰는 법: python3 relight.py <data 폴더> <구역> <출력 폴더> [이웃 구역,이웃 구역...]      예: relight.py game/data z_ogado_N5 out z_ogado_N4,z_ogado_N6
구역 파일(.json/.bin)만 있으면 되고 scene.pkl은 필요 없다. 지금 구워져 있는 빛을 되비침(간접광)의 출발값으로 쓰므로 모으기를 한 번만 한다.
나오는 것: <구역>.npz  lm_sky(하늘과 빛나는 면), lm_bnc(되비친 빛), lm_dir(등 rgb와 해), vc_*(같은 것의 정점 빛), vol(빛의 방향 상자). apply_light.py가 읽는다
환경 변수: SCALE 등과 해의 라이트맵을 몇 배로 촘촘히(기본 1.5), RAYS 모으기 광선 수(기본 160), SUN=방위,높이,세기  SKY=하늘 밝기 배율(지하는 0)  LAMPS=등마다 종류 번호를 적은 목록(.json). 구역 .json에 lamp_kinds가 있으면 그것을 쓴다"""
import sys,os,json,time,gzip,numpy as np
from multiprocessing import Pool
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
DD,UN,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2],sys.argv[3].rstrip('/')+'/';NB=[n for n in(sys.argv[4].split(',') if len(sys.argv)>4 else []) if n]
SC=float(os.environ.get('SCALE',1.5));RAYS=int(os.environ.get('RAYS',160));t0=time.time()
c=lambda *a:np.array(a,'f4');say=lambda *a:print('%5.0f'%(time.time()-t0),*a,flush=True)
AZ,EL,SI=[float(v) for v in os.environ.get('SUN','196,56,8').split(',')];AZ,EL=np.radians(AZ),np.radians(EL)
SUND=c(np.sin(AZ)*np.cos(EL),np.sin(EL),-np.cos(AZ)*np.cos(EL));SUNC=c(1.08,1.,.87)*SI;SUNR=np.tan(np.radians(1.2))      # 옅은 구름을 지난 해: 가장자리가 조금 번진 그림자
SKY=c(2.2,2.35,2.6)*float(os.environ.get('SKY',1));VSTEP=.5
# 등의 종류: bake.py의 LAMP, TUBE와 같은 [빛, 닿는 거리]. 0 다운라이트, 1 사방으로, 3~8 아래로, 10 알전구. 9(천장 보정용 가짜 빛)는 쓰지 않는다
TUBE={0:(c(12.6,11.5,9.6),8.),1:(c(3.9,3.82,3.6),14.),2:(c(.7,.69,.65),4.),3:(c(9.8,9.55,9.),14.),4:(c(14.,14.,13.8),12.),5:(c(6.4,6.35,6.25),12.),6:(c(10.6,10.6,10.5),13.),7:(c(5.,4.9,4.5),11.),8:(c(4.6,4.6,4.5),13.),10:(c(4.6,3.25,1.75),5.)}
MATS=json.load(open(DD+'mats.json'));SEE={'kglasst'}
def load(n):
    J=json.load(open(DD+n+'.json'));p=DD+n+'.bin';b=open(p,'rb').read() if os.path.exists(p) else gzip.open(p+'.gz').read()
    g=lambda a,t,k:np.frombuffer(b,t,a[1]//np.dtype(t).itemsize,a[0]).reshape(-1,k);L=J['lightmap'];lm=np.frombuffer(b,'<f2',L['d'][1]//2,L['d'][0]).reshape(L['h'],L['w'],4)[...,:3].astype('f4')
    V,N,U,C,F,M=[],[],[],[],[],[];o=0
    for i,s in enumerate(J['surfaces']):
        v=g(s['v'],'<f4',3);f=g(s['i'],'<i4',3);V.append(v);N.append(g(s['nm'],'<f4',3));U.append(g(s['uv2'],'<f4',2));C.append(g(s['c'],'u1',4)[:,:3]);F.append(f+o);M.append(np.full(len(f),i));o+=len(v)
    V,N,U,C,F,M=[np.concatenate(q) for q in(V,N,U,C,F,M)];E=(C/255.)**2*16.;k=U[:,0]>-.5
    if k.any():E[k]=lm[np.clip((U[k,1]*L['h']).astype(int),0,L['h']-1),np.clip((U[k,0]*L['w']).astype(int),0,L['w']-1)]
    mm=[MATS.get(s['name'],{}) for s in J['surfaces']];alb=np.array([m.get('albedo',(.4,.4,.4)) for m in mm],'f4');emi=np.array([m.get('emit',(0,0,0)) for m in mm],'f4')
    see=np.isin(M,[i for i,s in enumerate(J['surfaces']) if s['name'] in SEE or 'sky' in s['name']]);return J,lm,V,N,U,E.astype('f4'),F,M,alb,emi,see
J,LM,V,N,U,E0,F,M,ALB,EMI,see=load(UN);nv,nf=len(V),len(F);H,W=LM.shape[:2]
XV,XE,XF,XA,XM,XS,XN=[V],[E0],[F],[ALB[M]],[EMI[M]],[see],[N]
for n in NB:
    q=load(n);XF.append(q[6]+sum(map(len,XV)));XV.append(q[2]);XN.append(q[3]);XE.append(q[5]);XA.append(q[8][q[7]]);XM.append(q[9][q[7]]);XS.append(q[10])
XV,XE,XF,XA,XM,XS,XN=[np.concatenate(q) for q in(XV,XE,XF,XA,XM,XS,XN)];FG=np.cross(XV[XF[:,1]]-XV[XF[:,0]],XV[XF[:,2]]-XV[XF[:,0]]);FG*=np.where((FG*XN[XF].sum(1)).sum(1)<0,-1,1)[:,None];UL=np.r_[U[F[:,0],0]>-.5,np.zeros(len(XF)-nf,bool)]
say('세모',nf,'이웃까지',len(XF))
def raster(w,h):
    """라이트맵 텍셀마다 어느 세모의 어디인지: 펼친 그림을 위에서 광선으로 찍는다"""
    k=np.where(UL[:nf])[0];q=np.zeros((len(k),3,3),'f4');q[...,:2]=U[F[k]]*[w,h];s=rs.EmbreeScene();TriangleMesh(s,q);out=[]
    for y0 in range(0,h,256):
        yy,xx=np.mgrid[y0:min(h,y0+256),0:w];o=np.c_[xx.ravel()+.5,yy.ravel()+.5,np.ones(xx.size)].astype('f4');r=s.run(o,np.tile(c(0,0,-1),(len(o),1)),output=1);t=r['primID'];g=np.where(t>=0)[0];f=F[k[t[g]]];u=r['u'][g][:,None];v=r['v'][g][:,None]
        mix=lambda A:A[f[:,0]]*(1-u-v)+A[f[:,1]]*u+A[f[:,2]]*v;out.append((g+y0*w,mix(V).astype('f4'),mix(N).astype('f4')))
    a,p,n=[np.concatenate(q) for q in zip(*out)];return a,p,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6)
vi=np.where(U[:,0]<=-.5)[0];_,first,inv=np.unique(np.round(np.c_[V[vi],N[vi]*.5],3),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();vk=vi[first]
Z=None
def init():
    global Z;Z=rs.EmbreeScene();q=XV[XF].astype('f4');q[XS]=-999.;TriangleMesh(Z,q)
def basis(n):
    s=np.where(np.abs(n[:,:1])>.9,c(0,1,0)[None],c(1,0,0)[None]);t=np.cross(n,s);t/=np.linalg.norm(t,axis=1,keepdims=True);return t,np.cross(n,t)
def trace(o,d):
    r=Z.run(o.astype('f4'),d.astype('f4'),output=1);t=r['primID'];L=np.where(d[:,1:2]>-.02,SKY[None],0).astype('f4');back=np.zeros(len(o),bool);h=np.where(t>=0)[0];t=t[h];fr=(FG[t]*d[h]).sum(1)<0;L[h]=0;back[h[~fr]]=True;h=h[fr];t=t[fr]
    f=XF[t];u=r['u'][h][:,None];v=r['v'][h][:,None];b=1-u-v;e=XE[f[:,0]]*b+XE[f[:,1]]*u+XE[f[:,2]]*v;q=UL[t]
    if q.any():
        g=f[q];uv=U[g[:,0]]*b[q]+U[g[:,1]]*u[q]+U[g[:,2]]*v[q];e[q]=LM[np.clip((uv[:,1]*H).astype(int),0,H-1),np.clip((uv[:,0]*W).astype(int),0,W-1)]
    if SI>0:                                           # 해가 드는 곳은 되비친 빛에도 해를 더한다
        cs=(FG[t]@SUND)/np.maximum(np.linalg.norm(FG[t],axis=1),1e-9);g=np.where(cs>.05)[0]
        if len(g):p=o[h[g]]+d[h[g]]*(r['tfar'][h[g]][:,None]-.01);oc=Z.run(p.astype('f4'),np.tile(SUND,(len(g),1)).astype('f4'),query='OCCLUDED');e[g]+=np.where(oc[:,None]<0,1,0)*cs[g][:,None]*SUNC
    B=np.zeros_like(L);B[h]=XA[t]*e/np.pi;L[h]=XM[t];return np.minimum(L,12.),np.minimum(B,12.),back
G1,G2=.7548776662,.5698402910;LUM=c(.2126,.7152,.0722)
def gather(a):
    lo,p,n=a;m=len(p);R=np.random.default_rng(lo);t,b=basis(n);S=np.zeros((m,6),'f4');K=np.zeros(m,'f4');r1,r2=R.random(m),R.random(m);p=p+n*.006
    for i in range(RAYS):
        ph=2*np.pi*((r1+i*G1)%1);w=(r2+i*G2)%1;s=np.sqrt(w);L,B,k=trace(p,t*(np.cos(ph)*s)[:,None]+b*(np.sin(ph)*s)[:,None]+n*np.sqrt(1-w)[:,None]);S+=np.c_[L,B];K+=k
    return lo,S*np.pi/RAYS,K/RAYS
def vis(p,v,d):return Z.run(p.astype('f4'),v.astype('f4'),d.astype('f4'),query='OCCLUDED')<0
def lamps(p,n,mom=False):
    """등에서 바로 오는 빛. n이 없으면 방향마다 모은 합(빛의 방향 상자에 씀)"""
    S=np.zeros((len(p),3),'f4');D=np.zeros((len(p),3),'f4');R=np.random.default_rng(int(abs(p[0,0])*997)%99991);a0,a1=p.min(0),p.max(0)
    for x,y,z,kd in LP:
        if kd==9:continue
        col,rad=TUBE[int(kd)]
        if x<a0[0]-rad or x>a1[0]+rad or z<a0[2]-rad or z>a1[2]+rad:continue
        q=np.where(((p-c(x,y,z))**2).sum(1)<rad*rad)[0];ns=12 if kd==10 else 4
        if not len(q):continue
        for i in range(ns):
            a=2*np.pi*(i/ns+R.random(len(q)));r=(.05 if kd==10 else .12)*np.sqrt((i+.5)/ns);v=np.c_[x+r*np.cos(a),np.full(len(q),y-.006),z+r*np.sin(a)]-p[q];ds=np.linalg.norm(v,axis=1);v/=ds[:,None]
            cl=np.clip(v[:,1],0,1);I=cl*np.clip((cl-.10)/.30,0,1) if kd==0 else cl if 2<kd<9 else np.ones(len(q));cs=np.ones(len(q)) if n is None else np.clip((v*n[q]).sum(1),0,1);fall=np.clip(1-(ds/rad)**4,0,1)**2;w=np.where(cs*I*fall>1e-4)[0]
            if not len(w):continue
            g=(vis(p[q[w]],v[w],ds[w]-.03)*cs[w]*I[w]*fall[w]/np.maximum(ds[w]**2,.12)/ns)[:,None];S[q[w]]+=g*col
            if n is None:D[q[w]]+=g*v[w]*float(col@LUM)
    return S,D
def direct(a):
    lo,p,n=a;p=p+n*.006;S,_=lamps(p,n);s=np.zeros(len(p),'f4');cs=n@SUND;w=np.where(cs>.01)[0]
    if SI>0 and len(w):
        t,b=basis(SUND[None]);R=np.random.default_rng(lo);o=R.random(len(w))
        for i in range(12):ph=2*np.pi*(i*.618+o);r=SUNR*np.sqrt((i+.5)/12);v=SUND+t*(np.cos(ph)*r)[:,None]+b*(np.sin(ph)*r)[:,None];s[w]+=vis(p[w],v,np.full(len(w),900.))/12
    return lo,S,s*np.clip(cs,0,1)
def volume(a):
    """상자 칸마다: 모든 방향에서 온 빛의 밝기로 무게를 준 평균 방향(길이 0~1)"""
    lo,p=a;m=len(p);S=np.zeros(m,'f4');D=np.zeros((m,3),'f4');K=np.zeros(m,'f4');R=np.random.default_rng(lo);r1,r2=R.random(m),R.random(m);n=64
    for i in range(n):
        z=2*((r2+i*G2)%1)-1;ph=2*np.pi*((r1+i*G1)%1);s=np.sqrt(1-z*z);d=np.c_[np.cos(ph)*s,z,np.sin(ph)*s];L,B,k=trace(p,d);l=((L+B*.6)@LUM)*4*np.pi/n;S+=l;D+=l[:,None]*d;K+=k/n
    A,B=lamps(p,None);S+=A@LUM;D+=B
    if SI>0:g=vis(p,np.tile(SUND,(m,1)),np.full(m,900.))*float(SUNC@LUM);S+=g;D+=g[:,None]*SUND
    return lo,D/np.maximum(S,1e-4)[:,None],K
def par(fn,jobs):
    with Pool(4,init) as P:return P.map(fn,jobs,chunksize=1)
def run(fn,p,n,st=20000):
    o=np.lexsort((np.floor(p[:,2]/3),np.floor(p[:,0]/3)));r=par(fn,[(i,p[o[i:i+st]],n[o[i:i+st]]) for i in range(0,len(p),st)]);out=[]
    for k in range(1,len(r[0])):a=np.concatenate([q[k] for q in r]);b=np.empty_like(a);b[o]=a;out.append(b)
    return out
def fill(A,ok,n=6):
    """빈 텍셀과 벽 속 텍셀을 이웃 값으로 메운다"""
    A=A.copy();ok=ok.copy()
    for _ in range(n):
        S=np.zeros_like(A);w=np.zeros(ok.shape,'f4')
        for ax,s in((0,1),(0,-1),(1,1),(1,-1)):q=np.roll(ok,s,ax);S+=np.roll(A,s,ax)*q[...,None];w+=q
        g=~ok&(w>0);A[g]=S[g]/w[g][:,None];ok|=g
    return A
def soft(A,P,nn,ok,sig):                               # 같은 면, 가까운 자리끼리만 흐린다(모으기의 잡티를 없앤다)
    S=np.zeros_like(A);w=np.zeros(ok.shape,'f4')
    for dy in(-2,-1,0,1,2):
        for dx in(-2,-1,0,1,2):
            r=lambda a:np.roll(a,(dy,dx),(0,1));g=np.exp(-(dx*dx+dy*dy)/(2*sig*sig))*(r(ok)&ok&(((r(P)-P)**2).sum(-1)<.35**2)&((r(nn)*nn).sum(-1)>.95));S+=r(A)*g[...,None];w+=g
    return np.where(ok[...,None],S/np.maximum(w,1e-6)[...,None],A)
def vfill(E,K):
    f=np.full(nv,-1);f[vi]=inv;f=f[F[~UL[:nf]]];e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);n=len(K);ok=K<.25;v=[x.copy() for x in E]
    for _ in range(3):
        q=e[ok[e[:,1]]&~ok[e[:,0]]];w=np.bincount(q[:,0],minlength=n);k=w>0
        if not k.any():break
        for x in v:x[k]=np.stack([np.bincount(q[:,0],x[q[:,1],j],minlength=n) for j in range(x.shape[1])],1)[k]/w[k,None]*.8
        ok=ok|k
    return v
if __name__=='__main__':
    L=np.array(J['lamps'],'f4').reshape(-1,3);kinds=json.load(open(os.environ['LAMPS'])) if 'LAMPS' in os.environ else J.get('lamp_kinds') or [8]*len(L);assert len(kinds)==len(L),'등의 수가 다르다';LP=np.c_[L,kinds]
    a,p,n=raster(W,H);say('모으기 텍셀',len(a),'점',len(vk));G,K=run(gather,np.r_[p,V[vk]],np.r_[n,N[vk]]);say('모으기 끝')
    I=np.zeros((H*W,6),'f4');Pm=np.zeros((H*W,3),'f4');Nm=np.zeros((H*W,3),'f4');ok=np.zeros(H*W,bool);I[a]=G[:len(a)];Pm[a]=p;Nm[a]=n;ok[a]=K[:len(a)]<.25;sh=lambda q:q.reshape(H,W,*q.shape[1:]);I,Pm,Nm,ok=map(sh,(I,Pm,Nm,ok))
    lm_sky=fill(soft(I,Pm,Nm,ok,1.3),ok,12);del I,Pm,Nm
    w2,h2=[int(np.ceil(v*SC/4))*4 for v in(W,H)];a,p,n=raster(w2,h2);say('등과 해 텍셀',len(a));D,S=run(direct,np.r_[p,V[vk]],np.r_[n,N[vk]]);say('등과 해 끝')
    ok=np.zeros(h2*w2,bool);ok[a]=True;A=np.zeros((h2*w2,4),'f4');A[a]=np.c_[D,S][:len(a)];A=fill(A.reshape(h2,w2,4),ok.reshape(h2,w2),4)
    m=len(G)-len(vk);v=vfill([G[m:],np.c_[D,S][len(a):]],K[m:]);vc=[np.zeros((nv,q.shape[1]),'f4') for q in v]
    for x,q in zip(vc,v):x[vi]=q[inv]
    B=J['box'];y=np.percentile(V[F[~see[:nf]].ravel(),1][::7],[1,99]);lo=c(B[0],y[0]-.5,B[1]);hi=c(B[2],min(y[1],y[0]+13.),B[3])
    if 'VOLBOX' in os.environ:q=[float(t) for t in os.environ['VOLBOX'].split(',')];lo,hi=c(*q[:3]),c(*q[3:])
    nx,ny,nz=[int(t) for t in np.ceil((hi-lo)/VSTEP)+1];zz,yy,xx=np.mgrid[0:nz,0:ny,0:nx];p=(lo+np.stack([xx,yy,zz],-1).reshape(-1,3)*VSTEP).astype('f4');say('방향 상자',nx,ny,nz)
    r=par(volume,[(i,p[i:i+20000]) for i in range(0,len(p),20000)]);d=np.concatenate([q[1] for q in r]).reshape(nz,ny,nx,3);k=np.concatenate([q[2] for q in r]).reshape(nz,ny,nx)<.3
    for _ in range(3):                                  # 벽 속 칸은 이웃 칸으로 메운다
        s=np.zeros_like(d);w=np.zeros(k.shape,'f4')
        for ax in range(3):
            for q in(1,-1):g=np.roll(k,q,ax);s+=np.roll(d,q,ax)*g[...,None];w+=g
        g=~k&(w>0);d[g]=s[g]/w[g][:,None];k|=g
    np.savez(OUT+UN+'.npz',lm_sky=lm_sky[...,:3].astype('f2'),lm_bnc=lm_sky[...,3:].astype('f2'),lm_dir=A.astype('f2'),vc_sky=vc[0][:,:3],vc_bnc=vc[0][:,3:],vc_dir=vc[1],vol=np.clip(np.round((d*.5+.5)*255),0,255).astype('u1'),vol_lo=lo,vol_step=VSTEP,sun=np.r_[SUND,SUNC]);say('끝')
