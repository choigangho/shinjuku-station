"""이 구역(z_ogado)이 맡는 자리를 가부키초 구역(z_kabukist)과 서쪽 광장 구역(z_westground)에서 비우고, 이어 걷는 곳의 난간과 충돌벽을 뺀다. 다시 굽지 않고 저장된 .bin/.json만 고침.
쓰는 법: python3 open_ogado.py <data 폴더> <저장할 폴더>
data 폴더에는 zone-kabuki-street의 z_kabukist와 z_westground가 있어야 함"""
import json,sys,os
import numpy as np
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely import contains_xy
D=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];sys.path[:0]=[D+'/../kabukist',D]
from zog_plan import KEEPK,BG
WJ=D+'/../westground/bldg.json';sys.argv=['open_eastground.py',src,out,D+'/../eastground/bldg.json','0'];import open_eastground as o
H=o.H;cut=o.cut;Z=lambda t:np.zeros((len(t),3,0))
GR=o.GR+('zkb_herr','zkb_pave','zkb_slab','zkb_tile','zkb_busl','zg_step') 
MINE=[H((-1,0,-3.83),(0,1,302),(0,-1,-620)),H((1,0,3.83),(-1,0,-14.3),(0,1,302),(0,-1,-350))]
SEAM=[box(14.1,321.5,14.5,329.6),box(2.2,391.6,3.95,401.4),Polygon([(5.7,433.),(6.5,432.6),(9.5,444.2),(8.7,444.4)])]
SPLIT=('1024', '1527', '3546', '2836', '807', '754', '211', '177')      # 두 구역의 경계에 걸친 건물. 한쪽만 빼면 조각나 보이므로 가부키초 구역의 것을 그대로 둠
foot=lambda b:unary_union([Polygon(np.array(R[0])[:,:2]).buffer(.01) for t,R in b['P'] if t=='R'])
keep=unary_union([p.buffer(1.2) for p in KEEPK.values()]+[foot(b).buffer(1.) for b in json.load(open(D+'/../kabukist/bldg.json')) if b['id'] in SPLIT]);OV=unary_union([LineString([q[:2],q[2:]]).buffer(.06) for q in json.load(open(D+'/overlay.json'))])
# 하늘 돔(가운데 -115,-58, 반지름 760)에 걸려 조각나 보이는 먼 건물
FAR=unary_union([q for b in json.load(open(D+'/../kabukist/bldg.json')) for q in[unary_union([Polygon(np.array(R[0])[:,:2]).buffer(.01) for t,R in b['P'] if t=='R'])] if not q.is_empty and max(np.hypot(x+115,y+58) for x,y in q.convex_hull.exterior.coords)>735]).buffer(.4)
isin=lambda P,C:contains_xy(P,C[:,0],C[:,1])
def kab(name,T,A):
    X=np.concatenate([T,A],-1);C=T.mean(1)[:,:2]
    if name in GR and name!='zg_step':
        flat=T[...,2].max(1)<9
        Y=X[flat]
        for R in MINE:Y=cut(Y[...,:3],Y[...,3:],R)
        return np.concatenate([Y,X[~flat]])
    r=np.zeros(len(T),bool)
    for R in MINE:r|=o.inside(C,R)
    r&=~isin(keep,C)
    if name=='zkb_side':r|=isin(OV,C)
    r|=isin(FAR,C)
    return X[~r]
def walls(T):n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);return np.abs(n[:,2])<.3*np.maximum(np.linalg.norm(n,axis=1),1e-9)
def kabc(T):
    w=walls(T);W,F=T[w],T[~w];W=W[~isin(unary_union(SEAM+[box(-300,302,2.45,620)]),W.mean(1)[:,:2])]
    for R in MINE:F=cut(F,Z(F),R)
    return np.concatenate([W,F])
FP={}
for b in json.load(open(WJ)):FP[b['id']]=unary_union([Polygon(np.array(R[0])[:,:2]).buffer(.01) for t,R in b['P'] if t=='R'])
own={b['id'] for b in BG}|{'891','2197','2139','1055'};GO=unary_union([p for k,p in FP.items() if k in own and k!='1280']).buffer(.35);RAIL=box(-113.9,256.5,-103.2,257.5)
def west(name,T,A):
    X=np.concatenate([T,A],-1);C=T.mean(1)[:,:2]
    if name=='zg_asphb':return cut(X[...,:3],X[...,3:],H((1,0,-260),(0,1,302),(0,-1,-620),(-1,0,75)))
    if name[:4] in('zg_b','zg_n','zg_c') and name[:6]!='zg_bus' or name in('zg_roof','zg_roofd','zg_conc'):
        if name not in('zg_brick','zg_cob','zg_cream'):return X[~(isin(GO,C)&(C[:,1]>302.5))]
    if name in('zg_metal','zg_orgp','zg_steel','zg_red'):return X[~(isin(RAIL,C)&(T[...,2].max(1)<8.3))]
def westc(T):w=walls(T);C=T.mean(1)[:,:2];return T[~(w&isin(box(-107.8,256.6,-100.2,257.4),C))]
o.run('z_kabukist',kab,kabc);o.run('z_westground',west,westc)
