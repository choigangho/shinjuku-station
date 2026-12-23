"""동쪽 광장 구역(z_eastground)에서 북쪽 거리(z_kabukist)와 동쪽 거리(z_shindori)가 맡는 자리를 비우고, 서쪽 광장 구역(z_westground)의 먼 땅 가운데 x -75 동쪽, y 302 북쪽을 뺀다. 다시 굽지 않고 저장된 .bin/.json을 다시 씀.
쓰는 법: python3 open_eastground.py <data 폴더> <저장할 폴더> <eastground/bldg.json> [산초메]  (마지막 인자 0이면 동쪽 거리 자리는 그대로 둠)"""
import json,sys,os
import numpy as np
from shapely.geometry import Polygon,Point,box
from shapely.ops import unary_union
from shapely import contains_xy
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);from zkb_plan import KEEP
src,out,BJ=sys.argv[1:4];EAST=(sys.argv[4] if len(sys.argv)>4 else '1')!='0';assert os.path.realpath(src)!=os.path.realpath(out);os.makedirs(out,exist_ok=True)
LIST='2054 2208 997 1781 1810 318 3027 638 1148 2856 34 734 3671 2889 1316 3251 2179 1217 751 1464 1745 829 1957 2911 2732 968 2402 1565 2906 2058 2817 613 1485 699 2174 1811 3471 414 1710 2014 1475 379 3456 2875 3224 1398 3261 3154 92 2247 2477 1670 3133 1566 3631 3086 3268 1195 707 3562 1567 2316'.split()   # 신주쿠도리 거리(산초메 쪽 스레드)가 맡는 건물
FP={}
for b in json.load(open(BJ)):FP[b['id']]=unary_union([Polygon(np.array(R[0])[:,:2]).buffer(.01) for t,R in b['P'] if t=='R']).buffer(.05).buffer(-.05)
lst=[k for k in LIST if k in FP] if EAST else [];print('목록 가운데 찾은 건물',len(lst),'없는 것',[k for k in LIST if k not in FP] if EAST else '')
keepb=unary_union([p for k,p in FP.items() if k not in lst and p.centroid.y<322]+[KEEP[0],KEEP[1]]);kz=unary_union(KEEP).buffer(.7);gone=unary_union([FP[k].buffer(1.7 if k in('751','379') else .06) for k in lst]) if lst else Polygon()
GR=('zg_asph','zg_asphb','zg_kerb','zg_line','zg_yline','zg_tac','zeg_pave','zeg_plz','zeg_band','zeg_art','zg_red','zg_slab','zg_cob')
H=lambda *a:[np.array(q,float) for q in a]                                       # 반평면들 (nx,ny,c): nx*x+ny*y>c 이면 안쪽
MINE=[H((0,1,322),(-1,0,-113)),H((1,0,113),(0,1,380))];THEIR=[H((1,0,110.4),(0,1,245),(0,-1,-380))];FARE=[H((1,0,132.1),(0,-1,-380))]
GATE=H((1,0,27.3),(-1,0,-36.3),(0,1,299.5),(0,-1,-307.6));SEAM=H((1,0,109.9),(-1,0,-111.2),(0,1,243.),(0,-1,-284.9))
def cut(T,A,R):
    """삼각형 T(n,3,3)와 꼭짓점 값 A에서 볼록한 자리 R의 안쪽을 잘라 냄"""
    xy=np.stack([T[...,0],T[...,1]],-1);d=np.stack([xy@h[:2]-h[2] for h in R],-1);ins=(d>-1e-4).all((1,2));outs=(d<=1e-4).all(1).any(1);keep=[np.where(outs&~ins)[0]];new=[]
    for t in np.where(~ins&~outs)[0]:
        P=np.c_[T[t],A[t]]
        for h in R:
            s=P[:,:2]@h[:2]-h[2];o,i=[],[]
            for a in range(len(P)):
                b=(a+1)%len(P);(o if s[a]<=0 else i).append(P[a])
                if s[a]*s[b]<0:q=P[a]+(P[b]-P[a])*(s[a]/(s[a]-s[b]));o.append(q);i.append(q)
            new+=[np.array([o[0],o[k],o[k+1]]) for k in range(1,len(o)-1)] if len(o)>2 else [];P=np.array(i)
            if len(P)<3:break
    N=np.array(new) if new else np.zeros((0,3,3+A.shape[2]));return np.concatenate([np.concatenate([T,A],-1)[keep[0]],N])
