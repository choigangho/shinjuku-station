"""빛 계산 뒤 밝기를 맞춘다(bake.py와 export.py 사이). 이 통로는 look.json의 '게이오 승강장' 상자와 상자 밖에 걸쳐 있어, 그대로 두면 y -80에서 밝기가 바뀐다.
화면에서 look.json이 곱할 값을 미리 나눠 어디서나 GAIN과 명암 .7로 보이게 한다. 두 끝은 이웃 구역의 밝기로 서서히 이어진다."""
import pickle,os,json
import numpy as np
W=os.environ.get('WORK','/tmp/w');H=os.path.dirname(os.path.abspath(__file__));LK=json.load(open(H+'/../../../game/data/look.json'));PV=LK['pivot'];Y=np.array([.2126,.7152,.0722])
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
GAIN=np.array([.70,.72,.75]);C=.7
def look(P):
    """surface.gdshader의 look()과 같은 식"""
    a=np.zeros(P.shape[:-1]+(4,));sw=np.zeros(P.shape[:-1])
    for z in LK['zones']:
        b=z['box'];x,y,h=P[...,0],P[...,1],P[...,2];d=np.maximum(np.maximum(np.maximum(b[0]-x,x-b[1]),np.maximum(b[2]-y,y-b[3])),np.maximum(b[4]-h,h-b[5])*6.)
        w=1-ss(d/z['feather']+.5);w=w*w+1e-4*np.exp(-np.maximum(d,0)*.2);a+=w[...,None]*np.r_[np.log(z['gain']),z['contrast']];sw+=w
    a/=sw[...,None];return np.exp(a[...,:3]),a[...,3]
def tone(P,E):
    P=np.asarray(P,float);E=np.asarray(E,float);g,c=look(P);lum=lambda e:np.maximum(e@Y,.02)
    D=E*GAIN*(lum(E)/PV)[...,None]**(C-1);Q=D/g;L=(np.maximum(Q@Y,1e-4)*PV**(c-1))**(1/c);O=Q*(np.maximum(L,.02)/PV)[...,None]**(1-c)[...,None]
    k=np.maximum(1-ss((-51.-P[...,1])/9.),ss((-99.-P[...,1])/5.))[...,None];return (O*(1-k)+E*k).astype('f4')
if __name__=='__main__':
    D=pickle.load(open(W+'/scene.pkl','rb'));K=pickle.load(open(W+'/bake.pkl','rb'));o=np.r_[0,np.cumsum(K['lens'])];lm=K['lm'][0]
    for x,y,w,h,P,N in D['charts']:lm[y:y+h,x:x+w]=tone(P,lm[y:y+h,x:x+w])
    for i,k in enumerate(K['names']):K['vc'][o[i]:o[i+1]]=tone(D['mesh'][k]['v'],K['vc'][o[i]:o[i+1]])
    pickle.dump(K,open(W+'/bake.pkl','wb'))
