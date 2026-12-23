"""거리 구역(z_ogado)에서 출구 안쪽과 겹치는 땅, 가게 안 물건, 충돌면을 잘라 낸다. 다시 굽지 않는다.
- 문 안쪽의 네모난 자리(BOX): 보이는 면과 충돌면을 모두 자른다.  - D1과 D2의 건물 안에서 땅에서 3m보다 얕은 계단과 바닥: 땅 충돌면만 자른다(거리의 땅이 건물 밑까지 이어져 계단이 걸리므로).
먼저 zones/ogado/open_exits.py로 덮개를 뺀 뒤에 돌린다. 쓰는 법: python3 open_street.py <z_ogado와 z_nishi_d1~d4가 있는 data 폴더> <저장할 폴더>"""
import json,sys,os
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import constrained_delaunay_triangles as tri
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import xplan as X
src,out=sys.argv[1:3];assert os.path.realpath(src)!=os.path.realpath(out);J=json.load(open(src+'/z_ogado.json'));b=bytearray(open(src+'/z_ogado.bin','rb').read())
# (원점, 방향, x 반폭, y0, y1, 바닥에서 위 끝까지, 문턱 높이)
BOX=[(X.A2,-X.DE,1.6,X.L1,X.L1+X.OUT1+.3,2.6,X.H1),(X.O2,X.S2,1.3,-6.4,.3,2.6,X.H2),(X.A6,-X.U3,.85,1.7,6.9,2.55,X.H3),(X.A7,X.D4,1.5,11.95,X.L4+.3,2.2,X.H4)]
def planes(o,d,w,y0,y1,top,h):
    """상자를 이루는 면 여섯: 안쪽이 n@p > c. Godot 좌표"""
    c=X.C+X.E*o[0]+X.N*o[1];f=X.E*d[0]+X.N*d[1];r=X.E*d[1]-X.N*d[0];g=lambda v,k:(np.array([v[0],0,-v[1]]),v@(c)+k-(-120*v[0]+200*v[1])*1.0)      # 지도 p = (x-120, 200-z)
    return [g(r,-w),g(-r,-w),g(f,y0),g(-f,-y1),(np.array([0,1.,0]),h+X.ZB-2.5),(np.array([0,-1.,0]),-(h+X.ZB+top))]
PL=[planes(o,d,w,y0,y1-.3,top,h) for o,d,w,y0,y1,top,h in BOX]+[planes(o,d,w,y1-.32,y1,.15,h) for o,d,w,y0,y1,top,h in BOX]      # 문 안쪽 전체와, 문턱 바깥 0.3m의 바닥만
def outside(P,H):
    """P: (점, 3+속성)의 볼록 다각형. 상자 밖에 남는 조각들"""
    R=[]
    for n,c in H:
        s=P[:,:3]@n-c
        if (s<=1e-6).all():R.append(P);return R
        if (s>=-1e-6).all():continue
        I,O=[],[]
        for i in range(len(P)):
            p,q,a,e=P[i],P[(i+1)%len(P)],s[i],s[(i+1)%len(P)];(I if a>=0 else O).append(p)
            if (a>0)!=(e>0) and a!=e:m=p+(q-p)*(a/(a-e));I.append(m);O.append(m)
        if len(O)>2:R.append(np.array(O))
        if len(I)<3:return R
        P=np.array(I)
    return R
def clip(T):
    """T: (n,3,k). 상자 안을 뺀 삼각형, 건드린 수"""
    m=0
    for H in PL:
        S=np.stack([T[...,:3]@n-c for n,c in H],-1);hit=np.zeros(len(T),bool);new=[]
        for i in np.where(~(S<=1e-6).all(1).any(1))[0]:
            R=outside(T[i].astype(float),H)
            if len(R)==1 and len(R[0])==3 and np.allclose(R[0],T[i]):continue
            hit[i]=True;new+=[[r[0],r[j],r[j+1]] for r in R for j in range(1,len(r)-1)]
        m+=int(hit.sum());T=T[~hit]
        if new:new=np.array(new).reshape(-1,3,T.shape[2]);a=np.linalg.norm(np.cross(new[:,1,:3]-new[:,0,:3],new[:,2,:3]-new[:,0,:3]),axis=1);T=np.concatenate([T,new[a>1e-7].astype(T.dtype)])
    return (T if m else None),m
def put(a):
    while len(b)%16:b.append(0)
    o=len(b);b.extend(a.tobytes());return [o,a.nbytes]
