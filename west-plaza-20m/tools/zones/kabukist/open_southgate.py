"""신남쪽 구역(z_southgate)의 먼 배경 가운데 y 302 북쪽(동쪽 광장 북쪽 거리 자리)을 덮는 먼 땅(zu_far)과 상자 건물(zu_b*)을 뺀다. 다시 굽지 않는다. 충돌면은 그대로.
쓰는 법: python3 open_southgate.py <data 폴더> <저장할 폴더>"""
import sys,os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];sys.argv=['open_eastground.py',src,out,D+'/bldg.json','0'];sys.path.insert(0,D)
import open_eastground as o
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
N0=302
def fix(name,T,A):
    X=np.concatenate([T,A],-1)
    if name=='zu_far':return o.cut(T,A,o.H((0,1,N0)))
    if name[:4]!='zu_b' or name[4:]not in '012345' or T[...,1].max()<=N0:return None
    q,j=np.unique(T[...,:2].reshape(-1,2).round(2),axis=0,return_inverse=True);j=j.ravel().reshape(-1,3)     # 이어진 삼각형끼리 한 건물로
    n=len(q);g=connected_components(coo_matrix((np.ones(len(j)*2),(np.r_[j[:,0],j[:,1]],np.r_[j[:,1],j[:,2]])),(n,n)),False)[1][j[:,0]]
    c=np.array([T[g==k][...,1].mean() if (g==k).any() else 0 for k in range(g.max()+1)]);return X[c[g]<=N0]
o.run('z_southgate',fix,lambda T:T)
