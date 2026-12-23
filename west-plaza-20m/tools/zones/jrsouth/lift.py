"""빛 계산이 끝난 모형 전체를 DZ(바닥 높이)만큼 올린다. bake.py와 export.py 사이에 한 번 실행한다.
OPEN=road로 지으면 DROP에 적힌 재질(바깥 길, 바깥벽, 하늘)과 바깥 하늘빛을 대신하던 등을 빼고, look.json 대신 밝기 배율을 빛에 바로 곱한다"""
import pickle,os
import numpy as np
W=os.environ.get('WORK','/tmp/w');f=W+'/scene.pkl';D=pickle.load(open(f,'rb'));z=D.pop('DZ');dr=[k for k in D.pop('DROP',[]) if k in D['mesh']]
if dr:
    K=pickle.load(open(W+'/bake.pkl','rb'));o=np.r_[0,np.cumsum(K['lens'])];keep=[i for i,k in enumerate(K['names']) if k not in dr]
    K['vc']=np.concatenate([K['vc'][o[i]:o[i+1]] for i in keep]);K['lens']=[K['lens'][i] for i in keep];K['names']=[K['names'][i] for i in keep]
    for k in dr:D['mesh'].pop(k)
    D['lamps']=[l for l in D['lamps'] if abs(l[2]-6.)>1e-6]
    O=np.array([7.4,-9.4]);A=np.radians(11.87);X=np.array([np.cos(A),np.sin(A)]);Y=np.array([-np.sin(A),np.cos(A)]);ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
    def tone(P,E,pv=2.5,c=.7):                                                        # 예전 look_add.json 상자 셋과 같은 배율. 지도의 네모 상자는 11.87도 틀어진 앞쪽 구역과 겹쳐서 빛에 바로 곱한다
        d=P[...,:2]-O;u=d@X;v=d@Y;mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None];g=mix(np.array([.62,.62,.62]),np.array([.55,.55,.5]),ss((v+12)/4));g=mix(g,np.array([.72,.70,.62]),ss((u-59.5)/1.))
        E=np.asarray(E,float)*g;L=np.maximum(E@np.array([.2126,.7152,.0722]),.02)/pv;return (E*(L**(c-1))[...,None]).astype('f4')
    lm=K['lm'][0];o=np.r_[0,np.cumsum(K['lens'])]
    for x,y,w,h,P,N in D['charts']:lm[y:y+h,x:x+w]=tone(P,lm[y:y+h,x:x+w])
    for i,k in enumerate(K['names']):K['vc'][o[i]:o[i+1]]=tone(D['mesh'][k]['v'],K['vc'][o[i]:o[i+1]])
    pickle.dump(K,open(W+'/bake.pkl','wb'));print('뺀 재질',dr)
for g in D['mesh'].values():g['v'][:,2]+=z
D['lamps']=[(l[0],l[1],l[2]+z,*l[3:]) for l in D['lamps']];D['col']=D['col']+[0,0,z];D['cols']=[(*c[:3],c[3]+z) for c in D['cols']];D['raised']=[(h+z,s,a) for h,s,a in D['raised']]
Z=D['zone'];Z['env'][2]+=z;Z['route']=[[p[0],p[1],p[2]+z] for p in Z['route']];pickle.dump(D,open(f,'wb'))
