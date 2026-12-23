"""북쪽 거리(z_ogado)가 생기기 전에 z_jrp15가 북쪽 끝을 가리려고 세운 임시 건물 네 채(zp_bldg, y 299 북쪽)를 뺀다. 지금은 길과 선로 위에 서 있다. 다시 굽지 않음.
jrp/body.py에서도 뺐으므로 z_jrp15를 다시 지으면 필요 없다. 가부키초 구역(z_kabukist)이 같은 자리(y 292~302)를 덮어 둔 갈색 흙판과 그 남쪽 앞면도 뺀다. 가부키초 구역을 다시 지으면 open_ogado.py 다음에 다시 돌린다.
쓰는 법: python3 open_jrp.py <data 폴더> <저장할 폴더>"""
import sys,os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];sys.argv=['open_eastground.py',src,out,D+'/../eastground/bldg.json','0'];sys.path[:0]=[D+'/../kabukist',D];import open_eastground as o
def fix(name,T,A):return np.concatenate([T,A],-1)[T[...,1].min(1)<299] if name=='zp_bldg' else None
def fixc(T):return T[~((T[...,1].min(1)>299.5)&(T[...,2].max(1)>20))]
o.run('z_jrp15',fix,fixc)
def kab(name,T,A):
    X=np.concatenate([T,A],-1);low=(T[...,1].min(1)>291.5)&(T[...,1].max(1)<306)&(T[...,0].max(1)<-5)&(T[...,2].max(1)<5.25)
    if name=='zkb_earth':return X[~low]
    if name=='zg_conc':return X[~(low&(np.ptp(T[...,1],axis=1)<.05)&(T[...,1].min(1)<293))]
o.run('z_kabukist',kab,lambda T:T)
