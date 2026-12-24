"""지하철 출구 D1~D4를 막아 둔 덮개와 문(zog_lid, zog_lid2, zog_lid3), 그 자리의 충돌면을 z_ogado에서 뺀다. 출구 구역(z_nishi_ex)과 함께 합칠 때만 씀. 다시 굽지 않음.
쓰는 법: python3 open_exits.py <data 폴더> <저장할 폴더> [D1,D2,D3,D4]"""
import sys,os
import numpy as np
from shapely.geometry import Polygon,LineString
from shapely import contains_xy
D=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];K=(sys.argv[3] if len(sys.argv)>3 else 'D1,D2,D3,D4').split(',');sys.argv=['open_eastground.py',src,out,D+'/../eastground/bldg.json','0'];sys.path[:0]=[D+'/../kabukist',D];import open_eastground as o
P={'D3':[(-120.55,409.96),(-118.47,410.25),(-119.19,415.40),(-121.27,415.11)],'D4':[(-173.91,428.10),(-167.24,428.65),(-167.52,432.08),(-174.20,431.53)],'D1':[(-104.80,326.30),(-104.40,323.13),(-101.42,323.50),(-101.82,326.68)],'D2':[(-150.18,353.90),(-147.61,353.51),(-147.16,356.47),(-149.73,356.86)]}
SIDE={'D1':(0,1),'D2':(0,1),'D3':(0,1),'D4':(3,0)}                                # 드나드는 변
R={k:Polygon(P[k]) for k in K};inn=lambda q,C:contains_xy(q,C[:,0],C[:,1])
def fix(name,T,A):
    if name[:7]!='zog_lid' and name!='zoy_shut':return None                        # zoy_shut: D1 입구에 걸친 셔터
    X=np.concatenate([T,A],-1);C=T.mean(1)[:,:2];r=np.zeros(len(T),bool)
    for q in R.values():r|=inn(q.buffer(.45),C)
    return X[~r]
def fixc(T):
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);w=np.abs(n[:,2])<.3*np.maximum(np.linalg.norm(n,axis=1),1e-9);C=T.mean(1)[:,:2];r=np.zeros(len(T),bool)
    for k,q in R.items():
        if k in('D3','D4'):r|=~w&inn(q.buffer(.002),C)
    X=T[~r];w=w[~r]
    for k,q in R.items():                                                         # 드나드는 변의 충돌벽: 그 폭만큼만 잘라 냄
        a,b=(np.array(P[k][i],float) for i in SIDE[k]);d=(b-a)/np.hypot(*(b-a));n=np.array([d[1],-d[0]]);n=n if (np.array(q.centroid.coords[0])-a)@n>0 else -n;H=o.H((*d,d@a+.05),(*-d,-(d@b)+.05),(*n,n@a-.9),(*-n,-(n@a)-.5));W,F=X[w],X[~w];W=o.cut(W,np.zeros((len(W),3,0)),H);X=np.concatenate([W,F]);w=np.r_[np.ones(len(W),bool),np.zeros(len(F),bool)]
    return X
o.run('z_ogado',fix,fixc)
