"""굽기와 저장 사이에 한 번 실행: 지하 쪽 모형이 없을 때만 쓰는 가림판(zeg_pv)와 서쪽 광장 구역에 이미 있는 하늘(zg_sky)을 뺀다. WORK 폴더의 scene.pkl, bake.pkl을 고침"""
import pickle,os
import numpy as np
PV=('zeg_pv','zg_sky')
W=os.environ['WORK'];S=pickle.load(open(W+'/scene.pkl','rb'));K=pickle.load(open(W+'/bake.pkl','rb'));keep=[n.split('|')[0] not in PV for n in K['names']];o=0;vc=[]
for k,l in zip(keep,K['lens']):
    if k:vc.append(K['vc'][o:o+l])
    o+=l
K['vc']=np.concatenate(vc);K['lens']=[l for k,l in zip(keep,K['lens']) if k];K['names']=[n for k,n in zip(keep,K['names']) if k];S['mesh']={n:m for n,m in S['mesh'].items() if n.split('|')[0] not in PV};pickle.dump(S,open(W+'/scene.pkl','wb'));pickle.dump(K,open(W+'/bake.pkl','wb'));print('가림판 뺌',keep.count(False))
