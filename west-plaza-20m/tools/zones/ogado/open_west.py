"""백화점 별관의 짐 싣는 칸(zna_block.py의 bhal) 앞을 막는 옛 벽(z_westground_far의 zg_nb)에 구멍을 낸다. 다시 굽지 않음. z_westground를 다시 지으면 다시 돌릴 것.
쓰는 법: python3 open_west.py <data 폴더> <저장할 폴더>"""
import sys,os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];sys.argv=['open_eastground.py',src,out,D+'/../eastground/bldg.json','0'];sys.path[:0]=[D+'/../kabukist',D];import open_eastground as o
A0=np.array([-137.35,339.85]);U=np.array([-196.1,351.6])-A0;U/=np.hypot(*U);N=np.array([U[1],-U[0]])                        # 북쪽 벽의 시작점, 방향, 바깥쪽
if N[1]<0:N=-N
HOLE=(41.9,59.8,0.,11.05)                                                         # 벽을 따라간 거리와 높이(m)
def fix(name,T,A):
    if name!='zg_nb':return None
    P=T[...,:2]-A0;q=np.stack([P@U,T[...,2],P@N],-1);k=(np.abs(q[...,2])<.7).all(1)&(q[...,0].max(1)>HOLE[0])&(q[...,0].min(1)<HOLE[1])&(q[...,1].min(1)<HOLE[3])
    if not k.any():return None
    X=o.cut(q[k],A[k],o.H((1,0,HOLE[0]),(-1,0,-HOLE[1]),(0,1,HOLE[2]),(0,-1,-HOLE[3])));V=X[...,:3].copy();X[...,:2]=A0+V[...,:1]*U+V[...,2:]*N;X[...,2]=V[...,1];print('구멍 낸 세모',int(k.sum()),'->',len(X))
    return np.concatenate([np.concatenate([T,A],-1)[~k],X])
o.run('z_westground_far',fix,lambda T:T)
