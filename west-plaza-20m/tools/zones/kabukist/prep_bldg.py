"""PLATEAU 건물 목록(eastground/prep_plateau.py의 run을 x -150~230, y 322~640으로 넓혀 만든 lodE.json)에서 이 구역과 먼 배경에 쓸 건물만 골라 bldg.json을 쓴다. prep_bldg.py <lodE.json>"""
import json,sys,os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));O=[]
SKIP={'1550','455','379',                                                       # 동쪽 광장 구역에 남는 건물 둘과 산초메 쪽 구역의 건물
 '2746','1347','761','2852',                                                   # 새 건물 자리에 있던 옛 건물
 '1994','1855'}                                                                # 2025년 사진에서 헐려 빈터가 된 건물
for b in json.load(open(sys.argv[1])):
    q=b['box'];x,y,h=(q[0]+q[3])/2,(q[1]+q[4])/2,q[5]-q[2];k=b['id'].split('-')[-1];P=[[t[0],R] for t,R in b['P'] if t in('WallSurface','RoofSurface')]
    if k=='1250':                                                               # 길 끝에 보이는 높은 건물: 하늘 돔 밖이라, 보는 각이 같게 0.72배로 당겨 놓음
        c=np.array([90.,480.,1.7]);P=[[t,[((np.array(r)-c)*.72+c).round(2).tolist() for r in R]] for t,R in P]
    elif k in SKIP or y<322 or h<3 or (x>113 and y<380) or x>195 or y>612 or (x<-12 and (y<350 or h<14)) or np.hypot(max(abs(q[0]+150),abs(q[3]+150)),max(abs(q[1]-200),abs(q[4]-200)))>488:continue
    O.append(dict(id=k,P=P))
json.dump(O,open(D+'/bldg.json','w'),separators=(',',':'));print(len(O))
