"""소품 놓기. 사용: import props; props.place(B,'vending_red',x,y,각도)
각도는 위에서 볼 때 반시계 방향(도), 0이면 정면이 -y(남쪽). 바닥 소품은 바닥면 중심, 벽걸이는 뒷면 중심(z=0이 바닥), 천장 설비는 부착면 중심(z=천장 높이)을 원점으로 한다."""
import numpy as np,json,os
D=os.path.dirname(os.path.abspath(__file__));INFO=json.load(open(D+'/props.json'));MATS=json.load(open(D+'/prop_mats.json'));_C={}
# 충돌 상자 꼭짓점 순서: 아래 네 점(반시계), 위 네 점
_F=[(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7),(4,5,6),(4,6,7),(0,2,6),(0,6,4),(1,3,7),(1,7,5)]
def load(name):
    if name not in _C:
        z=np.load(f'{D}/npz/{name}.npz');_C[name]={k:z[k] for k in z.files}
    return _C[name]
def facing(nx,ny):
    """정면이 (nx,ny) 방향을 보게 하는 각도(도)"""
    return float(np.degrees(np.arctan2(nx,-ny)))
def place(B,name,x,y,deg=0.,z=0.,collide=True):
    """Builder B에 소품을 더한다. 돌려주는 값은 삼각형 수"""
    d=load(name);a=np.radians(deg);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1.]]);t=np.array([x,y,z],float);n=0
    for k in d:
        if not k.endswith('/v'):continue
        m=k[:-2];B.add(m,d[k]@R.T+t,d[m+'/n']@R.T,d[m+'/uv'],None,d[m+'/f']);n+=len(d[m+'/f'])
    if collide:
        for c in d['col']:B.col.append((c@R.T+t)[np.array(_F)])
    return n
