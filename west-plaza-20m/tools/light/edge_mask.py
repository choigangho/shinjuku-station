"""새 빛과 예전 빛을 섞는 무게(0~1)를 만든다. 이웃 구역에는 아직 해가 없어, 구역 경계에서 밝기가 잘린 듯 갈리는 것을 막는다.
쓰는 법: python3 edge_mask.py <data 폴더> <구역> <relight.py의 .npz> x0,y0,x1,y1 서,남,동,북      상자는 새 빛만 쓰는 자리(지도 좌표 m), 뒤의 넷은 상자 밖 몇 m에 걸쳐 예전 빛으로 돌아갈지"""
import sys,os,json,numpy as np
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
DD,UN,NP=sys.argv[1]+'/',sys.argv[2],sys.argv[3];X0,Y0,X1,Y1=[float(v) for v in sys.argv[4].split(',')];W,S,E,N=[float(v) for v in sys.argv[5].split(',')]
J=json.load(open(DD+UN+'.json'));b=np.memmap(DD+UN+'.bin','u1','r');g=lambda a,t,k:np.frombuffer(b[a[0]:a[0]+a[1]].tobytes(),t).reshape(-1,k)
def weight(P):
    x,y=P[:,0]-120.,200.-P[:,2];d=np.hypot(np.maximum(np.maximum((X0-x)/W,(x-X1)/E),0),np.maximum(np.maximum((Y0-y)/S,(y-Y1)/N),0));t=np.clip(1-d,0,1);return (t*t*(3-2*t)).astype('f4')
V,U,F,o=[],[],[],0
for s in J['surfaces']:v=g(s['v'],'<f4',3);V.append(v);U.append(g(s['uv2'],'<f4',2));F.append(g(s['i'],'<i4',3)+o);o+=len(v)
V,U,F=map(np.concatenate,(V,U,F));h,w=np.load(NP)['lm_dir'].shape[:2];k=np.where(U[F[:,0],0]>-.5)[0];q=np.zeros((len(k),3,3),'f4');q[...,:2]=U[F[k]]*[w,h];sc=rs.EmbreeScene();TriangleMesh(sc,q);M=np.full(h*w,-1.,'f4')
for y0 in range(0,h,256):
    yy,xx=np.mgrid[y0:min(h,y0+256),0:w];O=np.c_[xx.ravel()+.5,yy.ravel()+.5,np.ones(xx.size)].astype('f4');r=sc.run(O,np.tile(np.array([0,0,-1.],'f4'),(len(O),1)),output=1);t=r['primID'];i=np.where(t>=0)[0];f=F[k[t[i]]];u=r['u'][i][:,None];v=r['v'][i][:,None];M[i+y0*w]=weight(V[f[:,0]]*(1-u-v)+V[f[:,1]]*u+V[f[:,2]]*v)
M=M.reshape(h,w)
for _ in range(6):                                          # 조각 둘레의 빈 텍셀은 이웃 값으로
    e=M<0
    if not e.any():break
    s=np.zeros_like(M);c=np.zeros_like(M)
    for ax,d in((0,1),(0,-1),(1,1),(1,-1)):r=np.roll(M,d,ax);q=r>=0;s+=np.where(q,r,0);c+=q
    g_=e&(c>0);M[g_]=s[g_]/c[g_]
np.savez(NP[:-4]+'_edge.npz',lm=np.clip(M,0,1).astype('f2'),vc=weight(V));print('섞는 무게: 온전히 새 빛',round(float((weight(V)>.99).mean()),3))
