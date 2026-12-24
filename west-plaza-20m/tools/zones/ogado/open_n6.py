"""철길 밑 굴다리 구역(z_ogado_N6)이 새로 지은 건물 자리의 옛 벽을 북쪽 거리(z_kabukist_N1, N2)에서 뺀다. 땅과 충돌면은 그대로 두고, 다시 굽지 않는다. 두 번 돌려도 결과가 같다.
쓰는 법: python3 open_n6.py <data 폴더> <저장할 폴더>"""
import sys,os
import numpy as np
from shapely.geometry import Polygon,LineString
from shapely import contains_xy
D=os.path.dirname(os.path.abspath(__file__));src,out=sys.argv[1:3];sys.argv=['open_eastground.py',src,out,D+'/../eastground/bldg.json','0'];sys.path[:0]=[D+'/../kabukist',D];import open_eastground as o
GROUND={'zg_asph','zg_asphb','zkb_herr','zkb_pave','zkb_side','zg_line','zg_yline','zg_kerb','zg_tac','zg_red'}
WHOLE=[Polygon(p).buffer(.75,join_style=2) for p in([(-2.2,369.1),(7.6,342.5),(17.,364.7),(1.2,371.4)],[(-6.2,389.8),(-3.9,378.5),(.4,376.6),(4.7,386.3)],[(-7.4,395.5),(-6.2,390.),(.3,388.),(2.9,396.1),(-4.6,398.4)])]   # 2139, 1055, 2197: 통째로 새로 지음
A891=[(15.94,431.73),(12.87,431.83),(10.82,431.62),(7.83,430.98),(5.04,430.06),(2.54,428.71),(.43,427.39),(-3.,424.42),(-4.52,422.65),(-6.17,420.45),(-7.38,418.29),(-8.25,416.18),(-8.93,413.66),(-9.42,411.08),(-9.64,407.93),(-9.41,405.24),(5.85,400.73)]
ARC=LineString(A891[:16]).buffer(.75);LOW=LineString(A891[4:]).buffer(.75,cap_style=2)                                                                                                       # 891: 둥근 앞면 위층과, 서쪽 1층
FACES=[((8.5,342.),(12.1,337.7)),((12.1,337.1),(15.5,335.))]                                                                                                                                 # 2814, 516의 남서쪽 앞면
GAP=[np.array(q) for q in((1,0,3.83),(0,1,349.9),(-4.,-1.47,-(4.*3.83+1.47*353.9)))]                 # 2139 앞 보도의 세모난 빈자리: 새 보도가 깔림
inn=lambda p,T:contains_xy(p,T[...,0],T[...,1]).all(1)
def fix(name,T,A):
    if name in GROUND:return o.cut(T,A,GAP)
    r=np.zeros(len(T),bool)
    for p in WHOLE:r|=inn(p,T)&(name!='zkb_fgry')                                 # zkb_fgry: 맞붙은 이웃 건물의 벽
    if name not in('zg_conc','zg_roofd'):
        r|=inn(ARC,T)&(T[...,2].min(1)>5.0);r|=inn(LOW,T)
        for a,b in FACES:
            a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));d=(b-a)/L;n=np.array([d[1],-d[0]]);u,w=(T[...,:2]-a)@d,(T[...,:2]-a)@n;r|=((u>-.35)&(u<L+.2)&(w<.9)).all(1)&(((w>-.35).all(1))|((w>-4.4).all(1)&(T[...,2].max(1)<8.)&(u.max(1)<L-.0)))
    return np.concatenate([T,A],-1)[~r]
if __name__=='__main__':
    for z in('z_kabukist_N1','z_kabukist_N2'):o.run(z,fix,lambda T:T)
