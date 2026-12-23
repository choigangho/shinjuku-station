"""빛 계산이 끝난 모형 전체를 DZ(바닥 높이)만큼 올리고, DROP에 적힌 재질(임시 벽, 하늘)을 뺀다. bake.py와 export.py 사이에 한 번 실행한다"""
import pickle,os
import numpy as np
W=os.environ.get('WORK','/tmp/w');f=W+'/scene.pkl';D=pickle.load(open(f,'rb'));z=D.pop('DZ');dr=[k for k in D.pop('DROP',[]) if k in D['mesh']]
if dr:
    K=pickle.load(open(W+'/bake.pkl','rb'));o=np.r_[0,np.cumsum(K['lens'])];keep=[i for i,k in enumerate(K['names']) if k not in dr]
    K['vc']=np.concatenate([K['vc'][o[i]:o[i+1]] for i in keep]);K['lens']=[K['lens'][i] for i in keep];K['names']=[K['names'][i] for i in keep];pickle.dump(K,open(W+'/bake.pkl','wb'))
    for k in dr:D['mesh'].pop(k)
    print('뺀 재질',dr)
# ---------- 밝기 맞춤: 건물 축이 지도와 11.87도 어긋나 look.json의 네모 상자로는 안과 밖을 나눌 수 없어, 계산한 빛에 자리별 배율을 바로 곱한다
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tone import tone
K=pickle.load(open(W+'/bake.pkl','rb'));o=np.r_[0,np.cumsum(K['lens'])];lm=K['lm'][0]
for x,y,w,h,P,N in D['charts']:lm[y:y+h,x:x+w]=tone(P,lm[y:y+h,x:x+w])
# 꼭짓점마다 빛을 계산하는 큰 바깥벽: 창틀이나 다른 벽 속에 들어간 점은 검게 나오므로 같은 쪽을 보는 가장 가까운 밝은 점의 값으로 바꾼다
from scipy.spatial import cKDTree
for i,k in enumerate(K['names']):
    if k not in('zu_white','zu_glassa','zu_glassb','zu_glassd','zu_tower','zu_dgrey','zu_wpanel','zu_slit','zt_store','zt_hotel','zt_tow','zt_band','zt_teal','zt_curt','zt_roof','zt_track','zu_conc'):continue
    c=K['vc'][o[i]:o[i+1]];g=D['mesh'][k];L=c.mean(1);out=(g['v'][:,2]>3.2);n=np.round(g['n']);fix=0
    for q in np.unique(n,axis=0):
        s=out&(n==q).all(1)
        if s.sum()<8:continue
        t=.45*np.percentile(L[s],60);b=np.where(s&(L<t))[0];ok=np.where(s&(L>=t))[0]
        if len(b)and len(ok):c[b]=c[ok[cKDTree(g['v'][ok]).query(g['v'][b])[1]]];fix+=len(b)
    if fix:print('어두운 점 고침',k,fix,len(L))
for i,k in enumerate(K['names']):K['vc'][o[i]:o[i+1]]=tone(D['mesh'][k]['v'],K['vc'][o[i]:o[i+1]])
pickle.dump(K,open(W+'/bake.pkl','wb'))
for g in D['mesh'].values():g['v'][:,2]+=z
D['lamps']=[(l[0],l[1],l[2]+z,*l[3:]) for l in D['lamps']];D['col']=D['col']+[0,0,z];D['cols']=[(*c[:3],c[3]+z) for c in D['cols']];D['raised']=[(h+z,s,a) for h,s,a in D['raised']]
Z=D['zone'];Z['env'][2]+=z;Z['route']=[[p[0],p[1],p[2]+z] for p in Z['route']];pickle.dump(D,open(f,'wb'))
