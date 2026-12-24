"""종류 목록 CSV: python3 catalog.py"""
import json,csv,os
H=os.path.dirname(os.path.abspath(__file__))+'/../';J=json.load(open(H+'props_add.json'));K=dict(floor='바닥',wall='벽',ceil='천장',table='카운터 위')
with open(H+'props_variety.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['이름','무리','붙는 곳','폭_m','깊이_m','높이_m','삼각형','재질 수','근거','설명'])
    for k,v in J.items():d=[b-a for a,b in zip(v['min'],v['max'])];w.writerow([k,v['kin'],K[v['kind']],*(f'{q:.2f}' for q in d),v['tris'],len(v['mats']),v['basis'],v['note']])