inside=lambda c,R:np.all([c@h[:2]>h[2] for h in R],0)
def run(z,fix,fixc):
    J=json.load(open(f'{src}/{z}.json'));b=open(f'{src}/{z}.bin','rb').read();O=bytearray();cnt=0;get=lambda q,t,k:np.frombuffer(b,t,q[1]//np.dtype(t).itemsize,q[0]).reshape(-1,k)
    def put(a):o=len(O);O.extend(a.tobytes());return [o,a.nbytes]
    S=[]
    for s in J['surfaces']:
        v,nm,uv,uv2,c,i=get(s['v'],'<f4',3),get(s['nm'],'<f4',3),get(s['uv'],'<f4',2),get(s['uv2'],'<f4',2),get(s['c'],'u1',4),get(s['i'],'<i4',3);W=np.c_[v[:,0]-120,200-v[:,2],v[:,1]].astype(float);A=np.c_[nm,uv,uv2,c.astype(float)][i];T=W[i];X=fix(s['name'].split('|')[0],T,A)
        if X is None:q=(v,nm,uv,uv2,c,i)
        else:
            cnt+=len(i)-len(X);X=X.reshape(-1,X.shape[-1])
            if not len(X):continue
            X,j=np.unique(X.round(5),axis=0,return_inverse=True);f=lambda a:a.astype('<f4');q=(f(np.c_[X[:,0]+120,X[:,2],200-X[:,1]]),f(X[:,3:6]),f(X[:,6:8]),f(X[:,8:10]),X[:,10:14].round().clip(0,255).astype('u1'),j.ravel().reshape(-1,3).astype('<i4'))
        S.append(dict(name=s['name'],n=len(q[0]),v=put(q[0]),nm=put(q[1]),uv=put(q[2]),uv2=put(q[3]),c=put(q[4]),i=put(q[5])))
    c=get(J['collision'],'<f4',9).reshape(-1,3,3);T=np.stack([c[...,0]-120,200-c[...,2],c[...,1]],-1).astype(float);X=fixc(T);J['collision']=put(np.stack([X[...,0]+120,X[...,2],200-X[...,1]],-1).astype('<f4'));J['surfaces']=S
    for k in('lightmap','env'):o,l=J[k]['d'];J[k]['d']=put(np.frombuffer(b,'u1',l,o))
    J['tris'][0]-=cnt;open(f'{out}/{z}.bin','wb').write(O);json.dump(J,open(f'{out}/{z}.json','w'));print(z,'뺀 삼각형',cnt,'충돌',len(T),'->',len(X))
def east(name,T,A):
    C=T.mean(1)[:,:2];x0,y0=T[...,0].max(),T[...,1].max()
    X=np.concatenate([T,A],-1)
    if name in GR:
        for R in MINE+((THEIR+(FARE if name=='zg_asphb' else [])) if EAST else []):X=cut(X[...,:3],X[...,3:],R)
        return X
    r=np.zeros(len(T),bool)
    for R in MINE:r|=inside(C,R)&~contains_xy(kz,C[:,0],C[:,1])
    r|=inside(C,GATE)&(T[...,2].max(1)<5.2)
    if EAST:
        k=contains_xy(keepb.buffer(.03),C[:,0],C[:,1]);r|=contains_xy(gone,C[:,0],C[:,1])&~k;r|=inside(C,THEIR[0])&~contains_xy(keepb.buffer(1.7),C[:,0],C[:,1]);r|=inside(C,SEAM)&(T[...,2].max(1)<7)&~k
    return X[~r]
def eastc(T):
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(n,axis=1);wall=np.abs(n[:,2])<.3*np.maximum(l,1e-9);W,F=T[wall],T[~wall];Z=lambda t:np.zeros((len(t),3,0))
    for R in[GATE]+([SEAM] if EAST else []):W=cut(W,Z(W),R)
    for R in MINE+(THEIR if EAST else []):F=cut(F,Z(F),R)
    return np.concatenate([W,F])
def west(name,T,A):
    if name!='zg_asphb':return None
    X=np.concatenate([T,A],-1);return cut(X[...,:3],X[...,3:],H((0,1,302),(1,0,-75)))
if __name__=='__main__':run('z_eastground',east,eastc);run('z_westground',west,lambda T:T)