get=lambda r,t,k:np.frombuffer(bytes(b[r[0]:r[0]+r[1]]),t).reshape(-1,k)
for s in J['surfaces']:
    A=np.concatenate([get(s['v'],'<f4',3),get(s['nm'],'<f4',3),get(s['uv'],'<f4',2),get(s['uv2'],'<f4',2),get(s['c'],'u1',4)],1).astype('f8');i=get(s['i'],'<i4',3);T,k=clip(A[i])
    if not k:continue
    q,inv=np.unique(T.reshape(-1,A.shape[1]).round(6),axis=0,return_inverse=True);print(s['name'],'자른 면',k)
    s.update(n=len(q),v=put(q[:,:3].astype('<f4')),nm=put(q[:,3:6].astype('<f4')),uv=put(q[:,6:8].astype('<f4')),uv2=put(q[:,8:10].astype('<f4')),c=put(np.clip(np.round(q[:,10:]),0,255).astype('u1')),i=put(inv.reshape(-1,3).astype('<i4')))
T=get(J['collision'],'<f4',3).reshape(-1,3,3);C,k=clip(T);T=T if C is None else C;print('충돌면: 상자',k)
def near(k,h):
    """출구 k에서 바닥이 문턱보다 3m 넘게 낮지 않은 자리"""
    q=json.load(open(f'{src}/z_nishi_d{k}.json'));c=np.frombuffer(open(f'{src}/z_nishi_d{k}.bin','rb').read(),'<f4',q['collision'][1]//4,q['collision'][0]).reshape(-1,3,3);n=np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0]);c=c[np.abs(n[:,1])>.5*np.maximum(np.linalg.norm(n,axis=1),1e-12)];G=[]
    for t in c.astype(float):                                                     # 높이 h-3.0 위쪽만 남김
        P=[];s_=t[:,1]-(h-3.0)
        for i in range(3):
            j=(i+1)%3
            if s_[i]>=0:P.append(t[i])
            if (s_[i]>0)!=(s_[j]>0):P.append(t[i]+(t[j]-t[i])*(s_[i]/(s_[i]-s_[j])))
        if len(P)>2:G.append(Polygon(np.array(P)[:,[0,2]]).buffer(.01))
    return unary_union(G).buffer(.05,join_style=2).buffer(-.07,join_style=2)
R=[near(1,X.H1+X.ZB),near(2,X.H2+X.ZB)]
n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);flat=np.abs(n[:,1])>.5*np.maximum(np.linalg.norm(n,axis=1),1e-12);keep=[];add=[];k=0
for t,f in zip(T,flat):
    p=Polygon(t[:,[0,2]]) if f else None;H=[q for q in R if f and p.is_valid and p.area>1e-6 and q.intersection(p).area>1e-5]
    if not H:keep.append(t);continue
    k+=1;M=np.linalg.solve(np.c_[t[:,[0,2]],np.ones(3)].astype(float),t[:,1].astype(float))
    for q in H:p=p.difference(q)
    for g in getattr(p,'geoms',[p]):
        if g.geom_type!='Polygon' or g.area<1e-4:continue
        for s in tri(g).geoms:c=np.array(s.exterior.coords)[:3];add.append(np.c_[c[:,0],c@M[:2]+M[2],c[:,1]])
C=np.array(keep+add,'<f4');J['collision']=put(C);print('충돌면: 계단 위의 땅',k,'모두',len(C));
# 드나드는 변: 걷기 검사가 '벽을 밀어 보는 면'으로 여기지 않게 잘게 나눔(0.5m보다 짧은 변은 밀지 않음)
for o_,d,w,_,y1,_,_ in BOX:
    q=X.pt(o_,d,0,y1-.3);c=X.C+X.E*q[0]+X.N*q[1];c=np.array([c[0]+120,200-c[1]])
    for S in J['solids']:
        if not any(np.hypot(*(np.array(v)-c))<9 for v in S):continue
        r=[]
        for u,v in zip(S,S[1:]):u,v=np.array(u,float),np.array(v,float);L=np.hypot(*(v-u));t=np.clip((c-u)@(v-u)/max(L*L,1e-9),0,1);m=int(np.ceil(L/.45)) if np.hypot(*(u+(v-u)*t-c))<.6 and L>.45 else 1;r+=[(u+(v-u)*i/m).tolist() for i in range(m)]
        S[:]=r+[S[-1]]
os.makedirs(out,exist_ok=True);open(out+'/z_ogado.bin','wb').write(b);json.dump(J,open(out+'/z_ogado.json','w'))
