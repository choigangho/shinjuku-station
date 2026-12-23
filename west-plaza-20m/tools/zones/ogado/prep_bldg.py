"""PLATEAU 건물 목록(eastground/prep_plateau.py의 run을 x -330~20, y 230~640으로 넓혀 만든 lodE.json)에서 이 구역과 배경에 쓸 건물만 골라 bldg.json을 쓴다. prep_bldg.py <lodE.json>
서쪽 광장·가부키초 구역에도 같은 건물이 배경으로 들어 있어 open_ogado.py가 그쪽 것을 뺀다"""
import json,sys,os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));O=[]
SKIP={'1280','2725','2503','597','891','2197','1213','1951','2056'}                  # 서쪽 광장 구역에 남는 건물, 가부키초 구역에 남는 건물, 따로 만드는 지붕
for b in json.load(open(sys.argv[1])):
    q=b['box'];x,y,h=(q[0]+q[3])/2,(q[1]+q[4])/2,q[5]-q[2];k=b['id'].split('-')[-1]
    if k in SKIP or h<2.5 or not(-262<x<-12) or (y<350 and k!='1632' and not(-107<x<-66 and y>338)) or y>600 or np.hypot(max(abs(q[0]+150),abs(q[3]+150)),max(abs(q[1]-200),abs(q[4]-200)))>488:continue
    if x>-66 and y<470:continue                                                  # 철길 둑 위의 작은 시설
    O.append(dict(id=k,P=[[t[0],R] for t,R in b['P'] if t in('WallSurface','RoofSurface')]))
json.dump(O,open(D+'/bldg.json','w'),separators=(',',':'));print(len(O))
